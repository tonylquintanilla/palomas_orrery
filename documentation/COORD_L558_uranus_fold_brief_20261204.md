<!-- Doc-Kind: hand | Brief for Uranus's moons (L-558), written by the coordinating session of Dec 4 2026 (Claude Fable 5.2): what is defined and served today, why retrograde by rule (L-574) is built first, the measure that comes first, the survey of moons JPL serves from a prediction (L-577), the two ends of Uranus's axis and Tony's ruling on its stored pole, the decisions for Tony, the build order across the two repositories, the stops. No code. -->
# Brief: Uranus's moons (L-558 (the folds after Mars))

Built on orrery e5a934dc224e9b586bc75554ff300488da32507d at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 29ce0b2104510a81d37e30b825b0bf1f67e3b250 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-04, 20:22 Chicago.

AMENDED Dec 5, 2026, 14:30 Chicago, after retrograde by rule was built,
pushed and closed (L-574 (retrograde by rule)), against orrery
9d87416c647682e3daf67a088ca248d57788755c and website
a3597be0d56f3c3c74c3d4329c59d6a3fa448aa4, both read live, with Tony's
folder at the same orrery commit. Every fact below was read from the
commits of Dec 4 unless it says Dec 5; the line numbers are those of
9d87416c.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: a coordinating session (zero code), Claude Fable 5.2. The
road on Where We Are names Uranus's moons next after Saturn's. Tony,
Dec 4, 20:32: "let's also do retrograde by rule (L-574) in the order
you think best." Amended the same evening, before any commit, for
his ruling on the pole (below), and on Dec 5 for what the build of
L-574 found and left (his "yes", 14:18).

## The job

Uranus's moons come to the website as Jupiter's and Saturn's did:
defined in the orrery, carried by the export, served by the website's
night, drawn by the page, each box printing what its errors earn.
Before any decision is asked of Tony, every candidate moon is MEASURED
against JPL (Part 1).

## Retrograde by rule went first, and is done (L-574)

Built, pushed at d2a2f268 and closed Dec 5 (the close at 9d87416c).
Why it went first: the orrery's stored orbits put all seven of
Uranus's moons between 95 and 98.5 degrees from the ecliptic, because
Uranus lies tipped over, and JPL's own table gives them 0.0 to 4.4
degrees from the plane it uses. This fold types no such word: it
stores each moon's plane, and the rule answers.

## What L-574's build left for this fold (read Dec 5)

- THE RULE'S HOME is `retrograde.py`. A moon gets a word, and its two
  hover lines, only when its plane is in `once_around.py`'s
  `REFERENCE_PLANES` (line 192) AND its tilt, as JPL's table prints
  it, is in `TABLE_TILT_DEG` (line 232). The fold adds both rows for
  each moon ruled in. Each of the seven then says "Not retrograde:
  ..." in its orbit hover, by rule, as Titan's does (approved Dec 4,
  23:07).
- JPL'S TABLE WAS READ WHOLE, with its legend (421,514 bytes, 20
  tables, 461 rows; the worksheet
  `documentation/worksheets/measure_L574_retrograde_by_rule_20261204.md`).
  An equatorial table is "with respect to the planet's equatorial
  plane", with no pole and no end named; only a Laplace table gives a
  pole. Portia's and Mab's is 77.3, +15.2, with a Tilt of 180.0.
- THE END IS AN INFERENCE for the five large moons. From JPL's
  positions, Ariel stands 179.87 degrees from the stored end and 0.13
  from the other; Miranda 175.47 and 4.53; Portia 2.70 and Mab 1.80
  from JPL's Laplace pole. Horizons' own planet-equator frame measures
  from the stored end (Ariel 179.981, Dec 5): JPL's two products
  disagree for Uranus. The words are in `retrograde.py`'s docstring.
- CHECK 5 of `test_retrograde.py` holds that inference against the
  cached orbits, with the table's figures typed in the test
  (`URANUS_EQUATORIAL`, `URANUS_LAPLACE`, `URANUS_LAPLACE_POLE`, lines
  112 to 115). When this fold stores the planes, check 5 reads the
  stored figures instead. CHECK 3 names Ariel among the moons with no
  plane (`NO_PLANE`, line 95); Ariel leaves that list.
