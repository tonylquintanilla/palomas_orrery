<!-- Doc-Kind: hand | The plan for taking BepiColombo's path cut off after JPL's refit (L-554 (BepiColombo's path cut)), Part 1 of documentation/COORD_L554_refit_brief_20261210.md: what reads the cut, what each does after, how the moved checks keep the power to fail, the plan remade from JPL, the pushes' order. Read-only; no edit. Communication; written once. -->
# Plan: BepiColombo's refit, the cut comes off (L-554 (BepiColombo's path cut))

Built on orrery 8f83d82a4f19050e22a24b4e021a191a1fef15d4 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website dcda17c53ab6911bdd4dd165af804b13b0f46c96 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read 2026-12-10, about 11:50 Chicago, in Tony's folders.

Type: PLAN, Part 1 of `documentation/COORD_L554_refit_brief_20261210.md`.
A Claude Code session through the python_work door, Claude Opus 5.5. No
file in either repository was edited; this report is the one file
written. One measure was made on a throwaway copy outside both folders
(the plan, below).

## In one paragraph

JPL's new path for BepiColombo shows the 75-hour orbit ESA reported, so
the reason for the cut is gone and the cut can come off. Taking it off
is four fields and their comment block in the orrery's object list, the
plan made again from JPL (the arrival at Mercury comes back), and a
handful of comments. Nothing in either repository goes red the night
the cut is gone, as far as reading the code shows (WRONG, corrected
2026-12-10 evening: the website's night measured on a throwaway copy
goes red at the objects mirror, which refuses to delete the two notes;
see "Before the build" at the end); but two checks would
quietly keep holding BepiColombo's retired words as if they were live
(the walk's section 43 and, in its examples, the figures check). The
plan moves both onto a planted stand-in. The website half goes first,
then the orrery; the website shows the whole path from the first
website night after the orrery push.

## The start

- Bases. Orrery 8f83d82a = GitHub; website dcda17c5 = GitHub; both the
  commits the brief names. The website folder is clean. The orrery
  folder holds one file not in git: the brief itself,
  `documentation/COORD_L554_refit_brief_20261210.md`, which Tony named
  to this session; named here, not a stop.
- Skills read, the repository's copies, in the parts the job fires:
  horizons-orbital-mechanics 1.24 (How a Path's Events Are Found, whole,
  with its JPL REFIT line, 737); gallery-cache-builder 1.27 (A config
  change is not deployed until the cache is rebuilt; A Spacecraft Is
  Fetched by Its Plan; A Capture Craft's Box Never Claims Less Than Its
  Miss); interactive-exhibit 1.50 (Provenance is part of the build; the
  walks paragraph); provenance-discipline 2.43 (A Cross-Check Retires
  With Its Value or Its Citation; Examples Go Stale Like Values);
  orrery-coding-conventions 1.17 (the six consumers, Field Notes).
  agentic-pre-test 1.4 and safe-file-editing 1.16 govern the build and
  are read whole at Part 2's start, before any edit.
- JPL read live, 2026-12-10, through `horizons.api` from this shell (the
  answer stamped "Thu Dec 10 09:59:56 2026 Pasadena"), record -121
  around Mercury (`CENTER='500@199'`, elements, a point a day, 21
  November 2026 to 10 April 2027):
  - "Revised: Dec 08, 2026"; "Trajectory for MPO from ESA. Data fit
    through 2026-Dec-07, prediction thereafter."
  - one path file: `bc_mpo_fcp_00250_20181020_20270411_v01`, 2018-Oct-20
    02:14 to 2027-Apr-10 23:59 TDB.
  - the period around Mercury, JPL's PR in seconds divided by 3,600 here:
    318.5 hours on 21 November (the day of the entry burn, the orbit not
    yet closed); 74.5 to 75.0 hours from 22 to 27 November; then 28.8
    (28 Nov to 1 Dec), 18.5 (2 to 4 Dec), 12.9 (5 to 7 Dec), 9.3 (8 to
    13 Dec), 8.3 (14 Dec to 9 Jan), and on down by steps to 2.36 hours
    from 5 March 2027 to the path's end.
  - THE BRIEF'S STOP TEST PASSES: after 21 November JPL's path shows an
    orbit near 75 hours, the one ESA reported. The reason for the cut
    no longer holds. The brief's figures agree with these (its 4-day
    step skipped the 12.9 hours of 5 to 7 December).
- No sentence of the brief was found to disagree with the code. The
  places it names are where it says: the entry at
  `celestial_objects.py` 1321 to 1376; `current_cuts` and `cut_state` in
  `horizons_check.py`; `INTERACTIVE_AS_BUILT.md` 1479 to 1517;
  `CACHE_BUILDER_AS_BUILT.md` 479 and 499.

## The six consumers of position data, and what taking the cut off does to each

Named by orrery-coding-conventions (Field Notes):

| Consumer | Where | What it does after |
|---|---|---|
| Static plot | `plot_objects`, `palomas_orrery.py` | `path_drawing.last_day` returns None for an entry with no `mission_end` and no `path_cutoff`, so BepiColombo is drawn as any flying craft: the plan's whole path, solid to the day shown and dashed after, the marker where JPL puts it that day. The console stops printing PATH CUT for it. |
| Animation | `animate_objects`, `palomas_orrery.py` | The same `last_day` / `marker_moment`: frames past 17 November place the marker on JPL's path, not held at the cut. |
| Social export | `export_social_view`, `palomas_orrery.py` | Renders what the static plot drew; follows it. |
| Gallery curation | `tools/gallery_studio.py`, website | Reads saved orrery plots; reads no cut. A plot saved before the push keeps its cut drawing until saved again. |
| JSON conversion | `tools/json_converter.py`, website | The same: converts what was saved. |
| Website rooms | `tools/gallery_cache_builder.py` -> `gallery/assembler/` -> `interactive.html` | The mirror copies the export with no `cutoff_note`, no `end_note`, and the plan with its arrival; the builder fetches the path again whole by the new plan (span to JPL's end), and the arrival makes BepiColombo a capture craft again (fine points, its own self-test); the page's `solarSystemPathCut` is false for it, so its box is a flying craft's. |

## Every place that reads BepiColombo's cut or its sentences

"Live" means it reads the live object list (the orrery's
`celestial_objects.py`, or the website's served config or cache).
"Red that night" means: goes red on the first night the cut is gone,
with nothing else changed.

| Place | Live? | Red that night? | What it does after, and what the build does |
|---|---|---|---|
| The entry, `celestial_objects.py` 1330 to 1376 | -- | -- | The four fields and their comment block come off together. A "Module updated" line records it. The old comments on JPL's 2027-04 end above it are left as they are. |
| `horizons_check.py` (`current_cuts`, `cut_state`) | yes | no | Holds no cut: BepiColombo's sheet goes back to the 30-day round. The verdict line carries no JPL REFIT, so the night's title has none. Two comment passages (183, 693 to 701) say BepiColombo's cut is current: reworded to say it was the first and came off at JPL's refit of 2026-12-07. |
| `check_horizons_confirmations.py` (`cut_lines`) | yes | no | No "path cut" lines; its row reads "...; 0 cut path(s) held to JPL's sheet". Its docstring line 49, the same rewording. |
| `data/spacecraft_sheets.json`, -121's `cut` record | written by the night | no | Stays as last read (fit 2026-12-07, file `_00250_`, read 2026-12-10): the night rewrites a sheet's record from the old one and adds `cut` only for a cut craft, so it never removes it. Nothing reads it once no cut names -121. Recommended: leave it, a true record of the last read. |
| `path_plan.py` (`path_stop`) | yes | no | FAR_STOP again; the span runs to JPL's end. The plan's inputs lose `path_cutoff`, so the plan is made again at once (measured below). |
| `path_drawing.py` (`last_day`, `marker_moment`, `console_word`) | yes | no | None for BepiColombo. Docstring lines 321 to 322 and 345 say BepiColombo's cut is current: reworded. |
| `palomas_orrery.py` | -- | no | Its "Module updated" line of Nov 25 is history and stays. |
| `export_objects.py`, the export | yes | no | Writes no `cutoff_note` or `end_note` for BepiColombo, and the new plan. `cutoff_file` never left the orrery. |
| The orrery's `test_horizons_check.py`, section 9 | no | no | Plants its own entry (`CUT_ENTRY`) and JPL's text as read 2026-11-25 into a temporary folder; never reads the live list. Unchanged. |
| `test_path_drawing.py`, check 6c | no | no | A planted dict with BepiColombo's day. Unchanged. |
| `test_path_plan.py`, check 21 | no | no | Made-up entries ("flown", id -121, cut 2026-11-17). Unchanged. |
| `test_objects_export.py` | no | no | Planted notes on Mars. Unchanged. |
| Website mirror, `tools/mirror_objects.py` | yes | YES (corrected 2026-12-10 evening; this row first said "no", read from the code, not measured) | Refuses: "bepicolombo.end_note: the export serves none and the config holds ...; a person decides", the same for `cutoff_note`, OBJECTS MIRROR: FAIL, and the night stops red before the builder (measured; "Before the build" below). Its docstring lines 75 to 82 name BepiColombo's cut as current: reworded. |
| The page, `interactive.html` (`solarSystemPathCut`, `CUT_PATH_WORDS`, `CUT_SOURCE_WORDS`) | yes | no | The machinery stays: no craft uses it until the next cut. Comments at 569 to 575, 4142 to 4146 and 4854 to 4856 say BepiColombo's cut is current: reworded. No code changes. |
| The walk, section 42 (`pastPathEnd`) | yes | no | Chooses BepiColombo again when it is flying and uncut (`flying.indexOf("bepicolombo")`), as it did before the cut; that is the craft it was built on. Its path ends 2027-04-10, after the window's end (2027-03-08 today), so its "past the end of JPL's path" words are still planted, not served. Unchanged. |
| The walk, section 43 (`pathCut`) | yes | NO, and that is the fault | Finds no served cut, so it plants one on BepiColombo with the seven sentences as literals and a fixed end of 17 November 2026, 00:01 UTC, beside the live list. It would pass every night, holding retired words as if they were BepiColombo's. Moved to a stand-in: below. |
| The figures check, `missionEndIssue` and `endsAfterWindow` | yes (the served config) | no | BepiColombo serves no notes, so neither rule meets it. Their worked cases are made-up literals and read nothing live, but two of them are BepiColombo's day and sentence, with a comment "BepiColombo's ... is read as cut". Relabelled as a made-up craft: below. |
| The figures check, last served point = span's last day | yes | not on the night | Red on a copy where the config is mirrored and the cache not rebuilt (its last served point, 17 November, is not its span's new last day, 10 April 2027), right until the rebuild, as on Nov 26 the other way; the night does both in order. |
| `tools/test_curve_error.py` (`capture_craft`, `hold_captures`) | yes | not on the night | Picks BepiColombo again (the arrival's stretch meets the window). At night it is held to JPL's in-between points the build wrote. On a copy with the config mirrored and the cache not rebuilt it is red by name, "in a capture inside the window and served no fine points", right until the rebuild. No count of capture craft is pinned. |
| The builder's offline suite (`FIXED_NOW` 2026-07-09) | yes (the config) | expected no | It passed with BepiColombo's arrival in the plan before the cut ("PASS (631 checks, 0 failures)" on the unmodified copy, L-554's note of Nov 25); with the notes gone, the two L-553 cases that went red on Nov 26 have nothing to meet. An expectation from reading, to be shown: it runs in Part 2 on the copy with both halves. |
| The builder, `process_capture`, `fetch_path_revised` | yes | no | Reads JPL's fit sentence for BepiColombo again each night and prints it in the night's record. |
| `INTERACTIVE_AS_BUILT.md` 1479 to 1517 | -- | As-built names row | Section replaced (below). |
| `CACHE_BUILDER_AS_BUILT.md` 479, 499 | -- | -- | Both describe BepiColombo as a capture craft, true again. 479's 13,138 is the measure of 2026-11-24, dated. No change. |
| Skills | -- | -- | One line names the cut as current: horizons-orbital-mechanics 737 (proposed below). gallery-cache-builder names BepiColombo as a capture craft and as riding Mercury's perihelion of 2027-02-06: true again. |
| Where We Are | -- | -- | Its (do) for JPL REFIT comes off; BepiColombo's arrival encounter, L-529 (guided encounters), is unblocked. |

SENTENCE 4, "It entered orbit around Mercury on 21 November 2026."
The words file left open "whether it stays in the box is asked then".
The brief says it goes, and the code agrees: an `end_note` on a craft
with no `mission_end` and no `cutoff_note` is red in the website's
figures check ("it serves an end_note with no mission_end and no
cutoff_note") and is outside the orrery's rule for `end_note` (an ended
craft that flew on). Keeping it would need a new rule. The arrival is
in the plan again, and its encounter (L-529 (guided encounters)) is
where the room will tell it. So it goes with the other three.

## Section 43 and the figures check: how each keeps the power to fail

THE WALK'S SECTION 43. Its job is the page's machinery for a craft
still flying whose path is cut: the opening note, the end note after
it, the distance "on the last day drawn", "Its path is solid all the
way ..." with its dates, and the source line ending ", as far as JPL's
data is fitted". That machinery stays, so the section stays, but it
stops naming BepiColombo:

- It plants the cut on a STAND-IN: the first craft in the payload with
  no `mission_end` and no `cutoff_note` whose flown and predicted parts
  are both served (the same test section 42 uses). No craft is named in
  the logic.
- The cut's day comes from the payload, not a fixed date: the stand-in's
  last flown point, today's point, on the payload's own clock. So the
  class L-554 recorded on Nov 26 (a fixed clock meeting the live list)
  no longer applies to it.
- Its words: sentences 5, 6 and 7 are the page's own words for any cut
  craft (`ENDED_EARLY_DISTANCE_WORDS`, `CUT_PATH_WORDS`,
  `CUT_SOURCE_WORDS`), approved by Tony on Nov 25 for that use; they
  stay literal in the walk, the dates in sentence 6 worked out from the
  payload. Sentences 1 to 4 were BepiColombo's and leave the walk. In
  their place the walk plants two notes of its own, marked as planted
  (for example "PLANTED BY THE WALK: the path is drawn to <day>." and
  "PLANTED BY THE WALK: an end note."), and checks they open the box in
  that order. They are never served and no visitor sees them, so they
  are the walk's test text, not words for Tony to approve.
- If the payload serves a real cut craft (the next one), the section
  also reads its box as served: its own served `cutoff_note` and
  `end_note` open it, sentences 5 to 7 follow. Read from the payload,
  never literal.
- It keeps the power to fail: with the walk's planted page as its third
  argument (the page before L-554) it must fail, as today; and it will
  be shown failing on a page planted with `CUT_PATH_WORDS` emptied.

THE FIGURES CHECK. Its worked cases already read nothing live. Two of
them use BepiColombo's day and sentence, and the comment above
`endsAfterWindow` says the builder's suite meets BepiColombo's cut. The
cases stay as they are in what they test; their text becomes a made-up
craft's ("The path is drawn to 3 March 2031."), so the file no longer
teaches the retired state as current (provenance-discipline, Examples
Go Stale Like Values). Each case shown failing first on its planted
rule, as now.

## The plan, remade from JPL's new path

Measured, not estimated: `path_plan.run` against JPL, today, on a
throwaway folder outside both repositories holding a copy of
`celestial_objects.py` with the four fields and their comments taken
off, and copies of `data/path_plans.json`,
`data/horizons_solutions.json` and `data/small_body_solutions.json`.
Tony's folder was not written. ("BepiColombo: planned, 35 event(s);
saved", 225 seconds.)

- SPAN: 2018-10-21 to 2027-04-10, JPL's end (today's plan: to
  2026-11-17). Made 2026-12-10.
- EVENTS: 35 (today's plan: 33). 24 passes of the Sun, 10 flybys, 1
  arrival. Every one of today's 33 is kept, at the same minute. Two
  come back:
  - the ARRIVAL at Mercury, 2026-11-21 18:44 TDB, 3,071 km from
    Mercury's centre, its window 17:21 to 20:06 at a 1-minute step,
    `stays` true (no departure: the craft stays to JPL's end). The
    plan before the cut had 18:48 on the older path.
  - the pass of the Sun riding Mercury's perihelion, 2027-02-06 05:18
    TDB, 45,994,290 km, window 2026-12-14 to 2027-04-01 at 6 hours.
- So the count is back to the 35 of the plan before the cut (L-554's
  close report), with the arrival 4 minutes earlier on JPL's new path.
- In Part 2 the plan is made by the orrery's maintenance run in Tony's
  folder, and its count is read again against these figures.

## The capture craft's fine points

- WHO: the arrival back in the plan, whose stretch meets the window
  (2026-09-13 to 2027-03-08, today's served window: JD 2461296.78 to
  2461472.72 in `data/solar-system/coverage_index.json` at dcda17c5;
  corrected 2026-12-10 on Tony's word, the first version of this report
  having converted those two numbers by hand, wrongly, as 2026-10-04 to
  2027-03-29), makes BepiColombo
  a capture craft again, by the plan, not by name.
- WHAT THE NIGHT FETCHES: the whole path again by the new plan (a new
  plan is fetched whole), then the fine layer. Today's served file is
  1,426 points, 108 KB, to 2026-11-17 00:01.
- THE SHRINK GATE'S WARNING, to expect and not a fault: "shrink gate:
  bepicolombo fetched again by a new path plan; held out of the count
  (old 1426, new <n>)", as on Nov 27 (old 1521, new 1426) the other way.
- L-538's FIGURES: the measure of 2026-11-24 put BepiColombo's fine
  layer for the whole window at 13,138 points against the limit of
  3,000 (`CAPTURE_FINE_LIMIT`), so it was served in the band around
  today. JPL's new path loops in 8.3 hours through December and
  tightens to 2.4 hours by March, inside the window; how fine its band
  must be on that path is not known until the builder measures it. Not
  measured here: the builder's own rebuild on the copy in
  Part 2 measures it, and the report gives its count, its shape, its
  step, `no_figure_days` and the self-test. If a day fails at the
  1-minute floor, the craft is served last-good and prints no distance
  that day (L-553); that would come to Tony, as the skill says.
- The window reaches the end of JPL's path about 2027-01-12, from then
  on `capture_end_days` holds the last two days to no figure, as
  `CACHE_BUILDER_AS_BUILT.md` 499 says.

## Tony's two pushes, and what a visitor sees

1. THE WEBSITE FIRST: the walk's section 43 on its stand-in, the
   figures check's relabelled cases, the page's comments, the mirror's
   docstring, `INTERACTIVE_AS_BUILT.md`. None of it changes what a
   visitor sees, and each check passes on both states of the data, the
   cut served (BepiColombo excluded from the stand-in by having a
   `cutoff_note`) and the cut gone. So the night between the pushes is
   green and the site unchanged: BepiColombo stops at 17 November with
   its seven sentences, three of them now untrue: sentence 1 (the path
  drawn to 17 November, "the last day JPL's path is fitted to data";
  JPL now fits to 7 December), sentence 2 ("JPL calls its path after
  that day a prediction"; JPL's data now runs past it) and sentence 3
  ("JPL's prediction still shows the planned orbit"; it now shows the
  75-hour one). Corrected 2026-12-10 on Tony's word; the first version
  of this report said one.
2. THEN THE ORRERY: the entry, the plan made again (by this session's
   maintenance run, so `data/path_plans.json` and the export are in the
   push), the comments, the skill line, the records.
3. THE FIRST WEBSITE NIGHT AFTER THE ORRERY PUSH pulls the export,
   mirrors it, rebuilds the cache and serves the whole path: the
   scheduled one at 08:17 UTC (2:17 Chicago; GitHub often starts it
   hours late, and 12:17 UTC is the backstop), or one Tony starts by
   hand from the dashboard. From then BepiColombo is drawn to 10 April 2027,
   solid to the day shown and dashed after, its marker where JPL puts
   it, its box a flying craft's. The orrery's own night (07:17 UTC) adds
   nothing for this: the push already carries the export.
4. NOT CHECKED UNTIL the whole website night has run on a throwaway copy
   holding both halves and the cache rebuilt from JPL (the lesson of
   Nov 26). That run is Part 2's, before the report.

## Planted cases added or moved

| Case | Where it runs | Shown failing on |
|---|---|---|
| Walk 43, the stand-in planted with a cut on the payload's day | the walk, each gallery run, day and night | the walk's planted page (before L-554), as today; a page with `CUT_PATH_WORDS` emptied |
| Walk 43, a served cut read as served | the same, when a cut is served | (no cut served today; held by the stand-in until one is) |
| Figures check, `missionEndIssue` and `endsAfterWindow` worked cases, relabelled | the figures check, each gallery run | each rule planted as before, as today |

No orrery case is added or moved: sections 9, 6c and 21 already plant
their own cut and never read the live list. Each is run in Part 2 with
its count.

## Part 2's edits, file by file (on the go-ahead)

Orrery:
- `celestial_objects.py`: the four fields and their comment block off;
  a "Module updated" line.
- `horizons_check.py`, `check_horizons_confirmations.py`,
  `path_drawing.py`: comments and docstrings only, the cut said to have
  been BepiColombo's until JPL's refit.
- `data/path_plans.json` and `data/objects_export.json`: written by the
  maintenance run, not by hand.
- `skills/horizons-orbital-mechanics/SKILL.md` line 737, proposed (the
  skill is at its cap of 904 lines; this changes one line, adds none):
  "(L-554, BepiColombo 2026-11-17 to JPL's refit of 2026-12-07, taken
  off 2026-12-<day>; none now; JPL REFIT, horizons_check.cut_state);"
  and the version line. Not written until the go-ahead.
- Records: L-554's note, Where We Are by section.

Website:
- `tools/headless/walk_solar_system_drawer.js`: section 43 on its
  stand-in; its comment.
- `documentation/smoke_solar_system_figures.js`: the worked cases'
  text and the comment.
- `interactive.html`: comments only.
- `tools/mirror_objects.py`: docstring only.
- `INTERACTIVE_AS_BUILT.md`: CUT BY THE ORRERY replaced, the cut
  described for any craft, BepiColombo's as its history in one
  sentence, and section 43 as built.

## Checks in Part 2

Both maintenance runs whole; the orrery's path-plan, path-drawing,
horizons-check and export suites, the mirror's, the builder's offline
suite and the walks, each with its count; the website's night whole on
a throwaway copy with the orrery's new export pulled and the cache
rebuilt from JPL, its count and every row not PASS; agentic-pre-test on
a throwaway copy.

Known before the build, not caused by it: the same plan run printed
"JPL ZEROS (parker_solar_probe): JPL gave days that are not positions;
each previous plan kept as it was" (19 of 164 weekly samples, 2026-11-24
to 2027-03-30), today's L-582 (Parker's zeros) watch. The maintenance
run's Path plan row will carry it at the base and after.

## Close (owed at Part 2's end)

L-554's note (what changed, the moved checks by name, what is owed; the
item stays open for a night on GitHub, Tony's phone look, and the
predicted-path sentence). Its Tony-action (decide), the source line of
a cut craft on a day before its cut, has no case now: for Tony to
retire. Where We Are: the JPL REFIT (do) off; L-529's arrival encounter
unblocked.

Written December 10, 2026 with Anthropic's Claude Opus 5.5.

## Before the build: Tony's four checks (2026-12-10, evening)

Tony's go-ahead of 2026-12-10 added four checks before any edit. Each
was run on a throwaway copy outside both folders (the scratchpad's
`web`, `web2` to `web4`, `orr`); nothing in either folder was edited
but this report. The copies fed the website's night the orrery's export
made from the orrery with the cut off and the plan made again (`orr`,
by `export_objects.py`; only BepiColombo's entry differs from today's
export), through a shim outside the copy that replaced the pulled
export after the real pull, so the night's gate saw no changed tool.

1. THE WHOLE NIGHT, BOTH HALVES. `daily_run.py --night` on the copy:
   RED, at the pulls: "1 of 5 FAILED -- Objects mirror". The mirror
   refuses to remove `end_note` and `cutoff_note` when the export serves
   none ("a person decides", its rule for any field), so the builder
   never runs. A real night after the orrery push would do the same,
   every night, and the site would keep serving the cut and its seven
   sentences. Only the mirror writes those two fields (`INSERTED`);
   `store_writer.py` cannot. STOPPED HERE, for Tony's word.
   Then, to measure the rest, the two notes were taken off the copy's
   config by hand (the copy only) and the night run again: CLEAN, 55 of
   55 gating checkers, 155 served files changed. BepiColombo:
   - its path served whole, 21 October 2018 to 10 April 2027, 1,905
     points, 147 KB; the shrink gate's line as expected, "bepicolombo
     fetched again by a new path plan; held out of the count (old 1426,
     new 1503)";
   - a capture craft by Mercury since 2026-11-21, shape BAND: "its fine
     points across the window would pass 3000 (7855 projected this
     round)"; the band 2026-12-09 to 2026-12-13 at 15 minutes (4 days),
     every other day of the span (105, 2026-11-21 to 2027-03-09) a point
     a day, the loop's reach served on 105 days (3,938 to 66,528 km);
   - `no_figure_days`: none; `last_good`: false; 16 questions, 19.8 s;
   - JPL's check: 4,242 check minutes, 0 over; 488 points held out, 0
     over; worst 0.637 of the figure;
   - the curve error row's self-test: "1061 of 1061 check points moved
     by ten times the figure, each caught; thinned to a point a day, 6
     figure(s) smaller than their miss; its reach taken away, 88 outside
     the band";
   - its box, read by booting the room on the copy: a flying craft's,
     "Its path is solid where it has already flown, and dashed where
     JPL's predicted path takes it next, as far as 10 April 2027.", its
     source line "... to 10 April 2027 UTC, as far as JPL's data runs".
   Held that night: Parker Solar Probe, already held in today's served
   state (JPL's zero positions, L-581/L-582), not from this build.

2. A HELD FIRST NIGHT. A fresh copy, the notes taken off by hand as
   above, every JPL question for -121 made to fail in the builder
   (astroquery's `HorizonsClass.vectors_async` and `elements_async`,
   patched outside the copy). The night: CLEAN, green, its title naming
   "HELD BepiColombo since 2026-12-10: JPL did not answer its fetch".
   What is served is NOT the cut path to 17 November: the raw archive's
   1,426 points to 2026-11-17 joined with the craft's saved fine layer
   made 2026-11-25 21:50 UTC (from JPL's file of that time, the 58-hour orbit
   that did not happen), 1,733 points to 2027-02-23, no distance from
   2027-02-23 to 2027-03-09. What a visitor reads, the box booted on the
   copy at 2026-12-10 21:44 UTC:
       BepiColombo
       * 0.442 au from the Sun (66.1 million km)
       * This distance is rounded to how far this page's working-out
         between JPL's points may be off at the minute shown.
       * Its path is solid where it has already flown, and dashed where
         JPL's predicted path takes it next, as far as 23 February 2027.
       * Its path covers the mission's own dates, ...
     source: "... from 21 October 2018 UTC to 23 February 2027 UTC, as
     far as JPL's data runs, retrieved 10 December 2026 UTC."
   FALSE: JPL's data runs to 10 April 2027, and the dashed part is JPL's
   old prediction, not its predicted path. No sentence says it is held:
   a hold whose orbit's date is not served prints none
   (`SolarSystemFigures.heldLine`; INTERACTIVE_AS_BUILT.md, "A hold whose
   orbit's date is not served prints no sentence"), and a path has no
   orbit date. The same is true tonight of Parker, held on the live site.
   PROPOSED, the smallest answer (waits for Tony's word): a held path
   craft gets the held sentence with the day its served path was
   fetched from JPL (served by the builder with the hold; for this case
   the saved fine layer's `made`, 2026-11-25 21:50 UTC, read from the raw
   archive), in words for Tony to approve, e.g. "BepiColombo is drawn
   from the last path JPL gave this page, on 25 November 2026; JPL has
   not answered since." Nothing else
   in the box changes. It covers Parker as well.

3. THE WINDOW. The dates were read from `coverage_index.json` at
   dcda17c5 as JD 2461296.78 to 2461472.72 and converted by hand,
   wrongly. Tony's 2026-09-13 to 2027-03-08 is right, by a conversion
   run this evening; corrected above (the capture section and the walk's
   row).

4. SECTION 43, "READ AS SERVED". The drawer walk on a copy of today's
   payload (BepiColombo's cut served): "43: bepicolombo cut at 17
   November 2026 (as served) ... yes", PASS 413 checks. With one word of
   the served `cutoff_note` changed on the copy ("75-hour" to "76-hour"):
   FAIL 1 of 413, "43: bepicolombo, cut at JPL's fit date and shown past
   it (as served), does not read the seven approved sentences in order".
   The build makes the stand-in's planted notes go into the payload and
   be read back by the same code as a served cut, so no branch is left
   that nothing runs (Tony's "better").

Also corrected above: sentences 1, 2 and 3 are all untrue since JPL's
refit, not only the third.
