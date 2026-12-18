"""Publication figures for the comparative pharmaceutical equity study."""
from pathlib import Path
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.colors import LinearSegmentedColormap, to_hex
from analysis import compute, portfolio_sd
from research import fundamentals, robustness, valuation_display_data, figure_curve_data
from plot_style import export_svg, STYLE, COLORS, MARKERS, LINESTYLES, NAVY, TEAL, GOLD, RED, contrast_ratio

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"


def polish(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#e4e9ef", linewidth=.7, zorder=0)
    ax.set_axisbelow(True)


def save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / (name + ".png"), dpi=180, bbox_inches="tight", facecolor="white")
    export_svg(fig, OUT / f"{name}.svg")
    plt.close(fig)


def draw_fundamentals():
    panel, _ = fundamentals()
    fig, axes = plt.subplots(2, 2, figsize=(12, 7.5), layout="constrained")
    fields = [("revenue_index_2021", "01  Revenue expansion", "Index, 2021 = 100"),
              ("rd_intensity_pct", "02  Research reinvestment", "R&D / revenue (%)"),
              ("net_margin_pct", "03  Earnings conversion", "Net income / revenue (%)"),
              ("capex_intensity_pct", "04  Capacity commitment", "Tangible capex / revenue (%)")]
    for ax, (field, title, label) in zip(axes.flat, fields):
        for s in COLORS:
            data = [r for r in panel if r["symbol"] == s]
            x, y = [r["year"] for r in data], [r[field] for r in data]
            ax.plot(x, y, marker=MARKERS[s], linestyle=LINESTYLES[s], color=COLORS[s], label=s, linewidth=2.5, markersize=6)
            ax.annotate(f"{y[-1]:.1f}", (x[-1], y[-1]), xytext=(7, 0), textcoords="offset points", va="center", color=COLORS[s], weight="bold")
        ax.set(title=title, ylabel=label, xticks=[2021, 2022, 2023], xlim=(2020.9, 2023.45))
        polish(ax)
    axes[0, 0].legend(frameon=False)
    fig.suptitle("Growth quality across the innovation cycle", fontsize=18, weight="bold")
    fig.supxlabel("2023 filing vintage | Within-company growth and reported ratios | IFRS / US GAAP differences remain", fontsize=9)
    save(fig, "fundamentals")


def draw_cashflow():
    panel, _ = fundamentals()
    metrics = [("net_margin_pct", "Net income"), ("cfo_margin_pct", "Operating cash flow"),
               ("capex_intensity_pct", "Tangible capex"), ("cfo_less_capex_margin_pct", "CFO less capex")]
    fig, ax = plt.subplots(figsize=(11, 4.8), layout="constrained")
    for j, s in enumerate(COLORS):
        row = next(r for r in panel if r["symbol"] == s and r["year"] == 2023)
        x = [i + (j - .5) * .32 for i in range(len(metrics))]
        y = [row[key] for key, _ in metrics]
        bars = ax.bar(x, y, width=.29, color=COLORS[s], label=s,
                      hatch="///" if s == "LLY" else "", edgecolor=NAVY, linewidth=.6)
        ax.bar_label(bars, labels=[f"{v:.1f}%" for v in y], padding=5, fontsize=10)
    ax.set(xticks=range(len(metrics)), xticklabels=[label for _, label in metrics],
           ylabel="Share of revenue (%)", ylim=(0, 55), title="Earnings, cash generation, and reinvestment | 2023")
    ax.legend(frameon=False)
    polish(ax)
    fig.supxlabel("CFO less tangible capex is a narrow cash measure, without harmonization for acquisitions or accounting differences", fontsize=9)
    save(fig, "cashflow-quality")