- A SECOND SOURCE FOR URANUS'S OWN FIGURES. `constants_new.py` now
  holds `planet_spin_sense` (line 1172; Uranus -1) from NASA NAIF's
  kernel pck00011.tpc, read Dec 4 by that session. Its note gives
  NAIF's pole for Uranus as 257.311 and -15.175, 0.14 degrees from
  the stored one.
- TWO COMMENTS TO CORRECT while `retrograde.py` is open. The source
  comment over `LIMIT_DEG` (line 108) quotes Tony as "the same rule
  applies for moons" with the plane cut out by an ellipsis; the
  ledger has it whole (L-574, RULED, 3: "from the plane the moon's
  orbit turns around"). And line 32 credits "the Coordinator's word,
  Dec 4" for not turning the pole over; it is Tony's ruling of Dec 4,
  21:47.
- THE NIGHT CARRIES IT: the website's night of Dec 5 (a3597be0)
  mirrored the new sentences with no code change on the website.

## The pole: ruled before this build (Tony, Dec 4)

21:24, on this session's report that Uranus's stored pole and JPL's
table point opposite ways: "we should fix the pole." 21:47, "Yes", to
this, put to him after the records were read:
- THE STORED FIGURES ARE CORRECTED to the IAU's for Uranus itself.
- THE STORED DIRECTION STAYS. It is the IAU's convention, not a fault.
- THE MOONS' PLANE IS STORED FROM JPL'S TABLE, with JPL's direction,
  in `once_around.py`'s `REFERENCE_PLANES`, as the other 23 are.
AS THE BUILD OF L-574 FOUND: JPL's table prints no pole for the five
large moons. So for those five the plane stored is Uranus's own pole,
with the corrected figures, at the end opposite IAU north, its source
comment saying the end is inferred from measurement and not stated by
JPL. For Portia and Mab it is the pole JPL's table prints. Tony, Dec
5, in his run record, on that inference and the check that holds it:
"we have demonstrated it work, so that is sufficient."
The facts are under "What stands today".

## Who takes this brief

As Saturn's was taken, unless Tony says otherwise (his choice on Dec
3: "design/build"): ONE CODE SESSION DESIGNS AND BUILDS, in parts with
stops, and the coordinating session reviews twice (the design record
before any build; the pushed build after). This session cannot reach
JPL and has no shell on Tony's computer, so the measure is that
session's. The other way also works, as in Saturn's brief: a designer
session takes Parts 1 and 2 if it can reach JPL, and a Code session
takes Parts 3 to 5.

## Read first

- `documentation/WHERE_WE_ARE.md`, and the handoff
  `documentation/HANDOFF_coord_20261204_saturn_website_half_close.md`.
- The pattern being repeated: `documentation/DESIGN_L558_saturn_fold_20261203.md`
  and its review `documentation/REVIEW_L558_saturn_design_record_20261203.md`;
  `documentation/COORD_L558_saturn_fold_brief_20261203.md`.
- In the ledger: L-558 (the folds after Mars), L-567 (several orbits a
  day), L-557 (the error away from today), L-536 (a moon's yearly
  change), L-577 (moons on a prediction), L-574 (retrograde by rule),
  L-564 (the ruled sources not yet stored), L-570 (left over in the
  orrery).

## What stands today

- THE ORRERY DEFINES 7 MOONS OF URANUS (`celestial_objects.py`, lines
  1647 to 1680), with JPL's id: Ariel 701, Umbriel 702, Titania 703,
  Oberon 704, Miranda 705, Portia 712, Mab 726. None has a 'key', so
  none is in `data/objects_export.json` (130 objects, 23 of them
  moons; the only Uranus entry is `uranus`). Each has a NASA link.
- THE WEBSITE SERVES URANUS ALONE, with no feature: its list in
  `data/solar-system/feature_configs.json` is empty. For Saturn it
  serves two (`ring_system`, `orientation`).
- URANUS'S SHELLS: the orrery lists 8 (core, mantle, cloud layer,
  upper atmosphere, ring system, radiation belts, magnetosphere, Hill
  sphere; `celestial_objects.py`, line 2022).
