import csv
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from research import cash_bridge


class CashBridgeTests(unittest.TestCase):
    def setUp(self):
        with (ROOT / "data/annual_financials.csv").open(encoding="utf8") as f:
            self.rows = list(csv.DictReader(f))

    def test_pooled_raw_totals(self):
        results = cash_bridge(self.rows)
        self.assertEqual(len(results), 7)
        self.assertAlmostEqual(results[-1]["nvo_pct"], 100 * (242795 - 44287) / 550015)
        for r in results:
            self.assertAlmostEqual(r["gap_pp"], r["income_pp"] + r["conversion_pp"] + r["investment_pp"])

    def test_currency_invariance(self):
        before = cash_bridge(self.rows)
        for r in self.rows:
            if r["symbol"] == "LLY":
                for key in ("revenue", "net_income", "operating_cashflow", "capex"):
                    r[key] = float(r[key]) * 7
        for a, b in zip(before, cash_bridge(self.rows)):
            self.assertAlmostEqual(a["gap_pp"], b["gap_pp"])

    def test_invalid_panel(self):
        for rows in (self.rows[:-1], self.rows[:-1] + self.rows[:1]):
            with self.assertRaises(ValueError):
                cash_bridge(rows)
        for value in ("nan", "0", "-1"):
            self.rows[0]["revenue"] = value
            with self.assertRaises(ValueError):
                cash_bridge(self.rows)
