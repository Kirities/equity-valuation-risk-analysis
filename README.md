# Novo Nordisk and Eli Lilly: Risk, Valuation, and Evidence Quality

[简体中文](README.zh-CN.md)

A reproducible methodological reassessment of a 2024 undergraduate group assignment comparing Novo Nordisk's US-listed ADR (NVO) with Eli Lilly (LLY) over 2022–2023. The project connects return measurement, asset risk, equity valuation, and portfolio construction through a common question: **which conclusions survive when definitions, calculation periods, and evidence quality are made consistent?**

This is an educational case study and an audit of supplied inputs. It is not a new market-data study or a current stock recommendation. Original group authorship is retained in [the research note](docs/en/research-note.md#authorship-and-provenance).

## Main findings

The assignment used different return denominators for the two stocks. All eight reported NVO returns are consistent, within rounding, with division by the ending price; LLY uses the beginning price. Recomputing both with the beginning-price denominator changes NVO's arithmetic mean quarterly return from the reported **7.48% to 9.32%**. LLY remains approximately **11.98%**.

| Series | Mean quarterly return | Sample quarterly standard deviation |
|---|---:|---:|
| NVO | 9.32% | 12.98% |
| LLY | 11.98% | 13.41% |
| 80% NVO / 20% LLY | 9.85% | 11.24% |
| 50% NVO / 50% LLY | 10.65% | 10.23% |

These are calculations from **eight observations per asset transcribed from the PDF**, not independently verified historical returns. Portfolio rows assume constant weights reset each quarter and exclude costs. Their sample correlation is **0.203**. This small, unverified sample does not support the source's inference of high correlation or its categorical rejection of a two-stock portfolio. The computed standard deviations are close; a strong claim that NVO is intrinsically safer is also unsupported.

![Reported and recomputed returns](figures/return-audit.png)

## Research materials

| Material | Purpose |
|---|---|
| [Research note](docs/en/research-note.md) | Integrated argument, equations, findings, and limitations |
| [Correction and evidence register](docs/en/corrections.md) | Traceable decisions about the source's substantive errors |
| [Source inputs](data/source_quarterly.csv) | Sixteen visually transcribed rows, with physical PDF page numbers |
| [Recomputed rows](results/recomputed_quarterly.csv) | Source values, corrected returns, and differences in percentage points |
| [Machine-readable summary](results/summary.json) | Returns, dispersion, correlation, and conditional portfolios |
| [References](docs/en/references.md) | Verified methodology and corporate-action sources |

## Reproduce

Use Python 3.10 or later for calculations and tests; these use only the standard library:

```bash
python src/analysis.py
python -m unittest discover -s tests -v
```

To regenerate the three figures in PNG and SVG, use Python 3.11 or later and install the plotting dependency:

```bash
python -m pip install -r requirements.txt
python src/figures.py
```

Run commands from the repository root. No credentials, API keys, network data downloads, or original PDF are required. The figure dependency is pinned; transitive dependencies are not locked. The publication run used Python 3.14 and Matplotlib 3.11.2, regenerated all outputs, and passed eight financial checks.

## Interpretation and limits

The original comparison and stock-selection question remain the organizing contribution. This edition adds an explicit arithmetic audit, reproducible calculations, and a qualified interpretation. The source's CAPM outputs are not accepted as validated expected returns, its negative Gordon values are rejected outside the model's domain, and its price-change-based “EPS” is not used for P/E analysis.

Historical extraction dates, dividend payment details, price adjustment settings, and the source beta estimation window are unavailable. Novo Nordisk's September 2023 ADR split makes adjustment consistency particularly important ([issuer announcement](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=166312)). Consecutive source quarter openings also differ from preceding closings. The outputs therefore describe open-to-close proxies rather than a verified continuous buy-and-hold backtest. Detailed limitations and the proposed validation design appear in the research note.

The unmodified source PDF is retained locally and excluded from publication because it contains student identifiers, signatures, and administrative records. Author names and contribution context are documented without those details. No broad reuse license is asserted for the jointly authored source material.
