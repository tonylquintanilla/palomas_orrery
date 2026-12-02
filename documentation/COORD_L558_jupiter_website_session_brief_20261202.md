<!-- Doc-Kind: hand | The coordinating session's brief for the designer's session of Jupiter's website half (L-558, the folds after Mars; with L-557, L-536 and L-566's slice): what the website session must carry, where each ruling's words are, two findings of this morning, and the checks only a night can make. The designer writes the Code session's brief from it. Communication; written once. No code. -->
# Brief: Jupiter's website session, for its designer (L-558, session 2 of 2)

Built on orrery 403c02c5df34fed8501f8314a061ac8f713fcb91 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 4483992a3404d1fb05327767e79004257d95d6b6 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-02, 09:17 Chicago, and again at 09:31.
Tony's orrery folder is ahead of GitHub by the close of Dec 2 (the
ledger, Where We Are and
`documentation/HANDOFF_coord_20261202_mirror_and_nights.md`), not yet
pushed when this was written; those three were read from his folder.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: COORDINATING SESSION (zero code), Claude Fable 5.2. Tony, Dec 2,
09:26: "Design will be assigned to an Opus session. And build to a Code
session as directed by the designer. We review here. And we close
here." So this brief goes to the designer's session. It writes the
Code session's brief; the coordinating session reviews that brief and
the build's reports, and writes the ledger and Where We Are at the
close. Neither of the other two writes those.

## What this is, in one paragraph

The orrery's half of Jupiter's fold is built and pushed. The website
holds Io alone of Jupiter's eight moons; every website night's title
names the other seven as not yet on the website. This session puts
the seven on the website and brings Io to standard, and with them
builds three things ruled on Dec 1: a moon's period as the time once
around, the page's own miss measured each night and shown as a second
figure in the box, and the words for both. Every ruling below is
Tony's, with its time; the designer designs the build, not the
rulings.

## Read first

1. `documentation/FINDING_L557_inner_moons_real_miss_20261202.md`:
   this morning's measure. It may change what is built for the four
   inner moons. See "Put to Tony first", below.
2. `documentation/DESIGN_L536_L558_review_rulings_20261201.md`: the
   approved words (Q, E2, P, sentence 6), which moons carry which
   sentence, and the three additions owed to the skills.
3. `documentation/DESIGN_L557_L536_period_miss_fallback_20261201.md`,
   sections 1, 2 and 4.
4. `documentation/DESIGN_L558_jupiter_fold_20261130.md`, sections 2, 4
   to 7. Its sections 3 and 8, panel lines A to D and sentence F are
   WITHDRAWN (Dec 1, 10:26 and 12:23).
5. The ledger: L-558's notes of Nov 30 and Dec 1 and its Gap; L-557's
   and L-536's notes of Dec 1; L-566's four notes.
6. `documentation/FINDING_L558_website_night_stopped_at_mirror_20261201.md`,
   sections 3 and 6; `documentation/HANDOFF_coord_20261202_mirror_and_nights.md`.
7. `documentation/FINDING_L564_jupiter_itself_jup365_20261202.md`: for
   the record only. Jupiter's own place is good to tens of meters and
   its row stands; this session builds nothing from it.

## Put to Tony first

