<!-- Doc-Kind: hand | Brief for Neptune's moons (L-558), written by the coordinating session of Dec 5 2026, night (Claude Fable 5.2): what is defined and served today, what Uranus's fold taught, the measure that comes first with a served moon as its control, Neptune's stored pole against the IAU's, Triton, the decisions for Tony, the build order across the two repositories, the stops. Amended the same night for Tony's six candidate moons. No code. -->
# Brief: Neptune's moons (L-558 (the folds after Mars))

Built on orrery 195ba99b14daec17aac94cd0c48646dbcdd9daef at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 042a91a0f88199334f07523e6c6a9ae675a041c7 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-05, 22:41 Chicago. Tony's two folders
point at the same two commits. Every line number below is that of
these commits.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: a coordinating session (zero code), Claude Fable 5.2, on
Tony's word of Dec 5, 22:57 ("yes", to Neptune's brief as the job).
The road on Where We Are names Neptune, with its moons, next after
Uranus's. The model is Uranus's brief,
`documentation/COORD_L558_uranus_fold_brief_20261204.md`; what is the
same is pointed at, not repeated.

AMENDED Dec 5, 2026, 23:40 Chicago, before any commit, for Tony's word
on which moons are measured, and at 23:50 for his word on the other
planets (Decision 1). Amended again Dec 6, 09:20, AFTER the push of
e62f7f6c, for his word on the rings (Decision 2). 23:13: "the orrery was developed in an
incremental way, much less systematic than what we are doing now.
should we add Proteus and Nereid to the orrery now then the website?"
23:27, with a reply from Gemini he carried in: "we should also include
Larissa. i can't say why i picked Galatea and Despina. but there seems
to be a reasonable break at Despina." So SIX CANDIDATES, by size:
Triton, Proteus, Nereid, Larissa, Galatea, Despina. Three are new to
the orrery: Proteus, Nereid, Larissa.

WRITTEN BEFORE URANUS'S FIRST SCHEDULED NIGHTS. None had run when this
was written: the orrery's is set for 07:17 UTC and the website's for
08:17 UTC (each repository's `.github/workflows/nightly.yml`). Uranus's
fold is done when they are read (the handoff of Dec 5, its point 3). A
session taking this brief reads Where We Are first for what they said.

## The job

Neptune's moons come to the website as Jupiter's, Saturn's and Uranus's
did: defined in the orrery, carried by the export, served by the
website's night, drawn by the page, each box printing what its errors
earn. Before any decision is asked of Tony, every candidate moon is
MEASURED against JPL (Part 1).

## Who takes this brief

As Uranus's was taken, unless Tony says otherwise: ONE CODE SESSION
DESIGNS AND BUILDS, in parts with stops, and the coordinating session
reviews twice (the design record before any build; the pushed build
after). Nothing was asked of JPL by this session, and it has no shell
on Tony's computer, so the measure is that session's.

## Read first

- `documentation/WHERE_WE_ARE.md`, and the handoff
  `documentation/HANDOFF_coord_20261205_uranus_fold_close.md`.
- The pattern being repeated: `documentation/DESIGN_L558_uranus_fold_20261205.md`
  (section 1 is the measure, section 5 the build), its two reviews
  `documentation/REVIEW_L558_uranus_design_record_20261205.md` and
  `documentation/REVIEW_L558_uranus_part3_build_20261205.md`, and
  Uranus's brief (above).
- In the ledger: L-558 (the folds after Mars), its notes of Dec 5,
  afternoon, evening and night; L-564 (the ruled sources not yet
  stored), its note of Dec 5, evening; L-051 (Uranus's pole figures in
  prose), whose Gap names Neptune; L-574 (retrograde by rule); L-567
  (several orbits a day); L-536 (a moon's yearly change); L-577 (moons
  on a prediction); L-509 (obsolete code); L-573 (two tests out of
  step); L-569 (the nights fire late).

## What stands today

- THE ORRERY DEFINES 3 MOONS OF NEPTUNE (`celestial_objects.py`, lines
  1739 to 1752), with JPL's id: Triton 801, Despina 805, Galatea 806.
  None has a 'key', so none is in `data/objects_export.json` (137
  objects, 30 of them moons; Neptune itself is there). Each has a NASA
  link and no NASA sentence.
- THE ORRERY'S DRAWING CODE NAMES 8 (`idealized_orbits.py`, line 153,
  `NEPTUNE_MOONS`): Triton, Nereid, Naiad, Thalassa, Despina, Galatea,
  Larissa, Proteus. It carries a hover written for Nereid, a moon the
  orrery does not define (in `plot_neptune_moon_osculating_orbit`,
  line 1490).
