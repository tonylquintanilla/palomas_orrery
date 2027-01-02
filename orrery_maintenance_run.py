"""orrery_maintenance_run.py -- L-188. One command, the whole
maintenance suite.

THE OTHER RUNNER
The gallery repo has its own, gallery_maintenance_run.py (L-236),
and it is a different program: six rows offline and two more under
--live, against the gallery's own files and the deployed site. The
two were both called maintenance_run.py until 2026-08-29, when that
cost this file three commits of not existing. Renamed under L-264.

RUN COMMAND
-----------
Open this file in VS Code and click Run. It takes no arguments.

    python orrery_maintenance_run.py

Run it after any edit session and before a push.

    python orrery_maintenance_run.py --night

The night set (L-485), which GitHub's computers run every night from
.github/workflows/nightly.yml; Tony does not need to run it. It runs
only the rows NIGHT_ROWS names -- the tools that write the data the
website pulls, and the checkers that gate those files -- and prints
every other row as skipped, with its reason. Its exit code is 0 only on
a clean night: every night checker passed; every night tool ran, a tool
that could not reach JPL being reported and not red (Tony's ruling R4);
nothing changed outside the night's allow-list, which is the night
tools' declared outputs and data/nightly_run_record.json; and every
changed file is ASCII. A clean night writes that record, which the
dashboard reads; a red night writes nothing and names every reason in
its last line, "NIGHT RUN: RED -- ...".

    python orrery_maintenance_run.py --night --ask-everything

The same night, fired by hand with the workflow's box "Ask JPL for
everything, not only what is due" ticked: the Horizons check runs with
--all, asking JPL about every entry, period and spacecraft sheet
whatever their dates, and may take up to ASK_EVERYTHING_SECONDS (it saves
only at its end). Nothing else about the night changes. Without --night
it runs nothing and says so.

WHAT IT DOES
------------
Runs the GENERATORS, then the CHECKERS, and prints one summary at
the end. Nothing stops on a failure -- every tool runs every time, so a
single pass shows the whole picture rather than the first problem in it.

The staleness report comes FIRST, before anything else runs. That
ordering is load-bearing: this runner runs provenance_scanner.py, so
asking afterwards whether the scanner is overdue would always read
fresh and the check could never fire. It is read off
data/provenance_history.json at the top, describing the state you
arrived in.

GENERATORS rewrite a file and are safe to run every time; running one
when nothing changed is a no-op. This runner REGENERATES by default
rather than offering a check-only mode, on Tony's ruling of 2026-08-12:
"a regenerate step may be missed." A tool that reports a stale atlas
without fixing it has only added a step. The output files are
fingerprinted before and after, so the summary says which ones actually
moved -- that is the regenerate-then-read-back half, and it is there
because generated documents went stale four separate times in one
evening while nothing noticed.

Constants export is a generator because the export has to follow the
store on every run: it writes data/constants_export.json, the file the
gallery reads instead of parsing constants_new.py (L-322 ruling 7).
Constants export check, among the checkers, then confirms the file
matches the store it was made from.

CHECKERS report a problem and inform the push call. They run last so
their verdict is the last thing on screen.

Constants change runs first among them: it reads the git diff for
constants_new.py and reports any value that moved without its provenance
moving too. It replaced 55 hand-pinned literals on 2026-08-12 and stores
no numbers of its own.

The worksheet checker sits just above the scanner. It opens the worksheet
each cross-check annotation names and reports whether that worksheet
records the check the annotation claims. It is REPORT-ONLY: it exits 0
whatever it finds, and exits 1 only when it could not run. Its one
summary line carries a denominator, so the number moves when something
moves; findings go to WORKSHEET_CHECK.md.

The scanner stays LAST deliberately. Its GATE PATH line -- the Tier-1
findings on what leaves the orrery, by name (L-414) -- is the number the
push call turns on, and a report-only tool printing after it pushes that
line up the screen.

WHAT IS DELIBERATELY NOT HERE
-----------------------------
dep_trace.py takes a module name and answers a question BEFORE an edit.
Different job, stays out (L-188, 2026-08-07).

add_docstrings.py modifies SOURCE CODE rather than a generated
document. Nothing in an automatic routine should edit code.

measure_animation_html.py needs a file argument.

Gallery-repo tools live in the other repo and are not reached from here.

OUTPUT
------
One line per tool while it runs, then a summary table. A tool that fails
gets its full output printed under the table, so the console stays
readable when everything passes and tells you what happened when it does
not. Nothing is written to a log file: the console output is the
artifact, and it is short enough to copy.

GATING AND REPORT-ONLY
----------------------
Every checker is pass/fail unless the CHECKERS table marks it
REPORT-ONLY: a problem makes it exit non-zero. Two are REPORT-ONLY --
worksheet_checker.py and provenance_scanner.py exit 0 whatever they find,
and exit 1 only when they could not run. The summary counts the gating
checkers in its headline, from the table itself, and quotes the two
report-only verdicts underneath. (This paragraph named the count until
2026-10-13; three sessions added rows that day and it fell behind, so
the number now lives only where the run counts it.)

Under the scanner's verdict the summary also names every file whose
Tier-1 rose since the scanner's previous run, read from the scanner's
own output; when it cannot read that, it says so (L-269).

The block quotes each tool's own note rather than restating it. A
restatement would be a second copy of a number, free to drift from the
first, and the whole point of the line is that it moves when the number
moves.

EXIT CODE
---------
0 when every checker passed, 1 when any failed. With --night, the night's
own verdict above. The generators do not
affect it -- a regenerated file is the normal case, not a problem.
Report-only tools take part: a non-zero exit from one of them means it
could not run, which is a failure and not a finding.

Role: devtool
Domain: dev_tools

Module created: August 2026 with Anthropic's Claude Opus 5.
Module updated: September 2026 with Anthropic's Claude Opus 5 (L-305: the
CHECKERS list gains test_status_lines.py, which enforces the Status Line
grammar on every constants_new.py row that carries one.)
Module updated: September 12, 2026 with Anthropic's Claude Opus 5 (L-324:
the CHECKERS list gains Row shape -- the same script run --shape-only --
so the row-shape guard reports its own numbers here instead of printing
them above another checker's verdict, where the dashboard never saw them.)
Module updated: September 12, 2026 with Anthropic's Claude Opus 5 (L-325:
the CHECKERS list gains Derived figures, which recomputes each derived
constant from the inputs it names and checks it against the figure it
declares -- the check that replaces a stored expression's automatic
recomputation.)
Module updated: September 16, 2026 with Anthropic's Claude Opus 5 (L-322:
GENERATORS gains Constants export, which writes data/constants_export.json
so the gallery reads the orrery's numbers without parsing its source.
CHECKERS gains Constants export check and Dimensions, and Derived figures
now judges each derived row's declared figure count (provenance-discipline
2.13, Rule 8) instead of recomputing two literals. The counts in this
docstring had drifted to four generators and eleven gating checkers;
they are six and sixteen.)
Module updated: September 23, 2026 with Anthropic's Claude Opus 5.5 (L-322
Stage D, patch D3: CHECKERS gains Earth pole of date,
test_earth_pole_of_date.py, which checks the pole-of-date geometry against
ERFA and the fallback without contacting Horizons.)
Module updated: September 25, 2026 with Anthropic's Claude Opus 5.5 (L-322
Stage D, patch D12: GENERATORS gains Exact rows report,
exact_rows_report.py, which writes EXACT_ROWS_PRINTED.md: every place the
orrery or the gallery prints an exact row of constants_new.py. It runs
before Document index, so README.md lists the report on the same run. A
generator row may now carry a fourth field, a verdict hint, as a checker
row does; its line is added to the row's note, so this report's summary
shows in the run instead of only in a file nobody opens.)
Module updated: September 27, 2026 with Anthropic's Claude Opus 5.5 (L-322
Stage D, patch D15: CHECKERS gains Exact rows by the count,
exact_rows_report.py --check, so a printed exact row with no print count,
or printed by a width of its own, fails the run; as a generator the same
script's exit code did not count. The gating count above said sixteen,
one behind since patch D3 added Earth pole of date; it is eighteen.)
Module updated: October 9, 2026 with Anthropic's Claude Opus 5.5 (L-414,
patch_L414_1_scanner_window_20261009.py: CHECKERS gains Scanner row run
(L-414), test_row_run.py, and the scanner's verdict hint reads its new
GATE PATH line instead of the whole-tree Tier-1 banner, so the summary
says whether the push gate holds and names what fails it. The counts
above had drifted again and are corrected in passing: eight generators,
not seven, since Objects export (L-395); twenty gating checkers before
this patch, not eighteen, since Objects export check and Skill headers;
twenty-one with it.)
Module updated: October 10, 2026 with Anthropic's Claude Opus 5.5 (L-421,
the inner Oort cloud: CHECKERS gains Hills cloud sampler (L-421),
test_hills_cloud_sampler.py, which plants a fault for each of the
sampler's three checks -- the frame, the reading of Fig. 3, the tilt --
before judging the real rows. Twenty-two gating checkers.)
Module updated: October 11, 2026 with Anthropic's Claude Opus 5.5 (L-421,
the website half: GENERATORS gains Drawings export, export_drawings.py,
which writes data/drawings/hills_cloud.json, the Hills cloud's dots for
the website to draw; CHECKERS gains Drawings export check,
test_drawings_export.py. Nine generators, twenty-three gating checkers.)
Module updated: October 12, 2026 with Anthropic's Claude Opus 5.5 (L-401,
build 1: CHECKERS gains Position digits (L-401), test_position_digits.py,
which builds the body hover offline and judges every distance and speed
line against the error it works out itself, after eleven planted faults
are each caught by name. Twenty-four gating checkers.)
Module updated: October 12, 2026 with Anthropic's Claude Opus 5.5 (L-431,
build 2, with L-401's second slice: CHECKERS gains Orbit markers (L-431,
L-401), test_orbit_markers.py, which runs the real orbit drawing offline
and judges each ellipse's centre, each marker's date and every printed
distance, after nine faults planted in copies of the real source are each
caught by name. Twenty-five gating checkers.)
Module updated: October 13, 2026 with Anthropic's Claude Opus 5.5 (L-437,
patch_L437_1_tier1_by_domain_20261013.py: the Provenance scanner row
quotes two lines, the GATE PATH verdict first and then the whole-tree
Tier-1 line with its domain split, so the split reaches the summary
without displacing the gate; a verdict hint may now be a tuple, read by
verdict_from(), and a line it names that the output lacks is said to be
missing. CHECKERS gains Domain Split, test_domain_split.py, which plants
six faults and shows each caught by a check that passes without it.
One more gating checker. The count under GATING AND REPORT-ONLY is not
edited here:
the dashboard-labels and L-425 patches also add rows beside this one,
and the patch that runs last restates it.)
Module updated: October 13, 2026 with Anthropic's Claude Opus 5.5 (L-269,
patch_L269_5_risen_files_20261013.py, Tony's run record of the same
day: the summary names, under the scanner's verdict, each file whose
Tier-1 rose since the scanner's previous run, read from the scanner's
output by scanner_risen_lines(), and says NOT READ when it cannot. The
whole-tree split is L-437's and is not repeated. CHECKERS gains
Maintenance report (L-269), test_maintenance_report.py, three faults
planted in copies of this file, each caught by name. GATING AND
REPORT-ONLY no longer names a count: the headline counts from the
table, and the paragraph's number had fallen behind.)
Module updated: October 13, 2026 with Anthropic's Claude Opus 5.5 (L-440:
CHECKERS gains Dashboard parity, test_dashboard_parity.py, which holds
every step of this run, the website's offline run and the Daily Run to
a dashboard button of the same name and script, and every card to its
short line, after nine planted faults are each caught. The run now counts
28 gating checkers.)
Module updated: October 14, 2026 with Anthropic's Claude Opus 5.5 (L-269,
patch_L269_6_windows_output_20261014.py: run_tool() turns a tool's
Windows line endings into plain ones before anything reads its output.
With a file's Tier-1 risen, the summary's rise line had printed NOT READ
on Tony's machine (his run record of 2026-10-13), because the reader's
pattern stopped at the carriage return. Maintenance report now plants a fourth
fault, the line-ending fix taken out, fed Windows output with a rise.)
Module updated: October 14, 2026 with Anthropic's Claude Opus 5.5 (L-431
build 3, with L-395's move: GENERATORS gains Horizons check,
horizons_check.py, moved here from the website's Daily Run, before
Objects export so the export carries the dates it writes; it is this
runner's first row that needs the internet, and only on a day something
is due; a generator's verdict hint is now quoted whatever its exit
code, so the check's UNREACHABLE or FAIL line shows on its row. CHECKERS
gains Horizons confirmations,
check_horizons_confirmations.py, which goes red on what the check found,
and Horizons check suite, test_horizons_check.py. "Runs the nine
GENERATORS" no longer names a count, for the reason the paragraph on
gating gave on 2026-10-13.)
Module updated: October 14, 2026 with Anthropic's Claude Opus 5.5 (L-440:
the comment on Dashboard parity says it also checks the dashboard's
search, word order ignored, with a tenth planted fault.)
Module updated: October 15, 2026 with Anthropic's Claude Opus 5.5 (L-444:
GENERATORS gains Period fetch, period_fetch.py, just before Horizons
check: it fetches from JPL the period of each served object that has none
fetched, with plotting's own call, so the check compares it the same day.
It is now the first row that needs the internet, and only on a day
something is missing. CHECKERS gains Period fetch suite,
test_period_fetch.py.)
Module updated: October 17, 2026 with Anthropic's Claude Opus 5.5 (L-330:
Drawings export watches data/drawings/van_allen_belts.json too, the
radiation belts' dots, so the summary names it when it is written.)
Module updated: October 17, 2026 with Anthropic's Claude Opus 5.5 (L-410:
and data/drawings/earth_exosphere.json, Earth's hydrogen exosphere.)
Module updated: October 20, 2026 with Anthropic's Claude Opus 5.5 (L-410
with L-131: and data/drawings/sun_corona.json and zodiacal_dust.json, the
Sun's corona and the zodiacal dust cloud.)
Module updated: October 22, 2026 with Anthropic's Claude Opus 5.5 (L-434:
and data/drawings/outer_oort_cloud.json and galactic_tide.json, the outer
Oort cloud and the galactic tide.)
Module updated: October 24, 2026 with Anthropic's Claude Opus 5.5 (L-443,
slice 2: GENERATORS gains Path plan, path_plan.py, after Horizons check
and before Objects export: each served spacecraft's path plan, found in
JPL's positions on a 30-day cycle. CHECKERS gains Path plan suite,
test_path_plan.py.)
Module updated: October 28, 2026 with Anthropic's Claude Opus 5.5 (L-443:
Drawings export also writes data/drawings/main_belt.json, the main
asteroid belt.)
Module updated: October 30, 2026 with Anthropic's Claude Opus 5.5 (L-485,
the nightly run, the orrery half: --night runs the night set, NIGHT_ROWS,
names every row it skips and why, and judges the night by night_gate():
its checkers, its tools, the allow-list and ASCII. A clean night writes
data/nightly_run_record.json. Horizons confirmations runs with --night,
so an unreached JPL is reported, not red, until a confirmation lapses.)
Module updated: October 30, 2026 with Anthropic's Claude Opus 5.5 (L-485,
"ask JPL for everything": --night --ask-everything runs the Horizons check
with --all and a time limit of its own, ASK_EVERYTHING_SECONDS, from
ASK_EVERYTHING_ARGS; run_tool() takes the limit.)
Module updated: October 31, 2026 with Anthropic's Claude Opus 5.5 (L-484:
CHECKERS gains Constants rounding, test_constants_rounding.py, the rule
the export's conversions are rounded by, held by hand-worked values; it
judges a function, so it is not in the night set. L-485, the hold: the
night's record, schema 2, names tonight's values taken from JPL and
every body held, read by night_taken_held() from what the Horizons check
wrote.)
Module updated: November 3, 2026 with Anthropic's Claude Opus 5.5 (L-476:
CHECKERS gains Path drawing suite, test_path_drawing.py, after Path plan
suite: the orrery's drawing of a path by its plan, offline.)
Module updated: November 4, 2026 with Anthropic's Claude Opus 5.5 (L-510:
CHECKERS gains Path or orbit suite, test_path_or_orbit.py, after Path
drawing suite, and the night runs it; Period fetch declares its second
output, data/small_body_solutions.json, so the night may commit it.)
Module updated: November 10, 2026 with Anthropic's Claude Opus 5.5 (L-522:
CHECKERS gains Document caps, doc_index.py --caps, after Dashboard
parity: each working document against its cap on DOCUMENT_CAPS.md. Not a
night row: it judges documents.)
Module updated: November 17, 2026 with Anthropic's Claude Opus 5.5 (L-060,
Tony's ruling of Nov 17, 08:48: GENERATORS gains El Nino check,
enso_page_generator.py --night-check, after Path plan, and CHECKERS its
suite, test_enso_night_check.py; both run at night. The row compares
NOAA's files with what the El Nino page shows and, when NOAA has anything
newer, saves dated copies under data/earth/noaa_enso_reads/ and says EL
NINO DUE, which night_title_flags() puts at the start of the night's
commit title. It never changes the page. An output ending in "/" is a
folder: snapshot() fingerprints its files and the night's allow-list
admits any file under it.)
Module updated: November 22, 2026 with Anthropic's Claude Opus 5.5 (L-539,
every entry checked: the Horizons check row declares a third output,
data/horizons_unserved_confirmations.json, so the night commits it; the
night's title is raised by JPL DIFFERS and NEW JPL NAME from that row;
the night's record names them, jpl_differs and jpl_waiting.)
Module updated: November 23, 2026 with Anthropic's Claude Opus 5.5 (L-522,
step 3, the protocol's v4.0: the Skill manifest row's outputs gain
skills/SKILL_MANIFEST.md, where the table now goes; the Skill headers
row quotes the names count its check compared.)
Module updated: November 25, 2026 with Anthropic's Claude Opus 5.5 (L-554:
the night's title is raised by JPL REFIT from the Horizons check row, when
JPL changes what a cut path was cut on.)
Module updated: December 1, 2026 with Anthropic's Claude Opus 5.5 (L-536,
the time once around: GENERATORS gains Once around, once_around.py, just
after Period fetch, which measures each moon's time once around from
JPL's positions on a 30-day cycle; CHECKERS gains Once around suite,
test_once_around.py. Both run at night, so the export carries the
measure to the website.)
Module updated: December 1, 2026, evening, with Anthropic's Claude Opus
5.5 (L-558, Part 3: GENERATORS gains Solution watch, solution_watch.py,
after Once around, writing data/horizons_solutions.json; CHECKERS gains
Solution watch suite, test_solution_watch.py; both run at night. The
night's title does not yet carry a changed solution: its words wait on
Tony's ruling.)
Module updated: December 1, 2026, evening, with Anthropic's Claude Opus
5.5 (L-558, Tony's ruling on Part 3's review: NIGHT_TITLE_FLAGS gains
('Solution watch', 'JPL NEW SOLUTION'), not red; NIGHT_TITLE_NAMED puts
it in the title with the bodies changed, the count first when several
change. A night JPL does not answer the watch is reported by night_gate,
not red, as for every tool that asks JPL (L-485).)
Module updated: December 4, 2026 with Anthropic's Claude Opus 5.5 (L-574:
CHECKERS gains Retrograde suite, test_retrograde.py, after Path or orbit
suite, and it runs at night too (NIGHT_ROWS): the night refreshes each
small body's i, which decides the export's sentence.)
Module updated: December 10, 2026 with Anthropic's Claude Opus 5.5 (L-582,
a source's answer that is not a position; Tony's go-ahead of Dec 10, "JPL
ZEROS (parker_solar_probe)" as his example): NIGHT_TITLE_FLAGS gains
('Path plan', 'JPL ZEROS'), named with its paths in brackets
(NIGHT_TITLE_NAMED), not red. The Path plan says it when JPL's positions
for a path hold a day that is not a position, and keeps that path's plan
as it was. How often: Tony's word of Dec 10, late night, "weekly from
30 days back to span end", path_plan's zeros watch, every run.)
Module updated: December 10, 2026, night, with Anthropic's Claude Opus
5.5 (L-060, El Nino's reader fix; Tony, Dec 10, 20:46: "changes in
NOAA's words should not create a fail"): NIGHT_TITLE_FLAGS gains
('El Nino check', 'EL NINO UNREAD'), not red. The El Nino check now
reads only NOAA's three dates, and says EL NINO UNREAD, exit 0, when
NOAA's files arrive but one of those dates does not read.)
Module updated: December 18, 2026 with Anthropic's Claude Opus 5.5 (L-522,
step 4, the ledger reduced: the Ledger index row declares a second
output, LEDGER_HISTORY.md, where ledger_index.py now moves closed items,
the older notes of an item over 300 lines and the ledger's top stamps;
CHECKERS gains Ledger history, test_ledger_history.py, after Document
caps: faults planted in copies of the ledger and its history file, each
caught by name. Not a night row: it judges documents.)
Module updated: December 21, 2026 with Anthropic's Claude Opus 5.6 (L-590
and L-591: CHECKERS gains Info crosses, test_info_crosses.py, after Orbit
markers: each info cross in view and clear of the axis lines, four faults
planted first. Not a night row: it judges code.)
Module updated: December 23, 2026 with Anthropic's Claude Opus 5.6 (L-588 and
L-608: CHECKERS gains Box words, test_box_words.py, and Hover fit,
test_hover_fit.py, after Info crosses, each with its faults planted. Not
night rows: they judge code. Hover fit opens a hidden browser, and where
there is none it exits 2, DID NOT RUN, which is not a pass.)
Module updated: December 25, 2026 with Anthropic's Claude Opus 5.6 (L-529 and
L-177): CHECKERS gains Encounter words, test_encounter_words.py, after Box
words. Not a night row: it judges code.)
Module updated: December 28, 2026 with Anthropic's Claude Opus 5.6 (L-485:
CHECKERS gains Night push, test_night_push.py, after Dashboard parity: what
the night does when its push is refused. Not a night row: it judges code.)
Module updated: January 1, 2027 with Anthropic's Claude Opus 5.6 (L-547 and
L-603: CHECKERS gains Centers, test_centers.py, after Encounter words: the
bodies the orrery centers on, and the words first in a hover. Not a night
row: it judges code.)
"""

