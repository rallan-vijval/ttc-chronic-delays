# Existing TTC delay dashboards (review for gap and evaluation baseline)

## D1. TTC Delay Analytics, ttcdelay.kbains.com (Karman Singh Bains)
Personal project; 900,000+ incidents, 2014–2026, all modes; refreshed weekly. Disclaimer: "for curiosity and general awareness, not for decision-making."
- **Map:** routes / wards / neighbourhoods / hotspots coloured by Time, Frequency or per-trip Rate (incidents per 1,000 scheduled trips, normalized against the *current* schedule).
- **Dashboard:** KPI tiles (total incidents, average incident length, total delay hours, incidents per 1,000 trips); incidents over time by year, split by time of day; incidents by category (bar); **day-of-week × hour heatmap** (network-wide); top-5 routes (bars); three donut charts (human factor, avoidability, weekday/weekend); sortable route table (incidents, avg incident length, delay per trip, incidents per 1,000 trips).
- **Also:** Live alerts map (GTFS-RT); reachability (isochrone) map.
- **Strengths to acknowledge:** per-trip normalization (addresses volume, our R7); Frequency/Time toggle on every chart; cause categories (human factor, avoidability).
- **What it cannot answer:** subway appears only as whole lines (Line 1, Line 2) in the route table, not station by station; frequency and time are a *toggle*, never shown together for the same place; severity is an *average* incident length, which blends many short delays with a few long ones; the heatmap is for the whole network, not per station; no view of whether a pattern repeats week after week; filters, not linked selection; donuts for part-to-whole.

## D2. TTC Delays Dashboard, ttcdelay.streamlit.app
Appears to be an earlier version by the same developer (the About page above lists a 2025 Streamlit app); screenshots show 2023 data dominated by bus routes (Eglinton West, Finch West).
- **Views:** KPI tiles (avg, median, max delay; total incidents; most delayed route; peak hour); monthly average delay (line); peak-hours bars; **top 10 routes by delay frequency and top 10 by delay severity (average minutes), as two separate bar charts**; delay by time of day over months (lines); incidents and median delay by hour; Prophet forecast; embedded Tableau (day × hour heatmap, bubble chart of incident types, treemap of routes).
- **What it cannot answer:** shows frequency and severity side by side but as two unlinked rankings of routes, using averages; no subway station view; no repetition across weeks; rainbow/viridis colour on bars and bubble charts add little.

## D3. TTC Delay Insights, ttcdelayinsights.ca (Asvathaman; code: github.com/asvath/SmartTransit)
**Subway-specific, so the closest existing tool.** Could not be opened; described from press coverage (blogTO, Nov 2025) and its code repository.
- Groups 140+ delay codes into 9 categories; station statistics, hotspot stations; a rider "buffer time" estimate.
- Repository computes, per station: total delays, time lost, **major delays (over 20 minutes)**, share of system-wide delays, top reasons; per line/direction/time window: **probability of at least one delay**, 90th-percentile delay count, recommended buffer time.
- **Overlap with us:** it already uses a 20-minute "major delay" cutoff (a precedent for ours) and a probability-of-a-delay measure.
- **Difference:** its probability is per line/direction/time window for rider trip planning, not per station × time slot; no test of whether patterns persist; no separation of recurring vs one-off problems; aimed at riders, not analysts. **Site status:** unreachable in December 2026 (domain does not resolve; no Wayback Machine copy found by the author). Describe it from the blogTO article (Nov 2025) and the GitHub repository, and say so in the paper.

## Gap (from all three)
Existing public tools report totals, averages and rankings, and let users switch between frequency and time. None shows, for the same station and time slot, how often delays recur across weeks next to how much of the delay comes from big incidents, linked to causes, nor tests whether the recurring pattern holds in other weeks.

## Evaluation baseline
D1 is the most complete and active, but it has no subway-station view, so asking subway-station questions of it would be unfair. Recommended baseline: a **totals-based view built from the same subway data** that copies the common design of D1/D2 (station ranking table with incidents, total minutes and average incident length; a network day × hour heatmap; a cause bar chart). Same data, same stations, only the design differs. D1 can be shown in the paper as the real-world reference.
