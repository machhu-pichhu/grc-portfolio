"""Generate inherent and residual 5x5 risk heatmaps from risk-register.csv.

Usage: python scripts/generate_heatmap.py
Output: risk-heatmap.png in the project folder.
"""
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle

ROOT = Path(__file__).resolve().parent.parent
BANDS = [  # (min score, label, colour)
    (15, "Very High (15-25)", "#dc3c3d"),
    (10, "High (10-14)", "#f18a59"),
    (5, "Medium (5-9)", "#fbb315"),
    (1, "Low (1-4)", "#0aac23"),
]
TEXT = "#191919"
MUTED = "#666666"


def band(score):
    for minimum, label, colour in BANDS:
        if score >= minimum:
            return label, colour


def load():
    with open(ROOT / "risk-register.csv", newline="") as f:
        return list(csv.DictReader(f))


def draw(ax, risks, lkey, ikey, title):
    cells = defaultdict(list)
    for r in risks:
        cells[(int(r[lkey]), int(r[ikey]))].append(r["Risk ID"].replace("R-", "R"))
    for l in range(1, 6):
        for i in range(1, 6):
            _, colour = band(l * i)
            ax.add_patch(Rectangle((i - 0.5, l - 0.5), 1, 1, facecolor=colour,
                                   alpha=0.30, edgecolor="white", linewidth=2))
            ax.text(i + 0.40, l - 0.40, str(l * i), ha="right", va="bottom",
                    fontsize=7, color=MUTED)
            ids = cells.get((l, i), [])
            if ids:
                lines = [", ".join(ids[n:n + 3]) for n in range(0, len(ids), 3)]
                ax.text(i, l + 0.05, "\n".join(lines), ha="center", va="center",
                        fontsize=7.5, fontweight="bold", color=TEXT)
    ax.set_xlim(0.5, 5.5)
    ax.set_ylim(0.5, 5.5)
    ax.set_xticks(range(1, 6))
    ax.set_xticklabels(["1\nMinimal", "2\nMinor", "3\nModerate", "4\nMajor", "5\nSevere"], fontsize=8)
    ax.set_yticks(range(1, 6))
    ax.set_yticklabels(["1 Rare", "2 Unlikely", "3 Possible", "4 Likely", "5 Almost\ncertain"], fontsize=8)
    ax.set_xlabel("Impact", fontsize=9, color=TEXT)
    ax.set_ylabel("Likelihood (12 months)", fontsize=9, color=TEXT)
    ax.set_title(title, fontsize=11, color=TEXT, loc="left")
    for side in ax.spines.values():
        side.set_visible(False)
    ax.tick_params(length=0, colors=TEXT)
    ax.set_aspect("equal")


def main():
    risks = load()
    fig, axes = plt.subplots(1, 2, figsize=(12, 6.2))
    draw(axes[0], risks, "Inherent likelihood", "Inherent impact", "Inherent risk (no controls)")
    draw(axes[1], risks, "Residual likelihood", "Residual impact", "Current residual risk (existing controls)")
    handles = [Patch(facecolor=c, alpha=0.30, label=lbl) for _, lbl, c in BANDS]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.01), ncol=4, frameon=False, fontsize=9)
    fig.suptitle("Thames Mutual Insurance Ltd (fictional) - cyber risk heatmap, 30 November 2026",
                 fontsize=12, color=TEXT, x=0.02, ha="left")
    fig.text(0.02, 0.905, "Score = likelihood x impact. Residual 15+ is outside the Board's risk appetite.",
             fontsize=9, color=MUTED)
    fig.tight_layout(rect=(0, 0.09, 1, 0.9))
    out = ROOT / "risk-heatmap.png"
    fig.savefig(out, dpi=150, facecolor="white")
    print(f"Saved {out}")


if __name__ == "__main__":
    main()