- NASA'S COUNT: "Neptune has 16 known moons"; Triton is the largest,
  Proteus the second largest, Nereid the third (NASA's pages on
  Neptune's moons, among them
  https://science.nasa.gov/neptune/moons/facts, read Dec 5 through a
  web search's copies). The orrery defines neither Proteus nor
  Nereid, nor Larissa.
- THE BREAK AT DESPINA holds in each source read. Sizes differ from
  source to source, but Despina is about 148 to 150 km across and the
  next moon down, Thalassa, about 80: NASA's StarChild page (Naiad 58
  km, Thalassa 80, Despina 148;
  https://starchild.gsfc.nasa.gov/docs/StarChild/solar_system_level2/neptune_satellites.html),
  Britannica's table (Thalassa 108 x 100 x 52, Despina 180 x 148 x
  128, Galatea 204 x 184 x 144, Larissa 216 x 204 x 168, Proteus 440
  x 416 x 404), and Gemini's reply (Larissa about 194, Galatea 176,
  Despina 150, Thalassa 82, Naiad 66, Hippocamp 35). All through
  copies, Dec 5; Gemini's figures are an outside model's and carry no
  source. Nereid: Britannica's table has it 5,513,818 km out, against
  Triton's 354,759, at eccentricity 0.7507 and 360.13 days.
- THE WEBSITE SERVES NEPTUNE ALONE: of the 139 bodies in
  `data/objects_config.json`, `neptune` and no moon of it; its list in
  `data/solar-system/feature_configs.json` is empty; it has no
  'arrival' (what Centre on Neptune opens on), which Uranus gained in
  its Part 4.
- NEPTUNE IS NOT A CENTRE ON THE WEBSITE: `tools/gallery_cache_builder.py`,
  `CENTER_SLUG_MAP` (line 329), has the Sun, Earth, Jupiter, Saturn,
  Uranus, Mars and two barycenters, and no '@899'.
- NEPTUNE'S SHELLS: the orrery lists 8 (core, mantle, cloud layer,
  upper atmosphere, ring system, radiation belts, magnetosphere, Hill
  sphere; `celestial_objects.py`, line 2088).
- TYPED PERIODS, in each entry's `mission_info`: Triton 5.88 days,
  Despina 0.334656, Galatea 0.428744. By the rule of Dec 1 a moon's
  period is the time once around, measured from JPL's positions
  (`once_around.py`), three figures as the fallback.
- THE STORED ORBITS (`data/osculating_cache.json`, fetched 2026-06-15,
  around '@899') give, from the ecliptic: Triton 129.13 degrees,
  Despina 28.57, Galatea 28.53. The orbit hover prints that figure as
  "(J2000 ecliptic)" and then asks the rule
  (`_rg.orbit_hover_lines`), which answers nothing for a moon with no
  plane stored.
- NO PLANE IS STORED for the three: `once_around.py`,
  `REFERENCE_PLANES` (line 222), holds 30 moons and none of Neptune's;
  `TABLE_TILT_DEG` (line 277) the same 30. `test_retrograde.py`, check
  3, names Triton, Despina and Galatea among the moons that must stay
  silent (`NO_PLANE`, line 101); they leave that list with this fold.
