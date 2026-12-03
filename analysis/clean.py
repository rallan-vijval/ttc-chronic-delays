"""Shared cleaning for the TTC subway delay data (Jan 2025 - Aug 2026).

Unit of analysis: a *cell* = station-line x day type (weekday/weekend) x time slot.
"""
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "TTC_Subway_Delay_Data_since_2025.csv"
CODES = ROOT / "data" / "subway_code_groups.csv"
MIN_RECORDS = 100
SLOTS = ["Morning", "Midday", "PM peak", "Evening", "Night"]   # 5-9, 9-16, 16-19, 19-23, 23-5
COLS = [f"{d} {s}" for d in ("Wkdy", "Wknd") for s in SLOTS]
# Stations renamed by the TTC in December 2025 (old name -> current name)
RENAMES = {"DUNDAS": "TMU", "EGLINTON WEST": "CEDARVALE"}


def load(path=SRC, renames=RENAMES, min_records=MIN_RECORDS):
    if str(path).endswith(".csv"):
        df = pd.read_csv(path)
    else:  # older yearly files have one sheet per month
        df = pd.concat(pd.read_excel(path, sheet_name=None).values(), ignore_index=True)
    df["dt"] = pd.to_datetime(df["Date"].astype(str).str[:10] + " " + df["Time"].astype(str))
    s = df["Station"].str.upper().str.strip()
    is_station = s.str.contains(r"\sSTAT")                       # drops yards and line-wide rows
    base = s.str.replace(r"\s+(?:(?:YU|BD|SHP|YUS|SRT|MC|SUBWAY)\s+)?STAT(?:I(?:O(?:N)?)?)?\b.*$",
                         "", regex=True).str.strip()           # also fixes truncated "STATIO"
    line = df["Line"].astype(str).str.upper().str.replace(r"\s+", "", regex=True).replace({"YUS": "YU"})
    d = df[is_station & line.isin(["YU", "BD", "SHP"])].copy()
    b = base[d.index]
    yu = line[d.index] == "YU"
    b = b.where(~yu, b.replace(renames))                        # renames apply to Line 1 only
    d["station"], d["line"] = b, line[d.index]
    d["key"] = d["station"] + " (" + d["line"] + ")"
    h = d["dt"].dt.hour
    d["slot"] = np.select([(h >= 5) & (h < 9), (h >= 9) & (h < 16), (h >= 16) & (h < 19), (h >= 19) & (h < 23)],
                          SLOTS[:4], default="Night")
    d["col"] = np.where(d["dt"].dt.dayofweek < 5, "Wkdy", "Wknd") + " " + d["slot"]
    weeks = sorted(df["dt"].dt.to_period("W").unique())[1:-1]  # drop partial first/last week
    d["week"] = d["dt"].dt.to_period("W")
    d = d[d["week"].isin(weeks)]
    vc = d["key"].value_counts()
    keys = sorted(vc[vc >= min_records].index)
    d = d[d["key"].isin(keys)]
    g = pd.read_csv(CODES)
    d["cause"] = d["Code"].map(dict(zip(g.code, g.group))).fillna("Other / unlisted")
    return d, keys, weeks
