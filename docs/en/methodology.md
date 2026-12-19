# Methodology and model specification

[简体中文](../zh-CN/methodology.md) · [Research paper](research-note.md)

## 1. Design and relationship to prior research

The study uses a two-company comparative design. Annual accounting metrics describe realized financial patterns; quarterly observations describe a separate sample of joint equity behavior; normalized dividend scenarios isolate valuation assumptions. We do not combine the layers into a regression or interpret them as a statistically identified causal system.

The portfolio component follows the covariance logic of [Markowitz (1952)](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x). Its focus on allocation sensitivity is motivated by the distinction between population optimization and estimation error discussed by [DeMiguel, Garlappi, and Uppal (2009)](https://doi.org/10.1093/rfs/hhm075). The present two-stock, eight-quarter exercise is not a replication of their broader study and does not claim that equal weighting generally dominates optimization. Those papers establish the research context; the results here come from the included inputs and code.

## 2. Financial-statement construction

Let $S_{i,t}$ denote revenue for firm $i$ in year $t$. Reported monetary amounts remain in the original currency. We calculate the revenue index $I_{i,t}=100S_{i,t}/S_{i,2021}$, annual growth $S_{i,t}/S_{i,t-1}-1$, and the two-year compound growth rate $(S_{i,2023}/S_{i,2021})^{1/2}-1$. Growth is reported in percent. An index of 165 means a 65% cumulative increase from the base year, not a 165% growth rate.

The denominator for gross margin, research intensity, net margin, operating cash-flow margin, and tangible capex intensity is the same year's revenue. Gross profit is revenue less cost of sales. Cash conversion is operating cash flow divided by net income; cash coverage of tangible reinvestment is operating cash flow divided by tangible capex. Neither ratio is an estimate of equity return.

The constructed cash measure is operating cash flow less purchases of property, plant, and equipment. It is deliberately named literally. It is not labelled free cash flow to equity, because it does not comprehensively model net borrowing, acquisitions, intangible investment, lease treatment, or financing distributions. It also does not overwrite company-defined free cash flow. Accounting classifications and transaction timing can already affect CFO, so the subtraction should not be interpreted as neutralizing those effects.

All three years for each firm are taken from its 2023 filing. Lilly's 2021 R&D entry is 6,930.7 million USD in that vintage; a value from a differently presented historical database must not silently replace it. Its acquired IPR&D remains a separate column. Novo Nordisk's corresponding column is missing, not zero: no directly comparable expense line is asserted. IFRS versus US GAAP and portfolio differences remain material to interpretation.

## 3. Quarterly return measurement

For beginning price $P_{0,t}$, ending price $P_{1,t}$, and source cash-dividend amount $D_t$, the holding-period proxy is $R_t=(P_{1,t}-P_{0,t}+D_t)/P_{0,t}$. The arithmetic denominator represents the capital exposed during the stated period. We preserve reported source returns beside recomputed values so that a correction changes the derived quantity rather than the observation.

The eight observations are aligned by quarter. The sample mean is $\bar R_i=\sum_tR_{i,t}/n$, sample variance uses $n-1$, and sample covariance uses the same paired observations and denominator. The Pearson correlation is the covariance divided by the product of sample standard deviations. No variance is inferred from the dispersion of CAPM model outputs.

Opening prices differ from previous quarter closing prices. The series therefore omits some inter-quarter price changes if treated as a continuously invested portfolio. The [market comparison](references.md) shows a different NVO dividend schedule and two material price differences. We accordingly report mean and dispersion of the quarterly proxies, not compounded wealth, annualized performance, or a verified total-return backtest. NVO's ADR split on 20 September 2023 is documented by the [issuer](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=166312).

## 4. Two-stage valuation and terminal conditions

Dividends grow at $g_H$ for $N=5$ years and at $g_T$ thereafter. We discount end-of-year distributions at an annual required return $r$. The terminal value is placed at time $N$ using the first stable-period dividend $D_{N+1}=D_0(1+g_H)^N(1+g_T)$. This avoids shifting the terminal value forward or using the wrong dividend in the perpetuity.

The terminal contribution is

$$
PV_T=\frac{D_0(1+g_H)^N(1+g_T)}{(r-g_T)(1+r)^N},\qquad r>g_T.
$$

The total is the explicit dividend present value plus $PV_T$; terminal share is $PV_T/P_0$. Valid inputs require positive current dividend, growth rates above -100%, positive integer $N$, and a discount rate greater than terminal growth. The implementation rejects an inadmissible terminal domain rather than returning a negative fair value.

The core 27 scenarios use $g_H\in\{8\%,15\%,22\%\}$, $r\in\{8\%,10\%,12\%\}$, and $g_T\in\{2\%,3\%,4\%\}$. The valuation heatmap separately uses a denser rate/terminal-growth display at fixed early growth, while the decomposition figure adds selected one-factor shocks. The 27-row CSV is the core design. All 25 heatmap cells and four selected decompositions are separately exported as `valuation_heatmap.csv` and `valuation_decomposition.csv`; every cell uses the same tested function.

Normalization sets $D_0=1$. Therefore $P_0$ is a multiple of the current dividend, not a currency amount. A company price target would require an independently validated dividend and payout model. A change in a growth input here does not automatically revise the reinvestment needed to generate it; the exercise is comparative statics, not a full forecast.

## 5. Discount-rate sensitivity

We define a local duration-like sensitivity

$$
\mathcal D_r=-\frac{1}{P(r)}\frac{\partial P(r)}{\partial r}
\approx\frac{P(r-h)-P(r+h)}{2hP(r)},\qquad h=0.0001.
$$

The perturbation is one basis point on either side, with dividends and growth unchanged. For the base scenario this gives approximately 15.03 years. It is a property of the specified cash-flow model. It neither measures an observed firm's market duration nor implies a guaranteed linear response to large yield changes. The 100 bp stress is calculated directly from the nonlinear model and yields a 13.14% decline, rather than substituting the local derivative as an exact result.

The required equity return is not a Treasury yield. A Treasury-rate movement would translate into $r$ only under an additional assumption about risk premia and exposures. DGS10 is an annualized ten-year Treasury yield with daily observations ([FRED metadata](https://fred.stlouisfed.org/series/DGS10)); its observation frequency does not change its quotation horizon. We do not use the legacy CAPM outputs to calibrate this model.

## 6. Portfolio covariance and reference allocations

For NVO weight $w$ and LLY weight $1-w$, portfolio returns are computed at fixed beginning-of-quarter weights. Portfolio variance is calculated from both the weighted series and the covariance expression; the agreement is checked numerically. There are no leverage or short positions, and no costs or taxes are modelled.

The reference allocations are 50/50 and 80/20. They are interpretable comparison points rather than fitted preferences. The unconstrained two-asset minimum-variance weight in NVO is

$$
w^*=\frac{s_L^2-s_{NL}}{s_N^2+s_L^2-2s_{NL}}.
$$

The implementation clips $w^*$ to $[0,1]$ for the long-only result. If the denominator is effectively zero because the two series have no distinguishable difference variance, it returns equal weight as a deterministic tie-break. The published baseline is not in this degenerate case. Mean returns do not enter the minimum-variance fit.

## 7. Stress and deletion diagnostics

Correlation stress holds standalone sample standard deviations fixed while setting correlation to 0, the sample estimate, 0.6, 0.9, or 1. It evaluates 50/50, 80/20, and the full-sample minimum-variance weight without reoptimizing each stress case. The resulting CSV has 15 rows. A reduction percentage is measured against the weighted average of standalone standard deviations:

$$
1-\frac{s_p}{w s_N+(1-w)s_L}.
$$

This is a volatility comparison, not a return improvement or performance fee saving. At perfect positive correlation it is zero, up to floating-point error. The exercise excludes changing volatility, nonlinear dependence, liquidity effects, and parameter uncertainty beyond the selected correlation values.

The deletion analysis omits each quarter in turn, estimates covariance from the remaining seven paired observations, and refits the minimum-variance weight. It also recomputes correlation and equal-weight volatility. Eight resulting ranges describe sensitivity to observation influence; they are not sampling confidence intervals, bootstrap distributions, or out-of-sample tests.

## 8. Verification and inferential boundaries

Eighteen tests cover the cash margin decomposition, return arithmetic, source denominator consistency, covariance identities, portfolio endpoints, admissible valuation domains, the one-stage/two-stage equivalence when growth rates match, terminal cash-flow timing, monotonicity in the required return, and filing-vintage arithmetic. Figures are generated from these functions and inspected visually.

The tests establish implementation behavior. Filing checks establish the annual input transcription against the identified statements. Neither validates the legacy market input history, a clinical forecast, or a causal claim. The research avoids Sharpe-ratio rankings, an efficient-frontier investment recommendation, and statistical significance claims because the available evidence does not support their required assumptions. Proposed extensions appear in the main paper.

## Exact cash margin decomposition

For each nonempty selection of years, let S, N, C and K denote the firm’s summed sales, net income, operating cash flow and tangible spending (positive outlay). Δ subtracts Lilly’s ratio from Novo Nordisk’s. The factor of 100 expresses contributions in percentage points.

$$
100\Delta[(C-K)/S]=100\Delta[N/S]+100\Delta[(C-N)/S]-100\Delta[K/S].
$$

Firm-specific denominators imply sales weights within each firm. Rescaling all three years of one firm by the same currency factor leaves the result unchanged. Year-specific exchange rates could alter the weights. Three years yield seven nonempty selections, including the discontinuous 2021 and 2023 pair. Overlapping selections measure sensitivity to inclusion and cannot support independent-sample inference. C−N aggregates all reconciling items and cannot isolate working capital.
