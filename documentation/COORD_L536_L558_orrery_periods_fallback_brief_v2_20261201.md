<!-- Doc-Kind: hand | The brief for one Claude Code session through the python_work door, in the ORRERY: a period as the time once around, measured from JPL's positions (L-536); Jupiter's eight moons on four figures, three with Morgado's check (L-558, L-564); a nightly watch on the solution Horizons serves. Version 2, corrected by the coordinating review and Tony's rulings of Dec 1, 11:15 to 13:44. Communication; written once, read by its session. -->
# Brief: the time once around, the eight on four figures, and a watch on JPL's solution (L-536, L-558), version 2

Built on orrery 664d2cb92d5eb7bbe420a60f65dbcba52a2e75e3 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 0c7076451e8c307f75be278d67c2746a52f255d9 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-01, about 13:55 Chicago. Nightly bot
commits since are expected. The design records named below are in
Tony's folder and may not yet be on GitHub.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: BUILD, a Claude Code session on Tony's computer, through the
python_work door, in the ORRERY; the website folder is read, never
written. Written December 1, 2026 with Anthropic's Claude Opus 5.5, the
talk-only session of Jupiter's fold.

SUPERSEDES `documentation/COORD_L536_L558_orrery_periods_fallback_brief_20261201.md`
(10:55, version 1), and with it, wholly,
`documentation/COORD_L536_period_swing_brief_20261130.md`.

Read whole before Part 1, in this order:
1. `documentation/DESIGN_L557_L536_period_miss_fallback_20261201.md`
   (the talk's rulings, 09:33 to 10:43).
2. `documentation/REVIEW_L536_L558_orrery_brief_20261201.md` (the
   coordinating review: six findings, folded in below).
3. `documentation/DESIGN_L536_L558_review_rulings_20261201.md` (Tony's
   rulings of 11:15 to 13:44). Where it and record 1 differ, it wins.

## What this is, in one paragraph

Three changes, all in the orrery, one session (Tony, 10:32, order A).
(1) A period prints how long a body takes to go once around, measured
from JPL's positions over many orbits. It is a NEW stored figure beside
the fitted period, which stays for everything that draws or dates an
orbit. (2) Jupiter's eight moons go to four figures: the thesis and
Denk describe other solutions than jup365, which Horizons serves; their
four rows are removed. Io, Europa and Ganymede carry sentence 8 on a
check that does describe jup365, Morgado et al. (2022); Callisto and the
four inner moons carry sentence 5. (3) The orrery's night records the
solution Horizons names for each moon, flags a change, and on its first
run lists every accuracy row's solution beside the served one. The
website follows in Jupiter's website session, with its own brief.

## The rulings this builds

- 09:33: the time once around, measured from JPL's positions, in the
  orrery and on the website alike.
- 11:36, "Yes": sentence P, replacing the wording of 10:43:
  "1.7691 days. This is how long Io takes to go once around Jupiter. We
  measured it by following where JPL places Io through 80 trips around
  the planet." The period and the count of trips filled by the build;
  the figures here show the shape only.
- 10:26 and 10:29: the eight off the thesis's and Denk's figures, "until
  JPL moves to a new solution". The rule: a source must describe the
  solution Horizons actually serves.
- 12:23, "Yes": the four evidence rows removed from `constants_new.py`.
- 13:44, "Yes": sentence 8 for Io, Europa and Ganymede, on Morgado et
  al. (2022); sentence 5 for Callisto, Metis, Adrastea, Amalthea and
  Thebe. (It replaces 12:26, sentence 5 for all eight.)
- 11:25 and 11:26: no compressed language in visitor-facing text, and
  "this principle should be in the skill".
- 10:32, "A as recommended": this session, then Jupiter's website
  session.

## Part 1: the time once around (L-536)

- MAP FIRST (Check All Parallel Pipelines): every place that fetches,
  stores, formats, prints, OR COMPUTES WITH a period in the orrery, and
  what the export carries; name them. Start at `period_fetch.py`,
  `orbital_period.py` (`format_by_error`), the period record in
  `data/osculating_cache.json`, the export. The review found four
  places that compute with the stored period, each needing the fitted
  one: `idealized_orbits.py` (lines 3566, 4301, 6060, 6322) and
  `orbital_param_viz.py` (line 866, "these elements' period", L-431).
- A NEW FIGURE, NEVER IN PLACE OF THE OLD: the once-around period is
  stored beside the fitted period. Every place that draws an orbit or
  dates its markers keeps the fitted one; only the printed period and
  its sentence take the new one. Name each place and which it reads.
- SCOPE: every MOON (a body whose period is taken around a planet).
  For bodies around the Sun, measure and REPORT fitted against once
  around for each, by name, and change nothing for them: whether the
  rule reaches them is Tony's, after he sees the table. (A planet's
  once around over many orbits may not be measurable in JPL's span; say
  where.)
