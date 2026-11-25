import unittest

import numpy as np
import pandas as pd

from alpha_research.regression import market_regression


class MarketRegressionTests(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(17)
        self.market = rng.normal(0.01, 0.04, 80)
        design = np.column_stack([np.ones(len(self.market)), self.market])
        raw_residuals = rng.normal(0.0, 0.005, 80)
        residuals = raw_residuals - design @ np.linalg.lstsq(design, raw_residuals, rcond=None)[0]
        self.strategy = 0.002 + 0.8 * self.market + residuals
        self.dates = pd.date_range("2018-01-31", periods=80, freq="ME")

    def test_recovers_alpha_and_beta(self):
        result = market_regression(
            pd.Series(self.strategy, index=self.dates),
            pd.Series(self.market, index=self.dates),
            hac_lags=5,
        )
        self.assertAlmostEqual(result["alpha_monthly"], 0.002, places=3)
        self.assertAlmostEqual(result["beta"], 0.8, places=2)
        self.assertGreater(result["r_squared"], 0.95)
        self.assertTrue(0.0 <= result["alpha_p_value"] <= 1.0)

    def test_zero_lag_hac_matches_manual_sandwich_covariance(self):
        y = self.strategy
        x = self.market
        design = np.column_stack([np.ones(len(x)), x])
        coefficients = np.linalg.lstsq(design, y, rcond=None)[0]
        residuals = y - design @ coefficients
        n, k = design.shape
        inverse = np.linalg.inv(design.T @ design)
        scores = design * residuals[:, None]
        expected_covariance = inverse @ (scores.T @ scores) @ inverse * n / (n - k)
        result = market_regression(
            pd.Series(y, index=self.dates), pd.Series(x, index=self.dates), hac_lags=0
        )
        self.assertAlmostEqual(result["alpha_hac_se_monthly"], np.sqrt(expected_covariance[0, 0]))
        self.assertAlmostEqual(result["beta_hac_se"], np.sqrt(expected_covariance[1, 1]))


if __name__ == "__main__":
    unittest.main()
