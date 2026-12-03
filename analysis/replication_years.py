"""Step 7a (extended): do the 2025-26 patterns hold in every year from 2018 to 2024?

Same cleaning and unit (station-line x weekday/weekend x 5 time slots), delays > 0 min,
and the same 74 station-lines as the dashboard. Each year (51 complete weeks) is compared
with Jan 2025 - Aug 2026 (86 weeks), and consecutive years are compared with each other.
"""
import sys, os
import pandas as pd
from scipy.stats import spearmanr
sys.path.insert(0, os.path.dirname(__file__))
from clean import load, COLS, ROOT, RENAMES

CUT, T = 20, 0.5
YEARS = range(2018, 2025)
OLD_NAMES = {**RENAMES, "VAUGHAN": "VMC"}            # 2018-24 logs say "Vaughan MC"
KEY_FIX = {"YONGE (SHP)": "SHEPPARD-YONGE (SHP)"}     # 2018 logs Line 4's Sheppard-Yonge as "Yonge"

d25, keys, w25 = load()
grid = pd.MultiIndex.from_product([keys, COLS], names=["key", "col"])

def measures(d, nw):
    e = d[(d["Min Delay"] > 0) & d["key"].isin(keys)]
    g = e.groupby(["key", "col"])
    cell = (g["week"].nunique() / nw).reindex(grid).fillna(0)
    s = e.groupby("key")
    st = pd.DataFrame({"per_week": s.size() / nw, "minutes": s["Min Delay"].sum()}).reindex(keys).fillna(0)
    st["big_share"] = e[e["Min Delay"] >= CUT].groupby("key")["Min Delay"].sum().reindex(keys).fillna(0) / st["minutes"]
    return cell, st, len(e)

M = {"2025-26": measures(d25, len(w25))}
for y in YEARS:
    d, _, w = load(ROOT / "data" / f"ttc-subway-delay-data-{y}.xlsx", renames=OLD_NAMES, min_records=0)
    d["key"] = d["key"].replace(KEY_FIX)
    M[str(y)] = measures(d, len(w))

rho = lambda a, b: spearmanr(a, b, nan_policy="omit")[0]
c25, s25, _ = M["2025-26"]
chronic = c25.index[c25 >= T]
others = c25.index.difference(chronic)

rows = []
for y in map(str, YEARS):
    c, s, n = M[y]
    rows.append({"year": y, "delay events": n,
                 "rho station freq": rho(s25.per_week, s.per_week),
                 "rho cell recurrence": rho(c25, c),
                 "rho station big-share": rho(s25.big_share, s.big_share),
                 "chronic cells also >=50%": int((c[chronic] >= T).sum()),
                 "median recurrence, chronic cells": c[chronic].median(),
                 "median recurrence, other cells": c[others].median()})
vs25 = pd.DataFrame(rows).round(2)

labels = list(map(str, YEARS)) + ["2025-26"]
adj = []
for a, b in zip(labels[:-1], labels[1:]):
    adj.append({"pair": f"{a} vs {b}", "rho cell recurrence": rho(M[a][0], M[b][0]),
                "rho station freq": rho(M[a][1].per_week, M[b][1].per_week),
                "rho station big-share": rho(M[a][1].big_share, M[b][1].big_share)})
adj = pd.DataFrame(adj).round(2)

hist = pd.DataFrame({y: M[y][0][chronic] for y in labels})
hist["years >=50% (of 7 before 2025)"] = (hist[list(map(str, YEARS))] >= T).sum(axis=1)
hist = (100 * hist[labels]).round().astype(int).join(hist["years >=50% (of 7 before 2025)"]).sort_values("2025-26", ascending=False)

pd.set_option("display.width", 220)
print(f"Each year vs Jan 2025 - Aug 2026 ({len(chronic)} chronic cells at T={T}, big incident = {CUT}+ min)\n")
print(vs25.to_string(index=False))
print("\nConsecutive periods\n")
print(adj.to_string(index=False))
print("\nShare of weeks with a delay (%) for the 2025-26 chronic cells, by year\n")
print(hist.reset_index().to_string(index=False))
out = ROOT / "notes"
vs25.to_csv(out / "replication_vs_2025.csv", index=False)
adj.to_csv(out / "replication_consecutive.csv", index=False)
hist.reset_index().to_csv(out / "replication_chronic_cells_by_year.csv", index=False)