- THE MEASURE: the reference is the survey's script,
  `documentation/check_L557_real_miss_from_nights_20261130.py`. Two
  lines of method from the review, adopted here:
  - Take the moon's angle around its planet from JPL's POSITIONS
    themselves (asked of Horizons around the planet's centre:
    horizons-orbital-mechanics, A Period Depends on Its Centre), in the
    orbit's own plane, at a step under a quarter of an orbit, so whole
    turns count without ambiguity. The survey used each night's fitted
    angles only because that was what was stored.
  - Earn the printed digits from TWO HALVES of the span agreeing, not
    from the fit's error: the misfit is periodic, not random (Phobos's
    two halves both sit above its whole).
  The span and the step are METHOD: say each in one line, and write the
  measure into horizons-orbital-mechanics in one bump.
- THE CHECK THAT CAN FAIL: agree with the survey's once-around figures
  within these limits (the review's, from each figure's fit error and
  its two halves), in days: Io 1.769138 within 0.00002; Phobos 0.318928
  within 0.00004; Deimos 1.262439 within 0.00005; the Moon 27.318974
  within 0.06; Titan 15.946840 within 0.015; Charon 6.387223 within
  0.00001. A last digit that differs inside the limit is right. Plant
  one fault (the fitted period in place of the measured) and show it
  caught: the fitted period is 0.0022 days off for Io and 0.0002 for
  Phobos, both outside their limits.
- THE SENTENCE: P, in the orrery's hover wherever a moon's period
  prints; the trips counted are the measure's own. Run the test of
  section "Visitor words" on it before Tony sees it. The export carries
  the once-around period, its earned figures and the trip count, so the
  website prints the same sentence.
- L-536's yearly change (`year_change_days`): no longer what a moon's
  printed digits come from. Say what still reads it, by name; retire it
  for the moons only if nothing else does, else report.
- REPORT, by name, for every moon: the old printed period, the new, the
  trips measured, the two halves, the sentence. Stop.

## Part 2: Jupiter's eight on four figures (L-558, L-564)

- `position_accuracy.py`: the eight leave CLASS_ROW_NAMES; sentence F
  prints for no body.
- Io, Europa and Ganymede: sentence 8, as worded now ("JPL states no
  uncertainty for this position; the checks we could make put it well
  within four figures"). Their entry in CHECKED_NAMES is re-founded on
  THEIR check, which until now pointed at L-560's class evidence (the
  thesis family Tony ruled out): Morgado et al. (2022), "Milliarcsecond
  Astrometry for the Galilean Moons Using Stellar Occultations", AJ
  163:240, arXiv 2203.11711, in `papers/Morgado_2022_AJ_163_240.pdf`,
  Table 5, column O - C1 ("C1 is using ephemeris de440 and jup365"),
  events from its Tables 3 and 4. READ IT FROM THE FILE, and work each
  offset into km from JPL's Earth-to-Jupiter distance on that event's
  night (asked of Horizons; the coordinating session's 6.47 au was from
  memory and is not to be used). Write the check's citation and the
  five offsets, in mas and km, where CHECKED_NAMES records its checks.
  The check's limits, for the record: three moons; one or two nights
  each, 2016 to 2021; across the sky only; Jupiter's own position error
  is in it.
- Callisto, Metis, Adrastea, Amalthea and Thebe: sentence 5 ("...We have
  not yet read a source for how finely this position is known.").
  CALLISTO LEAVES CHECKED_NAMES.
- Sentence 8's second half is compressed and is NOT rewritten here: a
  plain version must say what each body's check was (the review
  rulings, section 3). Owed; name it in the records.
- `constants_new.py`: REMOVE the four rows FAYOLLE2025_IO_GANYMEDE_,
  FAYOLLE2025_EUROPA_, FAYOLLE2025_CALLISTO_ and
  DENK2026_INNER_JOVIAN_MOONS_POSITION_PLACE_KM (12:23), and everything
  that pins them: the export checker's pins by name
  (`test_constants_export.py`), the hover test's fixtures
  (`test_position_digits.py`). The "evidence" field of the export
  (schema 8) stays; say what still carries a kind, by name.
- `test_position_digits.py`: fixtures for the eight at four figures with
  their sentences; planted faults caught (a removed row still read; a
  class figure printed; Callisto given sentence 8).
