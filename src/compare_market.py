"""Compare the original quarterly record with two Yahoo Finance chart responses.

Pass NVO and LLY JSON files in that order. See docs/en/references.md for URLs.
The comparison never modifies the source data.
"""
import csv
import datetime as dt
import json
from pathlib import Path
import statistics as st
import sys


def quarter(timestamp):
    day = dt.datetime.fromtimestamp(timestamp, dt.timezone.utc)
    return f"{day.year}Q{1 + (day.month - 1) // 3}"


def compare(path, symbol, rows):
    chart = json.loads(Path(path).read_bytes())["chart"]["result"][0]
    if chart["meta"]["symbol"] != symbol or chart["meta"]["currency"] != "USD":
        raise ValueError("Expected USD quotes for " + symbol)
    quotes = chart["indicators"]["quote"][0]
    events = list(chart["events"]["dividends"].values())
    series = []
    for row in rows:
        if row["symbol"] != symbol:
            continue
        q = row["quarter"]
        ids = [i for i, t in enumerate(chart["timestamp"]) if quarter(t) == q]
        start = round(quotes["open"][ids[0]], 4)
        end = round(quotes["close"][ids[-1]], 4)
        dividend = sum(d["amount"] for d in events if quarter(d["date"]) == q)
        a, b, c = (float(row[k + "_usd"]) for k in ("start", "end", "dividend"))
        changes = (start - a, end - b, dividend - c)
        print(symbol, q, *(f"{v:+.4f}" for v in changes))
        series.append(((b + c - a) / a, (end + dividend - start) / start))
    if len(series) != 8:
        raise ValueError("Expected eight quarters")
    return zip(*series)


def main(nvo_path, lly_path):
    with (Path(__file__).resolve().parents[1] / "data/source_quarterly.csv").open() as f:
        rows = list(csv.DictReader(f))
    print("symbol quarter delta_open delta_close delta_dividend")
    nvo = compare(nvo_path, "NVO", rows)
    lly = compare(lly_path, "LLY", rows)
    print("series mean_NVO_pct mean_LLY_pct correlation min_variance_NVO_pct")
    for label, a, b in zip(("source", "vendor"), nvo, lly):
        cov = st.covariance(a, b)
        weight = (st.variance(b) - cov) / (st.variance(a) + st.variance(b) - 2 * cov)
        print(label, *(f"{x:.4f}" for x in (
            100 * st.mean(a), 100 * st.mean(b), st.correlation(a, b),
            100 * min(1, max(0, weight)))))


if __name__ == "__main__":
    main(*sys.argv[1:])
