# Pharmaceutical Innovation and Equity Risk

## Growth quality, valuation duration, and portfolio resilience in Novo Nordisk and Eli Lilly

[简体中文](../zh-CN/research-note.md) · [Project overview](../../README.md) · [Methods](methodology.md)

**Research type:** comparative financial study with descriptive accounting evidence, a quarterly return panel, and model-based sensitivity analysis. **Accounting window:** 2021–2023. **Return window:** 2022–2023.

## Abstract

Pharmaceutical innovation can expand expected demand while simultaneously increasing reinvestment needs, valuation sensitivity, and exposure to common industry shocks. This study examines these tensions through Novo Nordisk and Eli Lilly. We combine financial-statement inputs checked against the companies' 2023 filings with a legacy quarterly return panel and a normalized two-stage dividend model. Three results emerge. First, business expansion followed different financial paths: revenue compound growth over 2021–2023 was 28.44% for Novo Nordisk and 9.77% for Lilly, while their 2023 research expense intensities were 13.97% and 27.29%, respectively. Second, a normalized valuation with five years of 15% dividend growth, 3% terminal growth, and a 10% required return places 76.25% of present value in the terminal component; increasing the required return by one percentage point reduces value by 13.14%. Third, diversification and allocation stability are distinct: an equal-weight quarterly proxy has lower sample volatility than either asset, yet the estimated minimum-variance NVO weight moves from 14.01% to 69.68% across single-quarter deletions. These findings support a joint analysis of growth quality, valuation duration, and covariance uncertainty. They do not establish causal effects, company target prices, or out-of-sample investment performance.

**Keywords:** pharmaceutical innovation; financial analysis; research intensity; equity duration; terminal value; covariance uncertainty; portfolio resilience.

## 1. Motivation: commercial opportunity is not a complete investment thesis

The diabetes and obesity treatment market provides a setting in which scientific development, commercialization, and investor expectations interact closely. A new indication may expand potential demand; achieving the associated sales requires access, manufacturing capacity, and reliable execution. The financial implications therefore extend beyond a sales growth forecast. Firms must finance research, absorb transaction-related charges, and commit capital before every expected benefit becomes distributable cash.

