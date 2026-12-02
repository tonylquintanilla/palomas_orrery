<!-- Doc-Kind: hand | Review, asked by Tony Dec 1 2026, of COORD_L536_L558_orrery_periods_fallback_brief_20261201.md against DESIGN_L557_L536_period_miss_fallback_20261201.md and SURVEY_L557_real_miss_and_period_20261130.md: three things wrong, three missing, what holds, and a view on the three items not ruled. For the brief's author to fold in before the build runs. -->
# Review: the orrery brief for the periods and the fallback (L-536, L-558), December 1, 2026

Built on orrery 664d2cb92d5eb7bbe420a60f65dbcba52a2e75e3 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 0c7076451e8c307f75be278d67c2746a52f255d9 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-01, 11:05 Chicago. The brief and the
design record were read from Tony's folder, not yet on GitHub.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written December 1, 2026 by a coordinating session (Anthropic's Claude
Fable 5.2), no code. Each finding names the file it was read from.

## Wrong: three

1. THE CHECK WOULD FAIL A CORRECT MEASURE. Part 1 asks the build to
   reproduce the survey's six figures "each to the figures it prints".
   The survey's figures are not that firm. Measured today from the same
   stored nights, each moon's fit error and its two halves:
   - Io 1.769138, +/- 0.000007; halves 1.769138 and 1.769143.
   - Phobos 0.318928, +/- 0.000019; halves 0.318935 and 0.318948.
   - Deimos 1.262439, +/- 0.000007; halves 1.262417 and 1.262437.
   - The Moon 27.318974, +/- 0.020; halves 27.292 and 27.329.
   - Titan 15.946840, +/- 0.0039; halves 15.9437 and 15.9514.
   - Charon 6.387223, +/- 0.000003; halves 6.387226 and 6.387223.
   A build that measures over 80 orbits will give the Moon and Titan
   other last digits and be right. THE FIX: agree with the survey within
   Io 0.00002, Phobos 0.00004, Deimos 0.00005, the Moon 0.06, Titan
   0.015, Charon 0.00001 days. The planted fault is still caught: the
   fitted period is 0.0022 days off for Io and 0.0002 for Phobos.
2. SENTENCE 8 RESTS ON THE CHECK JUST RULED OUT. Part 2 gives Io,
   Europa, Ganymede and Callisto sentence 8 ("the checks we could make
   put it well within four figures"). `position_accuracy.py`, at
   CHECKED_NAMES, says those checks are L-560's: the class evidence of
   Nov 27, the same family Tony ruled does not describe jup365 (10:26,
   10:29), and of which the thesis says jup365 differs by "much
   larger". THE FIX, Tony's word needed: sentence 5 for all eight, or a
   check that describes jup365.
3. THE RULE OF 10:29, WRITTEN PLAINLY INTO THE SKILL, PUTS THE PLANETS'
   ROWS IN BREACH. "A source must describe the solution Horizons
   actually serves." The four DE430 rows in `constants_new.py` describe
   DE430; their own header says Horizons serves DE440 now and that the
   rows are "a conservative bound" because DE440 improved or matched
   DE430 (read 2026-10-01, L-398). That is sound, and it is the reverse
   of Jupiter's case: there the source describes a NEWER solution and
   says the served one is worse. THE FIX: the skill's sentence carries
   both: a source describes the served solution, or an older one the
   served one is documented to be no worse than.

## Missing: three

4. THE STORED PERIOD IS COMPUTED WITH, NOT ONLY PRINTED.
   `idealized_orbits.py` (lines 3566, 4301, 6060, 6322) and
   `orbital_param_viz.py` (line 866, "these elements' period", L-431)
   read the period record to draw an orbit and date its markers. Those
   need the fitted period, which belongs to the fitted orbit. THE FIX:
   the once-around figure is a NEW stored figure beside the fitted one,
   never in its place; MAP FIRST names every place that computes with a
   period, and each keeps the fitted one.
5. THE RULE IS CHECKED FOR JUPITER ONLY. Part 3's first run should
   list, for every accuracy row, the solution its source describes
   beside the solution Horizons names, and report any that differ. Not
   changed; reported.
6. TWO LINES OF METHOD. Take the angle from JPL's positions themselves,
   in the orbit's own plane, at a step under a quarter of an orbit; the
   survey used each night's fitted angles only because that was what
   was stored. And earn the digits from two halves of the span agreeing,
   not from the fit's error: the misfit is periodic, not random
   (Phobos's two halves both sit above its whole).

## What holds

- The measure is the survey's and is sound; Io's reproduces to the last
  figure.
- Scope: moons only, bodies around the Sun reported and not changed.
- Parts 2 and 3 otherwise match rulings 3 and the order of 10:32.

## The three items not ruled: this session's view

- Q, THE BOX'S TWO FIGURES: yes, with two changes. The second figure
  shows only when it is larger than the place the distance is rounded
  to (Io, Phobos, Deimos; not the Moon, Titan or Charon, where it adds
  nothing). The example must follow its own rule: the worse of one and
  two days is about 3,400 km for Io (survey: 3,351, worst 3,646), not
  2,300.
- E2, THE PANEL LINE: yes, with one change. It says "a day after that
  orbit" where the figure is the worse of one and two days. Proposed:
  "This page works out [Io]'s position from one orbit JPL gives each
  night, so the moon is drawn a little away from where JPL puts it: by
  up to about [N] km in the two days that orbit is used, checked each
  night against JPL. Its distance from [Jupiter] is off by less, so the
  box gives both."
- THE FOUR ROWS: go. A figure no body uses does not belong in the
  constants store, where a later session may wire it. The reading stays
  in the design records and the skill's history. If JPL moves Horizons
  to jup380, the ruling already says the thesis is read again.

## For the website session's brief, when it is written

An orbit older than two days (a missed night) is past both checks. The
page should say so and show no second figure, as it does today past a
trusted span.
