"""Summarize delays by cause group (code -> group table in data/subway_code_groups.csv)."""
import pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
g = pd.read_csv(ROOT / "data" / "subway_code_groups.csv")
d = pd.read_csv(ROOT / "data" / "TTC_Subway_Delay_Data_since_2025.csv")
e = d[d["Min Delay"] > 0].copy()
e["group"] = e.Code.map(dict(zip(g.code, g.group))).fillna("Other / unlisted")
s = e.groupby("group")["Min Delay"].agg(events="size", minutes="sum", avg="mean")
s["% events"] = 100 * s.events / s.events.sum()
s["% minutes"] = 100 * s.minutes / s.minutes.sum()
s["% events >= 20 min"] = 100 * e[e["Min Delay"] >= 20].groupby("group").size().reindex(s.index).fillna(0) / s.events
print(s.sort_values("events", ascending=False).round(1).to_string())