import hashlib
import os
import re
import subprocess
import sys
import time

# ============================================================
# THE SUITE
# ============================================================

# (label, argv-tail, output files to fingerprint)
GENERATORS = [
    # L-522 step 4: the run also moves closed items and older notes to
    # LEDGER_HISTORY.md, proved before it writes.
    ('Ledger index',    ['ledger_index.py'],
     ['LEDGER_CONSOLIDATED.md', 'LEDGER_HISTORY.md']),
    # Since the protocol's v4.0 (L-522): the table goes to its own file,
    # skills/SKILL_MANIFEST.md, and the protocol keeps the names only.
    ('Skill manifest',  ['skills_index.py', 'PROJECT_INSTRUCTIONS.md'],
     ['PROJECT_INSTRUCTIONS.md', 'skills/SKILL_MANIFEST.md']),
    # L-322 ruling 7: the orrery exports its constants and this runner
    # keeps the export current, so the gallery never parses orrery
    # source. Placed before Module atlas and Data inventory, which index
    # the modules and the data file it adds.
    ('Constants export', ['export_constants.py'],
     ['data/constants_export.json']),
    # L-444 (2026-10-15): before the Horizons check, fetch from JPL the
    # period of each served object that has none fetched -- a typed
    # period, none, or a new object with no cache entry -- with
    # plotting's own call and save, so the check compares it with JPL the
    # same day and the export carries it. It asks only for what is
    # missing, so most runs ask nothing. Its hint quotes its verdict,
    # UNREACHABLE by name when JPL could not be reached.
    # L-510: it also refreshes each served small body's database e (the
    # store that decides path or orbit) and its elements, every 30 days.
    ('Period fetch', ['period_fetch.py'],
     ['data/osculating_cache.json', 'data/small_body_solutions.json'],
     'PERIOD FETCH:'),
    # L-536 (2026-12-01): each moon's time once around, measured from
    # JPL's positions over 80 trips, stored beside its fitted period in
    # the orbit cache, on a 30-day cycle, so most runs ask nothing. After
    # the period fetch, whose records it measures; before the objects
    # export, which carries it. UNREACHABLE by name when JPL could not be
    # reached.
    ('Once around', ['once_around.py'],
     ['data/osculating_cache.json'], 'ONCE AROUND:'),
    # L-558 (2026-12-01): the solution JPL's Horizons names for each body
    # whose figures rest on it (each moon measured once around, each body
    # an accuracy row serves), asked once per UTC day and recorded; a
    # change is named in its verdict. The first run lists every accuracy
    # row's solution beside the served one. UNREACHABLE by name.
    ('Solution watch', ['solution_watch.py'],
     ['data/horizons_solutions.json'], 'SOLUTION WATCH:'),
    # L-395 and L-431 build 3 (2026-10-14): JPL Horizons confirms what
    # the website serves -- each keyed entry's identity and fetched
    # period, and the spacecraft data sheets -- asking only about what is
    # due, so most runs ask nothing. It runs just before the objects
    # export, which copies the dates it writes, and after the constants
    # export, whose rows the sheets are judged against. It is a generator
    # because it writes the two records; check_horizons_confirmations.py,
    # among the checkers, is the row that goes red on what it found. The
    # fourth field quotes its verdict line, UNREACHABLE by name when JPL
    # could not be reached.
    # L-539: and every other entry the orrery asks JPL for, through
    # horizons_unserved.py, into a third record the export does not read;
    # declared here, so the night commits it.
    ('Horizons check', ['horizons_check.py'],
     ['data/horizons_confirmations.json', 'data/spacecraft_sheets.json',
      'data/horizons_unserved_confirmations.json'],
     'HORIZONS CHECK:'),
    # L-443 slice 2 (2026-10-24): each served spacecraft's path plan --
    # its span, and each flyby that needs finer steps than the backbone,
    # found in JPL's own positions -- made on a 30-day cycle, so most runs
    # ask JPL nothing. Before the objects export, which carries the plans
    # to the website. UNREACHABLE by name when JPL could not be reached.
    ('Path plan', ['path_plan.py'],
     ['data/path_plans.json'], 'PATH PLAN:'),
    # L-060 (Tony, 2026-11-17): NOAA's three El Nino files read fresh and
    # compared with what the El Nino page shows (data/earth/
    # el_nino_state.json). Nothing newer: nothing written. Newer: the
    # dated copies are saved in the folder below and the verdict says EL
    # NINO DUE, which the night's commit title carries; Tony rebuilds the
    # page by hand. NOAA unreachable: UNREACHABLE, reported (R4). Files
    # read but one of the three dates not: EL NINO UNREAD, exit 0, in the
    # title (L-060, Dec 10). The output is a folder (the trailing "/"), the copies' dated home.
    ('El Nino check', ['enso_page_generator.py', '--night-check'],
     ['data/earth/noaa_enso_reads/'], 'EL NINO CHECK:'),
    # L-395 (2026-10-01): the orrery's object list is the one definition
    # of each object the website serves. The entries carrying a 'key'
    # are exported, and the gallery pulls the file as it pulls the
    # constants export. Since L-431 build 3 each carries its period and
    # its confirmation dates.
    ('Objects export', ['export_objects.py'],
     ['data/objects_export.json']),
    # L-421 (2026-10-11, Tony's option A): the orrery places the Hills
    # cloud's dots and the website draws the same dots, pulled from
    # data/drawings/ as it pulls the two exports above.
    ('Drawings export', ['export_drawings.py'],
     ['data/drawings/hills_cloud.json',
      'data/drawings/van_allen_belts.json',
      'data/drawings/earth_exosphere.json',
      'data/drawings/sun_corona.json',
      'data/drawings/zodiacal_dust.json',
      'data/drawings/outer_oort_cloud.json',
      'data/drawings/galactic_tide.json',
      'data/drawings/main_belt.json']),
    ('Module atlas',    ['module_atlas.py'],
     ['MODULE_ATLAS.md', 'MODULE_INDEX.md']),
    ('Data inventory',  ['data_inventory.py'],
     ['DATA_INVENTORY.md']),
    # L-322 Stage D: every place the orrery or the gallery prints an exact
    # row, which provenance-discipline Rule 7 says prints by a print count
    # the row states. Reads the gallery folder beside this one, as Data
    # inventory does. Before Document index, so README.md lists the report
    # on the same run. The fourth field is a verdict hint: its line joins
    # the note, so the count shows here and not only in the file.
    ('Exact rows report', ['exact_rows_report.py'],
     ['EXACT_ROWS_PRINTED.md'], 'EXACT ROWS PRINTED:'),
    # L-273: rewrites README.md's key-documents table from the Doc-Kind
    # tag each document carries. A generator rather than a checker on
    # Tony's ruling: a checker would leave the hand-maintained copy in
    # place and only make its drift loud, which is the opposite of
    # fixing the producer.
    ('Document index',  ['doc_index.py'],
     ['README.md']),
]

