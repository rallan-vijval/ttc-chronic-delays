"""Evaluation B: what a totals-based ranking hides.

Compares the usual station ranking (total delay minutes) with the two measures the tool separates:
how regularly delays recur (chronic cells) and how much comes from big incidents.
"""
import sys, os
import numpy as np, pandas as pd
from scipy.stats import spearmanr
sys.path.insert(0, os.path.dirname(__file__))
from clean import load, COLS, ROOT, RENAMES

CUT, T = 20, 0.5
d, keys, weeks = load(); NW = len(weeks)
e = d[d["Min Delay"] > 0]
cell = e.groupby(["key", "col"])["week"].nunique().div(NW).unstack().reindex(index=keys, columns=COLS).fillna(0)
g = e.groupby("key")["Min Delay"]
st = pd.DataFrame({"delays": g.size(), "minutes": g.sum(), "avg_min": g.mean(),
                   "big_share": e[e["Min Delay"] >= CUT].groupby("key")["Min Delay"].sum().reindex(keys).fillna(0) / g.sum(),
                   "top1_share": g.max() / g.sum(),
                   "top3_share": g.apply(lambda s: s.nlargest(3).sum()) / g.sum(),
                   "chronic_cells": (cell >= T).sum(axis=1), "max_recurrence": cell.max(axis=1)}).reindex(keys)
st["rank_minutes"] = st.minutes.rank(ascending=False, method="min").astype(int)
st["rank_delays"] = st.delays.rank(ascending=False, method="min").astype(int)
st["incident_driven"] = st.big_share >= 0.5
st = st.sort_values("minutes", ascending=False)

print(f"{len(keys)} station-lines, {len(e):,} delays, {NW} weeks; chronic = delay in >= {T:.0%} of weeks; big = {CUT}+ min\n")
for k in (10, 20):
    top = st.head(k)
    print(f"Top {k} by total minutes: {top.incident_driven.sum()} incident-driven (>= 50% of minutes from big incidents), "
          f"{(top.chronic_cells == 0).sum()} with no chronic cell; median share of minutes from the single largest delay {top.top1_share.median():.0%}")
chr_st = st[st.chronic_cells > 0]
print(f"\nStations with >= 1 chronic cell: {len(chr_st)}; their ranks by total minutes: {sorted(chr_st.rank_minutes.tolist())}")
print(f"  outside the top 10 by minutes: {(chr_st.rank_minutes > 10).sum()}; outside the top 20: {(chr_st.rank_minutes > 20).sum()}")
inc = st[st.incident_driven]
print(f"Incident-driven stations (>= 50% from big incidents): {len(inc)}; ranks by total minutes: {sorted(inc.rank_minutes.tolist())}")
print(f"\nSpearman rho across stations:")
print(f"  total minutes vs number of chronic cells   {spearmanr(st.minutes, st.chronic_cells)[0]:.2f}")
print(f"  total minutes vs share from big incidents  {spearmanr(st.minutes, st.big_share)[0]:.2f}")
print(f"  average delay length vs share from big     {spearmanr(st.avg_min, st.big_share)[0]:.2f}")
print(f"  average delay length vs number of delays   {spearmanr(st.avg_min, st.delays)[0]:.2f}")

# stability of the totals ranking itself, across years (same station-lines and cleaning)
OLD = {**RENAMES, "VAUGHAN": "VMC"}; FIX = {"YONGE (SHP)": "SHEPPARD-YONGE (SHP)"}
rows = []
for y in range(2018, 2025):
    dy, _, wy = load(ROOT / "data" / f"ttc-subway-delay-data-{y}.xlsx", renames=OLD, min_records=0)
    dy["key"] = dy["key"].replace(FIX)
    ey = dy[(dy["Min Delay"] > 0) & dy["key"].isin(keys)]
    gy = ey.groupby("key")["Min Delay"]
    rows.append({"year": y, "total minutes": spearmanr(st.minutes.reindex(keys), gy.sum().reindex(keys).fillna(0))[0],
                 "delays per week": spearmanr(st.delays.reindex(keys), gy.size().reindex(keys).fillna(0))[0],
                 "average delay length": spearmanr(st.avg_min.reindex(keys), gy.mean().reindex(keys))[0]})
yr = pd.DataFrame(rows).round(2)
print("\nHow well each year's station ranking matches 2025-26 (Spearman rho)\n" + yr.to_string(index=False))
print(f"  ranges: total minutes {yr['total minutes'].min()}–{yr['total minutes'].max()}, "
      f"delays {yr['delays per week'].min()}–{yr['delays per week'].max()}, average length {yr['average delay length'].min()}–{yr['average delay length'].max()}")

cols = ["rank_minutes", "minutes", "delays", "rank_delays", "avg_min", "big_share", "top1_share", "chronic_cells", "max_recurrence"]
out = st[cols].head(20).copy()
out[["big_share", "top1_share", "max_recurrence"]] = (100 * out[["big_share", "top1_share", "max_recurrence"]]).round()
out["avg_min"] = out.avg_min.round(1)
print("\nTop 20 stations by total delay minutes\n" + out.to_string())
st[cols].to_csv(ROOT / "notes" / "totals_vs_tool_by_station.csv")
yr.to_csv(ROOT / "notes" / "totals_ranking_stability.csv", index=False)
