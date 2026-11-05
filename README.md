<p align="center"><img src="figures/cover.svg" alt="Pharmaceutical Innovation and Equity Risk" width="100%"></p>

# Pharmaceutical Innovation and Equity Risk

### Growth quality, valuation duration, and portfolio resilience in Novo Nordisk and Eli Lilly

[简体中文](README.zh-CN.md) · [Research paper](docs/en/research-note.md) · [Methods](docs/en/methodology.md) · [Data and results](docs/en/data-guide.md)

Therapeutic innovation creates commercial opportunity, but its translation into shareholder value depends on reinvestment, cash conversion, the duration of expected growth, and the way risks combine in a portfolio. This comparative research project examines those links through Novo Nordisk and Eli Lilly during a period of expanding diabetes and obesity treatment opportunities.

The study combines a **2021–2023 financial-statement panel**, a **2022–2023 quarterly return input panel**, and **explicit valuation and correlation scenarios**. Its central argument is that business growth, valuation exposure, and portfolio risk should be studied together: none is a sufficient substitute for the others.

## Research architecture

![Research framework](figures/research-framework.png)

| Research question | Analysis | Principal result |
|---|---|---|
| How does growth translate into financial capacity? | Revenue growth, R&D intensity, margins, operating cash flow, tangible reinvestment | The two firms display materially different growth and cash-conversion paths in the reported accounts. |
| How much value rests on the distant future? | Two-stage dividend valuation, terminal contribution, discount-rate and growth shocks | In the normalized base scenario, 76.2% of value lies in the terminal component; a 100 bp increase in the required return reduces value by 13.1%. |
| How robust is diversification within a shared industry? | Sample covariance, correlation stress, and leave-one-quarter-out allocation estimates | The equal-weight proxy reduces sample volatility, but the estimated minimum-variance NVO weight ranges from 14.0% to 69.7% after deleting one quarter. |

The valuation results are hypothetical normalized scenarios, not company price targets. Quarterly return results remain conditional on legacy inputs whose price and dividend histories have not been independently reconstructed. Annual financial inputs were checked against the companies' 2023 filings. The [data guide](docs/en/data-guide.md) makes these evidence distinctions explicit.

## Growth is only the beginning

![Four panels show faster indexed revenue growth for NVO and higher R&D intensity for LLY](figures/fundamentals.png)

| Reported-account metric | Novo Nordisk | Eli Lilly |
|---|---:|---:|
| Revenue CAGR, 2021–2023 | 28.44% | 9.77% |
| R&D / revenue, 2023 | 13.97% | 27.29% |
| Net income / revenue, 2023 | 36.03% | 15.36% |
| Operating cash flow / revenue, 2023 | 46.89% | 12.43% |
| Tangible capex / revenue, 2023 | 11.11% | 10.10% |

Growth is measured within each company's reporting currency; DKK and USD revenue amounts are not compared directly. The ratios preserve reported IFRS and US GAAP treatments rather than claiming complete accounting harmonization. Sources: [Novo Nordisk 2023 report](https://www.sec.gov/Archives/edgar/data/353278/000162828024002635/nvo-20231231_d2.htm), [Lilly 2023 Form 10-K](https://www.sec.gov/Archives/edgar/data/59478/000005947824000065/lly-20231231.htm).

## Read the project

| Material | What it develops |
|---|---|
| [Research paper](docs/en/research-note.md) | Motivation, questions, findings, interpretation, and contribution |
| [Industry and transmission mechanisms](docs/en/industry-framework.md) | Innovation, access, production capacity, competition, and the path to equity risk |
| [Methodology and model specification](docs/en/methodology.md) | Accounting metrics, two-stage valuation, duration, covariance, and stability diagnostics |
| [Data and reproduction guide](docs/en/data-guide.md) | Sources, units, source vintages, output dictionary, and execution |
| [Structured research results](results/research_summary.json) | Financial growth, allocation sensitivity, and valuation scenarios |
| [Data provenance](docs/en/provenance.md) | Source identity, report vintages, transformations, and evidence status |

Eight analytical figures are available in PNG and SVG. Five support the expanded research framework; three retain the earlier measurement and model diagnostics. Source corrections remain available as a [technical appendix](docs/en/corrections.md).

## Reproduce the research

The numerical analyses and 15 checks use Python's standard library (Python 3.10+):

```bash
python src/analysis.py
python src/research.py
python -m unittest discover -s tests -v
```

To regenerate every numerical artifact and figure (Python 3.11+):

```bash
python -m pip install -r requirements.txt
python src/build.py
```

The publication environment used Python 3.14 and Matplotlib 3.11.2. No API keys or live data services are required. Plotting dependencies are pinned at the top level, not fully transitively locked.

## Research scope

This is a comparative financial research project with descriptive evidence and model-based scenario analysis. Three years of financial statements and eight quarterly return observations support mechanism-based interpretation and sensitivity analysis, not causal identification or an out-of-sample trading claim. Current prices and post-2023 business developments are outside the study window. The [research paper](docs/en/research-note.md) discusses accounting comparability, market-input validation, and extensions.

Source identities and transformation history are documented in [data provenance](docs/en/provenance.md). The [figure guide](docs/en/figure-guide.md) links each display to its numerical data and generation code; a machine-readable [literature bibliography](references/literature.bib) accompanies the cited research.
