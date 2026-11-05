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

The two journal articles are also supplied as [BibTeX](../../references/literature.bib), with [retrieved Crossref metadata and verification scope](../../references/literature_metadata.json). Markowitz's bibliographic issue is March 1952; the 2012 online record is a later digitization date. DeMiguel, Garlappi, and Uppal belongs to the May 2009 issue despite its December 2007 online-first date. These records use the issue years consistently. The Wiley page returned HTTP 403 during the present refresh; its issue fields were checked through Crossref. The Oxford publisher issue record was accessible. Neither check is represented as full-text review or human verification.
