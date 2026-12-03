# Step 3: Requirements table (draft 1)

**Method.** Collect recent public documents about TTC subway delays → record each concrete finding or complaint → turn it into the question an analyst would ask → group questions into requirements → map each requirement to a view in the tool. Every requirement must trace to at least two sources.

**Target user.** Analysts outside the TTC who work from public data: advocates, journalists, councillors' staff, researchers.

## Sources reviewed

| ID | Source | Type | Date |
|---|---|---|---|
| S1 | Steve Munro, "TTC Rapid Transit Delays 2014–2026" (stevemunro.ca) | Advocate analysis | Oct 26, 2026 |
| S2 | Open Data Canada, "TTC subway delays 2025" (opendatacanada.ca) | Data journalism | Apr/May 2026, updated Sep 2026 |
| S3 | Steve Munro, "Reviewing Subway Delay Data 2025–2026" | Advocate analysis | Jun 3, 2026 |
| S4 | Steve Munro, "TTC Board Meeting: June 3, 2026" (review of the CEO report's delay charts) | Critique of official reporting | May 31, 2026 |
| S5 | Steve Munro, "How Can We Increase TTC Service?" | Advocate analysis | Oct 2, 2026 |
| S6 | CBC, "Councillors tell TTC to improve delay response as commuter frustration simmers" | News (board motion) | Jan 27, 2025 |
| S7 | CBC, "Toronto faced over 93 hours of unplanned subway delays in July: report" (TTC CEO report) | News (official figures) | Sep 10, 2025 |
| S8 | blogTO on Karman Singh Bains' TTC delay dashboard (ttcdelay.kbains.com) | Existing tool | Feb 2026 |
| S9 | Sarah MacMillan, CBC, "Why your subway ride is getting slower, according to TTC data" | Data journalism | Oct 13, 2026 |
| S10 | Michael Smee, CBC, "TTC ridership is down — and customer satisfaction is too, a new report suggests" | News (CEO report, board motion) | Apr 16, 2026 |
| — | *Not included:* ttcdelayinsights.ca (could not be opened) | | |

## From findings to requirements

| Finding in source | Question it raises | Req. | Sources |
|---|---|---|---|
| Riders "not only fear the TTC will be unreliable, they actually predict that it will be" (board member, S10), while hydraulic fluid leaks shut Line 2 for hours (S10). Total delay time is up >50% since 2019 (S9). | Which problems are the predictable, everyday kind, and which are rare shutdowns? | **R1** | S9, S10 |
| Ranking causes by count, by average length and by total time gives different orders. Disorderly patron: ~4 a day, mostly < 5 min; Priority One: ~2 a month, > 1 hour each (S2). "Some common events produce little delay, while rare ones can have a large effect" (S1). | When something ranks high on total delay, is it many short delays or a few long ones? | **R1** | S1, S2, S3 |
| Delays concentrate in certain stations (interchanges, terminals) and times (9 PM peak, Sundays) (S2). Existing dashboard maps delay "hotspots" (S8). The TTC says it uses its data to "deploy staff when and where they are needed most" (S9). | Which stations, at which times, have delays week after week? | **R2** | S2, S8, S9 |
| TTC reports split delays 51% external / 49% operational (S7). Board asked staff to investigate root causes of repeated ATC signal failures (S6). Equipment and infrastructure delays are growing (S1, S3). | Is a recurring problem passenger-related or equipment-related, i.e. what kind of fix does it need? | **R3** | S1, S3, S6, S7 |
| Line 2 signal delays changed around Jan 2024; axle-counter issues growing (S1). A December "string" of ATC failures (S6). One analysis covers only one year, with no trend (S2). | Is this pattern stable over time, or a short burst? | **R4** | S1, S2, S6 |
| Logs record only the primary cause, no ridership or passengers affected, sub-minute delays inconsistently logged, codes coarse (S1, S2, S3, S4). More than half of 2025 logs caused no delay, and slow zones (17, mostly Line 1) are not in the logs at all (S9). The TTC notes that encouraging reports via the SafeTTC app may itself raise counts (S9). | What can and can't this data tell me? | **R5** | S1, S2, S3, S4, S9 |
| CEO report's pie chart has no legend; "Assault" and "Priority One" are merged (S4). | Can I read the chart and trust the categories? | **R6** | S4 |
| Busy areas show more delays, and the dashboard does not adjust for volume (S8). | Does a station look bad just because it is busy? | **R7** | S8 (+ peer review) |

## Requirements and the views that serve them

| Req. | The tool should… | View(s) |
|---|---|---|
| **R1** | Show *how often* and *how severe* as separate measures for the same station and time. | Frequency matrix + severity view |
| **R2** | Show recurrence by station × day type × time slot, so repeat problems stand out. | Frequency matrix (station × time) |
| **R3** | Show the cause mix for any selection, and let the user compare chronic cells with the rest. | Cause view, linked to the matrix |
| **R4** | Show whether a cell's delays are spread across weeks or clustered in a few. | Weekly strip for the selected cell (small, in the detail panel) |
| **R5** | State the data's limits in the interface and avoid implying passenger impact; count only logs with a delay > 0 min; note that slow zones and reporting changes are not captured. | Notes/legend; measures named as "delay events" and "delay minutes" |
| **R6** | Use labelled, readable encodings; keep cause groups distinct. | No pie charts; direct labels; grouped causes with a fixed colour per group |
| **R7** | Use a measure that is not simply proportional to volume, and say what remains uncorrected. | "Share of weeks with a delay" (bounded 0–1); limitation stated |

## Worked example (one row, end to end)

1. **Finding (S2):** Disorderly-patron incidents happen about four times a day and mostly clear in under five minutes; Priority One incidents happen about twice a month but last over an hour. Both rank high by total hours.
2. **Question:** If a station ranks high on total delay, is that because of many short delays or a few long ones?
3. **Requirement R1:** Show frequency and severity separately for the same station and time.
4. **Design:** The frequency matrix shows how many weeks each station-time has a delay; the linked severity view shows what share of its minutes came from incidents of 20+ minutes.
5. **On our data:** Kipling stands out in the matrix (delays most weekday mornings), while Woodbine's minutes are dominated by a few big incidents. A totals ranking puts them side by side; the two views separate them.

## Gap this shows

The sources rank delays by cause, line or system, by count, average or total, and say these rankings disagree (S2, S3). None of the sources reviewed checks, at the station-and-time level, whether a pattern repeats across weeks. That is the gap the tool fills.
