# Detailed Result Notes

## Full-period economics

Over 167 invested months, the strategy's total net return is 320.96%, compared with 488.46% for SPY. These figures correspond to growth factors of approximately 4.21 and 5.88, respectively. Annualized net return is 10.88% for the strategy and 13.58% for SPY.

The strategy's Sharpe ratio is 0.80 versus 0.97 for SPY. Maximum drawdowns are similar over the full period: -23.50% and -23.93%. Average monthly strategy turnover is 0.427, and arithmetic monthly cost deductions sum to approximately 7.12 percentage points over the full run.

## Temporal stability

### Development: February 2011–December 2018

- Annualized return: 7.33% versus 10.99% for SPY.
- Maximum drawdown: -23.50% versus -16.22%.
- Annualized alpha: -2.90%, p = 0.137.
- Interpretation: weaker absolute and risk-adjusted performance, with no evidence of positive market-adjusted alpha.

### Validation: 2019–2021

- Annualized return: 21.66% versus 25.97% for SPY.
- Maximum drawdown: -15.94% versus -19.45%.
- Annualized alpha: +1.87%, p = 0.402.
- Interpretation: strong absolute returns, lower drawdown, but continued SPY underperformance and no significant alpha.

### Holdout: 2022–2024

- Annualized return: 10.11% versus 8.84% for SPY.
- Maximum drawdown: -13.04% versus -23.93%.
- Annualized alpha: +2.63%, p = 0.709.
- Interpretation: better return and drawdown, but the alpha estimate is highly uncertain. The holdout contains only 36 months.

## Calendar-year returns

| Year | Momentum net | SPY |
|---|---:|---:|
| 2011* | -4.98% | -0.43% |
| 2012 | 6.82% | 15.99% |
| 2013 | 37.99% | 32.31% |
| 2014 | 10.33% | 13.46% |
| 2015 | 1.44% | 1.23% |
| 2016 | 4.99% | 12.00% |
| 2017 | 15.47% | 21.71% |
| 2018 | -7.87% | -4.57% |
| 2019 | 25.02% | 31.22% |
| 2020 | 17.14% | 18.33% |
| 2021 | 22.96% | 28.73% |
| 2022 | 9.09% | -18.18% |
| 2023 | 10.33% | 26.18% |
| 2024 | 10.93% | 24.89% |

*2011 starts in February.

The positive 2022 return during a negative SPY year drives much of the holdout advantage. The following two years show substantial underperformance. A robust conclusion should therefore not be based only on the aggregate holdout return.

## Regression estimates

| Period | Monthly alpha | Annualized alpha | Alpha SE (monthly, HAC) | t-stat | p-value | Beta | R² |
|---|---:|---:|---:|---:|---:|---:|---:|
| Development | -0.241% | -2.90% | 0.161% | -1.50 | 0.137 | 0.97 | 0.80 |
| Validation | +0.156% | +1.87% | 0.184% | 0.85 | 0.402 | 0.76 | 0.82 |
| Holdout | +0.219% | +2.63% | 0.581% | 0.38 | 0.709 | 0.87 | 0.69 |
| Full | -0.054% | -0.65% | 0.178% | -0.30 | 0.762 | 0.87 | 0.76 |

The holdout alpha standard error is much larger than in the full sample. This illustrates why an economically interesting point estimate can still be statistically unreliable.

A p-value of 0.762 does not prove zero alpha. It indicates that the observed full-sample intercept is entirely compatible with substantial sampling uncertainty under the fitted model. Model misspecification and research-selection effects can further weaken inference.

## Cost sensitivity

| Cost per unit turnover | Period | Annualized return | Sharpe | Max drawdown |
|---|---|---:|---:|---:|
| 0 bps | Full | 11.45% | 0.83 | -23.39% |
| 10 bps | Full | 10.88% | 0.80 | -23.50% |
| 25 bps | Full | 10.04% | 0.74 | -23.66% |
| 0 bps | Holdout | 10.63% | 0.64 | -12.84% |
| 10 bps | Holdout | 10.11% | 0.62 | -13.04% |
| 25 bps | Holdout | 9.35% | 0.58 | -13.33% |

Costs reduce performance monotonically, as expected. They do not change the central research conclusion.

## Sector selection frequency

| ETF | Months held |
|---|---:|
| XLK | 92 |
| XLY | 72 |
| XLV | 62 |
| XLI | 54 |
| XLU | 53 |
| XLP | 48 |
| XLF | 47 |
| XLE | 43 |
| XLB | 30 |

Every count is out of 167 invested months. Multiple ETFs can be held simultaneously. XLK's frequent selection shows that backtest performance can be tied to particular sector regimes rather than a uniformly diversified effect.

## Defensible conclusion

The project demonstrates a reproducible empirical research process. The fixed strategy generates positive historical returns and an interesting 2022 episode, but it underperforms SPY overall and provides no statistically reliable full-sample or holdout market-adjusted alpha. The most appropriate next step is broader, pre-specified research—not stronger performance claims.
