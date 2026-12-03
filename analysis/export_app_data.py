"""Export compact event data for the interactive tool (docs/data.js)."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from clean import load, COLS, ROOT

ORDER = {
 "YU": ["FINCH","NORTH YORK CTR","SHEPPARD","YORK MILLS","LAWRENCE","EGLINTON","DAVISVILLE","ST CLAIR","SUMMERHILL",
        "ROSEDALE","BLOOR","WELLESLEY","COLLEGE","TMU","QUEEN","KING","UNION","ST ANDREW","OSGOODE","ST PATRICK",
        "QUEEN'S PARK","MUSEUM","ST GEORGE","SPADINA","DUPONT","ST CLAIR WEST","CEDARVALE","GLENCAIRN","LAWRENCE WEST",
        "YORKDALE","WILSON","SHEPPARD WEST","DOWNSVIEW PARK","FINCH WEST","YORK UNIVERSITY","PIONEER VILLAGE",
        "HIGHWAY 407","VMC"],
 "BD": ["KIPLING","ISLINGTON","ROYAL YORK","OLD MILL","JANE","RUNNYMEDE","HIGH PARK","KEELE","DUNDAS WEST","LANSDOWNE",
        "DUFFERIN","OSSINGTON","CHRISTIE","BATHURST","SPADINA","ST GEORGE","BAY","YONGE","SHERBOURNE","CASTLE FRANK",
        "BROADVIEW","CHESTER","PAPE","DONLANDS","GREENWOOD","COXWELL","WOODBINE","MAIN STREET","VICTORIA PARK","WARDEN","KENNEDY"],
 "SHP": ["SHEPPARD-YONGE","BAYVIEW","BESSARION","LESLIE","DON MILLS"],
}
LABEL = {"NORTH YORK CTR": "North York Centre", "SHEPPARD": "Sheppard-Yonge", "BLOOR": "Bloor-Yonge",
         "YONGE": "Bloor-Yonge", "TMU": "TMU (Dundas)", "CEDARVALE": "Cedarvale (Eglinton W.)",
         "VMC": "Vaughan Met. Centre", "ST CLAIR": "St Clair", "ST CLAIR WEST": "St Clair West",
         "ST GEORGE": "St George", "ST ANDREW": "St Andrew", "ST PATRICK": "St Patrick",
         "QUEEN'S PARK": "Queen's Park", "HIGHWAY 407": "Highway 407"}
CAUSES = ["Passenger behaviour & security", "Person at track level", "Medical", "Signals & communications",
          "Train equipment", "Track, power & structures", "Weather & fire", "Operations & staff", "Other / unlisted"]

d, keys, weeks = load()
ev = d[d["Min Delay"] > 0]
stations = []
for line in ("YU", "BD", "SHP"):
    for i, st in enumerate(ORDER[line]):
        k = f"{st} ({line})"
        if k in keys:
            stations.append({"key": k, "label": LABEL.get(st, st.title()), "line": line, "order": i})
missing = set(keys) - {s["key"] for s in stations}
assert not missing, missing
sidx = {s["key"]: i for i, s in enumerate(stations)}
widx = {w: i for i, w in enumerate(weeks)}
cidx = {c: i for i, c in enumerate(CAUSES)}
rows = [[sidx[k], COLS.index(c), widx[w], int(m), cidx[g]]
        for k, c, w, m, g in zip(ev["key"], ev["col"], ev["week"], ev["Min Delay"], ev["cause"])]
data = {"meta": {"source": "Toronto Open Data, TTC Subway Delay Data (Jan 2025 - Aug 2026)",
                 "weeks": [str(w.start_time.date()) for w in weeks], "cols": COLS, "causes": CAUSES,
                 "note": "Delays > 0 min at station-lines with >= 100 records; partial first/last week dropped; "
                         "Dundas->TMU and Eglinton West->Cedarvale merged."},
        "stations": stations,
        "events": rows}   # [station, col, week, minutes, cause]
out = ROOT / "docs" / "data.js"
out.write_text("window.TTC_DATA = " + json.dumps(data, separators=(",", ":")) + ";\n")
print(len(stations), "stations,", len(rows), "events,", round(out.stat().st_size/1024), "KB")
