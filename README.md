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

## Operating cash flow and capacity for expansion

A change in margin can conceal an increase in the amount available to finance the next project. In 2023 Novo Nordisk generated DKK 30,021 million more operating cash than in 2022. Additional tangible investment absorbed DKK 13,660 million of the increase. This left DKK 16,361 million more after those outlays, even though the proportion of sales left over fell. For Lilly, operating cash fell USD 3,345.6 million while investment rose USD 1,593.3 million. The two movements reinforced each other. Even a complete reversal of the increase in physical spending would have restored less than a third of the lost cash surplus.

The [annual accounts](data/annual_financials.csv) also support a simple test of the margin of safety around physical investment. Hold spending at its 2023 level and ask how far operating cash can fall before it ceases to cover that amount. The answer is about 76% at Novo Nordisk and 19% at Lilly. A common 20% decline crosses that threshold for Lilly by USD 55.52 million. Whether that gap requires external financing depends on other commitments and the resources already on hand.

The income statements reveal a different tension. Lilly's gross margin moved closer to Novo Nordisk's between 2022 and 2023, but its research expense rose faster relative to sales. After subtracting recurring research from gross profit the two companies remained about 18.7 percentage points apart relative to sales in both years. Further down Lilly's income statement, the increase in acquired research charges absorbed nearly all of the growth in that intermediate balance. The [paper](docs/en/research-note.md) reconciles these changes with reported net income and separates them from the timing of cash payments.

## Growth duration and the dividend base

Consider two ways a successful launch might affect distributions. It could generate an unusually high payment in one year, followed by a return to the previous path. Or it could raise the starting level for every payment that follows. In the standardized dividend model both cases can produce exactly the same payment in year six. The difference in present value is substantial.

With a current dividend of one, five years of 15% growth, subsequent growth of 3% and a required return of 10%, raising year six growth to 15% for that payment alone adds about 0.14 to value. Keeping the higher base for all subsequent payments adds about 2.14 in total. Evidence about the persistence of income after a launch carries most of the weight in this comparison. A shorter product cycle can still support long-lived distributions if replacement projects arrive in time and earn enough to cover their cost.

Discounting gives another way to read the [valuation results](results/valuation_decomposition.csv). Under the same assumptions about 39.5% of value is attributable to payments beyond year fifteen. A permanent 25% impairment starting then removes almost a tenth of value. The same impairment beginning ten years later costs about half as much. These dates serve as common horizons for comparing timing assumptions across scenarios.

## Weight precision and risk reduction

The estimated minimum occurs near a 52% holding in Novo Nordisk. Equal weights raise quarterly standard deviation by about **0.006 percentage points** relative to that minimum. By comparison, moving from Novo Nordisk alone to equal weights lowers measured volatility by about 2.75 percentage points. Introducing a second position accounts for nearly all of the observed improvement.

The [quarterly observations](results/recomputed_quarterly.csv) help explain why the estimated weights still move so far. In the second quarter of 2023 both stocks gained, yet Novo Nordisk earned less than its sample average while Lilly earned substantially more. Removing that pair eliminates a negative contribution to covariance and a large contribution to Lilly's variance. The estimated Novo Nordisk weight drops to 14%, while equal-weight volatility changes by less than a tenth of a percentage point. The instability concerns which position appears safer relative to the other. It can coexist with a fairly stable estimate of the risk of their average in that particular deletion.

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