THE INNER FOUR. Tony keyed them on Nov 30, 18:16 ("leave as is but
explain the known drift"), on a counted drift of about 1.7 degrees a
day for Metis. Measured this morning on one night, as the page works
it out, Metis is 16 degrees a day from JPL's place: 36,514 km one day
on and 76,620 km two days on, on an orbit 128,878 km in radius. So
the build's Part 1 measures all seven moons' misses, one and two days
on, and STOPS; the designer puts the figures to Tony in plain words,
with what each inner moon's box would then say, before any inner
moon's entry goes live. His choices are his; the finding names two
routes on record (L-567 (several element sets a day), and a lead on
the once-around rate measured roughly on one night). Nothing here
recommends one.

## What the session carries

A. THE SEVEN ENTRIES. Europa, Ganymede, Callisto, Metis, Adrastea,
   Amalthea, Thebe join Io, from the orrery's export, never typed on
   the website. Each carries NASA's sentence and its own NASA page
   (seen in `data/objects_export.json` at 4483992a for Io, Metis and
   Callisto; the others not opened). The fold's order as the rule of
   Nov 7 gives it, the opening the symbol alone with moons off (Nov
   30, 15:03: "Yes"); a tap near Jupiter measured.
B. THE PERIOD, sentence P (Dec 1, 11:36). The page prints the
   sentence the export carries in each period's "once_around" block.
   At 4483992a no website code reads that block (none found in
   `gallery/`, `gallery/assembler/`, `tools/`, `interactive.html` or
   the smoke suites). On the website's list today four moons carry it
   and print their fetched figure instead: the Moon 27.0 (measured
   27.3216), Phobos 0.3192 (0.318910), Deimos 1.2626 (1.262442), Io
   1.7714 (1.76914). Titan and Charon carry none and keep their line.
   The three allowed sentences "Orbital period: # days, around Earth
   / Mars / Jupiter, from JPL Horizons, fetched ###."
   (`documentation/smoke_typed_facts.js`, lines 181, 186, 192; the
   last is Tony's stopgap of Dec 1, 23:20) give way to sentence P's
   pattern where P is printed.
C. THE PAGE'S OWN MISS (L-557; Dec 1, 09:38 and 09:51). Each night
   the builder measures the page's miss against JPL's positions one
   and two days after the orbit's date, takes the worse, for every
   body from its first night. Today `measure_trust`
   (`tools/gallery_cache_builder.py`, line 1082) measures over the
   first eighth of an orbit. The box shows two figures (Q, 11:15):
   the distance rounded to its own miss, and how far the drawn moon
   may be from JPL's place, the second only when it is larger than
   the place the distance is rounded to. The panel's line E2 (11:26)
   shows for those bodies only. Sentence 6's new words (11:36)
   replace WORDS_DRIFT (`gallery/solar_system_figures.js`, line 241)
   and its allowed line (`smoke_typed_facts.js`, line 195). An orbit
   older than two days is past both checks: the page says so and
   shows no second figure
   (`documentation/REVIEW_L536_L558_orrery_brief_20261201.md`, its
   last section). Every number is filled by the page, never typed.
D. WHICH SENTENCE (Dec 1, 13:44). Io, Europa and Ganymede: sentence
   8. Callisto and the inner four: sentence 5. The website's
   CHECKED_NAMES still lists Callisto (`gallery/solar_system_figures.js`,
   line 254; RULE_CHECKED in `documentation/smoke_solar_system_figures.js`,
   line 270); the orrery's does not (`position_accuracy.py`, line
   261). Callisto comes out.
E. THE PANEL (L-566's slice; Nov 30, 14:42 to 15:13). A moon's box
   hands the panel NASA's sentence and link only (`childBox`, line
   827). Each moon's accuracy citation reaches the panel, a live link
   wherever a source is cited (Phobos and Deimos too; their heading
   "JPL's published accuracy" stays). Lines A to D are withdrawn.
F. RIDING ALONG (Nov 30, 15:05): L-565 (the drawer's fold arrows,
   larger; two sizes on his phone, his pick) and L-515's leftover 3
   (a view centred on Jupiter kept in the shared link).

## Words owed, each drafted, tested, then shown to Tony

Tony judges visitor words; he is not the first check on them (Dec 1,
11:25). The record's last section has the test a session runs first.
1. The panel's line naming Morgado et al. (2022) for Io, Europa and
   Ganymede, with the check's limits (the record, section 5).
2. Sentence 8's plain rewrite, "well" out: it must say what each
   body's check was (the record, section 3; Tony, Dec 1, 17:28). By
   the ruling of Nov 30, 19:43 the orrery's words match the
   website's, so this lands in both.
3. E2 for a moon that does not slip "slowly", if the inner four go
   live (the finding).
4. "JPL" explained once on the page (L-566's note of Dec 1).

## Skills owed by this build

One bump each of orrery-coding-conventions and interactive-exhibit:
the visitor-words rule's reach, the packed clause, and the test (the
record's last section; not done by the build of Dec 1). Tony
reinstalls; the next session's comparison clears them.

## The shape, and what happens between its two halves

Ruled Nov 30, 15:08: the data, a stop, then the page's code; the walk;
Tony's phone look. One thing the designer must settle and write into
the build's brief, because the last plan missed its like: WHAT A NIGHT
AND A VISITOR MEET IF THE DATA IS PUSHED BEFORE THE CODE. Read in the
code at 4483992a, not seen on a page: with the seven entries live and
today's code, Callisto would print sentence 8, which Tony took from it
on Dec 1; every moon would print its fetched period; and the inner
moons would be drawn far from JPL's place (Metis 16 degrees of its
orbit a day on) under sentence 6's old words. This session's lean:
the stop is a look on Tony's
computer, and nothing is pushed until both halves are in. The
designer's to decide and say.

## Checks only a night can make

The build's offline run skips the five pulls, so it cannot meet what a
night meets (night #76, Dec 1). The build's brief names each of these
as a night's check, not the build's:
- the Objects mirror against the real export: the first night after
  the push no longer says "NOT YET ON THE WEBSITE" in its title;
- Typed facts against the night's served words, the seven moons'
  sentences and sentence P among them;
- the miss measured against JPL, live, for every body;
- the night's rows that count bodies (Cache in step, Tree parents,
  Horizons confirmations), with seven more.
Not counted as checked until a whole night has run on a copy holding
both halves (L-554). The walk's expectations are updated in the same
sitting (L-545). The night's own record gives its run page
(`data/nightly_run_record.json`, "run_log"); this morning's, website
run #79, reads there as started by the schedule and successful.

## Out of scope, recorded, not chased

Saturn's moons and Titan's period; the planets' periods (L-568); a
date to choose (L-556) and dates away from today (L-557's Gap);
"velocity" (L-562); the first test of finer than a kilometer (L-563);
Jupiter's row in `constants_new.py` (L-564, a small orrery build of
its own); the nights' schedule (L-569). A finding outside the slice
is one ledger row per class, by the coordinating session.

## Not verified by this session

- Nothing was looked at on a page or a phone. Io's new words on the
  live site are still unseen (Where We Are asks Tony).
- The export's blocks for Europa, Ganymede, Adrastea, Amalthea and
  Thebe were counted, not opened.
- How the seven entries enter `data/objects_config.json`, and who may
  write it, was not read: interactive-exhibit has the rule.
- Whether the Earth room prints the Moon's period by a second printer
  was not traced. Position data reaches a visitor by six parallel
  consumers; the build maps them first (orrery-coding-conventions).

## Skills this fires

interactive-exhibit, gallery-cache-builder, gallery-assembler,
horizons-orbital-mechanics (A Moon's Period Is the Time Once Around),
provenance-discipline (Finding a body's evidence; the display style;
the box's shape), orrery-coding-conventions, safe-file-editing,
agentic-pre-test, ledger-and-session-records for the reports. All 12
installed copies equal the repository's at 403c02c5 (compared Dec 2,
09:20).

## Start

    This is the design session for Jupiter's website half (L-558,
    session 2 of 2), talk-only, no code. The work is in the orrery
    repository's documents and the website repository's code.

    Start from documentation/WHERE_WE_ARE.md, then read
    documentation/COORD_L558_jupiter_website_session_brief_20261202.md
    whole, and what it lists under "Read first".

    First the session-start gates: both HEADs, and the skills.

    The job: survey the website's code for what the brief carries,
    then write the brief for one Claude Code session, with its Part 1
    stop. Put the inner moons' measured miss to me before anything
    about them is designed.

    Tell me your approach in one sentence and wait for my go-ahead.
    One question at a time, in plain words.

Brief written December 2, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
