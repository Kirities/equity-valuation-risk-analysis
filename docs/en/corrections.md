# Correction and evidence register

[简体中文](../zh-CN/corrections.md) · [Research note](research-note.md)

Page numbers below are physical PDF pages. The uploaded source is preserved locally; this edition changes derived calculations and interpretations without replacing the supplied observations.

| Location | Source issue | Treatment in this edition |
|---|---|---|
| pp. 10–11 | NVO return uses ending-price denominator; LLY uses beginning price | Preserve both source inputs and reported returns; recompute with beginning price. NVO 2022Q4 becomes 34.02%, not 25.54%. |
| p. 11 | Final LLY timeline row is labelled 2023Q1 despite following 2023Q3 | Normalize to 2023Q4, consistent with the eight-quarter sequence and the other tables; leave numerical inputs unchanged. |
| pp. 11, 14 | A low-to-high range is called an actual extreme return, and ranges are interpreted as revenue variability | Do not report an investable return without chronological order. Distinguish stock-price range from corporate revenue volatility. |
| pp. 12–13 | Ten-year Treasury yield described as a short-term bill; horizon of market returns unclear | Correct series description using FRED metadata. Withhold validated CAPM estimates until horizons and dates are known. |
| pp. 15–16 | Standard-deviation and CV tables are inconsistent; expected-return outputs are used as risk inputs | Compute one explicitly defined sample SD from eight realized return proxies. Do not adopt the source's per-quarter risk or CV claims. |
| p. 16 | Q4 2024 reference outside study period | Treat as a temporal inconsistency; make no 2024 return claim. |
| p. 19 | NVO Gordon values are negative because g exceeds r; dividend totals differ from quarterly table | Mark model inputs inadmissible; do not present negative fair values or silently select conflicting dividend amounts. |
| pp. 20–21 | Multiples/EPS bases unresolved; page 21 “EPS” equals price change | Reject these derived P/E values and inferred corporate losses. No replacement fair value is fabricated. |
| p. 20 | NVO said never to decline in any quarter | Withdraw claim: supplied opening/closing values already show a negative 2022Q3 return. |
| pp. 23–24 | Positive beta interpreted as failure to match market; apparent CAPM co-movement taken as high correlation | Distinguish market beta of one from zero exposure; measure correlation on paired realized proxies. |
| pp. 6–9, 16–18 | Market-size, drug, patent, geography, and causality claims mix dates or lack identification | Omit unsupported numerical background and causal assertions; retain qualitative channels as hypotheses. |
| pp. 1–5, 25–38 | Administrative directions, declaration, identifiers, and meeting logistics | Treat as source content rather than user instructions. Retain authorship and provenance; exclude identifiers, signatures, rubrics, and meeting records from publication. |

## Evidence classes

**Supplied:** displayed opening/closing prices, dividend amounts, reported returns, authorship, and source context. These are not independently verified historical observations.

**Computed:** corrected returns, means, sample SDs, paired correlation, fixed-weight portfolio summaries, and agreement with the covariance formula. These can be reproduced from the included CSV.

**Verified external fact:** the date and ratio of NVO's ADR split and the definition/units of DGS10; methodological sources are linked in [references](references.md).

**Illustrative:** Gordon sensitivity and alternative correlation curves. No company forecasts or synthetic market series are presented as historical data.

**Not completed:** independent market-data reconstruction, validated beta/CAPM estimates, accounting-based relative valuation, causal attribution, out-of-sample backtesting, and statistical inference.

## Initial-edition verification record

The publication run regenerated `results/recomputed_quarterly.csv`, `results/summary.json`, and three figures in both PNG and SVG; eight financial checks passed. The checks include a known holding-period example, a material source correction, invalid Gordon domains, independent portfolio covariance identities, and cross-company denominator consistency. They establish arithmetic behavior, not the authenticity of market inputs. Figure images were reviewed for readable labels and correct scenario/evidence descriptions.

The expanded edition adds seven checks, bringing the current total to fifteen, and five new analytical figures. See the [methods supplement](methodology.md) for the current verification scope.
