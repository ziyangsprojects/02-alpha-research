import unittest

import numpy as np
import pandas as pd

from alpha_research.portfolio import run_monthly_backtest


class MonthlyPortfolioTests(unittest.TestCase):
    def setUp(self):
        self.dates = pd.date_range("2020-01-31", periods=14, freq="ME")

    def test_target_earns_next_month_return(self):
        prices = pd.DataFrame(
            {"A": [100.0, 110.0, 132.0] + [132.0] * 11, "B": [100.0] * 14},
            index=self.dates,
        )
        weights = pd.DataFrame(0.0, index=self.dates, columns=["A", "B"])
        weights.iloc[:2, 0] = 1.0
        result = run_monthly_backtest(prices, weights, 0.0)
        np.testing.assert_allclose(result.gross_returns.iloc[:2].to_numpy(), [0.10, 0.20])

    def test_initial_entry_cost_is_charged(self):
        prices = pd.DataFrame(
            {"A": [100.0] * 14, "B": [100.0] * 14}, index=self.dates
        )
        weights = pd.DataFrame(0.0, index=self.dates, columns=["A", "B"])
        weights.iloc[:, 0] = 1.0
        result = run_monthly_backtest(prices, weights, 10.0)
        self.assertAlmostEqual(result.turnover.iloc[0], 1.0)
        self.assertAlmostEqual(result.net_returns.iloc[0], -0.001)

    def test_monthly_drift_enters_next_turnover(self):
        prices = pd.DataFrame(
            {"A": [100.0, 110.0] + [110.0] * 12, "B": [100.0] * 14},
            index=self.dates,
        )
        weights = pd.DataFrame(0.5, index=self.dates, columns=["A", "B"])
        result = run_monthly_backtest(prices, weights, 0.0)
        drifted_a = 0.5 * 1.1 / 1.05
        self.assertAlmostEqual(result.turnover.iloc[1], 2.0 * abs(0.5 - drifted_a))

    def test_leverage_is_rejected(self):
        prices = pd.DataFrame(
            {"A": [100.0] * 14, "B": [100.0] * 14}, index=self.dates
        )
        weights = pd.DataFrame(0.6, index=self.dates, columns=["A", "B"])
        with self.assertRaisesRegex(ValueError, "100%"):
            run_monthly_backtest(prices, weights)


if __name__ == "__main__":
    unittest.main()
