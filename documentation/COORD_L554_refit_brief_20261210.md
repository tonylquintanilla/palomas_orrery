<!-- Doc-Kind: hand | Brief for BepiColombo's refit (L-554 (BepiColombo's path cut)), written by the coordinating session of Dec 10 2026 (Claude Opus 5.5): JPL has fitted BepiColombo's path again; the cut and its words come off the entry together; plan first, both repositories. No code. -->
# Brief: BepiColombo's refit, the cut comes off (L-554 (BepiColombo's path cut))

Built on orrery 8f83d82a4f19050e22a24b4e021a191a1fef15d4 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website dcda17c53ab6911bdd4dd165af804b13b0f46c96 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-10, about 09:35 Chicago. Every fact
below was read from those two commits unless it says otherwise.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: BRIEF for one Code session through the python_work door, both
repositories, the plan first. Written by a coordinating session (zero
code), Claude Opus 5.5.

## What this is, in one paragraph

BepiColombo's path has been drawn only to 17 November 2026, the last
day JPL's path was fitted to tracking, by Tony's ruling of Nov 25,
14:41: "Stay with JPL and 11/17 until refit." JPL has now refitted it.
The orrery's night of 2026-12-10 (commit e3d4c07, titled JPL REFIT)
read JPL's sheet for -121 and printed: "JPL's fit date changed from
2026-11-17 to 2026-12-07; JPL's path file changed from
bc_mpo_fcp_00243_20181020_20270411_v01 to
bc_mpo_fcp_00250_20181020_20270411_v01 (sheet read 2026-12-10); read
JPL's new path, then take the cut and its words off the entry"
(`data/nightly_run_record.json`). L-554's Gap says what follows: a
session reads JPL's new path and takes `path_cutoff`, `cutoff_file`,
`cutoff_note` and `end_note` off together.

WHY IT SHOULD NOT WAIT: the box today ends with "JPL's prediction
still shows the planned orbit." That sentence is now false.

## What this session read of JPL's new path (read again; do not cite this)

Read 2026-12-10 through a web-fetch tool that summarises the page, so
the figures below are a pointer, not a source. The Code session reads
JPL itself.
`https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND='-121'&EPHEM_TYPE=ELEMENTS&CENTER='500@199'&START_TIME='2026-11-22'&STOP_TIME='2027-01-10'&STEP_SIZE='4d'&OBJ_DATA=YES&CSV_FORMAT=YES`,
stamped "Thu Dec 10 07:32:40 2026 Pasadena":
- "Revised: Dec 08, 2026"; one file, `bc_mpo_fcp_00250_20181020_20270411_v01`;
  "Data fit through 2026-Dec-07, prediction thereafter."
- Osculating period around Mercury (PR, seconds), in hours as this
  session divided them: 74.8 (Nov 22), 74.5 (Nov 26), 28.8 (Nov 30),
  18.5 (Dec 4), 9.30 (Dec 8 and 12), 8.33 (Dec 16 to Jan 9).
- So JPL's path now starts on the orbit ESA reported (75 hours, not
  58) and follows a series of lowering burns; the step after Dec 12
  is past the fit date, a prediction.

## Start

1. The orrery's CLAUDE.md from its first step, then the gallery's.
   Both bases recorded; edits waiting in either folder beyond Tony's
   run record: say so and stop.
2. L-554, whole (its notes from 2026-11-25 to 11-28 and its Gap), and
   `documentation/WORDS_L554_path_cut_20261125.md`,
   `documentation/REPORT_L554_path_cut_close_20261125.md`,
   `documentation/COORD_L554_cut_in_the_suite_brief_20261126.md`.
3. Skills, each in the parts the job fires: horizons-orbital-mechanics
   (a spacecraft's path plan; its line on JPL REFIT, near line 737);
   gallery-cache-builder (a spacecraft fetched by its plan; a capture
   craft's fine points; the shrink gate; a config change is not
   deployed until the cache is rebuilt); interactive-exhibit (the
   box's served words; the walks); provenance-discipline (removing
   a typed day and its sources); orrery-coding-conventions (the six
   consumers of position data, mapped before any edit);
   agentic-pre-test; safe-file-editing.
4. JPL's sheet and path for -121, read live: the fit sentence, the
   file name, and the period around Mercury across 21 November to the
   path's end. If JPL's path after 21 November does NOT show an orbit
   near 75 hours, STOP and report: the reason for the cut would still
   hold.

IF A SENTENCE OF THIS BRIEF DISAGREES WITH THE CODE, SAY WHICH, AND
STOP. It was written from a reading of L-554 and these places, not a
run: BepiColombo's entry in `celestial_objects.py` (lines 1321 to
1376 at 8f83d82a); `horizons_check.py` (`current_cuts`, `cut_state`);
the website's `INTERACTIVE_AS_BUILT.md` (near 1485 and 1508) and
`CACHE_BUILDER_AS_BUILT.md` (near 479 and 499).

