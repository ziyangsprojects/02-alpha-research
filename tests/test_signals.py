import unittest

import numpy as np
import pandas as pd

from alpha_research.signals import momentum_scores, top_n_weights


class MomentumSignalTests(unittest.TestCase):
    def setUp(self):
        self.dates = pd.date_range("2020-01-31", periods=14, freq="ME")
        self.prices = pd.DataFrame(
            {
                "A": np.arange(100.0, 114.0),
                "B": np.arange(200.0, 186.0, -1.0),
            },
            index=self.dates,
        )

    def test_default_score_is_price_t_minus_1_over_t_minus_12(self):
        scores = momentum_scores(self.prices)
        expected_a = self.prices["A"].iloc[11] / self.prices["A"].iloc[0] - 1.0
        self.assertAlmostEqual(scores["A"].iloc[12], expected_a)

    def test_current_month_price_does_not_affect_default_score(self):
        modified = self.prices.copy()
        modified.iloc[-1, 0] *= 10.0
        original_scores = momentum_scores(self.prices)
        modified_scores = momentum_scores(modified)
        self.assertAlmostEqual(scores_last(original_scores), scores_last(modified_scores))

    def test_top_n_selects_highest_scores_with_equal_weights(self):
        scores = pd.DataFrame(
            {"A": [0.3, np.nan], "B": [0.2, 0.4], "C": [0.1, 0.3]},
            index=[self.dates[0], self.dates[1]],
        )
        weights = top_n_weights(scores, top_n=2)
        np.testing.assert_allclose(weights.iloc[0].to_numpy(), [0.5, 0.5, 0.0])
        np.testing.assert_allclose(weights.iloc[1].to_numpy(), [0.0, 0.5, 0.5])


def scores_last(scores):
    return scores["A"].iloc[-1]


if __name__ == "__main__":
    unittest.main()
