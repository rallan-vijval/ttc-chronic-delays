"""Figure: how well each earlier year's station/cell rankings match Jan 2025 - Aug 2026."""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
v = pd.read_csv(ROOT / "notes" / "replication_vs_2025.csv")
BLUE, ORANGE, INK, MUTED, RULE = "#1f5fa8", "#c2410c", "#15181c", "#5a626d", "#d9dde2"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
fig, ax = plt.subplots(figsize=(7, 3.8), dpi=200)
x = v["year"].astype(str)
for col, c, m, lab in [("rho cell recurrence", BLUE, "o", "How often delays happen\n(station × time slot)"),
                       ("rho station big-share", ORANGE, "s", "Share of minutes from\n20+ min incidents (station)")]:
    ax.plot(x, v[col], color=c, lw=2, marker=m, ms=7, markeredgecolor="white", markeredgewidth=1.5, label=lab.replace("\n", " "))
    ax.annotate(lab, (len(x) - 1, v[col].iloc[-1]), xytext=(10, 0), textcoords="offset points", va="center", color=INK, fontsize=9)
ax.axhline(0, color=MUTED, lw=1)
ax.set_ylim(-0.3, 1); ax.set_xlim(-0.4, len(x) - 0.6)
ax.set_ylabel("Rank agreement with 2025–26 (Spearman ρ)", color=INK)
ax.grid(axis="y", color=RULE, lw=0.8); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
for s in ("left", "bottom"): ax.spines[s].set_color(RULE)
ax.tick_params(colors=MUTED)
ax.set_title("Where delays happen often repeats every year;\nwhere big incidents hit does not", loc="left", fontsize=11, color=INK, pad=10)
ax.legend(loc="center left", bbox_to_anchor=(0.01, 0.56), frameon=False, fontsize=8.5)
fig.tight_layout(); fig.subplots_adjust(right=0.72)
fig.savefig(ROOT / "notes" / "fig_replication_years.png")
