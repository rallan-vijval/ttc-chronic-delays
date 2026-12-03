# Step 7a: Replication across 2018–2024

**Question.** Are the 2025–26 patterns specific to that period, or do they hold year after year, including before, during and after the pandemic? This addresses the concern that the chronic finding rests on one dataset. (Supersedes the 2022-only check in `replication_2022.md`.)

**Method.** `analysis/replication_years.py`. Each calendar year 2018–2024 (51 complete weeks each, 6,000–9,000 delay events) is cleaned exactly like the dashboard data: same unit (station-line × weekday/weekend × 5 time slots), delays > 0 min, same 74 station-lines. Station names aligned across years (Dundas → TMU, Eglinton West → Cedarvale, "Vaughan MC" → VMC, and Line 4's "Yonge" → Sheppard-Yonge in 2018). Each year is compared with Jan 2025 – Aug 2026, and each pair of consecutive years is compared. Figure: `notes/fig_replication_years.png` (`analysis/fig_replication.py`). Full output: `notes/replication_years_output.txt`; tables as CSV in `notes/`.

## 1. Each year vs 2025–26 (Spearman ρ of rankings)

| Year | Delay events | Cells: share of weeks with a delay | Stations: delays per week | Stations: share of minutes from 20+ min incidents | 2025–26 chronic cells also ≥ 50% |
|---|---|---|---|---|---|
| 2018 | 6,456 | **0.81** | 0.85 | 0.03 | 16 of 32 |
| 2019 | 6,156 | **0.81** | 0.83 | 0.08 | 16 |
| 2020 | 6,220 | **0.76** | 0.84 | −0.13 | 11 |
| 2021 | 6,821 | **0.75** | 0.83 | 0.25 | 16 |
| 2022 | 8,143 | **0.80** | 0.78 | 0.00 | 19 |
| 2023 | 7,588 | **0.83** | 0.90 | 0.03 | 22 |
| 2024 | 8,996 | **0.85** | 0.88 | 0.35 | 30 |

In every year, the 32 cells that are chronic in 2025–26 had a median share of weeks with a delay of **44–61%**, against **6–14%** for all other cells.

## 2. Consecutive years

| Pair | Cells: recurrence | Stations: frequency | Stations: big-incident share |
|---|---|---|---|
| 2018 vs 2019 | 0.80 | 0.87 | −0.07 |
| 2019 vs 2020 | 0.77 | 0.88 | 0.27 |
| 2020 vs 2021 | 0.68 | 0.81 | 0.12 |
| 2021 vs 2022 | 0.73 | 0.89 | 0.11 |
| 2022 vs 2023 | 0.78 | 0.85 | 0.13 |
| 2023 vs 2024 | 0.81 | 0.93 | 0.23 |
| 2024 vs 2025–26 | 0.85 | 0.88 | 0.35 |

## 3. A persistent core, and newly emerging problems

Of the 32 cells chronic in 2025–26:
- **8 were chronic in all 7 earlier years**, and 12 in at least 6: Finch, Kipling, Kennedy, Bloor-Yonge (Line 1), Coxwell and Vaughan Metropolitan Centre on weekday middays; Eglinton and Kennedy on weekday mornings (all 7 years); plus Kipling and Finch weekday mornings, Eglinton weekday midday and Wilson weekday morning (6 years).
- **7 were chronic in at most one earlier year**: these are *emerging* problems: Union weekday midday (22% of weeks in 2018 → 76% in 2024 → 64% in 2025–26), Union weekday morning, Bloor-Yonge (Line 1) weekday morning, St Clair weekday midday, St George (Line 2) weekday midday, Kipling weekday evening and Donlands weekday midday. Bloor-Yonge's (Line 1) PM rush is also fairly new (chronic in 2 earlier years; 37% of weeks in 2018 → 72% in 2025–26).

## Interpretation
- **How often a place has delays is a stable property across eight years**, including the 2020–21 pandemic period (ρ 0.75–0.85 vs 2025–26; 0.68–0.85 between consecutive years).
- **Where big incidents hit is not**: ρ between −0.13 and 0.35, never close to the frequency values. Adjacent years agree a little more (up to 0.35), so a few stations may have a mildly lasting tendency, but most of the variation looks like chance.
- Chronic problems are mostly long-standing, which supports planning lasting fixes around them; a few are new and growing, which a single-period view would miss. The weekly strip in the dashboard shows only 2025–26; a multi-year view is a possible extension.

## Caveats
- Logged delays rose from about 120–135 a week (2018–21) to about 175–180 a week (2024–26); reporting practice also changed (e.g. the SafeTTC app). Rank-based comparison reduces, but does not remove, the effect of this.
- 2020–21 ridership was far below normal; Line 3 (SRT) ran until 2023 and is excluded throughout.
- Yearly files cover 51 complete weeks; 2025–26 covers 86.
