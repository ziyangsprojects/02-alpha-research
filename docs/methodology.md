# Research Methodology

## 1. Cross-sectional momentum

At each month-end \(t\), all nine sector ETFs are ranked by past price momentum. The default score is:

\[
M_{i,t} = \frac{P_{i,t-1}}{P_{i,t-12}} - 1.
\]

The current month \(t\) is excluded. Although the configuration is called “12-1,” the exact index convention matters: the numerator is the close one month before rebalance and the denominator is the close twelve months before rebalance.

This is **cross-sectional** momentum because assets are ranked against each other. It differs from time-series momentum, where each asset is typically evaluated against its own history or a cash threshold.

## 2. Portfolio formation

The three highest non-missing scores receive equal target weights of one third. All other assets receive zero. Ties are resolved deterministically by column order using pandas `rank(method="first")`.

A target formed at month-end \(t\) earns the close-to-close return ending at month-end \(t+1\). Because the default signal uses prices only through \(t-1\), all signal inputs are known before the rebalance close at \(t\). The first invested return is February 2011; earlier warm-up returns are removed.

## 3. Monthly accounting and costs

For starting weights \(w_{i,t-1}\) and monthly asset returns \(r_{i,t}\):

\[
R^{gross}_t = \sum_i w_{i,t-1}r_{i,t}.
\]

Before the next target trade, weights drift to:

\[
\widetilde{w}_{i,t} =
\frac{w_{i,t-1}(1+r_{i,t})}{1+R^{gross}_t}.
\]

One-way asset turnover for the next target is:

\[
T_{t+1} = \sum_i |w_{i,t}-\widetilde{w}_{i,t}|.
\]

At a cost rate \(c\), net return is:

\[
R^{net}_t = R^{gross}_t-cT_t.
\]

The base rate is 10 basis points, or 0.001. Initial entry is charged; final liquidation is not. The model is additive and does not maintain a full cash ledger.

## 4. Evaluation periods

| Period | Months |
|---|---|
| Development | February 2011–December 2018 |
| Validation | January 2019–December 2021 |
| Holdout | January 2022–December 2024 |
| Full | February 2011–December 2024 |

No parameters were tuned. The labels therefore describe temporal stability rather than a complete model-selection protocol. After inspecting the holdout, it is no longer untouched for future strategy revisions.

## 5. Performance statistics

Monthly returns are compounded geometrically. Annualized return uses \(A=12\):

\[
R_{annual} = \left[\prod_t(1+R_t)\right]^{12/n}-1.
\]

Annualized volatility is the sample monthly standard deviation multiplied by \(\sqrt{12}\). Sharpe uses a zero risk-free rate and the same annualization. Drawdown compares current wealth with its prior running peak, including initial capital. Positive-month ratio is the fraction of monthly returns above zero.

## 6. Market regression

For each evaluation window, the project estimates:

\[
R^{strategy}_t = \alpha + \beta R^{SPY}_t + \varepsilon_t.
\]

- \(\alpha\) is the average monthly return not explained by the fitted market exposure.
- \(\beta\) measures sensitivity to SPY returns.
- Annualized alpha is reported as \(12\hat\alpha\), an arithmetic annualization.
- R² is the fraction of sample return variance explained by the fitted market term.

A positive total return does not imply positive alpha, and positive alpha in one subperiod does not establish persistence.

## 7. Newey-West standard errors

Monthly residuals may be heteroskedastic or autocorrelated. The project uses a Newey-West heteroskedasticity-and-autocorrelation-consistent covariance matrix with five lags and Bartlett weights:

\[
w_l = 1-\frac{l}{L+1}.
\]

If \(X\) contains an intercept and SPY returns and \(e_t\) are OLS residuals, define \(u_t=X_t e_t\). The meat matrix is:

\[
S = \sum_t u_tu_t' + \sum_{l=1}^{L}w_l\sum_{t=l+1}^{n}(u_tu_{t-l}'+u_{t-l}u_t').
\]

The covariance estimate is \((X'X)^{-1}S(X'X)^{-1}\), multiplied by the finite-sample factor \(n/(n-k)\). P-values use a t distribution with \(n-k\) degrees of freedom. They remain approximate, particularly with only 36 observations.

The reported beta p-value tests beta = 0. It does not test whether beta differs from one.

## 8. Cost sensitivity

The complete accounting run is repeated at 0, 10, and 25 bps. This is a sensitivity analysis, not a search for the most attractive cost assumption. All other inputs remain fixed.

## 9. Reproducibility

The processed 180-by-10 price panel is committed. Raw downloads are excluded but represented by a manifest containing filenames, row counts, and SHA-256 hashes. Each analysis run saves its JSON configuration and a SHA-256 hash of the processed price file alongside all tables and figures.
