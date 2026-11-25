"""Run the configured cross-sectional momentum research pipeline."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

import pandas as pd

from .data import combine_raw_yahoo_blocks, load_monthly_price_csv
from .metrics import performance_summary
from .portfolio import run_monthly_backtest
from .regression import market_regression
from .reporting import (
    save_drawdown_figure,
    save_equity_figure,
    save_rolling_return_figure,
)
from .signals import momentum_scores, top_n_weights

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def _resolve(path: str) -> Path:
    candidate = Path(path)
    return candidate if candidate.is_absolute() else PROJECT_ROOT / candidate


def _periods(
    series: pd.Series,
    development_end: str,
    validation_end: str,
) -> dict[str, pd.Series]:
    development_end = pd.Timestamp(development_end)
    validation_end = pd.Timestamp(validation_end)
    periods = {
        "development": series.loc[series.index <= development_end],
        "validation": series.loc[(series.index > development_end) & (series.index <= validation_end)],
        "holdout": series.loc[series.index > validation_end],
        "full": series,
    }
    for name, values in periods.items():
        if values.empty:
            raise ValueError(f"evaluation period is empty: {name}")
    return periods


def _performance_table(
    result,
    benchmark_returns: pd.Series,
    annualization: int,
    development_end: str,
    validation_end: str,
) -> tuple[pd.DataFrame, dict[str, pd.Series]]:
    strategy_periods = _periods(result.net_returns, development_end, validation_end)
    benchmark_periods = _periods(benchmark_returns, development_end, validation_end)
    turnover_periods = _periods(result.turnover, development_end, validation_end)
    cost_periods = _periods(result.transaction_costs, development_end, validation_end)
    records = []
    for period in ("development", "validation", "holdout", "full"):
        for name, slices in (("strategy_net", strategy_periods), ("SPY", benchmark_periods)):
            record = {
                "series": name,
                "period": period,
                **performance_summary(slices[period], annualization),
                "average_monthly_turnover": float("nan"),
                "total_transaction_cost": float("nan"),
            }
            if name == "strategy_net":
                record["average_monthly_turnover"] = float(turnover_periods[period].mean())
                record["total_transaction_cost"] = float(cost_periods[period].sum())
            records.append(record)
    table = pd.DataFrame.from_records(records).set_index(["series", "period"])
    return table, strategy_periods


def _regression_table(
    strategy_periods: dict[str, pd.Series],
    benchmark_returns: pd.Series,
    development_end: str,
    validation_end: str,
    hac_lags: int,
) -> pd.DataFrame:
    benchmark_periods = _periods(benchmark_returns, development_end, validation_end)
    records = []
    for period, strategy_values in strategy_periods.items():
        records.append(
            {
                "period": period,
                **market_regression(strategy_values, benchmark_periods[period], hac_lags),
            }
        )
    return pd.DataFrame.from_records(records).set_index("period")


def _cost_sensitivity(
    prices: pd.DataFrame,
    target_weights: pd.DataFrame,
    cost_values: list[float],
    annualization: int,
    validation_end: str,
) -> pd.DataFrame:
    records = []
    for cost_bps in cost_values:
        result = run_monthly_backtest(prices, target_weights, cost_bps)
        periods = {
            "holdout": result.net_returns.loc[result.net_returns.index > pd.Timestamp(validation_end)],
            "full": result.net_returns,
        }
        for period, returns in periods.items():
            records.append(
                {
                    "transaction_cost_bps": cost_bps,
                    "period": period,
                    **performance_summary(returns, annualization),
                }
            )
    return pd.DataFrame.from_records(records).set_index(["transaction_cost_bps", "period"])


def run_from_config(config_path: str | Path, rebuild_data: bool = False) -> Path:
    config_path = Path(config_path).resolve()
    with config_path.open(encoding="utf-8") as handle:
        config = json.load(handle)

    data_config = config["data"]
    price_path = _resolve(data_config["price_file"])
    if rebuild_data:
        tickers = [data_config["benchmark"], *data_config["assets"]]
        combine_raw_yahoo_blocks(PROJECT_ROOT / "data" / "raw", tickers, price_path)
    prices = load_monthly_price_csv(price_path)

    benchmark = data_config["benchmark"]
    assets = data_config["assets"]
    expected_columns = [benchmark, *assets]
    if set(prices.columns) != set(expected_columns):
        raise ValueError("price columns do not match the configured benchmark and assets")
    prices = prices.loc[:, expected_columns]
    asset_prices = prices.loc[:, assets]

    signal_config = config["signal"].copy()
    top_n = signal_config.pop("top_n")
    scores = momentum_scores(asset_prices, **signal_config)
    target_weights = top_n_weights(scores, top_n)
    portfolio_config = config["portfolio"]
    result = run_monthly_backtest(
        asset_prices,
        target_weights,
        portfolio_config["transaction_cost_bps"],
    )
    benchmark_returns = prices[benchmark].pct_change(fill_method=None).reindex(result.net_returns.index)
    benchmark_returns.name = "SPY_return"

    evaluation = config["evaluation"]
    annualization = portfolio_config["annualization"]
    performance, strategy_periods = _performance_table(
        result,
        benchmark_returns,
        annualization,
        evaluation["development_end"],
        evaluation["validation_end"],
    )
    regressions = _regression_table(
        strategy_periods,
        benchmark_returns,
        evaluation["development_end"],
        evaluation["validation_end"],
        evaluation["regression_hac_lags"],
    )
    sensitivity = _cost_sensitivity(
        asset_prices,
        target_weights,
        evaluation["cost_sensitivity_bps"],
        annualization,
        evaluation["validation_end"],
    )

    output_dir = _resolve(config["output_dir"])
    output_dir.mkdir(parents=True, exist_ok=True)
    monthly = pd.concat(
        [result.gross_returns, result.net_returns, result.transaction_costs, result.turnover, benchmark_returns],
        axis=1,
    )
    monthly.index.name = "date"
    monthly.to_csv(output_dir / "monthly_results.csv", float_format="%.10f")
    scores.to_csv(output_dir / "momentum_scores.csv", float_format="%.10f")
    target_weights.to_csv(output_dir / "target_weights.csv", float_format="%.10f")
    performance.to_csv(output_dir / "performance.csv", float_format="%.10f")
    regressions.to_csv(output_dir / "market_regressions.csv", float_format="%.10f")
    sensitivity.to_csv(output_dir / "cost_sensitivity.csv", float_format="%.10f")

    annual = pd.concat([result.net_returns, benchmark_returns], axis=1).groupby(
        lambda date: date.year
    ).apply(lambda values: (1.0 + values).prod() - 1.0)
    annual.index.name = "year"
    annual.to_csv(output_dir / "annual_returns.csv", float_format="%.10f")

    selection_counts = result.executed_weights.gt(0).sum().sort_values(ascending=False).rename("months_selected")
    selection_counts.to_csv(output_dir / "selection_counts.csv")

    with (output_dir / "config_snapshot.json").open("w", encoding="utf-8") as handle:
        json.dump(config, handle, indent=2)
        handle.write("\n")
    data_summary = {
        "price_file": data_config["price_file"],
        "price_file_sha256": sha256(price_path.read_bytes()).hexdigest(),
        "months": len(prices),
        "instruments": len(prices.columns),
        "first_price_month": prices.index.min().strftime("%Y-%m-%d"),
        "last_price_month": prices.index.max().strftime("%Y-%m-%d"),
        "first_return_month": result.net_returns.index.min().strftime("%Y-%m-%d"),
        "last_return_month": result.net_returns.index.max().strftime("%Y-%m-%d"),
    }
    with (output_dir / "data_summary.json").open("w", encoding="utf-8") as handle:
        json.dump(data_summary, handle, indent=2)
        handle.write("\n")

    figures = {"Momentum net": result.net_returns, "SPY": benchmark_returns}
    save_equity_figure(figures, output_dir / "equity_curves.png", evaluation["development_end"], evaluation["validation_end"])
    save_drawdown_figure(figures, output_dir / "drawdowns.png", evaluation["development_end"], evaluation["validation_end"])
    save_rolling_return_figure(figures, output_dir / "rolling_12m_returns.png", evaluation["development_end"], evaluation["validation_end"])

    print(performance[["annualized_return", "annualized_volatility", "sharpe_ratio", "max_drawdown"]].round(4))
    print("\nMarket regression (alpha and beta):")
    print(regressions[["alpha_annualized_arithmetic", "alpha_t_stat", "alpha_p_value", "beta", "r_squared"]].round(4))
    print(f"\nSaved research outputs to: {output_dir}")
    return output_dir


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, help="path to a JSON research configuration")
    parser.add_argument("--rebuild-data", action="store_true", help="rebuild the processed panel from local raw Yahoo blocks")
    arguments = parser.parse_args()
    run_from_config(arguments.config, arguments.rebuild_data)


if __name__ == "__main__":
    main()
