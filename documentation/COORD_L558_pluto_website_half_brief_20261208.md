<!-- Doc-Kind: hand | A coordinating brief for one Code session in the website's repository: two small jobs, a stop, then Part 4 of Pluto's fold (L-558). Written once; then history. -->
# Pluto's fold, the website's half (L-558), with two small jobs ahead of it

Built on orrery aba2fc343b57e6bb8450d6b9af3793c3babd465b at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 63890b017d0226598e53b99ae6d149a7e1995805 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io, both read
live Dec 8, 2026, 18:10 UTC.
Tony's local folders: orrery
C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
website
C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\
Type: BRIEF for a BUILD session (Claude Code, in the website's folder).
Companion: `COORD_L558_pluto_fold_brief_20261207.md`, whose Parts 3 to 5
this carries on; it left Part 4's prompt to be written now.
By Claude Fable 5.2, the coordinating session of Dec 7 (no code), on
Tony's word of Dec 8, 11:39: "can you combine the google analytics with
the part 4 prompt?"

## The job, in order

1. JOB 1: one sentence on the room page's opening gate (L-578 (visitors
   may stop at the opening view)).
2. JOB 2: the clock walk's runner names the same last minute as the
   page (L-485 (the nightly run)).
3. The website's maintenance run whole. STOP, with a report and Tony's
   look list. Tony commits, pushes and runs the live check.
4. PART 4, on Tony's word and not before: Styx, Nix, Kerberos and Hydra
   served, the Pluto system's opening, its mark and its boxes. The
   served cache rebuilt against JPL before the push. STOP.

Edit the website's repository only. No file of the orrery's folder is
written: the report says what the ledger and Where We Are need, and the
coordinating close (Part 5) writes them.

## Read first

- `documentation/WHERE_WE_ARE.md`, then this brief whole.
- For Jobs 1 and 2: `documentation/REVIEW_L558_pluto_part3_fix_20261208.md`
  (the counting tag), and L-485's and L-578's notes of 2026-12-08.
- For Part 4: `documentation/DESIGN_L558_pluto_fold_20261207.md`,
  sections 1.2, 1.7, 1.8, 2 (rulings 1 to 5 and 9 to 11), 3, 5 and 6;
  Build A of `documentation/COORD_L558_neptune_website_half_brief_20261207.md`,
  the file-by-file pattern; L-558's notes of Dec 7, night, and Dec 8.
- The skills, whole, from the orrery's folder: interactive-exhibit
  (1.50) and gallery-cache-builder.

## What stands today (read Dec 8; check each again at your first gate)

- TONY PUSHED THE EXPORT HIMSELF. His maintenance run of Dec 8 (55 of
  55, at orrery 91e62718) is committed and pushed, website 63890b01,
  17:48 UTC: `data/objects_config.json`, `data/objects_export.json` and
  `.sha`, `data/constants_export.json` and `.sha`,
  `data/drawings/pulled_at.sha`, `MODULE_ATLAS.md`, `MODULE_INDEX.md`.
  Read as data, the list's only change is the mirror's: Pluto and
  Charon gained description, horizons_name, info_url and period, and
  `pluto_barycenter` its ruled description; 145 objects, none added.
  So those three boxes carry their new words on the live site from
  that push. His folder should now be clean: confirm it at your first
  gate, and stop if it is not.
- THE PINS ARE ONE PUSH BEHIND. The website's `.sha` pins read orrery
  91e62718; the orrery is at aba2fc34 (the fix: the same six Pluto
  periods, other records renewed). The night Tony started by hand at
  17:50 UTC (run 20261208T175032Z) pulled aba2fc34, printed "NOT YET ON
  THE WEBSITE (4): styx, nix, kerberos, hydra", built the cache with
  145 objects and none held, and passed 54 of 55 checkers. It was red
  on "Clock walk" alone (Job 2) and committed nothing. He may have run
  it again since: read GitHub's commits, and pull if one has landed.
- SO YOUR OWN MAINTENANCE RUN MAY MOVE THE PINS to the orrery's HEAD,
  if no night has. Those files ride the first stop's commit, as a
  build's always do. Name them in the report, and say what changed in
  the list, read as data.
- THE LIST: `pluto_barycenter` (parent sun, id 9), `pluto` and `charon`
  (parent `pluto_barycenter`, centre '@9'). None of the three has an
  `arrival` block; `neptune` has one.
- THE EXPORT at aba2fc34: styx 905, nix 902, kerberos 904, hydra 903,
  each id_type 'majorbody', its period around '@9', once around
  20.1619, 24.8547, 32.1680 and 38.2020 days; Pluto and Charon 6.387222.
  Pluto's and the barycentre's id_type are blank there, and the mirror
  skips a blank.

## Job 1: the gate's sentence

`interactive.html` line 1925, in the opening gate: "No data leaves your
device." The Google Analytics tag (lines 616 to 621, pushed Dec 7) loads
before the gate is answered, so the sentence is untrue of the page.

RULED (Tony, Dec 8, in his run record: "yes."): that sentence becomes
"The orbital calculations run on your device. This site counts page
visits with Google Analytics." The sentence on Pyodide before it and
"First load downloads approximately 10 MB." after it stay as they are.

With it: the visitor-counting row of `INTERACTIVE_AS_BUILT.md`; any
check, walk or page that quotes the old sentence (search the whole
repository for "No data leaves"; this session searched the page only).
The report says how Tony sees the gate again on his phone.

