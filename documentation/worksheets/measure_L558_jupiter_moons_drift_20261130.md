<!-- Doc-Kind: hand | L-558 (the folds after Mars) Part 1's measurements for Jupiter's eight moons, Nov 30 2026: JPL's lookup names, periods around Jupiter's centre with their yearly swing, the ephemeris Horizons serves, and the website builder's own drift measure at five element dates, with Io as the control. Read-only; nothing written in either repository. -->
# L-558 Part 1: Jupiter's eight moons, measured (Nov 30, 2026)

Built on orrery 2ff71b863d575daa7641cebb4cf5110a4c9fc4f5 at
https://github.com/tonylquintanilla/palomas_orrery and website
52311532cfdbbe34f5850218ddb6d587f6c127e7 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (both
branch main, read 2026-11-30 evening, Chicago; working copies equal).
Measured by a Claude Code session with Anthropic's Claude Opus 5.5, by
the brief `documentation/COORD_L558_orrery_jupiter_moons_brief_20261130.md`.

## How each column was got

- NAME: `horizons_check.lookup_url(id, 'mb')`, `live_fetch`,
  `parse_lookup`, `keep`. Each id kept exactly one match, type "natural
  satellite".
- PERIOD: `orbital_period.query_period_pair(id, 'majorbody',
  '2026-11-30', '@599')`, the call `build_period_record` makes for a moon
  at its own centre (the planet, not the barycentre: L-150). Asked
  directly, not through `period_fetch.py`, which fetches only keyed
  entries and writes the orbit cache; none of the eight is keyed yet.
  Swing = the period a Julian year later minus the period on Nov 30.
- SOURCE: Horizons' vectors answer around '500@599', its line "Target
  body name: ... {source: ...}".
- DRIFT: the website builder's own `fetch_elements`,
  `build_osculating_block` and `measure_trust`
  (`tools/gallery_cache_builder.py`), imported and called with
  HORIZONS_CACHE False; nothing written. Element dates JD 2461370.5 to
  2461374.5 (Nov 26 to Nov 30, 00:00), one day apart, Nov 30 being the
  coverage index's own element date at 52311532.
- TRUSTED SPAN: the builder's window, capped at one-eighth of the period
  for a moon (`_TRUST_CAP_DIVISOR['moon'] = 8`). Every moon on every
  date sat on that cap: its drift alone would allow longer.

## Io, the control

Served at 52311532 (Nov 30 element date): 0.026344031923701803 deg/day,
window 0.22141992317853465 days. Measured here at the same date:
0.026344031923701803 and 0.22141992317853465, equal to every digit.
The brief's 0.0262 (Nov 29's index) is this run's Nov 29 date,
0.02617.

## The eight, nearest first

| Moon (id) | JPL's name | Period @599, days | Swing in a year, days | Source | Drift, deg/day, five dates (low to high) | Trusted span, days (hours) |
|---|---|---|---|---|---|---|
| Metis (516) | Metis | 0.298938 | -0.0000013 | jup365_merged | 1.7235 to 1.7410 | 0.0374 (0.9) |
| Adrastea (515) | Adrastea | 0.302396 | -0.00000009 | jup365_merged | 1.6804 to 1.6899 | 0.0378 (0.9) |
| Amalthea (505) | Amalthea | 0.501642 | -0.000014 | jup365_merged | 0.5086 to 0.5131 | 0.0627 (1.5) |
| Thebe (514) | Thebe | 0.677716 | -0.000038 | jup365_merged | 0.2237 to 0.2775 | 0.0847 (2.0) |
| Io (501) | Io | 1.771359 | -0.000040 | jup365_merged | 0.0252 to 0.0263 | 0.2214 (5.3) |
| Europa (502) | Europa | 3.552973 | +0.00045 | jup365_merged | 0.0036 to 0.0134 | 0.4441 (10.7) |
| Ganymede (503) | Ganymede | 7.156563 | +0.0032 | jup365_merged | 0.0016 to 0.0064 | 0.8946 (21.5) |
| Callisto (504) | Callisto | 16.698139 | -0.016 | jup365_merged | 0.0005 to 0.0042 | 2.0873 (50.1) |

Per date (deg/day, Nov 26, 27, 28, 29, 30):
- Metis 1.7267, 1.7365, 1.7398, 1.7235, 1.7410
- Adrastea 1.6865, 1.6816, 1.6899, 1.6883, 1.6804
- Amalthea 0.5131, 0.5119, 0.5086, 0.5117, 0.5122
- Thebe 0.2719, 0.2237, 0.2775, 0.2251, 0.2757
- Io 0.02565, 0.02521, 0.02544, 0.02617, 0.02634
- Europa 0.00437, 0.00805, 0.01343, 0.00692, 0.00358
- Ganymede 0.00155, 0.00357, 0.00626, 0.00608, 0.00639
- Callisto 0.00290, 0.00380, 0.00046, 0.00422, 0.00200

## What the drift does to a box, beside Phobos

The page's count (`gallery/solar_system_figures.js`, distanceLine and
earnedCount, ported line for line), the distance from Jupiter taken as
the orbit's a, on the fallback (no source yet), at the worst of the five
rates; hours after the element date (00:00 UTC):
- Phobos (served 0.0817): four figures, three from 4:20.
- Metis: four, three from 1:00, TWO from 9:50 (drift 1,958 km at 12 h).
- Adrastea: four, three from 1:00, TWO from 10:00 (1,915 km at 12 h).
- Amalthea: four, three from 3:30 (815 km at 12 h).
- Thebe: four, three from 5:20 (539 km at 12 h).
- Io, Europa, Ganymede, Callisto: four all day (drift 60 to 97 km at
  12 h, 120 to 194 at 24 h).
For Part 2: at the worst of the five rates the drift of Io, Europa and
Ganymede passes their class evidence's 15 km within about 2 to 3 hours,
and Callisto's passes its 40 km in about 7; at the best rates later
(Io still about 2 hours, Europa about 8, Ganymede about 12, Callisto
past two days). Past that the drift,
not the evidence, sets their figures.

## Ephemeris named

Horizons serves all eight from jup365_merged. The thesis's figures are
about jup380 and Denk et al.'s about IMCCE's NOE-5-2023; neither is the
ephemeris served.

Measured November 30, 2026 with Anthropic's Claude Opus 5.5.
