# Equity Valuation and Risk Analysis

*Dividend discounting and covariance estimation for Novo Nordisk and Eli Lilly, 2021–2023*

[简体中文](../zh-CN/research-note.md) · [Project overview](../../README.md) · [Methods](methodology.md)

**Keywords**  Cash conversion · Terminal value · Covariance estimation

## Abstract

Relative to cumulative sales, operating cash flow after tangible investment was 22.26 percentage points higher at Novo Nordisk over the three years. Both firms’ margins declined from 2022 to 2023. A steeper decline at Lilly widened the gap by 15.82 points. Revenue grew at a compound annual rate of 28.44% at Novo Nordisk and 9.77% at Lilly over 2021–2023. Lilly devoted 27.29% of 2023 revenue to R&D, nearly twice Novo Nordisk’s 13.97%. A two-stage dividend model assumes annual growth of 15% for five years and 3% thereafter. At a 10% required return, terminal value accounts for 76.25% of present value. Raising the required return to 11% cuts the valuation by 13.14%. Across eight quarterly observations in 2022–2023, an equal-weight portfolio was less volatile than either stock. Omitting one quarter at a time produced minimum-variance weights for Novo Nordisk ranging from 14.01% to 69.68%.

**Keywords:** pharmaceutical innovation; financial analysis; research intensity; equity duration; terminal value; covariance uncertainty; portfolio resilience.


## 1. From therapeutic demand to shareholder returns

The diabetes and obesity treatment market provides a setting in which scientific development, commercialization, and investor expectations interact closely. A new indication may expand potential demand; achieving the associated sales requires access, manufacturing capacity, and reliable execution. The financial implications therefore extend beyond a sales growth forecast. Firms must finance research, absorb transaction-related charges, and commit capital before every expected benefit becomes distributable cash.

