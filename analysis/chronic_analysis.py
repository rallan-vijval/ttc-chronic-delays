"""First exploratory analysis (before the renamed stations were merged; see clean.py for the current pipeline)."""
"""
Operational definition of "chronic" delay for the TTC subway project.

Chronic = a (station, line, day type, time slot) cell that has at least one
delay (> 0 min) in a large share of weeks.  Recurrence is measured in WEEKS
(not rows) so that one bad day with many records does not look chronic.

Outputs: recurrence_cells.csv, fig_recurrence_heatmap.png,
         fig_minutes_vs_recurrence.png, and a printed summary.
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import spearmanr

from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "TTC_Subway_Delay_Data_since_2025.csv"
OUT = ROOT / "outputs"; OUT.mkdir(exist_ok=True)
MIN_RECORDS = 100          # station-line must have this many records to be analysed
T_DEFAULT = 0.5            # default "chronic" cutoff: delay in >= 50% of weeks
COLS = [f"{d} {s}" for d in ("Wkdy", "Wknd")
        for s in ("Morning", "Midday", "PM peak", "Evening", "Night")]

# ------------------------------------------------------------------ cleaning
df = pd.read_csv(SRC)
df["dt"] = pd.to_datetime(df["Date"] + " " + df["Time"])

s = df["Station"].str.upper().str.strip()
is_station = s.str.contains(r"\sSTAT")                     # drops yards, line-wide rows
base = s.str.replace(
    r"\s+(?:(?:YU|BD|SHP|YUS|SRT|MC|SUBWAY)\s+)?STAT(?:I(?:O(?:N)?)?)?\b.*$",
    "", regex=True).str.strip()                            # also fixes truncated "STATIO"

line = (df["Line"].str.upper().str.replace(r"\s+", "", regex=True)
        .replace({"YUS": "YU"}))
main_line = line.isin(["YU", "BD", "SHP"])

d = df[is_station & main_line].copy()
d["key"] = base[d.index] + " (" + line[d.index] + ")"

h = d["dt"].dt.hour
d["slot"] = np.select(
    [(h >= 5) & (h < 9), (h >= 9) & (h < 16), (h >= 16) & (h < 19), (h >= 19) & (h < 23)],
    ["Morning", "Midday", "PM peak", "Evening"], default="Night")
d["daytype"] = np.where(d["dt"].dt.dayofweek < 5, "Wkdy", "Wknd")
d["col"] = d["daytype"] + " " + d["slot"]

# drop the partial first and last calendar weeks
all_weeks = sorted(df["dt"].dt.to_period("W").unique())
WEEKS = all_weeks[1:-1]
d["week"] = d["dt"].dt.to_period("W")
d = d[d["week"].isin(WEEKS)]

vc = d["key"].value_counts()
KEYS = list(vc[vc >= MIN_RECORDS].index)
d = d[d["key"].isin(KEYS)]
print(f"rows used: {len(d):,} of {len(df):,}   station-lines: {len(KEYS)}   weeks: {len(WEEKS)}")


# ------------------------------------------------------------- recurrence
def build(data, weeks, gt0=True):
    ev = data[data["Min Delay"] > 0] if gt0 else data
    ev = ev[ev["week"].isin(weeks)]
    grid = pd.MultiIndex.from_product([KEYS, COLS], names=["key", "col"])
    out = pd.DataFrame(index=grid)
    out["weeks_hit"] = ev.groupby(["key", "col"])["week"].nunique().reindex(grid).fillna(0)
    out["minutes"] = ev.groupby(["key", "col"])["Min Delay"].sum().reindex(grid).fillna(0)
    out["events"] = ev.groupby(["key", "col"]).size().reindex(grid).fillna(0)
    out["rec"] = out["weeks_hit"] / len(weeks)
    return out


cells = build(d, WEEKS).reset_index()
cells["line"] = cells["key"].str.extract(r"\((\w+)\)$")
cells["baseline"] = cells.groupby(["line", "col"])["rec"].transform("median")
cells["excess"] = cells["rec"] - cells["baseline"]
cells.to_csv(OUT / "recurrence_cells.csv", index=False)

allev = build(d, WEEKS, gt0=False)
print("\n== How many cells recur in >= T of weeks (delay>0 vs any record) ==")
for T in (0.25, 0.4, 0.5, 0.6, 0.75):
    print(f"T={T:.2f}:  delay>0 -> {(cells['rec'] >= T).sum():4d} of {len(cells)} cells"
          f"   any record -> {(allev['rec'] >= T).sum():4d}")

# ---------------------------------------------- threshold sensitivity
ev = d[d["Min Delay"] > 0].merge(cells[["key", "col", "rec"]], on=["key", "col"])
major = ev["Min Delay"] >= 20
print("\n== Sensitivity: what share of delay events/minutes sit in 'chronic' cells ==")
print("T      cells  events%  minutes%  minutes of >=20-min incidents%")
for T in (0.25, 0.4, 0.5, 0.6, 0.75):
    f = ev["rec"] >= T
    print(f"{T:.2f}  {int((cells['rec'] >= T).sum()):5d}  {f.mean()*100:6.1f}  "
          f"{ev.loc[f, 'Min Delay'].sum()/ev['Min Delay'].sum()*100:7.1f}  "
          f"{ev.loc[f & major, 'Min Delay'].sum()/ev.loc[major, 'Min Delay'].sum()*100:7.1f}")

# ------------------------------------------------------ validation
half = len(WEEKS) // 2
splits = {
    "first vs second half": (WEEKS[:half], WEEKS[half:]),
    "odd vs even weeks": (WEEKS[0::2], WEEKS[1::2]),
}
print("\n== Stability of recurrence vs. stability of total minutes ==")
for name, (wa, wb) in splits.items():
    A, B = build(d, wa), build(d, wb)
    r_rec = spearmanr(A["rec"], B["rec"])[0]
    r_min = spearmanr(A["minutes"], B["minutes"])[0]
    topA = set(A["rec"].nlargest(30).index); topB = set(B["rec"].nlargest(30).index)
    mA = set(A["minutes"].nlargest(30).index); mB = set(B["minutes"].nlargest(30).index)
    flagA = A["rec"] >= T_DEFAULT
    keep = (B.loc[flagA[flagA].index, "rec"] >= T_DEFAULT - 0.1).mean() if flagA.any() else np.nan
    print(f"{name}: Spearman recurrence={r_rec:.2f}  minutes={r_min:.2f} | "
          f"top-30 overlap recurrence={len(topA & topB)}/30  minutes={len(mA & mB)}/30 | "
          f"cells flagged in A still >= {T_DEFAULT-0.1:.0%} in B: {keep:.0%} (n={int(flagA.sum())})")

# ------------------------------------------------ station-level contrast
tot = d[d["Min Delay"] > 0].groupby("key")["Min Delay"].agg(total_minutes="sum", events="size")
maj = d[d["Min Delay"] >= 20].groupby("key")["Min Delay"].sum().rename("major_minutes")
st = (cells.groupby("key").agg(mean_rec=("rec", "mean"), max_rec=("rec", "max"),
                                n_chronic=("rec", lambda x: int((x >= T_DEFAULT).sum())))
      .join(tot).join(maj).fillna({"major_minutes": 0}))
st["major_share"] = st["major_minutes"] / st["total_minutes"]
st["rank_minutes"] = st["total_minutes"].rank(ascending=False)
st["rank_rec"] = st["mean_rec"].rank(ascending=False)
st.to_csv(OUT / "station_summary.csv")
print(f"\nSpearman(total minutes, mean recurrence) across stations = "
      f"{spearmanr(st['total_minutes'], st['mean_rec'])[0]:.2f}")
print("\nTop 8 by total delay minutes:")
print(st.sort_values("total_minutes", ascending=False).head(8)[
    ["total_minutes", "mean_rec", "major_share", "rank_minutes", "rank_rec"]].round(2).to_string())
print("\nTop 8 by mean recurrence:")
print(st.sort_values("mean_rec", ascending=False).head(8)[
    ["total_minutes", "mean_rec", "major_share", "rank_minutes", "rank_rec"]].round(2).to_string())
inc = st[(st["rank_minutes"] <= 15) & (st["rank_rec"] > 30)]
print("\nIncident-driven: top-15 by minutes but rank > 30 on recurrence:")
print(inc[["total_minutes", "mean_rec", "major_share", "rank_minutes", "rank_rec"]].round(2).to_string())

# --------------------------------------------------------------- figures
top = st.sort_values("mean_rec", ascending=False).head(40).index
mat = cells.pivot(index="key", columns="col", values="rec").loc[top, COLS]
fig, ax = plt.subplots(figsize=(8.5, 12))
im = ax.imshow(mat.values, aspect="auto", cmap="YlOrRd", vmin=0, vmax=1)
ax.set_xticks(range(len(COLS))); ax.set_xticklabels(COLS, rotation=60, ha="right", fontsize=8)
ax.set_yticks(range(len(top))); ax.set_yticklabels(top, fontsize=7)
for i in range(mat.shape[0]):
    for j in range(mat.shape[1]):
        if mat.values[i, j] >= T_DEFAULT:
            ax.add_patch(plt.Rectangle((j - .5, i - .5), 1, 1, fill=False, ec="black", lw=1.2))
ax.axvline(4.5, color="white", lw=3)
ax.set_title(f"Share of weeks with a delay, by station and time slot\n"
             f"(top 40 station-lines; outlined = at least {T_DEFAULT:.0%} of weeks; {len(WEEKS)} weeks)",
             fontsize=10)
cb = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.02); cb.set_label("share of weeks")
fig.tight_layout(); fig.savefig(OUT / "fig_recurrence_heatmap.png", dpi=150); plt.close(fig)

fig, ax = plt.subplots(figsize=(7.5, 5.5))
ax.scatter(st["total_minutes"], st["mean_rec"], s=28, alpha=.75)
ax.set_xscale("log")
ax.axvline(st["total_minutes"].median(), color="grey", ls=":", lw=1)
ax.axhline(st["mean_rec"].median(), color="grey", ls=":", lw=1)
lab = set(st.nlargest(6, "total_minutes").index) | set(st.nlargest(6, "mean_rec").index) | set(inc.index)
for k in lab:
    ax.annotate(k.title(), (st.loc[k, "total_minutes"], st.loc[k, "mean_rec"]), fontsize=7,
                xytext=(3, 3), textcoords="offset points")
ax.set_xlabel("Total delay minutes (log scale)")
ax.set_ylabel("Mean share of weeks with a delay (across time slots)")
ax.set_title("Totals and recurrence tell different stories", fontsize=10)
fig.tight_layout(); fig.savefig(OUT / "fig_minutes_vs_recurrence.png", dpi=150); plt.close(fig)
print("\nsaved: recurrence_cells.csv, station_summary.csv, two figures")
