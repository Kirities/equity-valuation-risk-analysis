# 图表说明、数值数据与导出记录

[English](../en/figure-guide.md) · [研究正文](research-note.md)

图表面向仓库阅读与矢量复用。PNG 采用不透明白色背景；SVG 以路径保留字形外观，因此不是可编辑文字。最终物理尺寸和有效栅格分辨率取决于使用位置。导出设置和自动检查不代表期刊格式或无障碍认证。

## 研究图表

| 图表 | 描述与解释 | 数值替代 |
|---|---|---|
| [增长质量](../../figures/fundamentals.svg) | 四个折线面板展示以 2021 年为基期的收入、研发强度、净利率与实物资本开支强度。NVO 为实线圆点，LLY 为虚线方点。NVO 收入指数增长更快，LLY 报告研发强度更高。每家公司三年记录；连线用于比较，不估计未观察到的年度值。 | [六个公司年度指标](../../results/financial_metrics.csv) |
| [现金流质量](../../figures/cashflow-quality.svg) | 配对柱展示四项 2023 年指标占收入比重。LLY 带斜线，NVO 实色；柱从零开始，直接标注数值。经营现金流减实物资本开支是狭义现金指标，不是 FCFE，也未完全统一会计口径。 | [财务指标](../../results/financial_metrics.csv)，筛选 2023 年 |
| [组合稳健性](../../figures/portfolio-robustness.svg) | 左侧实线、虚线、点线分别表示样本相关性及 0.60、0.90 压力情景；相关性增加使波动下降空间缩小。右侧每点删除指定季度后重估 NVO 最小方差权重，虚线为全样本参考。删除变化不是置信区间。 | [505 行曲线](../../results/portfolio_curves.csv)，筛选三种展示相关性；[八条删除诊断](../../results/leave_one_out.csv) |
| [估值情景](../../figures/valuation-regimes.svg) | 左侧热图在全部 25 个单元直接标值，线性色阶覆盖全部数值范围；颜色越深表示股息倍数越高。右侧将四个假设情景分为带斜线的第 1–5 年和实色终值。它们是标准化模型情景，不是公司估值或概率估计。 | [25 个热图单元](../../results/valuation_heatmap.csv)；[四条情景分解](../../results/valuation_decomposition.csv) |
| [研究框架](../../figures/research-framework.svg) | 四个方框组织创新、基本面、估值和组合分析。箭头为概念渠道；位置、框面积和连线不表示实测效应、重要性权重或已拟合因果系统。 | [行业框架](industry-framework.md)与[模型设定](methodology.md) |

## 指标与模型诊断

| 图表 | 描述与解释 | 数值替代 |
|---|---|---|
| [收益衡量](../../figures/return-audit.svg) | 两个面板将源表带斜线收益与实色重算收益并列。NVO 分母修正影响若干值，尤其是 2022Q4；LLY 在舍入内一致。两只股票各八条季度记录，另见[日行情比对](references.md)。 | [十六条原报与重算记录](../../results/recomputed_quarterly.csv) |
| [组合敏感性](../../figures/portfolio-sensitivity.svg) | 三类线型对比样本相关性与相关性为零、一的假设，另用两点标记 50/50 和 80/20 配置。纵轴是季度样本标准差，不是回撤、预期损失或预测区间。 | [组合曲线](../../results/portfolio_curves.csv)，筛选相关系数 0、样本值和 1 |
| [Gordon 敏感性](../../figures/gordon-sensitivity.svg) | 实线、虚线、点线分别表示必要收益率 8%、10%、12% 下的增长敏感性。下一期股息为一。图示保留必要收益率与增长至少相差 0.5 个百分点的部分，比数学适用域 r > g 更窄。 | [单阶段估值曲线](../../results/gordon_curves.csv) |

## 编码与证据

除颜色外，公司身份还按图中需要使用点形、线型、斜线、文字和位置区分；情景曲线也采用不同线型。作为文字使用的颜色已对照白底筛查对比度，热图文字根据所在单元背景选择。这些是针对性检查，不是全部观看条件或色觉差异的完整评估。

财务图展示报告账目，而非从估计总体中重复抽样，因此未为三个年度记录机械添加误差线。情景曲线为确定性比较静态，没有附加概率分布。季度删除范围明确作为观察影响诊断，没有用虚构区间替代缺失的不确定性信息。

## 重建与检查

```bash
python src/build.py
python src/check_project.py --figures
```

[图表清单](../../results/figure_manifest.json)记录导出尺寸、文件大小、不透明性检查、数值路径和数据哈希。[文件检查报告](../../results/artifact_checks.json)记录本地链接、部分双语重复数值、表格维度及书目标识符一致性。它们均为自动本地报告，不证明历史输入有效性、科学正确性、人工认可或期刊合规。

绘图样式限制在临时 `rc_context` 中，导入任一绘图模块均不改变全局样式，两组图不依赖导入顺序。数值导出和绘图代码共用核心分析函数。

## 现金流差距分解

[SVG](../../figures/cash-bridge.svg) · [CSV](../../results/cash_bridge.csv) · [Python](../../src/research_figures.py)