The study period includes three relevant milestones: US approval of Wegovy for chronic weight management in June 2021, Mounjaro for type 2 diabetes in May 2022, and Zepbound for chronic weight management in November 2023. Sources are the [Novo Nordisk announcement](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=62112), [FDA 2022 approvals register](https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2022), and [FDA Zepbound announcement](https://www.fda.gov/news-events/press-announcements/fda-approves-new-medication-chronic-weight-management).

A stock can benefit from a strong business franchise while remaining sensitive to discount rates or disappointment about the duration of growth. Similarly, two firms with related products can diversify realized returns while sharing a future regulatory or valuation shock. The research problem is to keep these different forms of exposure visible within one coherent framework.

## 2. Research questions and contribution

The first question concerns **growth quality**: how do revenue growth, research commitments, accounting earnings, and operating cash generation move together? A revenue-only comparison can miss the financing demands of an innovation cycle.

The second concerns **valuation duration**: how much of a growth-sensitive equity valuation depends on cash flows beyond the explicit forecast window, and how does that dependence affect sensitivity to required returns? A positive valuation estimate is less informative without its assumption exposure.

The third concerns **portfolio resilience**: does the observed covariance structure support diversification, and how stable are the allocation estimates to modest changes in the sample? A favorable sample risk calculation need not deliver a reliable precise weight.

The accounts measure resources available for reinvestment. The dividend model asks what future distributions would be worth under common growth assumptions. The portfolio analysis then examines how much diversification survives changes in covariance. Each question requires a different measure of risk.

![Transmission framework](../../figures/research-framework.png)

*Figure 1. Analytical channels connecting innovation, financial capacity, valuation, and portfolio risk. Arrows are conceptual, not estimated causal effects.*

The portfolio design is situated in the covariance framework of [Markowitz (1952)](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x) and the literature on allocation estimation error represented by [DeMiguel, Garlappi, and Uppal (2009)](https://doi.org/10.1093/rfs/hhm075). Their work motivates the distinction between diversification and estimation stability; our small comparative design does not replicate their broader empirical tests.

## 3. Evidence and study design

The financial panel contains six company-year records from 2021 through 2023. Each company's 2023 filing supplies all three comparison years, reducing inconsistency from mixing report vintages. Novo Nordisk amounts are in DKK million under IFRS; Lilly amounts are in USD million under US GAAP. We compare within-company growth and dimensionless ratios, without converting monetary totals or claiming complete accounting equivalence. Inputs and statement locations are in the [source registry](../../data/source_registry.json).

For each US-listed security, eight quarterly observations of opening prices, closing prices and cash dividends yield return proxies. The [measurement appendix](corrections.md) traces arithmetic corrections to the archived observations. With [daily vendor quotes and dividend events](references.md), correlation changes from 0.2031 to −0.0424. Even the sign depends on the choice of inputs.

The scenario layer contains 27 combinations of early dividend growth, terminal growth, and the required return; additional figures use explicitly labelled stress grids. Scenario values represent a standardized dividend stream with current dividend equal to one. No scenario is calibrated as a company-specific fair value. This separation permits substantive model analysis without assigning false precision to uncertain cash-flow inputs.

## 4. Growth quality and the financial capacity to sustain innovation

### 4.1 Revenue expansion and research commitments

Revenue increased from DKK 140,800 million to DKK 232,261 million for Novo Nordisk, and from USD 28,318.4 million to USD 34,124.1 million for Lilly. These imply two-year compound annual growth rates of 28.44% and 9.77%. In the same report vintage, research expense grew at 35.11% and 15.92% annually. The underlying accounts come from [Novo Nordisk's 2023 statements](https://www.sec.gov/Archives/edgar/data/353278/000162828024002635/nvo-20231231_d2.htm) and [Lilly's 2023 statements](https://www.sec.gov/Archives/edgar/data/59478/000005947824000065/lly-20231231.htm).

R&D spending grew faster than sales at both firms. This increase in intensity measures the resources committed per unit of sales. Assessing productivity would require following the funded projects through clinical milestones and commercial launch.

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

Operating cash flow covered tangible spending 4.22 times at Novo Nordisk and 1.23 times at Lilly. Estimating distributable cash also requires acquisition costs, intangible investment, lease and financing commitments, tax classification and working capital movements. Novo Nordisk’s annual report highlights timing effects on cash conversion.

![Cash generation and reinvestment](../../figures/cashflow-quality.png)

*Figure 3. Reported earnings, operating cash flow, and tangible capex expressed relative to revenue. CFO less tangible capex is a narrow constructed measure, not FCFE or a harmonized version of either company's free cash flow.*

The analytical implication is a financing distinction rather than a stock-selection conclusion. Strong current cash generation can support growth commitments; a lower current cash surplus may accompany investment in future products. Assessing either requires the expected returns, timing, and risks of reinvestment. This study measures the accounting pattern without claiming to estimate those unobserved investment returns.

### 4.4 Cash margin differences across reporting windows

A large cross-sectional difference in 2023 could reflect both persistent profitability differences and transient payment timing. To separate the accounting channels, the study matches calendar years across firms and scales cumulative amounts by each firm’s own cumulative sales. Entries are Novo Nordisk less Lilly, in percentage points. Investment enters with a negative sign.

| Period | Net margin | CFO less income / sales¹ | Signed tangible investment | Total gap |
|---|---:|---:|---:|---:|
| 2021 | 14.21 | −1.16 | +0.13 | 13.18 |
| 2022 | 9.50 | +8.50 | −0.37 | 17.64 |
| 2023 | 20.67 | +13.79 | −1.01 | 33.46 |
| Pooled | 15.23 | +7.82 | −0.79 | 22.26 |

¹ The entire difference between operating cash flow and net income is divided by sales.

![Cash margin contributions for individual and pooled years](../../figures/cash-bridge.png)

*Figure 3 supplement. Columns round independently. [Unrounded estimates](../../results/cash_bridge.csv) include all three leave-one-year-out comparisons.*

The gap widened by 15.82 points from 2022 to 2023. The net margin differential added 11.17 points and the difference in cash conversion added 5.29, while tangible spending offset 0.64. The widening originated largely at Lilly. Novo Nordisk’s cash margin fell 1.94 points and Lilly’s fell 17.76. Both firms therefore experienced declining margins even as the distance between them grew. A widening lead alone would misrepresent changes in the leader’s financing capacity.

Pooling the three years yields margins of 36.09% and 13.83%. Omitting one year at a time gives gaps from 15.59 points without 2023 to 26.21 without 2021. Net margins contribute positively every year, whereas the conversion term is negative in 2021. The direction of the earnings difference thus has stronger support in these accounts than persistence of the 2023 conversion differential. Transaction charges, noncash adjustments and working capital can each enter this reconciliation. Identifying their individual effects requires detailed cash flow adjustments. The valuation exercise that follows therefore uses a common hypothetical dividend path.

### 4.5 Cash conversion and the valuation horizon

For the three years combined, the net margin difference contributes 15.23 percentage points to the cash margin spread. The conversion of earnings to operating cash adds 7.82 points, while tangible investment offsets 0.79. The distinction matters for valuation. A persistent operating advantage can affect the dividend base beyond the explicit forecast period. A temporary release of working capital can lift one year’s cash flow without supporting the same increase in future distributions. [Underlying estimates](../../results/cash_bridge.csv)

### 4.6 The economics of the additional unit of sales

In 2023 the two businesses expanded along different paths even before considering distribution policy. Subtracting cost of sales from revenue and then deducting recurring research expense locates the first divergence. For each additional DKK 100 of annual Novo Nordisk sales relative to 2022, cost of sales absorbed DKK 13.23 and research absorbed another DKK 15.18. The increase in gross profit after research amounted to DKK 39,594 million on additional sales of DKK 55,307 million. The equivalent calculation for Lilly yields USD 3,007.7 million on additional sales of USD 5,582.7 million. Of each additional USD 100, cost of sales absorbed only USD 8.10, but research absorbed USD 38.02. The arithmetic uses the [annual statement lines](../../data/annual_financials.csv) in each reporting currency.

These differences change the interpretation of gross margin expansion. Lilly retained a higher fraction of incremental revenue at the gross profit line, even though its average gross margin was lower. A business starting with a lower average can close the gap quickly when the additional revenue carries a much smaller cost share. Between 2022 and 2023 the gross margin lead of Novo Nordisk narrowed from 7.15 to 5.36 points. Over the same interval the research intensity gap in Lilly's direction increased from 11.60 to 13.32 points. The two movements almost canceled. Gross profit less recurring research as a fraction of revenue was about 18.7 points higher at Novo Nordisk in both years. An explanation of the widening net margin gap therefore has to reach beyond these two operating lines.

The increase in Lilly's separately identified acquired research charge of USD 2,891.3 million absorbs about 96% of the increase in gross profit after recurring research. Only USD 116.4 million of that increase remains before changes in other expense and income lines. Net income actually fell by USD 1,004.4 million. A further adverse balance of USD 1,120.8 million thus sits in the remaining reconciliation, including taxes. This calculation compares reported flows through the income statement. Applying a tax rate to the acquisition charge alone would require knowing its deductibility, the jurisdictions involved and the timing of recognition.

Two features of the comparison favor using a bridge in levels alongside ratios. First, current research can support future products, so incremental research divided by incremental sales measures the scale of a commitment relative to expansion, even if the projects have generated no sales. Second, a small change in the denominator can create an extreme ratio. Lilly's sales rose only USD 223 million in 2022 while recurring research rose USD 260.1 million. Taking their ratio as a technological requirement would imply that each additional dollar of sales required more than a dollar of research before any product costs. Project timing offers a simpler reason for the discrepancy. Spending decisions and revenue realization operate on different clocks.

### 4.7 Scale, intensity and the funding of physical expansion

Let sales be $S$ and the cash margin after tangible spending be $m$. The change in the cash surplus can be written exactly as

$$
\Delta(Sm)=m_{0}\Delta S+S_{1}\Delta m.
$$

The first term values new sales at the previous year's margin. The second applies the change in margin to the entire current sales base, assigning the interaction between growth and margin to the second term. This ordering answers a specific financing question. How far would growth alone have carried the cash surplus if the prior conversion rate had persisted?

For Novo Nordisk the surplus rose from DKK 66,741 million to DKK 83,102 million. Approximately DKK 20,860 million of additional cash would have accompanied the increase in sales at the prior rate. Margin compression absorbed approximately DKK 4,499 million. The company could therefore increase available cash in absolute terms while allocating a greater fraction of sales to tangible assets. The underlying operating inflow increased by DKK 30,021 million. Of that increase DKK 13,660 million, or about 46%, went to incremental tangible spending. Growth in the numerator of the coverage ratio was substantial even as the ratio fell.

Lilly's corresponding surplus fell from USD 5,731.4 million to USD 792.5 million. Growth at constant margin would have contributed approximately USD 1,121 million, leaving an adverse margin effect of about USD 6,060 million. In statement amounts, the decline combines a USD 3,345.6 million fall in operating inflow with a USD 1,593.3 million increase in tangible spending. Even freezing expenditure at its earlier level leaves a surplus of only USD 2,385.8 million. This one-line counterfactual holds the operating inflow fixed. Its practical purpose is to gauge the largest improvement available from reversing that year's increase in physical investment alone. The feasibility of doing so depends on existing contracts and the production plans behind the investment.

Coverage also admits a reverse stress calculation. At unchanged spending the proportional decline in operating cash that would exhaust the surplus is $1-K/C$, where $K$ denotes tangible investment and $C$ operating cash flow. In 2023 this threshold was 76.3% for Novo Nordisk and 18.7% for Lilly. A common 20% decline would leave DKK 61,320.4 million at the former and a shortfall of USD 55.52 million at the latter. The scale of any financing response also depends on cash balances and access to borrowing. The zero crossing identifies when operations alone cease to cover this particular outlay. Other commitments can require funding well before that point.

### 4.8 Sensitivity to annual weights

A pooled margin treats each unit of sales within a currency as an observation. A calendar average instead treats each year as a comparable episode. The distinction is material when one business grows faster, since the firms then enter the pooled comparison with different effective exposure to the final year. Sales in 2023 account for about 42.2% of Novo Nordisk's total and 37.5% of Lilly's. The former places more weight on a year in which its margin was close to the three-year level. The latter gives extra weight to a year in which its margin was unusually low.

Averaging the annual gaps gives 21.42 points, compared with 22.26 under sales weighting. The 0.84 point difference is small relative to the 17.87 points separating the final year from the pooled first two years. The main source of sensitivity is the inclusion of a year with substantially different cash generation. Reweighting the same three years has a smaller effect. For a financing history, sales weighting preserves the ratio of aggregate cash to aggregate activity. For a comparison of annual operating environments, common calendar weights remove the asymmetry in exposure. Both calculations place the annual 2023 spread well above the central comparison.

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

### 5.3 Timing of terminal dividends

The terminal share depends partly on where the analyst draws a line. Extending the explicit schedule to year fifteen while continuing to grow dividends at 3% after year five moves ten payments from the terminal component into the explicit component. The sum stays fixed. This observation suggests a more informative timing question. How much of today's price would disappear if all distributions ceased after a specified calendar date?

In the stable phase successive discounted dividends form a geometric progression with ratio $q=(1+g_T)/(1+r)$. The fraction of the original terminal component remaining after another $k$ payments is $q^k$. With the base inputs, 51.81% of the terminal component lies beyond year fifteen and 26.85% beyond year twenty-five. These are approximately 39.5% and 20.5% of total value, respectively. Even a detailed fifteen-year product plan would leave almost two fifths of normalized value exposed to the ability to sustain distributions after the plan ends. The interpretation concerns the continuing enterprise. It is possible to sustain dividends through a succession of distinct products, each with a substantially shorter commercial life.

This calculation also prices a permanent loss beginning on a specified date. A one-quarter reduction in all dividends after year fifteen, leaving earlier payments intact, removes about 9.9% of initial value. Deferring the same impairment by a decade reduces the loss to about 5.1%. Both examples keep the discount rate unchanged. They illustrate the importance of replacement timing in a portfolio of products. A failure to replace an expiring income stream has a different present cost depending on how much of the transition period remains available for research, licensing or investment.

### 5.4 The value of one additional year of rapid growth

Changing the date of the economic transition alters the payments themselves. Write $a=(1+g_H)/(1+r)$ and $B=(1+g_T)/(r-g_T)$. In current dividend units, value at a horizon of $N$ is the sum of the first $N$ powers of $a$ plus $a^N B$. Subtracting adjacent horizons gives

$$
P(N+1)-P(N)=a^N\frac{g_H-g_T}{r-g_T}.
$$

The expression accounts for a higher dividend in the additional year and for every subsequent distribution inheriting a higher base. It vanishes when the two growth rates coincide, as it must when the transition has no economic content. At the base rates, normalized values for four, five and six rapid-growth years are 22.05, 24.10 and 26.24. Extending from five to six years adds about 8.9% to value. A company forecast would have to identify the incremental expenditure required to earn this extension. The extra 2.14 dividend units measure the gross present benefit available to cover that cost if distribution growth can otherwise be held intact.

A temporary demand surge illustrates why persistence matters. Raising only year six's payment from the stable path to the rapid path adds $(1.15)^5(0.15-0.03)/(1.10)^6$, about 0.14 current dividend units. Subsequent payments then rejoin the original path. Most of the 2.14 gain from an extra growth year comes from maintaining a higher level after that year. Clinical or commercial evidence capable of explaining one large payment would leave most of the valuation difference unresolved. A durable shift in the number of treated patients, realized pricing or supply capacity would have to survive competition and the cost of maintaining that position.

### 5.5 The two sources of interest rate sensitivity

Differentiating the discounted terminal component gives its proportional sensitivity as $N/(1+r)+1/(r-g_T)$. The first term measures the discount applied to a claim delivered at the end of year five. The second measures repricing of the claim at that date as the capitalization spread changes. At the base rates these terms are 4.55 and 14.29 years. Multiplying their sum by the terminal weight gives 14.36 years of the overall 15.03. The five explicit payments together contribute about 0.67 years, obtained by weighting each payment's $t/(1+r)$ by its share of initial value.

A local change of one basis point in the required return thus has a first-order effect of roughly 0.15% on value. Scaling that result by one hundred gives a larger decline than the exact 13.14% loss at 11%. Each positive payment has positive second derivative with respect to the rate. The slope becomes less negative as the rate rises, which explains why a linear approximation overstates the decline. A rate cut of equal size works in the opposite direction and produces a larger absolute gain than the loss from a rate increase.

The spread captures only part of this exposure. Suppose the required return and stable growth both rise by one percentage point. Their difference remains seven points, but the explicit payments receive a heavier discount and the terminal numerator increases by a factor of $1.04/1.03$. The discounted terminal component changes by the combined factor $(1.04/1.03)(1.10/1.11)^5$, approximately 0.965. Even perfect co-movement in these two rates leaves the earlier growth phase exposed. A consistent nominal forecast would also have to address how inflation affects early distributions and the capital needed to sustain them.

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

### 7.3 The cost of moving away from the variance minimum

The wide range of weights has an economic interpretation only in conjunction with the shape of the variance curve. Write the return as $R_L+wX$, where $X=R_N-R_L$ measures the payoff from replacing a unit of Lilly exposure with Novo Nordisk. Expanding the variance gives a constant plus twice the covariance of $R_L$ and $X$ times the weight, plus the variance of $X$ times the squared weight. Completing the square yields

$$
s_p^2(w)-s_p^2(w^*)=s_X^2(w-w^*)^2,\qquad
w^*=-\frac{\operatorname{Cov}(R_L,X)}{s_X^2}.
$$

The equality uses the unconstrained minimum, which lies inside the feasible interval here. It separates the estimated location of the best weight from the risk penalty for a miss. A large movement in the minimum can matter little if the return difference varies little. Conversely, the same miss can be expensive when the securities often move far apart. This distinction survives a change of units as long as the variance and the reported risk penalty use the same scale.

Using the [eight paired returns](../../results/recomputed_quarterly.csv) in percentage points gives a sample variance of the difference of 277.59 squared points. Moving 2.08 percentage points in weight from the estimated minimum to equal weights adds about 0.12 squared points to quarterly variance. Converting back to standard deviation gives an increase of just 0.006 percentage points, or roughly six tenths of a basis point. The small gain from fitting weights precisely contrasts with the drop of roughly 2.75 percentage points in standard deviation between holding Novo Nordisk alone and holding the equal mix. In these observations, introducing the second exposure accounts for almost the entire improvement available to a variance minimizer.

One can invert the equation to express an allocation tolerance in units of risk. A limit of one additional squared percentage point of variance allows about six percentage points on either side of the optimum. This illustrative interval is set by a chosen risk budget. It answers how far the weight could move with the estimated covariance matrix held fixed. The deletion exercise changes the matrix itself. A tolerance interval defined by one estimated objective and a range of optima under different objectives answer separate questions, even though both can be drawn on the same horizontal axis.

### 7.4 Opposing contributions from two quarters

The [deletion results](../../results/leave_one_out.csv) identify 2022 Q4 and 2023 Q2 as the observations associated with the highest and lowest remaining Novo Nordisk weights. In the former quarter the two proxies rose by 34.02% and 21.87%, respectively. Both exceeded their sample means, with a particularly large departure for Novo Nordisk. Removing this quarter eliminates a positive contribution to covariance and a large contribution to Novo Nordisk variance. The remaining mix favors Novo Nordisk at 69.68% and equal-weight volatility falls to 8.08%.

In 2023 Q2 Novo Nordisk gained 2.85% while Lilly gained 36.96%. Both gains were positive, yet their deviations from the sample means had opposite signs. The observation therefore contributes negatively to covariance. Removing it raises correlation to 0.550 while eliminating a large part of Lilly's measured variability. The resulting minimum assigns only 14.01% to Novo Nordisk. Equal-weight volatility, by contrast, moves to 10.29%, close to the original estimate. The weights can change sharply when a quarter alters the relative variances without doing much to the variability of the average.

The role of centering can be made explicit. If the full sample has size $n$ and centered cross-product sum $S$, deleting pair $i$ reduces that sum by $n/(n-1)$ times the product of its two full-sample deviations. The multiplier accounts for re-estimating both means. The remaining covariance divides the new sum by $n-2$. The corresponding variance calculations replace the cross-product by each squared deviation. Thus a quarter with unusually high returns for both securities can increase estimated risk for the combined position, while a quarter with a positive return on both securities can still contribute to measured diversification. Sorting by the signs of raw returns alone fails to distinguish these cases.

### 7.5 Common shocks and the return difference

An additive shock shared equally by the two securities cancels from $X$. If it is also uncorrelated with the original pair, it adds the same variance to every fully invested portfolio. The minimum stays at the same weight even as the attainable level of risk rises. This mechanism differs from raising correlation at fixed marginal volatility. In the latter experiment the variance of $X$ falls as covariance increases, directly changing the curvature of the optimization problem.

The distinction is important for interpreting a market-wide repricing of long-duration cash flows. If both companies had the same proportional sensitivity to a common rate innovation, the associated component of quarterly variance would survive any reallocation between them. Differences in distribution timing could instead give them different sensitivities. The return difference would then contain some of the rate shock and its covariance with each security would affect the optimal weight. Identifying which case applies requires firm-specific estimates of future distributions and observations of the shocks. The normalized dividend experiment provides a possible channel for shared exposure while leaving the empirical size of that channel open.

## 8. Discussion: connecting the three research layers

Lilly devoted nearly twice as much of each sales dollar to R&D as Novo Nordisk in 2023, while the firms allocated similar shares to tangible investment. The value of that difference depends on when new products generate cash and how much reaches shareholders. With roughly three quarters of baseline value coming from dividends beyond year five, extrapolating the current cash gap would overlook product life cycles and payout timing.

For a portfolio, the key question is how the stocks respond to a common shock. Even with markedly different cash conversion today, changes in reimbursement or financing conditions could affect both valuations together. Correlation stress quantifies the implications of such co-movement for diversification. The two firms’ annual accounts and eight quarterly return proxies cover different windows and frequencies, so the analysis evaluates operating performance and market risk separately.

## 9. Limitations and research extensions

Financial-statement comparability is incomplete. The panel preserves IFRS and US GAAP classifications, separate acquired IPR&D, and reporting-currency growth. Three years cannot distinguish persistent advantages from cycle-specific timing. The 2023 report vintage is used consistently, but later restatements or reclassifications are outside this version.

Market evidence is more limited: there are eight quarterly proxies, and NVO's September 2023 ADR split requires consistent price, dividend, and per-share adjustments ([issuer split announcement](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=166312)). The legacy beta and CAPM values are not used as validated current estimates. No significance tests, forecasting accuracy, or historical crisis resilience are claimed.

Valuation scenarios hold payout behavior and growth rates fixed by construction. They do not estimate drug-level commercial success, patent expiry, reimbursement policy, or the link between investment and future distributions. A more complete company model would couple revenue, margins, reinvestment, cash-flow availability, and payout policy, with a documented terminal transition.

Three extensions follow directly: reconstruct daily total-return histories and corporate actions; develop an accounting-harmonized cash-flow valuation with transparent operating assumptions; and evaluate covariance or allocation methods over genuinely separate estimation and evaluation periods. A milestone-based event study could then examine clinical and regulatory announcements without retroactively attributing quarterly stock changes to selected news.

## 10. Conclusion

Even excluding 2023, Novo Nordisk retained 15.59 percentage points more of sales as operating cash after tangible investment. Net margins contributed positively to the gap in every year, while the cash conversion contribution changed sign. Translating that gap into dividend value requires an estimate of how long it will persist and how much cash each firm will distribute. Portfolio risk also depends on how closely the stocks move together. Holding individual volatilities fixed and raising correlation from the sample estimate of 0.2031 to 0.90 increases quarterly volatility for the equal-weight portfolio from 10.23% to 12.86%.

## Research materials

The [methods supplement](methodology.md) defines every implemented calculation. The [industry framework](industry-framework.md) develops the economic channels; the [data guide](data-guide.md) documents input status and reproduction. Source identities, report vintages, and transformation history appear in [data provenance](provenance.md), with arithmetic changes in the [technical appendix](corrections.md). The [figure guide](figure-guide.md) provides display descriptions and numerical data links.
