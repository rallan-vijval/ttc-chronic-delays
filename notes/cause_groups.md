# Cause groups for TTC subway delay codes

Source: TTC subway delay code list from Toronto Open Data (140 codes; "PUT0" corrected to "PUTO"). Matches 99.1% of delay events (>0 min) in the Jan 2025–Aug 2026 data; unmatched codes (SUL 116, MUFL 12, MUBIO 9, TFPD 1, STAE 1) go to "Other / unlisted".

Grouping is our own, built on Steve Munro's code classes and the TTC code prefixes (E = equipment, M = miscellaneous, P = plant, S = security, T = transportation). Two groups are split out because they need different fixes: **Person at track level** (platform-edge measures) and **Medical**.

## Summary (all subway stations, delays > 0 min, Jan 2025–Aug 2026)

| Group | Events | % events | % minutes | Avg min | % of events ≥ 20 min |
|---|---|---|---|---|---|
| Passenger behaviour & security | 5,471 | 34.6 | 28.0 | 6.3 | 3.7 |
| Operations & staff | 2,304 | 14.6 | 10.1 | 5.4 | 1.6 |
| Medical | 1,875 | 11.9 | 12.4 | 8.1 | 5.1 |
| Signals & communications | 1,824 | 11.5 | 10.1 | 6.8 | 3.9 |
| Train equipment | 1,533 | 9.7 | 8.7 | 6.9 | 2.7 |
| Track, power & structures | 1,282 | 8.1 | 11.2 | 10.7 | 7.2 |
| Person at track level | 565 | 3.6 | 7.4 | 16.0 | 20.9 |
| Other / unlisted | 501 | 3.2 | 2.3 | 5.5 | 2.6 |
| Weather & fire | 451 | 2.9 | 9.8 | 26.5 | 19.3 |

**Observation:** causes split along the same line as the project. Passenger behaviour is frequent with short delays; *person at track level* and *weather & fire* are rare but about one in five of their events is a 20+ minute incident.

## Code → group

| Group | Codes |
|---|---|
| Medical | MUI, MUIE, MUIR, MUIRS, MUIS, PUMEL, PUMST |
| Operations & staff | MUATC, MUCL, MUCP, MUCSA, MUCU, MUEC, MUESA, MULD, MUNCA, MUNOA, MUSC, MUTD, MUTO, MUWR, TUATC, TUCC, TUDOE, TUKEY, TUML, TUMVS, TUNCA, TUNIP, TUNOA, TUO, TUOPO, TUOS, TUS, TUSC, TUSET, TUST, TUSUP, TUUR |
| Other / unlisted | MUGD, MUO |
| Passenger behaviour & security | MUD, MUPAA, MUSAN, SUAE, SUAP, SUBT, SUCOL, SUDP, SUEAS, SUG, SUO, SUPOL, SUROB, SUSA, SUSP |
| Person at track level | MUPR1, SUUT |
| Signals & communications | PUATC, PUCBI, PUCSC, PUCSS, PUDCS, PUOPO, PUSAC, PUSBE, PUSCA, PUSCR, PUSEA, PUSI, PUSIO, PUSIS, PUSLC, PUSNT, PUSO, PUSRA, PUSSW, PUSTC, PUSTS, PUSWZ, PUSZC, PUTSC, PUTTC |
| Track, power & structures | MUDD, MUODC, MUPF, PUEME, PUEO, PUEWZ, PUMO, PUSTP, PUTO, PUTCD, PUTD, PUTDN, PUTIJ, PUTNT, PUTOE, PUTR, PUTS, PUTSM, PUTTP, PUTWZ |
| Train equipment | EUAC, EUAL, EUATC, EUBK, EUBO, EUCA, EUCC, EUCD, EUCH, EUCO, EUDO, EUECD, EUHV, EULT, EULV, EUME, EUNEA, EUNT, EUO, EUOE, EUOPO, EUPI, EUSC, EUTL, EUTM, EUTR, EUTRD, EUVA, EUVE, EUYRD |
| Weather & fire | MUFM, MUFS, MUPLA, MUPLB, MUPLC, MUWEA, PUTIS |