## Job 2: the clock walk's runner

The page freezes at the window's last whole minute after stepping 0.6 s
back from the window's end (`gallery/scene_moment.js`, `lastMinuteMs`,
END_MARGIN_MIN 0.01). `tools/headless/run_walk.py`, `last_minute` (line
206), floors with no step back. An end in the first 0.6 s of a minute
gives two different minutes, and the walk's frozen step fails with "the
payload was not built at ... -- rebuild it at that minute". That was
the red night of Dec 8: the page 17:08, the runner 17:09.

Wanted: the runner and the page name the same minute for every end. Show
it failing first, on a served window ending 0.3 s past a whole minute,
and passing after; leave a check that would catch the two drifting
apart again. The page's rule is not changed. If you read the cause
differently, say so before you edit.

## The first stop

The maintenance run whole (`gallery_maintenance_run.py`), then the
report: what changed, by file; what the run's generators wrote; the
three boxes as the page prints them. Tony's look list on his phone:
the gate's words; and Pluto's box, Charon's box and the Pluto system's
box, if he has not looked at them since his push of 17:48 UTC.

## Part 4: the four small moons and the Pluto system

On Tony's word. He gives it after the coordinating session has reviewed
interactive-exhibit 1.50's additions against the website, which no
second session has done. If a sentence of that skill and the page
disagree, say so in the report and follow the page.

Neptune's Build A edited, by name: `tools/gallery_cache_builder.py`,
`data/objects_config.json`, `tools/test_gallery_cache_builder_offline.py`,
`tools/headless/walk_solar_system_drawer.js`,
`documentation/smoke_solar_system_figures.js`,
`tools/check_as_built_names.py`, `INTERACTIVE_AS_BUILT.md`,
`CACHE_BUILDER_AS_BUILT.md`. Map first; the design record says the
builder needs no new centre ('@9' is in `CENTER_SLUG_MAP`).

What is built, each by its ruling in the design record's section 2:
- THE FOUR MOONS (ruling 1), their facts by the mirror from the export
  and never typed. Compare the list before and after as data, and name
  everything that changed besides the four.
- THE OPENING (ruling 2): Centre on the Pluto system opens on the
  barycentre's mark with Pluto and Charon ticked and the four small
  moons unticked. Neptune's `arrival` block ticks all of a centre's
  children or none (`moon` true or false). Read whether it can say "two
  of six" before building, and put it to Tony if it cannot.
- THE MARK (ruling 3): an open white square. The record found the
  website's square at `interactive.html` line 4724 at 768d1c98; read
  what it draws today.
- THE BOXES (rulings 4, 5, 9, 10, 11). The words come from the export.
  ONE THING TO PUT TO TONY BEFORE BUILDING: ruling 5 words a small
  moon's distance line "<n> km from the center of mass of Pluto and
  Charon", and the Part 3 report worked Pluto's own line as "from the
  Pluto-Charon barycenter". Report what the page prints on that line
  for all six, beside the ruled words. The four small moons print four
  figures with the fallback's sentence; Pluto and Charon print by the
  PLU060 row. Each period prints as exported.
- THE BUILDER'S OWN MEASURES, reported for all six: orbits a night or
  several a day and the worst slip (L-567 (several orbits a day)); the
  opening's frame and Hydra's when ticked, by the one framing rule.
- THE WALK'S Pluto section, with a check shown able to fail; both
  as-built pages. One line rides along: `INTERACTIVE_AS_BUILT.md`, the
  one framing rule, still says "by its far end" beside its own correct
  measure, along the widest side (interactive-exhibit 1.49).
- THE SERVED CACHE REBUILT AGAINST JPL BEFORE THE PUSH, then the
  maintenance run whole.

STOP with the report and Tony's look list on his phone: what Centre on
the Pluto system opens on; the white square; Pluto's box, Charon's and
one small moon's (Styx's); Hydra ticked, for the frame; the Pluto
system's box; Find, typing "Pluto".

## Not verified by this brief

- The window's end on the red night: an estimate (near 17:09:00.3) from
  the swap's time, since a red night commits no cache. The two rules
  were read in the code at b306cfec.
- Where else "No data leaves" is quoted, outside `interactive.html`.
- Whether the `arrival` block can tick two of a centre's six.
- interactive-exhibit 1.50's additions.
- Tony's website folder since his push of 17:48 UTC: not read.
- Every count of checks named here is the session's or the night's that
  ran it; this session ran none.

## Starter prompt

```
This is a Code session in the website repository,
tonyquintanilla.github.io: two small jobs and a stop, then Part 4
of Pluto's fold (L-558).

Start from the orrery's documentation/WHERE_WE_ARE.md. Then read,
in the orrery's documentation folder,
COORD_L558_pluto_website_half_brief_20261208.md whole, with what
it lists under "Read first" for Jobs 1 and 2.

First the session-start gates: both HEADs, git status in both
folders, and the skills you read. If either folder is not clean,
stop and tell me what you found. Pull the website if a night has
committed.

Then Job 1, the gate's sentence, and Job 2, the clock walk's
runner. Then the maintenance run whole. STOP with your report and
my look list.

Part 4, when I say and not before: read the rest of "Read first",
map, put the brief's two questions to me before you build, then
build, and rebuild the served cache against JPL before I push.
STOP with your report and my look list.

Edit the website's repository only. One question at a time, in
plain words.
```
