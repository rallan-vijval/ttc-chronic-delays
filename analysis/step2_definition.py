"""Step 2: lock the unit of 'chronic' and test the cutoffs.
Unit = cell = station-line x day type (weekday/weekend) x time slot.
"""
import numpy as np, pandas as pd
from scipy.stats import spearmanr

import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from clean import load, COLS
d, KEYS, weeks = load()
ev = d[d["Min Delay"]>0]
print(f"events>0: {len(ev):,}  station-lines: {len(KEYS)}  weeks: {len(weeks)}  cells: {len(KEYS)*len(COLS)}")
half = len(weeks)//2
SPLITS = {"first/second half": (weeks[:half], weeks[half:]), "odd/even weeks": (weeks[0::2], weeks[1::2])}
grid = pd.MultiIndex.from_product([KEYS, COLS], names=["key","col"])

def cell_stats(e, wk, cut):
    e = e[e["week"].isin(wk)]; g = e.groupby(["key","col"])
    o = pd.DataFrame(index=grid)
    o["rec"] = (g["week"].nunique()/len(wk)).reindex(grid).fillna(0)
    o["per_week"] = (g.size()/len(wk)).reindex(grid).fillna(0)
    o["minutes"] = g["Min Delay"].sum().reindex(grid).fillna(0)
    big = e[e["Min Delay"]>=cut].groupby(["key","col"])["Min Delay"].sum().reindex(grid).fillna(0)
    o["big_share"] = (big/o["minutes"]).where(o["minutes"]>0)
    return o

def station_stats(e, wk, cut):
    e = e[e["week"].isin(wk)]; g = e.groupby("key")
    o = pd.DataFrame({"per_week": g.size()/len(wk), "minutes": g["Min Delay"].sum()}).reindex(KEYS).fillna(0)
    big = e[e["Min Delay"]>=cut].groupby("key")["Min Delay"].sum().reindex(KEYS).fillna(0)
    o["big_share"] = big/o["minutes"]; return o

def rho(a,b):
    m = a.notna() & b.notna(); return spearmanr(a[m], b[m])[0]

# ---- A. severity cutoff sensitivity
rows=[]
for cut in (10,15,20,30):
    r = {"cutoff (min)": cut,
         "% of events": 100*(ev["Min Delay"]>=cut).mean(),
         "% of minutes": 100*ev.loc[ev["Min Delay"]>=cut,"Min Delay"].sum()/ev["Min Delay"].sum()}
    for lvl, fn in (("station", station_stats), ("cell", cell_stats)):
        rs = []
        for wa, wb in SPLITS.values():
            A, B = fn(ev, wa, cut), fn(ev, wb, cut)
            if lvl=="cell":  # only cells with enough minutes in both halves for a share to mean anything
                ok = (A["minutes"]>=60)&(B["minutes"]>=60); A, B = A[ok], B[ok]
            rs.append(rho(A["big_share"], B["big_share"]))
        r[f"{lvl} big-share rho"] = f"{min(rs):.2f}–{max(rs):.2f}"
    rows.append(r)
A_tab = pd.DataFrame(rows)

# ---- B. frequency stability for comparison (does not depend on cutoff)
fr = []
for lvl, fn in (("station", station_stats), ("cell", cell_stats)):
    for metric in ("per_week","minutes") + (("rec",) if lvl=="cell" else ()):
        rs = [rho(fn(ev,wa,20)[metric], fn(ev,wb,20)[metric]) for wa,wb in SPLITS.values()]
        fr.append({"level": lvl, "measure": metric, "rho range": f"{min(rs):.2f}–{max(rs):.2f}"})
B_tab = pd.DataFrame(fr)

# ---- C. chronic threshold T: how many cells flagged, and do they stay chronic in the other half
cr=[]
full = cell_stats(ev, weeks, 20)
for T in (0.3,0.4,0.5,0.6,0.7):
    keep=[]
    for wa,wb in SPLITS.values():
        A,B = cell_stats(ev,wa,20), cell_stats(ev,wb,20)
        f = A["rec"]>=T
        keep.append((B.loc[f,"rec"]>=T).mean())
        # also how often a non-flagged cell becomes flagged
    cr.append({"T (share of weeks)": T, "cells flagged (all weeks)": int((full["rec"]>=T).sum()),
               "% of cells": round(100*(full["rec"]>=T).mean(),1),
               "flagged in one half, still >=T in other": f"{100*min(keep):.0f}–{100*max(keep):.0f}%"})
C_tab = pd.DataFrame(cr)

pd.set_option("display.width",200)
print("\nA. Severity cutoff sensitivity\n", A_tab.round(1).to_string(index=False))
print("\nB. Frequency stability (split-half Spearman)\n", B_tab.to_string(index=False))
print("\nC. Chronic threshold sensitivity\n", C_tab.to_string(index=False))

