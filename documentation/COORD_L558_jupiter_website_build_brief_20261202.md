<!-- Doc-Kind: hand | The designer's brief for one Claude Code session: Jupiter's website half (L-558, session 2 of 2), with L-567 (several orbits a day for fast moons) brought in by Tony's ruling of Dec 2, L-557's measure of the page's own miss, L-536's period and L-566's slice. Part 1 the data and the measure, then a STOP; Part 2 the page's code. Communication; written once. -->
# Brief: Jupiter's website build, with several orbits a day for fast moons (L-558, L-567, L-557, L-536, L-566)

Built on orrery 403c02c5df34fed8501f8314a061ac8f713fcb91 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 4483992a3404d1fb05327767e79004257d95d6b6 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-02, 09:48 and 10:40 Chicago. Tony's orrery
folder was ahead of GitHub by documents only (Where We Are, the ledger,
`HANDOFF_coord_20261202_mirror_and_nights.md`, the coordinating brief,
the two findings of Dec 2, this brief and its worksheet), unpushed when
this was written. Seven of the website's page files were compared with
his folder by size and matched; git was not run on his computer.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: BUILD BRIEF, for one Claude Code session on Tony's computer, from
the design session (Claude Opus 5.5, talk-only). From
`documentation/COORD_L558_jupiter_website_session_brief_20261202.md`
(the coordinating session's brief, Claude Fable 5.2). Tony, Dec 2, 09:26:
"Design will be assigned to an Opus session. And build to a Code session
as directed by the designer. We review here. And we close here." So the
build's reports go to the coordinating session, which writes the ledger
and Where We Are. This session writes neither.

## In one paragraph

Jupiter's seven other moons join Io on the website. The fast ones are
drawn from several orbits a day, so that no moon is ever drawn more than
2.4 degrees around its orbit from where JPL puts it. Each night measures
every body's miss one and two days on; the box prints the distance
rounded to its own miss and, where larger, how far the dot may be from
JPL's place. A moon's period prints as the time once around. Part 1 does
the data and the measure and STOPS for Tony's look at the table. Part 2
does the page's code. Nothing is pushed between the two.

## Rulings this session (Dec 2, Chicago; Tony's words whole)

- The inner four, put to him with the finding's measure (Metis 16
  degrees a day, where his ruling of Nov 30, 18:16 was given on 1.7):
  10:01, "This is not a unique case. All fast moons do this. What did we
  do for Mars?" Answered: nothing special; Phobos slips 1.7 degrees over
  two days, Metis 35.
- 10:04: "Do L567 now". L-567's own Gap ("not before Jupiter's fold is
  done") is overruled. The four inner moons go live in this build, with
  the cure.
- 10:15, the question he set: "I think the question is how much slip is
  acceptable for the visitor? 1 deg for Phobos vs 16 deg for Metis."
  Shown a drawing of 1, 2, 3 and 5 degrees at phone scale (the dot 6 to
  7 pixels, `render_objects.py` lines 39 and 70).
- 10:27, THE LIMIT: "2 deg rounding down so up to 2.4 deg is accepted."
  A body's drawn place may be up to 2.4 degrees of its own orbit from
  JPL's place, the worst over the two days one night's data is used.
  This replaces L-567's yardstick of Nov 30 (the drift below the body's
  evidence) for choosing the spacing; the box's figures still follow the
  measured miss (ruling Q, Dec 1, 11:15).
