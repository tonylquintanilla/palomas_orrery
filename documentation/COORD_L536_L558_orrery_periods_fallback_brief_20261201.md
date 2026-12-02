<!-- Doc-Kind: hand | The brief for one Claude Code session through the python_work door, in the ORRERY: a period as the time once around, measured from JPL's positions (L-536); Jupiter's eight moons back on the fallback (L-558, L-564); a nightly watch on the solution Horizons serves. Written for review by Fable before it runs. Communication; written once, read by its session. -->
# Brief: the time once around, the eight on the fallback, and a watch on JPL's solution (L-536, L-558)

Built on orrery 664d2cb92d5eb7bbe420a60f65dbcba52a2e75e3 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 0c7076451e8c307f75be278d67c2746a52f255d9 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-01, about 10:55 Chicago. Nightly bot
commits since are expected.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: BUILD, a Claude Code session on Tony's computer, through the
python_work door, in the ORRERY; the website folder is read, never
written. Written December 1, 2026 with Anthropic's Claude Opus 5.5, the
talk-only session of Jupiter's fold. TO BE REVIEWED BY FABLE BEFORE IT
RUNS (Tony, 10:53: "please draft your brief as you recommend. i will
ask Fable to review it."). SUPERSEDES WHOLLY
`documentation/COORD_L536_period_swing_brief_20261130.md`.

Every ruling, in Tony's words with its time:
`documentation/DESIGN_L557_L536_period_miss_fallback_20261201.md`. Read
it whole before Part 1.

## What this is, in one paragraph

Three changes, all in the orrery, one session (Tony, 10:32, order A).
(1) A period prints how long a body takes to go once around, measured
from JPL's positions over many orbits, not the period of the ellipse
fitted at one instant, which for a close moon sits steadily long (Io
1.7713 to 1.7715 fitted against 1.769138 once around). (2) Jupiter's
eight moons go back to four figures: the thesis and Denk describe other
solutions than jup365, which Horizons serves. (3) The orrery's night
records the solution Horizons names for each moon and flags a change,
since the fallback holds "until JPL moves to a new solution". The
website follows in Jupiter's website session, which has its own brief.

## The rulings this builds

- 09:33 (ruling 1): the time once around, measured from JPL's positions,
  in the orrery and on the website alike. Sentence P, 10:43:
  "1.7691 days: how long Io takes to go once around Jupiter, measured
  from JPL's positions over 80 orbits." Period and orbit count filled
  by the build; the figures here show the shape only.
- 10:26 (ruling 3): "Just the fallback." 10:29: "Yes. And until JPL
  moves to a new solution." The rule: a source must describe the
  solution Horizons actually serves.
- 10:32: "A as recommended" (this session, then Jupiter's website
  session).

## Part 1: the time once around (L-536)

- MAP FIRST (Check All Parallel Pipelines): every place that fetches,
  stores, formats or prints a period in the orrery, and what the export
  carries; name them. Start at `period_fetch.py`, `orbital_period.py`
  (`format_by_error`), the period record in `data/osculating_cache.json`,
  the export.
- SCOPE: every MOON (a body whose period is taken around a planet).
  For bodies around the Sun, measure and REPORT fitted against once
  around for each, by name, and change nothing for them: whether the
  rule reaches them is Tony's, after he sees the table. (A planet's once
  around over many orbits may not be measurable in JPL's span; say
  where.)