# (label, argv-tail, verdict hint)
#
# The verdict hint names a substring; the first output line containing it
# becomes the summary note. Without one the last meaningful line is used,
# which is the right answer for a test file that ends in a pass/fail
# summary. The scanner needs a hint because it ends on an advisory banner
# rather than its verdict, and its Tier-1 count is the number the push
# call actually turns on.
CHECKERS = [
    ('Constants change', ['constants_change_report.py'], None),
    ('Constants relations', ['test_constants_provenance.py'], None),
    # Each derived row's declared figure count may not exceed what its
    # inputs support (provenance-discipline 2.13, Rule 8). It names
    # every derived row it cannot judge yet, finding them both by
    # expression and by "# Derived:" line. L-322, replacing L-325's
    # recompute-a-literal version.
    ('Derived figures', ['test_derived_figures.py'], None),
    # The export matches the store it was made from: hash, rows, the
    # not-exported list, and the per-slice gate. L-322.
    ('Constants export check', ['test_constants_export.py'], None),
    # L-484, L-503 (2026-10-31): the rule the export's conversions are
    # rounded by, constants_rows._to_place(), against values worked out
    # by hand, with the fault of 2026-10-31 planted. The check above
    # re-computes with the export's own counts, so only this can say the
    # rounding follows the rule. Not a night row: it judges a function.
    ('Constants rounding', ['test_constants_rounding.py'],
     'CONSTANTS ROUNDING:'),
    # L-395: the objects export matches the list it was made from, and
    # no entry in the list writes a field twice. It names every number
    # in an exported description.
    ('Objects export check', ['test_objects_export.py'],
     'OBJECTS EXPORT:'),
    # L-395, L-431 build 3: what today's Horizons check found, read
    # offline -- each entry's identity and fetched period confirmed within
    # 30 days and unchanged since, each spacecraft sheet a row quotes
    # still giving the row's figure, and today's run reaching JPL. It
    # gates, so a disagreement or an unreached JPL makes the run red.
    ('Horizons confirmations', ['check_horizons_confirmations.py'],
     'HORIZONS CONFIRMATIONS:'),
    # L-395, L-431 build 3: the check on JPL's recorded answers, with no
    # network; every planted fault caught by name, a period JPL disagrees
    # with among them.
    ('Horizons check suite', ['test_horizons_check.py'],
     'HORIZONS CHECK SUITE:'),
    # L-444: the period fetch on recorded answers, with no network; each
    # planted fault in a copy of period_fetch.py caught by name, among
    # them a record written by another path than plotting's.
    ('Period fetch suite', ['test_period_fetch.py'],
     'PERIOD FETCH SUITE:'),
    # L-536: the once-around measure on JPL's recorded positions against
    # the survey's figures, the store, the hover's sentence P, the export,
    # and the fitted period still drawing; five planted faults by name.
    ('Once around suite', ['test_once_around.py'],
     'ONCE AROUND TEST:'),
    # L-558: the solution watch on JPL's recorded answers: a changed name
    # flagged, an unchanged day not, a blind spot failed; four planted
    # faults by name.
    ('Solution watch suite', ['test_solution_watch.py'],
     'SOLUTION WATCH TEST:'),
    # L-060: the El Nino night check on planted NOAA files, no network:
    # a newer discussion, RONI season or chances flags EL NINO DUE and
    # saves the copies; today's files say CURRENT and write nothing; an
    # outage is UNREACHABLE; the page is never touched.
    ('El Nino check suite', ['test_enso_night_check.py'],
     'EL NINO CHECK SUITE:'),
    # L-443 slice 2: the path plan against a made-up solar system in JPL's
    # vector format, no network: two flybys found to the minute, the
    # 30-day cycle, an outage, and two planted faults caught.
    ('Path plan suite', ['test_path_plan.py'],
     'PATH PLAN SUITE:'),
    # L-476: the orrery's drawing of a path by its plan, no network: the
    # span read from the plan, a flyby's bend kept through the thinning
    # (planted fault: the window thinned too coarse), solid to today and
    # dashed after, the label from the plan.
    ('Path drawing suite', ['test_path_drawing.py'],
     'PATH DRAWING SUITE:'),
    # L-510: a small body drawn as a path or an orbit by its database e,
    # no network: one body each side of 1 and one with none, planted
    # faults (the comparison turned the wrong way, among them); no entry
    # of the list carries 'open_path' (planted: put back on West); every
    # keyed small body has its database e.
    ('Path or orbit suite', ['test_path_or_orbit.py'],
     'PATH OR ORBIT SUITE:'),
    # L-574: "retrograde" said by rule (retrograde.py), no network: every
    # entry decided and the retrograde ones by name; a planted moon just
    # over and under 90; no plane, no word; each stored moon against
    # JPL's table, and Uranus's pole end; the spin sentence only where
    # true; the export's sentences; a search of every string literal for
    # the word; each planted fault caught by name.
    ('Retrograde suite', ['test_retrograde.py'],
     'RETROGRADE TEST:'),
    # Rule 7's exact row, built: every printed exact row states a print
    # count, every orrery line prints it through exact_text(), and the
    # gallery serves the count. The same script as the Exact rows report
    # generator, run with --check so its failure fails this run; as a
    # generator its exit code would not count. L-322 Stage D, patch D15.
    # L-407 (2026-10-02): every skill's header read as YAML, the way the
    # Settings uploader reads it, plus the tool's own consistency checks.
    # The same script as the Skill manifest generator, run with --check
    # so its failure fails this run; as a generator its exit code would
    # not count, which is how a header Settings refused passed 19 of 19.
    # Since v4.0 (L-522) it also holds the protocol's names to the
    # folders under skills/; the row quotes the count it compared.
    ('Skill headers', ['skills_index.py', '--check'], ('OK:', 'Names:')),
    ('Exact rows by the count', ['exact_rows_report.py', '--check'],
     'EXACT ROWS BY THE COUNT:'),
    # Each derived row's unit follows from its arithmetic, by astropy
    # inside the check. L-322 rulings 4 and (c)+(e).
    ('Dimensions', ['test_dimensions.py'], None),
    ('Cross-check annotations', ['test_cross_checked.py'], None),
    ('Citation inheritance', ['test_citation_inheritance.py'], None),
    ('Status lines', ['test_status_lines.py'], None),
    # The same script, --shape-only. The row-shape guard also runs
    # inside the row above and gates there, so this is not what
    # makes it enforce. It is what makes it VISIBLE: the dashboard
    # shows one line per checker and that line was the status-line
    # verdict, so a passing guard printed nothing here and could
    # not be told from a guard that never ran. L-324.
    ('Row shape', ['test_status_lines.py', '--shape-only'], None),
    ('Scanner recognition 1d/1e', ['test_provenance_1d.py'], None),
    # L-414: each constants_new.py row reads only its own comment run,
    # declared rows are their own kind, and the gate path is read from
    # the exports and recorded by name. Fifteen of its sixteen pins
    # fail against the scanner before L-414.
    ('Scanner row run (L-414)', ['test_row_run.py'], 'ROW RUN:'),
    ('Reset completeness', ['test_reset_completeness.py'],
     'RESET COMPLETENESS:'),
    ('Orbit cache', ['test_orbit_cache.py'], None),
    # Earth's pole and tilt of the plot's date: geometry against ERFA,
    # fallback, cache, hover and the Earth transform, all offline.
    # L-322 Stage D, patch D3.
    ('Earth pole of date', ['test_earth_pole_of_date.py'],
     'EARTH POLE OF DATE:'),
    # L-421: the Hills cloud's frame, its reading of the paper's Fig. 3
    # and its tilt, each shown failing on a planted fault before the real
    # rows are judged.
    ('Hills cloud sampler (L-421)', ['test_hills_cloud_sampler.py'],
     'HILLS CLOUD:'),
    # L-421, the website half (2026-10-11): each stored drawing in
    # data/drawings/ is the drawing its rows give today, git tracks it,
    # and each check is first shown able to fail.
    ('Drawings export check', ['test_drawings_export.py'],
     'DRAWINGS EXPORT:'),
    # L-401, build 1: the body hover prints each distance and speed to
    # the digits JPL's errors earn, judged against errors worked out in
    # the checker itself; eleven faults planted first, each caught by name.
    ('Position digits (L-401)', ['test_position_digits.py'],
     'POSITION DIGITS:'),
    # L-431 build 2, with L-401's second slice: each orbit drawn around its
    # period's centre, each marker dated from the period JPL gave, and
    # every orbit and marker hover printed by the errors JPL states; nine
    # faults planted first in copies of the real source, each caught by name.
    ('Orbit markers (L-431, L-401)', ['test_orbit_markers.py'],
     'ORBIT MARKERS:'),
    # L-590 and L-591 (2026-12-21): every info cross inside the opening
    # view with each shell ticked alone, the Moon's off its axis line, and
    # the magnetic cross clear of the axis's; four faults planted first,
    # each caught by name.
    ('Info crosses (L-590, L-591)', ['test_info_crosses.py'],
     'INFO CROSSES:'),
    # L-588 (2026-12-23): Earth's crust's and the photosphere's boxes to the
    # letter of their approved words, and a source behind every sentence;
    # five faults planted first, each caught by name.
    ('Box words (L-588)', ['test_box_words.py'], 'BOX WORDS:'),
    # L-529 and L-177 (2026-12-25): Mercury's sodium tail and Hill sphere,
    # and BepiColombo's story, to the letter of their approved words, and
    # drawn as their rows; ten faults planted first, each caught by name.
    ('Encounter words (L-529)', ['test_encounter_words.py'],
     'ENCOUNTER WORDS:'),
    # L-547 and L-603 (2027-01-01): no center JPL refused is offered, a
    # center with dates refuses a plot outside them, and five asteroids'
    # words stand first in their hover; eight faults planted first.
    ('Centers (L-547)', ['test_centers.py'], 'CENTERS:'),
    # L-608 (2026-12-23): a tall hover box ends on the screen, measured in
    # a hidden browser with the page's script and with it taken out.
    ('Hover fit (L-608)', ['test_hover_fit.py'], 'HOVER FIT:'),
    # L-437: the whole-tree Tier-1 split, read from each module's own
    # Domain: tag, prints the same in the console line, the audit and
    # the run history; six faults planted, each caught by name.
    ('Domain Split', ['test_domain_split.py'], 'DOMAIN SPLIT:'),
    # L-269, 2026-10-13: this runner's summary names each file whose
    # Tier-1 rose since the scanner's previous run; four faults planted
    # first in copies of this file, each caught by name, one of them the
    # scanner's output with Windows line endings (2026-10-14).
    ('Maintenance report (L-269)', ['test_maintenance_report.py'],
     'MAINTENANCE REPORT:'),
    # L-440: every step of both maintenance runs and of the Daily Run
    # has a dashboard button with the same name and script, and every
    # card its short line; and the search finds a card by its words in
    # any order (2026-10-14); ten faults planted first, each caught.
    ('Dashboard parity', ['test_dashboard_parity.py'],
     'DASHBOARD PARITY:'),
    # L-485 (2026-12-28): a night whose push is refused replays its
    # commit, yields or ends red (night_push.py), on throwaway
    # repositories, never GitHub; the website's copy held equal to this
    # one; every fault planted first, each caught by name.
    ('Night push (L-485)', ['test_night_push.py'], 'NIGHT PUSH TEST:'),
    # L-522 (2026-11-10): each working document against its cap on
    # DOCUMENT_CAPS.md, every row printed with its lines now, its cap and
    # its home; red, by name, on a document over its cap, a file not
    # found, a skill with no row or a row that cannot be read.
    ('Document caps', ['doc_index.py', '--caps'], 'DOCUMENT CAPS:'),
    # L-522 step 4 (2026-12-18): the ledger and LEDGER_HISTORY.md together;
    # a closed block dropped, a note cut partway, a block in both files, an
    # item over 300 lines, a note gone and a changed byte, each planted in a
    # copy and caught by name.
    ('Ledger history (L-522)', ['test_ledger_history.py'],
     'LEDGER HISTORY TEST:'),
    # A fourth field marks a tool REPORT-ONLY: it exits 0 whatever it
    # finds, so "passed" says only that it ran. Exactly two are, and
    # both are deliberate -- their numbers are the verdict, not their
    # exit codes. Omit the field and a row gates, which is the safe
    # default for anything added later.
    ('Worksheet checker', ['worksheet_checker.py'], 'WORKSHEET CHECK:',
     True),
    ('Worksheet checker tests', ['test_worksheet_checker.py'], None),
    ('Worksheet key round trip', ['test_worksheet_keys.py'], None),
    ('Builder marker join', ['test_worksheet_request_builder.py'], None),
    ('Extractor pins', ['test_extractor_pins.py'], None),
    # L-414: the hint reads the GATE PATH line, the push gate's own
    # figure with what fails it named; it used to read the whole-tree
    # Tier-1 banner, which said itself that it was not the gate.
    # L-437: a second hint quotes the whole-tree line after it, with its
    # domain split, so the split reaches the summary without displacing
    # the gate. The gate's line stays first.
    ('Provenance scanner', ['provenance_scanner.py'],
     ('GATE PATH:', 'Whole tree, Tier-1:'), True),
]