def draw_robustness():
    result = robustness()
    _, s = compute()
    curves, _ = figure_curve_data()
    fig, axes = plt.subplots(1, 2, figsize=(12, 5), layout="constrained", gridspec_kw={"width_ratios": [1.05, 1]})
    for corr, color, style, label in [(s["sample_correlation"], TEAL, "-", "Sample correlation: 0.203"),
                                      (.6, GOLD, "--", "Stress: correlation 0.60"),
                                      (.9, RED, ":", "Stress: correlation 0.90")]:
        selected = [r for r in curves if r["correlation"] == corr]
        axes[0].plot([r["weight_nvo"] for r in selected], [r["quarterly_sd_pct"] for r in selected],
                     color=color, linestyle=style, label=label, lw=2.2)
    axes[0].set(xlabel="NVO weight", ylabel="Quarterly volatility (%)", title="01  Correlation regime sensitivity", xlim=(0, 1))
    axes[0].legend(frameon=False, fontsize=9, loc="lower left")
    d = result["leave_one_out"]
    y = list(range(8))
    axes[1].hlines(y, 0, [r["minimum_variance_nvo_weight"] * 100 for r in d], color="#dce3eb", lw=2)
    axes[1].scatter([r["minimum_variance_nvo_weight"] * 100 for r in d], y, color=TEAL, s=40, zorder=3)
    axes[1].axvline(result["baseline_minimum_variance_nvo_weight"] * 100, color=GOLD, ls="--", label="Full-sample estimate")
    axes[1].set(yticks=y, yticklabels=[r["omitted_quarter"] for r in d], xlabel="Estimated NVO weight (%)",
                ylabel="Quarter omitted", title="02  Allocation sensitivity", xlim=(0, 100))
    axes[1].invert_yaxis()
    axes[1].legend(frameon=False, fontsize=9, loc="lower right")
    for ax in axes: polish(ax)
    fig.suptitle("Diversification can survive; precise weights may not", fontsize=17, weight="bold")
    fig.supxlabel("Eight legacy quarterly return proxies | Correlation stresses are hypothetical | Deletion refits use seven observations", fontsize=9)
    save(fig, "portfolio-robustness")


def draw_valuation():
    heatmap, values = valuation_display_data()
    rates = [.08, .09, .10, .11, .12]
    growths = [.01, .02, .03, .04, .05]
    grid = [[next(row["value"] for row in heatmap if row["discount_rate"] == r and row["terminal_growth"] == g)
             for g in growths] for r in rates]
    fig, axes = plt.subplots(1, 2, figsize=(12, 5), layout="constrained")
    cmap = LinearSegmentedColormap.from_list("pharma", ["#f0f4f6", "#8bbcc2", TEAL, NAVY])
    all_values = [row["value"] for row in heatmap]
    im = axes[0].imshow(grid, cmap=cmap, aspect="auto", interpolation="nearest",
                        vmin=math.floor(min(all_values) / 5) * 5, vmax=math.ceil(max(all_values) / 5) * 5)
    for i, line in enumerate(grid):
        for j, value in enumerate(line):
            background = to_hex(im.cmap(im.norm(value)))
            foreground = max((NAVY, "#ffffff"), key=lambda color: contrast_ratio(color, background))
            axes[0].text(j, i, f"{value:.1f}", ha="center", va="center", color=foreground)
    axes[0].set(xticks=range(5), xticklabels=[f"{g:.0%}" for g in growths], yticks=range(5), yticklabels=[f"{r:.0%}" for r in rates],
                xlabel="Terminal dividend growth", ylabel="Required equity return", title="01  Value / current dividend D0")
    fig.colorbar(im, ax=axes[0], shrink=.8, label="Normalized value (x)")
    axes[1].barh(range(4), [v["explicit_pv"] for v in values], color=GOLD, label="Years 1-5",
                 hatch="///", edgecolor=NAVY, linewidth=.5)
    axes[1].barh(range(4), [v["terminal_pv"] for v in values], left=[v["explicit_pv"] for v in values], color=TEAL, label="Terminal component")
    axes[1].set(yticks=range(4), yticklabels=[s["scenario"] for s in values], xlabel="Value / current dividend D0", title="02  Where valuation risk resides", xlim=(0, 28))
    for i, v in enumerate(values): axes[1].text(v["value"] + .4, i, f"{v['value']:.1f}", va="center", fontsize=9)
    axes[1].invert_yaxis()
    axes[1].set_xlabel("Value / current dividend D0\nHatched: years 1-5; solid: terminal component")
    polish(axes[1])
    fig.suptitle("Innovation value is sensitive to the distant future", fontsize=17, weight="bold")
    fig.supxlabel("Hypothetical dividends: D0 = 1, five-year high-growth stage (base 15%), terminal growth 3%, required return 10%", fontsize=9)
    save(fig, "valuation-regimes")