- THE MEASURE: JPL's positions across many orbits, asked of Horizons
  around the moon's planet's centre (horizons-orbital-mechanics, A
  Period Depends on Its Centre); the slope of the moon's longitude along
  its orbit (Omega + omega + true anomaly) against time; whole turns
  counted without ambiguity. The reference method and its figures are
  the survey's script, `documentation/check_L557_real_miss_from_nights_20261130.py`.
  The span, the step, and the error the printed figures are earned
  from (for example the fit's standard error) are METHOD: choose them,
  say each in one line, and write the method into
  horizons-orbital-mechanics in one bump.
- THE CHECK THAT CAN FAIL: reproduce the survey's once-around figures,
  each to the figures it prints: Io 1.769138, Phobos 0.318928, Deimos
  1.262439, the Moon 27.318974, Titan 15.946840, Charon 6.387223 days.
  Plant one fault (the fitted period in place of the slope) and show it
  caught for Io and Phobos.
- THE SENTENCE: P, in the orrery's hover wherever a moon's period
  prints, the orbits counted being the measure's own; the export carries
  the period, its earned figures and the orbit count, so the website
  prints the same sentence.
- L-536's yearly change (`year_change_days`): no longer what a moon's
  digits come from. Say what still reads it, by name; retire it for the
  moons only if nothing else does, else report.
- REPORT, by name, for every moon: the old printed period, the new, the
  orbits measured, the sentence. Stop.

## Part 2: Jupiter's eight on the fallback (L-558, L-564)

- `position_accuracy.py`: the eight leave CLASS_ROW_NAMES. Io, Europa,
  Ganymede and Callisto print sentence 8 again (CHECKED_NAMES: "JPL
  states no uncertainty for this position; the checks we could make put
  it well within four figures"); Metis, Adrastea, Amalthea and Thebe
  sentence 5 ("...We have not yet read a source for how finely this
  position is known."). Sentence F prints for no body.
- `test_position_digits.py`: fixtures for the eight at four figures with
  those sentences; a planted fault (a class row used) caught.
- The four rows in `constants_new.py`
  (FAYOLLE2025_IO_GANYMEDE_, FAYOLLE2025_EUROPA_, FAYOLLE2025_CALLISTO_,
  DENK2026_INNER_JOVIAN_MOONS_POSITION_PLACE_KM): NOT RULED whether they
  stay, marked as describing other solutions and used by no body (the
  talk's lean), or go. Fable's review or Tony settles it before this
  session; if not settled, ASK before touching them.
- The export: the eight carry no evidence pointer. Name what changed in
  `data/constants_export.json` and `data/objects_export.json`.
- provenance-discipline, ONE BUMP: write Tony's rule of 10:29 into
  Finding a body's evidence ("a source must describe the solution
  Horizons actually serves"; the case: the thesis and jup365) and bring
  Class evidence to it. Tony reinstalls; the next comparison clears it.
- Report, by name, what each of the eight now prints in the hover. Stop.

## Part 3: the watch on Horizons' solution

- The orrery's night (`orrery_maintenance_run.py --night`) records, for
  each moon, the solution Horizons names in its answer (last night's
  for the eight: "jup365_merged"; Phobos and Deimos "mar099" by the
  L-514 notes); stored where the night keeps its records.
- A change flags in the night's title, as "JPL REFIT" does. The title's
  words are Tony's: propose them, and ask.
- THE CHECK THAT CAN FAIL: a planted changed name raises the flag; an
  unchanged run does not.
- Report. Stop.

## Then

- Pre-test (agentic-pre-test); the maintenance run green, its checks by
  name; Tier-1 = 0 on the push gate.
- At the close: the ledger and Where We Are, BUT FIRST ASK TONY WHICH
  SESSION WRITES THEM (he had three open on Nov 30). L-536 (superseded
  method; the once-around measure built), L-558 and L-564 (the eight on
  the fallback; the rule of 10:29), L-557 (rulings 2a and 2b of Dec 1,
  for Jupiter's website session), the road (order A), the handoff, his
  actions in one list.

## Out of scope, recorded, not chased

Jupiter's website session: the page's miss measured one and two days
on (ruling 2a), the box's two figures (ruling 2b; draft Q), panel line
E (draft E2), the eight entries, P on the page. Saturn's fold. L-567
(several element sets a day). L-562 (other distance printers).

## Skills this fires

horizons-orbital-mechanics (periods, centres; the measure's bump);
provenance-discipline (the rule's bump); orrery-coding-conventions
(hover text); safe-file-editing; agentic-pre-test; ledger-and-session-
records for the close. Name each with its version line.

## Start

1. Record the base (`git rev-parse HEAD`, `git ls-remote origin HEAD`,
   `git status`); stop if they disagree or the folder is behind a
   night's commit.
2. Read the design record whole, this brief, L-536 and L-558's notes of
   Nov 30 and Dec 1; the survey's script.
3. Say Part 1 in one sentence and wait for Tony's go-ahead.

Plain speech, one question per message. Commit and push are Tony's.

Brief written December 1, 2026 with Anthropic's Claude Opus 5.5.
