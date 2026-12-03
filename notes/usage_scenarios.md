# Step 7b: Usage scenarios

Three walkthroughs of the dashboard on real data (Jan 2025 – Aug 2026), each answering a question an analyst working from public data would ask. They follow the "usage scenario" style of MetroBUX and BNVA. They are run by the author, so they show what the design makes *possible*, not how well other people use it (that is step 7c). Screenshots: `notes/scenarios/`.

User throughout: an analyst outside the TTC (advocacy group, journalist, councillor's office) using the public delay logs.

---

## Scenario 1: "Where would a lasting fix pay off?"  (R2, R3, R4)

**Steps.** Open the dashboard; the 32 chronic squares are already outlined. Set rows to *Most recurrent first*. Click **Kipling (Line 2), weekday midday**.

![Scenario 1](scenarios/s1_kipling.png)

**What the views show.**
- **Grid:** the top rows are terminals and the Bloor-Yonge interchange on weekday mornings and middays (Finch 83% of weeks, Kipling 81%, Kennedy 79%, Bloor-Yonge 77%).
- **Weekly strip:** Kipling weekday midday had a delay in **70 of 86 weeks**, dense in both halves; only 7 weeks had a 20+ min incident.
- **Cause bars:** **Operations & staff is 47% of these delays vs 14% elsewhere.** The most common codes are "miscellaneous transportation (employee non-chargeable)" and "operator not in position", plus "unsanitary vehicle"; each of these averages under 4 minutes.
- **Outside the dashboard (step 7a):** Kipling weekday midday was chronic in all 7 years from 2018 to 2024.

**Insight.** Kipling's midday problem is small, regular and operational, the kind that suggests a process at the terminal (e.g. turning trains and crews around) rather than bad luck. The same pattern appears at Finch, Kennedy and Vaughan, where unsanitary vehicles and ill passengers taken off trains also recur. This is a hypothesis for the TTC to check, not a cause the data proves.

**What a totals dashboard shows.** Kipling ranks #1 by delay count and by total minutes, so it would look "worst", but nothing says whether its problem is regular or a few bad days, or that it has lasted eight years.

---

## Scenario 2: "Is Woodbine a bad station?"  (R1, R4, R5)

**Steps.** Click the **Woodbine** dot (top of the scatter). Hover its **weekday AM rush** square.

![Scenario 2](scenarios/s2_woodbine.png)

**What the views show.**
- **Scatter:** only **1.7 delays a week** (rank 42 of 74 by count), but **69% of its delay minutes** came from 20+ min incidents, the highest of any station.
- **Grid:** Woodbine's row is pale with no chronic squares.
- **Hover readout:** weekday AM rush had 14 delays but 972 minutes. **One delay, an ice/snow problem at 5:50 am on 26 January 2026, was logged at 827 minutes** (almost 14 hours), a third of all Woodbine's delay minutes.
- **Weekly strip** (weekday midday): delay in 31 of 86 weeks (37% and 35% in the two halves), with scattered orange weeks; even without the January incident, 54% of its minutes come from big incidents (track and power problems).

**Insight.** Woodbine's problem is incidental: a few long incidents, not a recurring one. The useful question is about incident response and infrastructure, not daily operations.

**What a totals dashboard shows.** Ranked by total delay minutes, Woodbine is **#9 of 74**, between Bloor-Yonge (#8) and Union (#10), so it would sit in any "ten worst stations" list next to stations with genuinely recurring problems. Two other top-ten stations by minutes, Victoria Park (#6) and Sheppard West (#7), also get more than half their minutes from big incidents.

---

## Scenario 3: "What causes rare-but-big delays, compared with frequent small ones?"  (R1, R3)

**Steps.** In the scatter, drag a box around the **top-left** stations (fewer than 2.5 delays a week, at least 40% of minutes from big incidents): Rosedale, Glencairn, Yorkdale, Islington, Old Mill, Broadview, Woodbine. Switch the cause bars to *share of delay minutes*. Then drag around the **bottom-right** stations (Finch, Davisville, Bloor-Yonge, Wilson, Kipling, Kennedy) and compare.

![Scenario 3](scenarios/s3_rare_big.png)

**What the views show.**

| Cause group | Rare-but-big stations (% of minutes) | Everything else | Frequent-small stations (% of events) | Everything else |
|---|---|---|---|---|
| Weather & fire | **21.4** | 7.5 | 3.6 | 2.6 |
| Track, power & structures | **15.2** | 10.1 | 7.1 | 8.2 |
| Operations & staff | 6.2 | 10.8 | **19.8** | 13.1 |
| Signals & communications | 7.6 | 10.4 | 7.5 | 12.7 |

**Insight.** The two groups differ in cause, not only in size. Rare-but-big stations lose minutes to weather, fire, track and power problems; frequent-small stations have more operational causes. That matches the split between responding to incidents and fixing recurring processes.

**What a totals dashboard shows.** Cause charts for the whole network or a single station, by count or by minutes, but no way to select stations *by the kind of problem they have* and compare their causes.

---

## What the scenarios show about the design
- The **linked selection** is what makes each answer possible: frequency, severity, cause and time are always about the same stations.
- The **scatter** separates cases a totals ranking puts side by side (Kipling vs Woodbine).
- The **weekly strip** and the **hover readout** let an analyst check *why* a station looks the way it does (one 14-hour incident).
- **Gap found:** the dashboard covers 2025–26 only. Scenario 1's strongest evidence (eight years of persistence) came from the separate analysis; a multi-year view is a natural extension.

## Limits
Run by the author, who knows the data; selections chosen with that knowledge. Interpretations of causes (e.g. terminal turnaround) are hypotheses from coded logs, which record one primary cause per delay.
