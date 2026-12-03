# Step 4: Related work notes (draft 1: three transit papers read in full)

## Paper table

| | Boudabbous et al. 2025 | Leung et al. 2023 | Xiao et al. 2024 (MetroBUX) |
|---|---|---|---|
| **Venue** | ISORC 2025 (IEEE), 6 pp. | Information Visualisation (IV) 2023, 6 pp. | IEEE Trans. Intelligent Transportation Systems 25(6), 2024 |
| **Data** | Montreal bus GTFS-RT, all routes, 3 months (Sep–Dec 2024) | Winnipeg bus on-time departure data, 2021–2022 | Bus operational (arrival time) data, one city |
| **Goal** | Classify and map schedule deviations as **systematic (recurring)** vs **stochastic (unforeseen)** | Find neighbourhoods/routes with frequent late or early departures and the factors behind them | Explore uncertainty (variation) of bus arrival times over space and time |
| **How** | Systematic/stochastic classification (from their 2024 paper); H3 hexagon maps at two resolutions; KeplerGL with time slider and route filter | Frequent-pattern mining and association rules over {neighbourhood, route, time-of-day, "late"}; bar charts, time series, area maps | Stop-level uncertainty model, KDE density map, nested tracking graph over time; Map, Temporal and Trip views, linked |
| **Charts** | Hexagon maps, stacked bars by route (% late/too late), deviation by hour | Column charts (early/on-time/late ratio); bar charts of **count** vs **severity (sum of deviation)**; monthly time series; choropleth | Density map, nested tracking graph, trip (Marey-style) view |
| **Requirements from** | Not stated (authors' own framing) | Not stated | 10-month collaboration and interviews with one transport researcher → R1–R4 |
| **Evaluation** | Case study only; authors say it is "primarily diagnostic" and not validated with the agency | Applied to real data (examples of mined rules); no users | Three case studies + semi-structured interviews (~1 h) with 5 domain experts |
| **Users** | Transit planners (stated, not involved) | "Decision makers", service providers | Transport planners and bus operators |

## What each one gives us

**Boudabbous et al. (closest prior work).** They already separate *systematic (recurring)* from *stochastic (unforeseen)* delays and visualize both, and they cite earlier transportation work making the same split (Wessel & Widener, Toronto buses; Aemmer et al., Seattle; both to be checked before citing). So the chronic/incidental idea is **not new**: it is an established distinction. That is good grounding and a novelty risk.
- *Borrow:* the systematic/stochastic framing and vocabulary; time-of-day analysis showing recurring peaks.
- *Differs from us:* bus schedule deviations from real-time GPS, not subway incident logs; no cause data; no test that "systematic" persists in held-out time; validation left to future work.
- *Do not adopt:* map-based hexagon view. A subway has ~75 stations on lines, so a map adds little over a station × time grid.

**Leung et al.** Very close to our temporal design.
- *Borrow:* their time-of-day categories are **the same five slots we use** (Morning 5–9, work hours 9–16, PM peak 16–19, Evening 19–23, Night), which gives us a precedent. They show **count and severity separately** (number of late buses vs sum of deviation) and discuss which to aggregate by. They offer **normalized frequency (late ratio)** because raw counts favour areas with more routes: the same volume problem peer 1 raised (our R7).
- *Differs:* association-rule mining, not linked views; no persistence test; no user evaluation.

**MetroBUX.** A model for how a transit VA paper is structured.
- *Borrow:* requirements written as R1–R4 and traced to views; **linked views** (their R4: cross-view linkage) with overview → detail; evaluation by case studies + expert interviews, each structured by applicability, visual design, interaction, improvement.
- *Differs:* requirements came from a long expert collaboration (we use documents instead: say so); uncertainty of arrival times, not incident delays.
- *Do not adopt:* KDE/topology machinery; their own limitation is that KDE "averages" and hides differences between nearby stops.

## Gap (draft wording)

Prior transit visualization work separates recurring from unforeseen delay for buses using schedule-deviation data (Boudabbous et al.), shows count and severity side by side (Leung et al.), and uses linked multi-view designs grounded in requirements (Xiao et al.). None of them works with subway incident logs, links the recurring/one-off split to causes, or checks that what it calls "recurring" persists in data it was not built from. Our tool does all three.

## Skimmed

**Xia et al. 2024, BRPVis (IEEE CG&A 44(6)).** Bus route *planning* from taxi GPS data; not about delays. Useful only for structure: tasks T1–T5 derived from weekly meetings with 3 experts, overview → detail views, 3 case studies run by the experts. Uses pie and radar glyphs, which we avoid (R6). Its reference list points to Weng et al. 2021 (BNVA, TVCG), a stronger transit VA paper to skim.

**Rakhmangulov et al. 2025, "Spatio-Temporal Graphs in Transportation" (MDPI *Systems* 13(4):263).** A bibliometric review of optimization methods; does not discuss delay types, incidents or visualization design. **Drop.**

## Read in full: Rajendran et al. 2025, "Don't Stop Me Now" (IEEE VIS 2025 short, pp. 171–175)

- **Data:** Dutch railway disruptions (Rijden de Treinen, 2023) with a cause hierarchy (cause group → specific cause), plus planned vs actual train times.
- **Questions:** Q1 which parts of the network are most susceptible; Q2 how disruptions spread through services; Q3 how disruptions evolve and what spatio-temporal patterns appear. **Q1–Q3 were formulated from "common concerns found across literature", not from experts**, which is a published precedent for our document-derived requirements.
- **Views (coordinated):** geographic map with train glyphs (colour = disruption type, height = delay; line thickness = duration, to tell "brief versus prolonged" disruptions apart); **calendar heatmap** of disruptions per day; Marey graph of planned vs actual for one service; multi-line chart of disruption types over time (daily/monthly/yearly).
- **Design alternatives reported:** icons vs colour for cause (icons unreadable at small size → colour); several glyph layouts; node-link vs geographic map. A model for our design-choice table.
- **Evaluation:** one expert, ~1 h semi-structured interview with think-aloud, then questions mapped to Q1–Q3; design changed afterwards. A precedent for a small evaluation.
- **Limits they state:** map clutter in dense areas (they plan schematic/metro-map layouts); expert could not easily link a disruption to its cause location; animation is weak for precise comparison.
- **How we differ:** they follow *how delays propagate* along routes on single days; we ask *which station-times keep having delays across weeks* and separate that from rare big incidents, test persistence on held-out weeks, and use a station × time matrix instead of a map. Their calendar heatmap shows *when* the network was bad (day by day); our matrix shows *where and when it is repeatedly bad*.
- **Borrow:** coordinated views with cause colour shared across views; filter by cause from a chart; reporting design alternatives; think-aloud expert session.
- **Cites worth noting:** Andrienko et al. 2017, "Visual analytics of mobility and transportation: state of the art" (IEEE T-ITS 18(8)), a survey to cite in background; Barry & Card 2014, MBTA subway visualization (Boston), an example of public subway-data visualization.

## Skimmed

| Paper | Key points for us |
|---|---|
| **Aemmer, Ranjbari & MacKenzie 2022**, *Public Transport* 14:263–285 | Stochastic delay = change in schedule deviation between segments; systematic = total − stochastic. Needs GPS positions and a schedule, so it **cannot be computed from incident logs**. That is why we define "chronic" by persistence across weeks instead: a short justification for our definition. |
| **Wessel & Widener 2017**, *J. Geographical Systems* 19(1):93–107 | TTC case study (surface transit): locates random ("stochastic") delay and schedule padding by stop-to-stop segment and time. Toronto precedent for separating random from expected delay. |
| **Abolfazli 2024**, MSc thesis, Polytechnique Montréal | Montreal subway incident logs + train positions. Three severity clusters (16, 52, 273 min average total delay). Peak-hour incidents affect more trains (supports using time slot as a rough stand-in for passenger impact). **Incident logs overestimate delays under 20 min and miss some delays over 5 min**, so logs alone are imperfect (R5; relevant to our 20-min cutoff). |
| **Weng et al. 2021, BNVA**, IEEE TVCG 27(2) | Bus network improvement; requirements from four experts over a year; overview → detail at three levels; evaluated with two usage scenarios + structured expert interviews. A model for evaluation without a controlled study. |
| **Skabardonis, Varaiya & Petty, ~2003** | Recurrent vs non-recurrent congestion on freeways; motivation paragraph only. (Not downloaded; check authors/year.) |

## Reading status
- Read in full (4): Boudabbous et al. 2025; Leung et al. 2023; Xiao et al. 2024 (MetroBUX); Rajendran et al. 2025.
- Skimmed (6): Aemmer et al.; Wessel & Widener; Abolfazli thesis; Weng et al. (BNVA); Xia et al. (BRPVis); Skabardonis et al.
- Dropped (1): Rakhmangulov et al. (MDPI review).

## Verified corrections
- Wessel & Widener: *J. Geographical Systems* 19(1), 2017 (not *Transportation Research Part A*, 2018, as Boudabbous et al. give it).
- Aemmer et al.: *Public Transport* 14, 2022 (not *Transportation Research Part B*, 2019, as Boudabbous et al. give it).
- Still to find: Boudabbous et al. 2024 (ISORC), their earlier classification paper.
