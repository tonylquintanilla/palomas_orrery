<!-- Doc-Kind: hand | Brief for Pluto's moons (L-558), written by the coordinating session of Dec 7 2026, afternoon (Claude Fable 5.2): Tony's ruling that the moons go around the Pluto-Charon barycentre, what both repositories hold for the Pluto system today, the measure that comes first with Charon as its control, the decisions for Tony, the build order across the two repositories, the stops. No code. -->
# Brief: Pluto's moons (L-558 (the folds after Mars))

Built on orrery 7302b7831319cc7e97405f504e03163f309c0e36 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 768d1c9892709dba50b4bb65a32970caf80b0f6a at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-07, 15:43 Chicago, and read from GitHub.
Tony's two folders were not read with git by this session (it has no
shell on his computer); his run record's last pushes are these two
commits. Every line number below is that of these commits.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: a coordinating session (zero code), Claude Fable 5.2. The
road on Where We Are names Pluto's moons next after Neptune's. The
model is Neptune's brief,
`documentation/COORD_L558_neptune_fold_brief_20261205.md`; what is the
same is pointed at, not repeated.

TONY'S RULING, Dec 7, 16:03, on what the moons go around: "Barycenter.
Otherwise the orbits are significantly distorted." It is his third
statement of it. Nov 6, on L-150 (a near-equal pair): "for a solar
system view the barycenter vs pluto is trivial. however, for a local
view, say a pluto drawer, it is not trivial, and we should show the
barycenter and the pluto - charon pair orbiting around it. and drawing
the other moons around the barycenter is critical otherwise their
orbits are drawn distorted." The same day, on L-509 (obsolete code):
"the orrery has a legacy option to have the center as pluto, which
indeed plots the moon orbits distorted. we don't need this option."

WRITTEN BEFORE NEPTUNE'S WEBSITE NIGHT. The orrery's night after the
website's push ran clean (commit f1ed04e, 2026-12-07, 20:47 UTC; his
#78). No night had committed on the website after 768d1c98 when this
was written. Neptune's fold is done when that night is read green on
145 objects with no "NOT YET ON THE WEBSITE". A session taking this
brief reads Where We Are first for what it said.

## The job

Pluto's moons come to the website as the four planets' did: defined in
the orrery, carried by the export, served by the website's night, drawn
by the page, each box printing what its errors earn. Charon and Pluto
come to that standard with them. Before any decision is asked of Tony,
every moon is MEASURED against JPL (Part 1).

THIS FOLD DIFFERS FROM THE FOUR BEFORE IT IN THREE WAYS.
1. The centre is a point with no body at it. Pluto circles it too.
2. Pluto and Charon are ALREADY SERVED on the website, from entries
   typed there before the export carried bodies; the orrery keys
   neither. So the orrery's half meets entries that exist, which no
   earlier fold's did (Part 1, step 10).
3. The orrery still draws the moons a second way, around Pluto's
   centre, and still asks their orbits and periods around Pluto's
   centre by default. Both go with this fold (Decision 9).

## Who takes this brief

As Neptune's was taken, unless Tony says otherwise: ONE CODE SESSION
DESIGNS AND BUILDS, in parts with stops, and the coordinating session
reviews twice (the design record before any build; the pushed build
after). Nothing was asked of JPL by this session, so the measure is
that session's.

## Read first

- `documentation/WHERE_WE_ARE.md`, and the handoff
  `documentation/HANDOFF_coord_20261207_neptune_part5_close.md`.
