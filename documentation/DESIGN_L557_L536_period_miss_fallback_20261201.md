<!-- Doc-Kind: hand | Design record of the talk of Dec 1 2026 held by COORD_L557_real_miss_and_period_talk_brief_20261130.md: which period a visitor is given, how the page counts its own miss, what Jupiter's moons' rows may claim, and the order of the builds. Every ruling in Tony's words with its time; the drafts awaiting review. No code. -->
# Design record: the period, the page's miss, and the eight on the fallback (L-536, L-557, L-558), December 1, 2026

Built on orrery 664d2cb92d5eb7bbe420a60f65dbcba52a2e75e3 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 0c7076451e8c307f75be278d67c2746a52f255d9 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-01, about 10:55 Chicago.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: DESIGN SESSION (zero code), talk-only, Claude Opus 5.5 (the session
of Jupiter's fold, still open), by
`documentation/COORD_L557_real_miss_and_period_talk_brief_20261130.md`
(Claude Fable 5.2, a coordinating session) and its survey
`documentation/SURVEY_L557_real_miss_and_period_20261130.md`. Times are
Chicago, Dec 1 unless dated.

## What was read

- Both HEADs at the brief's start (Nov 30, 23:40): orrery a842a0ef,
  website 0c707645.
- The survey whole; its script
  `documentation/check_L557_real_miss_from_nights_20261130.py`, read and
  RERUN read-only on a copy of the website at 0c707645: every figure in
  the survey's tables reproduced. One the tables leave out: Io's miss in
  its distance from Jupiter is 509 km one day on and 81 km two days on;
  it rises and falls.
- L-557, L-536 and L-567 whole; L-558's build note of Nov 30;
  `COORD_L536_period_swing_brief_20261130.md` (this session's, now
  superseded).
- The thesis, printed pages 75 to 77, from Tony's copy
  (`papers/Fayolle_2025_TUDelft_thesis.pdf`): p. 76, "tidal dissipation
  was not modelled in the latest release version from JPL (jup365),
  leading to much larger differences with respect to the IMCCE
  ephemerides than those reported in Fig. 3.4. This has however been
  corrected in the more recent jup380 solution"; p. 75, jup380 was the
  most recent "while their latest official release remains the previous
  version (jup365)".
- JPL's table of current satellite ephemerides
  (https://ssd.jpl.nasa.gov/sats/ephem/sep.html): JUP365 for all eight
  regular moons, "used by Horizons". JPL's reference for JUP365
  (https://ssd.jpl.nasa.gov/sats/ephem/files.html, ref. 29): R. A.
  Jacobson (2021), "personal communication to Horizons/NAIF"; for
  MAR099 (ref. 7) a published paper, Brozovic, Jacobson, Park (2025).
- JPL's file listing (https://ssd.jpl.nasa.gov/ftp/eph/satellites/bsp/):
  jup365.bsp 2021-01-15 1.03G; jup380s.bsp 2021-12-07 51.6M; no plain
  jup380 file.
- JPL/NAIF's description of jup365
  (https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/satellites/jup365.cmt),
  all 1,328 lines, from Tony's download: NO statement of accuracy,
  uncertainty or residuals. Its one error figure, "Chebyshev
  interpolation error: 16.00 meters", is how closely the file's curves
  reproduce JPL's own integration, not accuracy. Its constants 501LAG to
  505LAG are all zero; read by this session (the file does not define
  them) as the tidal lags, consistent with the thesis's p. 76. Already
  in `papers/` since Nov 27 as "JUP365 Satellite Ephemeris with Jupiter
  barycenter.txt" (the same text, a blank first line and the last line
  ending aside); not saved twice.
- Gemini's worksheet of Nov 30
  (`documentation/worksheets/worksheet_gemini_untiered_L558_jupiter_moons_20261130.md`),
  restated to Tony: one lead compares against JUP365 itself, Catani et
  al. (2023, MNRAS), Thebe at one eclipse within its 96 km measurement
  error. Not pursued (ruling 3).

## 1. Which period a visitor is given

- Put to him: Io once around Jupiter in 1.769138 days by JPL's positions
  over 125 stored nights; the fetched (fitted-ellipse) period 1.771283 to
  1.771488 over the same nights, always longer, about 0.13 percent.
  Phobos 0.318928 against 0.319123 to 0.319197. The Moon, Titan and
  Charon show no such offset. Said plainly: new, not a mistake in the
  ruling of Nov 19, which was made on the Moon's case. Choices: a, the
  time once around, measured from JPL's positions; b, the fitted figure
  with words saying what it is; c, both.
- **RULED, 09:33: "As recommended"** (a). A visitor is given the time
  once around, measured from JPL's positions over many orbits, in the
  orrery and on the website alike. It supersedes, for that figure, the
  ruling of Nov 19 (today's figure with the digits its swing allows)
  and sentence G (Nov 30, 22:05). L-536's yearly-swing method is not
  built.
- **RULED, 10:43: "Approved"**, sentence P:
  "1.7691 days: how long Io takes to go once around Jupiter, measured
  from JPL's positions over 80 orbits."
  The period at the figures its measure earns, and the count of orbits,
  filled by the build; the figures above show the shape only.

## 2. How the page counts its own miss

- Put to him: the night measures the drift over the first eighth of an
  orbit and carries it as a straight line; a day on, the page counts Io
  196 km against a real 2,151, Phobos 21 against 130, the Moon 218
  against 88.
- **RULED, 09:38: "i as recommended"**: each night measures the page's
  miss against JPL's positions one and two days after the orbit's date,
  in the same run, and takes the worse; for every body from its first
  night.
- Put to him (clarified at his ask with a runner on a track): a worked-
  out moon is off in its drawn position (Io a day on 2,151 km, mostly
  along its orbit) and in its distance from the planet (509 km). Choices:
  A, each number to its own miss; B, both to the position's; C, both in
  the box.
- **RULED, 09:51: "C both figures"**: the box carries the distance,
  rounded to its own miss, and how far the drawn moon may be from where
  JPL puts it. In the orrery, which asks JPL for each position, the box
  keeps the distance only: the drift exception of Nov 30, 19:43.

## 3. What Jupiter's moons' rows may claim

- Put to him: the thesis's 10-15 km describes jup380; Horizons serves
  jup365. Asked by him (10:07): "Which solution is better? How can we
  pick from two JPL solutions? The most current one? Do they say?"
  Answered: JPL picks what Horizons serves and its table names JUP365;
  the thesis calls jup380 better and jup365 the official release.
- Tony, 10:15: "Stick with JPL Horizons. That is our source. Which
  option is that?" Answered: b, the fallback. Tony, 10:16: "Why do they
  go to a fallback if we have the source?" Answered: Horizons gives the
  position, not its accuracy; JPL states none for jup365. Tony, 10:17:
  "So there are no papers supporting the JPL standard solution?"
  Answered from JPL's table: a personal communication, not a paper.
  Tony read JPL's jup365 description (10:20 to 10:24): no accuracy.
- **RULED, 10:26: "Just the fallback. How can we use the thesis when JPL
  does not use it. That's the problem."** All eight moons (the four
  large, and the four inner, whose Denk row is about IMCCE's NOE-5-2023)
  go back to four figures; the four class rows stop setting figures;
  panel lines A to D and the orrery's sentence F go with them. No
  further reading (Catani not pursued).
- Tony, 10:27: "Is my reason correct?" Answered: the decision is right;
  the test is not whether JPL uses a source (Phobos's is a paper; an
  outside test of jup365 itself would count), but whether the source
  describes the solution Horizons serves.
- **RULED, 10:29: "Yes. And until JPL moves to a new solution."** THE
  RULE: a source must describe the solution Horizons actually serves.
  The thesis's figures describe jup380, not jup365, so the eight stay on
  the fallback until JPL moves Horizons to a new solution; if that is
  jup380, the thesis is read again. So that the move is noticed: the
  orrery's night records the solution Horizons names for each moon and
  flags a change in its title (proposed by this session, carried in the
  order of 10:32).

## 4. The order

- **RULED, 10:32: "A as recommended"**: ONE ORRERY SESSION (the periods,
  ruling 1; the eight on the fallback, ruling 3; the watch on Horizons'
  solution name), then JUPITER'S WEBSITE SESSION carrying L-557's core
  (rulings 2) with the eight entries. L-557's core so moves ahead of
  Saturn's fold. Its brief:
  `documentation/COORD_L536_L558_orrery_periods_fallback_brief_20261201.md`.

## 5. Drafts not ruled: for review

- Tony, 10:53: "please draft your brief as you recommend. i will ask
  Fable to review it. I can't discriminate these choices." So the two
  drafts below are THIS SESSION'S RECOMMENDATIONS, not his rulings, and
  go to Fable's review and then to him before the website session's
  brief is written.
- Q, the box's two figures (put to him 10:43, not answered):
  "422,000 km from Jupiter. The moon is drawn within about 2,300 km of
  where JPL puts it." The distance rounded to its own measured miss;
  sentence 6 of the box words still explains that rounding, as worded
  now; the second figure the worse of the night's one- and two-day
  checks, rounded to its leading figures, never typed.
- E2, panel line E revised (ruling 2 changes what E said: the slip no
  longer sets the distance's figures):
  "This page works out [Io]'s position from one orbit JPL gives each
  night, so the moon is drawn a little away from where JPL puts it: by
  up to about [N] km a day after that orbit, checked each night against
  JPL. Its distance from [Jupiter] is off by less, so the box gives
  both."
- Also for review: whether the four class rows, no longer used, stay in
  `constants_new.py` marked as describing other solutions (this
  session's lean: the reading is kept and the rule's case is on record)
  or are removed.

## Superseded by this record

- `documentation/COORD_L536_period_swing_brief_20261130.md` WHOLLY
  (written by this session Nov 30, 22:10; its method and sentence G
  replaced by ruling 1).
- From `documentation/DESIGN_L558_jupiter_fold_20261130.md` and L-558's
  notes of Nov 30: the class evidence for Jupiter's eight (sections 3
  and 8 there), panel lines A to D, sentence F, line E as approved
  (now draft E2).

Record written December 1, 2026 with Anthropic's Claude Opus 5.5.