TOOL_TIMEOUT_SECONDS = 900


# ============================================================
# THE NIGHT SET (L-485)
# ============================================================
#
# `python orrery_maintenance_run.py --night` is what GitHub's computers
# run every night (.github/workflows/nightly.yml). It is this runner,
# not a second one: the rows below are the tables above, named by their
# labels, and every other row is SKIPPED, by name, with its reason
# printed. Tony's rulings of 2026-10-25 (documentation/DESIGN_L485_
# nightly_run_rulings_20261025.md): R1, the checkers gate the nightly
# commit and it touches only what the tools write; R2, the 30-day checks
# run inside it; R4, an outside failure is reported, never halting.

# The night's rows, by label. P2: the tools that write data the website
# pulls, and the checkers that gate those files, need no window and
# judge no code. They run in table order.
NIGHT_ROWS = (
    'Constants export', 'Period fetch', 'Once around', 'Solution watch',
    'Horizons check', 'Path plan',
    'El Nino check', 'Objects export', 'Drawings export',
    'Constants export check', 'Objects export check',
    'Horizons confirmations', 'Horizons check suite', 'Period fetch suite',
    'Once around suite', 'Solution watch suite',
    'El Nino check suite',
    'Path plan suite', 'Path or orbit suite', 'Retrograde suite',
    'Orbit cache', 'Drawings export check',
)