- JPL'S TABLE, as the worksheet of Dec 4 read it
  (`documentation/worksheets/measure_L574_retrograde_by_rule_20261204.md`;
  the page is https://ssd.jpl.nasa.gov/sats/elem/sep.html): all three
  in an equatorial table, NEP098; i of Triton 157.3, Despina 0.0,
  Galatea 0.0. The worksheet's table has only the moons the orrery
  defines; JPL's rows for Neptune's other moons are not in it. For
  Uranus the equatorial table printed no pole; whether Neptune's does
  was not read here.
- TRITON IS OVER 90 DEGREES, so the rule will say "retrograde" for it,
  as it does for Phoebe. Its angle from Neptune's spin axis is in the
  table below.
- NEPTUNE'S STORED POLE IS HALF A DEGREE FROM THE IAU'S.
  `constants_new.py`, `planet_poles` (line 1151; Neptune's row, line
  1161): 299.36, 43.46. The build manifest of Sep 22
  (`documentation/BUILD_MANIFEST_L322_D_earth_pole_20260922.md`,
  section 2.5), which opened the IAU's report: "Neptune: 299.36 and
  43.46 drop a periodic term; the full expression gives 299.33 and
  42.95." Not fixed then. Measured here from the stored orbits, a
  check only (the orbits are June's, the method `retrograde.py`'s
  `spin_angle`):

      moon      from the stored pole   from 299.33, 42.95   JPL's table
      Triton    156.82                 157.31               157.3
      Despina   0.55                   0.15                 0.0
      Galatea   0.51                   0.14                 0.0

  The two poles are 0.51 degrees apart. The manifest's figure brings
  all three to JPL's table; the stored one leaves each about half a
  degree off. Unlike Uranus, the END is right: the stored pole and
  JPL's table agree on which way is up, and `planet_spin_sense` (line
  1188) has Neptune +1 from NAIF's kernel. The manifest calls the
  missing part "a periodic term", so the IAU's figure may depend on the
  date; this session did not open the report.
- THE STORED POLE IS ALSO TYPED: `neptune_visualization_shells.py`,
  lines 1563 and 1564 (the figures, in code) and 1207 (in a docstring);
  `idealized_orbits.py`, lines 1497 (a docstring) and 4934 (a
  comment), the right ascension alone. Read through
  the dict: `idealized_orbits.py`, lines 3604 and 3609, and 6211 to
  6222; `retrograde.py`, `spin_angle` (line 255);
  `neptune_visualization_shells.py`, line 1627, by
  `orient_to_planet_pole`. Found by a search for the figures and the
  dict's name; not a map of every reader.
- THE SOLUTION JPL SERVES: Neptune itself is watched as `nep098_merged`
  (`data/horizons_solutions.json`, "Neptune from Sun"), its accuracy
  row `DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM`, shared with
  Uranus and Pluto: the class of L-564. No moon of Neptune is watched.
  `constants_new.py` has no accuracy row for any moon of Neptune.
- WHICH BARYCENTER THE MOON FILE CARRIES is not known. Uranus's
  `ura184_merged` carries DE442's, 1,232 km from the one Horizons
  gives when the barycenter is asked alone; Jupiter's and Saturn's
  carry DE441's (L-564, the note of Dec 5, evening).
- TIER-1 TEXT INSIDE THIS FOLD (PROVENANCE_AUDIT.md, generated Dec 5):
  `idealized_orbits.py` line 1574, Triton's orbit note ("Triton:
  Neptune's largest moon / Spiraling inward, will break up in ~3.6
  billion years / (Like Phobos around Mars!)"), "No source citation
  (recalled)".
- OLD CODE IN THE FOLD'S PATH (L-509 (obsolete code)): the hover line
  "Neptune analytical orbits not shown due to pole orientation and
  Triton complexity." (`idealized_orbits.py`, lines 1600 and 1601);
  `test_triton_rotations` (line 6125), which no file calls; the
  Neptune branch of `plot_satellite_orbit` (line 3596), whose caller
  was not traced here, while the dispatch at line 4929 sends every
  name in `NEPTUNE_MOONS` to the osculating orbit alone.
- TWO LEFTOVERS FOR `retrograde.py`, found by Uranus's Part 4 session
  (L-558, the note of Dec 5, night): the code refuses a retrograde
  sentence that would be false but does not check "the same way
  <planet> spins" for a moon added later; and the Moon's orbit hover is
  drawn by a branch of `idealized_orbits.py` (about line 4180 at
  84a25951, in `plot_moon_ideal_orbit`) that never asks the rule.

## Part 1: measure first (no file of either repository changes)

