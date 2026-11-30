<!-- Doc-Kind: hand | The brief for one Claude Code session through the python_work door: L-558 (the folds after Mars), Jupiter's fold, session 1 of 2, the orrery's half: the eight moons measured, then keyed in NASA's words with JPL's periods and their class evidence. Communication; written once, read by its session. -->
# Brief: Jupiter's eight moons in the orrery (L-558, session 1 of 2)

Built on orrery 638401f9b5f910ac937f111b9e4ab149394e3fb7 at
https://github.com/tonylquintanilla/palomas_orrery
and website 5f714b25528810bf5e93d93552f5fe5aee0ccfae at
https://github.com/tonylquintanilla/tonyquintanilla.github.io
(both branch main, read 2026-11-30, 10:05 Chicago). Nightly bot commits
since are expected. This brief, the design record and the survey are in
documentation/ on Tony's computer until he pushes them.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: BUILD, a Claude Code session on Tony's computer, through the
python_work door, in the ORRERY; the website folder is read, never
written. Written November 30, 2026 with Anthropic's Claude Opus 5.5 at
the design talk. Session 2, the website's half, gets its own brief when
it is next (Token Economy).

## What this is, in one paragraph

Jupiter's fold opens with all eight of its moons (Tony, Nov 30, 10:10:
"The 8 major moons."). The website serves Io alone, bare; the orrery
keys none of the eight, so none can be exported. This session brings
them to the standard Phobos and Deimos set (L-514 (the Mars room)): a
key, JPL's name, NASA's own sentence with the moon's own NASA page as
the link, the period fetched around Jupiter's centre, and the evidence
for how finely each position is known. It measures first, and stops.
Every ruling is in `documentation/DESIGN_L558_jupiter_fold_20261130.md`,
in Tony's words with their times; read it before Part 1.

## Before Part 1: the two papers

Tony saves both into `papers/` (local only, by .gitignore). Part 2
reads each there before anything is stored; if either is missing, say
so and stop at that step.
- `papers/Fayolle_2025_TUDelft_thesis.pdf`: S. Fayolle (2025), "Natural
  satellites ephemerides", Chapter 3, Section 3.4.2, printed page 75.
- `papers/Denk_2026_SSR_222_27.pdf`: Denk et al. (2026), "Io and the
  Minor Jovian Moons -- Prospects for JUICE", Space Science Reviews
  222:27, Section 3.4.4 and Fig. 19.

## Part 1: measure, report, stop

For each of the eight (Horizons ids 516, 515, 505, 514, 501, 502, 503,
504):
- JPL's lookup name, by the three steps L-513 and L-514 used
  (`horizons_check.lookup_url`, `parse_lookup`, `keep`).
- The period around Jupiter's centre ('@599', the planet, never the
  barycentre: L-150), by `period_fetch.py`, days, as it prints; and its
  yearly swing, for L-536 (a moon's yearly change).
- Which ephemeris Horizons serves it from (the "source:" in its answer,
  as "{source: mar099}" was for Phobos). The thesis's figures are about
  jup380; say plainly what Horizons names.
- THE DRIFT of the seven moons not served, in degrees a day and the
  days trusted either side of the elements, by the website builder's
  own measure, `measure_trust` in the website's
  `tools/gallery_cache_builder.py`, called READ-ONLY; nothing is written
  in the website folder. IO IS THE CONTROL: run it beside them and show
  that it reproduces Io's served figure (0.0262 degrees a day, trusted
  0.22 days, coverage index at 5f714b25) before the seven are believed.
  If `measure_trust` cannot be called without writing, say so, propose
  the smallest way, and stop.
- Report the eight in one table, by name, nearest first. Say what the
  inner four's drift does to their boxes beside Phobos's (three figures
  by drift most of the day). Then STOP: Tony rules on the inner four
  before Part 2 keys them ("measure the drift", by voice, Nov 30).

## Part 2: the entries, the evidence, the export (on Tony's go-ahead)

