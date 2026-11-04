"""Independent arithmetic and model-domain checks for material corrections."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from analysis import compute, gordon_value, holding_return, portfolio_sd


class FinancialChecks(unittest.TestCase):
    def test_holding_return_uses_initial_capital(self):
        self.assertAlmostEqual(holding_return(100, 110, 2), .12)

    def test_nvo_q4_2022_correction(self):
        self.assertAlmostEqual(holding_return(50.8, 67.67, .41), 17.28 / 50.8)

    def test_invalid_initial_capital(self):
        with self.assertRaises(ValueError):
            holding_return(0, 100, 0)

    def test_gordon_valid_example(self):
        self.assertAlmostEqual(gordon_value(2, .10, .04), 100 / 3)

    def test_gordon_rejects_nonconvergent_values(self):
        for growth in (.10, .12):
            with self.assertRaises(ValueError):
                gordon_value(2, .10, growth)

    def test_perfect_correlation_has_no_volatility_reduction_beyond_weighted_average(self):
        self.assertAlmostEqual(portfolio_sd(.5, .1, .2, 1), .15)

    def test_zero_correlation_and_endpoints(self):
        self.assertAlmostEqual(portfolio_sd(.5, .1, .1, 0), .1 / 2 ** .5)
        self.assertAlmostEqual(portfolio_sd(1, .1, .2, 0), .1)
        self.assertAlmostEqual(portfolio_sd(0, .1, .2, 0), .2)

    def test_source_audit_and_portfolio_recomputation(self):
        rows, result = compute()
        self.assertEqual(len(rows), 16)
        nvo = [r for r in rows if r["symbol"] == "NVO"]
        lly = [r for r in rows if r["symbol"] == "LLY"]
        for row in nvo:
            self.assertLess(abs(row["ending_denominator_pct"] - float(row["reported_return_pct"])), .011)
        for row in lly:
            self.assertLess(abs(row["difference_pp"]), .006)
        self.assertAlmostEqual(result["sample_correlation"], .20310494858)
        self.assertLess(result["portfolios"][1]["sample_quarterly_sd_pct"], 12.97595)


if __name__ == "__main__":
    unittest.main()