- 10:28, THE MECHANISM: "Yes", to several orbits a day for a body over
  the limit, the page using the orbit nearest the minute shown. Not
  chosen: fine points on the spacecraft path (L-538's capture layer).
- The measure behind them:
  `documentation/worksheets/measure_L567_metis_slip_hourly_20261202.md`.
  Metis: 0.63 degrees 2 hours from its orbit's moment, 1.74 at 3, 3.11
  at 4. So an orbit every 6 hours keeps it at 1.74; every 8 does not.

- A FORECAST, NOT A RULING: Mars stays as it is. Phobos's 1.7 degrees
  over two days is the survey's middle figure over 15 nights
  (`SURVEY_L557_real_miss_and_period_20261130.md`, section 2); on its
  worst night it may be about 2.1 (the coordinating review's estimate).
  On any night it measures over 2.4, Part 1's item 3 gives it several
  orbits by the same rule.

REVISED, Dec 2, after the coordinating session's review
(`documentation/REVIEW_L558_L567_website_build_brief_20261202.md`,
Claude Fable 5.2), which Tony sent to the designer at 11:31. Its seven
points are taken: the cache rebuilt before the push (the new section
"The push sequence"); the orbit list runs 72 hours and the page knows
when the minute is past it (Part 2, item 1); Tony's mornings while the
build is unpushed (the same section); a fast moon's distance rounded to
its miss at its own spacing (Part 1, items 2 and 3); the slip tested at
every sampled time, not the half-way time alone (Part 1, item 3); five
more readers of an orbit (Part 2, item 1); Phobos (above, and "Not
verified").

Earlier rulings this build carries, each with its record: Q, E2, P and
sentence 6 (`DESIGN_L536_L558_review_rulings_20261201.md`, sections 1 to
3); which moon carries which sentence (its section 5: sentence 8 for Io,
Europa, Ganymede; sentence 5 for Callisto and the inner four); NASA's
sentences, the fold's order, what rides along and the build's shape
(`DESIGN_L558_jupiter_fold_20261130.md`, sections 2, 5, 6, 7); the
period (`DESIGN_L557_L536_period_miss_fallback_20261201.md`, sections 1
and 2). WITHDRAWN, do not build: that record's sections 3 and 8, panel
lines A to D, sentence F (Dec 1, 10:26 and 12:23).

## Read first

1. This brief, whole.
2. The coordinating brief named above: its "What the session carries"
   A to F, "Checks only a night can make", "Not verified".
3. The records above, by the sections named.
4. `FINDING_L557_inner_moons_real_miss_20261202.md` and the worksheet.
5. Skills, in full where their rules govern: gallery-cache-builder
   ("Adding a new object", "A config change is not deployed until the
   cache is rebuilt", the hold, the swap), gallery-assembler,
   interactive-exhibit ("Only two tools write the served config", the
   walks, Mode 5), orrery-coding-conventions (the six consumers),
   provenance-discipline (A Computed Position Prints What Its Errors
   Earn; the display style), horizons-orbital-mechanics (A Moon's Period
   Is the Time Once Around), safe-file-editing, agentic-pre-test.

## The start

- Both HEADs, and `git status` clean in both of Tony's folders, after his
  morning pull; else stop and say so. Name each skill read and its
  version line (CLAUDE.md).
- Map before editing (Check All Parallel Pipelines). Found by this
  design session at 4483992a, read, not run:
  - A MOON'S PLACE is worked out from `rec["osculating"]` by
    `render_orbits.propagate_marker` in: `gallery/assembler/compose_children.py`
    (lines 96 to 133, every moon in the Solar System room);
    `gallery/assembler/assemble.py` (lines 102 to 129);
    `interactive.html` lines 3252 and 3271 to 3279 (the Earth room's Sun
    direction and the Moon's arc). `cache_reader.require_orbit_payload`
    (line 87) hands it out.
  - A MOON'S DISTANCE prints through `distanceLine`
    (`gallery/solar_system_figures.js`, line 423), called from `childBox`
    (line 856), `interactive.html` line 4745 and
    `gallery/earth_geometry.js` line 773. It reads the trust block's
    `rate_deg_per_day` (line 444, a straight line), served by the page's
    Python at `interactive.html` lines 3333, 3563 and 3736.
  - A PERIOD prints through `periodLine` (line 608), called from
    `childBox` (line 875), `interactive.html` line 4775 and
    `earth_geometry.js` lines 526 and 796. Nothing reads "once_around".
  - The night's measure is `measure_trust`
    (`tools/gallery_cache_builder.py`, line 1082); one orbit a body comes
    from `fetch_elements` (line 682) in `process_object` (line 1609).
  Confirm each is live (called, not only defined) and name any other
  found. The orrery's three consumers are untouched by this build, but
  for sentence 8's words (Part 2, item 9).

## Part 1: the data and the measure. Then STOP.

1. THE SEVEN ENTRIES. Europa, Ganymede, Callisto, Metis, Adrastea,
   Amalthea, Thebe in `data/objects_config.json`: each entry's frame
   written by hand as Io's is (slug, name, horizons_id, id_type
   "majorbody", category "moon", parent "jupiter", canonical_center
   "@599", center_slug, canonical_frame "parent-relative",
   trajectory_of null, trace_policy "none", features {}), its ids and
   names read from the orrery's export, never typed from memory; every
   other field filled by `tools/mirror_objects.py` and
   `tools/mirror_constants.py` from the export (NASA's sentence, its own
   page, the period with its "once_around"). The fold's order by the rule
   of Nov 7 (record section 5); a tap near Jupiter measured. The offline
   suite's mocks and its count, by "Adding a new object". The mirror's
   check form then names none of the seven.
2. THE MISS, EACH NIGHT (L-557; Dec 1, 09:38, 09:51). For every body
   served an orbit: JPL's positions one and two days after the orbit's
   moment; the page's worked-out place there; the miss in position (km,
   and degrees of the body's own orbit, seen from its centre) and in
   distance from its centre (km); the worse of the two days for each.
   Served in the body's entry beside the trust block. For a body given
   several orbits (item 3), the miss served for the box is the one at
   its spacing, both figures: the worst slip in position and the worst
   miss in distance from its centre, over item 3's sampled times. The
   one-and-two-day figures stay in the table as what one orbit a night
   would have given. The trust block,
   the served window and the hold (L-525) are NOT changed by this item:
   they are another rule's, and nobody has ruled on moving them.
3. SEVERAL ORBITS A DAY (L-567; Dec 2, 10:27, 10:28). For a body whose
   item-2 miss passes 2.4 degrees: the night serves orbits from JPL at a
   fixed spacing, covering the orbit's moment to 72 hours on, in an
   ordered list beside `osculating`, which stays as tonight's (every
   reader that is not moved keeps working). 72, not 48, measured from
   the website's night commits on GitHub, Nov 1 to Dec 2 (56 commits):
   a night lands 0 to 23 hours after 00:00 UTC of its day, 16.5 on
   average (the first version of this brief said about 11, from Dec 2
   alone); from one night's 00:00 to the next night's arrival took more
   than 48 hours 4 times in the month and more than 72 once (89 hours,
   Nov 14 to 17). 72 covers all but that one; the rule past the end of
   a list (Part 2, item 1) covers it. Tony, 12:28: "from 11/14-11/17
   four scheduled nights failed, red. but we fixed their causes. so
   that may be a false signal." At 6 hours apart a fast moon is served
   13 orbits a night (9 at 48 hours); the build reports each body's
   count and the questions asked of JPL. The spacing is the widest of 12, 8, 6, 4, 3, 2 and 1
   hours whose worst slip stays at or under 2.4 degrees, measured that
   night against JPL's positions at every 15-minute sample from each
   orbit's moment to the half-way time on both sides, never the half-way
   time alone. No count of samples is required (the coordinating
   review's second point 3; Tony, 13:44: "Three minutes seems too much to
   me. No one is looking that closely at a phone that has no coordinate
   numbers."): the slip grows smoothly, and any rise and fall in it comes
   from the moon's own trip around its planet, which for Metis, the
   fastest, is 7.2 hours, 28 samples a trip. One hour is the ceiling: a body still
   over it is served at one hour, and the night's title names it (a new
   title word, said, not red, as the others are).
   THE QUESTIONS TO JPL, KEPT FEW (Tony, Dec 2, 13:06: "Can we
   Reasonably reduce the fetch?"). What costs a night is the number of
   questions, not the rows in an answer: one question can return
   thousands of rows (CAPTURE_ROWS_PER_QUESTION, 40,000; Juno alone
   asks about 35 questions a night, measured Nov 24). So:
   a. The one-and-two-day moments of item 2 ride in the question the
      trust check already asks (`_fetch_check_vectors`, a list of
      moments): no new question for any body.
   b. A body over the limit gets TWO questions more, no others: its
      orbits every hour over the 72 hours (one question, at a step; 73
      rows), and its positions every 15 minutes over the same span (one
      question, at a step; 289 rows). Every spacing from 12 hours down
      to one is judged from those two answers on the night's own
      computer; the orbits served are the chosen spacing's, taken from
      the hourly list. No spacing is asked of JPL twice.
   c. A list of moments is refused past a few hundred (measured Nov 24),
      so (b) asks by start, stop and step, never by a list.
   Confirm that Horizons gives orbits at a step in one question for a
   moon; if it does not, say so at the stop before finding another way.
   The report gives the night's questions, its run time and the served
   size, beside a night without this build.
4. THE TABLE (L-567's discovery). One file,
   `documentation/REPORT_L567_slip_table_<date>.md` in the orrery:
   every body served an orbit, by name, with its centre, orbit size, the
   item-2 figures, whether it passes the limit, the spacing item 3 chose
   and its worst slip, and the served size each adds. Count and names.
   Made from a run against real JPL, by gallery-cache-builder's dry run,
   never writing Tony's served cache.
5. Checks: the offline suite; the mirror's suite; the pre-test.
   Planted faults that must fail, and do: a slip over 2.4 served at a
   wider spacing; an orbit list not in time order; a miss measured from
   a different orbit than the one served.
6. THE ORRERY'S HALF, so it can be pushed at the stop (the coordinating
   review's second point 2). The website takes the orrery's export only
   from GitHub (`tools/pull_objects_export.py`, lines 60 to 80), so the
   orrery's changes must be pushed before the website's last run can
   use them.
   a. THE MORGADO FIGURES. Each of Io, Europa and Ganymede carries, in
      the orrery's objects export, a block for its check: the paper, its
      full address, and each night's year and kilometres (Io 2021, 25.5;
      Europa 2017 and 2019, 1.2 and 16.0; Ganymede 2016 and 2020, 26.3
      and 18.0), built from where they live today
      (`position_accuracy.py`, lines 246 to 250), one home, by
      provenance-discipline. Not a constants row: that would need a new
      evidence kind, which nobody has ruled.
   b. SENTENCE 8 in the orrery, by the ruling below (Visitor words, 2):
      its first three sentences only; no clause about the i button,
      since the orrery's card does not show the check yet.
   c. The export written, its tests run, the maintenance run green.
   WHAT THE WEBSITE'S NIGHT DOES between the orrery's push and the
   website's: read in the code, not run, its objects mirror copies only
   the fields it names (`tools/mirror_objects.py`, lines 225 to 227),
   so the new block arrives in `data/objects_export.json` and is copied
   nowhere; nothing on the page changes, and the title still names the
   seven moons. The build confirms it with the mirror's check form on
   the new export before the stop, and names any field it would write.

STOP. The report goes to the coordinating session and Tony: the table,
which bodies get several orbits and how many, the night's questions,
run time and served size, item 6's confirmation, and anything that
surprised. Tony looks on his computer. Then, on his word: Tony commits
and pushes the orrery's half only (item 6, the report and the table);
the website folder stays untouched. Part 2 waits for his word, and for
the owed words below to be approved.

## Part 2: the page's code

1. ONE RULE FOR WHICH ORBIT. A helper in the assembler returns, for a
   body and a minute, the served orbit nearest that minute, else
   `osculating`. Every place in "The start" that places a body goes
   through it, and so does the drawn ring, so a dot sits on its ring.
   The boxes' readers of an orbit's source, size and shape go through it
   too, so a box describes the orbit its dot is drawn from:
   `interactive.html` lines 3561, 3595 to 3599, 3732 and 3746 to 3747
   (found by the coordinating review), and any other found.
   An orbit older than two days: the page says so and shows no second
   figure (`REVIEW_L536_L558_orrery_brief_20261201.md`, its last
   section). PAST THE END OF A LIST, the same rule: a minute later than
   the last served orbit by more than half its spacing is treated as an
   orbit older than two days, the same words, the same printing; the
   list's last orbit may be only hours old then, so the age alone does
   not catch it. A BODY WITH NO SERVED MISS (an old cache, a held body,
   a measure that failed) takes the path the page has today when no
   measured error is served (`distanceLine`, lines 436 to 441): no
   distance, the i panel saying why. Planted faults: a list ended; a
   miss missing; a box describing tonight's orbit while its dot uses
   another.
2. THE BOX (Q, 11:15): the distance rounded to its own miss in distance,
   and, when larger than the place the distance is rounded to, "The moon
   is drawn within about N km of where JPL puts it." N is the served
   miss in position: for a body given several orbits, the worst slip at
   its spacing; and its distance is rounded to its miss in distance at
   that spacing, not to the one-and-two-day figure (Part 1, item 2).
   Filled by the page, never typed. Sentence 6's new words
   (11:36) replace WORDS_DRIFT (line 241) and its allowed line
   (`documentation/smoke_typed_facts.js`, line 195).
3. THE PANEL LINE E2 (11:26), for bodies whose box shows the second
   figure; its variant for a body given several orbits is owed (below).
4. THE PERIOD, sentence P (11:36): `periodLine` prints the served
   "once_around" sentence where present, else today's line. The three
   allowed lines (`smoke_typed_facts.js`, lines 181, 186, 192, the last
   Tony's stopgap of Dec 1, 23:20) give way to P's pattern where P
   prints. The Moon 27.3216, Phobos 0.318910, Deimos 1.262442 and Io
   1.76914 change with it; Titan and Charon keep their line.
5. CALLISTO OUT of CHECKED_NAMES (line 254) and of RULE_CHECKED
   (`documentation/smoke_solar_system_figures.js`, line 270).
6. THE PANEL'S CITATIONS (L-566's slice): `childBox` (line 827) hands
   the panel each moon's accuracy citation, a live link wherever a
   source is cited, Phobos and Deimos with their heading "JPL's published
   accuracy"; Morgado et al. (2022) named for Io, Europa and Ganymede.
7. RIDING ALONG: L-565 (the drawer's fold arrows, `groupArrow`,
   `gallery/solar_system_drawer.js` line 587), two larger sizes for
   Tony's pick on his phone; L-515's leftover 3, a view centred on
   Jupiter kept in the shared link (`gallery/scene_address.js`,
   `gallery/view_centre.js`).
8. The walk's expectations and the smoke suites, in the same sitting
   (L-545). The pre-test.
9. THE WEBSITE'S OBJECTS MIRROR learns the check block of Part 1, item
   6, and copies it to the three entries; the panel shows it under the
   Morgado line. (Sentence 8 in the orrery was done in Part 1.)
10. SKILLS: one bump each of gallery-cache-builder (the miss each night;
   several orbits a day, the limit and the ceiling), gallery-assembler
   (the nearest orbit), orrery-coding-conventions and interactive-exhibit
   (the visitor-words rule's reach, the packed clause, the test:
   `DESIGN_L536_L558_review_rulings_20261201.md`, last section).
   `skills_index.py` run. Tony reinstalls; the next session compares.

## Visitor words: three approved, one owed at the stop

Each was drafted by the design session, run through the test (the
rulings record's last section) and then shown to Tony. Wire them as
written; numbers in brackets are filled by the page, never typed.

1. THE PANEL LINE NAMING MORGADO'S CHECK, for Io, Europa and Ganymede.
   APPROVED Dec 2, 12:28 ("yes on Morgado"). Shown for Io:
   "Other astronomers have checked where JPL places Io. Morgado and
   colleagues (2022) watched Io pass in front of a distant star, which
   shows very precisely where the moon was. On the night they measured,
   in 2021, JPL's place for Io was within about 26 km of theirs. The
   check covers one night only, and it measures where Io was across the
   sky, not how far it was from Earth."
   The same lines for Europa ("On the two nights they measured, in 2017
   and 2019, ... within about 16 km") and Ganymede ("... in 2016 and
   2020, ... within about 26 km"); the paper's full address on the line
   under it (arXiv 2203.11711 is in the rulings record, section 5; use
   the journal's DOI if the build reads it from the paper). [Moon],
   [the night / the two nights], [years] and [N km] come from stored
   figures: TODAY THEY ARE NOT SERVED, only written in the orrery's
   `position_accuracy.py` (the five offsets worked to 25.5, 18.0, 16.0,
   1.2 and 26.3 km by the build of Dec 1). Part 1 stores them in the
   orrery as provenance-discipline requires, exports them, and mirrors
   them to the website; N is the worst of a moon's nights, to the whole
   km.
2. SENTENCE 8, its plain rewrite, in the website and the orrery alike.
   APPROVED Dec 2, 12:32 ("yes"):
   "Worked out from JPL's orbit and shown to four figures. JPL does not
   say how precisely it knows this position. Measurements by other
   astronomers agree with JPL's place closely enough for four figures;
   they are listed under the i button."
   It replaces WORDS_CHECKED in `gallery/solar_system_figures.js` (line
   243) and `position_accuracy.py` (line 332), with their test lines.
   THE LAST CLAUSE, RULED Dec 2, 13:49 ("yes to both", to the clause
   printing only where the i button shows the check, and the check
   reaching the orrery's cards; 13:54, "Yes", to the cards waiting for
   their own build): "; they are listed under the i button" prints
   ONLY where the i button shows that body's check. On the website,
   after this build: Io, Europa and Ganymede (the Morgado line). Every
   other body that prints sentence 8 (Titan, Charon, Bennu, Halley,
   Ikeya-Seki on the website; all eight in the orrery) ends at "closely
   enough for four figures." The coordinating review found no check
   stored or shown on the website for Titan, Bennu, Halley or
   Ikeya-Seki (its second review, point 1); they are a gap for L-566
   (the panel's words), recorded, not built here. The clause is chosen
   by whether the body's served entry carries a check block, never by a
   typed list of names; a planted fault: the clause printed for a body
   with none.
3. "JPL" EXPLAINED ONCE ON THE PAGE. APPROVED Dec 2, 12:33 ("yes."):
   "JPL is NASA's Jet Propulsion Laboratory, in California. Its
   scientists work out where the planets, moons, comets and spacecraft
   are, and publish those positions in a service called JPL Horizons.
   Each night this page takes its figures from there."
   Placed where a visitor first meets "JPL" (most likely the i panel's
   opening); the build finds the place and reports it.
4. E2 FOR A BODY GIVEN SEVERAL ORBITS A DAY (Metis, Adrastea, Amalthea,
   Thebe by Part 1's table, `REPORT_L567_slip_table_20261202.md`).
   Drafted at the stop. APPROVED Dec 2, 16:06 ("Yes and remember to use
   non compressed language for a visitor"); on that reminder the
   designer found "13 orbits" would read to a visitor as 13 trips
   around the planet, and the corrected words were APPROVED at 16:17
   ("Yes"). Shown for Metis:
   "Metis circles Jupiter so quickly that one description of its orbit
   a night would not keep up with it. So each night this page gets [13]
   descriptions of Metis's orbit from JPL, one for every [6] hours over
   three days, and works out where Metis is from the one nearest each
   moment. Between two of them, that worked-out place slips from where
   JPL itself would put Metis: by up to about [4,300] km. We check this
   slip every night. Metis's distance from Jupiter is off by less than
   that, which is why the box shows two numbers."
   [Metis], [Jupiter], [13], [6] and [4,300] are filled by the page:
   the body, its centre, the count and spacing of its served list, and
   its served miss in position at that spacing, printed by the digits
   rule. Printed in place of E2 (Dec 1, 11:26) for a body whose entry
   carries an orbit list; E2 stays for every other body.
   In Part 2, item 3, read "its variant ... is owed" as this line.

## What a night and a visitor meet

Nothing is pushed until both halves are built and checked on Tony's
computer and the cache is rebuilt (below). Read in the code, not seen:
data alone, under today's code, would print sentence 8 on Callisto,
fetched periods on every moon, and draw Metis 16 degrees off under
sentence 6's old words; code alone, over today's cache, would list eight
moons over data that holds one, with no miss and no orbit lists.

## Your mornings while the build is unpushed (Tony)

From Part 1's start until the push sequence, do nothing in the website
folder: no Pull, no Commit. The night writes `data/objects_config.json`
too (seven of its commits since Nov 20 touched it: 8f58d9b5, a811d350,
fafdaeb6, 95bdd6a0, 2f3e7725, 52311532, dd346cbe), and the build holds
its own edits to that file, so a pull in between could meet a conflict.
The orrery folder: pull each morning as usual. Part 2 opens with the
gates again: both HEADs, and `git status` in both folders, where the
website's shows Part 1's changes and nothing else, each named.

## The push sequence (gallery-cache-builder: A config change is not deployed until the cache is rebuilt [CRITICAL])

After Part 2 and its checks, in one sitting, the session and Tony
together; Tony at the buttons:
1. Tony, in GitHub Desktop, both folders: Commit the build's files. Do
   not Push.
2. Tony, website: Pull origin. If Desktop reports a conflict, stop and
   tell the session; it settles `data/objects_config.json` by running
   the two mirrors again, never by hand.
3. The session runs the builder on Tony's computer against real JPL,
   writing his served cache, then the maintenance run. It reads the
   served index back for the eight moons: each served, each miss
   present, each fast moon's orbit list with the spacing the Part 1
   table gave, or the difference said.
4. Tony: Commit the cache and the config together; Push origin, website,
   then orrery (Part 2's skill bumps and report), at once, before the
   next night. Step 3's run uses the real pulls from GitHub, the orrery's
   half already there since the stop: a rehearsal of the night, which
   Dec 1's offline run could not give.
The first night after that is the night's check (below). The story
behind step 3: the push of Sep 17 (L-336), the Sun's room showing 9 rows
of 18 on Tony's phone while the maintenance run printed 11 of 11.

## Checks only a night can make (L-554)

Not counted as checked until a whole night has run on both halves:
- the night's title no longer says "NOT YET ON THE WEBSITE";
- Typed facts against the night's served words: the seven moons'
  sentences, sentence P, sentence 6, the box's second line;
- the miss measured against JPL, live, for every body, and the spacing
  each fast moon is given, matching the Part 1 table or said where not;
- the night's counting rows (Cache in step, Tree parents, Horizons
  confirmations) with seven more;
- the night's run time and the served size, beside the night before.
The walk's expectations are updated in the same sitting (L-545). Then
Tony's phone look (Mode 5): Jupiter's fold, a fast moon's box, the
arrows' two sizes.

## Out of scope, recorded, not chased

The orrery's i button and `info_dictionary.py` (Tony, 13:49 and 13:54):
the orrery's encyclopedia card moves to the website's words, and the
dictionary leaves the scanner and goes to the archive, AS ITS OWN ORRERY
BUILD AFTER THIS ONE; the Morgado check reaches the orrery's cards
then. Its parts, measured Dec 2: 70 of the dictionary's 182 cards have
no website words yet (Saturn's moons, the shells, the Earth-Moon
barycentre among them); the Stars window imports two tables from the
same file (`object_type_mapping`, `class_mapping`, in
`star_visualization_gui.py` and `visualization_core.py`), which must
move first; `palomas_orrery.py` reads it for tooltips (line 495); Gallery
Studio copies its cards into saved pictures. A ledger row, by the
coordinating session. This build does not touch the dictionary.
Bodies around the Sun given several orbits (none expected; any found go
in the table, not built for); the served window and the hold rules; a
date to choose (L-556) and dates away from today; Saturn's moons and
Titan's period; the planets' periods (L-568); "velocity" (L-562); finer
than a kilometre (L-563); Jupiter's row in `constants_new.py` (L-564);
the nights' schedule (L-569). A finding outside the slice: one ledger
row per class, by the coordinating session.

## Not verified by this session, by name

- Metis measured over 12 hours of one day; Adrastea, Amalthea and Thebe
  not measured (the finding's estimates only). Phobos was measured by
  the survey over 15 nights, one and two days on, not hour by hour.
  (Corrected after the review: the first version said Phobos was not
  measured.)
- Whether Horizons answers several orbits for a moon in one question.
- How much slower the page is with several orbits for a few moons.
- The phone width behind the drawing (about 390 pixels) is assumed.
- Nothing was looked at on a page or a phone.

## The report

Each part's report ends with its token count as Claude Code's /cost
prints it (input and output tokens, by model), and names every file
changed in both repositories.

## Start (for the Code session)

    This is a build session for Jupiter's website half (L-558, session 2
    of 2) with L-567, several orbits a day for fast moons. Read
    documentation/COORD_L558_jupiter_website_build_brief_20261202.md
    whole, in the orrery folder, and what it lists under "Read first".
    First the session-start gates: both HEADs, git status in both
    folders, and the skills you read. Then do Part 1 and STOP with its
    report. Do not start Part 2 until I say so.

Brief written December 2, 2026 with Anthropic's Claude Opus 5.5, a
design session, talk-only.
