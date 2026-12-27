"""Draws the main chart of the README from results.csv: python results/make_chart.py"""
import csv, os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
WHO = {"hired by the agent": "#257de0", "best of the five most downloaded": "#8c8c8c", "most downloaded": "#f47230", "frontier model's pick from memory": "#008f73"}
JOBS = {"spam": ("Spam or not", 2), "news": ("News topic", 4), "german reviews": ("German reviews", 2), "emotion": ("Emotion", 6), "english reviews": ("English reviews", 2)}      # name, possible answers


def wilson(p, n, z=1.96):
    """95% range for a share p of n questions."""
    d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; w = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - w, c + w


with open(os.path.join(HERE, "results.csv"), encoding="utf8") as f: rows = [r for r in csv.DictReader(f) if r["who"] in WHO]
plt.rcParams.update({"font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK, "axes.spines.top": False, "axes.spines.right": False})
fig, a = plt.subplots(figsize=(8.4, 5.9))
for i, (job, (name, answers)) in enumerate(reversed(JOBS.items())):
    for k, (who, color) in enumerate(WHO.items()):
        r = next(r for r in rows if r["job"] == job and r["who"] == who); p, y = float(r["right_on_new_questions"]), i + .27 - .18 * k
        lo, hi = wilson(p / 100, int(r["new_questions"]))
        a.plot([100 * lo, 100 * hi], [y, y], color=color, lw=2, alpha=.5, zorder=2, solid_capstyle="round")
        a.scatter([p], [y], s=64, color=color, edgecolor="white", linewidth=1.5, zorder=3, label=who if i == 0 else None)
        a.text(100 * hi + 1.2, y, f"{p:.0f}%", va="center", fontsize=9, color=INK)
    a.plot([100 / answers] * 2, [i - .42, i + .42], color=MUTED, lw=1, ls=(0, (4, 3)), zorder=1)
a.set_yticks(range(len(JOBS)), [name for name, _ in reversed(JOBS.values())], fontsize=11.5, color=INK); a.tick_params(length=0)
a.set_xlim(0, 105); a.set_ylim(-.55, len(JOBS) - .45); a.grid(axis="x", color=GRID, lw=.8); a.set_axisbelow(True)
a.set_xticks(range(0, 101, 20), [f"{x}%" for x in range(0, 101, 20)]); a.set_xlabel("Right answers on new questions (colored line: 95% range, dashed line: guessing)")
handles, labels = a.get_legend_handles_labels()
fig.suptitle("Who found the better AI model?", x=.012, y=.985, ha="left", fontsize=14.5, fontweight="bold")
fig.legend(handles, labels, loc="upper left", ncol=2, frameon=False, bbox_to_anchor=(0, .945), fontsize=10, columnspacing=2.5, handletextpad=.4)
fig.tight_layout(rect=(0, 0, 1, .895)); fig.savefig(os.path.join(HERE, "who_wins.png"), dpi=170, facecolor="white")
