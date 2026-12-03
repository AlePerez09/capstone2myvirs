"""
Draw the chart in RESULTS_SUMMARY.md from evaluation/results/showcase/summary.json
(run evaluation/showcase_results.py first). Needs matplotlib.

    python3 evaluation/make_figures.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
SUMMARY = HERE / "results" / "showcase" / "summary.json"
OUT = HERE.parent / "docs" / "figures"
SERIES = [("frequency_only", "Frequency only (baseline)", "#9AA5B8"),
          ("sprint4", "Sprint 4 setting (band + TextRank)", "#4A5670"),
          ("counting", "In-lesson count only", "#7FBFB8"),
          ("subject_aware", "Subject-aware (new default)", "#2A8C82")]


def main():
    data = json.loads(SUMMARY.read_text(encoding="utf-8"))
    books = list(data)
    OUT.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 4.2), dpi=200)
    width = 0.19
    for i, (key, label, color) in enumerate(SERIES):
        xs = [b + (i - 1.5) * (width + 0.02) for b in range(len(books))]
        vals = [data[b]["map"][key] for b in books]
        bars = ax.bar(xs, vals, width, label=label, color=color, edgecolor="white", linewidth=1.5)
        for bar, v in zip(bars, vals):
            ax.text(bar.get_x() + bar.get_width() / 2, v + 0.006, f"{v:.3f}", ha="center",
                    va="bottom", fontsize=8, color="#1B2340")
    ax.set_xticks(range(len(books)))
    ax.set_xticklabels([f"{data[b]['title']}\n({data[b]['lessons']} lessons)" for b in books], fontsize=9, color="#4A5670")
    ax.set_ylabel("Mean average precision (higher is better)", fontsize=9, color="#4A5670")
    ax.set_ylim(0, 0.5)
    ax.set_title("Two CK-12 books never used to build or tune the system", fontsize=11, color="#1B2340", loc="left")
    ax.grid(axis="y", color="#E3E7EE", linewidth=0.75)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#9AA5B8")
    ax.tick_params(colors="#4A5670", labelsize=8, length=0)
    ax.legend(fontsize=8, frameon=False, ncol=2, loc="upper right")
    fig.tight_layout()
    fig.savefig(OUT / "fresh_books_map.png")
    print("saved", OUT / "fresh_books_map.png")


if __name__ == "__main__":
    main()
