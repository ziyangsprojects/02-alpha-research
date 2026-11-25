"""Monthly portfolio accounting with drift-aware rebalancing costs."""

from dataclasses import dataclass

import numpy as np
import pandas as pd

from .data import validate_monthly_prices


@dataclass(frozen=True)
class MonthlyBacktestResult:
    gross_returns: pd.Series
    net_returns: pd.Series
    transaction_costs: pd.Series
    turnover: pd.Series
    executed_weights: pd.DataFrame


def _validate_weights(prices: pd.DataFrame, weights: pd.DataFrame) -> pd.DataFrame:
    if not isinstance(weights, pd.DataFrame) or not weights.index.equals(prices.index):
        raise ValueError("weights must be a DataFrame with the same index as prices")
    if set(weights.columns) != set(prices.columns):
        raise ValueError("weights columns must match price columns")
    validated = weights.loc[:, prices.columns].astype(float)
    if not np.isfinite(validated.to_numpy()).all():
        raise ValueError("weights contain missing or infinite values")
    if (validated.to_numpy() < 0).any():
        raise ValueError("only long-only weights are supported")
    if (validated.sum(axis=1) > 1.0 + 1e-10).any():
        raise ValueError("weights cannot exceed 100% invested capital")
    return validated


def run_monthly_backtest(
    prices: pd.DataFrame,
    target_weights: pd.DataFrame,
    transaction_cost_bps: float = 10.0,
) -> MonthlyBacktestResult:
    """Apply targets to the next monthly return and deduct rebalancing costs.

    A target formed at month-end t earns the close-to-close return ending at
    month-end t+1. Warm-up months before the first invested position are removed.
    The final holding is not liquidated.
    """
    validated_prices = validate_monthly_prices(prices)
    weights = _validate_weights(validated_prices, target_weights)
    if not np.isfinite(transaction_cost_bps) or transaction_cost_bps < 0:
        raise ValueError("transaction_cost_bps must be finite and non-negative")

    asset_returns = validated_prices.pct_change(fill_method=None).iloc[1:]
    dates = asset_returns.index
    assets = validated_prices.columns
    cost_rate = float(transaction_cost_bps) / 10_000.0

    gross_values = np.empty(len(dates))
    net_values = np.empty(len(dates))
    cost_values = np.empty(len(dates))
    turnover_values = np.empty(len(dates))
    executed_values = np.empty((len(dates), len(assets)))
    pending_turnover = float(weights.iloc[0].abs().sum())

    for position, date in enumerate(dates):
        start_weights = weights.iloc[position].to_numpy(dtype=float)
        period_returns = asset_returns.loc[date].to_numpy(dtype=float)
        gross_return = float(np.dot(start_weights, period_returns))
        cost = cost_rate * pending_turnover

        executed_values[position] = start_weights
        gross_values[position] = gross_return
        cost_values[position] = cost
        turnover_values[position] = pending_turnover
        net_values[position] = gross_return - cost

        drifted = start_weights * (1.0 + period_returns) / (1.0 + gross_return)
        next_target = weights.iloc[position + 1].to_numpy(dtype=float)
        pending_turnover = float(np.abs(next_target - drifted).sum())

    gross = pd.Series(gross_values, index=dates, name="gross_return")
    net = pd.Series(net_values, index=dates, name="net_return")
    costs = pd.Series(cost_values, index=dates, name="transaction_cost")
    turnover = pd.Series(turnover_values, index=dates, name="turnover")
    executed = pd.DataFrame(executed_values, index=dates, columns=assets)

    invested = executed.sum(axis=1) > 0
    if not invested.any():
        raise ValueError("the strategy never enters an invested position")
    first_invested = invested.idxmax()
    gross = gross.loc[first_invested:]
    net = net.loc[first_invested:]
    costs = costs.loc[first_invested:]
    turnover = turnover.loc[first_invested:]
    executed = executed.loc[first_invested:]
    return MonthlyBacktestResult(gross, net, costs, turnover, executed)
