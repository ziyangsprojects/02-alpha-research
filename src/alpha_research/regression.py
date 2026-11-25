"""Single-factor market regressions with Newey-West covariance estimates."""

import numpy as np
import pandas as pd
from scipy import stats


def market_regression(
    strategy_returns: pd.Series,
    benchmark_returns: pd.Series,
    hac_lags: int = 5,
) -> dict[str, float]:
    """Regress strategy returns on benchmark returns with HAC standard errors.

    Alpha is the monthly intercept. Annualized alpha is twelve times that
    intercept, an arithmetic annualization. P-values use a t distribution with
    n-k degrees of freedom and should still be treated as approximate in small
    samples. Beta hypothesis tests concern beta = 0, not beta = 1.
    """
    if hac_lags < 0:
        raise ValueError("hac_lags must be non-negative")
    aligned = pd.concat(
        [strategy_returns.rename("strategy"), benchmark_returns.rename("market")],
        axis=1,
    ).dropna()
    observations = len(aligned)
    if observations < max(12, hac_lags + 3):
        raise ValueError("not enough aligned observations for the regression")

    y = aligned["strategy"].to_numpy(dtype=float)
    market = aligned["market"].to_numpy(dtype=float)
    design = np.column_stack([np.ones(observations), market])
    coefficients = np.linalg.lstsq(design, y, rcond=None)[0]
    residuals = y - design @ coefficients
    bread = np.linalg.inv(design.T @ design)
    scores = design * residuals[:, None]

    meat = scores.T @ scores
    for lag in range(1, min(hac_lags, observations - 1) + 1):
        weight = 1.0 - lag / (hac_lags + 1.0)
        cross = scores[lag:].T @ scores[:-lag]
        meat += weight * (cross + cross.T)

    parameter_count = design.shape[1]
    covariance = bread @ meat @ bread
    covariance *= observations / (observations - parameter_count)
    standard_errors = np.sqrt(np.maximum(np.diag(covariance), 0.0))
    degrees_of_freedom = observations - parameter_count

    alpha, beta = map(float, coefficients)
    alpha_se, beta_se = map(float, standard_errors)
    alpha_t = alpha / alpha_se if alpha_se > 0 else float("nan")
    beta_t = beta / beta_se if beta_se > 0 else float("nan")
    total_sum_squares = float(((y - y.mean()) ** 2).sum())
    r_squared = 1.0 - float((residuals**2).sum()) / total_sum_squares

    return {
        "observations": float(observations),
        "alpha_monthly": alpha,
        "alpha_annualized_arithmetic": 12.0 * alpha,
        "alpha_hac_se_monthly": alpha_se,
        "alpha_t_stat": float(alpha_t),
        "alpha_p_value": float(2.0 * stats.t.sf(abs(alpha_t), degrees_of_freedom)),
        "beta": beta,
        "beta_hac_se": beta_se,
        "beta_t_stat": float(beta_t),
        "beta_p_value": float(2.0 * stats.t.sf(abs(beta_t), degrees_of_freedom)),
        "r_squared": r_squared,
        "residual_vol_annualized": float(residuals.std(ddof=parameter_count) * np.sqrt(12.0)),
    }
