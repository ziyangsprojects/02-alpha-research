"""Static figures for cross-sectional research reports."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .metrics import drawdown_series, equity_curve


def _add_period_lines(axis, development_end: str, validation_end: str) -> None:
    axis.axvline(pd.Timestamp(development_end), color="black", linestyle="--", linewidth=1.0)
    axis.axvline(pd.Timestamp(validation_end), color="black", linestyle=":", linewidth=1.2)


def save_equity_figure(
    return_series: dict[str, pd.Series],
    path: str | Path,
    development_end: str,
    validation_end: str,
) -> None:
    figure, axis = plt.subplots(figsize=(11, 6))
    for label, returns in return_series.items():
        curve = equity_curve(returns)
        axis.plot(curve.index, curve.values, label=label, linewidth=1.6)
    _add_period_lines(axis, development_end, validation_end)
    axis.set_title("Cumulative performance (growth of 1.0)")
    axis.set_ylabel("Portfolio value")
    axis.grid(alpha=0.25)
    axis.legend()
    figure.tight_layout()
    figure.savefig(path, dpi=160)
    plt.close(figure)


def save_drawdown_figure(
    return_series: dict[str, pd.Series],
    path: str | Path,
    development_end: str,
    validation_end: str,
) -> None:
    figure, axis = plt.subplots(figsize=(11, 6))
    for label, returns in return_series.items():
        drawdowns = drawdown_series(returns)
        axis.plot(drawdowns.index, drawdowns.values, label=label, linewidth=1.4)
    _add_period_lines(axis, development_end, validation_end)
    axis.set_title("Drawdowns from prior portfolio peaks")
    axis.set_ylabel("Drawdown")
    axis.grid(alpha=0.25)
    axis.legend()
    figure.tight_layout()
    figure.savefig(path, dpi=160)
    plt.close(figure)


def save_rolling_return_figure(
    return_series: dict[str, pd.Series],
    path: str | Path,
    development_end: str,
    validation_end: str,
    window: int = 12,
) -> None:
    figure, axis = plt.subplots(figsize=(11, 6))
    for label, returns in return_series.items():
        rolling = (1.0 + returns).rolling(window).apply(np.prod, raw=True) - 1.0
        axis.plot(rolling.index, rolling.values, label=label, linewidth=1.4)
    _add_period_lines(axis, development_end, validation_end)
    axis.axhline(0.0, color="gray", linewidth=0.8)
    axis.set_title(f"Rolling {window}-month total returns")
    axis.set_ylabel("Total return")
    axis.grid(alpha=0.25)
    axis.legend()
    figure.tight_layout()
    figure.savefig(path, dpi=160)
    plt.close(figure)
