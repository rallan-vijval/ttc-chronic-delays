"""Step 7a: does the 2025-26 chronic pattern also appear in 2022 (an independent period)?

Same cleaning and unit (station-line x day type x time slot), same 74 station-lines.
"""
import sys, os
import pandas as pd
from scipy.stats import spearmanr
sys.path.insert(0, os.path.dirname(__file__))
from clean import load, COLS, ROOT, RENAMES

CUT, T = 20, 0.5
d25, keys, w25 = load()
# 2022 logs call Vaughan Metropolitan Centre "VAUGHAN MC STATION"
d22, _, w22 = load(ROOT / "data" / "ttc-subway-delay-data-2022.xlsx", renames={**RENAMES, "VAUGHAN": "VMC"}, min_records=0)
d22 = d22[d22["key"].isin(keys)]
e25, e22 = d25[d25["Min Delay"] > 0], d22[d22["Min Delay"] > 0]
grid = pd.MultiIndex.from_product([keys, COLS], names=["key", "col"])

def cell(e, nw):
    g = e.groupby(["key", "col"])
    return pd.DataFrame({"rec": (g["week"].nunique() / nw).reindex(grid).fillna(0),
                         "per_week": (g.size() / nw).reindex(grid).fillna(0)})
def station(e, nw):
    g = e.groupby("key")
    o = pd.DataFrame({"per_week": g.size() / nw, "minutes": g["Min Delay"].sum()}).reindex(keys).fillna(0)
    o["big_share"] = e[e["Min Delay"] >= CUT].groupby("key")["Min Delay"].sum().reindex(keys).fillna(0) / o["minutes"]
    return o

c25, c22 = cell(e25, len(w25)), cell(e22, len(w22))
s25, s22 = station(e25, len(w25)), station(e22, len(w22))
rho = lambda a, b: spearmanr(a, b, nan_policy="omit")[0]

print(f"2022: {len(e22):,} delay events, {len(w22)} complete weeks, {e22['key'].nunique()} of {len(keys)} station-lines present")
print(f"2025-26: {len(e25):,} delay events, {len(w25)} weeks\n")
print("Rank agreement between periods (Spearman rho)")
print(f"  station, delays per week         {rho(s25.per_week, s22.per_week):.2f}")
print(f"  station, total delay minutes     {rho(s25.minutes, s22.minutes):.2f}")
print(f"  station, share from {CUT}+ min      {rho(s25.big_share, s22.big_share):.2f}")
print(f"  cell, share of weeks with delay  {rho(c25.rec, c22.rec):.2f}")

chr25 = c25.index[c25.rec >= T]
print(f"\nChronic cells in 2025-26 (T={T}): {len(chr25)}")
r22 = c22.loc[chr25, "rec"]
print(f"  also >= {T} in 2022: {(r22 >= T).sum()}   >= 0.4: {(r22 >= 0.4).sum()}   median 2022 share of weeks: {r22.median():.2f}")
others = c22.loc[c22.index.difference(chr25), "rec"]
print(f"  median 2022 share of weeks for all other cells: {others.median():.2f}")
top25 = set(c25.rec.nlargest(32).index); top22 = set(c22.rec.nlargest(32).index)
print(f"  overlap of the 32 most recurrent cells in each period: {len(top25 & top22)}")

tab = c25.loc[chr25].assign(rec22=r22).reset_index().sort_values("rec", ascending=False)
tab["rec"], tab["rec22"] = (100 * tab.rec).round(), (100 * tab.rec22).round()
print("\n" + tab.rename(columns={"rec": "2025-26 %", "rec22": "2022 %"})[["key", "col", "2025-26 %", "2022 %"]].to_string(index=False))
print("\nTop 5 stations by share from big incidents:")
print("  2025-26:", ", ".join(s25.big_share.nlargest(5).index))
print("  2022:   ", ", ".join(s22.big_share.nlargest(5).index))
