# 参考来源与使用方式

[English](../en/references.md)

书目区分所提供的季度研究记录、一手财务与监管文件及方法文献。来源核查记录于 2026 年 11 月 5 日；财务窗口仍为 2021–2023 年，季度收益输入窗口为 2022–2023 年。

1. 所提供的季度研究记录（2024）。非公开 PDF，物理第 10–11 页。分析输入转录于 `data/source_quarterly.csv`；文件指纹与变换历史见[数据来源](provenance.md)。
2. 美国联邦储备理事会，经 FRED 发布。[DGS10：十年期恒定期限美国国债市场收益率](https://fred.stlouisfed.org/series/DGS10)。用于确认序列定义、年率报价及观察频率，计算未使用当前实时收益率。
3. Novo Nordisk（2023 年 9 月 13 日）。[一拆二公告](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=166312)。支持 ADR 拆股比例与 9 月 20 日生效日期；另见 [SEC Form 6-K](https://www.sec.gov/Archives/edgar/data/353278/000117184323005686/f6k_091323.htm)。
4. OpenStax，*Principles of Finance*，[第 15.1 节：单一资产的风险与收益](https://openstax.org/books/principles-finance/pages/15-1-risk-and-return-to-an-individual-asset)。作为已实现收益和波动率的方法参考。
5. OpenStax，*Principles of Finance*，[第 15.2 节：多资产风险与收益](https://openstax.org/books/principles-finance/pages/15-2-risk-and-return-to-multiple-assets)。作为组合相关性和分散化的方法参考。
6. OpenStax，*Principles of Finance*，[第 11.2 节：股息折现模型](https://openstax.org/books/principles-finance/pages/11-2-dividend-discount-models-ddms)。作为股息时点和恒定增长估值的方法参考。
7. OpenStax，*Principles of Finance*，[第 6.5 节：市场价值比率](https://openstax.org/books/principles-finance/pages/6-5-market-value-ratios)。作为 P/E 与会计 EPS 的方法参考。

链接用于标明支持来源，不转载公司标识、原表截图或第三方图表。

## 扩展研究来源

8. Novo Nordisk（2024）。[2023 年报](https://www.sec.gov/Archives/edgar/data/353278/000162828024002635/nvo-20231231_d2.htm)。采用合并利润表、现金流量表、2021–2023 年比较数据及按拆股调整的每股指标。
9. Eli Lilly and Company（2024）。[2023 年 Form 10-K](https://www.sec.gov/Archives/edgar/data/59478/000005947824000065/lly-20231231.htm)。采用一手财务报表、收购中在研项目费用及统一 2023 年报告版本。
10. Novo Nordisk（2021 年 6 月 4 日）。[Wegovy 在美国获批](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=62112)。历史商业化节点。
11. 美国食品药品监督管理局。[2022 年新药批准目录](https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2022)。记录 Mounjaro 于 2022 年 5 月 13 日获批。
12. 美国食品药品监督管理局（2023 年 11 月 8 日）。[慢性体重管理新药批准公告](https://www.fda.gov/news-events/press-announcements/fda-approves-new-medication-chronic-weight-management)。Zepbound 历史节点。
13. Markowitz, H.（1952）。[Portfolio Selection](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x)。*The Journal of Finance, 7*(1)，77–91。组合协方差框架。
14. DeMiguel, V., Garlappi, L., & Uppal, R.（2009）。[Optimal Versus Naive Diversification: How Inefficient is the 1/N Portfolio Strategy?](https://doi.org/10.1093/rfs/hhm075)。*The Review of Financial Studies, 22*(5)，1915–1953。估计误差研究背景，不表示本项目复现其完整实证研究。

## 书目记录

两篇期刊论文附有 [BibTeX](../../references/literature.bib)和[获取的 Crossref 元数据及核查范围](../../references/literature_metadata.json)。Markowitz 的期刊卷期为 1952 年 3 月，2012 年在线日期属于后期数字化；DeMiguel、Garlappi 与 Uppal 对应 2009 年 5 月卷期，尽管其在线优先日期为 2007 年 12 月。引用统一采用卷期年份。已核对 Wiley 题录与 Crossref 卷期字段。Oxford 出版方卷期记录可访问。这些检查不被表述为全文审阅或人工验证。

## 2026 年 12 月 18—19 日来源复核

原件指纹与[来源说明](provenance.md)一致。PDF 第 10—11 页共 16 行，期初价、期末价、股息和原报收益共 64 个数字均与录入值一致。礼来末行原文重复标为 2023 年第三季度，按顺序归入第四季度。第 8、9 项 SEC 文件与[财务表](../../data/annual_financials.csv)全部 45 个非空财务数值一致。逐年核对收入、销售成本、研发费用、净利润、经营现金流、购置固定资产支出、稀释每股收益，另核对礼来收购中在研项目费用。费用及流出按绝对值录入。诺和诺德缺少同口径的收购中在研项目费用，三格留空。

第 2—7 项核对了序列频率、ADR 拆股时点、收益、协方差、股息与每股收益口径。第 10—12 项仅支持三次美国审批事件。两篇期刊文献的作者、卷期、页码、日期和 DOI 均与 Crossref 一致。[牛津期刊摘要](https://academic.oup.com/rfs/article-abstract/22/5/1915/1592901)讨论了估计误差。

### 逐日行情对照

将下列 Yahoo Finance 两份行情响应分别保存为仓库根目录下的 NVO.json 和 LLY.json，再用 Python 3.10 或以上版本运行下述命令。哈希值对应 12 月 19 日下载的响应。实时响应及元数据可能变化。[对照结果](../../results/market_comparison.txt)列出行情商减原表的差额，单位为美元/股。

[Yahoo Finance NVO](https://query1.finance.yahoo.com/v8/finance/chart/NVO?period1=1640995200&period2=1704067200&interval=1d&events=div%2Csplits) · [Yahoo Finance LLY](https://query1.finance.yahoo.com/v8/finance/chart/LLY?period1=1640995200&period2=1704067200&interval=1d&events=div%2Csplits) · [Lilly dividends](https://investor.lilly.com/stock-information/dividends-splits) · [Novo Nordisk ADR](https://www.novonordisk.com/investors/stock-information/dividend.html)

```text
python src/compare_market.py NVO.json LLY.json
NVO SHA-256 46a5f75c6908eaf728d1385750a8ad0bbff53f0a50a1af62f0536b811fbe7599
LLY SHA-256 9cf49525ec28bef2892198c0c194f925cb2e03df309e20d4bac81d6d0efcb0e3
```

两只证券各有 501 个交易日。取每日行情字段中的季初首日开盘价、季末末日收盘价，保留四位小数，并按事件日期汇总股息。NVO 历史价格已反映拆股，再次调整或将复权收盘价与股息相加可能重复计算。事件日期不能证明 ADR 实际净到账金额。

32 个价格中有 30 个差额不超过 0.005 美元。NVO 于 2023 年 3 月 31 日收盘价为 79.57，原表为 77.71。LLY 于 2022 年 10 月 3 日开盘价为 325.99，原表为 301.00。礼来八个季度的股息均与行情商及发行人记录相符。NVO 八个季度均不符，行情商每年只在第一、第三季度列有事件，原表在同年四个季度填列相等金额。

保持开盘至收盘的收益计算方法不变，NVO 季均收益从 9.3185% 变为 9.3125%，LLY 从 11.9764% 变为 10.8086%。相关系数从 0.2031 变为 −0.0424，只做多的最小方差组合中 NVO 权重从 52.0789% 变为 49.1423%。主图保留原表。对照无法恢复 2024 年的历史数据版本，也无法证明连续持有收益。

### 原件书目

下表逐项列出第 28—31 页的 34 个链接。匹配仅表示找到相应页面或索引题名，未核定历史版本或全文。原件背景资料不增加模型输入。BioSpace 的 Wegovy 文章发表于 2021 年，原件误标为 2024 年。实际分析优先使用上述 SEC 文件和发行人资料。

| 页码 | 来源 | 结果 |
|---|---|---|
| 28 | [Fortune](https://fortune.com/europe/2024/09/23/novo-nordisk-nokia-risk-mette-frederiksen-denmark/) | 匹配 |
| 28 | [MSD Manual](https://www.msdmanuals.com/professional/endocrine-and-metabolic-disorders/diabetes-mellitus-and-disorders-of-carbohydrate-metabolism/medications-for-diabetes-mellitus-treatment#Oral-Antihyperglycemic-Medications_v29299822) | 匹配 |
| 28 | [Morningstar US](https://www.morningstar.com/stocks/obesity-drugs-can-new-firms-take-market-share-eli-lilly-novo-nordisk) | 匹配 |
| 28 | [About Lilly](https://www.lilly.com/who-we-are/about-lilly) | 匹配 |
| 28 | [Lilly medicines](https://www.lilly.com/our-medicines/current-medicines) | 匹配 |
| 28 | [Lilly Q2 2023](https://investor.lilly.com/news-releases/news-release-details/lilly-reports-second-quarter-2023-financial-results-highlights) | 匹配 |
| 28 | [Lilly tirzepatide](https://investor.lilly.com/news-releases/news-release-details/tirzepatide-reduced-risk-developing-type-2-diabetes-94-adults) | 匹配 |
| 28 | [St. Louis Fed](https://www.stlouisfed.org/publications/review/2022/02/07/global-supply-chain-disruptions-and-inflation-during-the-covid-19-pandemic) | 匹配 |
| 28 | [FinanceCharts](https://www.financecharts.com/compare/LLY) | 匹配 |
| 29 | [FRED DGS10](https://fred.stlouisfed.org/series/DGS10) | 匹配 |
| 29 | [Morningstar UK](https://global.morningstar.com/en-gb/stocks/why-it-will-be-exceptionally-difficult-to-dethrone-novo-nordisk-and-eli-lilly-s-obesity-drug-duopoly) | 匹配 |
| 29 | [Hwang 2023, 10.18374/JIBE-23-1.3](https://iabe.org/IABE-DOI/dl.aspx?P=8) | 匹配 |
| 29 | [IDF Atlas](https://diabetesatlas.org/living-with-diabetes/) | 匹配 |
| 29 | [Bloomberg](https://www.bloomberg.com/news/features/2024-11-04/ozempic-maker-novo-nordisk-s-new-obesity-drug-targets-biggest-weight-loss-yet) | 原链接未核实 |
| 29 | [GlobalData](https://www.globenewswire.com/news-release/2022/07/13/2478726/0/en/Eli-Lilly-and-Co-and-Novo-Nordisk-AS-Among-Leading-Companies-in-the-Type-2-Diabetes-Pipeline-Market-GlobalData-Plc.html) | 匹配 |
| 29 | [Global Finance](https://gfmag.com/economics-policy-regulation/national-bank-denmark-governor-christian-kettel-thomsen/) | 匹配 |
| 29 | [WIRED](https://www.wired.com/story/age-of-ozempic-next-generation-new-weight-loss-drugs-ozempic-wegovy-zepbound-mounjaro/) | 匹配 |
| 29 | [WebMD](https://www.webmd.com/obesity/features/wegovy-insurance-cover-meds) | 匹配 |
| 29 | [Novo FY2022](https://www.novonordisk.com/content/dam/nncorp/global/en/investors/pdfs/financial-results/2022/Q4-2022-investor-presentation.pdf) | 匹配 |
| 29 | [Novo research](https://www.novonordisk.com/science-and-technology/research-technologies.html) | 匹配 |
| 30 | [Novo profile](https://www.novonordisk.com/about/what-we-do.html) | 匹配 |
| 30 | [TIME](https://time.com/collection/time100-companies-2023/6284877/novo-nordisk/) | 匹配 |
| 30 | [CNBC](https://www.cnbc.com/2024/10/02/eli-lilly-to-build-4point5-billion-research-and-manufacturing-center.html) | [礼来公告](https://investor.lilly.com/news-releases/news-release-details/lilly-announces-new-45-billion-site-lilly-medicine-foundry-drive)确认投资计划 |
| 30 | [Benzinga](https://www.benzinga.com/general/biotech/23/11/35938950/novo-nordisks-wegovy-eyes-asian-market-debut-despite-supply-crunch) | 匹配 |
| 30 | [Reuters](https://www.reuters.com/business/healthcare-pharmaceuticals/novo-nordisk-us-is-priority-weight-loss-drug-over-launching-new-markets-2023-05-04/) | [路透社转载稿，2023 年 5 月 4 日](https://au.finance.yahoo.com/news/1-novo-nordisk-u-priority-090006554.html) |
| 30 | [S&P 500](https://www.spglobal.com/spdji/en/indices/equity/sp-500/#data) | 匹配 |
| 30 | [BioSpace](https://www.biospace.com/fda-approves-novo-nordisk-s-wegovy-for-weight-management) | 匹配 |
| 30 | [CNN](https://edition.cnn.com/2024/11/06/health/compounded-semaglutide-deaths-novo-nordisk-ceo/index.html) | 原链接未核实 |
| 30 | [Yahoo Finance buybacks](https://finance.yahoo.com/news/heres-much-stock-eli-lilly-141500569.html) | 原链接未核实 |
| 30 | [WEF](https://www.weforum.org/stories/2021/11/diabetes-burdens-rising-health-global/) | 匹配 |
| 30 | [WHO](https://www.who.int/news-room/fact-sheets/detail/diabetes) | 匹配 |
| 30 | [LLY](https://finance.yahoo.com/quote/LLY/) | 已核对[历史行情](https://finance.yahoo.com/quote/LLY/history/)和日线数据 |
| 31 | [NVO history](https://finance.yahoo.com/quote/NVO/history/) | 已核对[区域历史行情页](https://nz.finance.yahoo.com/quote/NVO/history/)和日线数据 |
| 31 | [NVO statistics](https://finance.yahoo.com/quote/NVO/key-statistics/) | 已核对索引标题 |
