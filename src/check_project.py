"""Offline checks of local report links, key numeric consistency, and figure exports.

Run after the numerical build. --figures additionally requires Pillow and Matplotlib.
The report records automated checks, not a scientific or accessibility certification.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]

FIGURE_DATA = {
    "cash-bridge": ["results/cash_bridge.csv"],
    "fundamentals": ["results/financial_metrics.csv"],
    "cashflow-quality": ["results/financial_metrics.csv"],
    "portfolio-robustness": ["results/portfolio_curves.csv", "results/leave_one_out.csv"],
    "valuation-regimes": ["results/valuation_heatmap.csv", "results/valuation_decomposition.csv"],
    "research-framework": [],
    "return-audit": ["results/recomputed_quarterly.csv"],
    "portfolio-sensitivity": ["results/portfolio_curves.csv"],
    "gordon-sensitivity": ["results/gordon_curves.csv"],
}


def read_csv(path):
    with (ROOT/path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--figures", action="store_true")
    args = parser.parse_args()
    errors = []
    docs = [ROOT/"README.md", ROOT/"README.zh-CN.md", *sorted((ROOT/"docs").rglob("*.md"))]
    link_count = 0
    pending_links = []
    for doc in docs:
        text = doc.read_text(encoding="utf-8")
        destinations = re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text)
        destinations += re.findall(r'<img[^>]+src="([^"]+)"', text)
        for target in destinations:
            if "://" in target or target.startswith("#"):
                continue
            link_count += 1
            pending_links.append((doc, target, (doc.parent/target.split("#")[0]).resolve()))
        if re.search(r"Research team:|Original team authorship|contribution allocation|研究团队：|原团队署名", text):
            errors.append(f"Non-neutral presentation: {doc.relative_to(ROOT)}")
    annual = json.loads((ROOT/"results/research_summary.json").read_text(encoding="utf-8"))
    # These repeated results should agree in the four main English/Chinese entry documents.
    repeated = [f"{annual['annual_growth'][s]['revenue_cagr_2021_2023_pct']:.2f}%" for s in ("NVO", "LLY")]
    for relative in ("README.md", "README.zh-CN.md", "docs/en/research-note.md", "docs/zh-CN/research-note.md"):
        text = (ROOT/relative).read_text(encoding="utf-8")
        for value in repeated:
            if value not in text:
                errors.append(f"Missing or inconsistent repeated result: {relative}: {value}")
    expected_rows = {"cash_bridge.csv": 7, "financial_metrics.csv": 6, "recomputed_quarterly.csv": 16, "valuation_scenarios.csv": 27,
                     "valuation_heatmap.csv": 25, "valuation_decomposition.csv": 4,
                     "correlation_stress.csv": 15, "leave_one_out.csv": 8, "portfolio_curves.csv": 505}
    row_counts = {}
    for name, expected in expected_rows.items():
        row_counts[name] = len(read_csv("results/"+name))
        if row_counts[name] != expected:
            errors.append(f"Unexpected row count: {name}")
    metadata = json.loads((ROOT/"references/literature_metadata.json").read_text(encoding="utf-8"))
    bib = (ROOT/"references/literature.bib").read_text(encoding="utf-8")
    dois = re.findall(r"doi\s*=\s*\{([^}]+)\}", bib, re.I)
    if len(dois) != len(set(dois)) or set(dois) != {r['doi'] for r in metadata}:
        errors.append("Bibliography identifiers differ from retrieved metadata")
    figure_report = []
    if args.figures:
        from PIL import Image
        import matplotlib
        from plot_style import TEAL, GOLD, RED, NAVY, contrast_ratio
        for name, data_files in FIGURE_DATA.items():
            png, svg = (ROOT/"figures"/(name+suffix) for suffix in (".png", ".svg"))
            with Image.open(png) as im:
                im.verify()
            with Image.open(png) as im:
                info = {"pixels":list(im.size), "mode":im.mode, "dpi":list(im.info.get('dpi', []))}
                if im.mode == "RGBA" and im.getchannel("A").getextrema() != (255,255):
                    errors.append(f"Unexpected transparency: {name}")
            element = ET.parse(svg).getroot()
            figure_report.append({"figure":name, **info, "svg_viewbox":element.get('viewBox'),
                "png_bytes":png.stat().st_size, "svg_bytes":svg.stat().st_size,
                "data":data_files, "data_sha256":{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in data_files},
                "svg_sha256":hashlib.sha256(svg.read_bytes()).hexdigest(),
                "kind":"conceptual channels, not estimated causal effects" if not data_files else "computed display"})
        colors = {name:contrast_ratio(color,"#ffffff") for name,color in {"teal":TEAL,"gold":GOLD,"red":RED,"navy":NAVY}.items()}
        if min(colors.values()) < 4.5:
            errors.append("A text-bearing palette color has insufficient contrast on white")
        figure_manifest = {"generator":"src/check_project.py --figures", "matplotlib":matplotlib.__version__,
            "scope":"Automated file, data-link, opacity, and palette checks; no accessibility or scientific certification",
            "background":"opaque white", "svg_text":"glyph paths for font portability", "contrast_on_white":colors,
            "figures":figure_report}
        (ROOT/"results/figure_manifest.json").write_text(json.dumps(figure_manifest,indent=2)+"\n",encoding="utf-8")
    # Check generated manifests after writing them; this report itself is written below.
    own_report = (ROOT/"results/artifact_checks.json").resolve()
    for doc, target, destination in pending_links:
        if destination != own_report and not destination.is_file():
            errors.append(f"Missing link target: {doc.relative_to(ROOT)} -> {target}")
    report = {"scope":"Automated local artifact checks; not independent validation of financial inputs or scientific conclusions",
              "document_count":len(docs), "local_link_count":link_count, "row_counts":row_counts,
              "bibliography_doi_count":len(dois), "inspected_figure_exports":len(figure_report), "errors":errors}
    (ROOT/"results/artifact_checks.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