def draw_framework():
    fig, ax = plt.subplots(figsize=(12, 4.7), layout="constrained")
    ax.set(xlim=(0, 12), ylim=(0, 4)); ax.axis("off")
    blocks = [(0.15, "INNOVATION", "Clinical milestones\nAccess and reimbursement\nCapacity and competition", TEAL),
              (3.2, "FUNDAMENTALS", "Revenue conversion\nResearch reinvestment\nCash generation", NAVY),
              (6.25, "VALUATION", "Growth duration\nDiscount-rate exposure\nTerminal assumptions", TEAL),
              (9.3, "PORTFOLIO", "Covariance structure\nCorrelation regimes\nAllocation stability", NAVY)]
    for x, title, body, color in blocks:
        ax.add_patch(FancyBboxPatch((x, 1.25), 2.55, 2.0, boxstyle="round,pad=.04,rounding_size=.09", facecolor=color, edgecolor="none"))
        ax.text(x + .2, 2.85, title, color="white", weight="bold", fontsize=11)
        ax.text(x + .2, 2.1, body, color="#e4edf2", va="center", fontsize=10, linespacing=1.9)
    for start in (2.75, 5.8, 8.85):
        ax.add_patch(FancyArrowPatch((start, 2.2), (start + .35, 2.2), arrowstyle="-|>", mutation_scale=15, color=GOLD, lw=1.8))
    ax.plot([1.4, 10.6], [.65, .65], color=GOLD, lw=2)
    ax.text(6, .25, "Shared shocks connect the firms; different cash-flow and valuation exposures shape the outcome.", ha="center", fontsize=11)
    ax.set_title("From therapeutic innovation to equity risk", loc="left", fontsize=20, weight="bold", pad=15)
    fig.supxlabel("Conceptual framework: arrows describe analytical channels, not estimated causal effects", fontsize=9)
    save(fig, "research-framework")


def draw_bridge():
    from research import bridge_data
    rows = bridge_data()
    fig, axes = plt.subplots(1, 4, figsize=(12, 4.7), sharey=True, layout="constrained")
    for ax, key, title, color in zip(
        axes, ("income_pp", "conversion_pp", "investment_pp", "gap_pp"),
        ("Net income", "CFO less income", "Less capex", "Cash margin gap"),
        (TEAL, GOLD, RED, NAVY)
    ):
        ax.set_title(title, loc="left", weight="bold")
        ax.axvline(0, color="#a7b5c6", lw=1)
        for i, row in enumerate(rows):
            v = row[key]
            ax.hlines(i, 0, v, color=color, lw=3)
            ax.scatter(v, i, color=color, s=24)
            ax.text(max(v, 0) + 1.3, i, f"{v:+.2f}", va="center", fontsize=9)
        ax.set(xlim=(-3, 45), xticks=[0, 10, 20, 30, 40], ylim=(6.6, -.6))
        ax.set_yticks(range(7), [r["years"].replace("+", " + ") for r in rows])
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, pad=6)
        for y in (2.5, 5.5):
            ax.axhline(y, color="#cad2dc", lw=.8)
    fig.suptitle("Cash after tangible investment   /   Novo Nordisk less Eli Lilly", weight="bold")
    fig.supxlabel("Percentage points of revenue   |   Each firm pools amounts over the indicated years", fontsize=10)
    save(fig, "cash-bridge")


def main():
    with plt.rc_context(STYLE):
        draw_bridge()
        draw_fundamentals()
        draw_cashflow()
        draw_robustness()
        draw_valuation()
        draw_framework()


if __name__ == "__main__":
    main()
