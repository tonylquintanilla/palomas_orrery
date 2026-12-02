<!-- Doc-Kind: hand | Review, asked by Tony Dec 1 2026 14:59, of the orrery build's Part 1 (the time once around, L-536) and of the designer's comments on it: the Moon's figure is steady but short, measured from the build's own stored JPL positions; the digit test; the "for later" items. For the build session and the designer. No code. -->
# Review: Part 1's once-around periods (L-536), December 1, 2026

Built on orrery 664d2cb92d5eb7bbe420a60f65dbcba52a2e75e3 at
https://github.com/tonylquintanilla/palomas_orrery (branch main), with
the build's uncommitted work in Tony's folder. Read from his folder:
`documentation/worksheets/once_around_answers_L536.json` (JPL's
positions, recorded 2026-12-01 20:18 UTC) and
`documentation/worksheets/measure_L536_sun_bodies_once_around_20261201.md`.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written December 1, 2026 by a coordinating session (Anthropic's Claude
Fable 5.2), no code. Every figure below was worked out this session
from the stored positions named above.

## 1. The Moon's figure is steady and still short

The build prints 27.3212 days for the Moon. From the build's own 641
stored positions of the Moon (Earth-centred, ICRF):

| How the angle is taken | Whole span, days | First half, second half |
|---|---|---|
| Added up from one position to the next (the orbit's own turning plane) | 27.321155 | 27.321141, 27.321272 |
| Longitude in the plane across the orbit's MEAN axis over the span | 27.321248 | 27.321251, 27.321385 |
| Longitude along the ecliptic, the plane the Moon's orbit turns about | 27.321584 | 27.321568, 27.321700 |
| The same, with the main monthly and yearly wobbles fitted out | 27.321659 | |

- The second row comes within 0.0001 of the build's 27.3212 and of its
  halves (27.3212 and 27.3214, as the designer lists them). The build's
  own plane was not read; this is the nearest of the three.
- The sidereal month in the references is 27.3217 days (27.321661 from
  memory, NOT SOURCED here; the build sources it). The last row lands
  on it. The build's figure is about 0.0004 days short.
- WHY, measured: over the span (2,159.65 days) the Moon's orbit axis
  strays up to 4.71 degrees from its mean. The orbit's plane turns; a
  longitude taken in a plane that is not the one it turns about counts
  a little too fast. This session's review of the brief asked for "the
  orbit's own plane"; that line was wrong for a plane that turns.
- THE HALVES CANNOT SEE IT. Both halves share the bias, so they agree
  with the whole. The halves test measures steadiness, not truth.
- THE OTHER FIVE CONTROL MOONS ARE NOT TOUCHED: every row above gives
  the same figure for Io (1.769138), Phobos (0.318910), Deimos
  (1.262442), Titan (15.945495) and Charon (6.387222). Their axes stray
  0.10 degree or less. Jupiter's eight were not re-measured here (their
  positions are not in the stored file).

WHAT TO DO: take a body's longitude in the plane its orbit turns about.
For the Moon that is the ecliptic. Report, for every body, how far its
orbit's axis strays over the span; where that is more than about half a
degree, name the plane used and why. JPL's table of mean elements gives
each moon's reference plane (https://ssd.jpl.nasa.gov/sats/elem/sep.html,
read through a web tool Nov 30, to be re-read). Check the Moon against
a sidereal month the build sources itself, and plant the fault: a
tilted, turning orbit measured in the wrong plane.

## 2. The digit test

The designer's fix is right in direction. Two changes:
- Use the project's own rule for earning figures from an error (the
  Report test, provenance-discipline), with the error taken as the
  largest difference among the whole span and both halves. A test that
  compares rounded figures passes two halves nearly a whole unit apart
  and fails two a hair apart across a rounding edge.
- Work on the unrounded values, never on figures already rounded.
For the seven moons the designer lists, both tests give the same result.

## 3. Two views, two figures

The Moon printed 27.3212 in one view and 27.321 in another. A stricter
test hides that; it does not remove the two code paths. One function
formats a period.

## 4. "For later, not now"

- "JPL" UNEXPLAINED IN SENTENCE P. Every box sentence says "JPL" bare
  (5, 6, 8, Q). The fix is one explanation on the page, checked to
  exist, not a change to P. It belongs in the website session's brief.
- "CENTER OF MASS" FOR CHARON. Belongs to Pluto's fold, with L-150
  (trusting a near-equal pair).
- BODIES AROUND THE SUN. The lean "keep the old figure for everything"
  holds for comets and should not be taken for planets. By the build's
  own sheet:
  - Jupiter: fitted 4334.8453 days, once around 4332.7443 (halves
    4333.085, 4332.5554). That is 11.868 against 11.862 years. The
    website prints "11.87 years" today (`data/objects_config.json`,
    read Nov 30); once around rounds to 11.86.
  - Saturn: fitted 10751.31, once around 10757.74, halves 10748.22 and
    10751.742. The whole lies outside both halves, over 8 trips: the
    measure is not firm there. Uranus has 2 trips; Neptune none.
  - Comets (Churyumov -23.5%, Howell -16.8%, Halley's halves 30218.82
    and 26085.846): their orbits change from one trip to the next, so
    there is no one time once around. Today's fitted figure is the
    honest one.
  So: comets keep the fitted figure; the planets are the moons' case
  again, and the far ones need a published figure, since JPL's span
  holds too few trips. A ledger item, with the sheet named, so it is
  not lost; Tony's ruling when he takes it up.