# A night row run with other arguments than by day. An outage is
# reported at night, not red, unless a confirmation has lapsed (R4).
NIGHT_ARGS = {
    'Horizons confirmations': ['check_horizons_confirmations.py',
                               '--night'],
}

# A night fired by hand may ask JPL about everything, not only what is
# due (L-485, 2026-10-30): `--night --ask-everything`, which the
# workflow passes only when Tony ticks its box on a run he starts; the
# schedule never does. The row's arguments change and nothing else about
# the night. The words print on the night's screen. Tony's ruling of
# 2026-10-30, 17:54: "yes, let's prove this part of the workflow now."
ASK_EVERYTHING = '--ask-everything'
ASK_EVERYTHING_ARGS = {
    'Horizons check': (['horizons_check.py', '--all'],
                       'every entry, period and sheet asked tonight'),
}
# The time such a row may take, in place of TOOL_TIMEOUT_SECONDS. The
# Horizons check writes its records only at its end, so a run cut off
# keeps nothing. `horizons_check.py --all` took 648 seconds on Tony's
# machine on 2026-10-30 (179 due, 269 queries, two seconds apart), 72
# per cent of the 900; GitHub's computers may reach JPL more slowly. A
# declared margin, under GitHub's 6-hour limit on a job.
ASK_EVERYTHING_SECONDS = 1800

# Why a row is not run at night. A row named here gets its own reason;
# every other skipped row gets its kind's. Both print on every night run.
NIGHT_SKIP_WHY = {
    'Reset completeness': "opens the orrery's window",
    'Constants change': 'reads a git diff of code, and at night no code '
                        'changes',
    'Provenance scanner': "judges code; its push gate runs at Tony's push",
    'Dashboard parity': "judges the dashboard's code",
    'Document caps': 'judges the working documents, and at night only '
                     'data changes',
}
NIGHT_SKIP_GENERATOR = ('writes a document, not data the website pulls; '
                        'the night commits data only (R1)')
NIGHT_SKIP_CHECKER = 'judges code, and at night no code changes'

# The one record the night writes, on a clean night only, so the copy
# GitHub holds is always the last clean run's. The dashboard reads it.
NIGHT_RECORD = 'data/nightly_run_record.json'

# A night tool that could not reach JPL says so in its verdict line. Its
# row is then reported, not red (R4).
NIGHT_UNREACHABLE = 'UNREACHABLE'


def night_rows(ask_everything=False):
    """(generators, checkers, skipped) for the night, from the tables.

    With ask_everything, each generator ASK_EVERYTHING_ARGS names runs
    with its arguments there, and its row gains a fifth field, the
    seconds it may take (ASK_EVERYTHING_SECONDS); nothing else differs.

    Raises ValueError naming any NIGHT_ROWS label no table carries, so a
    renamed row cannot drop out of the night silently, and any
    ASK_EVERYTHING_ARGS label that is not a night generator, so the
    switch cannot quietly ask nothing more.
    """
    labels = [row[0] for row in GENERATORS] + [row[0] for row in CHECKERS]
    unknown = [label for label in NIGHT_ROWS if label not in labels]
    night_gens = [row[0] for row in GENERATORS if row[0] in NIGHT_ROWS]
    unknown += ['%s (%s)' % (label, ASK_EVERYTHING)
                for label in ASK_EVERYTHING_ARGS if label not in night_gens]
    if unknown:
        raise ValueError('NIGHT_ROWS names rows no table carries: %s'
                         % ', '.join(unknown))
    gens = []
    for row in GENERATORS:
        if row[0] in NIGHT_ROWS:
            if ask_everything and row[0] in ASK_EVERYTHING_ARGS:
                rest = (tuple(row[2:]) + (None,))[:2]   # outputs, hint
                row = ((row[0], ASK_EVERYTHING_ARGS[row[0]][0]) + rest
                       + (ASK_EVERYTHING_SECONDS,))
            gens.append(row)
    checks = []
    for row in CHECKERS:
        if row[0] in NIGHT_ROWS:
            if row[0] in NIGHT_ARGS:
                row = (row[0], NIGHT_ARGS[row[0]]) + tuple(row[2:])
            checks.append(row)
    skipped = []
    for row in GENERATORS:
        if row[0] not in NIGHT_ROWS:
            skipped.append((row[0], NIGHT_SKIP_WHY.get(
                row[0], NIGHT_SKIP_GENERATOR)))
    for row in CHECKERS:
        if row[0] not in NIGHT_ROWS:
            skipped.append((row[0], NIGHT_SKIP_WHY.get(
                row[0], NIGHT_SKIP_CHECKER)))
    return gens, checks, skipped


def night_allow_list(gens):
    """The files the night may commit: its generators' outputs, and its
    record. Read from the tables, so the list has one home."""
    allowed = []
    for row in gens:
        allowed.extend(row[2])
    allowed.append(NIGHT_RECORD)
    return allowed


def git_changed_paths(project_dir):
    """Every path git sees as changed or new, or raises RuntimeError.

    Untracked files count: a tool that makes a new file has written
    something the night did not declare.
    """
    try:
        done = subprocess.run(
            ['git', 'status', '--porcelain=v1', '-z',
             '--untracked-files=all'],
            cwd=project_dir, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, timeout=120)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise RuntimeError('could not run git status: %s' % exc)
    if done.returncode != 0:
        raise RuntimeError('git status exited %d: %s' % (
            done.returncode, done.stderr.decode('utf-8', 'replace').strip()))
    paths = []
    fields = done.stdout.decode('utf-8', 'replace').split('\0')
    i = 0
    while i < len(fields):
        entry = fields[i]
        i += 1
        if len(entry) < 4:
            continue
        status, path = entry[:2], entry[3:]
        paths.append(path)
        if 'R' in status or 'C' in status:
            i += 1      # -z prints a rename's old path as its own field
    return paths