The study period includes three relevant milestones: US approval of Wegovy for chronic weight management in June 2021, Mounjaro for type 2 diabetes in May 2022, and Zepbound for chronic weight management in November 2023. These dates establish the commercial setting, not event-study estimates. Sources are the [Novo Nordisk announcement](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=62112), [FDA 2022 approvals register](https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2022), and [FDA Zepbound announcement](https://www.fda.gov/news-events/press-announcements/fda-approves-new-medication-chronic-weight-management).

A stock can benefit from a strong business franchise while remaining sensitive to discount rates or disappointment about the duration of growth. Similarly, two firms with related products can diversify realized returns while sharing a future regulatory or valuation shock. The research problem is to keep these different forms of exposure visible within one coherent framework.

## 2. Research questions and contribution

The first question concerns **growth quality**: how do revenue growth, research commitments, accounting earnings, and operating cash generation move together? A revenue-only comparison can miss the financing demands of an innovation cycle.

The second concerns **valuation duration**: how much of a growth-sensitive equity valuation depends on cash flows beyond the explicit forecast window, and how does that dependence affect sensitivity to required returns? A positive valuation estimate is less informative without its assumption exposure.

The third concerns **portfolio resilience**: does the observed covariance structure support diversification, and how stable are the allocation estimates to modest changes in the sample? A favorable sample risk calculation need not deliver a reliable precise weight.

The contribution is an integrated comparative design. The accounting analysis identifies differences in financial capacity, the valuation model isolates sensitivity to growth and discounting, and the portfolio diagnostics distinguish covariance benefits from estimation fragility. These are complementary analyses; the study does not statistically identify a causal chain from research spending to stock returns.

![Transmission framework](../../figures/research-framework.png)

*Figure 1. Analytical channels connecting innovation, financial capacity, valuation, and portfolio risk. Arrows are conceptual, not estimated causal effects.*

The portfolio design is situated in the covariance framework of [Markowitz (1952)](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x) and the literature on allocation estimation error represented by [DeMiguel, Garlappi, and Uppal (2009)](https://doi.org/10.1093/rfs/hhm075). Their work motivates the distinction between diversification and estimation stability; our small comparative design does not replicate their broader empirical tests.

## 3. Evidence and study design

The financial panel contains six company-year records from 2021 through 2023. Each company's 2023 filing supplies all three comparison years, reducing inconsistency from mixing report vintages. Novo Nordisk amounts are in DKK million under IFRS; Lilly amounts are in USD million under US GAAP. We compare within-company growth and dimensionless ratios, without converting monetary totals or claiming complete accounting equivalence. Inputs and statement locations are in the [source registry](../../data/source_registry.json).

The market panel contains eight quarterly opening-price, closing-price, and cash-dividend inputs for each US-listed security. It is reconstructed from the supplied research record, with reproducible arithmetic corrections documented in the [measurement appendix](corrections.md). Historical price adjustment and dividend-payment settings have not been independently reconstructed. Its outputs are consequently conditional return proxies, analytically separate from the filing-based accounting evidence.

The scenario layer contains 27 combinations of early dividend growth, terminal growth, and the required return; additional figures use explicitly labelled stress grids. Scenario values represent a standardized dividend stream with current dividend equal to one. No scenario is calibrated as a company-specific fair value. This separation permits substantive model analysis without assigning false precision to uncertain cash-flow inputs.

## 4. Growth quality and the financial capacity to sustain innovation

### 4.1 Revenue expansion and research commitments

Revenue increased from DKK 140,800 million to DKK 232,261 million for Novo Nordisk, and from USD 28,318.4 million to USD 34,124.1 million for Lilly. These imply two-year compound annual growth rates of 28.44% and 9.77%. In the same report vintage, research expense grew at 35.11% and 15.92% annually. The underlying accounts come from [Novo Nordisk's 2023 statements](https://www.sec.gov/Archives/edgar/data/353278/000162828024002635/nvo-20231231_d2.htm) and [Lilly's 2023 statements](https://www.sec.gov/Archives/edgar/data/59478/000005947824000065/lly-20231231.htm).

Both firms therefore increased research expense faster than reported revenue over this short interval. That result describes resource commitment, not measured research productivity. Research intensity can rise because spending expands, because revenue grows more slowly, or because portfolio composition changes. Higher expenditure alone does not establish a superior pipeline or a higher probability of future clinical success.

![Annual revenue, research intensity, net margin, and tangible capex for both firms, 2021–2023](../../figures/fundamentals.png)

*Figure 2. Revenue is indexed separately within each reporting currency. Expense and margin ratios preserve reported accounting treatments. Source: the companies' 2023 filings; calculations in `financial_metrics.csv`.*

### 4.2 Profitability and transaction-sensitive earnings

In 2023, Novo Nordisk's net margin was 36.03%, against 15.36% for Lilly. Lilly's revenue increased between 2022 and 2023 while its reported net income declined. Its filing separately identifies acquired in-process R&D charges of USD 3,799.8 million in 2023, compared with USD 908.5 million in 2022, alongside an increase in recurring R&D expense. These facts are consistent with acquisition and development commitments affecting short-run reported earnings. They do not isolate the causal contribution of each expense to the share price.

Keeping acquired IPR&D separate is essential. Treating that charge as interchangeable with recurring R&D would obscure the distinction between internally conducted research and acquired projects. Conversely, removing the charge automatically would understate the economic cost of obtaining development opportunities. The comparison retains reported net income and shows the separate line, rather than constructing an unsubstantiated adjusted earnings measure.

### 4.3 Cash generation and tangible reinvestment

| Metric, 2023 | Novo Nordisk | Eli Lilly |
|---|---:|---:|
| Gross profit / revenue | 84.60% | 79.25% |
| R&D expense / revenue | 13.97% | 27.29% |
| Net income / revenue | 36.03% | 15.36% |
| Operating cash flow / revenue | 46.89% | 12.43% |
| Tangible capex / revenue | 11.11% | 10.10% |
| Operating cash flow / tangible capex | 4.22× | 1.23× |

Operating cash flow relative to tangible capex offers one view of internally generated financing capacity. It is not a complete measure of distributable cash: acquisitions, intangible investments, leases, working-capital timing, tax classification, and financing commitments require separate examination. Novo Nordisk's report also notes timing effects in cash conversion, so its high ratio should not be assumed to persist indefinitely.

![Cash generation and reinvestment](../../figures/cashflow-quality.png)

*Figure 3. Reported earnings, operating cash flow, and tangible capex expressed relative to revenue. CFO less tangible capex is a narrow constructed measure, not FCFE or a harmonized version of either company's free cash flow.*

The analytical implication is a financing distinction rather than a stock-selection conclusion. Strong current cash generation can support growth commitments; a lower current cash surplus may accompany investment in future products. Assessing either requires the expected returns, timing, and risks of reinvestment. This study measures the accounting pattern without claiming to estimate those unobserved investment returns.

## 5. Valuation duration: the importance of distant cash flows

### 5.1 A two-stage specification

A perpetual dividend-growth model is poorly suited to an indefinitely elevated growth assumption. We instead separate five explicit high-growth years from a stable terminal phase:

$$
P_0=\sum_{t=1}^{N}\frac{D_0(1+g_H)^t}{(1+r)^t}
+\frac{D_0(1+g_H)^N(1+g_T)}{(r-g_T)(1+r)^N},\quad r>g_T.
$$

Here, $D_0$ is the current dividend, $g_H$ the early growth rate, $g_T$ the terminal rate, $r$ the required equity return, and $N$ the explicit horizon. All rates are annual and dividends are paid at year-end. The structure follows established dividend-discount principles; our numerical scenarios are newly computed ([OpenStax, dividend discount models](https://openstax.org/books/principles-finance/pages/11-2-dividend-discount-models-ddms)).

The base scenario sets $D_0=1$, $N=5$, $g_H=15\%$, $g_T=3\%$, and $r=10\%$. These are transparent assumptions selected to study model behavior, not estimates for either company. The normalized value is 24.10 times the current dividend, comprising 5.72 from the explicit stage and 18.38 from the discounted terminal component.

### 5.2 Terminal dependence and discount-rate exposure

| Normalized scenario | Value / current dividend | Interpretation |
|---|---:|---|
| Base | 24.10× | Five years of 15% growth, terminal growth 3%, required return 10% |
| Required return increases to 11% | 20.94× | Value decreases 13.14% |
| Terminal growth decreases to 2% | 21.65× | Value decreases 10.18% |

The terminal component accounts for 76.25% of base value. A local finite-difference calculation gives a discount-rate sensitivity of approximately 15.03 years, defined as $-P^{-1}\partial P/\partial r$ under fixed dividend-growth assumptions. This is a model sensitivity, not an empirically estimated stock duration or a bond's maturity.

![A labelled valuation heatmap and stacked scenario bars show terminal-value and discount-rate sensitivity](../../figures/valuation-regimes.png)

*Figure 4. Hypothetical two-stage dividend scenarios. The left panel varies terminal growth and required return while retaining 15% early growth; the right decomposes selected values. None is a company target price.*

This model explains why strong near-term sales growth is insufficient to determine valuation resilience. Two investments with similar current operating performance can carry different exposure to distant assumptions. It also clarifies why lowering growth without adjusting reinvestment or payout policy is a sensitivity experiment rather than a fully specified corporate forecast. A company-level model would need consistent earnings, investment, payout, and financing paths.

## 6. Realized return proxies and the scope for diversification

Quarterly returns are measured as $(P_1-P_0+D)/P_0$. The corrected panel gives mean quarterly proxies of 9.32% for NVO and 11.98% for LLY, with sample standard deviations of 12.98% and 13.41%. The paired sample correlation is 0.2031. These descriptive quantities do not establish a stable expected-return premium.

For NVO weight $w$, portfolio variance includes the covariance term:

$$
s_p^2=w^2s_N^2+(1-w)^2s_L^2+2w(1-w)s_Ns_L\rho.
$$

An equal-weight quarterly proxy has a sample standard deviation of 10.23%, while the 80% NVO / 20% LLY proxy has 11.24%. Both are below the standalone values. Shared industry exposure is therefore compatible with sample diversification. The covariance mechanism, rather than an industry label alone, determines the calculation ([OpenStax, multi-asset risk](https://openstax.org/books/principles-finance/pages/15-2-risk-and-return-to-multiple-assets)).

These combinations assume weights reset each quarter and exclude costs. Because opening and preceding closing prices differ and adjustment conventions remain unresolved, they are not a verified continuous investment backtest. Their value is to show how the supplied joint return behavior affects risk calculations.

## 7. Robustness: covariance benefits and estimation fragility

### 7.1 Correlation stress

Holding marginal sample volatilities fixed, we change correlation to examine dependence on the covariance regime. The equal-weight result changes as follows:

| Correlation assumption | Quarterly volatility | Reduction relative to weighted standalone volatility |
|---|---:|---:|
| 0.2031, observed in the input panel | 10.23% | 22.43% |
| 0.60, hypothetical stress | 11.80% | 10.55% |
| 0.90, hypothetical stress | 12.86% | 2.53% |

The comparison denominator is the weighted average of standalone standard deviations, not a benchmark portfolio or a return measure. The stress is intentionally narrow: it isolates correlation and does not also increase volatility or model a historical crisis. When common shocks increase both volatility and correlation, losses can be more severe than this exercise suggests.

### 7.2 Allocation instability

The long-only sample minimum-variance NVO weight is 52.08%. Re-estimating the covariance matrix after omitting each quarter moves that weight between 14.01% and 69.68%. Sample correlation likewise varies from -0.043 to 0.550. These are diagnostic ranges across eight deletion exercises, not confidence intervals.

![Correlation stress increases portfolio volatility; quarter deletions produce widely differing NVO weights](../../figures/portfolio-robustness.png)

*Figure 5. Left: covariance-regime stress with marginal volatilities fixed. Right: minimum-variance NVO allocations obtained after deleting the indicated quarter. Each deletion uses seven paired observations.*

The result separates two propositions. Diversification may reduce sample risk, while a highly precise estimated optimal allocation remains fragile. Covariance estimation alone is enough to generate this instability; introducing estimated means into a maximum-Sharpe or mean-variance problem would add another source of estimation risk. With this sample, it is more informative to report sensitivity than to present a sharply specified allocation as a general recommendation.

## 8. Discussion: connecting the three research layers

The findings support a layered interpretation of pharmaceutical equities. Financial statements reveal how business opportunity is translated into current earnings, research commitments, and cash. The valuation model shows how assumptions about future distributions can dominate present value even when the operating narrative is attractive. Portfolio analysis then asks how these exposures combine and whether estimated allocations survive perturbation.

Several tempting shortcuts fail. A higher R&D ratio does not automatically mean better innovation productivity. A higher accounting margin does not establish a cheaper stock. A lower historical correlation does not ensure protection against future common shocks. A sample minimum-variance weight is not an identified long-run optimum. The integrated framework is useful because it makes each of these inferential steps explicit.

The annual accounts and quarterly proxies are not merged into a regression. The windows, frequencies, currency bases, and evidence quality differ, and only two firms are included. A causal model would require a substantially broader identification design. The present contribution is therefore comparative interpretation and reproducible mechanism analysis, rather than an estimated structural model of innovation returns.

## 9. Limitations and research extensions

Financial-statement comparability is incomplete. The panel preserves IFRS and US GAAP classifications, separate acquired IPR&D, and reporting-currency growth. Three years cannot distinguish persistent advantages from cycle-specific timing. The 2023 report vintage is used consistently, but later restatements or reclassifications are outside this version.

Market evidence is more limited: there are eight quarterly proxies, and NVO's September 2023 ADR split requires consistent price, dividend, and per-share adjustments ([issuer split announcement](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=166312)). The legacy beta and CAPM values are not used as validated current estimates. No significance tests, forecasting accuracy, or historical crisis resilience are claimed.

Valuation scenarios hold payout behavior and growth rates fixed by construction. They do not estimate drug-level commercial success, patent expiry, reimbursement policy, or the link between investment and future distributions. A more complete company model would couple revenue, margins, reinvestment, cash-flow availability, and payout policy, with a documented terminal transition.

Three extensions follow directly: reconstruct daily total-return histories and corporate actions; develop an accounting-harmonized cash-flow valuation with transparent operating assumptions; and evaluate covariance or allocation methods over genuinely separate estimation and evaluation periods. A milestone-based event study could then examine clinical and regulatory announcements without retroactively attributing quarterly stock changes to selected news. These are proposed extensions, not completed findings.

## 10. Conclusion

Novo Nordisk and Eli Lilly illustrate why innovation-led equity analysis benefits from a joint study of growth quality, valuation duration, and portfolio resilience. Their reported accounts exhibit different reinvestment and cash-conversion patterns. A transparent two-stage model demonstrates substantial dependence on terminal assumptions and required returns. The return panel supports sample diversification while exposing considerable fragility in estimated optimal weights. The research outcome is a coherent analytical framework with reproducible evidence and explicit boundaries, rather than a single stock ranking detached from its assumptions.

## Research materials

The [methods supplement](methodology.md) defines every implemented calculation. The [industry framework](industry-framework.md) develops the economic channels; the [data guide](data-guide.md) documents input status and reproduction. Source identities, report vintages, and transformation history appear in [data provenance](provenance.md), with arithmetic changes in the [technical appendix](corrections.md). The [figure guide](figure-guide.md) provides display descriptions and numerical data links.