The instrument is Uranus's: its three scripts in
`documentation/worksheets/` (`measure_L558_uranus_moons_slip_20261205.py`,
`measure_L558_moon_solutions_survey_20261205.py`,
`measure_L558_uranus_planes_once_around_20261205.py`), copied for
Neptune, with '@899', '899' and 'Neptune' added to the builder's map in
memory only. One orbit moment for all, the served index's.

0. THE CONTROL, FIRST. One served moon (Titan was Uranus's control)
   through the same script: the script's slip must equal the `miss`
   the served index holds for that moon. No table is read before it
   does.
1. WHICH MOONS JPL PLACES. Every moon of Neptune in JPL's table of
   mean elements, by name, read from the page: its table (equatorial,
   Laplace or ecliptic), its solution, its i, and the pole where the
   table prints one. This is the list Decision 1 chooses from.
2. THE BARYCENTER, ASKED FIRST (L-564). Which planetary solution the
   Neptune barycenter inside the moon file is, by the first-leg
   measure
   (`documentation/worksheets/measure_L564_barycenter_first_leg_20261205.py`):
   Neptune and its barycenter asked as a pair from one file, never as
   two answers subtracted.
3. THE SOLUTIONS. For the six candidates, each with the id JPL gives
   it, and Neptune itself:
   the solution Horizons names in its answer, the file JPL's satellite
   page lists, and that file's span. Name any moon answered past its
   solution's span (L-577).
4. THE SLIP. For the six, by the method the website's night uses
   (`page_place_vs_jpl_v1`): the slip in degrees of its own orbit and
   in km at one day and two; whether it is over 2.4 degrees; and for
   each one over, the spacing the night would pick, the slip left, and
   whether it reaches the one-hour ceiling. Despina's and Galatea's
   typed periods are shorter than Portia's, which needed 12-hour
   orbits.
5. THE PLANES AND THE POLE. The IAU's report opened (Archinal et al.
   2018, Table 1, Neptune's row, whole, with any term that depends on
   the date) and NAIF's kernel beside it. Then each moon's orbit axis
   from JPL's positions against (a) the stored pole, (b) the IAU's
   full figure for the moment measured, (c) any pole JPL's table or
   JPL's paper on the solution prints. Which reproduces JPL's i.
6. THE SPIN. Each moon's angle from Neptune's spin axis, so the
   sentence the rule will say is known true before it is built.
7. ONCE AROUND. Each moon's measured period with its span, its two
   halves and its trips, beside the typed figure where there is one.
8. NEREID, WHICH IS A DIFFERENT KIND OF BODY. Uranus's measure took 80
   trips a moon; for Nereid that is about 79 years, so its span is
   chosen and said, inside its solution's span. Which table and plane
   JPL gives it. Whether `path_or_orbit.py`, which decides by
   eccentricity, would draw it as an orbit or a path. And how far its
   orbit reaches beside Triton's, for what a view centred on Neptune
   would open on.
9. THE SIZES. Each candidate's size, and Thalassa's, from a source
   that can be cited, so the break at Despina rests on more than
   copies.
STOP with the tables. A Report Names Its Items: every moon by name.

## Part 2: the decisions, one at a time, with the tables on the page

Standing rulings carry over and are not asked again (Where We Are,
Settled): a source must describe the solution JPL's Horizons serves;
four figures where no source is read, and the box says so; a body over
2.4 degrees gets several orbits a day, the night picking the spacing;
the period is the time once around, three figures as the fallback;
"retrograde" is said by rule, by the plane JPL's table uses; a moon
that is not retrograde goes around "the same way <planet> spins".

1. WHICH MOONS. His six are the candidates (the amendment above); the
   ruling is made with the tables. This session's recommendation, put
   to him Dec 5, 23:13, before Larissa was added: Proteus in unless the
   measure finds a problem, Nereid decided on its figures. For Jupiter
   his ruling was "The 8 major moons."; for Saturn, all twelve that JPL
   places; for Uranus, "all seven", the seven the orrery defined.
   WHY NEPTUNE NOW, AND NOT THE OTHER PLANETS (Tony, Dec 5, 23:44):
   "we will be making a second pass through all the planets to add
   their features. this could include adding moons that were left
   off. what makes neptune stand out are not just the ones left off
   but also the ones included." So a moon left off at Jupiter, Saturn
   or Uranus waits for that pass and is not raised in this fold. With
   the six, Neptune's set is its six largest moons by the sizes read
   (step 9 holds them), a rule in place of an accident.
