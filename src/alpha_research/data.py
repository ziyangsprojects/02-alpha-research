"""Monthly ETF price ingestion, validation, and raw-block consolidation."""

from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd


def validate_monthly_prices(prices: pd.DataFrame) -> pd.DataFrame:
    """Validate a complete wide matrix of positive monthly close prices."""
    if not isinstance(prices, pd.DataFrame):
        raise TypeError("prices must be a pandas DataFrame")
    if not isinstance(prices.index, pd.DatetimeIndex):
        raise TypeError("prices index must be a DatetimeIndex")
    if len(prices) < 13 or prices.shape[1] < 2:
        raise ValueError("prices need at least 13 months and two columns")
    if prices.index.has_duplicates or prices.columns.has_duplicates:
        raise ValueError("duplicate dates or asset columns are not allowed")

    validated = prices.sort_index().copy().astype(float)
    values = validated.to_numpy()
    if not np.isfinite(values).all():
        raise ValueError("prices contain missing or infinite values")
    if (values <= 0).any():
        raise ValueError("prices must be strictly positive")
    month_periods = validated.index.to_period("M")
    if month_periods.has_duplicates:
        raise ValueError("prices contain duplicate months")
    return validated


def load_monthly_price_csv(path: str | Path) -> pd.DataFrame:
    """Load a processed wide monthly price CSV with a `date` column."""
    price_path = Path(path)
    if not price_path.exists():
        raise FileNotFoundError(f"processed price file not found: {price_path}")
    frame = pd.read_csv(price_path)
    if "date" not in frame.columns:
        raise ValueError("processed price CSV must contain a 'date' column")
    frame["date"] = pd.to_datetime(frame["date"], errors="raise")
    return validate_monthly_prices(frame.set_index("date"))


def combine_raw_yahoo_blocks(
    raw_directory: str | Path,
    tickers: list[str],
    output_path: str | Path,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Combine two-year Yahoo CSV blocks into one monthly close-price panel.

    Raw timestamps identify the start of each monthly bar. They are converted to
    calendar month-end labels. Duplicate downloads are allowed only when their
    close values agree. A SHA-256 manifest preserves raw-file provenance.
    """
    raw_directory = Path(raw_directory)
    output_path = Path(output_path)
    series_list = []
    manifest_records = []

    for ticker in tickers:
        files = sorted(raw_directory.glob(f"{ticker}_*.csv"))
        if not files:
            raise FileNotFoundError(f"no raw blocks found for {ticker}")
        ticker_frames = []
        for file_path in files:
            frame = pd.read_csv(file_path)
            required = {"Date", "Close"}
            if not required.issubset(frame.columns):
                raise ValueError(f"{file_path.name} lacks Date or Close columns")
            frame = frame.loc[:, ["Date", "Close"]].copy()
            frame["month"] = (
                pd.to_datetime(frame["Date"], utc=True, errors="raise")
                .dt.tz_localize(None)
                .dt.to_period("M")
            )
            ticker_frames.append(frame)
            manifest_records.append(
                {
                    "ticker": ticker,
                    "file": file_path.name,
                    "rows": len(frame),
                    "sha256": sha256(file_path.read_bytes()).hexdigest(),
                }
            )

        combined = pd.concat(ticker_frames, ignore_index=True)
        conflicting = combined.groupby("month")["Close"].nunique() > 1
        if conflicting.any():
            raise ValueError(f"conflicting duplicate monthly closes for {ticker}")
        combined = combined.drop_duplicates("month", keep="first")
        close = combined.set_index("month")["Close"].sort_index()
        close.index = close.index.to_timestamp("M")
        close.name = ticker
        series_list.append(close)

    prices = pd.concat(series_list, axis=1)
    prices = prices.loc[
        (prices.index >= "2010-01-01") & (prices.index <= "2024-12-31")
    ]
    prices = validate_monthly_prices(prices)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    prices.index.name = "date"
    prices.to_csv(output_path, float_format="%.10f")

    manifest = pd.DataFrame.from_records(manifest_records)
    manifest.to_csv(output_path.parent / "raw_file_manifest.csv", index=False)
    return prices, manifest
