"""Fundamentals, valuation, and portfolio robustness for the comparative study."""
from __future__ import annotations

import csv
import json
import math
import statistics
from pathlib import Path

from analysis import compute, portfolio_sd, gordon_value

ROOT = Path(__file__).resolve().parents[1]


def two_stage_value(d0, high_growth, terminal_growth, discount_rate, years=5):
    """End-of-year dividends; terminal value at the end of explicit year N."""
    if (d0 <= 0 or high_growth <= -1 or terminal_growth <= -1
            or discount_rate <= terminal_growth or not isinstance(years, int) or years < 1):
        raise ValueError("Require D0>0, growth>-1, integer N>=1, and r>g_terminal")
    explicit = sum(d0 * (1 + high_growth) ** t / (1 + discount_rate) ** t
                   for t in range(1, years + 1))
    terminal = d0 * (1 + high_growth) ** years * (1 + terminal_growth) / (discount_rate - terminal_growth)
    terminal_pv = terminal / (1 + discount_rate) ** years
    return {"value": explicit + terminal_pv, "explicit_pv": explicit,
            "terminal_pv": terminal_pv, "terminal_share": terminal_pv / (explicit + terminal_pv)}


def minimum_variance_weight(a, b):
    """Long-only sample minimum-variance weight in a; no expected-return input."""
    va, vb = statistics.variance(a), statistics.variance(b)
    cov = statistics.covariance(a, b)
    denom = va + vb - 2 * cov
    if denom <= 1e-16:
        return .5
    return min(1.0, max(0.0, (vb - cov) / denom))


def fundamentals():
    with (ROOT / "data/annual_financials.csv").open(encoding="utf-8", newline="") as f:
        panel = list(csv.DictReader(f))
    derived = []
    growth = {}
    for symbol in ("NVO", "LLY"):
        group = sorted((r for r in panel if r["symbol"] == symbol), key=lambda r: r["year"])
        previous = None
        for r in group:
            sales = float(r["revenue"])
            ratio = lambda name: float(r[name]) / sales * 100
            out = {"symbol": symbol, "year": int(r["year"]), "currency": r["currency"],
                   "revenue_index_2021": sales / float(group[0]["revenue"]) * 100,
                   "revenue_growth_pct": None if previous is None else (sales / previous - 1) * 100,
                   "gross_margin_pct": 100 - ratio("cost_of_sales"),
                   "rd_intensity_pct": ratio("rd"), "net_margin_pct": ratio("net_income"),
                   "cfo_margin_pct": ratio("operating_cashflow"), "capex_intensity_pct": ratio("capex"),
                   "cfo_less_capex_margin_pct": ratio("operating_cashflow") - ratio("capex"),
                   "cfo_to_net_income": float(r["operating_cashflow"]) / float(r["net_income"]),
                   "cfo_to_capex": float(r["operating_cashflow"]) / float(r["capex"]),
                   "acquired_iprd_intensity_pct": None if not r["acquired_iprd"] else ratio("acquired_iprd")}
            derived.append(out)
            previous = sales
        growth[symbol] = {k + "_cagr_2021_2023_pct": ((float(group[-1][k]) / float(group[0][k])) ** .5 - 1) * 100
                          for k in ("revenue", "rd", "net_income", "capex")}
    return derived, growth


def robustness():
    rows, original = compute()
    a = [r["recomputed_return_pct"] / 100 for r in rows if r["symbol"] == "NVO"]
    b = [r["recomputed_return_pct"] / 100 for r in rows if r["symbol"] == "LLY"]
    quarters = [r["quarter"] for r in rows if r["symbol"] == "NVO"]
    baseline_weight = minimum_variance_weight(a, b)
    deletions = []
    for i, quarter in enumerate(quarters):
        aa, bb = a[:i] + a[i+1:], b[:i] + b[i+1:]
        deletions.append({"omitted_quarter": quarter, "sample_correlation": statistics.correlation(aa, bb),
                          "minimum_variance_nvo_weight": minimum_variance_weight(aa, bb),
                          "equal_weight_sd_pct": statistics.stdev([(x + y) / 2 for x, y in zip(aa, bb)]) * 100})
    sa, sb = statistics.stdev(a), statistics.stdev(b)
    stress = []
    for corr in (0.0, original["sample_correlation"], .6, .9, 1.0):
        for w in (.5, .8, baseline_weight):
            risk = portfolio_sd(w, sa, sb, corr)
            stress.append({"correlation": corr, "weight_nvo": w, "quarterly_sd_pct": risk * 100,
                           "reduction_vs_weighted_standalone_pct": (1 - risk / (w * sa + (1 - w) * sb)) * 100})
    weight_values = [r["minimum_variance_nvo_weight"] for r in deletions]
    correlations = [r["sample_correlation"] for r in deletions]
    return {"baseline_minimum_variance_nvo_weight": baseline_weight,
            "leave_one_out_weight_range": [min(weight_values), max(weight_values)],
            "leave_one_out_correlation_range": [min(correlations), max(correlations)],
            "leave_one_out": deletions, "correlation_stress": stress}