2. WHICH SHELLS COME WITH THE FOLD. For Saturn and Uranus: no new
   shell. The website serves none for Neptune today. Tony, Dec 6,
   09:02, on the road: Uranus's and Neptune's rings come "in the first
   pass for rings like jupiter and saturn". So Neptune's ring system
   is put to him here: with this fold, or as a fold of its own after
   Pluto's moons. If with this fold, Part 1 also reads what the
   orrery's ring shell draws and from which source, and how Jupiter's
   and Saturn's are served (`ring_system` in the website's
   `data/solar-system/feature_configs.json`). Despina and
   Galatea are tied to Neptune's rings by this session's memory, not
   read; NASA's page for each is read before it is said to Tony.
3. THE ACCURACY ROWS. Which moons a source covers, read against the
   solution JPL serves; each figure shown to Tony before it is stored.
   The rest print four figures with their sentence.
4. NEPTUNE'S POLE. Its row corrected to the IAU's, as Uranus's was
   (his ruling of Dec 4, 21:47: the figures corrected, the direction
   kept), or left. And what is stored as the moons' plane: the pole
   JPL's table or paper prints if one does, else Neptune's own. If the
   IAU's figure depends on the date, which date is stored is his to
   see. Each figure is shown to him, beside NAIF's, before it is
   stored.
5. TRITON'S WORDS. The rule's retrograde sentence, as built, on
   Triton's hover and box: shown to him as it will print. And Triton's
   Tier-1 note: removed, by his default for Uranus's, or sourced.
6. ANY MOON ON A PREDICTION that Part 1 names.
7. THE OLD CODE: the "analytical orbits not shown" line and
   `test_triton_rotations` removed, the rest recorded, as his ruling of
   Dec 5 was for Uranus's.
8. NEPTUNE'S OWN POSITION (L-564): read in this fold, as Uranus's was
   on his "Yes" of Dec 5, 16:35, with step 2's answer as its first
   fact.
9. THE MOON'S ORBIT HOVER, the second leftover: whether it gains the
   rule's lines in this build. It changes what he sees on the Moon.
   The first leftover is a check and is built without a ruling
   (Method Belongs to the Skill).
Write the design record, in `documentation/`. STOP. The coordinating
session reviews it before Part 3, reading each ruling against the
others.

## Parts 3 to 5: the build, across two repositories

- Part 3, THE ORRERY HALF, as Uranus's section 5. A MOON NEW TO THE
  ORRERY IS DEFINED FIRST, which Uranus's build did not have to do:
  every place a new object touches is mapped before the first edit
  (`ADDING_OBJECTS_GUIDE.md`; `dep_trace.py`; Check All Parallel
  Pipelines), and Nereid's existing hover in `idealized_orbits.py` is
  read against a source or removed. Then the moons ruled in are
  keyed, each with NASA's sentence and link, its once-around
  period (the typed one removed), its plane in `REFERENCE_PLANES` and
  its tilt in `TABLE_TILT_DEG` with their source lines, its accuracy
  row or its sentence, and the watch on the solution JPL serves.
  `NO_PLANE` in `test_retrograde.py` loses the three, and a check
  holds each moon's angle from its stored plane to JPL's table. If the
  pole is ruled corrected: every reader of Neptune's row is mapped
  first (Check All Parallel Pipelines; orrery-coding-conventions), the
  typed copies corrected with it, its source line made true, and
  Neptune's rings and spin arrow shown to stand where they did, moved
  only by the half degree. The first leftover's check is added to
  `retrograde.py`. EVERY WORD AND FIELD THE WEBSITE'S HALF WILL PRINT
  IS IN THE EXPORT NOW, so Part 4 changes nothing in the orrery. The
  scanner, the maintenance run whole, and the report, which lists
  each data file the run rewrote and what changed in it. STOP. Tony
  looks at the moons in the orrery, centred on Neptune, with its
  rings, its spin arrow, Triton's retrograde hover and one "Not
  retrograde" hover, and marks the look in his run record; then
  commits and pushes.
