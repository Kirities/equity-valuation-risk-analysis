"""Recompute the legacy quarterly research inputs; no market-data retrieval."""
from __future__ import annotations

import csv
import json
import math
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SYMBOLS = ("NVO", "LLY")


def holding_return(start: float, end: float, dividend: float) -> float:
    if start <= 0:
        raise ValueError("Starting price must be positive")
    return (end - start + dividend) / start


def gordon_value(next_dividend: float, required_return: float, growth: float) -> float:
    if next_dividend < 0 or growth <= -1 or required_return <= growth:
        raise ValueError("Require D1 >= 0, g > -1, and r > g")
    return next_dividend / (required_return - growth)


def portfolio_sd(weight: float, sd_a: float, sd_b: float, corr: float) -> float:
    if not 0 <= weight <= 1 or not -1 <= corr <= 1 or min(sd_a, sd_b) < 0:
        raise ValueError("Invalid portfolio inputs")
    variance = (weight * sd_a) ** 2 + ((1 - weight) * sd_b) ** 2
    variance += 2 * weight * (1 - weight) * sd_a * sd_b * corr
    return math.sqrt(max(0.0, variance))


def compute() -> tuple[list[dict], dict]:
    with (ROOT / "data/source_quarterly.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    expected_quarters = [f"{year}Q{quarter}" for year in (2022, 2023) for quarter in range(1, 5)]
    series = {}
    for symbol in SYMBOLS:
        group = [r for r in rows if r["symbol"] == symbol]
        if [r["quarter"] for r in group] != expected_quarters:
            raise ValueError(f"Missing, duplicated, or unordered quarters for {symbol}")
        values = []
        for row in group:
            start, end, dividend = (float(row[k]) for k in ("start_usd", "end_usd", "dividend_usd"))
            result = holding_return(start, end, dividend)
            row["recomputed_return_pct"] = result * 100
            row["difference_pp"] = result * 100 - float(row["reported_return_pct"])
            row["ending_denominator_pct"] = (end - start + dividend) / end * 100
            values.append(result)
        series[symbol] = values
    a, b = (series[s] for s in SYMBOLS)
    corr = statistics.correlation(a, b)
    summary = {
        "evidence_status": "Recomputed from visually transcribed PDF inputs; not independently validated market data",
        "frequency": "quarterly open-to-close holding-period proxies",
        "observations_per_asset": len(a),
        "assets": {
            s: {
                "mean_quarterly_return_pct": statistics.mean(series[s]) * 100,
                "sample_quarterly_sd_pct": statistics.stdev(series[s]) * 100,
                "min_quarterly_return_pct": min(series[s]) * 100,
                "max_quarterly_return_pct": max(series[s]) * 100,
            } for s in SYMBOLS
        },
        "sample_correlation": corr,
        "portfolios": [],
    }
    for weight in (0.8, 0.5):
        values = [weight * x + (1 - weight) * y for x, y in zip(a, b)]
        sd = statistics.stdev(values)
        assert math.isclose(sd, portfolio_sd(weight, statistics.stdev(a), statistics.stdev(b), corr))
        summary["portfolios"].append({
            "weight_nvo": weight,
            "weight_lly": 1 - weight,
            "mean_quarterly_return_pct": statistics.mean(values) * 100,
            "sample_quarterly_sd_pct": sd * 100,
            "beta_using_unverified_source_betas": weight * 0.15 + (1 - weight) * 0.42,
        })
    return rows, summary


def write_outputs(rows: list[dict], summary: dict) -> None:
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    with (out / "recomputed_quarterly.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    inputs, results = compute()
    write_outputs(inputs, results)
    print(json.dumps(results, indent=2))
