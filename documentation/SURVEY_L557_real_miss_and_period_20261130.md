<!-- Doc-Kind: hand | Two measurements from the website's stored nights, Nov 30 2026, for L-557 (the error away from today), L-536 (a moon's yearly change) and L-558 (the folds after Mars): how long each served moon really takes to go around, and how far the page's worked-out moon really is from JPL's a day and two days on. Rules nothing. -->
# Survey: a moon's real period and the page's real miss, measured (L-557, L-536, L-558)

Built on orrery a842a0eff65ab88bdc8788e8ee31e4dd99d21bb3 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 0c7076451e8c307f75be278d67c2746a52f255d9 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-11-30, 23:10 Chicago.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written November 30, 2026 by a coordinating session (Anthropic's Claude
Fable 5.2), no code but the read-only script beside this file,
`documentation/check_L557_real_miss_from_nights_20261130.py`, which
reprints every figure below from the website's folder.

## What was read

The website's night stores JPL's orbit for each served moon, one a
night: `data/solar-system/raw/elements/<body>.jsonl`. Each night's
orbit gives JPL's exact position at that night's date. So the stored
nights are a record of where JPL put each moon, night after night: 125
nights for Io, the Moon, Titan and Charon (Jul 11 to Dec 1, the longest
gap 10 days), 15 for Phobos and Deimos (Nov 15 to Dec 1). JPL was not
asked anything new.

## 1. How long a moon takes to go around

"Once around" is the slope of the moon's longitude along its orbit
against time, over all the stored nights. "The fetched figure" is the
period of each night's fitted ellipse, the figure a period fetch
returns (JPL's PR).

| Moon | Once around, by JPL's positions, days | The fetched figure over the same nights, days | Does the fetched range hold it? |
|---|---|---|---|
| Io | 1.769138 | 1.771283 to 1.771488 | No: 0.125 percent long, steadily |
| Phobos | 0.318928 | 0.319123 to 0.319197 | No: 0.069 percent long |
| Deimos | 1.262439 | 1.262518 to 1.262649 | No: 0.012 percent long |
| The Moon | 27.318974 | 26.789412 to 27.599155 | Yes |
| Titan | 15.946840 | 15.946889 to 15.948352 | At its edge |
| Charon | 6.387223 | 6.386889 to 6.387432 | Yes |

- For a moon close to its planet the fetched figure is not a swing
  around the real period: it sits to one side of it, night after night.
  A year of weekly samples of it (L-536's rule) cannot show that, since
  it compares the fetched figure with itself.
- The cause is not sourced here. This session's reasoning, not read
  from a source: the planet's flattening, which the fitted ellipse
  leaves out. It fits the size of each gap (largest closest in).
- Jupiter's four inner moons have no stored nights yet. The build's
  fetched figures (Metis 0.298938, Adrastea 0.302396 days) stand beside
  JPL's own table of mean elements, https://ssd.jpl.nasa.gov/sats/elem/sep.html
  (Metis 0.294779, Adrastea 0.298260 days, as a web tool read it Nov 30;
  not re-read), and NASA's page for Metis ("0.295 Earth days"). NOT
  MEASURED here; about 1.4 percent, if those hold.

## 2. How far the page's moon really is from JPL's

Each night's orbit carried forward as the page does, compared with the
next nights' JPL positions. "The page counts" is tonight's served drift
rate times the distance (the coverage index at 0c707645), the figure
the box's digits and the panel's line E are worked out from.

| Moon | Real miss in position, 1 day on (worst), km | 2 days on, km | Real miss in the distance from the planet, 1 day on (worst), km | The page counts, km a day |
|---|---|---|---|---|
| Io | 2,151 (2,252) | 3,351 | 509 (567) | 196 |
| Phobos | 130 (159) | 277 | 1 (2) | 21 |
| Deimos | 15 (25) | 31 | 1 (4) | 1 |
| The Moon | 88 (119) | 352 | 53 (117) | 218 |
| Titan | 7 (12) | 28 | 7 (12) | 12 |
| Charon | 0 (0) | 0 | 0 (0) | 0 |

- Io's real miss a day on is about eleven times what the page counts,
  and Phobos's about six times. The builder measures the drift over the
  first eighth of an orbit (`measure_trust`), where the gap has barely
  begun to grow.
- Io's printed number, its distance from Jupiter, is about 500 km off
  a day after its orbit. The rows stored Nov 30 let it print to the
  nearest 10 km, then 100 km.
- The Moon, Titan and Charon are counted fairly or generously.
- L-557's own note of Nov 27 said of the moons: "Carried by
  multiplication, not measured." This is that measurement, for the six
  moons with stored nights. Jupiter's seven new moons: NOT MEASURED.

## What this bears on

- L-536 (a moon's yearly change): its brief of Nov 30 would print "1.771
  days ... given to the thousandth of a day" for Io, which goes around
  in 1.769138 days.
- L-558's website session: Io's and the inner moons' figure counts, and
  the panel's line E ("about [N] km an hour"), rest on the page's count.
- L-567 (several element sets a day) and L-557 (the error away from
  today): the discovery table they ask for starts here.
- Still open from this session's review of 17:09: the thesis says, on
  its printed page 76, that jup365, which Horizons serves, was fitted
  without tidal dissipation, "leading to much larger differences" than
  the 10 to 15 km of its Fig. 3.4. The Io and Ganymede row rests on
  that figure.