def night_allowed(path, allowed):
    """True when the night may commit `path`: it is on the allow-list, or
    it lies under an entry ending in "/", a folder a night tool declares
    (L-060: the El Nino check's dated copies). Nothing else."""
    for entry in allowed:
        if path == entry:
            return True
        if entry.endswith('/') and path.startswith(entry):
            return True
    return False


# Words a night row's verdict may carry that go at the start of the
# night's commit title, as the website's HELD does (L-525). L-060: the El
# Nino check says EL NINO DUE when NOAA has newer than the page shows.
# Each flag is read from its OWN row only (L-060, Nov 17): the El Nino
# check suite's pass line names EL NINO DUE when it describes its test
# cases, and the night of Nov 17 (c69b53b) took that for the flag.
# L-539 (the go-ahead of 2026-11-22): the Horizons check says JPL DIFFERS
# when JPL now gives an entry the website does not serve another name or
# kind than its record, and NEW JPL NAME while a first answer waits on
# Tony's look (horizons_unserved.verdict_words).
# L-554 (Tony, 2026-11-25, 15:46: "Yes", to a green night with JPL REFIT in
# its title): the Horizons check says JPL REFIT when JPL's sheet for a cut
# path gives another fit day or path file than the entry was cut on
# (horizons_check.cut_state); by day check_horizons_confirmations.py is
# red on it.
# L-558 (Tony, 2026-12-01, evening: "JPL NEW SOLUTION", as proposed, not
# red): the Solution watch says JPL NEW SOLUTION when Horizons names
# another solution for a watched body, with the bodies in brackets after
# it, the count first when several change (solution_watch.title_words);
# a flag in NIGHT_TITLE_NAMED goes into the title with its brackets.
# L-582 (Tony, 2026-12-10: "JPL ZEROS (parker_solar_probe)", not red): the
# Path plan says JPL ZEROS, with the paths in brackets, when JPL's
# positions for a path hold a day that is not a position; that path's
# previous plan is kept (path_plan.no_position_rows).
# L-060 (Dec 10, 2026; Tony, 20:46: "changes in NOAA's words should not
# create a fail"): the El Nino check says EL NINO UNREAD, exit 0, not
# red, when NOAA's files arrive but one of the three dates it compares
# does not read.
NIGHT_TITLE_FLAGS = (('El Nino check', 'EL NINO DUE'),
                     ('El Nino check', 'EL NINO UNREAD'),
                     ('Horizons check', 'JPL DIFFERS'),
                     ('Horizons check', 'NEW JPL NAME'),
                     ('Horizons check', 'JPL REFIT'),
                     ('Solution watch', 'JPL NEW SOLUTION'),
                     ('Path plan', 'JPL ZEROS'))
NIGHT_TITLE_NAMED = ('JPL NEW SOLUTION', 'JPL ZEROS')


def night_title_flags(project_dir='.'):
    """The flags for tonight's commit title, read from the night's
    record (written on a clean night, before the commit step): each of
    NIGHT_TITLE_FLAGS whose own row's verdict carries it, followed by a
    space; '' when none does or the record cannot be read. Another
    row's words never raise a flag. A flag in NIGHT_TITLE_NAMED goes in
    with the brackets that follow it in the verdict, the bodies named
    (L-558)."""
    import json
    try:
        with open(os.path.join(project_dir, NIGHT_RECORD),
                  encoding='utf-8') as handle:
            rows = json.load(handle).get('rows') or []
    except (OSError, ValueError):
        return ''
    found = []
    for label, flag in NIGHT_TITLE_FLAGS:
        for row in rows:
            verdict = row.get('verdict') or ''
            if row.get('row') != label or flag not in verdict:
                continue
            named = (re.search(re.escape(flag) + r' \([^)]*\)', verdict)
                     if flag in NIGHT_TITLE_NAMED else None)
            found.append(named.group(0) if named else flag)
            break
    return ''.join(flag + ' ' for flag in found)


def night_gate(project_dir, results, gens, changed=None):
    """The night's verdict: (problems, reported, inside).

    problems  -- every reason the night commits nothing, by name
    reported  -- night generators that could not reach JPL (R4: not red)
    inside    -- the allowed files git sees changed

    Four tests. Every night checker passed. Every night generator ran
    and either passed or could not reach JPL. Git sees nothing changed
    outside the allow-list. Every changed file is ASCII (the record is
    written after this, by json with ensure_ascii, so it is too).
    `changed` stands in for git's list in test_maintenance_report.py.
    """
    problems, reported = [], []
    for row in results:
        label, rc, note, is_checker = row[0], row[1], row[3], row[5]
        if rc is None:
            problems.append('%s did not run' % label)
        elif rc == 0:
            continue
        elif not is_checker and NIGHT_UNREACHABLE in note:
            reported.append(label)
        elif is_checker:
            problems.append('%s failed' % label)
        else:
            problems.append('%s exited %d' % (label, rc))
    allowed = night_allow_list(gens)
    if changed is None:
        try:
            changed = git_changed_paths(project_dir)
        except RuntimeError as exc:
            problems.append('the changed files could not be read: %s' % exc)
            changed = []
    for path in changed:
        if not night_allowed(path, allowed):
            problems.append('changed outside the allow-list: %s' % path)
    inside = [path for path in changed if night_allowed(path, allowed)]
    for path in inside:
        full = os.path.join(project_dir, path)
        if not os.path.exists(full):
            problems.append('removed, which the night never does: %s'
                            % path)
            continue
        with open(full, 'rb') as handle:
            data = handle.read()
        bad = sum(1 for byte in data if byte > 127)
        if bad:
            problems.append('%s holds %d non-ASCII byte(s)' % (path, bad))
    return problems, reported, inside


def night_taken_held(project_dir, today=None):
    """(taken, held) for the night's record, read from what the Horizons
    check wrote, never retyped (L-485, the hold). taken: tonight's values
    taken from JPL, from its last-run file when that is today's -- name,
    old, new, date. held: every body whose confirmation carries a hold,
    from data/horizons_confirmations.json -- name, since, cause."""
    import json
    import utc_clock    # L-504: the clock read as UTC
    today = (today or utc_clock.utc_today()).isoformat()
    taken, held = [], []
    try:
        with open(os.path.join(project_dir, 'data',
                               'horizons_check_last_run.json'),
                  encoding='utf-8') as handle:
            last = json.load(handle)
        if last.get('date') == today:
            taken = [{'name': t.get('name'), 'old': t.get('old'),
                      'new': t.get('new'), 'date': t.get('date')}
                     for t in last.get('taken') or []]
    except (OSError, ValueError):
        pass
    try:
        with open(os.path.join(project_dir, 'data',
                               'horizons_confirmations.json'),
                  encoding='utf-8') as handle:
            records = json.load(handle).get('objects') or {}
        for key, record in records.items():
            hold = (record or {}).get('hold') if isinstance(record,
                                                            dict) else None
            if hold:
                held.append({'name': key, 'since': hold.get('since'),
                             'cause': '; '.join(hold.get('causes') or [])})
    except (OSError, ValueError):
        pass
    return taken, held


def write_night_record(project_dir, results, skipped, reported):
    """The last clean night, for the dashboard and for GitHub's copy."""
    import json
    import utc_clock    # L-504: the clock read as UTC
    run_url = None
    if os.environ.get('GITHUB_RUN_ID'):
        run_url = '%s/%s/actions/runs/%s' % (
            os.environ.get('GITHUB_SERVER_URL', 'https://github.com'),
            os.environ.get('GITHUB_REPOSITORY', ''),
            os.environ['GITHUB_RUN_ID'])
    taken, held = night_taken_held(project_dir)
    # L-539: the entries the website does not serve that JPL now differs
    # on, and those whose first answer waits on Tony's look, read from the
    # Horizons check's own record, never retyped.
    try:
        import horizons_unserved
        jpl_differs, jpl_waiting = horizons_unserved.night_lists(project_dir)
    except Exception:                                # noqa: BLE001
        jpl_differs, jpl_waiting = [], []
    body = {
        '_comment': 'Written by orrery_maintenance_run.py --night on a '
                    'clean night only (L-485), so this is the last clean '
                    'run. The dashboard reads it. A red night writes '
                    "nothing: its record is the run's log on GitHub. "
                    "'taken' is tonight's values taken from JPL, old and "
                    "new; 'held' is every body held for its identity; "
                    "'jpl_differs' and 'jpl_waiting' are the entries the "
                    "website does not serve that JPL now differs on, and "
                    "those whose first answer waits on Tony's look (L-539).",
        'schema': 2,
        'taken': taken,
        'held': held,
        'jpl_differs': jpl_differs,
        'jpl_waiting': jpl_waiting,
        'clean_run_utc': utc_clock.utc_stamp(),
        'where': ('GitHub Actions' if os.environ.get('GITHUB_ACTIONS')
                  else 'a local run'),
        'run_log': run_url,
        'reported_not_red': reported,
        'rows': [{'row': row[0],
                  'kind': 'checker' if row[5] else 'generator',
                  'verdict': row[3]} for row in results],
        'skipped': [{'row': label, 'why': why} for label, why in skipped],
    }
    text = json.dumps(body, indent=2, ensure_ascii=True) + '\n'
    with open(os.path.join(project_dir, NIGHT_RECORD), 'w',
              encoding='ascii', newline='') as handle:
        handle.write(text)


# ============================================================
# HELPERS
# ============================================================

