# Data, evidence, and reproduction guide

[简体中文](../zh-CN/data-guide.md) · [Research paper](research-note.md)

## 1. Input layers

| Input | Coverage | Source and validation | Interpretation |
|---|---|---|---|
| `data/annual_financials.csv` | Two companies, 2021–2023; six company-years | Manually checked against consolidated statements in each company's 2023 filing | Reported accounts; currency and accounting treatments retained |
| `data/source_quarterly.csv` | NVO and LLY, 2022Q1–2023Q4; sixteen rows | Visually transcribed from earlier research; arithmetic verified, underlying market history not independently reconstructed | Quarterly opening-to-closing return proxies |
| `data/source_registry.json` | Filing identities, statement locations, source fingerprint | Public primary-source links and research-source identity | Provenance and report-vintage control |
| Scenario inputs in `src/research.py` | 27 core valuation combinations and 15 correlation/allocation stress combinations | Explicit research assumptions evaluated by tested functions | Hypothetical comparative statics, not observations |

Annual figures are retrospective observations available in the 2023 filings, not an investable point-in-time signal available throughout 2021–2023. They are not used to simulate historical trading decisions. The study was expanded in November 2026 while retaining a historical window ending in 2023.

## 2. Annual panel dictionary

`revenue`, `cost_of_sales`, `rd`, `net_income`, `operating_cashflow`, `capex`, and `acquired_iprd` are amounts in millions of the stated reporting currency. `diluted_eps` is currency per share, not millions. `capex` is the positive magnitude of cash purchases of tangible property and equipment. It is not the change in the asset balance, total investment, or depreciation.

NVO is recorded in DKK and LLY in USD. The annual ratios are calculated within a company-year, so a common currency is unnecessary for those ratios; exchange-rate effects can still affect each company's reported revenue growth. No constant-currency restatement is implied. NVO EPS comparatives use the split-restated basis shown in its 2023 report. EPS is retained for accounting traceability, not multiplied by a mismatched US price to generate a valuation.

Lilly's acquired IPR&D is a separate expense, not part of the `rd` numerator. NVO's corresponding field is blank because this design does not identify a directly comparable separate line. Blank does not mean zero. The source IDs resolve to the [registry](../../data/source_registry.json):

- [Novo Nordisk Annual Report 2023](https://www.sec.gov/Archives/edgar/data/353278/000162828024002635/nvo-20231231_d2.htm): consolidated income statement, cash-flow statement, and financial highlights.
- [Lilly 2023 Form 10-K](https://www.sec.gov/Archives/edgar/data/59478/000005947824000065/lly-20231231.htm): Item 8 statements of operations and cash flows.

## 3. Quarterly panel dictionary

`start_usd` and `end_usd` are the displayed quarter opening and closing inputs; `dividend_usd` is the displayed cash amount per share, despite the original table's yield label. `reported_return_pct` preserves the source calculation; `pdf_page` is the physical source-PDF page. The final LLY row's quarter label is normalized to 2023Q4 based on sequence and the source's other tables, without altering numerical values.

The source cites Yahoo Finance, but no dated provider export was supplied. Repeated dividend inputs, price adjustment treatment, and the correspondence between opening and previous closing prices remain validation tasks. The repository exposes the inputs rather than implying an independently downloaded official total-return series. The [correction register](corrections.md) and [provenance](provenance.md) retain this history.

## 4. Output dictionary

| Output | Rows or structure | Role |
|---|---|---|
| [Recomputed quarterly records](../../results/recomputed_quarterly.csv) | 16 rows | Corrected returns, reported values, percentage-point differences |
| [Quarterly summary](../../results/summary.json) | Assets and two reference portfolios | Means, sample SDs, paired correlation |
| [Financial metrics](../../results/financial_metrics.csv) | 6 rows | Indexed revenue, growth, margins, research/capex intensity, cash coverage |
| [Valuation scenarios](../../results/valuation_scenarios.csv) | 27 rows | Explicit-stage PV, terminal PV, normalized total value, terminal share |
| [Correlation stress](../../results/correlation_stress.csv) | 15 rows | Fixed-volatility correlation sensitivity at three allocations |
| [Quarter deletion diagnostics](../../results/leave_one_out.csv) | 8 rows | Refit weight, correlation, and equal-weight SD after each omission |
| [Research summary](../../results/research_summary.json) | Nested results | Annual CAGRs, stability ranges, base valuation, and model sensitivity |

Numerical files retain floating-point precision; prose rounds for readability. The 27 core valuation cases are not all of the finer heatmap cells. Figure code generates those cells directly using the same model function. Results are deterministic, with no random seed or stochastic simulation required.

## 5. Execution

From the repository root, Python 3.10+ can reproduce the numerical outputs and run the tests without third-party packages:

```bash
python src/analysis.py
python src/research.py
python -m unittest discover -s tests -v
```

For all eight figures in PNG/SVG, use Python 3.11+ and the plotting dependency:

```bash
python -m pip install -r requirements.txt
python src/build.py
```

`src/build.py` rebuilds the numerical outputs and both figure sets. The repository cover is a hand-authored conceptual SVG, not an empirical chart. The publication run used Python 3.14 and Matplotlib 3.11.2; top-level plotting versions are pinned, while platform and transitive dependencies are not fully locked. The calculation modules require no API credentials or network access.

## 6. Source handling

The supplied PDF and working extraction/rendering files remain outside the public Git tree. Its SHA-256 fingerprint is recorded in the registry and [provenance note](provenance.md). Public inputs contain the analytical records required to inspect and reproduce the study.

Primary documents and research literature retain their source citations. Source attribution does not imply sponsorship or endorsement.

## 7. Display data and artifact checks

All displayed numerical curves and valuation cells have CSV alternatives: `valuation_heatmap.csv` (25 cells), `valuation_decomposition.csv` (4 scenarios), `portfolio_curves.csv` (505 correlation/weight combinations), and `gordon_curves.csv` (valid displayed one-stage cases). The core 27-case valuation design remains separate. The [figure guide](figure-guide.md) maps each figure to these tables and its interpretation.

Run `python src/check_project.py` after regenerating numerical results to check local links, selected repeated bilingual results, table dimensions, and DOI agreement. Add `--figures` in the plotting environment to inspect all eight PNG/SVG pairs and write the figure manifest. These local checks record implementation and artifact consistency; they do not validate the historical market-data source.
