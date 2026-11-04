"""Regenerate all published numerical outputs and scientific figures."""
from analysis import compute, write_outputs
from research import main as research
from figures import main as legacy_figures
from research_figures import main as research_figures

if __name__ == "__main__":
    write_outputs(*compute())
    research()
    legacy_figures()
    research_figures()
