# Step 2: Definition of "chronic" and cutoff checks

Data: TTC subway delay data, Jan 2025 – Aug 2026, 86 complete weeks, 74 station-lines (≥100 records; Dundas→TMU and Eglinton West→Cedarvale merged, renamed by the TTC in Dec 2025), 15,384 delay events (> 0 min). Scripts: `analysis/clean.py`, `analysis/step2_definition.py`.

## Definition (used identically in all three views)
- **Unit (a "cell"):** station-line × day type (weekday / weekend) × time slot (Morning 5–9, Midday 9–16, PM peak 16–19, Evening 19–23, Night). 74 × 10 = 740 cells.
- **Frequency (recurrence):** share of weeks in which the cell has at least one delay.
- **Chronic cell:** delay in ≥ 50% of weeks (T = 0.5). 32 cells (4.3%).
- **Chronic station:** a station-line with at least one chronic cell. Station rankings are summaries of cells.
- **Big incident:** a single delay of ≥ 20 minutes. **Severity** = share of a cell's (or station's) delay minutes that come from big incidents.

## A. Severity cutoff sensitivity (split-half Spearman ρ for severity share)
| Cutoff | % of events | % of minutes | Station ρ | Cell ρ |
|---|---|---|---|---|
| 10 min | 16.5 | 49.8 | 0.20–0.35 | 0.24–0.33 |
| 15 min | 8.3 | 37.3 | −0.01–0.16 | 0.07–0.21 |
| **20 min** | **4.7** | **29.3** | **0.08–0.20** | **−0.00–0.07** |
| 30 min | 2.1 | 21.3 | 0.10–0.18 | 0.10–0.14 |

## B. Frequency stability (split-half Spearman ρ)
| Level | Measure | ρ |
|---|---|---|
| Station | delay events per week | 0.88–0.94 |
| Station | total delay minutes | 0.74–0.81 |
| Cell | delay events per week | 0.81–0.83 |
| Cell | share of weeks with a delay | 0.81–0.82 |
| Cell | total delay minutes | 0.66–0.69 |

## C. Chronic threshold sensitivity
| T | Cells flagged | % of cells | Flagged in one half and still ≥ T in the other |
|---|---|---|---|
| 0.3 | 131 | 17.7 | 72–81% |
| 0.4 | 63 | 8.5 | 75–80% |
| **0.5** | **32** | **4.3** | **80–83%** |
| 0.6 | 17 | 2.3 | 64–78% |
| 0.7 | 10 | 1.4 | 75–90% |

Splits: first vs. second half of the 86 weeks, and odd vs. even weeks. Ranges show both.

## Takeaways
1. The main result holds at every cutoff: frequency persists (ρ ≥ 0.81), severity share does not (ρ ≤ 0.35).
2. At 10 min severity is somewhat more stable (0.20–0.35), because a 10-min "big incident" covers half of all delay minutes and starts to behave like frequency. 20 min is kept as the default; the paper should report the full table.
3. T = 0.5 has the best persistence among the middle values (80–83%) and flags a small, readable set (32 cells), so it is a reasonable default. The slider in the prototype can expose T.
4. Correction: after merging the two renamed stations, the station-level events-per-week range is 0.88–0.94 (the video deck said 0.82–0.93). Use the new figure.