- TYPED PERIODS, in each entry's `mission_info`: Ariel 2.52 days,
  Umbriel 4.14, Titania 8.71, Oberon 13.46, Miranda 1.41, Portia
  0.513196, Mab 0.923293. By the rule of Dec 1 a moon's period is the
  time once around, measured from JPL's positions (`once_around.py`),
  printed at three figures as the fallback (Tony, Dec 4).
- THE STORED ORBITS (`data/osculating_cache.json`, fetched June 2026,
  around Uranus's centre) give, from the ecliptic: Ariel 97.72 degrees,
  Umbriel 97.71, Titania 97.76, Oberon 97.91, Miranda 98.54, Portia
  95.09, Mab 96.27. The orbit hover prints that figure as "(J2000
  ecliptic)" and no word (`idealized_orbits.py`, line 1670); line
  1672 now asks the rule, which answers nothing for a moon with no
  plane stored.
- THE PLANE EACH MOON TURNS ABOUT is not stored for any of the seven:
  `once_around.py`, `REFERENCE_PLANES`, holds 23 moons and none of
  Uranus's. JPL's table of mean elements
  (https://ssd.jpl.nasa.gov/sats/elem/sep.html): the five large moons
  in "mean equatorial orbital elements" (URA182, epoch 2000-01-01.5),
  i of Miranda 4.4, Ariel 0.0, Umbriel 0.1, Titania 0.1, Oberon 0.1;
  Portia 2.7 and Mab 1.8 in elements "referred to the local Laplace
  planes" (URA184, epoch 2025-01-01.0). The equatorial table prints no
  pole; the Laplace table prints Portia's and Mab's (the section
  above).
- THE TWO ENDS OF URANUS'S AXIS, measured here from the stored
  orbits against Uranus's pole in `constants_new.py` (`planet_poles`,
  right ascension 257.43, declination -15.10; the ecliptic's tilt
  taken from memory, a check only):

      moon      from the stored pole   from the opposite pole   JPL's table
      Miranda   175.48                 4.52                     4.4
      Ariel     179.87                 0.13                     0.0
      Umbriel   179.90                 0.10                     0.1
      Titania   179.88                 0.12                     0.1
      Oberon    179.89                 0.11                     0.1
      Portia    177.26                 2.74                     2.7
      Mab       178.03                 1.97                     1.8

  The stored pole and JPL's table measure from opposite ends of one
  axis. The stored end is the one the IAU calls north; Uranus spins
  backward about it, which `planet_visualization_utilities.py` types
  (lines 599 and 600, 'sense': 'retrograde'). Uranus's ring and
  radiation-belt shells and its spin arrow are drawn from the stored
  end
  (`uranus_visualization_shells.py`, lines 694 and 814;
  `planet_visualization_utilities.py`, lines 657 and 988, through
  `create_planet_transformation_matrix`). Used for the moons as
  stored, it makes every one of the seven retrograde; what it would
  do to the once-around measure, which counts a moon's longitude
  forward in its plane, was not tried here.
- THE STORED FIGURES ARE NOT URANUS'S OWN. The build manifest of Sep
  22 (`documentation/BUILD_MANIFEST_L322_D_earth_pole_20260922.md`)
  compared `planet_poles` with Table 1 of the IAU's report: "257.43
  and -15.10, which are the table's values for Uranus's moons; Uranus
  itself is 257.311 and -15.175." Not fixed then (the note above
  `planet_poles`, which records it on L-322). L-051 (Uranus's pole
  figures in prose) has its Gap the other way round: "confirm -15.10
  is correct, fix the stray -15.18" (corrected in the ledger Dec 4).
  The stored figures are also typed in prose: `idealized_orbits.py`
  line 1603,
  `uranus_visualization_shells.py` lines 694 and 814. The constants
  export lists `planet_poles` as not exported ("no # Unit: line"), so
  the figures do not reach the website that way. This session did not
  open the IAU's report.
- THE SOLUTION JPL SERVES: Uranus itself is watched as `ura184_merged`
  (`data/horizons_solutions.json`), while its accuracy row is
  `DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM`; the same class as
  Saturn's own position (L-564). No moon of Uranus is watched yet, and
  what JPL serves each from was not asked.
