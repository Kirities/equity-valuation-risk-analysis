# 数据、证据与复现指南

[English](../en/data-guide.md) · [研究正文](research-note.md)

## 1. 输入层次

| 输入 | 范围 | 来源与验证 | 解释 |
|---|---|---|---|
| `data/annual_financials.csv` | 两家公司，2021–2023 年，共六个公司年度 | 人工对照各自 2023 年报合并报表核查 | 保留原币种及会计处理的报告账目 |
| `data/source_quarterly.csv` | NVO 与 LLY，2022Q1–2023Q4，共十六行 | 已与原表和[逐日行情](references.md)核对 | 季度期初至期末收益代理 |
| `data/source_registry.json` | 年报身份、报表位置及源文件指纹 | 公开一手链接和研究源标识 | 来源追溯与报告版本控制 |
| `src/research.py` 中的情景输入 | 27 个核心估值组合、15 个相关性与配置压力组合 | 透明研究假设，由测试过的函数计算 | 假设比较静态，非观察数据 |

年度数值是 2023 年报告中可获得的回顾性观察，不是 2021–2023 年始终已知的实时信号，也未用于模拟历史交易。项目于 2026 年 11 月扩展，仍保留截至 2023 年的历史窗口。

## 2. 年度面板字典

`revenue`、`cost_of_sales`、`rd`、`net_income`、`operating_cashflow`、`capex`、`acquired_iprd` 均以指定币种的百万为单位；`diluted_eps` 是每股货币金额，而非百万。`capex` 为购建实物物业与设备的现金流出正值，不是资产余额变动、总投资或折旧。

NVO 采用丹麦克朗，LLY 采用美元。年度比率在同一公司同一年内计算，无需统一币种，但汇率仍可能影响报告收入增长；项目未进行固定汇率重述。NVO EPS 比较数据采用其 2023 年报已按拆股调整的口径。保留 EPS 用于会计追溯，未与不匹配的美元价格相乘生成估值。

礼来收购中在研项目费用独立列示，不计入 `rd` 分子；NVO 对应字段留空，因为当前设计未识别可直接比较的单列科目。空值不是零。来源编号对应[登记文件](../../data/source_registry.json)：

- [诺和诺德 2023 年报](https://www.sec.gov/Archives/edgar/data/353278/000162828024002635/nvo-20231231_d2.htm)：合并利润表、现金流量表与财务摘要。
- [礼来 2023 年 Form 10-K](https://www.sec.gov/Archives/edgar/data/59478/000005947824000065/lly-20231231.htm)：第 8 项经营成果表与现金流量表。

## 3. 季度面板字典

`start_usd` 和 `end_usd` 是原表列示的季度期初和期末价格；`dividend_usd` 按每股现金金额理解，尽管原表标为收益率。`reported_return_pct` 保留原计算，`pdf_page` 为源 PDF 物理页码。LLY 最后一行依据序列及其他表格统一记为 2023Q4，数值不变。

源文引用 Yahoo Finance，但未附有提取日期的供应商导出文件。[逐日对照](references.md)在保留原表的基础上列出价格与股息差异。仓库公开输入以便检查，未暗示其为独立下载的官方总回报序列。[修订记录](corrections.md)与[来源说明](provenance.md)保留这段历史。

## 4. 输出字典

| 输出 | 行数或结构 | 用途 |
|---|---|---|
| [季度复算记录](../../results/recomputed_quarterly.csv) | 16 行 | 修正收益、原报值与百分点差异 |
| [季度汇总](../../results/summary.json) | 单股及两类参考组合 | 均值、样本标准差和配对相关系数 |
| [财务指标](../../results/financial_metrics.csv) | 6 行 | 收入指数、增长、利润率、研发与资本开支强度、现金覆盖 |
| [估值情景](../../results/valuation_scenarios.csv) | 27 行 | 明确阶段现值、终值现值、标准化总值和终值占比 |
| [相关性压力](../../results/correlation_stress.csv) | 15 行 | 三种固定配置在固定单股波动下的敏感性 |
| [季度删除诊断](../../results/leave_one_out.csv) | 8 行 | 每次删除后的权重、相关性和等权标准差 |
| [研究汇总](../../results/research_summary.json) | 嵌套结果 | 年度复合增长、稳定性范围、基准估值及敏感性 |

数值文件保留浮点精度，正文按可读性舍入。27 个核心估值组合不包含更细热图的全部单元，图表代码直接使用同一函数生成展示网格。结果为确定性计算，无需随机种子或随机模拟。

## 5. 运行方式

在仓库根目录，以 Python 3.10 或更高版本运行，无第三方依赖即可复算和测试：

```bash
python src/analysis.py
python src/research.py
python -m unittest discover -s tests -v
```

重新生成九张 PNG/SVG 图需 Python 3.11 或更高版本及绘图依赖：

```bash
python -m pip install -r requirements.txt
python src/build.py
```

`src/build.py` 重新生成数值与两组图表。仓库封面是手工编写的概念 SVG，不是实证图。发布环境为 Python 3.14 与 Matplotlib 3.11.2；顶层版本已固定，但平台与传递依赖未完全锁定。计算模块无需 API 凭证或网络访问。

## 6. 源文件处理

所提供的 PDF 及提取、渲染中间文件不进入公开 Git 文件树。源文件 SHA-256 记录于来源登记和[来源说明](provenance.md)。公开输入包括检查与复现研究所需的分析记录。

一手文件和研究文献保留来源引用。来源标注不表示赞助或认可。

## 7. 图示数据与文件检查

全部数值曲线和估值单元均提供 CSV：`valuation_heatmap.csv`（25 个单元）、`valuation_decomposition.csv`（4 个情景）、`portfolio_curves.csv`（505 个相关性与权重组合）、`gordon_curves.csv`（图中合法的单阶段情景）。核心 27 组估值设计单独保留。[图表指南](figure-guide.md)连接各图的数据表与解释。

重建数值后运行 `python src/check_project.py`，检查本地链接、部分双语重复结果、表格维度及 DOI 一致性。绘图环境中添加 `--figures` 可检查全部九对 PNG/SVG，并生成图表清单。检查记录实现与文件一致性，不验证历史行情来源。