- WHAT THE WEBSITE'S NIGHT DOES WITH THE FIRST HALF ALONE: once the
  orrery's night has written the export, the website's night names the
  new moons in its title, "NOT YET ON THE WEBSITE (n): ...", and goes
  on, not red. Uranus proved it for a planet that was not yet a
  centre: night #89, website commit cdabd7d5.
- Part 4, THE WEBSITE HALF, after a night carries the export. THIS
  BRIEF CARRIES NO STARTER PROMPT FOR IT: the coordinating review of
  Part 3 writes it after that night has run, not before (the prompt
  written early for Uranus was out of date within two hours). What
  Uranus's Part 4 edited, by name: `tools/gallery_cache_builder.py`
  (the new centre), `data/objects_config.json`,
  `tools/test_gallery_cache_builder_offline.py`,
  `tools/headless/walk_solar_system_drawer.js` (a section for the
  planet), `documentation/smoke_solar_system_figures.js`,
  `tools/check_as_built_names.py`, `INTERACTIVE_AS_BUILT.md`,
  `CACHE_BUILDER_AS_BUILT.md`; and the planet's 'arrival'. The served
  cache is rebuilt against JPL BEFORE the push. A one-body trial run of
  the builder is read from its run record, not its console, which
  prints "validated" when its body failed (L-573).
- Part 5: Tony's look on his phone; then the close in a coordinating
  session.

## Carried from Uranus's fold

- Three sentences of Part 1's report were corrected after the review
  (the design record, "Said to Tony and corrected"). A sentence about
  what JPL does or does not state is checked against JPL's paper and
  NAIF's notes before it is said.
- The skill's words still say a period prints "at most three" figures;
  the ruling is a fallback (L-536). And a planet and its barycenter
  asked as a pair from one file (L-564). Both are owed to
  horizons-orbital-mechanics at its next version; if this build makes
  one, they ride it.
- `test_position_digits.py` and `test_once_around.py` need a window;
  only the build session can run them.
- The nights have been firing hours late (L-569); a night can be
  started by hand, as #89 was.
- The report ends with the token count, or with the sizes read and
  written (Token Economy).

## Not verified by this brief

- No moon of Neptune was measured against JPL. The orbit figures are
  the orrery's stored ones, fetched June 15, 2026; the pole table
  above is this session's arithmetic on them.
- JPL's table was not opened; its three rows are the worksheet's of
  Dec 4. Which other moons of Neptune it lists, and whether its
  Neptune tables print a pole, were not read.
- The IAU's report and NAIF's kernel were not opened. 299.33 and 42.95
  are the manifest's of Sep 22.
- NASA's count, every size and Nereid's orbit figures are from a web
  search's copies of the pages, not the pages fetched whole. Gemini's
  figures carry no source. NASA's sentence for each moon was not read.
- The ids JPL gives Proteus, Nereid and Larissa were not read.
- How many places a new object touches in the orrery was not counted.
- What `path_or_orbit.py` does with a moon, and its limit, were not
  read.
- Every reader of Neptune's stored pole was not mapped, and which of
  the Neptune branches in `idealized_orbits.py` run was not traced.
- Which solution JPL serves each moon from, its span, and which
  barycenter it carries.
- No source for any moon's accuracy was looked for.
- Uranus's first scheduled nights had not run when this was written.
- What the Solar System room's drawer and a Neptune-centred view do
  with the fold: nothing was looked at on a page.

## Starter prompt (one Code session designs and builds)

    This is a Code session in the orrery repository,
    palomas_orrery_for_github: Neptune's moons (L-558), a measure and
    a design talk first, then the orrery's half of the build.

    Read documentation/COORD_L558_neptune_fold_brief_20261205.md whole,
    and what it lists under "Read first".

    First the session-start gates: both HEADs, git status in both
    folders, and the skills you read.

    Then do Part 1, the measure, its control first, and STOP with its
    tables. Change no file of either repository in Part 1.

    Part 2 is a talk: put the decisions to me one at a time, in plain
    words, and write the design record. STOP there. Do not start
    Part 3 until I say so.

Brief written and amended December 5, 2026 with Anthropic's Claude
Fable 5.2, a coordinating session, no code.
