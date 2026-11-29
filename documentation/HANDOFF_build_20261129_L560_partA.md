<!-- Doc-Kind: hand | Handoff: the rule's build, Part A (L-560, a digit is earned): the orrery's hovers print by the rule; the check changed first and shown failing; Pluto's and Charon's row; provenance-discipline 2.40; the words file. A Claude Code build session; with Tony's three fixes of the evening. -->
# Handoff: the rule's build, Part A, the orrery (November 29, 2026)

Tony Quintanilla, PE | Claude Opus 5.5, a Claude Code build session | November 29, 2026

Built on orrery 32808d1db0ff78b3dd33999d7f5e409365f45d68 at
https://github.com/tonylquintanilla/palomas_orrery (branch main), equal
to GitHub and to Tony's folder at the start (`git rev-parse HEAD`, `git
ls-remote origin HEAD`, `git status`: only his run record copy
`WHERE_WE_ARE_11-29-26_0902_run_record.md` untracked), the brief's
revision of 08:55 in HEAD's history (commit 32808d1d, 08:59). Gallery
fe29932ff30bf0098bd5269a99cf6c3d94cdc0b6 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io, read live
and in his folder, clean; not edited. Pushed at: not yet (Tony's push).

Tony's local folders: orrery
C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
gallery
C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: BUILD (Claude Code, direct). Part A of
`documentation/COORD_L560_digit_is_earned_build_brief_20261128.md`.
Supersedes `HANDOFF_coord_20261128_brief_L560.md` as the place to start.

Skills read (the repository's copies): provenance-discipline 2.39, whole
(2.40 after this session); orrery-coding-conventions 1.16 (hover and
pipeline parts); safe-file-editing 1.15 (editing and encoding parts);
agentic-pre-test 1.4; ledger-and-session-records 1.25 (its records
parts).

## What was done (verified in this session unless marked)

- Tony's ruling at the start, on the bodies the rulings did not name:
  L-560's note of this session. One question, "Approve as recommended".
- The check first: `test_position_digits.py` rewritten to the rule and
  run on the old code: FAIL, 920 findings across all 37 cases, 11
  planted faults unplaceable; the classes and counts are on L-560's
  note. Then the code; then PASS, 25 of 25 planted faults by name.
- `position_accuracy.py` rewritten section by section (its fetching
  section untouched); `constants_new.py` gains
  `PLU060_PLUTO_CHARON_POSITION_PLACE_KM`; four call lines in
  `apsidal_markers.py` and `idealized_orbits.py`; a comment in
  `visualization_utils.py`.
- `test_orbit_markers.py` brought to the rule, shown failing on the old
  formatter (30 findings), then passing (12 of 12).
- provenance-discipline 2.40 at 1,512 lines; `DOCUMENT_CAPS.md` back to
  1512; `SKILL_HISTORIES.md` holds what moved; the manifest rewritten by
  skills_index.py; the words file brought to the seven rulings.
- The pre-test: every changed module compiles; the orrery's window from
  a throwaway copy ran until the timeout ended it (exit 124, no
  traceback); the copy removed. The live dispatch: the two checks run
  the hover function the static plot, the animation and the social
  export call, and the real orbit drawing; the dispatch counts hold.
- The maintenance run: orrery_maintenance_run.py, run twice from this folder. The first: 37
  of 37 gating checkers passed, the gate path at 0 Tier-1, but
  position_accuracy.py rose 0 to 3 (two strings printing a zero
  distance, and the speed's unit table); the table given its true
  derivation, the two zeros suppressed in
  data/provenance_exceptions.json as not claims. The second: 37 of 37
  passed, 0 TIER-1 on the gate path, whole tree 271 (as at HEAD's last
  run), no file's Tier-1 count rose; the export carries the PLU060
  row.

## The evening: three fixes before the push (verified in this session)

Tony's rulings of Nov 29, 12:12 to 14:12, quoted on L-560's note of Nov
29, after 14:12. Each check changed first and shown failing on the
afternoon's code (`test_position_digits.py` 222 problems,
`test_orbit_markers.py` 16 findings, classes and names on the note),
then passing (28 of 28 and 16 of 16 planted faults).
- A speed under 1 km/s: "The speed is shown to the metre per second;
  JPL states no uncertainty for it."
- No orrery hover prints "not shown": a figure JPL holds and the orrery
  did not get prints four figures, with "Shown to four figures: JPL's
  own uncertainty for this position is not yet included." and the
  speed's sentence to match. The orrery has no "answer that did not
  match", so that sentence has nowhere to print.
- A moon's Keplerian q and Q, an apsis marker's Keplerian distance and
  a mean orbit's q: three figures, with the build's sentence. Then, on
  Tony's "Yes" of 15:14 (L-560's note of 15:14), every Keplerian q and
  Q: the planets', asteroids' and comets' Keplerian periapsis and
  apoapsis markers, Xiangliu's, the hyperbolic paths' and the
  osculating orbits' (read as Keplerian), shown failing first
  (Mercury's Keplerian perihelion at eight figures; 51 problems), then
  passing (19 of 19).
- FOUND: `test_orbit_markers.py` had been blind to "distance" in lower
  case. Its digits judge read only lines with "Distance", "q =", "Q =",
  "Delta" or "Difference", so it had never judged "Keplerian distance"
  or "Actual distance" on the apsis markers; widened this session, and
  it now also scans the source for a Keplerian q or Q printed by the
  body's count.
- provenance-discipline 2.41, still 1,512 lines; the words file's
  "Before the push". GitHub moved to the night's 2ee8951c while this
  session worked; Tony's word: do not pull.
- The pre-test again (the window from a throwaway copy, exit 124, no
  traceback, the copy removed); the maintenance run again, after the
  records: 37 of 37 gating checkers passed, 0 TIER-1 on the gate path,
  whole tree 271, no file's Tier-1 count rose. After the 15:14 change,
  both again: the pre-test clean (exit 124), and 37 of 37 passed, 0
  TIER-1 on the gate path, whole tree 271, no file's count rose.
- GitHub moved again, to the night's c038134c (19:25 UTC); it changes
  only `data/nightly_run_record.json`, which this session did not touch.

## Not done here, by the brief

- Nothing marked OUT in section 3 was edited (the four other printers,
  the encounters, the website). Gallery Studio's and the converter's
  saved pictures keep their old digits until saved again (L-520).
- No live JPL query was made by the checks; the maintenance run's own
  live checks are its business. Tony's look is the render's test.

## For the next session to check

- The reinstall of provenance-discipline 2.41: compare, never on
  Tony's word.
- Part B's stop: the website's `data/constants_export.json` must carry
  `PLU060_PLUTO_CHARON_POSITION_PLACE_KM`. This session's maintenance
  run wrote the orrery's export; the orrery's night carries it on.
- Tony's words on the look, on L-560; the sentences the build wrote
  (Pluto's and Charon's; a speed finer than its floor; the Keplerian
  markers'; a slow speed not fetched) are his to keep or change.
- Part B reads what this build decided where the rulings were silent
  (L-560's note, "Readings the build made"), so both repositories say
  the same thing.

## Next

Tony's look at the ten hovers; commit, pull and push; the reinstall; Part B
once the website carries the row; then Jupiter's fold (L-558).

## Tony's actions, in one list

- (do) Look at the ten hovers the report lists, in the orrery.
- (do) In GitHub Desktop, orrery: Commit the changed files; Pull origin
  (the night of 2ee8951c); Push origin.
- (do) Reinstall provenance-discipline to your account from the
  repository's `skills/provenance-discipline/SKILL.md` (2.41).
- (decide) Keep or change the sentences the build wrote.

Written November 2026 with Anthropic's Claude Opus 5.5.
