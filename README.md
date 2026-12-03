# Project - Separating Chronic from Incidental Delays

A linked-view visual analytics tool for TTC subway delay data (STA2555H Information Visualization, University of Toronto).

Delay problems come in two kinds: **chronic** ones that recur at the same station and time week after week, and **incidental** ones, rare large incidents. They need different responses, and totals and averages blur them together. This tool shows them side by side.

**Live tool:** https://rallan-vijval.github.io/ttc-chronic-delays/

## What's here

| Folder | Contents |
|---|---|
| `docs/` | The interactive tool (`index.html` + `data.js`), served by GitHub Pages. Open `docs/index.html` in a browser to run it locally. |
| `analysis/` | `clean.py` (shared cleaning), `step2_definition.py` (chronic definition and cutoff sensitivity), `export_app_data.py` (builds `docs/data.js`), `cause_groups.py`, `chronic_analysis.py` (first exploratory analysis) |
| `data/` | Raw TTC subway delay data (Jan 2025 – Aug 2026; 2022 for replication) and the delay-code → cause-group table |
| `notes/` | Requirements table, related work, existing dashboards, design choices, chronic definition, cause groups |

## Reproduce

```bash
pip install pandas numpy scipy openpyxl
python analysis/step2_definition.py     # sensitivity tables
python analysis/export_app_data.py      # rebuilds docs/data.js
```

## Definitions

- **Cell:** station-line × weekday/weekend × time slot (Morning 5–9, Midday 9–16, PM peak 16–19, Evening 19–23, Night).
- **Chronic cell:** at least one delay (> 0 min) in ≥ 50% of the 86 complete weeks (adjustable).
- **Big incident:** a single delay ≥ 20 min (adjustable). **Severity** = share of delay minutes from big incidents.
- Stations renamed in Dec 2025 are merged (Dundas → TMU, Eglinton West → Cedarvale).

## Data source and licence

City of Toronto Open Data, *TTC Subway Delay Data*, used under the Open Government Licence – Toronto. Cause groups are the author's own grouping of the TTC delay codes.
