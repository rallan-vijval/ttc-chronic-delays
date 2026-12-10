# Evaluation B: what a totals ranking hides

**Question.** Existing TTC delay dashboards rank stations by total delay minutes (or show average delay length). Does that ranking blur the two kinds of problem the tool separates? Script: `analysis/totals_mislead.py`; output: `notes/totals_mislead_output.txt`; per-station table: `notes/totals_vs_tool_by_station.csv`.

Data: Jan 2025 – Aug 2026, 74 station-lines, 15,384 delays (> 0 min), 86 weeks. Chronic cell = delay in ≥ 50% of weeks; big incident = 20+ min; *incident-driven* station = ≥ 50% of its delay minutes from big incidents.

## 1. The top of a totals ranking mixes two kinds of problem

| | Top 10 by total minutes | Top 20 |
|---|---|---|
| Incident-driven stations | **3** (Victoria Park #6, Sheppard West #7, Woodbine #9) | 4 (+ Islington #14) |
| Stations with no chronic cell at all | 2 (Sheppard West, Woodbine) | **7** |

Victoria Park is both: one chronic cell and 53% of minutes from big incidents. A single total cannot express that; the tool shows both.

## 2. A totals ranking misses chronic problems

17 stations have at least one chronic cell. **9 of them are outside the top 10 by total minutes, and 4 are outside the top 20** (St Clair #21, Donlands #23, St George (Line 2) #24, Vaughan Metropolitan Centre #30). Some are among the most regular in the system: Greenwood (#18) has a delay in 74% of weeks in its worst slot, Coxwell (#20) 73%. VMC weekday midday was chronic in every year from 2018 to 2024 (step 7a), yet VMC ranks 30th by total minutes.

## 3. Average delay length measures severity only

Across stations, average delay length tracks the share of minutes from big incidents (ρ = 0.76) but not how often delays happen (ρ = −0.11). A dashboard that shows average length is showing the incidental side; one that shows total minutes is showing a blend.

## 4. The blend is less stable than its stable part

How well each year's station ranking (2018–2024) matches 2025–26:

| Ranking by | ρ range across 7 years |
|---|---|
| Delays per week | **0.78–0.90** |
| Total delay minutes | 0.71–0.81 |
| Average delay length | **0.13–0.47** |

Total minutes combines a stable part (how often) with an unstable part (big incidents), so its ranking repeats less well than frequency alone; average length barely repeats at all.

## Takeaway
A totals ranking puts incident-driven stations next to chronic ones, leaves out regular problems at lower-volume stations, and is driven partly by a component (big incidents) that does not persist. Separating frequency from severity, as the tool does, addresses all three.

## Limits
Thresholds (50% of weeks, 20 min, 50% share) are choices; the step 2 sensitivity analysis shows the frequency/severity contrast holds across them. No ridership data, so busier stations may still rank higher on any count-based measure.