- The export: name what changed in `data/constants_export.json` and
  `data/objects_export.json`.
- provenance-discipline, ONE BUMP: write the rule into Finding a body's
  evidence in the form the review gives (item 3), so the planets' DE430
  rows are not put in breach: A SOURCE DESCRIBES THE SOLUTION HORIZONS
  SERVES, OR AN OLDER ONE THAT THE SERVED SOLUTION IS DOCUMENTED TO BE NO
  WORSE THAN. Its two cases: the DE430 rows (older, DE440 documented no
  worse: kept, L-398); the thesis and jup365 (newer, the served one
  documented worse: refused, Dec 1). Bring Class evidence to it, and
  name Morgado as the Galilean check. Tony reinstalls; the next
  comparison clears it.
- Report, by name, what each of the eight now prints in the hover. Stop.

## Part 3: the watch on Horizons' solution

- The orrery's night (`orrery_maintenance_run.py --night`) records, for
  each moon, the solution Horizons names in its answer (for the eight,
  "jup365_merged" on Nov 30; Phobos and Deimos "mar099"), stored where
  the night keeps its records.
- A change flags in the night's title, as "JPL REFIT" does. The title's
  words are Tony's: propose them, and ask.
- THE FIRST RUN ALSO LISTS, for every accuracy row in `constants_new.py`,
  the solution its source describes beside the solution Horizons names
  for the bodies it serves, and reports any that differ, by name, with
  which case of the rule (Part 2) each falls under. Reported, not
  changed (the review, item 5).
- THE CHECK THAT CAN FAIL: a planted changed name raises the flag; an
  unchanged run does not.
- Report. Stop.

## Visitor words (Tony, 11:25 and 11:26)

- This build writes visitor words (P, and the eight's hover sentences),
  so it is the build that next touches them: one bump each of
  orrery-coding-conventions and interactive-exhibit, adding to "Hover
  text is written for the visitor" the three additions of the review
  rulings' last section: its reach by name (every word a visitor
  reads); the packed clause as a third kind of compression; and the
  test run before Tony sees a draft (one thing per sentence; who does
  what said with a verb; every "it", "that" and "both" with its noun in
  the same sentence or the one before; a number followed by what it
  counts; a term not in everyday English explained where it first
  appears; then read as someone who has seen no other page).
- Run that test on P as the build fills it, and say the result.

## Then

- Pre-test (agentic-pre-test); the maintenance run green, its checks by
  name; Tier-1 = 0 on the push gate.
- FOUR SKILL BUMPS, one each: horizons-orbital-mechanics,
  provenance-discipline, orrery-coding-conventions, interactive-exhibit,
  by the binding rule's four steps. Tony reinstalls all four.
- At the close: the ledger and Where We Are, BUT FIRST ASK TONY WHICH
  SESSION WRITES THEM. L-536 (the once-around measure built; the yearly
  swing superseded), L-558 and L-564 (the eight on four figures, the
  rows removed, Morgado's check, the rule in its two cases), L-557
  (the talk's rulings 2a and 2b and the review rulings' Q, E2 and
  sentence 6, for Jupiter's website session), the road (order A), the
  handoff, his actions in one list.

## Out of scope, recorded, not chased

Jupiter's website session, by its own brief: the page's miss measured
one and two days on (the talk, 09:38); the box's two figures, Q as
ruled 11:15 (shown only when larger than the place the distance is
rounded to; the worse of the one- and two-day checks); panel line E2 as
ruled 11:26; sentence 6 as ruled 11:36; the panel's line naming
Morgado's check, to be drafted plainly and shown to Tony; an orbit
older than two days (the review: say so, no second figure); P on the
page; the eight entries. Sentence 8's plain rewrite. Saturn's fold.
L-567 (several element sets a day). L-562 (other distance printers).

## Skills this fires

horizons-orbital-mechanics (periods, centres; the measure's bump);
provenance-discipline (the rule's bump); orrery-coding-conventions and
interactive-exhibit (the visitor-words bumps); safe-file-editing;
agentic-pre-test; ledger-and-session-records for the close. Name each
with its version line.

## Start

1. Record the base (`git rev-parse HEAD`, `git ls-remote origin HEAD`,
   `git status`); stop if they disagree or the folder is behind a
   night's commit.
2. Read the three records above whole, this brief, L-536 and L-558's
   notes of Nov 30; the survey's script; Morgado's Table 5 from the
   file.
3. Say Part 1 in one sentence and wait for Tony's go-ahead.

Plain speech, one question per message. Commit and push are Tony's.

Brief written December 1, 2026 with Anthropic's Claude Opus 5.5.
