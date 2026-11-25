# Limitations and Threats to Validity

## 1. Universe selection and survivorship bias

The nine sector ETFs were selected because they are established and available today. They were not chosen by a point-in-time rule applied in each historical month. This can introduce selection and survivorship bias. A broader research universe would need explicit historical inclusion, exclusion, and delisting rules.

## 2. Small cross-section

Only nine risky assets are ranked. A top-3 portfolio therefore holds one third of the available sector universe. This is a concentrated sector-rotation strategy, not evidence for a general cross-sectional momentum effect across hundreds or thousands of securities.

## 3. Vendor data and adjustments

Yahoo Finance supplies the monthly close series used here. The processed file is fixed, but the vendor can revise historical data or adjustment methods. Corporate actions and distributions are not independently reconstructed. Raw files are preserved locally through hashes, while the processed snapshot guarantees the committed analysis remains reproducible.

## 4. Monthly close execution

The signal skips the current month, so its inputs are known before the rebalance close. Nevertheless, actual closing-auction execution, spreads, partial liquidity, and slippage are not modeled. Monthly bars also conceal intra-month risk and trading paths.

## 5. Simplified transaction costs

Costs are a fixed proportion of one-way asset turnover and are subtracted additively from monthly returns. There is no nonlinear market impact, cash ledger, tax model, or final liquidation charge. Cost sensitivity at 0, 10, and 25 bps does not cover every execution environment.

## 6. Limited statistical power

Validation and holdout each contain only 36 monthly observations. Alpha estimates can be large in economic terms while remaining statistically uncertain. HAC standard errors mitigate some heteroskedasticity and autocorrelation concerns but do not create more information or guarantee correct small-sample inference.

## 7. Single-factor model

SPY is the only explanatory return in the regression. Sector momentum may have exposure to other equity, style, macroeconomic, or volatility factors. A nonzero intercept in a one-factor model is not automatically exploitable economic alpha.

## 8. Benchmark comparability

SPY is a broad market benchmark, while the strategy rotates among three sectors. Their concentration and factor exposures differ. Additional benchmarks, including equal-weight sector exposure and risk-matched allocations, would help separate market exposure from selection effects.

## 9. Temporal labels are not a full model-selection protocol

No parameters were tuned before the reported run, but development, validation, and holdout have now all been inspected. The holdout must not be called untouched in subsequent revisions. Any further selection requires a new pre-specified evaluation process and ideally a new untouched period or dataset.

## 10. Multiple research choices

Even without a formal grid search, researchers make choices about assets, dates, signal definitions, benchmarks, costs, and presentation. If many such choices are tried informally and only attractive ones retained, reported p-values understate selection risk. A research log and pre-specified protocol are important.

## 11. No capacity or operational analysis

The project does not estimate executable capacity, trading constraints, operational failures, data latency, taxes, or portfolio-level risk limits. These are essential before any real deployment claim.

## Appropriate use

Use this repository to demonstrate empirical research structure, transparent limitations, portfolio accounting, and statistical inference. Do not use it alone to support claims of persistent alpha, future returns, or investment suitability.
