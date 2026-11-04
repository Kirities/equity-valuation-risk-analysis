"""Generate evidence-bearing plots from the transcribed inputs and explicit scenarios."""
from pathlib import Path
import statistics

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from analysis import compute, portfolio_sd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
COLORS = {"NVO": "#245b9e", "LLY": "#be4158"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "svg.hashsalt": "finance-audit"})


def save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / f"{name}.svg", bbox_inches="tight", metadata={"Date": None})
    fig.savefig(OUT / f"{name}.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def main():
    rows, summary = compute()
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.2), layout="constrained")
    for symbol, ax in zip(COLORS, axes):
        group = [r for r in rows if r["symbol"] == symbol]
        positions = list(range(8))
        ax.bar([x - .18 for x in positions], [float(r["reported_return_pct"]) for r in group],
               width=.36, color="#b4bfcc", label="Reported in assignment")
        ax.bar([x + .18 for x in positions], [r["recomputed_return_pct"] for r in group],
               width=.36, color=COLORS[symbol], label="Recomputed: beginning-price denominator")
        ax.axhline(0, color="#697386", linewidth=.7)
        ax.set_xticks(positions, [r["quarter"] for r in group], rotation=45, ha="right")
        ax.set(title=symbol, ylabel="Quarterly return (%)", ylim=(-12, 42))
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].legend(fontsize=8, loc="upper left")
    fig.suptitle("Return calculation audit | 2022-2023")
    fig.supxlabel("Inputs transcribed from the assignment; historical prices and dividends remain unverified", fontsize=9)
    save(fig, "return-audit")

    fig, ax = plt.subplots(figsize=(8.8, 4.8), layout="constrained")
    a, b = [summary["assets"][s]["sample_quarterly_sd_pct"] for s in COLORS]
    weights = [i / 100 for i in range(101)]
    for corr, label, style in [(summary["sample_correlation"], "Source-input sample correlation: 0.203", "-"),
                                (1.0, "Illustrative correlation: 1.0", "--"),
                                (0.0, "Illustrative correlation: 0.0", ":")]:
        ax.plot(weights, [portfolio_sd(w, a, b, corr) for w in weights], style, label=label, linewidth=2)
    for p in summary["portfolios"]:
        ax.scatter(p["weight_nvo"], p["sample_quarterly_sd_pct"], color="#be4158", zorder=4)
        ax.annotate(f" {p['weight_nvo']:.0%} NVO", (p["weight_nvo"], p["sample_quarterly_sd_pct"]), xytext=(4, -15), textcoords="offset points")
    ax.set(xlabel="Portfolio weight in NVO (remaining weight in LLY)", ylabel="Quarterly standard deviation (%)",
           title="Diversification depends on covariance", xlim=(0, 1))
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(fontsize=9)
    fig.supxlabel("Conditional calculation from 8 unverified source-input observations; rebalanced weights, no costs", fontsize=8)
    save(fig, "portfolio-sensitivity")

    fig, ax = plt.subplots(figsize=(8.8, 4.6), layout="constrained")
    growths = [i / 1000 for i in range(0, 120)]
    for rate, color in [(.08, "#245b9e"), (.10, "#be4158"), (.12, "#2b8073")]:
        valid = [g for g in growths if rate - g >= .005]
        ax.plot([g * 100 for g in valid], [1 / (rate - g) for g in valid], label=f"Required return r = {rate:.0%}", color=color)
    ax.set(xlabel="Perpetual dividend growth g (%)", ylabel="Value / next-period dividend D1",
           title="Gordon model: sensitivity to the r - g spread", ylim=(0, 210))
    ax.legend()
    ax.spines[["top", "right"]].set_visible(False)
    fig.supxlabel("Illustrative normalized scenarios only; valid domain r > g; not company valuations", fontsize=9)
    save(fig, "gordon-sensitivity")


if __name__ == "__main__":
    main()
