"""Figures for the final paper (single-column width, 3.33 in), saved as PDF in paper/figs/.

fig_top10.pdf     - the ten stations with the most delay minutes, minutes split at 20 min
fig_stability.pdf - how well each earlier year's rankings match Jan 2025 - Aug 2026
"""
import json, sys, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "paper" / "figs"
OUT.mkdir(parents=True, exist_ok=True)
BLUE, ORANGE, INK, MUTED, RULE = "#1f5fa8", "#c2410c", "#16243b", "#5a626d", "#d9dde2"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "pdf.fonttype": 42,
                     "axes.edgecolor": RULE, "xtick.color": MUTED, "ytick.color": MUTED})

# ---------- Figure: top 10 stations by total minutes ----------
t = (ROOT / "docs" / "data.js").read_text()
D = json.loads(t[len("window.TTC_DATA = "):-2])
E = pd.DataFrame(D["events"], columns=["s", "c", "w", "m", "g"])
tab = pd.read_csv(ROOT / "notes" / "totals_vs_tool_by_station.csv").set_index("key")
LN = {"YU": "1", "BD": "2", "SHP": "4"}
lab = {i: (f'{s["label"]} ({LN[s["line"]]})', s["key"]) for i, s in enumerate(D["stations"])}
st = E.groupby("s").m.sum().to_frame("mins")
st["big"] = E[E.m >= 20].groupby("s").m.sum().reindex(st.index).fillna(0)
top = st.sort_values("mins", ascending=False).head(10).iloc[::-1]

fig, ax = plt.subplots(figsize=(3.33, 2.35))
for i, (k, r) in enumerate(top.iterrows()):
    name, key = lab[k]
    chronic = int(tab.loc[key, "chronic_cells"]) if key in tab.index else 0
    small = r.mins - r.big
    ax.barh(i, small, color=BLUE, height=0.64)
    ax.barh(i, r.big, left=small + 15, color=ORANGE, height=0.64)
    share = r.big / r.mins
    ax.text(-40, i, name, ha="right", va="center", color=INK,
            fontweight="bold" if share >= 0.5 else "normal")
    ch = f"{chronic} chronic" if chronic else "0 chronic"
    ax.text(r.mins + 60, i, f"{share:.0%} · {ch}", va="center", color=INK if share >= 0.5 else MUTED, fontsize=6.3)
ax.set_yticks([]); ax.set_xlim(0, 6500); ax.set_ylim(-0.6, 9.6)
ax.set_xticks([0, 1000, 2000, 3000, 4000])
ax.set_xlabel("Total delay minutes, Jan 2025 – Aug 2026", color=MUTED)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=BLUE), plt.Rectangle((0, 0), 1, 1, color=ORANGE)],
          labels=["Minutes from delays under 20 min", "Minutes from 20+ min incidents"],
          loc="lower left", bbox_to_anchor=(-0.45, 1.0), ncol=2, frameon=False, fontsize=6, handlelength=0.9, columnspacing=0.8, handletextpad=0.4)
fig.subplots_adjust(left=0.33, right=0.99, top=0.9, bottom=0.16)
fig.savefig(OUT / "fig_top10.pdf"); fig.savefig(OUT / "fig_top10.png", dpi=300)

# ---------- Figure: ranking stability across years ----------
r = pd.read_csv(ROOT / "notes" / "replication_vs_2025.csv")
s = pd.read_csv(ROOT / "notes" / "totals_ranking_stability.csv")
v = r.merge(s, on="year")
x = v["year"].astype(str)
fig, ax = plt.subplots(figsize=(3.33, 2.2))
series = [("rho cell recurrence", BLUE, "-", "o", "Weeks with a delay (cell)"),
          ("total minutes", INK, "-", "D", "Total minutes (station)"),
          ("average delay length", ORANGE, "--", "^", "Average delay length (station)"),
          ("rho station big-share", ORANGE, "-", "s", "Share from 20+ min (station)")]
for col, c, ls, m, label in series:
    ax.plot(x, v[col], color=c, ls=ls, lw=1.4, marker=m, ms=3.6, markeredgecolor="white", markeredgewidth=0.6, label=label)
ax.axhline(0, color=MUTED, lw=0.6)
ax.set_ylim(-0.2, 1); ax.set_ylabel("Spearman ρ with 2025–26", color=MUTED)
ax.grid(axis="y", color=RULE, lw=0.5); ax.set_axisbelow(True)
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
ax.legend(loc="upper center", bbox_to_anchor=(0.43, -0.12), ncol=2, frameon=False, fontsize=6.2, handlelength=2.2, columnspacing=1.0)
fig.subplots_adjust(left=0.15, right=0.98, top=0.97, bottom=0.27)
fig.savefig(OUT / "fig_stability.pdf"); fig.savefig(OUT / "fig_stability.png", dpi=300)
print("saved to", OUT)