def snapshot(path):
    """(mtime_ns, content hash) for a file, or (None, None) if absent.

    TWO facts, deliberately, because a generator can change one
    without the other. skills_index.py rewrites its manifest zone on
    every run whether or not the bytes move: the mtime advances, the
    hash does not. Windows Explorer shows the first and this runner
    used to report only the second, so a file could look new on disk
    while the screen said 'unchanged' and neither was wrong.

    The distinction is operational, not cosmetic. A real change to
    PROJECT_INSTRUCTIONS.md has to be pasted into the Project's
    instructions on claude.ai; a rewrite with identical bytes does not.
    Since the protocol's v4.0 (L-522) a skill's version change writes
    skills/SKILL_MANIFEST.md and leaves the protocol's bytes alone.

    The hash is LF-normalized because a CRLF working copy is not a
    content change -- the same reason the patch scripts fingerprint
    this way.
    """
    if not os.path.exists(path):
        return (None, None)
    if os.path.isdir(path):
        # A folder output (L-060): its files' names and bytes, walked in
        # a fixed order, and the newest mtime among them.
        digest = hashlib.md5()
        mtime = os.stat(path).st_mtime_ns
        for root, dirs, files in os.walk(path):
            dirs.sort()
            for name in sorted(files):
                full = os.path.join(root, name)
                mtime = max(mtime, os.stat(full).st_mtime_ns)
                digest.update(os.path.relpath(full, path).replace(
                    os.sep, '/').encode('utf-8') + b'/')
                with open(full, 'rb') as handle:
                    digest.update(handle.read().replace(b'\r\n', b'\n'))
        return (mtime, digest.hexdigest())
    mtime = os.stat(path).st_mtime_ns
    with open(path, 'rb') as handle:
        digest = hashlib.md5(
            handle.read().replace(b'\r\n', b'\n')).hexdigest()
    return (mtime, digest)


# ============================================================
# WHAT THE RUN WROTE (L-212)
# ============================================================
#
# The generators declare their outputs and their rows name them. The
# checkers declare nothing, and they write five artifacts between
# them, so a run could rewrite WORKSHEET_CHECK.md, the routing file,
# the citation prompt, PROVENANCE_AUDIT.md and the history file with
# nothing on screen saying so. Tony asked for the missing names.
#
# MEASURED, NOT DECLARED. The obvious fix is an output list per
# checker, matching the generators. That is a second store of a fact
# the tools already own, and it drifts in one direction only: the next
# artifact added is invisible again, and nothing fails to report it.
# Snapshotting the tree instead means a file written by a tool nobody
# declared still appears.
#
# The cost was measured before the design was chosen. A stat walk over
# 1,329 files is about 0.01 s; hashing everything at or under the size
# limit is about 0.13 s. Two snapshots cost roughly a third of a
# second against a run of 100 seconds or more.
#
# THE BLIND SPOT ANNOUNCES ITSELF. Fourteen files exceed the limit --
# bulk climate and ocean data, 218 MB of it -- and are compared by
# size and mtime rather than content, so a same-size edit to one of
# them would be reported as touched rather than written. The summary
# prints that count every run rather than hiding it.

# Files larger than this are compared by size and mtime, not content.
HASH_LIMIT_BYTES = 2 * 1024 * 1024

# Not part of the working tree for this purpose. .git is git's own
# business, __pycache__ is a build product of running the suite at all,
# and a virtualenv is not project state.
SKIP_DIRS = ('.git', '__pycache__', '.venv', 'venv', '.pytest_cache',
             'node_modules')


def tree_snapshot(project_dir):
    """{relative path: (mtime_ns, size, hash or None)} for the tree.

    The hash is LF-normalized, like every other fingerprint in this
    project, because a CRLF working copy is not a content change.
    """
    seen = {}
    for root, dirs, files in os.walk(project_dir):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            path = os.path.join(root, name)
            try:
                stat = os.stat(path)
            except OSError:
                continue
            digest = None
            if stat.st_size <= HASH_LIMIT_BYTES:
                try:
                    with open(path, 'rb') as handle:
                        digest = hashlib.md5(
                            handle.read().replace(b'\r\n', b'\n')
                        ).hexdigest()
                except OSError:
                    digest = None
            key = os.path.relpath(path, project_dir).replace(os.sep, '/')
            seen[key] = (stat.st_mtime_ns, stat.st_size, digest)
    return seen


def tree_diff(before, after):
    """(written, created, removed, touched, unhashed).

    `written` changed content. `touched` was rewritten with identical
    bytes, which matters operationally: a real change to
    PROJECT_INSTRUCTIONS.md has to be pasted into the Project's
    instructions on claude.ai and an identical rewrite does not. `unhashed` counts files too large to
    compare by content, so the reader knows what the answer does not
    cover.
    """
    written, created, removed, touched = [], [], [], []
    unhashed = 0
    for path, now in sorted(after.items()):
        if now[2] is None:
            unhashed += 1
        was = before.get(path)
        if was is None:
            created.append(path)
            continue
        if now[2] is not None and was[2] is not None:
            if now[2] != was[2]:
                written.append(path)
            elif now[0] != was[0]:
                touched.append(path)
        elif now[1] != was[1]:
            written.append(path)
        elif now[0] != was[0]:
            touched.append(path)
    for path in sorted(before):
        if path not in after:
            removed.append(path)
    return written, created, removed, touched, unhashed


