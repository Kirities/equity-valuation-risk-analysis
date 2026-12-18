"""Shared figure styles; callers apply STYLE through a temporary rc_context."""
NAVY, TEAL, GOLD, RED = "#182d48", "#187d8d", "#90662d", "#a44151"
COLORS = {"NVO": TEAL, "LLY": GOLD}
MARKERS = {"NVO": "o", "LLY": "s"}
LINESTYLES = {"NVO": "-", "LLY": "--"}
STYLE = {"font.family": "DejaVu Sans", "font.size": 10, "axes.titlesize": 12,
         "axes.labelcolor": NAVY, "text.color": NAVY, "axes.edgecolor": "#cad2dc",
         "figure.facecolor": "white", "savefig.facecolor": "white",
         "svg.hashsalt": "pharma-research", "svg.fonttype": "path"}


def contrast_ratio(first, second):
    def luminance(color):
        channels = [int(color.lstrip("#")[i:i+2], 16) / 255 for i in (0, 2, 4)]
        linear = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in channels]
        return sum(x * w for x, w in zip(linear, (.2126, .7152, .0722)))
    high, low = sorted((luminance(first), luminance(second)), reverse=True)
    return (high + .05) / (low + .05)


def export_svg(fig, path):
    """Stabilize file hashes across platforms and remove path padding."""
    fig.savefig(path, bbox_inches="tight", facecolor="white", metadata={"Date": None})
    lines = path.read_text(encoding="utf-8").splitlines()
    path.write_text("\n".join(line.rstrip() for line in lines) + "\n",
                    encoding="utf-8", newline="\n")
