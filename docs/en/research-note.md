# Risk, valuation, and diversification in two pharmaceutical equities

[简体中文](../zh-CN/research-note.md) · [Project overview](../../README.md)

## Abstract

This case reassesses a group comparison of Novo Nordisk and Eli Lilly using the 2022–2023 quarterly inputs displayed in the submitted assignment. It asks whether a common measurement framework supports the original ranking of risk and the proposed rejection of two-stock diversification. An arithmetic audit identifies an ending-price denominator in the NVO return calculations and a beginning-price denominator in LLY. A consistent recalculation yields mean quarterly returns of 9.32% and 11.98%, with sample standard deviations of 12.98% and 13.41%, respectively. The source-input sample correlation is 0.203; fixed-weight quarterly combinations have lower sample volatility than either stock. The exercise also identifies evidence gaps in CAPM, dividend valuation, and P/E analysis. These results establish internal calculation consistency, not independently validated historical performance. The main contribution is a traceable separation of supplied observations, derived quantities, invalid inferences, and future empirical validation.

## 1. Research question and conceptual setting

The original assignment selected two firms exposed to diabetes and related pharmaceutical markets, then linked stock returns, risk metrics, dividend valuation, and portfolio allocation. This provides a useful comparative setting: related business exposure need not imply identical realized stock returns, and investment conclusions depend on how risk is measured.

The present question is narrower than identifying a superior stock: does the supplied evidence justify a strong risk ranking or the rejection of diversification? Product innovation, reimbursement, production capacity, currency exposure, and competitive positioning remain plausible channels for future investigation. No causal contribution of these channels is estimated here. Company domicile alone does not establish either stock's volatility or beta.

## 2. Evidence and analytical design

The sole supplied research input is the 38-page *Principles of Finance Assignment(1).pdf*, submitted in November 2024. Physical PDF pages 10 and 11 display eight quarterly opening prices, closing prices, dividend amounts, and reported returns per stock. These 16 records were visually transcribed into [the input table](../../data/source_quarterly.csv). Source labels and values are preserved; “dividend yield (USD/share)” is interpreted as the table's cash amount per share, with payment accuracy unresolved.

Calculations are conditional on those displayed amounts. No daily price series, brokerage records, provider export, or ex-dividend-date ledger was supplied. The source cites Yahoo Finance, but this repository does not claim that the transcription independently verifies that provider's historical data. All page references use physical PDF pages, not the assignment's printed page numbers.

The design has three steps: audit reported arithmetic, recompute comparable descriptive statistics, and assess whether the original interpretation follows. A separate sensitivity analysis illustrates valuation and correlation assumptions without presenting synthetic scenarios as observed company data.

## 3. Return measurement and dispersion

With beginning price \(P_{0,t}\), ending price \(P_{1,t}\), and the source's cash-dividend amount \(D_t\), the simple holding-period proxy is

\[
R_t=\frac{P_{1,t}-P_{0,t}+D_t}{P_{0,t}}.
\]

The denominator represents initial capital. For NVO in 2022Q4, the source reports 25.54%, approximately \((67.67-50.80+0.41)/67.67\). Using the beginning price gives **34.02%**. All eight NVO reported returns are consistent with the ending-price version within 0.011 percentage points; LLY's reported values match the beginning-price formula within rounding. This is a cross-company comparability error rather than a change in an observed price.

For \(n=8\), report the arithmetic mean \(\bar R=n^{-1}\sum_t R_t\) and sample standard deviation

\[
s=\sqrt{\frac{1}{n-1}\sum_t(R_t-\bar R)^2}.
\]