- The pattern being repeated:
  `documentation/DESIGN_L558_neptune_fold_20261206.md` (section 1 the
  measure, section 5 the build, section 6 Tony's look), its reviews
  `documentation/REVIEW_L558_neptune_design_record_20261206.md`,
  `documentation/REVIEW_L558_neptune_part3_build_20261206.md` and
  `documentation/REVIEW_L558_neptune_part4_builds_20261207.md`, and
  Neptune's brief (above).
- In the ledger: L-150 (a near-equal pair), whole, with its Gap; L-509
  (obsolete code), its second case and the map of nine places in three
  files; L-515 (one nested tree), rulings 16 to 19 and Tony's question
  of Nov 9, 23:03; L-558 (the folds after Mars), its notes of Dec 5 to
  Dec 7; L-564 (the ruled sources not yet stored), its notes naming
  Pluto; L-574 (retrograde by rule); L-567 (several orbits a day);
  L-536 (a moon's yearly change); L-577 (moons on a prediction); L-512
  (fallbacks when JPL cannot answer); L-566 (the panel's words); L-573
  (two tests out of step); L-485 (a nightly run).
- The skills this build fires, among them orrery-coding-conventions
  (the Barycenter Rule and its mass rule) and interactive-exhibit 1.50.

## What stands today

In the orrery, at 7302b783:

- SIX ENTRIES, ONE KEYED (`celestial_objects.py`). Pluto, line 285: id
  999, object_type 'orbital', 'id_type': None, no 'key'. The
  Pluto-Charon Barycenter, line 292: key `pluto_barycenter`, id 9.
  Charon (901, line 1833), Styx (905, line 1838), Nix (902, line 1843),
  Kerberos (904, line 1848), Hydra (903, line 1853): each 'satellite',
  id_type 'majorbody', no 'key', a NASA link and no NASA sentence.
- SO THE EXPORT CARRIES ONE OF THE SIX: `data/objects_export.json`, 143
  objects, has `pluto_barycenter` and neither Pluto nor any moon.
- TYPED PERIODS, in each entry's `mission_info`: Pluto "Barycentric
  period: 6.39 days", Charon 6.39, Styx 20.16, Nix 24.86, Kerberos
  32.17, Hydra 38.20.
- THE RULING IN THE ORRERY'S OWN STORED ORBITS
  (`data/osculating_cache.json`; the four small moons' fetched May 21
  and 22, 2026, Charon's and Pluto's Oct 27 and Nov 29). Eccentricity
  as stored, and the half-width in km by this session's arithmetic from
  the stored a:

      moon       around Pluto's centre     around the barycentre
                 ('@999')                  ('@9')
      Styx       0.4512    78,346 km       0.0347    43,560 km
      Nix        0.1221    46,405 km       0.0160    49,505 km
      Kerberos   0.1479    53,517 km       0.0134    58,371 km
      Hydra      0.2443    79,352 km       0.0093    65,351 km
      Charon     0.0002    19,596 km       0.0002    17,464 km
      Pluto      (none)                    0.0002     2,132 km

  Around Pluto's centre the small moons' orbits come out stretched and
  out of order (Styx beside Hydra); around the barycentre they are
  near circles in order. One moment each, months old: Part 1 measures
  it fresh (step 4).
- THE DEFAULT CENTRE IS STILL PLUTO'S. `orbit_data_manager.py`, lines
  1173 and 1199, sends a moon whose id starts with 9 to '999';
  `orbital_period.py`, `VIEW_TO_OSCULATING_CENTRE` (line 177), has the
  barycentre view at '@9' (line 178) and 'Pluto' at '@999' (line 183,
  marked DEPRECATED). L-150's note of Nov 6 says the same.
- TWO WAYS OF DRAWING (`idealized_orbits.py`):
  `plot_pluto_barycenter_orbit` (line 1622) draws around the barycentre
  and, marked DEPRECATED, around Pluto; the dispatch reaches them at
  lines 4950 and 4973. `PLUTO_MOONS` is line 156,
  `PLUTO_BARYCENTER_ORBITERS` line 158. L-509's map of the
  Pluto-centred view is nine places in three files, made Nov 6 at
  orrery 1422a96b; its line numbers have moved.
- TYPED FIGURES IN THAT FUNCTION: `BINARY_PARAMS` (line 1660), "from
  New Horizons mission", no source line: separation 0.000131 au,
  period 6.387 days, mass ratio 0.122, and angles used "only ... if
  cache unavailable", a tilt of 119.6 degrees and a node of 223.0. The
  stored orbits have 112.89 and 227.39. This is L-512's class, a typed
  orbit drawn quietly when the stored one is missing.
- NO PLANE IS STORED for any of the five (`once_around.py`,
  `REFERENCE_PLANES`, line 266, and `TABLE_TILT_DEG`, line 350), so the
  retrograde rule says nothing for them: `retrograde.py`, line 26, "A
  moon with no stored plane (Pluto's until its fold stores them) gets
  nothing." The source lines in `once_around.py` (lines 207 to 209)
  record JPL's table as "Satellites of Pluto mean equatorial orbital
  elements", Charon i = 0.0 and no pole printed, so Charon is measured
  in its own orbit's mean plane. The four small moons' rows were not
  recorded.
- CHARON'S PERIOD IS MEASURED BOTH WAYS ALREADY (Dec 1, 79 trips):
  6.38722197 days around '@999' and 6.38722197 around '@9'. Pluto has
  no once-around measure: its entry is 'orbital', and `once_around.py`
  measures entries of type 'satellite'. The four small moons have none.
- PLUTO'S STORED POLE HAS NO SOURCE LINE: `constants_new.py`,
  `planet_poles`, line 1192, 132.99 and -6.16. `planet_spin_sense`
  (line 1225) has Pluto +1, from NAIF's BODY999_PM 56.3625225. L-558's
  note of Dec 5 says Pluto's spin is typed 'retrograde' in
  `planet_visualization_utilities.py`; not opened here.
- THE STORED ORBITS LIE CLOSE TO THE STORED POLE. Each orbit's axis,
  from its stored tilt and node around '@9', against 132.99 and -6.16
  (this session's arithmetic, with the obliquity 23.4392911 degrees; a
  check only, not `retrograde.py`'s `spin_angle` run): Pluto and Charon
  0.09 degrees, Styx 0.04, Nix 0.07, Kerberos 0.50, Hydra 0.22. So,
  unlike Uranus, the END looks right, and the rule would say "the same
  way Pluto spins" for all five. Each of these orbits is also tilted
  112.6 to 113.3 degrees from the ecliptic, which is over 90, and the
  orbit hover prints that figure as "(J2000 ecliptic)" (Decision 4).
- THE ACCURACY ROW: `PLU060_PLUTO_CHARON_POSITION_PLACE_KM` = 10.0
  (`constants_new.py`, line 5920), for Pluto and for Charon, each from
  the barycentre, worked out from the mass ratio in JPL's paper on
  PLU060. No row for a small moon.
- THE SOLUTIONS WATCHED (`data/horizons_solutions.json`), all
  `plu060_merged`: Charon from Pluto, Charon from the barycentre, Pluto
  from the barycentre, Pluto from the Sun. No small moon is watched.
  The first of the four is the Pluto-centred view's.
- PLUTO'S SHELLS: the orrery lists 6 (core, mantle, crust, haze layer,
  atmosphere, Hill sphere; `celestial_objects.py`, line 2176).

On the website, at 768d1c98:

- THREE OF THE SIX ARE SERVED (`data/objects_config.json`, 145
  objects): `pluto_barycenter`, around the Sun, with a description and
  a period (247.990 years); `pluto` and `charon`, each with parent
  `pluto_barycenter`, canonical_center '@9', "barycenter-relative",
  and the 10 km accuracy row mirrored from the orrery. Neither `pluto`
  nor `charon` has a description, a link or a period. None of the
  three has an 'arrival' (what a view centred on it opens on), and
  each one's list in `data/solar-system/feature_configs.json` is
  empty. Styx, Nix, Kerberos and Hydra are not there.
- THE BARYCENTRE IS ALREADY A CENTRE THE BUILDER KNOWS:
  `tools/gallery_cache_builder.py`, `CENTER_SLUG_MAP`, line 352, '@9'
  and '9' to `pluto_barycenter`. Uranus and Neptune each had to be
  added; this one does not.
- THE ROW'S NAME AND MARK, from L-515: the row is the barycentre,
  labelled "Pluto system", found by "Pluto" (ruling 19, Nov 9, his
  "A"). An open white square for the barycentre's mark was the
  coordinator's lean of Nov 9, "not objected to and not ruled: for his
  phone look" (Decision 2).

## Part 1: measure first (no file of either repository changes)

The instrument is Neptune's: its scripts in `documentation/worksheets/`,
copied for the Pluto system, every moon asked around '@9'. One orbit
moment for all, the served index's.

0. THE CONTROL, FIRST. Charon is served around the barycentre, so it is
   its own control: the script's slip for Charon must equal the `miss`
   the served index holds for it. No table is read before it does.
1. WHICH MOONS JPL PLACES. Every moon of Pluto in JPL's table of mean
   elements (https://ssd.jpl.nasa.gov/sats/elem/sep.html), by name,
   read from the page: its table, its solution, its i, and the pole
   where the table prints one. NASA's count, read from NASA's page.
2. THE BARYCENTRE, ASKED FIRST (L-564, "Pluto first to look at"). Which
   planetary solution the Pluto barycentre inside `plu060_merged` is,
   by the first-leg measure
   (`documentation/worksheets/measure_L564_barycenter_first_leg_20261205.py`):
   Pluto and its barycentre asked as a pair from one file, never as two
   answers subtracted.
3. THE SOLUTIONS. For the five moons and Pluto: the solution Horizons
   names in its answer, the file JPL's satellite page lists, and that
   file's span. Name any moon answered past its solution's span
   (L-577).
4. THE TWO CENTRES, MEASURED. Each small moon's orbit asked around '@9'
   and around '@999' at the same moments across one of Charon's trips:
   its eccentricity and size each way, and how far each swings. This
   puts Tony's ruling in figures fetched today. It is a record, not a
   question for him.
5. THE SLIP, AROUND '@9'. For the five moons and Pluto, by the method
   the website's night uses (`page_place_vs_jpl_v1`): the slip in
   degrees of its own orbit and in km at one day and two; whether it is
   over 2.4 degrees; and for each one over, the spacing the night would
   pick, the slip left, and whether it reaches the one-hour ceiling. A
   small moon here circles two bodies, so its path is not one fixed
   ellipse even around the barycentre; the measure says how far that
   carries it, and does not assume it is small.
6. THE PLANES AND THE POLE. The IAU's report opened (Archinal et al.
   2018, Pluto's row, whole, with its rule for which end of a dwarf
   planet's axis is the positive one, which this session believes
   differs from the planets' and did not read) and NAIF's kernel beside
   it. Then each moon's orbit axis from JPL's positions against (a) the
   stored pole, (b) the IAU's, (c) any pole JPL's table or JPL's paper
   on PLU060 prints. Which reproduces JPL's i.
7. THE SPIN. Each moon's angle from Pluto's spin axis, so the sentence
   the rule will say is known true before it is built. And every place
   the orrery types 'retrograde' for Pluto or its system, by name.
8. ONCE AROUND. Each moon's measured period around '@9', with its span,
   its two halves and its trips, beside the typed figure; and Pluto's
   own around '@9'. Hydra at 80 trips is about eight years; its span
   is chosen and said, inside its solution's span.
9. THE REACH. How far each drawn orbit reaches, measured as the page
   measures a frame (the widest side of what is drawn, not the far end
   times 1.2), for what a view centred on the system opens on.
10. WHAT THE WEBSITE'S NIGHT WILL DO WITH THE ORRERY'S HALF ALONE. Read
   the mirror (the website's tools that copy the export into
   `data/objects_config.json`) for what happens the first night the
   export carries keys the website already has: which of `pluto`'s and
   `charon`'s fields it writes, which it leaves, and whether a
   difference in parent or centre holds a served body or changes it.
   Say which keys the orrery's entries must take so they meet the
   served ones. Read only; nothing is run against the served cache.
11. THE PLUTO-CENTRED VIEW, MAPPED AGAIN at HEAD: L-509's nine places,
   each with today's line, every other reader of '@999' and of the
   default at `orbit_data_manager.py` lines 1173 and 1199, and which
   of them run (Verify Execution, Not Appearance).
12. TIER-1 TEXT inside the fold, by name, from PROVENANCE_AUDIT.md.
STOP with the tables. A Report Names Its Items: every moon by name.

## Part 2: the decisions, one at a time, with the tables on the page

Standing rulings carry over and are not asked again. From Where We
Are, Settled: a source must describe the solution JPL's Horizons
serves; four figures where no source is read, and the box says so; a
body over 2.4 degrees gets several orbits a day; the period is the time
once around, three figures as the fallback; "retrograde" is said by
rule, by the plane JPL's table uses; one framing rule in every room.
For this system: the moons, Pluto and Charon go around the barycentre
(his words above); the Solar System room's row is the barycentre,
"Pluto system"; the Pluto-centred option is not needed; Pluto and
Charon print to 10 km.

1. WHICH MOONS. All five, unless the measure names a problem with one.
2. WHAT A VIEW CENTRED ON THE SYSTEM OPENS ON. For each planet it is
   the planet's own symbol alone, nothing ticked. Here the centre is an
   empty point. His words of Nov 6: "show the barycenter and the pluto
   - charon pair orbiting around it". So, put to him: the barycentre's
   mark with Pluto and Charon ticked, the four small moons his to tick;
   and the mark itself, the open square, ruled here.
3. PLUTO'S OWN BOX in that view: its distance from the barycentre, a
   period or none, and its words. "Center of mass" is explained once,
   for Charon, in plain words shown to him (owed on L-566).
4. THE RETROGRADE WORDS, shown to him as they will print, both lines
   together: a tilt near 113 degrees from the ecliptic, and the rule's
   sentence, which by Pluto's equator would say "the same way Pluto
   spins". Whether the hover needs a line saying why the two do not
   disagree. And each typed 'retrograde' step 7 names: removed, or said
   by the rule.
5. PLUTO'S POLE. Its row given a true source line, and corrected if the
   IAU's differs, as Uranus's and Neptune's were; and what is stored as
   the moons' plane. Each figure shown to him, beside NAIF's, before it
   is stored.
6. THE ACCURACY ROWS for the four small moons: a source read against
   PLU060, each figure shown to him before it is stored, or four
   figures with their sentence.
7. THE PERIODS: once around the barycentre for all five and, if he
   wants one printed, for Pluto; the typed figures removed.
8. PLUTO'S OWN POSITION FROM THE SUN (L-564), read in this fold, with
   step 2's answer as its first fact.
9. THE OLD CODE, by his ruling of Nov 6 that the Pluto-centred view
   goes "when the Pluto room is built": its nine places removed, the
   default centre for Pluto's moons changed to the barycentre, the
   watch on "Charon from Pluto" dropped, and `BINARY_PARAMS`' typed
   figures sourced or removed. What L-509's talk still owes is said.
10. ANY MOON ON A PREDICTION that Part 1 names.
11. SHELLS. For every fold so far: no new shell. Put to him the same.
12. L-150'S OPEN HALF. That item asks for trust kept per orbit (a body
   and its centre) and not per body, "that room's to build". Part 1
   says whether this fold needs it built, and it is ruled here whether
   L-150 closes with the fold or stays open and why.
Write the design record, in `documentation/`. STOP. The coordinating
session reviews it before Part 3, reading each ruling against the
others.

## Parts 3 to 5: the build, across two repositories

- Part 3, THE ORRERY HALF, as Neptune's section 5. No moon is new to
  the orrery; the mapping step is the Pluto-centred view's (step 11)
  and the default centre's (Check All Parallel Pipelines; `dep_trace.py`).
  Then: Pluto, Charon and the moons ruled in are keyed, with the keys
  step 10 names, each with NASA's sentence and link read from NASA's
  page; Pluto's 'id_type' written (L-548 (a missing id_type)); each
  moon's once-around period around '@9' (the typed one removed), its
  plane and tilt with their source lines, its accuracy row or its
  sentence, and the watch on the solution JPL serves. `test_retrograde.py`
  holds each moon's angle from its stored plane to JPL's table, with a
  planted fault. EVERY WORD AND FIELD THE WEBSITE'S HALF WILL PRINT IS
  IN THE EXPORT NOW. The scanner, the maintenance run whole, and the
  report, which lists each data file the run rewrote and what changed
  in it. If the pole row is edited, the run's "Constants change" row
  fails until Tony commits, as it did for Uranus and Neptune; that one
  red is expected and the check is not changed. STOP. Tony looks at
  the orrery centred on the barycentre: Pluto and Charon circling it,
  the four small moons' orbits, one moon's hover with the rule's lines;
  and that the centre menu no longer offers the Pluto-centred view of
  the moons. He marks the look in his run record, then commits and
  pushes.
- WHAT THE WEBSITE'S NIGHT DOES WITH THE FIRST HALF ALONE is step 10's
  answer, written into the design record before Part 3 starts. For
  the four small moons the pattern is proved: the night names them,
  "NOT YET ON THE WEBSITE (4): ...", and goes on, not red. For
  `pluto` and `charon`, which the website already serves, nothing is
  proved, and Part 3 does not push until it is read.
- Part 4, THE WEBSITE HALF, after a night carries the export. THIS
  BRIEF CARRIES NO STARTER PROMPT FOR IT: the coordinating review of
  Part 3 writes it after that night has run. What Neptune's Build A
  edited, by name: `tools/gallery_cache_builder.py`,
  `data/objects_config.json`, `tools/test_gallery_cache_builder_offline.py`,
  `tools/headless/walk_solar_system_drawer.js`,
  `documentation/smoke_solar_system_figures.js`,
  `tools/check_as_built_names.py`, `INTERACTIVE_AS_BUILT.md`,
  `CACHE_BUILDER_AS_BUILT.md`; here the builder's map needs no new
  centre, and the system's 'arrival' is Decision 2's. The served cache
  is rebuilt against JPL BEFORE the push. One line rides along:
  `INTERACTIVE_AS_BUILT.md`, One framing rule, still says "by its far
  end" beside its own correct measure (the handoff of Dec 7, Part 5).
- BEFORE PART 4, a coordinating review of interactive-exhibit 1.50's
  additions against the website, item by item. They were written and
  checked by one session, and no review of that push exists.
- Part 5: Tony's look on his phone; then the close in a coordinating
  session.

## Carried from Neptune's fold

- A frame is quoted as the page measures it, the widest side of what
  is drawn. The coordinator's table of Dec 6 used the far end times
  1.2 and ran high (C/2025 K1-C 15,305 AU said, 12,875 built).
- The live check run within minutes of a push reads "NOT YET
  DEPLOYED" for the changed page; it is run again, and the pass is the
  one recorded.
- Nights started by hand: the orrery's first, the website's once the
  orrery's has finished (L-485 (a nightly run)).
- An edit script that failed partway emptied a walk file on Dec 7; an
  edit script checks every edit before it writes any.
- The orrery's full maintenance run was refused by Claude Code's
  permission check in Part 5 and has not run on 7302b783.
- `test_position_digits.py` and `test_once_around.py` need a window;
  only the build session can run them.
- The report ends with the token count, or with the sizes read and
  written (Token Economy).

## Not verified by this brief

- No moon of Pluto was measured against JPL. Every orbit figure is the
  orrery's stored one, months old for the small moons; the table of
  the two centres and the angles from the stored pole are this
  session's arithmetic on them.
- JPL's table, the IAU's report, NAIF's kernel, JPL's paper on PLU060
  and NASA's pages were not opened. What the table says of Charon is
  `once_around.py`'s source lines; that Pluto has five known moons is
  this session's memory.
- The website's mirror was not read: step 10 is asked, not answered.
- Nothing was looked at on a page: whether the drawer offers a view
  centred on the Pluto system today, what it opens on, and what
  Pluto's and Charon's boxes print.
- L-509's nine places were not re-read at HEAD, and which Pluto
  branches of `idealized_orbits.py` run was not traced.
- `planet_visualization_utilities.py` and `pluto_visualization_shells.py`
  were not opened.
- Which solution serves each small moon, its span, and which
  barycentre `plu060_merged` carries.
- No source for any small moon's accuracy was looked for.
- The website's night on 768d1c98 had not committed when this was
  written. GitHub's list of runs was not readable from this session;
  the nights were read from each repository's commits.
- Tony's folders were not compared with GitHub by git.

## Starter prompt (one Code session designs and builds)

    This is a Code session in the orrery repository,
    palomas_orrery_for_github: Pluto's moons (L-558), a measure and a
    design talk first, then the orrery's half of the build.

    Start from documentation/WHERE_WE_ARE.md. Then read
    documentation/HANDOFF_coord_20261207_neptune_part5_close.md, and
    documentation/COORD_L558_pluto_fold_brief_20261207.md whole with
    what it lists under "Read first".

    First the session-start gates: both HEADs, git status in both
    folders, and the skills you read.

    Then read the nights since website 768d1c98 and tell me whether
    Neptune's fold is done.

    Then do Part 1 of the brief, the measure, its control first, and
    STOP with its tables. Change no file of either repository in
    Part 1.

    Part 2 is a talk: put the decisions to me one at a time, in plain
    words, and write the design record. STOP there. Do not start
    Part 3 until I say so.

Brief written December 7, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
