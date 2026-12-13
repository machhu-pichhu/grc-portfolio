"""Draw the 2027 assurance calendar as a timeline (audit-calendar.png)."""
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parent.parent
TEXT, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
TYPES = {  # categorical slots in fixed order
    "Audit period": "#257de0",
    "External audit / fieldwork": "#f47230",
    "Internal audit and governance": "#00b894",
    "Control activity / test": "#6a4ce2",
}
D = date
# (row, label, start, end, type)
ITEMS = [
    ("ISO/IEC 27001", "Mgmt review", D(2027, 1, 18), D(2027, 1, 22), "Internal audit and governance"),
    ("ISO/IEC 27001", "Recertification", D(2027, 2, 8), D(2027, 2, 12), "External audit / fieldwork"),
    ("ISO/IEC 27001", "NC closure", D(2027, 2, 15), D(2027, 5, 14), "Control activity / test"),
    ("ISO/IEC 27001", "Internal audit", D(2027, 10, 18), D(2027, 11, 12), "Internal audit and governance"),
    ("SOC 2 Type II", "Period to 31 Mar", D(2027, 1, 1), D(2027, 3, 31), "Audit period"),
    ("SOC 2 Type II", "New period from 1 Apr 2027", D(2027, 4, 1), D(2027, 12, 31), "Audit period"),
    ("SOC 2 fieldwork", "Final fieldwork", D(2027, 4, 12), D(2027, 4, 30), "External audit / fieldwork"),
    ("SOC 2 fieldwork", "Report", D(2027, 6, 14), D(2027, 6, 18), "External audit / fieldwork"),
    ("SOC 2 fieldwork", "Interim", D(2027, 11, 8), D(2027, 11, 19), "External audit / fieldwork"),
    ("PCI DSS v4.0.1", "Readiness", D(2027, 8, 2), D(2027, 8, 27), "Internal audit and governance"),
    ("PCI DSS v4.0.1", "QSA on site", D(2027, 9, 13), D(2027, 9, 24), "External audit / fieldwork"),
    ("PCI DSS v4.0.1", "ROC/AOC", D(2027, 10, 4), D(2027, 10, 8), "External audit / fieldwork"),
    ("Cyber Essentials Plus", "Renewal", D(2027, 6, 21), D(2027, 6, 25), "External audit / fieldwork"),
    ("Testing and resilience", "Tabletop", D(2027, 2, 22), D(2027, 2, 26), "Control activity / test"),
    ("Testing and resilience", "DR test", D(2027, 5, 17), D(2027, 5, 21), "Control activity / test"),
    ("Testing and resilience", "Pen tests", D(2027, 6, 7), D(2027, 6, 25), "Control activity / test"),
]
MARKERS = [  # recurring evidence points
    ("Access reviews (quarterly)", [D(2027, 1, 11), D(2027, 4, 5), D(2027, 7, 5), D(2027, 10, 4)]),
    ("ASV scans (quarterly)", [D(2027, 1, 13), D(2027, 4, 7), D(2027, 7, 7), D(2027, 10, 6)]),
    ("Firewall rule review (6-monthly)", [D(2027, 3, 8), D(2027, 9, 6)]),
]
LABEL_LEFT = {"Mgmt review", "Readiness"}
LABEL_BELOW = {"ROC/AOC"}
ROWS = ["ISO/IEC 27001", "SOC 2 Type II", "SOC 2 fieldwork", "PCI DSS v4.0.1",
        "Cyber Essentials Plus", "Testing and resilience"] + [m[0] for m in MARKERS]


def main():
    fig, ax = plt.subplots(figsize=(13, 6))
    y = {r: len(ROWS) - 1 - i for i, r in enumerate(ROWS)}
    for row, label, s, e, kind in ITEMS:
        start = mdates.date2num(s)
        width = max(mdates.date2num(e) - start, 4)
        ax.barh(y[row], width, left=start, height=0.5, color=TYPES[kind],
                edgecolor="white", linewidth=2)
        if width > 40:  # label inside long bars
            ax.text(start + width / 2, y[row], label, ha="center", va="center",
                    fontsize=7.5, color="white")
        elif label in LABEL_LEFT:  # avoid collisions with a neighbouring label
            ax.text(start - 2, y[row] + 0.36, label, ha="right", va="center", fontsize=7.5, color=TEXT)
        elif label in LABEL_BELOW:
            ax.text(start + width + 2, y[row] - 0.36, label, ha="left", va="center", fontsize=7.5, color=TEXT)
        else:
            ax.text(start + width + 2, y[row] + 0.36, label, ha="left", va="center", fontsize=7.5, color=TEXT)
    for row, dates in MARKERS:
        ax.plot([mdates.date2num(d) for d in dates], [y[row]] * len(dates), "D",
                color="#191919", markersize=8, markeredgecolor="white", markeredgewidth=1.5)
    ax.set_yticks(list(y.values()))
    ax.set_yticklabels(list(y.keys()), fontsize=9, color=TEXT)
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
    ax.set_xlim(mdates.date2num(D(2027, 1, 1)), mdates.date2num(D(2027, 12, 31)))
    ax.grid(axis="x", color=GRID, linewidth=1)
    ax.set_axisbelow(True)
    for side in ax.spines.values():
        side.set_visible(False)
    ax.tick_params(length=0, colors=TEXT)
    handles = [Patch(facecolor=c, label=k) for k, c in TYPES.items()]
    handles.append(plt.Line2D([], [], marker="D", color="#191919", linestyle="None",
                              markersize=7, label="Recurring evidence point"))
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.06), ncol=5,
              frameon=False, fontsize=8.5)
    fig.suptitle("Thames Mutual Insurance Ltd (fictional) - 2027 assurance calendar",
                 fontsize=12, color=TEXT, x=0.01, ha="left")
    fig.text(0.01, 0.92, "External audit windows, audit periods and recurring evidence collection. Source: audit-calendar.csv",
             fontsize=9, color=MUTED)
    fig.tight_layout(rect=(0, 0, 1, 0.91))
    out = ROOT / "audit-calendar.png"
    fig.savefig(out, dpi=150, facecolor="white")
    print(f"Saved {out}")


if __name__ == "__main__":
    main()
