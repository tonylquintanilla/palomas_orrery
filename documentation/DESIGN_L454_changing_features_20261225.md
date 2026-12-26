<!-- Doc-Kind: hand | The standard for drawing features that change or have no sharp edge: six kinds and the comets, Tony's rulings of Dec 25, 2026 in his words, and the list of every such feature the orrery draws, with its kind. For BepiColombo's build and the second pass. Zero code. -->
# Design record: how a changing feature is drawn (L-454)

Built on orrery 9b05261fd64084b87c0cdae2551d84e36aca3751 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 641d75109d1d0a653f5484605e861d0b9f20fcf6 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 25, 2026.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: DESIGN SESSION (zero code), Claude Opus 5.6, coordinating. Ledger:
L-454 (a drawn device for edges that move).

## 1. Tony's words, Dec 25, 2026

- 15:15: "Why don't we identify the different kinds of variable features
  we will draw with standards on how to draw them so we can do the second
  pass through the planets better?"
- 16:03, to the six kinds as put to him: "Approved as recommended."
- 16:04: "There was another possible variable: magnetosphere varies with
  the solar wind or coronal mass ejections."
- 16:08, to the storm rule: "Storm--yes, details tbd". And: "Would the
  hill sphere be a candidate for a range like the Alfven surface?"
- 16:10: "Dashed circles and words as recommended." And: "Earth list
  stays open until the second pass." (L-413 (Earth's list))
- 17:08, to comets being put under kind 6: "Comets are different in that
  their size and direction changes over time and conforms to sources not
  rules."

## 2. The six kinds, and the comets

A comet goes to 7. For the rest, ask in this order; the first "yes" is the
kind.

1. IT THINS OUT, WITH NO EDGE. Dots that fade away, following a measured
   fall-off where one exists. (Ruled Oct 17, L-410.)