These measure the distribution of quarterly realized proxies. Dispersion of fitted CAPM outputs is a different quantity and is not an estimate of realized stock-return volatility. The distinction between realized-return dispersion and risk interpretation follows standard investment methodology ([OpenStax, §15.1](https://openstax.org/books/principles-finance/pages/15-1-risk-and-return-to-an-individual-asset)).

| Quantity | NVO | LLY |
|---|---:|---:|
| Mean quarterly return | 9.32% | 11.98% |
| Sample quarterly standard deviation | 12.98% | 13.41% |
| Minimum quarterly return | -8.47% | -5.93% |
| Maximum quarterly return | 34.02% | 36.96% |

![Return audit](../../figures/return-audit.png)

LLY has the larger sample mean and slightly larger standard deviation. This supports a descriptive ordering within the transcribed sample. It does not establish a stable risk premium, statistical significance, or an out-of-sample preference. No annualized volatility, cumulative wealth curve, or continuous buy-and-hold return is asserted: quarter openings and preceding closings are not identical, and dividend and split treatment require verification.

## 4. Expected returns and valuation discipline

The CAPM expression \(E[R_i]=R_f+\beta_i(E[R_m]-R_f)\) requires a consistent horizon and an explicit market-return expectation. The original risk-free series DGS10 is a ten-year constant-maturity Treasury yield, quoted in percent per annum; daily observations do not make it a quarterly yield or a short-term Treasury bill ([FRED DGS10 metadata](https://fred.stlouisfed.org/series/DGS10)). The source labels the stock betas “5Y/M” while its return analysis covers only two years. Estimation date and underlying regression are unavailable. Its market-return entries are not accompanied by a reproducible period definition. Accordingly, 8.53% and 17.67%, the original average CAPM outputs, are retained only as source-reported numbers, not adopted as validated expected returns.

The Gordon model is

\[
P_0=\frac{D_1}{r-g},\qquad r>g,
\]

where \(D_1\) is the next annual dividend and \(r\) and \(g\) are annual rates. A perpetual-growth model needs a convergent discounted-dividend series ([OpenStax, §11.2](https://openstax.org/books/principles-finance/pages/11-2-dividend-discount-models-ddms)). The source's NVO assumption \(g=11.92\%\) exceeds its stated \(r\), so its negative prices have no admissible valuation interpretation. LLY's positive denominator does not by itself validate the growth assumption, dividend timing, or discount rate. The NVO dividend amounts in its annual valuation table also differ from summing its quarterly inputs; neither is silently accepted as correct. A multistage model is a proposed extension requiring validated cash flows.

![Gordon sensitivity](../../figures/gordon-sensitivity.png)

This figure normalizes the next dividend to one and varies hypothetical annual discount and growth rates. It shows sensitivity to \(r-g\), not NVO or LLY fair values.

P/E requires an accounting earnings-per-share measure, with price, currency, share basis, and earnings period aligned ([OpenStax, §6.5](https://openstax.org/books/principles-finance/pages/6-5-market-value-ratios)). In the source's physical page 21 tables, “EPS” equals the displayed closing price minus opening price: NVO 2022Q2 is \(55.72-55.78=-0.06\), and LLY 2023Q2 is \(468.98-343.24=125.74\). Price changes are not accounting earnings. The resulting ratios cannot establish corporate losses, profitability, or relative valuation. Multiplying an independently sourced P/E by EPS also needs matching trailing or forward definitions; it is not automatically an intrinsic-value estimate.

## 5. Portfolio implications

For NVO weight \(w\), the quarterly fixed-weight proxy is \(R_{p,t}=wR_{NVO,t}+(1-w)R_{LLY,t}\). Portfolio variance includes covariance:

\[
s_p^2=w^2s_N^2+(1-w)^2s_L^2+2w(1-w)s_Ns_L\rho_{NL}.
\]

Diversification depends on joint returns, not simply a shared industry label ([OpenStax, §15.2](https://openstax.org/books/principles-finance/pages/15-2-risk-and-return-to-multiple-assets)). Using the eight paired observations gives \(\rho_{NL}=0.2031\). The source's 80/20 and 50/50 allocations yield sample quarterly standard deviations of 11.24% and 10.23%, respectively. Both are below the standalone values. These are conditional in-sample calculations, not optimized portfolios or tested trading strategies.

![Portfolio sensitivity](../../figures/portfolio-sensitivity.png)

The solid line uses the source-input sample correlation; dashed and dotted lines vary correlation while holding marginal standard deviations fixed. Those alternatives are explicitly hypothetical. Shared future shocks and correlation instability remain relevant despite the observed sample reduction.

The weighted beta formula gives 0.204 and 0.285 using the source's unverified stock betas of 0.15 and 0.42. A market portfolio's beta is one by construction relative to itself. A positive portfolio beta is not evidence of failure to diversify, and zero beta is not a general investment objective. Moreover, common CAPM inputs with fixed positive betas produce mechanically related expected-return series; their co-movement cannot independently establish realized-return correlation.

## 6. Limitations and next validation stage

Only eight observations per asset are available, and the input data have not been independently validated. NVO's ADR underwent a two-for-one split on 20 September 2023 ([issuer announcement](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=166312)); prices, dividends, and any per-share earnings must share a consistent adjustment basis. USD ADR cash flows may also differ from locally declared dividends because of currency conversion, withholding, and depositary arrangements. The repeated quarterly dividend entries should therefore be checked rather than assumed.

A future empirical extension should obtain dated provider exports of daily prices, corporate actions, and cash distributions for both stocks and a consistent benchmark; document price versus total-return adjustments; construct aligned close-to-close USD returns without double-counting dividends; estimate beta and covariance on a stated window; and compare allocations over a distinct evaluation period with costs. Valuation additionally requires verified accounting EPS, annual dividends, exchange-rate conventions, and defensible long-run assumptions. None of these extensions is reported as completed.

## 7. Conclusion

The reassessment preserves the original comparative question while changing the strength of its conclusions. LLY has a higher mean return in the corrected source-input sample, but the volatility difference is modest, valuation rankings are unsupported, and rejection of diversification does not follow. The defensible result is a transparent calculation and evidence audit, with a concrete path toward a validated empirical comparison.

## Authorship and provenance

The source identifies Group 6A, SEM202 Principles of Finance, Xiamen University Malaysia, academic session 2024/09, with the following authors: **Zhang Yujin (group leader), Cao Zijin, Chen Erduo, Dai Huangcheng, Deng Jicheng, Li Yingqi, and Xie Yangxi**. This records the source's course context, not an institutional endorsement of this repository.

The source reflection describes shared information gathering and later assignment of return analysis to Chen Erduo and Li Yingqi, risk measures to Xie Yangxi and Deng Jicheng, and valuation to Cao Zijin and Dai Huangcheng, with Zhang Yujin coordinating checks and integration. These are source-reported contributions, not independently assessed roles. This edition adds AI-assisted restructuring, translation, code, figures, arithmetic corrections, and methodological qualification. It does not attribute those later additions as independently authored original findings by any single group member.

Source SHA-256: `5ba30a1a20ec1cd03599be1fd65d41d6ca8dda1d62b45e5479772e245fea0b3e`. The original PDF and extraction/rendering intermediates are kept outside the public Git tree. No academic grade, peer review, publication acceptance, or endorsement is claimed.
