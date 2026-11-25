from pathlib import Path
import unittest

import pandas as pd

from alpha_research.data import load_monthly_price_csv
from alpha_research.metrics import performance_summary

PROJECT_ROOT = Path(__file__).resolve().parents[1]


class MetricsAndDataTests(unittest.TestCase):
    def test_processed_snapshot_is_complete(self):
        prices = load_monthly_price_csv(
            PROJECT_ROOT / "data" / "processed" / "monthly_etf_close_2010_2024.csv"
        )
        self.assertEqual(prices.shape, (180, 10))
        self.assertEqual(prices.index.min(), pd.Timestamp("2010-01-31"))
        self.assertEqual(prices.index.max(), pd.Timestamp("2024-12-31"))
        self.assertEqual(int(prices.isna().sum().sum()), 0)

    def test_compounding_and_positive_month_ratio(self):
        returns = pd.Series([0.10, -0.05, 0.02])
        summary = performance_summary(returns)
        self.assertAlmostEqual(summary["total_return"], 1.10 * 0.95 * 1.02 - 1.0)
        self.assertAlmostEqual(summary["positive_month_ratio"], 2.0 / 3.0)

    def test_initial_loss_is_a_drawdown(self):
        summary = performance_summary(pd.Series([-0.10, 0.02]))
        self.assertAlmostEqual(summary["max_drawdown"], -0.10)


if __name__ == "__main__":
    unittest.main()
