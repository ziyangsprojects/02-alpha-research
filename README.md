# Cross-Sectional Momentum Alpha Research

An empirical Python research project evaluating a monthly **12-1 cross-sectional momentum strategy** across nine US sector ETFs. The project combines historical data, top-3 portfolio selection, drift-aware transaction costs, SPY benchmarking, temporal evaluation, and market regressions with Newey-West standard errors.

> **Research conclusion:** The strategy is profitable in this fixed sample but does **not** generate statistically significant market-adjusted alpha over the full period. It underperforms SPY overall and only outperforms in the 2022–2024 holdout, largely because of its positive 2022 return. The results do not establish a robust or deployable alpha source.

## Research question

Does buying the three sector ETFs with the strongest 12-1 price momentum produce attractive net returns and statistically reliable alpha after accounting for SPY exposure and rebalancing costs?

## Data and experiment

- Monthly Yahoo Finance close data, fixed January 2010–December 2024 snapshot
- Assets: XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY
- Benchmark: SPY
- Signal at month t: `P[t-1] / P[t-12] - 1`, excluding the current month
- Portfolio: equal weight in the three highest-ranked ETFs, rebalanced monthly
- Base transaction costs: 10 bps times one-way asset turnover
- Evaluated returns: February 2011–December 2024, 167 monthly observations
- Temporal windows: development through 2018, validation 2019–2021, holdout 2022–2024
- No parameter or seed optimization

The processed snapshot and raw-file SHA-256 manifest are included, so the analysis runs offline. See [the data documentation](data/processed/README.md).

## Performance results

| Period | Series | Annualized return | Volatility | Sharpe | Max drawdown |
|---|---|---:|---:|---:|---:|
| Development | Momentum net | 7.33% | 12.32% | 0.64 | -23.50% |
| Development | SPY | 10.99% | 11.41% | 0.97 | -16.22% |
| Validation | Momentum net | 21.66% | 14.66% | 1.42 | -15.94% |
| Validation | SPY | 25.97% | 17.35% | 1.43 | -19.45% |
| Holdout | Momentum net | 10.11% | 18.26% | 0.62 | -13.04% |
| Holdout | SPY | 8.84% | 17.42% | 0.57 | -23.93% |
| Full | Momentum net | 10.88% | 14.28% | 0.80 | -23.50% |
| Full | SPY | 13.58% | 14.28% | 0.97 | -23.93% |

## Market-adjusted alpha

The regression uses monthly strategy returns against SPY returns with a five-lag Newey-West covariance estimate. Annualized alpha is twelve times the monthly intercept.

| Period | Annualized alpha | Alpha t-stat | p-value | Beta | R² |
|---|---:|---:|---:|---:|---:|
| Development | -2.90% | -1.50 | 0.137 | 0.97 | 0.80 |
| Validation | +1.87% | 0.85 | 0.402 | 0.76 | 0.82 |
| Holdout | +2.63% | 0.38 | 0.709 | 0.87 | 0.69 |
| Full | -0.65% | -0.30 | 0.762 | 0.87 | 0.76 |

No alpha estimate is statistically significant at conventional levels. This does not prove that alpha is exactly zero; it means the sample does not provide reliable evidence for a nonzero intercept. Holdout estimates are especially uncertain because they use only 36 monthly observations.

![Cumulative performance](reports/momentum_12_1/equity_curves.png)

![Drawdowns](reports/momentum_12_1/drawdowns.png)

![Rolling 12-month returns](reports/momentum_12_1/rolling_12m_returns.png)

## Important observations

1. Momentum underperforms SPY in development and validation but outperforms in the holdout.
2. The strategy gains 9.09% in 2022 while SPY loses 18.18%. In 2023 and 2024, the strategy again trails SPY by a wide margin.
3. Full-sample annualized alpha is slightly negative and statistically insignificant.
4. Full-sample annualized return declines from 11.45% with zero costs to 10.88% at 10 bps and 10.04% at 25 bps.
5. XLK is the most frequently held sector, appearing in 92 of 167 invested months. Concentration in recent winners can create substantial sector exposure.

See [the detailed result notes](docs/results.md) before drawing conclusions.

## Quickstart

Requires Python 3.10 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
PYTHONPATH=src python -m alpha_research.cli --config configs/momentum_12_1.json
```

Run the tests:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

To rebuild the processed panel from local raw Yahoo blocks, if those ignored files are available:

```bash
PYTHONPATH=src python -m alpha_research.cli --config configs/momentum_12_1.json --rebuild-data
```

An editable installation is also supported:

```bash
python -m pip install -e .
python -m alpha_research.cli --config configs/momentum_12_1.json
python -m unittest discover -s tests -v
```

## Repository structure

```text
02-alpha-research/
├── configs/momentum_12_1.json
├── data/processed/
│   ├── monthly_etf_close_2010_2024.csv
│   ├── raw_file_manifest.csv
│   └── README.md
├── docs/
│   ├── limitations.md
│   ├── methodology.md
│   └── results.md
├── reports/momentum_12_1/
├── src/alpha_research/
│   ├── cli.py
│   ├── data.py
│   ├── metrics.py
│   ├── portfolio.py
│   ├── regression.py
│   ├── reporting.py
│   └── signals.py
├── tests/
├── CV_BULLETS.md
├── INTERVIEW_PREP.md
└── LEARNING_NOTES.md
```

## Main limitations

- Nine currently selected sector ETFs are not a point-in-time investment universe.
- Monthly data hide intra-month execution, liquidity, spread, and market-impact effects.
- Only one signal specification and one benchmark are analyzed.
- Thirty-six validation and thirty-six holdout months provide limited statistical power.
- HAC inference is approximate and does not correct for every possible research or multiple-testing choice.
- The holdout has been inspected; it should not now be reused as an untouched evaluation set for further strategy selection.

See [all limitations and validity threats](docs/limitations.md).

## Next research steps

1. Expand to a broader point-in-time universe with explicit inclusion and delisting rules.
2. Add volatility scaling and concentration constraints before changing the signal.
3. Evaluate alternative benchmarks and factor exposures.
4. Define all parameter choices on training data, use walk-forward validation, and reserve a new untouched period.
5. Use daily execution data with explicit spread and slippage assumptions.

This is historical educational research, not investment advice.