## The outcome

- BepiColombo is a flying craft with no cut. Its path is drawn from
  JPL's new file to the file's end, in the orrery's plot and in the
  website's room, its marker where JPL puts it on the day shown.
- The four fields are gone from the entry, together with the comment
  block that sources them. Nothing of the seven sentences is served.
  Its box reads as any flying craft's does today, word for word.
- The arrival at Mercury, 21 November, is back in its plan, and the
  website treats it as a capture craft again, as before the cut.
- No other body's box or path changes by a letter: Akatsuki's cut
  and its words, Juno, the ended missions, the craft past the end of
  JPL's path (the walk's section 42), every comet.
- The orrery's night: no JPL REFIT in its title; its Horizons row
  prints how many cut paths it held (zero flying ones), and the cut
  check is still seen to fail on its planted cases, which must not
  read BepiColombo's live entry.
- The website's night green on a copy holding both halves, with the
  rebuilt cache.

## The job, in two parts

**Part 1: the plan, before any edit.** One report, then stop.
- The six consumers of position data, each named, and what taking the
  cut off does to each.
- Every place that reads BepiColombo's cut or its sentences, by name,
  and what each does after. Known so far (L-554's notes): the drawer
  walk's section 43 plants BepiColombo's end at a fixed 17 November
  2026 beside the live list's cut and holds its seven sentences
  literally; the figures check's `endsAfterWindow` and its worked
  cases (BepiColombo's cut is one); `tools/test_curve_error.py`
  (`capture_craft`); the builder's offline suite at FIXED_NOW; the
  orrery's `test_horizons_check.py` section 9, `test_path_drawing.py`
  6c, `test_path_plan.py` 21; the skills and both as-built pages.
  For each: does it read the live list, and does it go red the night
  the cut is gone?
- Section 43 in particular: the cut machinery stays built with no
  flying craft using it. Propose how its check keeps the power to
  fail: a planted cut on a stand-in, not BepiColombo's live entry.
  The same for the figures check's worked case. Say if the walk then
  needs words of its own for a planted craft, and whose they are.
- The plan remade from JPL's new path: its span and its events, the
  arrival among them, counted.
- The capture craft's fine points: what the night fetches for
  BepiColombo again, the shrink gate's warning to expect, L-538's
  figures.
- The order of Tony's two pushes and what a visitor sees between
  them, and on which night the website shows the whole path. The
  lesson of Nov 26 holds: the build is not checked until the whole
  website night has run on a copy holding both halves and the
  rebuilt cache.
- The planted cases you add or move, by name, and where each runs.

**Part 2: the build, on the go-ahead.**
- The changes of the plan as accepted.
- Each moved check shown failing first, on a planted fault, then
  passing.
- The as-built pages in the same commit where they describe the cut
  or BepiColombo, the section replaced, not appended.
- A skill's line only where it names BepiColombo's cut as current,
  its text proposed in your report and not written until the
  go-ahead.
- agentic-pre-test, whole, on a throwaway copy before the report.

## Out of scope

- JPL's own sentence in the source line of a craft whose path is a
  prediction (ruled yes by Tony, Nov 28, 10:58; not built), and what
  figures a craft prints on a predicted part of its path (open,
  waits on L-560's spacecraft line). After this build BepiColombo's
  path past 7 December is a prediction, as it was past 17 November
  before the cut.
- The arrival's encounter and Mercury's features (L-529 (guided
  encounters)); Mio, released around 9 to 10 December, and orbiters
  in general (L-555).
- Removing the cut machinery itself: Akatsuki uses it, and the next
  cut will.

## Checks

- Both maintenance runs, whole: no row red that was green at the
  base; say what a red row reads, not only its colour.
- The website's night, whole, on a throwaway copy with the orrery's
  new export pulled and the cache rebuilt from JPL: its count and
  every row that is not PASS.
- The orrery's path-plan, path-drawing, horizons-check and export
  suites, the mirror's, the builder's offline suite and the walks,
  each with its count.
- The coordinating session runs the walk and the cut check on clean
  checkouts before Tony pushes.

## Close

- L-554: what changed, the moved checks by name, what is owed. It
  stays OPEN for a night on GitHub, Tony's phone look at
  BepiColombo's box and path, and the predicted-path sentence.
- L-554's Tony-action (decide), the source line of a cut craft on a
  day before its cut: say it no longer has a case, for Tony to retire.
- Where We Are by section, within its cap: the (do) for JPL REFIT
  comes off; BepiColombo's arrival encounter (L-529) is unblocked.
- The final report in the form the doors set, with the token count.
  Commit and push are Tony's, in the order your plan gives.
