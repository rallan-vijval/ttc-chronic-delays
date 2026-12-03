# Step 7a: Replication on 2022 data

**Question.** Were the 2025–26 chronic patterns already there in 2022, an independent period three years earlier? This addresses the concern that the chronic finding rests on one dataset.

**Method.** `analysis/replication_2022.py`. Same cleaning, unit (station-line × weekday/weekend × 5 time slots), delays > 0 min, and the same 74 station-lines. 2022: 8,142 delay events over 51 complete weeks. Station names aligned across years (Dundas → TMU, Eglinton West → Cedarvale, "Vaughan MC" → VMC). Full output: `notes/replication_2022_output.txt`.

## Results

| Measure | Rank agreement, 2022 vs 2025–26 (Spearman ρ) |
|---|---|
| Station: delays per week | **0.78** |
| Station: total delay minutes | 0.71 |
| Cell: share of weeks with a delay | **0.80** |
| Station: share of minutes from 20+ min incidents | **0.00** |

Of the **32 chronic cells** in 2025–26 (delay in ≥ 50% of weeks):
- **19** were also chronic in 2022, and **27** had a delay in at least 40% of 2022 weeks.
- Their median 2022 share of weeks was **58%**, against **12%** for all other cells.
- The 32 most recurrent cells in each period share **19** cells.

The most chronic cells barely moved: Finch weekday midday 84% (2022) → 83% (2025–26); Kennedy weekday midday 82% → 79%; Kipling weekday midday 75% → 81%; Eglinton weekday morning 92% → 76%.

Cells that weakened or strengthened between periods include Bloor-Yonge (Line 1) PM rush (39% → 72%), Union weekday midday (37% → 64%) and St George (Line 2) weekday midday (27% → 50%).

## Interpretation

- **Frequency is a stable property of a place and time, across years.** The same pattern as the split-half test within 2025–26 (ρ 0.81–0.94), now across a three-year gap.
- **Severity share does not carry over at all (ρ = 0.00).** Which stations lose the most minutes to big incidents in one period says nothing about the next. A few stations (Woodbine, Islington) are in the top five in both periods, which is worth noting but does not change the overall picture.
- This supports the core design: recurrence is the measure to plan lasting fixes around; severity share flags incidents, not places.

## Caveats
- 2022 had fewer logged delays (about 160 a week vs 179) and different conditions (ridership recovering after the pandemic, Line 3 still running; Line 3 is excluded).
- 51 weeks vs 86, so 2022 shares are slightly noisier.
- Reporting practice may have changed between periods (e.g. the TTC encouraging reports through the SafeTTC app).