- TIER-1 TEXT INSIDE THIS FOLD (PROVENANCE_AUDIT.md, generated Dec 5):
  `idealized_orbits.py` line 1673, the seven moons' orbit note
  ("Uranus analytical orbits not shown due to extreme axial tilt
  (97.77 deg) complexity."); `uranus_visualization_shells.py` line 930
  (the Eta Ring), this fold's only if the ring shell comes to the
  website.

## Part 1: measure first (no file of either repository changes)

1. THE SLIP. For each of the seven, against JPL, by the method the
   website's night uses (the index's `miss`, method
   `page_place_vs_jpl_v1`): the slip in degrees of its own orbit and
   in km; whether it is over 2.4 degrees; and for each one over, the
   spacing the night would pick, the slip left, and whether it reaches
   the one-hour ceiling. Not estimated here. Portia and Mab have the
   shortest typed periods.
2. THE SOLUTIONS, AND THE SURVEY L-577 ASKS FOR. For each of the
   seven: the solution JPL's Horizons names in its answer, and that
   solution's own span from JPL's file list. Then the same two facts
   for the 23 moons already served. Name every moon JPL answers past
   its solution's span, as it does Pan, Prometheus and Pandora.
3. THE PLANES. The seven's rows of JPL's table read again from the
   page (the worksheet of L-574 has them as of Dec 4): the plane, the
   i, and Portia's and Mab's pole. Then the agreement: each moon's
   orbit axis from JPL's positions, against the plane to be stored,
   reproduces JPL's i. For the five large moons that plane's end is
   the inference; say it in those words.
4. ONCE AROUND. Each moon's measured period with its span, its two
   halves and its trips, beside the typed figure.
STOP with the tables. A Report Names Its Items: every moon by name.

## Part 2: the decisions, one at a time, with the tables on the page

Standing rulings carry over and are not asked again (Where We Are,
Settled): a source must describe the solution JPL's Horizons serves;
four figures where no source is read, and the box says so; a body over
2.4 degrees gets several orbits a day, the night picking the spacing;
the period is the time once around, three figures as the fallback; a
visitor's words are plain and a session tests a draft before Tony
sees it; "retrograde" is said by rule.

1. WHICH MOONS. All seven, or the five large ones. For Jupiter his
   ruling was "The 8 major moons."; for Saturn, all twelve that JPL
   places.
2. WHICH SHELLS COME WITH THE FOLD. For Saturn: no new shell with the
   fold. The website serves none for Uranus today, not its rings and
   not its orientation.
3. THE ACCURACY ROWS. Which of the moons a source covers, read
   against the solution JPL serves; each figure shown to Tony before
   it is stored. The rest print four figures with their sentence.
4. THE POLE, RULED ABOVE; two things are still shown to Tony before
   they are stored. Uranus's own figures as the build reads them from
   the IAU's report, beside NAIF's. And the source comment for the
   five large moons' plane, which says its end is inferred.
5. ANY MOON ON A PREDICTION that Part 1 names, here or among the 23.
   For Pan, Prometheus and Pandora his ruling was that each stays and
   its box says JPL's place is a prediction; the class is not ruled.
6. THE FOLD'S TIER-1 LINE: removed, by his default.
7. URANUS'S OWN POSITION (L-564): read in this fold, or left with
   Saturn's for its own small build.
Write the design record, in `documentation/`. STOP. The coordinating
session reviews it before Part 3.

## Parts 3 to 5: the build, across two repositories

