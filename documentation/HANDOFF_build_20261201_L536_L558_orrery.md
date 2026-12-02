<!-- Doc-Kind: hand | Handoff of the build session of Dec 1, 2026 (L-536 (a period as the time once around), L-558 and L-564 (Jupiter's eight moons on four figures), and the nightly watch on the solution Horizons serves), for the coordinating session that writes the ledger and Where We Are. The build wrote neither (Tony, Dec 1, 19:03). -->
# Handoff: the time once around, Jupiter's eight on four figures, and the solution watch (L-536, L-558, L-564), December 1, 2026

Built on orrery 664d2cb92d5eb7bbe420a60f65dbcba52a2e75e3 at
https://github.com/tonylquintanilla/palomas_orrery (branch main), and
website 0c7076451e8c307f75be278d67c2746a52f255d9 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), the website read only. Read again at this handoff, 2026-12-01
about 19:10 Chicago: the orrery's `git rev-parse HEAD` and `git
ls-remote origin HEAD` both 664d2cb9 (commit "L557 survey", 2026-11-30
23:47). Not pushed: everything below is uncommitted in Tony's folder.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: BUILD, a Claude Code session in the orrery through the python_work
door, by `documentation/COORD_L536_L558_orrery_periods_fallback_brief_v2_20261201.md`.
Companion: the coordinating session's close, which writes the ledger and
Where We Are from this file (Tony, 19:03). This session wrote neither,
and no file after his 19:03 message but this one.

Times are Chicago (UTC-6). "Edits" below are the changed blocks in
`git diff -U0` against 664d2cb9, counted at this handoff.

## 1. What the folder holds, uncommitted

Changed (31 files):

| File | What it is for | Edits (+lines, -lines) |
|---|---|---|
| once_around.py | NEW: measures a moon's time once around | new, 529 lines |
| test_once_around.py | NEW: its offline test | new, 602 lines |
| solution_watch.py | NEW: the nightly watch on Horizons' solution | new, 399 lines |
| test_solution_watch.py | NEW: its offline test | new, 346 lines |
| data/horizons_solutions.json | NEW: the watch's record, 23 bodies | new, 219 lines |
| documentation/worksheets/once_around_answers_L536.json | NEW: JPL's positions the once-around test reads | new, 34,670 lines |
| documentation/worksheets/solution_watch_answers_L558.json | NEW: JPL's answers the watch test reads | new, 36 lines |
| documentation/worksheets/measure_L536_sun_bodies_once_around_20261201.md | NEW: the survey of bodies around the Sun | new, 108 lines |
| orbital_period.py | the one period formatter, sentence P | 9 (+180 -11) |
| export_objects.py | the export's once_around field | 6 (+31 -7) |
| osculating_cache_manager.py | carries the measure across a refetch | 2 (+9 -0) |
| visualization_utils.py | the hover asks for the printed period | 2 (+6 -1) |
| idealized_orbits.py | the centre-of-mass hovers; the tropical month label | 6 (+24 -4) |
| position_accuracy.py | Jupiter's eight on four figures; Morgado's check | 6 (+47 -34) |
| constants_new.py | four class rows removed; the DE441 header | 3 (+43 -157) |
| test_constants_export.py | the removed rows pinned absent | 6 (+34 -8) |
| test_position_digits.py | the eight's fixtures; three planted faults | 15 (+75 -34) |
| orrery_maintenance_run.py | two new night steps, two suites, the title | 9 (+67 -7) |
| palomas_orrery_dashboard.py | four buttons and their cards | 5 (+69 -0) |
| module_atlas.py | role lines for the new modules | 4 (+4 -0) |
| skills/horizons-orbital-mechanics/SKILL.md | 1.21 to 1.22 | 5 (+32 -26) |
| skills/provenance-discipline/SKILL.md | 2.42 to 2.43 | 7 (+19 -19) |
| skills/SKILL_MANIFEST.md | regenerated | 2 (+2 -2) |
| documentation/SKILL_HISTORIES.md | entries moved out of the two skills | 2 (+56 -0) |
| data/osculating_cache.json | 14 moon records gain once_around | 14 (+294 -14) |
| data/objects_export.json | 11 moons gain once_around | 79 (+256 -5) |
| data/constants_export.json | 235 rows, was 239 | 2 (+1 -197) |
| PROVENANCE_AUDIT.md, MODULE_ATLAS.md, MODULE_INDEX.md, DATA_INVENTORY.md, EXACT_ROWS_PRINTED.md, WORKSHEET_CHECK.md | the maintenance run's reports | 42, 55, 16, 4, 4, 7 |
| data/provenance_history.json, data/worksheet_check_state.json, data/horizons_confirmations.json, data/spacecraft_sheets.json, documentation/prompts/citation_review.jsonl | the maintenance run's records | 34, 4, 4, 2, 1 |

Also untracked in the folder and NOT written by this session (the
coordinating and talk sessions' records): the brief and its version 1,
DESIGN_L557_L536_period_miss_fallback_20261201.md,
DESIGN_L536_L558_review_rulings_20261201.md,
REVIEW_L536_L558_orrery_brief_20261201.md,
REVIEW_L536_part1_once_around_20261201.md,
REVIEW_L558_part3_solution_watch_20261201.md and
NOTES_coordinating_owed_20261201.md. And this file.

Line endings: the maintenance run's reports and the cache are written
by the existing tools with Windows line endings (git warns "CRLF will
be replaced by LF"); the repository's .gitattributes (`* text=auto
eol=lf`) turns them to LF at the commit. Every file this session wrote
by hand is ASCII with LF.

## 2. What was built, part by part

### Part 1: a moon's period is the time once around (L-536)

- `once_around.py` asks JPL for a moon's positions over 80 of its fitted
  periods back, 8 to an orbit, and takes the period from the slope of
  its longitude against time: 360 degrees over the slope, for the whole
  span and for each half.
- THE PLANE (fix 1): the longitude is taken in the plane JPL's table of
  mean elements names (https://ssd.jpl.nasa.gov/sats/elem/sep.html, read
  this session): the ecliptic for the Moon; each moon's Laplace plane,
  by its pole, for Phobos, Deimos, Jupiter's eight and Titan; for Charon
  its orbit's mean plane, since JPL gives i = 0.0 to Pluto's equator and
  no pole. Every moon's axis stray (how far its orbit's axis wanders
  over the span) is measured and stored.
- THE DIGITS (fix 2): the error is the largest difference among the
  whole span and both halves, unrounded; the Report test turns it into
  printed figures (report_exponent = floor(log10(2 x error) + 0.5),
  through format_by_error and print_place). Written into
  horizons-orbital-mechanics 1.22.
- ONE FORMATTER (fix 3): `orbital_period.printed()` formats every
  period; `period_printed()` chooses the once-around figure or the
  fitted one. The paths that share it: the hover (visualization_utils
  through resolve_display_period), the parameters window
  (period_panel_text), the export (export_objects._printed), and the
  Earth-Moon centre-of-mass view's two orbit hovers (idealized_orbits).
- The fitted period ("days") stays for drawing and dating an orbit; the
  measure is stored beside it ("once_around") and carried across a
  refetch around the same centre (osculating_cache_manager calls
  once_around.carry_forward).
- Sentence P prints in the hover: "X days. This is how long Io takes to
  go once around Jupiter. We measured it by following where JPL places
  Io through N trips around the planet."
- The Earth-Moon centre-of-mass view prints the measured 27.3216 with
  sentence P (Tony, 16:05). Its BINARY_PARAMS hovers, which printed
  "Period: 27.32 days", go through the one formatter (16:41). The typed
  27.321582 is the TROPICAL month (against the equinox), not the
  sidereal: sourced from Wikipedia's "Lunar month" article, which cites
  the Explanatory Supplement (1961) and Lang (2012). Its label
  "Sidereal orbital period" is corrected to "the tropical month, typed".
  The DRAWING still counts orbits from the typed figure:
  `idealized_orbits.py` line 4306,
  `_op.period_for_computation('Moon', center_object_name)`, which in
  this view returns 27.321582.
- Twelve moons are measured: the ones with a fetched period in the
  cache (Moon, Phobos, Deimos, Io, Europa, Ganymede, Callisto, Metis,
  Adrastea, Amalthea, Thebe, Charon), in 14 records (the Moon and Charon
  each have two, one per centre). Not every moon: the measure starts
  from a fetched period, and a moon whose period is typed has none.
  Titan has its plane declared but no fetched period, so it is not
  measured.
- The night: GENERATORS gains "Once around" (every 30 days, or when a
  record lacks its plane), CHECKERS gains "Once around suite"; the
  dashboard gains the two buttons.

### Part 2: Jupiter's eight on four figures (L-558, L-564)

- `constants_new.py`: the four class rows removed
  (FAYOLLE2025_IO_GANYMEDE_POSITION_PLACE_KM,
  FAYOLLE2025_EUROPA_POSITION_PLACE_KM,
  FAYOLLE2025_CALLISTO_POSITION_PLACE_KM,
  DENK2026_INNER_JOVIAN_MOONS_POSITION_PLACE_KM), with their section
  header; a breadcrumb "# REMOVED 2026-12-01 (L-558)" stands in their
  place. The export goes from 239 rows to 235. No row carries the
  export's "evidence" field now; the field (schema 8) stays.
- `position_accuracy.py`: the rows' imports and map entries removed
  (CLASS_ROW_NAMES is empty; the class machinery stays, dormant).
  CHECKED_AROUND_PARENT is Io, Europa, Ganymede and Titan: Callisto
  left. Beside it: Morgado et al. (2022), AJ 163:240, Table 5, column
  O - C1 (de440 with jup365), read from papers/Morgado_2022_AJ_163_240.pdf,
  five offsets worked into km from JPL's Earth-to-Jupiter distance on
  each night: Io 25.5, Ganymede 18.0, Europa 16.0, Europa 1.2, Ganymede
  26.3. Its limits recorded: three moons, one or two nights each, 2016
  to 2021, across the sky only, Jupiter's own error inside it.
- The hover now: Io 0.4225, Europa 0.6744 and Ganymede 1.069 million km
  from Jupiter, with sentence 8; Callisto 1.886, Metis 0.1281, Adrastea
  0.1289, Amalthea 0.1808 and Thebe 0.2203 million km, with sentence 5.
- provenance-discipline 2.43: step 7 of Finding a body's evidence, the
  rule in its two cases; the Jupiter's moons bullet rewritten around
  Morgado.
- Sentence 8's plain rewrite is OWED, not done (the brief). Recorded in
  position_accuracy.py beside the check: Io's 25.5 km sits within its
  50 km half-step by a factor of about two, not "well" within, so
  "well" comes out (Tony, 17:28).

### Part 3: the watch on the solution Horizons serves

- `solution_watch.py` asks JPL once per UTC day, for 23 bodies, which
  solution it serves, read from the answer's "Target body name: ...
  {source: X}" line, and records it in data/horizons_solutions.json:
  each moon measured once around, and each body an accuracy row serves
  (from position_accuracy.py's maps, never a second list).
- A change is named in its verdict and, after Tony's ruling (18:44),
  in the night's title: "JPL NEW SOLUTION (Io)" for one body; "JPL NEW
  SOLUTION (8: Io, Europa, Ganymede, Callisto, Metis, Adrastea,
  Amalthea, Thebe)" for several, the count first. Not red.
  orrery_maintenance_run.py: NIGHT_TITLE_FLAGS gains ('Solution watch',
  'JPL NEW SOLUTION'); NIGHT_TITLE_NAMED puts it in the title with its
  brackets.
- A night JPL does not answer: the verdict is "SOLUTION WATCH:
  UNREACHABLE -- JPL did not answer for <body>; N of M asked before it,
  the rest wait for the next run", and the night's own gate reports it,
  not red (L-485). (Until 18:50 that line also said "no solution
  changed", which it had not checked; corrected.) TODAY JPL ANSWERED:
  the last maintenance run asked all 23 and every one answered, no
  solution changed.
- The first run listed each accuracy row's solution beside the served
  one. Ten bodies differed by name, all on the DE430 rows. After the
  header's correction (below), Mercury, Venus, Earth and the Moon are
  kept (DE441, documented no worse); six remain to be read: Mars
  (mar099), Jupiter (jup365_merged), Saturn (sat441l), Uranus
  (ura184_merged), Neptune (nep098_merged), Pluto from the Sun
  (plu060_merged). MAR099 (Phobos, Deimos) and PLU060 (Pluto and Charon
  from their centre of mass) match their rows.
- The planetary rows' header in constants_new.py, CORRECTED: it said
  DE440 is the ephemeris Horizons uses now; it is DE441. Cited: JPL's
  "JPL Planetary and Lunar Ephemerides: Export Information" [21 December
  2020], https://ssd.jpl.nasa.gov/planets/eph_export.html, read this
  session 2026-12-01: "The positions of the planets for DE441 agree with
  the positions on DE440 ... to within one meter over the time covered
  by DE440"; for the Moon, "~10 meters 100 years from the present ...
  growing quadratically for times more thna [sic] 100 years from
  present"; and Horizons gives "planetary positions from the planetary
  ephemeris DE441". Recorded: JPL does not state the Moon's difference,
  its size or its shape, inside 100 years. Recorded: for a lander or
  sample taker on or near the Moon shown at a past date, the gap at that
  date must be worked out when such a body is built, not assumed (the
  review's Apollo 11 case). solution_watch.DOCUMENTED_NO_WORSE now reads
  de430 -> (de440, de441). The same correction is in provenance-
  discipline 2.43's step 7, in place ("DE441, served, within 1 m of
  DE440: JPL's eph_export page").
- The night: GENERATORS gains "Solution watch", CHECKERS "Solution watch
  suite"; the dashboard gains the two buttons.

## 3. Tony's rulings to this session, in his words

Every message of his in this session, verbatim, with its time. The only
change: one dash written as "-" for ASCII (16:05, "Earth-Moon").

14:05 -- "Orrery repository (palomas_orrery_for_github). A build session
by documentation/COORD_L536_L558_orrery_periods_fallback_brief_v2_20261201.md
(L-536 and L-558: the time once around, Jupiter's eight moons on four
figures, and a nightly watch on the solution Horizons serves). It
supersedes the 10:55 brief of the same name without "v2". Start by the
brief's "Start" section. Read the three records it names, in its order,
then tell me Part 1 in one sentence and wait for my word. Stop at the
end of each part. Ask me one question per message, in plain text.
Before you write the ledger or Where We Are at the close, ask me which
session writes them."

14:09 -- "Yea"

15:28 -- "Before Part 2, four fixes to Part 1, from two reviews:
documentation/REVIEW_L536_part1_once_around_20261201.md (read it first)
and the designer's.
1. THE PLANE. Take each body's longitude in the plane its orbit turns
about, not the orbit's mean plane over the span. For the Moon that is
the ecliptic: its orbit's axis strays up to 4.72 degrees over your span,
and your mean plane gives 27.32125 days where the ecliptic gives
27.32158. The halves share the bias, so the halves test cannot see it.
JPL's table of mean elements names each moon's reference plane
(https://ssd.jpl.nasa.gov/sats/elem/sep.html); read it yourself. Report,
for every moon, Jupiter's eight included, how far its orbit's axis
strays over the span; where it is more than about half a degree, name
the plane used and why. Check the Moon against a sidereal month you
source yourself. Plant the fault: a tilted, turning orbit measured in
the wrong plane.
2. THE DIGITS. Use the project's own rule for earning figures (the
Report test, provenance-discipline), with the error as the largest
difference among the whole span and both halves, on unrounded values.
Say which function turns that error into printed figures today. Plant a
fault: halves that differ by more than the last printed figure allows
must cost that figure. Write the test into horizons-orbital-mechanics
with your bump.
3. ONE FORMATTER. The Moon printed 27.3212 in one view and 27.321 in the
other. One function formats a period, for every view, the hover, the
parameters window and the export; name the paths that now share it.
4. AT YOUR CLOSE, A NEW LEDGER ITEM (after asking me who writes the
ledger): the once-around figure for bodies around the Sun, naming
documentation/worksheets/measure_L536_sun_bodies_once_around_20261201.md.
By that sheet Jupiter is 11.86 years once around where the website
prints 11.87; Saturn's whole lies outside its halves; Uranus has 2 trips
and Neptune none, so the far planets need a published figure; comets
keep the fitted figure, since their orbits change from trip to trip. My
ruling when I take it up.
Report the new figures by name, every moon, with the plane, the axis
stray, the halves and the printed figure. Then STOP. Do not start Part 2
until I have seen them."

16:05 -- "Yes: the Earth-Moon centre-of-mass view prints the measured
27.3216, with sentence P, through the one formatter. The Moon's period
around that centre is its period around Earth. Then check where the
typed 27.321582 came from and what kind of month it is (it may be the
tropical month, measured against the equinox, not the sidereal); say
so, and say whether any other view still reads the typed table for a
period. Then stop, and I'll say when to start Part 2."

16:41 -- "Two things, then Part 2.
1. Fix now: the period in idealized_orbits.py's BINARY_PARAMS hovers
("Period: 27.32 days" on Earth's and the Moon's orbits around their
centre of mass) goes through the one formatter and prints the measured
figure, as the Moon's own hover does. Correct its "Sidereal orbital
period" label, which is wrong for 27.321582. The drawing may keep
counting orbits as it does now; say what it reads. Add it to the test
with a planted fault.
2. Record at your close, not now: the 49 views that print a typed
period, as ONE ledger class row on L-431 (orbital periods), named by
planet, each set taken up with its planet's fold (Saturn's next); with
it, the typed tropical month the centre-of-mass drawing reads. Note
that Part 1 measured the twelve moons that have a fetched period, not
every moon, and why.
Then start Part 2 and stop at its end."

17:28 -- "Yes, start Part 3. Propose the night title's words for a
changed solution and ask me before using them. For sentence 8's owed
rewrite, record that Io's offset (25.5 km) sits within its 50 km
half-step by a factor of about two, not "well" within, so "well" comes
out. Stop at the end of Part 3."

18:44 -- "Rulings and corrections for Part 3's close, from the
coordinating review
documentation/REVIEW_L558_part3_solution_watch_20261201.md (read it
first):
1. THE TITLE: "JPL NEW SOLUTION", as you proposed, wired with its test.
When several bodies change in one night (JPL would move Jupiter's eight
together), the title gives a count and the names; test that too. Not
red.
2. A "(do)" LINE for Where We Are's "Needs you now", as "JPL REFIT" has:
what I do when the title appears (read the source for the new solution
against the rows it touches).
3. A NIGHT JPL DOES NOT ANSWER the watch: reported by name, not red (my
ruling of Oct 25, L-485). Say which it is today.
4. THE HEADER of the planetary accuracy rows in constants_new.py is
wrong: it names DE440 as what Horizons uses, and your first run found
DE441. Correct it, and cite JPL's page
https://ssd.jpl.nasa.gov/planets/eph_export.html, which you re-read
yourself, with the day read: the planets' positions in DE441 agree with
DE440 "to within one meter"; the Moon's differ along its orbit by about
10 meters at 100 years from the present. Record that the shape inside
100 years is not stated by JPL. With that, Mercury, Venus, Earth and
the Moon fall under the rule's "no worse" case and stand. Record also
that the Moon's row, for a lander or sample taker shown at a past date,
must be worked out for that date (the review's Apollo 11 case), not
assumed.
5. THE CLASS ROW, at your close (after asking me who writes the
ledger): only the bodies still to be read: Mars, Jupiter, Saturn,
Uranus, Neptune and Pluto from the Sun, each named with the solution
Horizons serves for it. Not chased in this build. JUPITER IS TAKEN
FIRST (my ruling, Dec 1, 18:36): a reading by a coordinating session,
before Jupiter's website session's brief is written: a JPL statement on
how well jup365 places Jupiter around its system's balance point, or,
failing that, a bound worked out from the masses in papers/JUP365
Satellite Ephemeris with Jupiter barycenter.txt, stored as a worked-out
figure the way Pluto's is. The other five are taken up with their
folds.
Then close as the brief says."

19:03 -- "The coordinating session writes the ledger and Where We Are.
You write neither, and no other file but this one:
documentation/HANDOFF_build_20261201_L536_L558_orrery.md" (followed by
the list of what this file holds).

Rulings this session built from the design records, not given in its
chat (their words are in those records): 09:33, 10:26, 10:29, 10:32,
11:25, 11:26, 11:36, 12:23 and 13:44, all Dec 1, in
DESIGN_L557_L536_period_miss_fallback_20261201.md and
DESIGN_L536_L558_review_rulings_20261201.md, as the brief's "The
rulings this builds" lists them.

## 4. The checks and their results

THE MAINTENANCE RUN, last run 2026-12-01 about 18:55, after every edit
of this session: "39 of 39 gating checkers passed -- 350.7s total";
Provenance scanner "0 TIER-1 -- the push gate holds"; "No file's Tier-1
count rose since the previous run." The new rows' lines:
- Once around: "NOTHING DUE -- 14 moons examined, no query asked".
- Solution watch: "PASS -- 23 bodies watched, 23 asked today; no
  solution changed".
- Once around suite: "PASS -- 10 of 10 planted faults caught by name; 6
  moons within the survey's limits; 14 moon records printed with
  sentence P; 11 exported the same".
- Solution watch suite: "PASS -- 6 of 6 planted faults caught by name; a
  changed name flagged and an unchanged day not".
- Position digits (L-401): "PASS -- 31 of 31 planted faults caught by
  name; 48 hovers examined, 422 lines compared against their figures".
- Constants export check: "235 rows re-read ... 6 of 6 worked cases
  hold" (the last six, the evidence field's).
- Dashboard parity: "PASS -- 10 of 10 planted faults caught; 122 steps
  matched to their buttons by name and script".
- Maintenance report (L-269): "PASS -- 15 of 15 planted faults caught by
  name; ... 13 night-gate cases".

THE PLANTED FAULTS this session added, each caught by its own name:
- test_once_around.py (10): the fitted figure printed in place of the
  measured one; the hover printing the fitted figure; the once-around
  figure used to draw; a refetch dropping the measure; the export apart
  from the hover; the mean plane in place of the reference plane (a
  tilted, turning orbit); the halves left out of the error; a view
  formatting on its own; the centre-of-mass view's map dropped; the
  centre-of-mass orbits' hovers on the typed figure.
- test_position_digits.py (3 new of 31): a removed class row still read;
  a class figure printed for a Jupiter moon; Callisto given sentence 8.
- test_solution_watch.py (6): a change compared as no change; every
  name taken as changed; an answer with no solution read as unchanged;
  a row left without its solution; the title without the bodies
  changed; an unanswered night made red.

THE MOON AGAINST A SOURCED SIDEREAL MONTH: measured 27.3215838 days,
error 0.00014; NASA's fact sheet 27.3217 (and 27.32166 on NASA's eclipse
page): agree within both errors.

THE ONCE-AROUND FIGURE NOW PRINTED, read from data/osculating_cache.json
through orbital_period.period_printed at this handoff:

| Moon | Printed (days) | Fitted, for drawing | Whole span | Halves | Trips | Axis stray (deg) | Plane |
|---|---|---|---|---|---|---|---|
| Moon (both records) | 27.3216 | 26.9956 / 27.4207 | 27.3215838 | 27.3215637, 27.3217005 | 79 | 4.72 | the ecliptic |
| Phobos | 0.318910 | 0.3191849 | 0.3189104 | 0.3189112, 0.3189116 | 80 | 0.10 | its Laplace plane |
| Deimos | 1.262442 | 1.2626025 | 1.2624416 | 1.2624419, 1.2624412 | 80 | 0.04 | its Laplace plane |
| Io | 1.76914 | 1.7713729 | 1.7691379 | 1.7691360, 1.7691370 | 80 | 0.01 | its Laplace plane |
| Europa | 3.5512 | 3.5537162 | 3.5511840 | 3.5512176, 3.5511570 | 80 | 0.04 | its Laplace plane |
| Ganymede | 7.1545 | 7.1592087 | 7.1545476 | 7.1545717, 7.1545453 | 80 | 0.01 | its Laplace plane |
| Callisto | 16.6890 | 16.6832393 | 16.6890314 | 16.6890625, 16.6890185 | 79 | 0.01 | its Laplace plane |
| Metis | 0.2947788 | 0.2989344 | 0.2947788 | 0.2947788, 0.2947788 | 81 | 0.01 | its Laplace plane |
| Adrastea | 0.2982605 | 0.3024051 | 0.2982605 | 0.2982604, 0.2982604 | 81 | 0.01 | its Laplace plane |
| Amalthea | 0.498179 | 0.5016380 | 0.4981791 | 0.4981793, 0.4981795 | 80 | 0.30 | its Laplace plane |
| Thebe | 0.67454 | 0.6775702 | 0.6745356 | 0.6745368, 0.6745336 | 80 | 0.60 | its Laplace plane |
| Charon (both records) | 6.387222 | 6.3869940 / 6.3872197 | 6.3872220 | 6.3872217, 6.3872217 | 79 | 0.00 | its orbit's mean plane (JPL gives no pole) |

The two moons whose axis strays more than about half a degree: the
Moon (4.72, measured in the ecliptic, JPL's table's plane for it) and
Thebe (0.60, its Laplace plane; the plane moves its figure by about
2e-7 days, below its error).

THE PRE-TEST (agentic-pre-test): run on a throwaway copy after Part 3,
exit 124 (the timeout, healthy) with no traceback. NOT re-run after the
close's edits (the watch, its test, the runner's title function, a
comment header in constants_new.py, one skill line); the maintenance
run above, after them, imports and runs all of those.

## 5. For the records: the class row, the (do) line, the new item

THE CLASS ROW (Tony, 18:44, item 5), as I have it:

> L-431 (orbital periods) and L-558, class row, Dec 1, 2026: the
> accuracy rows' bodies still to be read. The DE430 rows' header named
> DE440 as what Horizons serves; Horizons names DE441 (the solution
> watch's first run), and JPL's page for the ephemeris files documents
> DE441 within one meter of DE440 for the planets, so Mercury, Venus,
> Earth and the Moon stand under the rule's "no worse" case (header
> corrected). Six bodies are served from a solution no source read
> compares with DE430, and are to be read: Mars from the Sun (mar099),
> Jupiter (jup365_merged), Saturn (sat441l), Uranus (ura184_merged),
> Neptune (nep098_merged) and Pluto from the Sun (plu060_merged). Not
> chased in this build. JUPITER IS TAKEN FIRST (Tony, Dec 1, 18:36): a
> reading by a coordinating session, before Jupiter's website session's
> brief is written: a JPL statement on how well jup365 places Jupiter
> around its system's balance point, or, failing that, a bound worked
> out from the masses in `papers/JUP365 Satellite Ephemeris with Jupiter
> barycenter.txt`, stored as a worked-out figure the way Pluto's is.
> The other five are taken up with their folds.

THE TYPED-PERIOD CLASS ROW (Tony, 16:41, item 2), as I have it:

> L-431 (orbital periods), class row, Dec 1, 2026: 49 views still print
> a typed period, not a fetched or measured one. By planet: Saturn's
> moons; Uranus's moons; Neptune's moons; Pluto's small moons (three
> views each) and Charon's default view; the dwarf planets' moons
> (Orcus from Orcus-Vanth among them); Earth from the Earth-Moon centre
> of mass; and Menoetius, Juno, 6AC4721 and Planet 9. Each set is taken
> up with its planet's fold, Saturn's next. With it: the Earth-Moon
> centre-of-mass DRAWING still counts orbits from the typed 27.321582,
> the tropical month (idealized_orbits.py, period_for_computation, line
> 4306), while its hovers print the measured 27.3216. Part 1 measured
> the twelve moons that have a fetched period, not every moon, because
> the measure starts from a fetched period (it asks JPL over 80 of
> them); a moon with a typed period has none to start from.

The 49 is the count measured in Part 1's follow-up (16:05 report); the
per-planet split was not kept, so the coordinating session should not
print per-planet numbers without recounting.

THE (do) LINE for Where We Are's "Needs you now" (Tony, 18:44, item 2):

> *(do) When the orrery's night title starts "JPL NEW SOLUTION (...)":
> JPL now serves a new solution for the bodies in the brackets. Start a
> session to read the source for the new solution against the accuracy
> rows those bodies print by (the old and new names are in
> data/horizons_solutions.json). Nothing on the page changes by itself
> (L-558).*

THE NEW LEDGER ITEM (Tony, 15:28, item 4): the once-around figure for
bodies around the Sun, naming
documentation/worksheets/measure_L536_sun_bodies_once_around_20261201.md
(41 bodies measured, 37 not, with halves and spans). By that sheet
Jupiter is 11.86 years once around where the website prints 11.87;
Saturn's whole lies outside its halves; Uranus has 2 trips and Neptune
none, so the far planets need a published figure; comets keep the
fitted figure, since their orbits change from trip to trip. Tony's
ruling when he takes it up.

Also for the records, from the brief's close list: L-536 (the
once-around measure built; the yearly swing superseded; the plane fix);
L-558 and L-564 (the eight on four figures; the four rows removed;
Morgado's check; the rule's two cases; the solution watch; sentence 8's
owed rewrite without "well"); L-557 (rulings 2a and 2b; the review
rulings' Q, E2 and sentence 6, for Jupiter's website session); the
road (order A).

For the website session's brief: Callisto is still in the website's
CHECKED_NAMES (the orrery took it out); the export's period blocks
carry a new "once_around" field (days as printed, error_days, plane,
axis_stray_deg, halves, trips, measured, sentence), schema still 4.

## 6. Skills changed

- horizons-orbital-mechanics 1.21 -> 1.22: a new section, "A Moon's
  Period Is the Time Once Around (L-536)" (the measure, the plane, the
  axis stray, the digits by the Report test, the one formatter). At its
  cap, 904 lines; entries 1.19 to 1.21 moved to SKILL_HISTORIES.md.
- provenance-discipline 2.42 -> 2.43: step 7 of Finding a body's
  evidence (the rule and its two cases, the kept case now naming DE441
  and JPL's page); Jupiter's moons rewritten around Morgado. At its cap,
  1,512 lines; the 2.41 entry, the old bullet and the chromosphere story
  moved to SKILL_HISTORIES.md.
- skills/SKILL_MANIFEST.md regenerated by the maintenance run.
- The binding rule's third step, the ledger note for each bump (skill,
  version, why), is the coordinating session's, and belongs in the same
  commit as the two SKILL.md files and the manifest.
- Tony reinstalls both to his account; the next session's comparison
  clears them.

## 7. Not done, or not measured

- orrery-coding-conventions (still 1.16) and interactive-exhibit (still
  1.47): the brief's visitor-words bumps (the reach, the packed clause,
  the test run before Tony sees a draft) are NOT done. The brief's "run
  that test on P and say the result" was not reported.
- Sentence 8's plain rewrite: owed (the brief; the note on "well" is
  recorded).
- The night mode itself (`orrery_maintenance_run.py --night`) was not
  run locally, since it writes the night's own record; the title and
  the unanswered-night gate are tested through the runner's own
  functions on records written in a throwaway folder.
- The pre-test was not re-run after the close's edits (section 4).
- The Earth-Moon centre-of-mass drawing still counts orbits from the
  typed tropical month (by Tony's 16:41 word, "may keep counting").
- Titan: its plane is declared but it is not measured (no fetched
  period).
- The Moon's DE441-DE440 difference inside 100 years: not stated by
  JPL and not worked out here; the square law is the review's
  assumption, not JPL's.
- A small tidy in position_accuracy.py, line 257: the owed note on
  sentence 8 runs into the next sentence on one long comment line
  ("...comes out of the rewrite. CALLISTO LEFT (13:44): ..."). Comment
  only; left, since this session writes no other file now.
- One step in the scanner's count, seen and not changed: in Part 1's
  follow-up the Tier-1 count of idealized_orbits.py rose from 24 to 25
  for one run (a string split by the {_period_days} placeholder); later
  runs show no rise.

## 8. Tony's actions, in one list

1. Look at the change list in GitHub Desktop (orrery), the 31 files in
   section 1 and the new files.
2. Commit together with the coordinating session's ledger and Where We
   Are (the binding rule: the skill bumps' ledger notes ride the same
   commit), then Push origin.
3. Reinstall horizons-orbital-mechanics (1.22) and provenance-discipline
   (2.43) to your account from the repository's skills/ folder; the
   next session's comparison clears them.
4. When a night's title starts "JPL NEW SOLUTION": the (do) line above.

## 9. Token count

Claude Code's /cost does not print in Tony's app. From this session's
own transcript, the assistant calls since 14:05 (246 calls, Claude Opus
5.5): input 520 tokens, output 250,061, cache read 92,580,642, cache
written 727,047. Context at the last call before this file: about
206,000 tokens. Not included: the web-fetch helper sessions (the one
tonight that read JPL's page used 16,409). Read this session: about 515
KB of JPL positions recorded, the brief and five records; written: the
files of section 1 and this file.

Handoff written December 1, 2026 with Anthropic's Claude Opus 5.5.
