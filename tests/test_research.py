import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from research import two_stage_value, minimum_variance_weight, fundamentals, robustness
from analysis import gordon_value


class ResearchChecks(unittest.TestCase):
    def test_constant_growth_reduces_to_gordon(self):
        for years in (1, 5, 20):
            result = two_stage_value(1, .03, .03, .10, years)
            self.assertAlmostEqual(result["value"], gordon_value(1.03, .10, .03))

    def test_explicit_and_terminal_cashflow_timing(self):
        result = two_stage_value(1, .10, .02, .08, 1)
        expected = 1.1 / 1.08 + (1.1 * 1.02 / .06) / 1.08
        self.assertAlmostEqual(result["value"], expected)

    def test_invalid_terminal_domain(self):
        for growth in (.1, .12):
            with self.assertRaises(ValueError):
                two_stage_value(1, .15, growth, .1)

    def test_discount_rate_monotonicity(self):
        self.assertGreater(two_stage_value(1, .15, .03, .09)["value"], two_stage_value(1, .15, .03, .11)["value"])

    def test_symmetric_assets_have_equal_minimum_variance_weights(self):
        self.assertAlmostEqual(minimum_variance_weight([1, -1, 0], [0, 1, -1]), .5)

    def test_financial_panel_uses_reported_currency_and_same_filing_vintage(self):
        rows, growth = fundamentals()
        self.assertEqual(len(rows), 6)
        nvo = next(r for r in rows if r["symbol"] == "NVO" and r["year"] == 2023)
        self.assertAlmostEqual(nvo["net_margin_pct"], 83683 / 232261 * 100)
        lly = next(r for r in rows if r["symbol"] == "LLY" and r["year"] == 2021)
        self.assertAlmostEqual(lly["rd_intensity_pct"], 6930.7 / 28318.4 * 100)
        self.assertIsNone(nvo["acquired_iprd_intensity_pct"])

    def test_leave_one_out_refits_seven_observations(self):
        result = robustness()
        self.assertEqual(len(result["leave_one_out"]), 8)
        self.assertTrue(all(0 <= r["minimum_variance_nvo_weight"] <= 1 for r in result["leave_one_out"]))


if __name__ == "__main__":
    unittest.main()
