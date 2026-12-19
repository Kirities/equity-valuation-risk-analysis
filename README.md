# Equity Valuation and Risk Analysis

*Dividend discounting and covariance estimation for Novo Nordisk and Eli Lilly, 2021–2023*

[简体中文](README.zh-CN.md) · [Research paper](docs/en/research-note.md) · [Methods](docs/en/methodology.md) · [Data and results](docs/en/data-guide.md) · [Python analysis](src/research.py)

The comparison follows revenue through three stages of the investment decision. Financial statements reveal how much cash remains after tangible investment. A two-stage dividend model measures exposure to long-run growth assumptions. Quarterly return data show how covariance estimates affect the diversification available to shareholders.

![Pooled cash margin spread of 22.26 percentage points across 2021–2023](overview.svg)

[Figure data](results/cash_bridge.csv) · [Figure code](tools/render_overview.py)

## Cash generation and reinvestment

After tangible capital spending, Novo Nordisk retained **35.78% of revenue** in operating cash in 2023. Eli Lilly retained **2.32%**. The 33.46 percentage point gap arose largely before capital spending. Both companies invested about a tenth of revenue in tangible assets, yet operating cash flow reached 46.89% of revenue at Novo Nordisk and 12.43% at Lilly.

Revenue grew at a compound annual rate of 28.44% at Novo Nordisk and 9.77% at Lilly over 2021–2023. Lilly devoted 27.29% of 2023 revenue to R&D, nearly twice Novo Nordisk’s 13.97%.

Pooling 2021–2023 amounts within each firm puts Novo Nordisk’s cash margin after tangible investment **22.26 percentage points** above Lilly’s. Excluding 2023 leaves **15.59 points**. The final year magnifies a difference visible across [all seven year selections](results/cash_bridge.csv).

![Cash margin decomposition](figures/cash-bridge.png)

## Financial performance, valuation and diversification

![Research framework](figures/research-framework.png)

| Research question | Analysis | Principal result |
|---|---|---|
| How does growth translate into financial capacity? | Revenue growth, R&D intensity, margins, operating cash flow, tangible reinvestment | Operating cash flow exceeded tangible capex by 35.78% of revenue at Novo Nordisk and 2.32% at Lilly. |
| How much value rests on the distant future? | Two-stage dividend valuation, terminal contribution, discount-rate and growth shocks | In the normalized base scenario, 76.2% of value lies in the terminal component; a 100 bp increase in the required return reduces value by 13.1%. |
| How robust is diversification within a shared industry? | Sample covariance, correlation stress, and leave-one-quarter-out allocation estimates | The equal-weight proxy reduces sample volatility, but the estimated minimum-variance NVO weight ranges from 14.0% to 69.7% after deleting one quarter. |

The valuation results are hypothetical normalized scenarios, not company price targets. Quarterly return results remain conditional on legacy inputs after a [daily market comparison](docs/en/references.md) identified two price discrepancies above half a cent and a different NVO dividend schedule. Annual financial inputs were checked against the companies' 2023 filings. The [data guide](docs/en/data-guide.md) makes these evidence distinctions explicit.

## Financial-statement comparison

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

Nine analytical figures are available in PNG and SVG. Six support the expanded research framework; three retain the earlier measurement and model diagnostics. Source corrections remain available as a [technical appendix](docs/en/corrections.md).

## Reproduce the research

The numerical analyses and 18 checks use Python's standard library (Python 3.10+):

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

Source identities and transformation history are documented in [data provenance](docs/en/provenance.md). The [figure guide](docs/en/figure-guide.md) links each display to its numerical data and generation code; a machine-readable [literature bibliography](references/literature.bib) accompanies the cited research.

To refresh the overview chart after rebuilding the tables, run `python tools/render_overview.py`.