def print_files_written(before, after):
    """Name every file the run changed. Printed on every run."""
    written, created, removed, touched, unhashed = tree_diff(
        before, after)

    print()
    print('FILES WRITTEN THIS RUN')
    print('-' * 70)
    # Success carries evidence: the count of files EXAMINED, not just
    # the count changed. "Nothing written" and "nothing looked at" are
    # the same sentence otherwise.
    print('  %d file(s) examined, %d written, %d created, %d removed, '
          '%d rewritten identically'
          % (len(after), len(written), len(created), len(removed),
             len(touched)))
    for label, paths in (('written', written), ('created', created),
                         ('removed', removed)):
        for path in paths:
            print('    %-9s %s' % (label, path))
    if touched:
        print('    rewritten with identical bytes, no action needed:')
        for path in touched:
            print('      %s' % path)
    if unhashed:
        print('    %d file(s) over %d MB compared by size and mtime '
              'only' % (unhashed, HASH_LIMIT_BYTES // (1024 * 1024)))
    if not (written or created or removed):
        print('    nothing changed on disk')


def last_meaningful_line(text):
    """The last non-blank, non-rule line -- a tool's verdict, usually."""
    for line in reversed((text or '').splitlines()):
        stripped = line.strip()
        if stripped and stripped.strip('=-_ '):
            return stripped
    return ''


def line_containing(text, hint):
    """First line carrying `hint`, or '' if none does."""
    for line in (text or '').splitlines():
        if hint in line:
            return line.strip()
    return ''


NOTE_WIDTH = 44
NOTE_INDENT = 37        # matches '  %-25s %6.1fs  ' below


def scanner_risen_lines(output):
    """
    The files whose Tier-1 rose since the scanner's previous run, read
    from its own run-history lines (L-269). The summary otherwise quotes
    the GATE PATH line and the whole-tree split (L-437) and nothing
    else, so a rise printed only on the scanner's screen, which this
    runner captures and does not show. Read, never recomputed, so it
    cannot drift from what the scanner printed; what cannot be read is
    said, not dropped.
    """
    if re.search(r"no file's Tier-1 count rose", output):
        return ["No file's Tier-1 count rose since the previous run."]
    r = re.search(r'Tier-1 ROSE in (\d+) file\(s\):[ \t]*\n((?:[ \t]+\S+[ \t]+\d+ -> \d+.*\n?)*)',
                  output)
    if r:
        lines = ['Tier-1 rose since the previous run in %s file(s):' % r.group(1)]
        for fname, before, after in re.findall(r'(\S+)[ \t]+(\d+) -> (\d+)', r.group(2)):
            lines.append('- %s: %s -> %s' % (fname, before, after))
        return lines
    if 'first recorded run' in output:
        return ['Tier-1 rise: first recorded run, nothing to compare with.']
    return ['Tier-1 rise: NOT READ -- the scanner printed neither '
            '"no file\'s Tier-1 count rose" nor "Tier-1 ROSE in"']


def wrapped(text, width=NOTE_WIDTH):
    """The whole sentence across as many lines as it needs.

    A verdict is the one line of a tool's output anybody reads, so it
    does not get an ellipsis. A single token longer than the width --
    a file path, usually -- overhangs rather than being cut in half.
    """
    lines = []
    current = ''
    for word in (text or '').split():
        candidate = word if not current else current + ' ' + word
        if len(candidate) > width and current:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines or ['']


def print_row(label, seconds, note):
    """One tool's row: label, elapsed, and its verdict in full."""
    lines = wrapped(note)
    print('  %-25s %6.1fs  %s' % (label, seconds, lines[0]))
    for extra in lines[1:]:
        print(' ' * NOTE_INDENT + extra)


def fit(text, width=44):
    """Trim to width on a word boundary rather than mid-word."""
    text = ' '.join((text or '').split())
    if len(text) <= width:
        return text
    cut = text[:width - 3]
    if ' ' in cut:
        cut = cut[:cut.rfind(' ')]
    return cut + '...'


def verdict_from(output, hint):
    """The row's note, read from a tool's output by its verdict hint.

    The row already carries the label; a verdict that opens by
    repeating the hint spends the column on it twice. Stripped only
    when the hint is a genuine prefix, so a hint matched mid-line (the
    scanner's 'TIER-1 FINDINGS') is left exactly as printed.

    A hint may be a tuple (L-437): the first line is the verdict and
    each later line is quoted after it as printed, joined by '; '. A
    later line the output does not carry is said to be missing rather
    than dropped, so a row cannot quietly lose half its note.
    """
    if not hint:
        return ''
    hints = hint if isinstance(hint, tuple) else (hint,)
    verdict = line_containing(output, hints[0])
    if verdict.startswith(hints[0]):
        verdict = verdict[len(hints[0]):].strip()
    if len(hints) == 1:
        return verdict
    parts = [verdict or 'no "%s" line printed' % hints[0].rstrip(':')]
    for extra in hints[1:]:
        line = line_containing(output, extra)
        parts.append(line or 'no "%s" line printed' % extra.rstrip(':'))
    return '; '.join(parts)


def run_tool(project_dir, argv_tail, timeout=TOOL_TIMEOUT_SECONDS):
    """Run one tool with this interpreter. Returns (rc, output, seconds)."""
    started = time.time()
    try:
        completed = subprocess.run(
            [sys.executable] + argv_tail,
            cwd=project_dir,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=timeout)
        # L-269, 2026-10-14: a tool's lines come back as the system wrote
        # them -- on Windows every one ends "\r\n" -- and every reader of
        # the output below expects "\n". Turned into "\n" here, once, so
        # no reader has to remember it. The case that showed it: with a
        # file's Tier-1 risen, scanner_risen_lines() printed NOT READ on
        # Tony's machine, because its pattern stopped at the "\r".
        output = completed.stdout.decode('utf-8', 'replace')
        output = output.replace('\r\n', '\n')
        return completed.returncode, output, time.time() - started
    except subprocess.TimeoutExpired:
        return (None, 'TIMEOUT after %d seconds.' % timeout,
                time.time() - started)
    except OSError as exc:
        return None, 'could not start: %s' % exc, time.time() - started


def staleness_report(project_dir):
    """L-189's check, called here because the scanner cannot call it.

    A scanner that is running is by definition not stale, so this has to
    be read before the suite touches anything.
    """
    lines = []
    try:
        import provenance_history
    except ImportError as exc:
        return ['Staleness check unavailable: %s' % exc]
    try:
        history = provenance_history.load_history(project_dir)
        lines.extend(provenance_history.overdue_lines(history))
    except Exception as exc:                          # noqa: BLE001
        lines.append('Staleness check failed to read the history: %s' % exc)
    return lines


# ============================================================
# MAIN
# ============================================================

def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    night = '--night' in argv
    ask_everything = ASK_EVERYTHING in argv
    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)
    if ask_everything and not night:
        # A switch that did nothing would read as one that worked.
        print('%s goes with --night, and nothing ran. By day the '
              'dashboard\'s "Horizons Check -- everything, now" asks JPL '
              'about everything.' % ASK_EVERYTHING)
        return 1

    print('=' * 70)
    if night:
        print('MAINTENANCE RUN, THE NIGHT SET -- its generators, then its '
              'checkers (L-485)')
    else:
        print('MAINTENANCE RUN -- generators, then checkers (L-188)')
    print('=' * 70)

    # Bracketed around the whole suite, so the report covers every
    # tool rather than the ones that happened to declare an output.
    tree_before = tree_snapshot(project_dir)

    # ---- staleness first, before the suite makes it fresh ------------
    for line in staleness_report(project_dir):
        print('  ' + line)
    print()

    # ---- the night set (L-485): which rows run, and why the rest do not
    generators, checkers_table, skipped = GENERATORS, CHECKERS, []
    if night:
        try:
            generators, checkers_table, skipped = night_rows(ask_everything)
        except ValueError as exc:
            print('NIGHT RUN: RED -- %s' % exc)
            return 1
        print('THE NIGHT SET -- %d rows run, %d skipped (each named)'
              % (len(generators) + len(checkers_table), len(skipped)))
        print('-' * 70)
        if ask_everything:
            for label, (args, words) in ASK_EVERYTHING_ARGS.items():
                print('  %s runs with %s: %s (up to %d minutes)'
                      % (label, ' '.join(args[1:]), words,
                         ASK_EVERYTHING_SECONDS // 60))
        for label, why in skipped:
            for i, piece in enumerate(wrapped('%s -- %s' % (label, why),
                                              66)):
                print(('  skipped ' if i == 0 else ' ' * 10) + piece)
        print()

    # (label, rc, seconds, note, output, is_checker[, report_only])
    # Checker rows carry the seventh field; generator rows stop at six.
    # Read it with a length guard, never by unpacking a fixed width.
    results = []

    # ---- generators ---------------------------------------------------
    print('GENERATORS -- regenerate every time; a no-op when nothing moved')
    print('-' * 70)
    for entry in generators:
        # An optional fourth field is a verdict hint, as on a checker row
        # (L-322 Stage D, patch D12). Read with a length guard.
        label, argv_tail, outputs = entry[0], entry[1], entry[2]
        gen_hint = entry[3] if len(entry) > 3 else None
        # A fifth field is the row's own time limit (L-485,
        # --ask-everything); without it, TOOL_TIMEOUT_SECONDS.
        limit = entry[4] if len(entry) > 4 else TOOL_TIMEOUT_SECONDS
        before = dict((path, snapshot(path)) for path in outputs)
        rc, output, seconds = run_tool(project_dir, argv_tail, limit)
        after = dict((path, snapshot(path)) for path in outputs)
        moved = [path for path in outputs
                 if before[path][1] != after[path][1]]
        written = [path for path in outputs
                   if before[path][0] != after[path][0]]
        if rc is None:
            note = 'DID NOT RUN'
        elif rc != 0:
            note = 'exit %d' % rc
        elif moved:
            note = 'rewrote ' + ', '.join(moved)
        elif written:
            note = ('unchanged (%d of %d rewritten, content identical)'
                    % (len(written), len(outputs)))
        else:
            note = ('unchanged (%d checked, not written)'
                    % len(outputs))
        # The hint is quoted whatever the exit code (L-431 build 3): the
        # Horizons check exits 1 when JPL disagrees or cannot be reached,
        # and its verdict line is what says which. Until then a failed
        # generator showed only its exit code.
        if gen_hint and rc is not None:
            verdict = line_containing(output, gen_hint)
            if verdict.startswith(gen_hint):
                verdict = verdict[len(gen_hint):].strip()
            note += ' -- ' + (verdict or 'no summary line printed')
        print_row(label, seconds, note)
        results.append((label, rc, seconds, note, output, False))
    print()

    # ---- checkers -----------------------------------------------------
    print('CHECKERS -- verdict informs the push call')
    print('-' * 70)
    for entry in checkers_table:
        label, argv_tail, hint = entry[0], entry[1], entry[2]
        report_only = entry[3] if len(entry) > 3 else False
        rc, output, seconds = run_tool(project_dir, argv_tail)
        verdict = verdict_from(output, hint)
        if rc is None:
            note = 'DID NOT RUN'
        elif rc == 0:
            note = (verdict or last_meaningful_line(output)) or 'passed'
        else:
            note = 'FAILED (exit %d)' % rc
            if verdict:
                note += ' -- ' + fit(verdict, 30)
        print_row(label, seconds, note)
        results.append((label, rc, seconds, note, output, True,
                        report_only))
    print()

    # ---- summary ------------------------------------------------------
    # A generator row is a 6-tuple and a checker row a 7-tuple, so the
    # report-only flag is read with a length guard rather than an index.
    checkers = [row for row in results if row[5]]
    failed = [row for row in checkers if row[1] != 0]
    report_only = [row for row in checkers if len(row) > 6 and row[6]]
    gating = [row for row in checkers if row not in report_only]
    total = sum(row[2] for row in results)

    print('=' * 70)
    if failed:
        print('  %d of %d checkers FAILED -- %.1fs total'
              % (len(failed), len(checkers), total))
        print('  ' + ', '.join(row[0] for row in failed))
    else:
        print('  %d of %d gating checkers passed -- %.1fs total'
              % (len(gating), len(gating), total))

    # Printed in BOTH branches on purpose. The scanner's count is the
    # number the push call turns on, so hiding it behind a failure
    # would be the same defect this block exists to remove. Each line
    # quotes the tool's own note -- the string already printed in its
    # row above -- rather than restating it, because a restatement is a
    # second copy of a number and free to drift from the first.
    if report_only:
        print('  %d report-only, exit 0 whatever they find:'
              % len(report_only))
        for row in report_only:
            print('    %-27s %s' % (row[0], row[3]))
            # L-269: under the scanner's verdict, each file whose Tier-1
            # rose since its previous run, read from its own output.
            if row[0] == 'Provenance scanner' and row[1] is not None:
                for line in scanner_risen_lines(row[4]):
                    for piece in wrapped(line, 62):
                        print('      ' + piece)
    print('=' * 70)

    # ---- what the run wrote (L-212) -----------------------------------
    # After the verdict block, because the verdict is what the push
    # call turns on. Printed whether or not anything changed: a run
    # that wrote nothing should say so rather than leaving the reader
    # to infer it from an absence.
    print_files_written(tree_before, tree_snapshot(project_dir))

    # ---- detail for failures only -------------------------------------
    # Indexed rather than unpacked: checker rows carry a seventh field
    # and generator rows do not, so a fixed-width unpack here raises on
    # the first checker row. It compiled cleanly and died on the run --
    # the compiler cannot see a tuple width.
    for row in results:
        label, rc, note, output = row[0], row[1], row[3], row[4]
        if rc == 0:
            continue
        print()
        print('-' * 70)
        print('%s -- %s' % (label, note))
        print('-' * 70)
        print(output.rstrip())

    if night:
        return night_verdict(project_dir, results, generators, skipped)
    return 1 if failed else 0


def night_verdict(project_dir, results, generators, skipped):
    """The night's last lines, and its exit code: 0 only on a clean night.

    Printed last, so it is the last thing in GitHub's log. A clean night
    writes the record; a red one writes nothing and names every reason.
    """
    problems, reported, inside = night_gate(project_dir, results,
                                            generators)
    print()
    print('=' * 70)
    for label in reported:
        print('  REPORTED, not red (R4): %s could not reach JPL; it keeps '
              'what it had' % label)
    if problems:
        print('  The night commits nothing, for %d reason(s):'
              % len(problems))
        for line in problems:
            for i, piece in enumerate(wrapped(line, 64)):
                print(('    - ' if i == 0 else '      ') + piece)
        print('NIGHT RUN: RED -- %s' % '; '.join(problems))
        print('=' * 70)
        return 1
    write_night_record(project_dir, results, skipped, reported)
    print('  wrote %s, the last clean run' % NIGHT_RECORD)
    print('  allowed files changed: %s'
          % (', '.join(inside) if inside else 'none'))
    print('NIGHT RUN: CLEAN -- %d rows run, %d skipped, %d reported'
          % (len(results), len(skipped), len(reported)))
    print('=' * 70)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
