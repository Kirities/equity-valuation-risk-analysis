"""Generate evidence-bearing plots from the transcribed inputs and explicit scenarios."""
from pathlib import Path
import statistics

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from analysis import compute
from research import figure_curve_data
from plot_style import STYLE, COLORS, TEAL, GOLD, RED

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"


def save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / f"{name}.svg", bbox_inches="tight", metadata={"Date": None})
    fig.savefig(OUT / f"{name}.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def _draw():
    rows, summary = compute()
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.2), layout="constrained")
    for symbol, ax in zip(COLORS, axes):
        group = [r for r in rows if r["symbol"] == symbol]
        positions = list(range(8))
        ax.bar([x - .18 for x in positions], [float(r["reported_return_pct"]) for r in group],
               width=.36, color="#d8dfe6", hatch="///", edgecolor="#697386", linewidth=.6, label="Source-reported return")
        ax.bar([x + .18 for x in positions], [r["recomputed_return_pct"] for r in group],
               width=.36, color=COLORS[symbol], label="Recomputed: beginning-price denominator")
        ax.axhline(0, color="#697386", linewidth=.7)
        ax.set_xticks(positions, [r["quarter"] for r in group], rotation=45, ha="right")
        ax.set(title=symbol, ylabel="Quarterly return (%)", ylim=(-12, 42))
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].legend(fontsize=8, loc="upper left")
    fig.suptitle("Return calculation audit | 2022-2023")
    fig.supxlabel("Source-record inputs; historical prices and dividends remain independently unvalidated", fontsize=9)
    save(fig, "return-audit")

    fig, ax = plt.subplots(figsize=(8.8, 4.8), layout="constrained")
    curves, gordon = figure_curve_data()
    for corr, label, style, color in [(summary["sample_correlation"], "Source-input sample correlation: 0.203", "-", TEAL),
                                      (1.0, "Illustrative correlation: 1.0", "--", GOLD),
                                      (0.0, "Illustrative correlation: 0.0", ":", RED)]:
        selected = [r for r in curves if r["correlation"] == corr]
        ax.plot([r["weight_nvo"] for r in selected], [r["quarterly_sd_pct"] for r in selected], style, color=color, label=label, linewidth=2)
    for p in summary["portfolios"]:
        ax.scatter(p["weight_nvo"], p["sample_quarterly_sd_pct"], color=RED, zorder=4)
        ax.annotate(f" {p['weight_nvo']:.0%} NVO", (p["weight_nvo"], p["sample_quarterly_sd_pct"]), xytext=(4, -15), textcoords="offset points")
    ax.set(xlabel="Portfolio weight in NVO (remaining weight in LLY)", ylabel="Quarterly standard deviation (%)",
           title="Diversification depends on covariance", xlim=(0, 1))
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(fontsize=9)
    fig.supxlabel("Conditional calculation from 8 unverified source-input observations; rebalanced weights, no costs", fontsize=8)
    save(fig, "portfolio-sensitivity")

    fig, ax = plt.subplots(figsize=(8.8, 4.6), layout="constrained")
    for rate, color, style in [(.08, TEAL, "-"), (.10, GOLD, "--"), (.12, RED, ":")]:
        selected = [r for r in gordon if r["required_return"] == rate]
        ax.plot([r["growth"] * 100 for r in selected], [r["value_per_next_dividend"] for r in selected],
                label=f"Required return r = {rate:.0%}", color=color, linestyle=style)
    ax.set(xlabel="Perpetual dividend growth g (%)", ylabel="Value / next-period dividend D1",
           title="Gordon model: sensitivity to the r - g spread", ylim=(0, 210))
    ax.legend()
    ax.spines[["top", "right"]].set_visible(False)
    fig.supxlabel("Illustrative normalized scenarios only; valid domain r > g; not company valuations", fontsize=9)
    save(fig, "gordon-sensitivity")


def main():
    with plt.rc_context(STYLE):
        _draw()


if __name__ == "__main__":
    main()
