"""Performance statistics for monthly strategy and benchmark returns."""

import numpy as np
import pandas as pd


def equity_curve(returns: pd.Series) -> pd.Series:
    curve = (1.0 + returns.dropna().astype(float)).cumprod()
    curve.name = "equity"
    return curve


def drawdown_series(returns: pd.Series) -> pd.Series:
    curve = equity_curve(returns)
    running_peak = curve.cummax().clip(lower=1.0)
    drawdowns = curve.div(running_peak).sub(1.0)
    drawdowns.name = "drawdown"
    return drawdowns


def performance_summary(returns: pd.Series, annualization: int = 12) -> dict[str, float]:
    if annualization < 1:
        raise ValueError("annualization must be positive")
    clean = returns.dropna().astype(float)
    if clean.empty:
        raise ValueError("cannot summarize an empty return series")

    observations = len(clean)
    wealth = float((1.0 + clean).prod())
    volatility = float(clean.std(ddof=1) * np.sqrt(annualization))
    standard_deviation = float(clean.std(ddof=1))
    sharpe = (
        float(clean.mean() / standard_deviation * np.sqrt(annualization))
        if standard_deviation > 0
        else float("nan")
    )
    return {
        "observations": float(observations),
        "total_return": wealth - 1.0,
        "annualized_return": wealth ** (annualization / observations) - 1.0,
        "annualized_volatility": volatility,
        "sharpe_ratio": sharpe,
        "max_drawdown": float(drawdown_series(clean).min()),
        "positive_month_ratio": float((clean > 0).mean()),
    }
