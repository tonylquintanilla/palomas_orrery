<!-- Doc-Kind: hand | The Code session's report of Part 2 (the page's code) of Jupiter's website half, L-558 with L-557, L-567, L-566, L-565 and L-515's leftover 3, for the coordinating session and Tony. Stops before the push sequence. -->
# Report: Jupiter's website half, Part 2, the page's code (L-558)

Built on orrery 5e98e13faa7f2e7bedb4cf8d4ddae7235ee4875f at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 4483992a3404d1fb05327767e79004257d95d6b6 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-02 and equal to Tony's folders; the
website folder held Part 1's eleven files, uncommitted, and nothing
else. Brief: `documentation/COORD_L558_jupiter_website_build_brief_20261202.md`.
Claude Code session, Claude Opus 5.5. Nothing pushed; the push sequence
is next.

## What was built, item by item

1. ONE RULE FOR WHICH ORBIT. `render_orbits.nearest_orbit` (the
   assembler): the served orbit nearest the minute, from the list where
   one is served, else tonight's, and whether the minute is past the
   list's end by more than half its spacing. Every live placer goes
   through it: `assemble.py` (ring and marker of a body around the
   Sun), the room's driver for each moon and its parent
   (`build_child_traces`, `build_point_child_traces`), and the boxes'
   source, size and shape (`_served`, `child_bodies`). The Earth room's
   driver lines the brief named (`interactive.html` 3252, 3271 to 3279)
   are in `EARTH_DRIVER`, marked OBSOLETE and run by no room; untouched.
   A body with no served miss prints no distance and the room is told
   why. Past the night's check (two days after one orbit, or past a
   list's end) the box says so with the span sentence and prints no
   second figure.
2. THE BOX. `distanceLine` rounds to the served miss in distance; Q's
   second figure where the miss in position is larger than the place
   the distance is rounded to, two figures ("about 3,300"). Sentence 6
   replaces WORDS_DRIFT and its allowed line.
3. E2, and its variant for a body given several orbits a day, in the
   i panel (the box's `detail`), only where the second figure shows.
4. THE PERIOD. `periodLine` prints the served sentence P where the
   orrery measured the time once around; the Mars and Jupiter allowed
   lines retired (Titan and Charon serve no period).
5. CALLISTO out of CHECKED_NAMES and RULE_CHECKED.
6. THE PANEL'S CITATIONS. Each moon's accuracy citation under "JPL's
   published accuracy" (the Moon, Phobos, Deimos, Charon), each address
   a link; Morgado's line for Io, Europa and Ganymede, the paper and its
   address under it. "JPL" explained once, at the panel's opening,
   directly under its heading "The Solar System" (the place found: the
   panel is where a visitor first meets the word in prose).
7. RIDING ALONG. L-565: the fold arrows 18 px (13 before), one size for
   group, body and pictures; `?arrows=b` shows 22 px, for Tony's pick on
   his phone. L-515's leftover 3: the shared link carries `centre=<slug>`
   while the view is centred on a body, and opens centred there.
8. CHECKS moved in the same sitting (L-545): the Solar System figures
   check (the moon box's worked cases rebuilt on the miss; eight new
   planted faults, each caught), Typed facts, Scene address, the drawer
   walk.
9. THE OBJECTS MIRROR copies the export's `check` block; written for
   Io, Europa and Ganymede, both mirrors then pass.
10. SKILLS: gallery-cache-builder 1.26, gallery-assembler 1.7,
    interactive-exhibit 1.48, orrery-coding-conventions 1.17, each
    within its cap (old version entries moved to SKILL_HISTORIES.md);
    `skills_index.py` run, manifest written, check clean. Tony
    reinstalls; the next session compares.

## Measured on a real cache, in a throwaway copy

The builder was run against JPL in a copy of the website folder (never
Tony's served cache): 78 bodies measured, 403 questions, the swap clean.
The same four moons given several orbits a day as Part 1's table: Metis
and Adrastea 13 orbits every 6 hours, Amalthea and Thebe 7 every 12.
On that cache the Solar System figures check passed (64 bodies on
orbits, 14 moons, 26 paths, 8 points held to the rule), the drawer walk
passed 385 checks and the clock walk 13 and 10.

THE FOLD (owed by Part 1): Jupiter's fold lists, by where each begins or
comes nearest: Inner Radiation Belt, Halo Ring, Main Ring, Metis,
Amalthea Gossamer Ring, Thebe Gossamer Ring, Adrastea, Amalthea, Middle
Radiation Belt, Thebe, Outer Radiation Belt, Io, Europa, Ganymede,
Callisto. Centre on Jupiter frames Callisto's whole orbit (0.0152 au).

WHAT EACH MOON'S BOX PRINTS (miss in distance / in position, km):
- Io (516 / 3,254): 0.422 million km; "within about 3,300 km"; sentence
  6; E2 in the panel; Morgado.
- Europa (453 / 1,722): 0.671 million km; "about 1,700 km"; sentence 6;
  E2; Morgado.
- Ganymede (55 / 60): 1.070 million km; sentence 8 with its last
  clause; Morgado. No second figure.
- Callisto (128 / 128): 1.883 million km; sentence 5.
- Metis (1,689 / 4,255) and Adrastea (1,662 / 4,117): 0.13 million km,
  sentence 6, NO second figure and NO E2. Their miss in distance rounds
  the distance to 10,000 km, coarser than their slip, so Q's rule shows
  one number. The approved variant of E2, "Shown for Metis", does not
  print for Metis on these figures. RULED, Dec 2, 18:09 (Tony, "Yes"):
  Metis and Adrastea go out as built, one number by the approved rule.
- Amalthea (1,269 / 4,173): 0.182 million km; "about 4,200 km"; E2's
  variant (7 descriptions, every 12 hours).
- Thebe (880 / 1,952): 0.222 million km; "about 2,000 km"; E2's variant.
- The Moon (114 / 267): 0.3801 million km; "about 270 km"; sentence 6;
  E2. Phobos (2 / 307): 0.00938 million km by its row; "about 310 km";
  E2. Deimos (3 / 14): "about 14 km"; E2. Titan: sentence 8, no clause.
  Charon: by its row, no sentence.

## Choices made in building, said here

- Europa's and Ganymede's Morgado line says "The check covers two
  nights only", the approved Io line's "one night only" counted.
- The second figure and E2's N print to two figures ("about 3,300" for
  3,254 km), the shape of the approved examples.
- Past the night's check the box reuses the approved span sentence
  ("outside that orbit's best-accuracy window of 2.0 days either side";
  for a list, "3 hours"), dated from the orbit it is drawn from. No new
  words were written for it.
- A body around the Sun whose miss would earn the second figure prints
  none: Q's words are for a moon. Seven do on the copy's cache, named by
  the figures check each run: Earth (about 490 km), Saturn (about 100),
  Psyche (12), Ceres (4), Mars, Vesta and Steins (2 each).
- Found and fixed in the copy's run: E2 for the Moon read "where Moon
  is" and opened a sentence "the Moon's"; now "the Moon", "The Moon's",
  pinned by a worked case.

## Not verified by this session, by name

- Tony's folder's own served cache: it predates the miss, so on it every
  body on an orbit prints no distance, by the rule, until the push
  sequence's step 3 rebuilds it. The figures check holds that state.
- The tap near Jupiter (the brief's push sequence, step 3).
- Nothing was looked at on a phone (Mode 5): Jupiter's fold, a fast
  moon's box, the arrows' two sizes.
- The xvfb GUI pre-test does not run on Windows; the page itself ran
  under the walks.

Report written December 2, 2026 with Anthropic's Claude Opus 5.5.
