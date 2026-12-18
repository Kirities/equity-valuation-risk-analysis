# Figure descriptions, data, and export notes

[简体中文](../zh-CN/figure-guide.md) · [Research paper](research-note.md)

Figures are designed for repository reading and vector reuse. PNG files have an opaque white background; SVG files preserve glyph appearance as paths and therefore are not editable text. Physical size and effective raster resolution depend on the destination layout. No journal format or accessibility certification is implied by the export settings or automated checks.

## Research figures

| Figure | Description and interpretation | Numerical alternative |
|---|---|---|
| [Growth quality](../../figures/fundamentals.svg) | Four line panels show revenue indexed to 2021, R&D intensity, net margin, and tangible capex intensity. NVO uses solid lines/circles; LLY uses dashed lines/squares. NVO's indexed revenue rises more rapidly, while LLY reports higher R&D intensity. Three annual observations per company; connecting segments guide comparison rather than estimate unobserved annual values. | [Six company-year metric rows](../../results/financial_metrics.csv) |
| [Cash-flow quality](../../figures/cashflow-quality.svg) | Paired bars compare four 2023 quantities as shares of revenue. LLY is hatched; NVO is solid. All bars start at zero and have direct numerical labels. CFO less tangible capex is a narrow cash measure, not FCFE or a complete accounting harmonization. | [Financial metrics](../../results/financial_metrics.csv), filtered to 2023 |
| [Portfolio robustness](../../figures/portfolio-robustness.svg) | Left: solid, dashed, and dotted curves show sample correlation, 0.60 stress, and 0.90 stress. Higher correlation reduces the volatility benefit. Right: each point omits one specified quarter and refits the NVO minimum-variance weight; the dashed reference is the full-sample estimate. Deletion variation is not a confidence interval. | [505 curve rows](../../results/portfolio_curves.csv), filtered to the three displayed correlations; [eight deletion rows](../../results/leave_one_out.csv) |
| [Valuation regimes](../../figures/valuation-regimes.svg) | The left heatmap prints values in all 25 cells; its linear color range covers the full data range. Darker values indicate larger dividend multiples. The right panel divides four hypothetical values into hatched years 1–5 and a solid terminal component. These are normalized model scenarios, not company valuations or probability estimates. | [25 heatmap cells](../../results/valuation_heatmap.csv); [four scenario decompositions](../../results/valuation_decomposition.csv) |
| [Research framework](../../figures/research-framework.svg) | Four boxes organize innovation, fundamentals, valuation, and portfolio analysis. Arrows identify conceptual channels; position, box size, and connecting lines do not encode measured effects, importance weights, or a fitted causal system. | [Industry framework](industry-framework.md) and [model specification](methodology.md) |

## Measurement and model diagnostics

| Figure | Description and interpretation | Numerical alternative |
|---|---|---|
| [Return measurement](../../figures/return-audit.svg) | Two panels place source-reported, hatched returns beside solid recomputed returns. NVO's denominator correction changes several values, especially 2022Q4. LLY agrees within rounding. Eight quarterly input rows per asset; these remain independently unvalidated market proxies. | [Sixteen source/recomputed rows](../../results/recomputed_quarterly.csv) |
| [Portfolio sensitivity](../../figures/portfolio-sensitivity.svg) | Three line styles compare the sample correlation with hypothetical correlations of zero and one. Two points identify 50/50 and 80/20 allocations. The vertical scale is quarterly sample standard deviation, not drawdown, expected loss, or a prediction interval. | [Portfolio curves](../../results/portfolio_curves.csv), filtered to correlations 0, sample value, and 1 |
| [Gordon sensitivity](../../figures/gordon-sensitivity.svg) | Solid, dashed, and dotted curves vary growth for required returns of 8%, 10%, and 12%. The next dividend is normalized to one. The displayed curves stop at a minimum 0.5 percentage-point gap between required return and growth; this display restriction is narrower than the mathematical domain r > g. | [One-stage valuation curves](../../results/gordon_curves.csv) |

## Encoding and evidence

Company identity is encoded by marker shape, line style, hatching, labels, and position as applicable, in addition to color. Scenario curves also use distinct line styles. Palette colors used as text were screened against white, and heatmap annotation colors are selected by their contrast against each cell. These are targeted checks, not a complete evaluation of every viewing condition or type of color-vision deficiency.

The financial panels display reported accounts, not repeated samples from an estimated population. No error bars have been added to those three annual records. Scenario curves are deterministic comparative statics and have no probability distribution attached. Quarter-deletion ranges are explicitly observation-influence diagnostics. None of these displays substitutes an invented interval for unavailable uncertainty information.

## Rebuild and inspect

```bash
python src/build.py
python src/check_project.py --figures
```

The [figure manifest](../../results/figure_manifest.json) records exported dimensions, file sizes, opacity checks, numerical data paths, and data hashes. The [artifact check report](../../results/artifact_checks.json) records local links, selected repeated bilingual values, table dimensions, and bibliography identifier agreement. Both are automated local reports. They do not establish historical input validity, scientific correctness, human approval, or publisher compliance.

Plotting styles are applied within temporary `rc_context` blocks. Importing either figure module does not modify the global style, so the two figure sets do not depend on import order. Core analysis functions are shared by the data exports and plotting code.

## Cash margin decomposition

[SVG](../../figures/cash-bridge.svg) · [CSV](../../results/cash_bridge.csv) · [Python](../../src/research_figures.py)
