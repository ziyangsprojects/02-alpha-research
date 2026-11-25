# Data Snapshot

## Source and coverage

- Source: Yahoo Finance historical-price data, accessed through the installed Yahoo Finance data connector on 2026-11-25.
- Source website: https://finance.yahoo.com/
- Instruments: SPY, XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY.
- Fixed historical window: January 2010 through December 2024.
- Frequency: monthly bars retrieved with `interval=1mo`.
- Field used: `Close`, as returned by the connector. The extract contains adjusted OHLC values plus separate dividend and split columns; vendor adjustment methodology can change and is not independently reconstructed here.
- Currency supplied by the source: USD.
- Final panel: 180 months × 10 instruments, with no missing prices.

The connector limits requests to two years. Eighty raw CSV blocks were therefore retrieved, consolidated, and checked for conflicting duplicate months. Raw files remain local and are excluded from Git. `raw_file_manifest.csv` records each raw filename, row count, and SHA-256 hash.

## Date convention

Source timestamps identify the start of each monthly bar. They are converted to calendar month-end labels in the processed panel. A return labeled month t is the close-to-close return from the preceding monthly bar to month t.

## Research caveats

- The nine sector ETFs and benchmark were selected today, not through a historical point-in-time selection algorithm. This creates selection and survivorship-bias risk.
- The fixed ETF set is small and sector-based; results should not be generalized to individual equities or all cross-sectional momentum strategies.
- Historical vendor data can be revised. The processed CSV is the analysis snapshot used for all committed results.
- Monthly close prices do not model bid-ask spreads, liquidity, market impact, or executable closing auctions.
- Data are third-party market data. Check relevant usage terms before redistributing larger raw datasets or using them commercially.
