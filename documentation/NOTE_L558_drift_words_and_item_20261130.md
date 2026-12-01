<!-- Doc-Kind: hand | Rulings of Nov 30, 17:54 to 18:19, after the Jupiter fold's design talk (L-558): the inner four keyed with one element set a night, the panel's drift line E approved, and a new ledger item (several element sets a day) for the orrery session to fold into the ledger at its close. -->
# Note: the inner moons' drift, its words, and a new item (L-558), Nov 30

Built on orrery 2ff71b863d575daa7641cebb4cf5110a4c9fc4f5 at
https://github.com/tonylquintanilla/palomas_orrery and website
52311532cfdbbe34f5850218ddb6d587f6c127e7 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (both
branch main, read live 2026-11-30, about 17:55 Chicago).

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by the design talk's session (Claude Opus 5.5, talk-only) as a
new file, so that it writes nothing another session is writing. FOR
THE ORRERY SESSION OF L-558 (session 1 of 2) AT ITS CLOSE: put the
ruling below into L-558 as a note, open the new item with the next free
L-handle, and name this file in both. Then this note is history.

## What it answers

The orrery session's Part 1 report (relayed by Tony, 17:54; its sheet
`documentation/worksheets/measure_L558_jupiter_moons_drift_20261130.md`):
Horizons serves all eight from "jup365_merged"; the inner four drift
1.68 to 1.74 (Metis, Adrastea), 0.51 (Amalthea), 0.22 to 0.28 (Thebe)
degrees a day over five dates; Metis and Adrastea print two figures
from about 10 hours after each night's element date. Its question:
"Should Part 2 key all four inner moons, knowing Metis and Adrastea
will show only two figures for most of each day?"

## The rulings, in Tony's words (Chicago)

- The design session recommended keying all four: the marker's error
  is far too small to see in a view out to Callisto, the box already
  says when drift costs figures (sentence 6), and the inner four carry
  the ring story of the NASA sentences picked.
- 18:00: "What about a fetching at least one point per orbit or maybe
  two points per orbit instead of one per day?" and "Maybe the apsodal
  points". Answered: evenly spaced in time rather than at the apsides
  (these orbits are nearly circular, so the apsides are poorly
  defined); estimated from the measured rates, four sets an orbit keep
  every inner moon under Denk's 200 km and exactly fill the builder's
  trusted span (one-eighth of a period either side).
- 18:06: "Here's an issue: our nightly fetch is already irregular
  subject to GitHub. How would four fetches actually work?" Answered:
  one run fetches all the sets at once, dated ahead of it, by one
  Horizons request per moon with a step size; a late night is covered
  by serving 48 hours ahead; past the last set the box coarsens as it
  does today.
- 18:09: "Another issue: which objects get this method? Should we
  decide for all fast objects based on drift how many points to fetch?
  Say limit drift to 150 km? But what does that signify in terms of
  error? A percentage?" Answered: a fixed km limit means a different
  relative precision at each distance; the yardstick the project
  already has is each body's own evidence (fetch often enough that the
  drift stays below the evidence's error), with a ceiling on sets a
  day, since some bodies (Earth's Moon, known to about a metre) can
  never get there; and the braid says discover first.
- **RULED, 18:16: "Okay leave as is but explain the known drift. It's
  our honesty policy. We can create a ledger item too. If we ever do a
  date picker this will come up again."** Read by the design session
  as: Part 2 keys all four inner moons, with one element set a night
  as today; the page explains the drift; the several-sets idea becomes
  its own item.
- **RULED, 18:19: "Approved as drafted"**, the panel line E below.

## The panel line E (L-566's slice, with lines A to D)

For a moon whose drift costs it figures (the four inner moons; Phobos
and Deimos by the same rule):

  E. "This page works out [Metis]'s position from one orbit JPL gives
     each night. Close to [Jupiter], that orbit slips from JPL's own
     positions by about [N] km an hour, so the distance loses figures
     as the day goes on."

- [N] is never typed: the page works it out from the night's served
  drift (`error_rate_deg_per_day`) and the moon's distance, so it has a
  source and stays true when the rate moves. Its rounding is the
  website session's to show Tony.
- The cause (most likely Jupiter's flattening, by the design session's
  reasoning) is left off: no source has been read for it.
- Sentence 6 in the box is unchanged.

## The new ledger item, as drafted (the handle is the next free one)

Title: Several element sets a day for bodies whose drift outruns their
evidence (gallery + orrery; from L-558, Jupiter's inner moons).

- Today the night serves each body one set of orbital elements, and the
  page works out every minute of the day from it. Close moons drift off
  it fast: Metis about 160 km an hour (L-558's measure of Nov 30).
- The idea (Tony, Nov 30, 18:00): serve several sets a day, evenly
  spaced in time, all fetched by the one nightly run, dated ahead of
  it (48 hours, so a late or missed night is covered); the page uses
  the set nearest the minute shown.
- The yardstick (the talk of 18:09): fetch often enough that the drift
  stays below the body's own evidence, so the source sets the figures;
  with a ceiling on sets a day, where the drift still sets them and
  the box says so.
- Discovery first (the braid): one table of every served body's
  measured drift against its evidence, with the sets a day each would
  need. The rule and the ceiling are ruled from that table.
- It touches the night's builder and the page's working-out: map every
  place that prints a position first (Check All Parallel Pipelines).
- It will come up again with the date picker (Tony, 18:16), L-556 (a
  date to choose in the rooms).
**Gap:** the discovery table, then a design talk; not before Jupiter's
fold is done.
**Ref:** L-558 (the folds after Mars); L-556 (a date to choose in the
rooms); L-564 (the ruled sources not yet stored); this note.

Note written November 30, 2026 with Anthropic's Claude Opus 5.5.