2. IT HAS AN EDGE NOBODY CAN PLACE. A cloud of dots across the source's
   range. (Ruled Oct 22, replacing Oct 17's "never a fade".)
3. ITS EDGE MOVES UNPREDICTABLY. One sharp surface at a typical size, and
   dashed marks at the two ends of the range, on their own row, in the
   surface's color. (Ruled Oct 21 and 22.)
   STORMS (ruled Dec 25, details to come): the box gives one real, dated
   case, since a storm can pass the inner mark. A coronal mass ejection is
   named as the cause only where a source says so for that storm.
4. IT CHANGES ON A SCHEDULE WE CAN WORK OUT. In a dated scene, such as an
   encounter, it is drawn for that date. Elsewhere it has one fixed size,
   said in its box. Where the largest is about 20 percent or more over the
   smallest, one dashed circle marks the other end, on its own row. Below
   that, words only. (New, Dec 25.)
5. WE KNOW HOW IT MOVES, BUT NOT WHERE IT IS NOW. The whole sweep is
   drawn. (The dipole cone.)
6. IT CHANGES, AND NOBODY HAS MEASURED BY HOW MUCH ON A GIVEN DAY. One
   sourced size, and words that say it changes. Never an invented size for
   a date. (New, Dec 25.)

7. COMETS, EACH BY ITS OWN SOURCES. A comet's size and direction change
   over time, and what is drawn follows what was observed of that comet, not
   one rule for all. (New, Dec 25, 17:08.) What to draw on a date between
   two observations is NOT RULED; it is for the comets' turn.

For all seven: the box says in plain words what changes, what causes it and
what the drawing shows. One feature can be two kinds.

A FIXED HILL SPHERE is drawn at its smallest size, sharp. Its dashed circle
is at its largest, for Mercury, Mars, Pluto and Eris only.

| Body | Eccentricity (orbital_elements.py) | Largest over smallest |
|---|---|---|
| Eris | 0.4410 | 2.58 |
| Pluto | 0.2488 | 1.66 |
| Mercury | 0.2056 | 1.52 |
| Mars | 0.0934 | 1.21 |
| the Moon | 0.0549 | 1.12 |
| Saturn | 0.0539 | 1.11 |
| Jupiter | 0.0484 | 1.10 |
| Uranus | 0.0473 | 1.10 |
| Earth | 0.0167 | 1.03 |
| Neptune | 0.0086 | 1.02 |
| Venus | 0.0068 | 1.01 |

Worked out as (1 + e) / (1 - e).

## 3. Every feature the orrery draws that is one of these kinds

From shell_configs.py, the *_visualization_shells.py files and
constants_new.py. The kind is this session's proposal from what the code
and its words say; it is confirmed from sources at each body's turn, and
nothing here is researched ahead of it (The Braid).

| Body | Feature | Kind | Drawn so today? |
|---|---|---|---|
| Sun | corona; outer Oort cloud | 1 | yes |
| Sun | zodiacal dust | 1 | dots, stopping at a declared distance |
| Sun | Hills cloud's inner edge | 2 | yes |
| Sun | streamer belt's cusp, 2 to 4 solar radii | 2 or 3 | no: drawn at 4 |
| Sun | Alfven surface | 3 | yes, with its two circles |
| Sun | termination shock, 80 to 100 AU | 3 | no marks; range in words |
| Sun | heliopause | 3 | no marks |
| Mercury | sodium tail's direction | 4 | yes, away from the Sun |
| Mercury | sodium tail's length | 6 | always 1,400 radii |
| Mercury | exosphere | 1 | no: one sphere |
| Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune | magnetopause and bow shock | 3 | one typical surface each, no marks |
| the same eight | magnetotail's length | 3 or 6 | one length |
| Mercury, Earth, Jupiter, Saturn, Uranus, Neptune | magnetic axis | 5 | yes, the dipole cone |
| Earth | geocorona | 1 | yes |
| Earth | radiation belts | 3 or 6 | from sourced edges |
| Jupiter, Saturn, Uranus, Neptune | radiation belts | 3 or 6 | one shape each |
| Jupiter, Saturn | plasma torus (Io's, Enceladus's) | 1 or 6 | one shape each |
| Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune | upper atmosphere | 1 or 3 | no: one sphere |
| the Moon | exosphere | 1 | no: one sphere |
| Pluto, Eris | atmosphere | 6 | one sphere |
| Pluto | haze | 1 | one sphere |
| Mercury, Mars, Pluto, Eris | Hill sphere | 4, with a circle | no circle yet |
| the Moon, Venus, Earth, Jupiter, Saturn, Uranus, Neptune | Hill sphere | 4, words only | sizes not all the smallest |
| Planet 9 | Hill sphere | not placed | a body that may not exist |
| comets | coma, dust tail, ion tail | 7 | partly: see section 4 |

Not in the list: layers inside a body (their edges are judged when their
body's turn comes), rings, belts of asteroids, orbits, axes, and Earth's
low-orbit and geostationary zones.

## 4. What disagrees with the standard today

- interactive-exhibit still carries Oct 17's rule for kind 2 ("a drawn
  choice and words, never a fade"); provenance-discipline carries Oct 22's.
  The later ruling stands. Corrected when the standard goes into the
  skills.
- HILL SPHERES. Venus and Pluto match their smallest size, Eris within 1.4
  percent. Mars, Jupiter, Uranus and Neptune are near their average, Saturn
  near its largest, Mercury at none (orrery-coding-conventions' table,
  still the code's values today). Earth's is worked out at its average
  distance (EARTH_HILL_SPHERE_KM), 2 percent over its smallest. The Moon's
  was not checked. Each at its body's turn, with the check
  that skill asks for. Mercury's is L-177 (Mercury's Hill sphere size).
- COMETS, read in comet_visualization_shells.py. BY ITS OWN SOURCES today:
  each comet's greatest dust and ion tail lengths, its colors and its
  special features (3I/ATLAS's anti-tail, Wierzchos's three dust tails,
  MAPS's breakup) are in its own entry of HISTORICAL_TAIL_DATA, under one
  shared list of sources; some lengths are marked there as estimates, and
  the entries carry the retired "Verified ... via Gemini" stamp. The
  direction is worked out from the Sun's. BY ONE RULE today: the length on
  any date is the greatest length times calculate_tail_activity_factor
  (closest distance over today's distance, to the power 1.5, times a
  fade-out, no source named); the hover prints the result as "Maximum
  length"; and every coma is 50,000 to 200,000 km by the same factor. For
  the comets' turn (L-483 (a comet room)). (This session first wrote that
  comet sizes had no source at all, which was wrong.)
- The orrery's sodium tail says it varies with "solar activity". The
  research of Dec 25 found no source for that.

## 5. Where it goes

- THE SKILL: one section in provenance-discipline, in place of "How a range
  is drawn depends on WHY the source gives a range", with one line in
  interactive-exhibit and one in orrery-coding-conventions pointing to it.
  All three are at their caps, so each gives up an older entry first.
- FIRST USE: BepiColombo's encounter (L-529 (guided encounters)). The
  sodium tail is one tail that runs past the picture's edge and swings to
  stay pointed away from the Sun, its changing length in words; the Hill
  sphere changes with the date.
- LATER: Mercury's magnetosphere (BepiColombo's second build) and Earth's
  pairs (L-413) share the marks of kind 3; whichever is first sets the
  pattern.

Session written December 25, 2026 with Anthropic's Claude Opus 5.6.
