"""Cross-sectional momentum scores and top-N portfolio selection."""

import numpy as np
import pandas as pd

from .data import validate_monthly_prices


def momentum_scores(
    prices: pd.DataFrame,
    lookback_months: int = 12,
    skip_months: int = 1,
) -> pd.DataFrame:
    """Calculate price-based momentum while skipping the most recent month(s).

    With the default 12-1 specification at rebalance month t, the score is
    P[t-1] / P[t-12] - 1. The current month t is excluded from the signal.
    """
    if lookback_months < 2:
        raise ValueError("lookback_months must be at least two")
    if skip_months < 0 or skip_months >= lookback_months:
        raise ValueError("skip_months must be non-negative and below lookback")
    validated = validate_monthly_prices(prices)
    scores = validated.shift(skip_months).div(validated.shift(lookback_months)).sub(1.0)
    scores.index.name = validated.index.name
    return scores


def top_n_weights(scores: pd.DataFrame, top_n: int = 3) -> pd.DataFrame:
    """Select the N highest non-missing scores and assign equal weights."""
    if top_n < 1 or top_n > scores.shape[1]:
        raise ValueError("top_n must be between one and the number of assets")
    if not isinstance(scores.index, pd.DatetimeIndex):
        raise TypeError("scores index must be a DatetimeIndex")
    if not np.isfinite(scores.dropna().to_numpy()).all():
        raise ValueError("scores contain infinite values")

    ranks = scores.rank(axis=1, ascending=False, method="first", na_option="keep")
    selected = ranks.le(top_n) & scores.notna()
    count = selected.sum(axis=1)
    weights = selected.astype(float).div(count.replace(0, np.nan), axis=0).fillna(0.0)
    return weights