def valuations():
    scenarios = []
    for high, rate, terminal in [(h, r, g) for h in (.08, .15, .22) for r in (.08, .10, .12) for g in (.02, .03, .04)]:
        result = two_stage_value(1, high, terminal, rate)
        scenarios.append({"d0": 1, "years": 5, "high_growth": high, "discount_rate": rate,
                          "terminal_growth": terminal, **result})
    baseline = two_stage_value(1, .15, .03, .10)
    eps = .0001
    plus, minus = (two_stage_value(1, .15, .03, r)["value"] for r in (.10 + eps, .10 - eps))
    baseline["effective_discount_sensitivity_years"] = (minus - plus) / (2 * eps * baseline["value"])
    baseline["discount_rate_plus_100bp_value_change_pct"] = (two_stage_value(1, .15, .03, .11)["value"] / baseline["value"] - 1) * 100
    baseline["terminal_growth_minus_100bp_value_change_pct"] = (two_stage_value(1, .15, .02, .10)["value"] / baseline["value"] - 1) * 100
    return scenarios, baseline


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def valuation_display_data():
    """Exact heatmap and selected shock values, separately from the core 27 cases."""
    heatmap = []
    for rate in (.08, .09, .10, .11, .12):
        for growth in (.01, .02, .03, .04, .05):
            heatmap.append({"discount_rate": rate, "terminal_growth": growth,
                            "high_growth": .15, "d0": 1, "years": 5,
                            **two_stage_value(1, .15, growth, rate)})
    shocks = []
    for name, high, terminal, rate in [("Base", .15, .03, .10), ("r + 100 bp", .15, .03, .11),
                                       ("Terminal g - 100 bp", .15, .02, .10), ("Early g - 500 bp", .10, .03, .10)]:
        shocks.append({"scenario": name, "high_growth": high, "terminal_growth": terminal,
                       "discount_rate": rate, "d0": 1, "years": 5,
                       **two_stage_value(1, high, terminal, rate)})
    return heatmap, shocks


def figure_curve_data():
    """Tabular alternatives to both correlation and one-stage valuation curves."""
    _, summary = compute()
    sa, sb = [summary["assets"][s]["sample_quarterly_sd_pct"] for s in ("NVO", "LLY")]
    correlations = (0.0, summary["sample_correlation"], .6, .9, 1.0)
    portfolio = [{"correlation": rho, "weight_nvo": i / 100,
                  "quarterly_sd_pct": portfolio_sd(i / 100, sa, sb, rho)}
                 for rho in correlations for i in range(101)]
    gordon = [{"next_dividend": 1, "required_return": r, "growth": i / 1000,
               "value_per_next_dividend": gordon_value(1, r, i / 1000)}
              for r in (.08, .10, .12) for i in range(120) if r - i / 1000 >= .005]
    return portfolio, gordon


def cash_bridge(panel):
    """Compare ratios of sums within currency over all nonempty year subsets."""
    from itertools import combinations
    fields = ("revenue", "net_income", "operating_cashflow", "capex")
    keys = {(r["symbol"], int(r["year"])): r for r in panel}
    years = (2021, 2022, 2023)
    if len(panel) != 6 or set(keys) != {(s, y) for s in ("NVO", "LLY") for y in years}:
        raise ValueError("Require one observation per firm and year")
    for row in panel:
        if not all(math.isfinite(float(row[f])) for f in fields) or float(row["revenue"]) <= 0:
            raise ValueError("Invalid financial amount")

    def margins(symbol, window):
        sales, earnings, cash, investment = [
            math.fsum(float(keys[symbol, y][f]) for y in window) for f in fields]
        return [100 * v / sales for v in
                (earnings, cash - earnings, -investment, cash - investment)]

    rows = []
    for size in range(1, 4):
        for window in combinations(years, size):
            a, b = (margins(s, window) for s in ("NVO", "LLY"))
            income, conversion, investment, gap = [x - y for x, y in zip(a, b)]
            if abs(income + conversion + investment - gap) > 1e-10:
                raise ArithmeticError("Bridge does not reconcile")
            rows.append(dict(years="+".join(map(str, window)), nvo_pct=a[-1], lly_pct=b[-1],
                             income_pp=income, conversion_pp=conversion,
                             investment_pp=investment, gap_pp=gap))
    return rows


def bridge_data():
    with (ROOT / "data/annual_financials.csv").open(encoding="utf-8", newline="") as stream:
        return cash_bridge(list(csv.DictReader(stream)))


def main():
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    write_csv(out / "cash_bridge.csv", bridge_data())
    annual, cagr = fundamentals()
    robust = robustness()
    scenarios, valuation = valuations()
    write_csv(out / "financial_metrics.csv", annual)
    write_csv(out / "valuation_scenarios.csv", scenarios)
    write_csv(out / "leave_one_out.csv", robust["leave_one_out"])
    write_csv(out / "correlation_stress.csv", robust["correlation_stress"])
    heatmap, decomposition = valuation_display_data()
    curves, gordon = figure_curve_data()
    write_csv(out / "valuation_heatmap.csv", heatmap)
    write_csv(out / "valuation_decomposition.csv", decomposition)
    write_csv(out / "portfolio_curves.csv", curves)
    write_csv(out / "gordon_curves.csv", gordon)
    summary = {"annual_growth": cagr, "portfolio_robustness": robust, "normalized_valuation_baseline": valuation,
               "valuation_scope": "Hypothetical D0=1; five years at 15% dividend growth; terminal g=3%; r=10%. No company target prices.",
               "cash_metric_scope": "CFO less tangible capex is a deliberately narrow cash measure, not FCFE or harmonized company-defined free cash flow."}
    (out / "research_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"growth": cagr, "weight": robust["baseline_minimum_variance_nvo_weight"],
                      "weight_range": robust["leave_one_out_weight_range"],
                      "correlation_range": robust["leave_one_out_correlation_range"], "valuation": valuation}, indent=2))


if __name__ == "__main__":
    main()