- Part 3, THE ORRERY HALF: the moons ruled in are keyed, each with
  NASA's sentence and link, its once-around period (the typed one
  removed), its plane stored in `REFERENCE_PLANES` and its tilt in
  `TABLE_TILT_DEG` with their source lines, its accuracy row or its
  sentence, and the watch on the solution JPL serves. Checks 3 and 5
  of `test_retrograde.py` change with the planes, and the two comments
  in `retrograde.py` are corrected (the section above). EVERY WORD AND FIELD THE WEBSITE'S HALF WILL
  PRINT IS IN THE EXPORT NOW, so Part 4 changes nothing in the orrery
  (on Dec 4 it had to, by Tony's exception). The fold's Tier-1 line is
  removed. URANUS'S ROW OF `planet_poles` IS CORRECTED to the IAU's
  figures for Uranus itself, read from the report by the build, its
  source line made true, the typed copies in prose corrected with it,
  the direction unchanged. Every reader of that row is mapped first
  (Check All Parallel Pipelines; orrery-coding-conventions). L-051 and
  L-322's class are noted. Three checks by name: the rule decides
  each of the seven not retrograde; each moon's angle from its plane
  agrees with JPL's table; Uranus's rings and spin arrow stand where
  they did,
  moved only by the tenth of a degree the figures move. The
  scanner, the maintenance run whole, and the report, which lists
  each data file the run rewrote and what changed in it (on Dec 3 it
  rewrote `data/path_plans.json` and the report gave only the name).
  STOP. Tony looks at the seven in the orrery, centred on Uranus,
  with its rings, its spin arrow and one moon's "Not retrograde"
  hover, and marks the look in his run record; then commits and
  pushes.
- WHAT THE WEBSITE'S NIGHT DOES WITH THE FIRST HALF ALONE: once the
  orrery's night has written the export, the website's night names the
  new moons in its title, "NOT YET ON THE WEBSITE (n): ...", and goes
  on, not red (Tony's ruling of Dec 1, 20:26). Seen for Saturn's
  eleven on Dec 4, in the titles of website commits 44bb3c3 and
  46aa17d.
- Part 4, THE WEBSITE HALF, after a night carries the export: the
  mirror, the fold in the drawer under Uranus, the boxes, several
  orbits a day where Part 1 found the need. The served cache is
  rebuilt against JPL BEFORE the push. The nights have been firing
  about eight and a half hours late (L-569 (the nights fire late)); a
  night can be started by hand, as the green one of Dec 4 was.
- Part 5: Tony's look on his phone; then the close in a coordinating
  session. One thing for that look: this is the first planet whose
  moons' orbits stand nearly on edge to the plane the planets share,
  so what a view centred on Uranus opens on is his to judge.

## Carried from Saturn's fold

- The design record contradicted itself on one sentence across three
  of its points, and the build found it. The review before Part 3
  reads each ruling against the others.
- The skill's words still say a period prints "at most three" figures;
  the ruling is a fallback (L-536). If this build makes a new version
  of horizons-orbital-mechanics, that correction rides it.
- The orrery's night does not run `test_position_digits.py`, by
  design; it has run on Windows only.
- From L-574's build: a reader test hands a cold reader the words and
  nothing else. Its four cost about 44,000 tokens each, by that
  session's report, and Tony's run record has no total (Token
  Economy). The report ends with the count, or with the sizes read
  and written.

## Not verified by this brief

- No moon of Uranus was measured against JPL: this session could not
  reach JPL and had no shell on Tony's computer. The orbit figures are
  the orrery's stored ones, fetched in June 2026.
- The facts of Dec 5 are read from the pushed code, the worksheet and
  the ledger; `test_retrograde.py` was run on the pushed code, 16 of
  16. Nothing was asked of JPL, and NAIF's kernel was not opened.
- The IAU's report was not opened. Uranus's own figures here are the
  manifest's of Sep 22 and the note on NAIF's.
- Every reader of Uranus's stored pole was not mapped; the ones named
  above were found by a search for the dict's name.
- Which solution JPL serves each of the seven from, and its span.
- NASA's sentence for each moon was not read; only that each entry
  has a NASA link.
- No source for any moon's accuracy was looked for.
- What the Solar System room's drawer and a Uranus-centred view do
  with a fold of seven: nothing was looked at on a page.

## Starter prompt, as recommended (one Code session designs and builds)

    This is a Code session in the orrery repository,
    palomas_orrery_for_github: Uranus's moons (L-558), a design talk
    first, then the orrery's half of the build.

    Read documentation/COORD_L558_uranus_fold_brief_20261204.md whole,
    and what it lists under "Read first".

    First the session-start gates: both HEADs, git status in both
    folders, and the skills you read.

    Then do Part 1, the measure, and STOP with its tables. Change no
    file of either repository in Part 1.

    Part 2 is a talk: put the decisions to me one at a time, in plain
    words, and write the design record. STOP there. Do not start
    Part 3 until I say so.

Brief written December 4, 2026 and amended December 5, 2026 with
Anthropic's Claude Fable 5.2, a coordinating session, no code.