The entries (`celestial_objects.py`, the Jupiter block, lines 1392 to
1433 at 638401f9):
- `'key'` (the moon's name, lower case) and `'horizons_name'` as JPL's
  lookup answers it.
- `'mission_info'`: `'Horizons: <id>. NASA: "<sentence>"'`, the sentence
  of the design record's section 2, RE-READ word for word at its page
  this session (the talk read each through a web tool's quotation);
  curly apostrophes made plain. A sentence that does not match is
  reported, not typed.
- `'mission_url'`: the moon's own NASA page (section 2's table). The
  four inner moons move off the shared page.
- The typed "Jupiter orbital period" lines go; the fetched periods
  rule, at the digits their swing allows (L-536).
- The four stray comments ("instead of 501 use 59901?" and the like) on
  Io, Europa, Ganymede and Callisto: NAMED to Tony with what each asks;
  not removed without his word (L-509 (obsolete code)).
- Report, and stop.

The evidence (provenance-discipline, Finding a body's evidence and
Class evidence; Tony's ruling of Nov 27, 23:18: "the way the tracking
evidence is stored for spacecraft, not as a row like the planets'"):
- Io, Europa, Ganymede: the thesis, "on average, constrained within
  10-15 km", the difference between JPL's jup380 and IMCCE's
  NOE-5-2023, 2015 to 2030; no sigma, so as stated.
- Callisto: the same page, "about 40 km on average", tangential.
- Metis, Adrastea, Amalthea, Thebe: Denk et al. (2026), "200 km at a 3 sigma
  level" (the paper prints the Greek sigma), NOE-5-2023, at JUICE's arrival; three sigma by step 2 (Tony,
  Nov 30, 14:38).
- Each with its limits (the design record, section 3), its Source and
  Read lines naming the page read in `papers/`, and the full address
  (https://doi.org/10.4233/uuid:667192b7-5555-49df-b2c6-2479942fc5f2;
  https://doi.org/10.1007/s11214-025-01263-6), so the panel can link it.
- Fayolle et al. (2024), the Galilean moons' evidence until today, is
  superseded for these moons; say where it is still named.
- THE FORM, RULED (Tony, Nov 30, 15:31: "1. A new row in constants_new.py"): THREE
  ROWS in `constants_new.py`, beside MAR099_PHOBOS_DEIMOS_POSITION_PLACE_KM,
  one per source figure: Io, Europa and Ganymede (10-15 km); Callisto
  (40 km); the four inner moons (200 km, three sigma). Each row carries
  a field marking it CLASS EVIDENCE, other researchers' figures, never
  JPL's; the names are yours, in the family beside them. The constants
  export carries the field, so the website's mirror and page can choose
  heading D and lines A to C by it (the design record, section 4).
  Name what the export carries for each row. Report the place each
  figure earns by the Report test, by name, and how each moon's box
  would read; stop before the export.
- provenance-discipline's Class evidence paragraph names the 2024 paper
  for the four Galilean moons. Correct it to today's evidence, and add
  the inner four's, in ONE bump (One Session, One Bump), by the four
  steps of the binding rule. Tony reinstalls; the next session's
  comparison clears it.

The export and the run:
- `export_objects.py` and the orrery's maintenance run, read for its
  own green line. Name what the eight new keys changed in the exports
  and checks, by name (the Horizons check and its period comparison).
- The provenance gate: Tier-1 = 0 on the active build path before any
  push (provenance-discipline).
- Report, and stop.

## Part 3: the records

L-558 (the folds after Mars), with notes on L-564 (the ruled sources
not yet stored, Io's line) and L-515 (one nested tree, leftover 1: Io's
words and link, closed here in the orrery); Where We Are by section;
the final report as CLAUDE.md asks, with the token count.

## Out of scope, recorded, not chased

The website (session 2: entries, cache, panel lines and links, L-565
(the drawer's fold arrows), L-515 leftover 3 (the shared link's
centre), the tap near Jupiter, the walk). L-562 (the other distance
printers, "velocity"). Saturn's moons. The orrery's Jupiter shells.

## Skills this fires

Read each and name it with its version line:
horizons-orbital-mechanics (periods, centres, lookup); provenance-
discipline (Finding a body's evidence, Class evidence, A Computed
Position Prints What Its Errors Earn; the bump); orrery-coding-
conventions (`mission_info` is hover text); safe-file-editing;
agentic-pre-test; ledger-and-session-records for the close.

## Start

1. Record the base in the orrery folder (`git rev-parse HEAD`, `git
   ls-remote origin HEAD`, `git status`); stop if they disagree, or if
   Tony's folder is behind a night's commit.
2. Read the design record and the skills above; name each skill with
   its version line.
3. Say Part 1 in one sentence and wait for Tony's go-ahead.

Plain speech, one question per message. Commit and push are Tony's.

Brief written November 30, 2026 with Anthropic's Claude Opus 5.5.
