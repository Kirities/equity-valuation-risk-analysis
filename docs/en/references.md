# References and source use

[简体中文](../zh-CN/references.md)

The bibliography distinguishes the supplied quarterly data record, primary financial and regulatory documents, and methodological literature. Source checks were recorded on 5 November 2026; the study windows remain 2021–2023 for financial statements and 2022–2023 for quarterly return inputs.

1. Supplied quarterly research record. (2024). Non-public PDF, physical pages 10–11. Analytical inputs are transcribed in `data/source_quarterly.csv`; the source fingerprint and transformation history appear in [data provenance](provenance.md).
2. Board of Governors of the Federal Reserve System, via FRED. [DGS10: Market Yield on U.S. Treasury Securities at 10-Year Constant Maturity, Quoted on an Investment Basis](https://fred.stlouisfed.org/series/DGS10). Used for series identity, annual yield convention, and observation frequency; no live yield is used in the calculations.
3. Novo Nordisk. (2023, September 13). [Novo Nordisk conducts a two-for-one stock split](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=166312). Supports the ADR split ratio and 20 September effective date; also available in the [SEC Form 6-K](https://www.sec.gov/Archives/edgar/data/353278/000117184323005686/f6k_091323.htm).
4. OpenStax. *Principles of Finance*, [§15.1, Risk and Return to an Individual Asset](https://openstax.org/books/principles-finance/pages/15-1-risk-and-return-to-an-individual-asset). Methodological reference for realized returns and volatility.
5. OpenStax. *Principles of Finance*, [§15.2, Risk and Return to Multiple Assets](https://openstax.org/books/principles-finance/pages/15-2-risk-and-return-to-multiple-assets). Methodological reference for portfolio correlation and diversification.
6. OpenStax. *Principles of Finance*, [§11.2, Dividend Discount Models](https://openstax.org/books/principles-finance/pages/11-2-dividend-discount-models-ddms). Methodological reference for dividend timing and constant-growth valuation.
7. OpenStax. *Principles of Finance*, [§6.5, Market Value Ratios](https://openstax.org/books/principles-finance/pages/6-5-market-value-ratios). Methodological reference for P/E and accounting EPS.

Links identify supporting sources; company logos, source screenshots, and third-party charts are not republished.

## Expanded research sources

8. Novo Nordisk. (2024). [Annual Report 2023](https://www.sec.gov/Archives/edgar/data/353278/000162828024002635/nvo-20231231_d2.htm). Primary consolidated income and cash-flow statements, 2021–2023 comparison years, and split-restated per-share data.
9. Eli Lilly and Company. (2024). [2023 Form 10-K](https://www.sec.gov/Archives/edgar/data/59478/000005947824000065/lly-20231231.htm). Primary financial statements, acquired IPR&D, and the consistent 2023 report vintage.
10. Novo Nordisk. (2021, June 4). [Wegovy approved in the US](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=62112). Historical commercialization milestone.
11. US Food and Drug Administration. [Novel Drug Approvals for 2022](https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2022). Records Mounjaro approval on 13 May 2022.
12. US Food and Drug Administration. (2023, November 8). [FDA Approves New Medication for Chronic Weight Management](https://www.fda.gov/news-events/press-announcements/fda-approves-new-medication-chronic-weight-management). Historical Zepbound milestone.
13. Markowitz, H. (1952). [Portfolio Selection](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x). *The Journal of Finance, 7*(1), 77–91. Portfolio covariance framework.
14. DeMiguel, V., Garlappi, L., & Uppal, R. (2009). [Optimal Versus Naive Diversification: How Inefficient is the 1/N Portfolio Strategy?](https://doi.org/10.1093/rfs/hhm075). *The Review of Financial Studies, 22*(5), 1915–1953. Research context for estimation error; not a claim that this repository replicates its empirical study.

## Bibliographic records

The two journal articles are also supplied as [BibTeX](../../references/literature.bib), with [retrieved Crossref metadata and verification scope](../../references/literature_metadata.json). Markowitz's bibliographic issue is March 1952; the 2012 online record is a later digitization date. DeMiguel, Garlappi, and Uppal belongs to the May 2009 issue despite its December 2007 online-first date. These records use the issue years consistently. The Wiley landing record and Crossref issue fields were checked. The Oxford publisher issue record was accessible. Neither check is represented as full-text review or human verification.

## Source reconciliation, 18–19 December 2026

The fingerprint in [provenance](provenance.md) matches the archived PDF. All 64 displayed numbers across the 16 price, dividend and return rows on pp. 10–11 match the transcription. The final Lilly row repeats 2023 Q3 in print and is assigned Q4 by sequence. The SEC statements in items 8 and 9 agree with all 45 populated financial values in [the panel](../../data/annual_financials.csv). For each year the check covered sales, cost of sales, R&D, net profit, operating cash flow, purchases of property and equipment, and diluted EPS. Lilly also reports acquired IPR&D separately. Outflows and expenses enter as magnitudes. The three blank Novo IPR&D fields remain unavailable on this basis.

Items 2–7 were checked for series frequency, ADR timing, return, covariance, dividend and EPS conventions. Items 10–12 support the three US approval milestones only. Both journal records agree with Crossref on authors, issue, pages, dates and DOI. The [Oxford abstract](https://academic.oup.com/rfs/article-abstract/22/5/1915/1592901) discusses estimation error.

### Daily market comparison

Save the two linked Yahoo Finance chart responses as NVO.json and LLY.json in the repository root for the command below (Python 3.10+). The hashes identify the 19 December responses. Live responses can change, including metadata. The [stored comparison](../../results/market_comparison.txt) reports differences in USD per share, vendor minus source.

[Yahoo Finance NVO](https://query1.finance.yahoo.com/v8/finance/chart/NVO?period1=1640995200&period2=1704067200&interval=1d&events=div%2Csplits) · [Yahoo Finance LLY](https://query1.finance.yahoo.com/v8/finance/chart/LLY?period1=1640995200&period2=1704067200&interval=1d&events=div%2Csplits) · [Lilly dividends](https://investor.lilly.com/stock-information/dividends-splits) · [Novo Nordisk ADR](https://www.novonordisk.com/investors/stock-information/dividend.html)

```text
python src/compare_market.py NVO.json LLY.json
NVO SHA-256 46a5f75c6908eaf728d1385750a8ad0bbff53f0a50a1af62f0536b811fbe7599
LLY SHA-256 9cf49525ec28bef2892198c0c194f925cb2e03df309e20d4bac81d6d0efcb0e3
```

Each series spans 501 sessions. Use the first open and last close from daily quote fields rounded to four decimals, plus dividends grouped by event date. The split is already reflected in historical NVO prices. Applying another split factor or using adjusted closes with separate dividends could double count adjustments. Event dates do not establish net ADR cash receipts.

Of 32 prices, 30 agree within USD 0.005. The NVO close on 31 March 2023 is 79.57 versus 77.71 in the record. The LLY open on 3 October 2022 is 325.99 versus 301.00. All eight Lilly dividends agree with both the vendor and issuer. All eight NVO amounts differ. The vendor shows events in Q1 and Q3 each year while the source assigns equal amounts every quarter within each year.

Keeping the same open-to-close formula, the mean quarterly returns change from 9.3185% to 9.3125% for NVO and from 11.9764% to 10.8086% for LLY. Correlation changes from 0.2031 to −0.0424 and the long-only minimum-variance NVO weight from 52.0789% to 49.1423%. The main figures preserve the source record. This sensitivity check cannot recover the 2024 data vintage or establish continuous holding returns.

### Earlier bibliography

The following register covers all 34 links on pp. 28–31. A match identifies a relevant page or indexed title only. Historical editions and full text were not authenticated. The earlier coverage does not supply additional model inputs. In particular, BioSpace dates the Wegovy item to 2021, correcting the 2024 citation. The SEC and issuer sources above take precedence.

| Page | Record | Result |
|---|---|---|
| 28 | [Fortune](https://fortune.com/europe/2024/09/23/novo-nordisk-nokia-risk-mette-frederiksen-denmark/) | Matched |
| 28 | [MSD Manual](https://www.msdmanuals.com/professional/endocrine-and-metabolic-disorders/diabetes-mellitus-and-disorders-of-carbohydrate-metabolism/medications-for-diabetes-mellitus-treatment#Oral-Antihyperglycemic-Medications_v29299822) | Matched |
| 28 | [Morningstar US](https://www.morningstar.com/stocks/obesity-drugs-can-new-firms-take-market-share-eli-lilly-novo-nordisk) | Matched |
| 28 | [About Lilly](https://www.lilly.com/who-we-are/about-lilly) | Matched |
| 28 | [Lilly medicines](https://www.lilly.com/our-medicines/current-medicines) | Matched |
| 28 | [Lilly Q2 2023](https://investor.lilly.com/news-releases/news-release-details/lilly-reports-second-quarter-2023-financial-results-highlights) | Matched |
| 28 | [Lilly tirzepatide](https://investor.lilly.com/news-releases/news-release-details/tirzepatide-reduced-risk-developing-type-2-diabetes-94-adults) | Matched |
| 28 | [St. Louis Fed](https://www.stlouisfed.org/publications/review/2022/02/07/global-supply-chain-disruptions-and-inflation-during-the-covid-19-pandemic) | Matched |
| 28 | [FinanceCharts](https://www.financecharts.com/compare/LLY) | Matched |
| 29 | [FRED DGS10](https://fred.stlouisfed.org/series/DGS10) | Matched |
| 29 | [Morningstar UK](https://global.morningstar.com/en-gb/stocks/why-it-will-be-exceptionally-difficult-to-dethrone-novo-nordisk-and-eli-lilly-s-obesity-drug-duopoly) | Matched |
| 29 | [Hwang 2023, 10.18374/JIBE-23-1.3](https://iabe.org/IABE-DOI/dl.aspx?P=8) | Matched |
| 29 | [IDF Atlas](https://diabetesatlas.org/living-with-diabetes/) | Matched |
| 29 | [Bloomberg](https://www.bloomberg.com/news/features/2024-11-04/ozempic-maker-novo-nordisk-s-new-obesity-drug-targets-biggest-weight-loss-yet) | Original link unresolved |
| 29 | [GlobalData](https://www.globenewswire.com/news-release/2022/07/13/2478726/0/en/Eli-Lilly-and-Co-and-Novo-Nordisk-AS-Among-Leading-Companies-in-the-Type-2-Diabetes-Pipeline-Market-GlobalData-Plc.html) | Matched |
| 29 | [Global Finance](https://gfmag.com/economics-policy-regulation/national-bank-denmark-governor-christian-kettel-thomsen/) | Matched |
| 29 | [WIRED](https://www.wired.com/story/age-of-ozempic-next-generation-new-weight-loss-drugs-ozempic-wegovy-zepbound-mounjaro/) | Matched |
| 29 | [WebMD](https://www.webmd.com/obesity/features/wegovy-insurance-cover-meds) | Matched |
| 29 | [Novo FY2022](https://www.novonordisk.com/content/dam/nncorp/global/en/investors/pdfs/financial-results/2022/Q4-2022-investor-presentation.pdf) | Matched |
| 29 | [Novo research](https://www.novonordisk.com/science-and-technology/research-technologies.html) | Matched |
| 30 | [Novo profile](https://www.novonordisk.com/about/what-we-do.html) | Matched |
| 30 | [TIME](https://time.com/collection/time100-companies-2023/6284877/novo-nordisk/) | Matched |
| 30 | [CNBC](https://www.cnbc.com/2024/10/02/eli-lilly-to-build-4point5-billion-research-and-manufacturing-center.html) | [Lilly announcement](https://investor.lilly.com/news-releases/news-release-details/lilly-announces-new-45-billion-site-lilly-medicine-foundry-drive) confirms the investment |
| 30 | [Benzinga](https://www.benzinga.com/general/biotech/23/11/35938950/novo-nordisks-wegovy-eyes-asian-market-debut-despite-supply-crunch) | Matched |
| 30 | [Reuters](https://www.reuters.com/business/healthcare-pharmaceuticals/novo-nordisk-us-is-priority-weight-loss-drug-over-launching-new-markets-2023-05-04/) | [Syndicated Reuters report, 4 May 2023](https://au.finance.yahoo.com/news/1-novo-nordisk-u-priority-090006554.html) |
| 30 | [S&P 500](https://www.spglobal.com/spdji/en/indices/equity/sp-500/#data) | Matched |
| 30 | [BioSpace](https://www.biospace.com/fda-approves-novo-nordisk-s-wegovy-for-weight-management) | Matched |
| 30 | [CNN](https://edition.cnn.com/2024/11/06/health/compounded-semaglutide-deaths-novo-nordisk-ceo/index.html) | Original link unresolved |
| 30 | [Yahoo Finance buybacks](https://finance.yahoo.com/news/heres-much-stock-eli-lilly-141500569.html) | Original link unresolved |
| 30 | [WEF](https://www.weforum.org/stories/2021/11/diabetes-burdens-rising-health-global/) | Matched |
| 30 | [WHO](https://www.who.int/news-room/fact-sheets/detail/diabetes) | Matched |
| 30 | [LLY](https://finance.yahoo.com/quote/LLY/) | [Historical prices](https://finance.yahoo.com/quote/LLY/history/) and daily chart data checked |
| 31 | [NVO history](https://finance.yahoo.com/quote/NVO/history/) | [Regional history page](https://nz.finance.yahoo.com/quote/NVO/history/) and daily chart data checked |
| 31 | [NVO statistics](https://finance.yahoo.com/quote/NVO/key-statistics/) | Indexed title matched |
