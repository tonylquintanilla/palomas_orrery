<!-- Doc-Kind: hand | Design record of Neptune's fold (L-558, the folds after Mars), Dec 6 2026: the measured slip, solutions, planes, poles and once-around periods of six moons (Part 1), every ruling of the talk (Part 2) with what was read for it, Neptune's own position read (L-564), and what Parts 3 to 5 build. A Claude Code design session; no repository code changed. For the coordinating session's review before Part 3. -->
# Design record: Neptune's fold (L-558), December 6, 2026

Built on orrery d527eb489ccd8621ef5e63ccaaada8777bf57bda at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 2f82c0d6650164942b0c5d811b2ae0cbe646ec05 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), Tony's folders as read at this record's writing. The session
started (09:55) on orrery d6bb769e254d5cb1cdb6ab95c971041ff17a161d and
website 042a91a0f88199334f07523e6c6a9ae675a041c7, each folder at its
GitHub HEAD; Part 1 measured on that base (the website served JD
2461380.5 already). During the talk the nights committed orrery
e1cdcccb and website 2f82c0d6 (data only), and Tony committed his run
record as e30cc972; both folders were found pulled to those. Then a night's
second run committed d527eb48 (data/nightly_run_record.json alone),
and Tony pulled it before this record was placed. The only edit waiting in his orrery
folder is his run record copy,
`documentation/WHERE_WE_ARE_12-5-26_2233_run_record.md`.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: CLAUDE CODE DESIGN SESSION (Claude Opus 5.5), held by
`documentation/COORD_L558_neptune_fold_brief_20261205.md`, Parts 1 and
2. The skills read are the repository's copies, in the parts this talk
needed: horizons-orbital-mechanics 1.23 (its header, lines 278 to 465,
Query Mechanics), gallery-cache-builder 1.26 (its header, The Page's
Own Miss and Several Orbits a Day, Every Question Is Asked of JPL
Fresh), provenance-discipline 2.43 (Finding a body's evidence, step
7), ledger-and-session-records 1.25 (Anchor Requirement, Where a File
Goes, Tony's Local Folders). Each is read in full before the build
part it governs.

Read for the talk, besides the brief whole: CLAUDE.md,
PROJECT_INSTRUCTIONS.md (v4.1), `documentation/WHERE_WE_ARE.md`,
`documentation/HANDOFF_coord_20261206_neptune_brief_and_road.md`;
L-558's notes of Dec 5 and 6; Uranus's design record (the model of
this one) and the point headings of its two reviews; Uranus's finding
on its own position (the model of Neptune's).

THE CONTEXT WAS COMPACTED once, after Decision 4's ruling. Decisions 1
to 4 below are quoted from the session's transcript, read back for
this record; Part 1's figures are from its output files, filed below.

Times are Chicago. Tony's words are quoted as typed.

## 0. Uranus's fold: done

Read from each night's own run record (`data/nightly_run_record.json`
in each repository) and the served `coverage_index.json`, not from
GitHub's run logs:
- ORRERY, e1cdcccb (16:25 UTC, Dec 6): every row green; Constants
  export check clear (sha256 96ccc2130e28 on both sides); Solution
  watch "42 bodies watched ... no solution changed".
- WEBSITE, 2f82c0d6 (17:17 UTC): no "NOT YET ON THE WEBSITE" in its
  title; Portia served on Dec 6 at 12-hour orbits, worst 0.310 deg
  (376.6 km), over the one-orbit limit and nowhere near the ceiling;
  Drawer walk 393 checks, whose Uranus section runs whenever a moon of
  Uranus is served.
- L-569 (the nights fire late): set for 07:17 and 08:17 UTC, they ran
  about nine hours late.
Tony, 11:54: "both the nights have run green now."

## 1. The measure (Part 1)

THE INSTRUMENT. The scripts ran outside both repositories and are
filed with their output in `documentation/worksheets/` (line endings
made LF; otherwise byte for byte as run):
- `measure_L558_neptune_moons_slip_20261206.py`, Uranus's slip script
  with its scratch centre line set to Neptune ('@899', '899',
  'Neptune' -> 'neptune'), importing the website's
  `tools/gallery_cache_builder.py` and running its own functions (the
  method `page_place_vs_jpl_v1`). Output: `..._20261206.json`; the
  control, `..._control_20261206.json` (JD 2461380.5) and
  `..._control_dec5_20261206.json` (JD 2461379.5).
- `measure_L558_moon_solutions_survey_20261205.py`, run unchanged;
  output `measure_L558_moon_solutions_survey_neptune_20261206.json`.
- `measure_L564_barycenter_first_leg_20261206.py`, the Dec 5 script
  with its two dates moved to Dec 6 and 7; output
  `..._neptune_20261206.json`.
- `measure_L558_neptune_planes_once_around_20261206.py`, on Uranus's
  model, with Neptune's poles; output `..._20261206.json`.
All were run as `python -I -B <script> ...`.

THE CONTROL, FIRST. At JD 2461380.5 the script reproduced the served
index: Titan 18.550851 km, 0.000523141 deg, orbit print
a9c3aa58cfad0323; Oberon 103.645097 km, 0.00949404 deg, print
5c482e229bd4458c. Re-run at JD 2461379.5, Titan gave 23.556734 km,
Uranus's record's figure: the instrument is live.

### 1.1 Which moons JPL places, and which solution serves them

JPL's table of mean elements: NEP098, equatorial, epoch 2000-01-01.5,
no pole printed: Triton 157.3, Naiad 4.7, Thalassa 0.2, Despina 0.0,
Galatea 0.0, Larissa 0.2, Proteus 0.6, Hippocamp 0.3 (i, deg). NEP105,
ecliptic: Nereid i 5.1, P 360.133039 d. NEP104, ecliptic: Halimede,
Psamathe, Sao, Laomedeia, Neso, S/2002 N5, S/2021 N1. JPL's reference
53, Brozovic and Jacobson (2026), "Delivery of ephemerides for inner
satellites of Neptune and Triton, NEP098", and reference 44, Jacobson
(2024), NEP105, are both personal communications.

Horizons serves all six candidates, Thalassa and Neptune itself from
`nep098_merged`. JPL's files page gives NEP098 1800-01-01 to
2100-01-10; NAIF's merge runs to 2199-12-31. NEREID: JPL's page lists
NEP105, but NAIF's NEP098 file integrates Nereid (802) itself, and
Horizons serves it from there. NAIF's notes say "Integrated orbits -
Fit to Earthbased data", with no uncertainty. None is served past its
span: no moon is on a prediction (L-577).

### 1.2 The slip

km and degrees of the orbit; the distance's miss in km after the
semicolon.

    Moon      a, km       one day               two days              served
    Triton      354,766      5, 0.00064; 3        22, 0.0031; 11       one orbit
    Nereid    5,520,527     41, 0.00052; 18      149, 0.0021; 34       one orbit
    Proteus     117,674    342, 0.166; 6         665, 0.324; 22        one orbit
    Larissa      73,593  1,088, 0.847; 30      2,061, 1.605; 80        one orbit
    Galatea      62,005  1,449, 1.338; 77      3,166, 2.925; 82        12 h
    Despina      52,588  2,344, 2.557; 0       4,686, 5.112; 1         12 h

Galatea and Despina are over the 2.4 deg limit at one orbit; at
12-hour orbits (7 orbits), Galatea's worst is 0.405 deg (449 km,
distance 106 km) and Despina's 0.771 deg (710 km, distance 124 km).
Neither nears the one-hour ceiling (L-567).

### 1.3 The barycenter (L-564, the first leg)

`nep098_merged` carries DE442's Neptune barycenter (NAIF's notes):
352.153 km from DE441's (Horizons, the barycenter asked alone) on Dec
6, 352.203 km on Dec 7. Uranus re-measured: 1,232.533 km, as before.

### 1.4 The planes and the poles

Pole figures (right ascension, declination, deg):

    Stored today (constants_new.py line 1161)    299.36     43.46
    IAU, J2000                                   299.3337   42.9504
    IAU, Dec 6, 2026                             299.5048   42.9610
    JPL's NEP098 file, J2000                     299.3916   42.9676
    JPL's NEP098 file, Dec 6, 2026               299.5232   42.9756
    JPL's file read with sine and cosine swapped 299.9365   43.2718
    JPL's mean pole alone                        299.4129   43.3519

The IAU figures are NAIF's `pck00011.tpc`, which states it carries the
2015 report's values (its reference [1]): RA 299.36 + 0.70 sin N, Dec
43.46 - 0.51 cos N, N = 357.85 + 52.316 T. USGS's copy of the report
refused automated access (403); the report itself was not opened. The
Archinal PDF in `papers/` is the 2019 correction (CMDA 131:61), which
does not touch Neptune. JPL's pole is the NEP098 notes' ZACPL8, ZDEPL8
and four periodic terms; the file does not say which terms take sine
and which cosine; read in the IAU's form, it agrees with the IAU's to
0.02 deg, and read the other way it is worse.

Each moon's angle from each pole, deg, the mean orbit axis over 80
trips:

    Moon      stored    IAU J2000   IAU Dec 6   JPL Dec 6   JPL's table
    Triton    156.823   157.318     157.333     157.322     157.3
    Proteus     1.050     0.565       0.540       0.552       0.6
    Larissa     0.714     0.366       0.258       0.255       0.2
    Galatea     0.518     0.147       0.022       0.020       0.0
    Despina     0.473     0.160       0.051       0.032       0.0

Nereid: 5.023 deg from the ecliptic (JPL's table 5.1), about 28.3 to
28.8 deg from Neptune's spin axis.

THE SPIN. Triton is 157 deg from Neptune's spin axis: retrograde by the
rule (L-574). The other five go the same way Neptune spins.

### 1.5 Once around

By `once_around.measure` (80 trips, 8 positions a trip), in JPL's
NEP098 pole of Dec 6 for five and the ecliptic for Nereid:

    Moon      days         halves                    prints   typed      table
    Triton    5.8768576    5.8768787, 5.8768678      5.88     5.88       5.8792
    Nereid    360.1690611  360.3052057, 359.9601131  360      -          360.133
    Proteus   1.1223148                              1.12     -          1.1229
    Larissa   0.5546533                              0.555    -          0.5549
    Galatea   0.4287443                              0.429    0.428744   -
    Despina   0.3346555                              0.335    0.334656   -

None refused. Nereid's halves are 0.345 days apart against a 0.36-day
limit: the closest of the six to a refusal; its span runs 1947-11-27
to 2026-12-06 and its axis strays 0.323 deg. Triton's span:
2025-08-22 to 2026-12-06.

The plane ruled for storage (Decision 4) is the IAU's of Dec 6, 0.02
deg from the one measured in; the printed periods are expected not to
move, and Part 3's own run of `once_around.py` is what says so.

### 1.6 Nereid, and the sizes

Nereid is drawn as an orbit: `path_or_orbit.is_small_body` is False
for a majorbody moon (the e rule is for small bodies only). Its
apoapsis is 9,637,380 km and periapsis 1,403,674 km, 27.2 times
Triton's a: in a view centred on Neptune with every moon shown, Nereid
sets the opening zoom.

Sizes, JPL's physical-parameters page, mean radius, citing its
reference 1 (Archinal et al. 2018): Triton 1352.6 +- 2.4, Proteus 208
+- 8, Nereid 170 +- 25, Larissa 96 +- 7, Galatea 79 +- 12, Despina 74
+- 10, Thalassa 40 +- 8, Naiad 29 +- 6 km. The six are Neptune's six
largest by these figures; Despina (148 km across) to Thalassa (80 km)
is the cut.

## 2. The rulings (Part 2)

1. WHICH MOONS. Put: all six, Triton, Proteus, Nereid,
   Larissa, Galatea and Despina, recommended; Nereid's cost is the
   view, not the moon. **RULED (10:14): "A"**, all six.
2. THE RINGS. Put: the orrery's five rings (Galle, Le Verrier,
   Lassell, Arago, Adams) are typed with a comment citing "NASA
   Planetary Ring Node; Smith et al. (1989)", unread; Le Verrier and
   Arago have no width; the hovers' claims that Galatea confines the
   Adams arcs and Despina may maintain Le Verrier are unread; the
   website's Neptune feature entry is `{}`, and a pole sent to the
   website travels as exported numbers (Uranus's ruling).
   **RULED (10:18): "B"**: Neptune's rings come as their own fold,
   with Uranus's, after Pluto's moons, as the road lists them. No new
   shell with this fold; no moon's box mentions rings.
3. THE ACCURACY ROWS. Put: NEP098's only credit is a personal
   communication; NAIF's notes state no uncertainty; Nereid's credited
   NEP105 is also a personal communication and is not what Horizons
   serves; no published paper read describes NEP098 (one web search:
   Brozovic et al. 2020; Jacobson 2009; an A&A 2021 paper on the inner
   moons' few observations). **RULED (10:24): "A to revisit during
   pass 2."** All six on the four-figure fallback with its sentence,
   revisited in the second pass. Galatea and Despina may lose a figure
   to the page's own miss (about 110 to 120 km at 12-hour orbits); the
   build works the digits out. The solution watch covers all six.
4. NEPTUNE'S POLE. Put with the table of 1.4. **RULED (10:36): "A"**:
   `planet_poles['Neptune']` corrected to the IAU's full figure for
   Dec 6, 2026, 299.505 and 42.961, for the planet and as the plane of
   Triton and the four inner moons (Nereid's plane is the ecliptic,
   JPL's table's); JPL's NEP098 pole (299.523, 42.976) recorded beside
   it as a second reading; Neptune's spin direction kept. Tony asked,
   "Should we add this to the 30 day checker?" Measured: a figure
   fixed at Dec 6, 2026 drifts from the formula 0.005 deg in a year,
   0.047 in ten, first 0.1 deg after 22 years (about 2048), 0.23 in 50,
   0.45 in 100; the same backward. Put: A, a check failing at 0.1 deg
   with one of the stored figure at its own date (recommended); B, a
   30-day refresh; C, neither. **RULED (11:54): "C. 2048? lol!"** No
   drift check; the date in the source line carries it.
5. TRITON'S WORDS. Put: the rule's lines as `retrograde.py` prints
   them for Phoebe today, on Triton's orbit hover: "Retrograde: it
   moves around Neptune in the opposite direction to the way Neptune
   spins." / "Decided by its tilt from the plane its orbit slowly
   turns around like a wobbling top:" / "157.3 deg in JPL's table. Over
   90 deg means it goes around backward." / "(The i above is measured
   from the ecliptic.)"; the first sentence also on its box. Two notes
   with no source: Triton's (`idealized_orbits.py` lines 1574 to 1576,
   Tier-1 in PROVENANCE_AUDIT.md) and Nereid's (lines 1586 to 1588,
   "Most eccentric known moon in solar system / Likely perturbed by
   Triton's capture", which the audit does not flag). **RULED (12:58):
   "A. Remove unsourced information with the braid."** The sentence as
   built; both notes removed as one class; the half-degree point
   recorded (below).
   THE HALF-DEGREE POINT. JPL's 157.3 is from Neptune's equator.
   Neptune's pole circles a fixed axis about every 688 years (the
   IAU's N term); from that fixed axis Triton tilts 156.8 deg. That
   this fixed axis is the one Triton's orbit turns around is a reading
   of the formula, not measured. So "the plane its orbit slowly turns
   around" is about half a degree loose for Triton; the verdict does
   not depend on it.
6. MOONS ON A PREDICTION. None (1.1). No ruling needed; said to Tony
   in the report Tony answered at 13:39.
7. THE OLD CODE. Put: the hover's "Neptune analytical orbits not shown
   due to pole orientation and Triton complexity." (lines 1600 and
   1601), the last line of every Neptune moon's orbit hover but
   Triton's and Nereid's; `test_triton_rotations` (line 6125), called
   by nothing; the Neptune branch of `plot_satellite_orbit` (line
   3596): with Neptune at the centre the moon loop takes
   `parent_planets[center_id]` (line 4786) and every name in
   `NEPTUNE_MOONS` (line 153, which holds all six, with Naiad and
   Thalassa) goes to the osculating orbit alone (line 4929), so the
   branch is reached only by a moon of Neptune missing from that list
   (read, not run); and the dispatch comment (line 4933) giving
   "Neptune's pole RA (299.36 deg)", false after Decision 4. **RULED
   (13:39): "A"**: the hover's two lines and `test_triton_rotations`
   removed; the comment's pole figure corrected; the Neptune branch
   recorded on L-509 (obsolete code), not removed.
8. NEPTUNE'S OWN POSITION (L-564). **RULED (13:44): "A"**: read now,
   as Uranus's was. Read the same hour:
   `documentation/FINDING_L564_neptune_itself_nep098_20261206.md`, the
   script and output
   `documentation/worksheets/measure_L564_planet_from_barycenter_20261206.py`
   (run as `python -I -B ... neptune <out.json>
   measure_L564_planet_from_barycenter_neptune_gm_20261206.json`). In
   short: the row stands, and nothing printed changes.
   - The barycenter inside `nep098_merged` is DE442's, 352 km from
     Horizons' own (DE441).
   - Neptune's centre sits 74.11 km from its barycenter, nearly all
     Triton's pull (GMs from NEP098's own file, no uncertainty
     printed); the formula reproduces Horizons to 0.00 and 1.13 m.
   - No source read describes DE442's Neptune: NAIF's notes describe
     DE442 as DE440 updated with Uranus, Mars and Juno data. Neptune
     stays on the rows' "Still to be read". The DE440 paper (Park et
     al. 2021, AJ 161:105, which NAIF cites) is not in `papers/` and
     was not opened.
9. THE MOON'S ORBIT HOVER. Put: the Moon's osculating hover
   (`idealized_orbits.py` line 4182) is the one hover of a moon with a
   stored plane that never asks the rule; with it, after its i line:
   "Not retrograde: its tilt from the plane its orbit slowly turns
   around like a wobbling top" / "is 5.16 deg in JPL's table, under 90
   deg, so it goes around Earth the same way Earth spins." / "(The i
   above is measured from the ecliptic.)" (printed by
   `retrograde.orbit_hover_lines('Moon')` today). Whether that hover's
   i is from the ecliptic was not confirmed; the analytical hover is
   not touched. **RULED (13:50): "A"**: added in this build, after that
   check.

ASKED DURING THE TALK (12:58): "Can you check if JPL has updated the
BepiColombo path since entry?" JPL's sheet for -121, asked live, equals
the stored one (`data/spacecraft_sheets.json`): Revised Nov 23, 2026;
file `bc_mpo_fcp_00243_20181020_20270411_v01`; "Data fit through
2026-Nov-17, prediction thereafter". The path plan was made Nov 25 from
it, its span ending at the fit day. JPL's distances from Mercury, every
4 days: about 169,000 km on Nov 17; closing from Nov 21; 3,000 to
17,000 km from about Nov 29: the capture lies wholly in the
prediction, so the orrery's drawing stops before it. The night's sheet
check recorded the last two revisions (Oct 31, Nov 25); it will see
the next.

## 3. What is built (Parts 3 to 5)

PART 3, THE ORRERY. As the brief's Part 3, with the rulings above:
- A MOON NEW TO THE ORRERY IS DEFINED FIRST: Proteus (808), Nereid
  (802) and Larissa (807). Every place a new object touches is mapped
  before the first edit (`ADDING_OBJECTS_GUIDE.md`; `dep_trace.py`;
  Check All Parallel Pipelines).
- The six keyed in `celestial_objects.py`, nearest first (Despina,
  Galatea, Larissa, Proteus, Triton, Nereid), each with NASA's
  sentence and link read on its page (not read yet), its once-around
  period by `once_around.py` around Neptune's centre in its stored
  plane, the typed `mission_info` periods removed (Triton 5.88,
  Despina 0.334656, Galatea 0.428744).
- The planes: `REFERENCE_PLANES` and `TABLE_TILT_DEG` in
  `once_around.py` gain the six: five in the IAU pole of Dec 6, 2026,
  Nereid in the ecliptic; tilts 157.3, 0.6, 0.2, 0.0, 0.0 and 5.1 with
  their source lines. `NO_PLANE` in `test_retrograde.py` loses Triton,
  Despina and Galatea; a check holds each moon's angle from its
  stored plane to JPL's table.
- `planet_poles['Neptune']` corrected to 299.505, 42.961, with a true
  source line (NAIF `pck00011.tpc`, the IAU 2015 values, worked at Dec
  6, 2026; the report itself not opened) and JPL's NEP098 pole named
  beside it. Every reader of the row mapped first, the typed copies
  corrected with it (the comment at `idealized_orbits.py` line 4933
  among them); Neptune's rings and spin arrow shown to stand where
  they did, moved only by the half degree.
- Accuracy: the four-figure fallback with its sentence for all six
  (item 3); the solution watch extended to them (`nep098_merged`).
- Item 5: Triton's sentence comes from the rule once its plane is
  stored; Triton's and Nereid's unsourced notes removed, with a REMOVED
  note. With those notes and item 7's two lines gone, the three hover
  branches at lines 1566 to 1602 differ by one sentence; whether they
  become one is the build's (One Renderer).
- Item 7: the hover's two lines and `test_triton_rotations` removed.
- Item 8: a note for Neptune on
  DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM; the rows' header keeps
  Neptune on "Still to be read".
- Item 9: the Moon's osculating hover gains
  `retrograde.orbit_hover_lines('Moon')`, after its i is confirmed to
  be from the ecliptic.
- Nereid's once-around period at 32 positions a trip, the refusal kept
  for every moon (section 4, point 1, ruled 15:57).
- The first leftover, built without a ruling: `retrograde.py` checks
  "the same way <planet> spins" for a moon added later, as it already
  refuses a false retrograde sentence.
- EVERY WORD AND FIELD THE WEBSITE'S HALF WILL PRINT IS IN THE EXPORT,
  so Part 4 changes nothing in the orrery.
- The scanner, `orrery_maintenance_run.py` whole, and the report,
  naming each data file the run rewrote and what changed in it. STOP.
  Tony looks at the six in the orrery, centred on Neptune, with its
  rings, its spin arrow, Triton's retrograde hover and one "Not
  retrograde" hover, and the Moon's hover; marks the look in his run
  record; commits and pushes.
WHAT THE WEBSITE'S NIGHT DOES WITH THE FIRST HALF ALONE: it names the
new moons in its title, "NOT YET ON THE WEBSITE (n): ...", and is not
red (Uranus, night #89, website cdabd7d5).
PART 4, THE WEBSITE, after a night carries the export: the mirror; the
builder's `CENTER_SLUG_MAP` gains '@899', '899' and 'Neptune' ->
'neptune'; the fold in the drawer under Neptune; the boxes; several
orbits a day for Galatea and Despina (12 hours today, the night
picking it); the walk's Neptune section. No starter prompt is written
here: the coordinating review of Part 3 writes it after that night.
The served cache is rebuilt against JPL BEFORE the push. STOP.
PART 5: Tony's look on his phone (what a Neptune-centred view opens on,
with Nereid setting the zoom, is his to judge); then the coordinating
close.

## For the coordinating session's review and the ledger

- L-509 (obsolete code): the Neptune branch of `plot_satellite_orbit`
  (line 3596), reached only by a moon of Neptune missing from
  `NEPTUNE_MOONS`. One class with Uranus's list, not chased.
- L-564: Neptune's two legs read (its finding); a source for DE442's
  Neptune owed (the DE440 paper the likely first read); Mars and Pluto
  from the Sun remain.
- THE CLASS Uranus's reading found now has Neptune's figure: a moon
  file's barycenter 352 km from the one Horizons gives alone.
- Nereid: JPL's page credits NEP105; Horizons serves NEP098's Nereid.
  Read, not explained.
- Item 3 is to be revisited in the second pass, by Tony's ruling.
- The rings' fold (item 2): five radii unread against their cited
  source, two with no width, two hover claims about Galatea and Despina
  unread.
- L-569 (the nights fire late): about nine hours on Dec 6.
- L-558's Gap: Tony's "with the braid" (item 5) applied to Nereid's note
  as the same class as Triton's.

## Said to Tony and corrected

- Decision 4 was put as "the plane the five inner moons and Triton are
  measured in". The inner moons are four: Proteus, Larissa, Galatea and
  Despina. The ruling is recorded with four; said to Tony in the report
  that carried this record.
- Review point 1, about 14:55: Tony asked whether Nereid's gap was
  physics, not data acquisition, and was told "Yes, it's physics, and
  there's nothing to fix", unmeasured, repeating the review's own
  reading ("pulled about, not from noise"). Measured before 15:53:
  it is the measure's sampling (section 4, point 1). Said to Tony in
  the next report, and the B recorded on it put again.

## 4. After the coordinating review (Dec 6, afternoon)

The review, `documentation/REVIEW_L558_neptune_design_record_20261206.md`
(placed 14:22), holds the record and names five points before Part 3.
Tony (by phone): "Answer its five points, putting to me the ones that
are mine to decide, one at a time, before Part 3 starts." Each point
was checked against the code at d527eb48 before it was answered.

1. NEREID'S PERIOD, NEAR ITS LIMIT. Confirmed: its halves differ by
   9.58e-4 of its period, 0.96 of HALVES_LIMIT (1.0e-3); the other
   five stand at 0.00 (Triton 1.86e-6, the four inner moons under
   3e-7). A refusal saves nothing and exits 1 (`once_around.py`, the
   docstring's WHAT MAKES IT FAIL; `refused`, line 404): the night is
   red, and the box goes on printing the last saved block, or the
   fitted period if none was ever saved (`orbital_period.once_around`
   checks no age). Both halves print "360". Put to Tony: A, keep the
   rule (red, a session decides; Nereid on L-576); B, for Nereid a
   failed measure named in the night's title, not red. **TONY (about 14:55):
   "Wait, the issue is physics not data acquisition right? There's
   nothing to fix."** Answered "yes", unmeasured, and recorded as B.
   WRONG (said to Tony and corrected, below). Tony then asked: "even if
   the measure fails, is that a measurement issue or is it just
   perturbation and real." MEASURED
   (`documentation/worksheets/measure_L558_nereid_once_around_sampling_20261206.py`
   and `.json`): the 80-trip span ending today and 30, 365 and 1825 days
   earlier, in the ecliptic (the orbit's own mean plane gives the same
   to 0.002 d):

       ends        8 a trip (today's)            32 a trip
       today       gap 0.345 d, 0.96 of limit     0.011 d, 0.03
       30 d back   0.128 d, 0.36                  0.001 d, 0.00
       365 d back  0.215 d, 0.60                  0.014 d, 0.04
       1825 d back 0.401 d, 1.11 (REFUSED)        0.025 d, 0.07

   At 8 positions a trip the gap swings tenfold with a month's shift of
   the span, which no change in the orbit does; at 32 it is small on
   every date, and the period steadies at 360.143 to 360.155 days
   (360.096 to 360.198 at 8). So the gap is the MEASURE: 8 positions a
   trip are 45 days apart, and Nereid (e 0.75) sweeps its periapsis
   faster than that. Not physics. Both print "360". Proposed instead:
   Nereid measured at 32 positions a trip, the refusal kept as it is
   for every moon. Put to Tony again (the B above rested on the wrong
   answer): A, Nereid at 32, the check kept for all; B, every moon at
   32. **RULED (15:57): "A"**, replacing the B. Part 3 gives
   `once_around.py` a per-moon count of positions a trip (Nereid 32,
   every other moon PER_ORBIT's 8) with its source line naming this
   worksheet, and `test_once_around.py` a planted fault for it.
2. NEREID'S WORDS. Method, as the review gives it: Nereid's hover joins
   Tony's look at Part 3's stop; its source lines in `once_around.py`
   carry the three facts (JPL's table measures Nereid from the
   ecliptic; the 5.1 is NEP105's row while Horizons serves NEP098's
   Nereid, 5.023 deg measured; whether the ecliptic is the plane
   Nereid's orbit turns around was not read). The hover's words are
   the rule's, as Triton's are; if the look finds them wrong for
   Nereid, that is a ruling then.
3. WHAT A NEPTUNE-CENTRED VIEW OPENS ON. Tony's, and put at Part 3's
   stop, after he has seen the six in the orrery, as the review asks,
   so that the review of Part 3 writes it into Part 4's prompt.
4. ONE FIGURE, SEVERAL STORES. Confirmed at d527eb48: the figures 299.36
   and 43.46 stand in `constants_new.py` line 1161 (the row),
   `neptune_visualization_shells.py` lines 1563 and 1564 (code, the
   rings' drawing) and 1207 (docstring), `idealized_orbits.py` line
   1497 (docstring) and line 4934 (the dispatch comment; the record's
   "4933" was the line above it). Method, settled: the rings' code
   reads `planet_poles['Neptune']` instead of its typed figures; the
   two docstrings and the comment are corrected; the five rows of
   `REFERENCE_PLANES` stay typed figures, as Uranus's are, and a check
   in `test_retrograde.py` holds each equal to the row. Part 3's report
   names every reader of the row. Neptune's typed tilt (28.32 deg,
   line 1560) is recorded, not changed.
5. JPL'S POLE, "RECORDED BESIDE IT" (Decision 4). Method, settled: the
   row's note gives 299.523, 42.976 as this session's reading of the
   NEP098 file's terms, sine for right ascension and cosine for
   declination as the IAU writes its own; the file does not say which;
   read the other way the figure lies about 0.4 deg off. Never called
   JPL's stated pole.

FOR PART 3'S REPORT, from the review's smaller points: section 1.6's
"six largest" is of the eight moons JPL's page sizes, not of all
sixteen (the seven outer ones are not among them); the four inner
moons' halves are in the output file (above, point 1); the six periods
print again from Part 3's run, in the stored plane; and whether the
pole's correction changes `data/constants_export.json`.

## Not verified by this record

- The IAU's report itself (USGS refused); its values read from NAIF's
  `pck00011.tpc`.
- Which of JPL's pole terms take sine and which cosine: the file does
  not say; the reading agreeing with the IAU to 0.02 deg is the
  evidence.
- NASA's moon pages: not read; each sentence and link is read in Part 3.
- The sizes: JPL's page, not Archinal et al. (2018) itself.
- DE442's Neptune: no source read.
- That Triton's orbit turns around the IAU's fixed axis (item 5's half
  degree): a reading of the formula.
- Whether the Moon's osculating hover's i is from the ecliptic (item 9).
- The periods in the ruled plane: measured in JPL's file pole, 0.02 deg
  away; Part 3's run says.
- The old Neptune branch's reach: the dispatch read, not run.
- How far the corrected pole moves Neptune's rings and spin arrow: about
  half a degree by the figures; not drawn.
- The nights: read from their run records and served files; GitHub's
  run logs not opened.
- BepiColombo's distances from Mercury: every 4 days, rough.

Design record written December 6, 2026 with Anthropic's Claude Opus
5.5, in Neptune's fold (L-558), no repository code.

## 5. As built (Part 3), December 6, 2026, evening

Built on 63af1745bae0ca60afb710d85bc7aa5ee04c002d at
https://github.com/tonylquintanilla/palomas_orrery (branch main), read
live this evening; Tony's folder at the same commit. Not committed.

THE SIX, NEAREST FIRST: Despina, Galatea, Larissa, Proteus, Triton,
Nereid, in `celestial_objects.py` (each with NASA's sentence and page,
read Dec 6; the typed periods gone from `mission_info`),
`orbital_elements.parent_planets`, the checkboxes and variables in
`palomas_orrery.py`, and colours for the three new ones in
`orrery_colors.py`. No typed elements are added: plotting fetches each
moon's elements live, and the Period fetch stored them.

THE PLANES (`once_around.py`): 801, 805 to 808 at 299.505, 42.961,
"Neptune's equator, the IAU's pole"; 802 at the ecliptic; tilts 157.3,
0.0, 0.0, 0.2, 0.6 and 5.1 with their source lines, Nereid's three
facts among them (section 4, point 2). PER_ORBIT_BY_TARGET {'802': 32}
and per_orbit_for (point 1); a record measured at another count is due
again. `test_once_around.py` check 10, with its planted fault (Nereid
at the common 8: caught, "NEREID SAMPLED TOO COARSELY").

THE RULE (`retrograde.py`): the first leftover built: "the same way
<planet> spins" is said only where `spin_angle` is 90 degrees or less,
and left out by name otherwise. `test_retrograde.py`: NO_PLANE is
Charon alone; Triton joins the retrograde; check 6 names each moon's
own planet; check 10 holds the five planes equal to
`planet_poles['Neptune']` (planted: the old 299.36, 43.46, each named);
check 11 holds "the same way" to the spin angle (planted: Neptune's
spin turned with the check taken out, Despina named). The stale
exception for `idealized_orbits.py`'s "Retrograde" went with the
function it named.

THE OLD CODE AND NOTES (`idealized_orbits.py`): Triton's and Nereid's
notes and the two "analytical orbits not shown" lines removed, with a
REMOVED note; the three hover branches are one, so Triton's and
Nereid's hovers gain the line on what an osculating orbit is.
`test_triton_rotations` removed (153 lines), with a REMOVED note. The
docstring and the dispatch comment name the corrected pole. The old
Neptune branch of `plot_satellite_orbit` stays, for L-509.

THE MOON (Decision 9): its i is from the ecliptic: the elements are
asked with astroquery's `elements()`, whose `refplane` default reads
'ecliptic' in the installed signature, and the cached i is 5.03 deg.
Its hover now carries the rule's three lines.

POINT 4 CORRECTED. `neptune_visualization_shells.py` lines 1563 and
1564 were not code that draws: `pole_ra`, `pole_dec` and `neptune_tilt`
were assigned and never read. The rings are turned by
`orient_to_planet_pole(x, y, z, 'Neptune')`. The three lines are
removed with a REMOVED note; the docstring names the row.

THE ROW'S READERS, by name: `idealized_orbits.create_planet_transformation_matrix`,
through which `orient_to_planet_pole` (Neptune's rings),
`planet_visualization_utilities.build_rotation_axis_traces` (the spin
arrow) and `build_dipole_cone_traces` (the magnetic cone) read it;
`retrograde.spin_angle`; `idealized_orbits.plot_satellite_orbit`'s old
Neptune branch (L-509); `idealized_orbits.debug_planet_transformation`;
`test_retrograde.py` check 10. The typed copy is `REFERENCE_PLANES`'
five rows, held equal by check 10. The pole moved 0.510 deg.

`solution_watch.py`: a comment only, that nep098 was read and is not
listed as documented. `position_accuracy.py`: unchanged; all six
resolve to four figures with the unread sentence by its existing rule.
`data/constants_export.json`: only the store's fingerprint changed
(96ccc2130e28 to 0e5816744e52); `planet_poles` is not exported.

THE SIX PERIODS, this run, in the stored planes:

    Moon      once around    halves                     gap/limit  prints
    Despina   0.3346555      0.3346555, 0.3346555       0.00       0.335
    Galatea   0.4287443      0.4287443, 0.4287443       0.00       0.429
    Larissa   0.5546533      0.5546532, 0.5546531       0.00       0.555
    Proteus   1.1223148      1.1223149, 1.1223148       0.00       1.12
    Triton    5.8768575      5.8768787, 5.8768678       0.00       5.88
    Nereid    360.1711706    360.2625908, 360.2074608   0.15       360

Equal to section 1.5 at the printed figures. Nereid at 32 a trip, 79
whole trips (the span is 80 fitted periods, 359.87 days each).

THE RUN: `orrery_maintenance_run.py`, 41 of 42 checkers pass;
Retrograde suite 21 of 21; Once around suite 12 of 12 planted faults;
Position digits 38 of 38; Provenance scanner 0 Tier-1, no file's count
rose. RED: Constants change, as in Uranus's fold: the two lines of
`planet_poles['Neptune']` are a dict inside a dict, a shape it does not
read; it clears once the change is committed. The Period fetch fetched
the six, new entries Larissa, Proteus and Nereid; Once around measured
the six; the Solution watch asked six, 48 bodies watched, no solution
changed.

THE PRE-TEST: every edited file compiles, ASCII, LF
(`orbital_elements.py`'s working copy was CRLF and is now LF, as the
index holds it). The live dispatch, `plot_idealized_orbits` centred on
Neptune with the six: 12 traces, each moon an orbit and a hover, Triton
"Retrograde", the five "Not retrograde ... the same way Neptune
spins", none with a removed line; centred on Earth, the Moon's hover
with its lines; the rings 22 traces, the spin arrow 6. The orrery's
window from a throwaway copy ran until `timeout` stopped it (exit 124,
no traceback); the copy deleted.

FOR THE REPORT: section 1.6's "six largest" is of the eight moons JPL's
page sizes. The INFO tooltips (`info_dictionary.py`: Triton, Despina,
Galatea, unsourced, Triton's typed "Retrograde") are a class recorded,
not changed; the three new moons have none.

As-built written December 6, 2026 with Anthropic's Claude Opus 5.5.

## 6. After Tony's look (Dec 6, night)

Built on orrery a11783e9b734dbb39baee54763829fc7552ceb52 at
https://github.com/tonylquintanilla/palomas_orrery (branch main), Tony's
push of Part 3 (477f97ca) and its caches, read equal to origin HEAD this
session; git status clean but for his run record copy.

THE LOOK, READ FROM HIS TWO SAVED PLOTS (a script over the plot's JSON,
not by eye): `palomas_orrery_images/solar_system_20261207_0354_neptune_system.html`
(81 traces) and `..._20261207_0422_earth_system.html` (27 traces).
- The ring planes (Galle, Adams) and the spin arrow are 0.000 to 0.001
  deg from the stored pole (299.505, 42.961) and 0.510 from the old one;
  the Outer Dusty Ring 0.049.
- The osculating orbits from the pole: Despina 0.05, Galatea 0.02,
  Larissa 0.26, Proteus 0.54, Triton 22.67 (180 - 157.3 = 22.7), Nereid
  28.89 deg.
- Every hover as built: Triton's "Retrograde ... 157.3 deg in JPL's
  table"; the other five "Not retrograde ... the same way Neptune
  spins"; the six boxes' periods 0.335, 0.429, 0.555, 1.12, 5.88, 360
  days; each NASA sentence and link. The Moon's osculating hover carries
  its lines (5.16, "the same way Earth spins").
- Found, legacy: a moon's "Actual Orbit" is 50 points over the plot's
  span (`satellite_points`, `palomas_orrery.py` near line 5198), so on
  28 days one point every 0.56 days: Proteus's line runs back and forth
  across its orbit (half a trip a step, longest step 235,295 km), Larissa's
  barely moves (almost a trip a step), Despina's and Galatea's are stars.
  Uranus's inner moons draw the same way. Tony: "this is a legacy issue."
  Recorded, not changed.

HIS QUESTIONS AND RULINGS, from his run record copy
`WHERE_WE_ARE_12-5-26_2233_run_record.md`:
- NEREID. Asked "Nereid is very eccentric and at different inclination.
  is this correct?" Answered: e 0.746; its orbit 28.9 deg from Neptune's
  equator in his plot and about 5 from the ecliptic. The hover's "its
  tilt from the plane its orbit slowly turns around" asserted for Nereid
  what was not read (the third fact on its source line in
  `once_around.py`); the verdict holds from either plane. **RULED: "A"**,
  the hover says only what JPL's table says. Built below.
- UNSOURCED. Asked "please confirm that we have removed unsourced
  information." Answered: from the Neptune plot's hovers, yes (the two
  notes, the "analytical orbits not shown" lines, the unused Triton
  test); still there, the checkbox tooltips of Triton, Despina and
  Galatea, and the Moon's "Analytical Orbit" hover's old explanation
  (its list of "secular variations", "valid over months"), outside this
  fold. Then: "wait, i thought that we removed the unsourced information
  when we worked on Uranus. Also, i see descriptions that suggest they
  come from the object dictionary." Read: Uranus's fold changed only four
  wrong Horizons numbers in those cards (its record, section 5); their
  words wait for a build of their own by his rulings of Dec 2, 13:49 and
  13:54 (Uranus's record quotes them) and Dec 4 (test_retrograde.py's
  exception: "the legacy i button's text is left for its own redesign
  (L-571)"). The tooltip is `INFO`, the dictionary in `info_dictionary.py`
  (`create_celestial_checkbutton`, `INFO.get(name)`), the same card text
  the i button shows; the plot hover's NASA sentence is a different
  store, `celestial_objects.py`'s `mission_info`, quoted from NASA with
  its link.
- THE OPENING VIEW. His answer: "farthest object plus the normal buffer,
  i believe 20%. This may cut part of the orbit."; then, to this
  session's reading of it as a new rule, "this is not a new rule. please
  check." Checked: orrery-coding-conventions, The Opening View: "Every
  view opens on the farthest thing drawn, plus 20 percent", an orbit
  counted by its far end as drawn (his rulings of 2026-10-18 and 10-19).
  His plot opens at 0.07714 AU, which is Nereid's osculating far end
  (a(1+e) = 0.06429 AU) times 1.2, so the whole orbit is in view and
  nothing is cut. On the website, the four planet rooms built so far
  (Mars, Jupiter, Saturn, Uranus) serve the same arrival block, nothing
  ticked on opening (`drawn: []`, `moon: false`, `data/objects_config.json`
  at the website's working copy). The review's point 3 needs no new
  ruling: Part 4 takes the standing rule and the same arrival as the
  other four. Said to Tony first as a new rule; corrected.

AS BUILT, AFTER THE LOOK (no change to any measure, plane or tilt):
- `once_around.py`: TABLE_PLANE_ONLY = {'802': "the ecliptic"}, with its
  source and his ruling; a docstring entry.
- `retrograde.py`: `_hover_lines` names a plane in TABLE_PLANE_ONLY only
  as the plane JPL's table measures from, in both branches; a docstring
  entry. Nereid's hover now reads: "Not retrograde: its tilt from the
  ecliptic is 5.1 deg in JPL's table, under 90 deg, / so it goes around
  Neptune the same way Neptune spins. / (The i above is measured from the
  ecliptic.)" Every other moon's words are unchanged (check 12).
- `test_retrograde.py`: check 12, the turning words only where read;
  planted, the table emptied, Nereid named. 23 of 23.
- Pre-test: py_compile of the three; the live-dispatch smoke test
  (`plot_idealized_orbits` centred on Neptune, six moons, then the Moon
  on Earth) printed Nereid's new lines and the others' unchanged; the
  orrery's window from a throwaway copy in the scratch folder ran until
  `timeout` stopped it (exit 124, no traceback), the copy deleted.

### 6.1 Corrected: how the website frames (Dec 6, 23:01 Chicago)

Tony's phone look at Saturn's room on the website, centred on Saturn
with Phoebe ticked (07 Dec 2026, 05:01 UTC on the page): "Phoebe does
not include the orbit plus 20% only the object." His screenshot shows
Phoebe in view and part of its orbit past the box's edge. That is the
website's rule, read in the page (`interactive.html` at website
69db95ab: the Solar System room's `frameOnPosition: true` and
`frameMargin: 1.2`, and `sunGroupRadius`): a ticked body is framed by
where it is now, plus 20 percent, and part of a stretched orbit may run
past the edge until the visitor zooms out (Tony, 2026-10-02, option B
"but with a buffer of 20%"). Go To is the exception: it fits the body's
whole orbit at the same 20 percent (Tony, 2026-10-24, L-479, "Let's try
B1"). The interactive-exhibit skill says the same: "The room frames on
where each body is now, with a buffer of 20 percent, and Go To fits the
body's whole orbit."

So section 6's paragraph THE OPENING VIEW was wrong for the website: it
carried the orrery's rule (an orbit by its far end,
orrery-coding-conventions, The Opening View, Tony's rulings of
2026-10-18 and 10-19) into Part 4. Tony's first answer, "farthest object
plus the normal buffer, i believe 20%. This may cut part of the orbit",
was the website's rule exactly, and "this is not a new rule" pointed at
it. The two instruments frame differently by his own rulings: the
orrery by an orbit's far end, the website by where a body is now (kept
for ticking on 2026-10-24, when Go To took the whole orbit). For Part 4,
no new ruling: a ticked Nereid frames the view at its distance that day
times 1.2 (it was 0.0275 AU out on Dec 7, so about 0.033 AU), and part
of its orbit, whose far end is 0.064 AU, runs past the edge; Go To on
Nereid shows the whole orbit. Not seen on the page for Neptune, which
serves nothing yet. Which four ticked bodies the screenshot's "4 ticked
bodies are outside this view" counts was not read. The ledger's L-558
note and Where We Are carried the same error and are corrected.

### 6.2 One rule, asked for Part 4 (Dec 6, night)

Tony, after 6.1: "i don't always remember our rules. the simpler
approach would be one rule, including the orbit. can we add this to part
4?" Answered: yes. Part 4 is a website build, so it is the website
session's, from the brief the coordinating session writes; this record
and L-558's note carry the ask to it.

What one rule means, read in the page (`interactive.html` at website
69db95ab) and not built: a ticked body is framed by its whole drawn
orbit, by its far end, plus 20 percent, as the orrery frames
(orrery-coding-conventions, The Opening View) and as Go To already does
on the website (L-479). The Solar System room's `frameOnPosition`, read
in four places (`sunGroupRadius`, `sunGroupMargin`, line 6305 and the
opening frame), is what goes; the interactive-exhibit skill's sentence
"The room frames on where each body is now ..." changes with it, and
L-479's Go To no longer differs from a tick. Shells keep their own
measure.

Its reach, measured from the website's `data/solar-system/coverage_index.json`
(osculating a and e, closed orbits): Phoebe's orbit reaches 0.1011 AU
from Saturn, so Phoebe ticked would frame about 0.121 AU. Around the Sun
the farthest closed orbits served reach Sedna 1,000 AU, 2017 OF201
1,574 AU, Leleakuhonua 2,522 AU (and comets farther, whose drawing was
not read): ticking Sedna in the Solar System room would frame about
1,200 AU, the planets a dot until the visitor zooms in. Put to him:
whether the one rule holds in every room, the Solar System room
included.
**RULED: "A"**: the one rule holds in every room, the Solar System room
included. It replaces Tony's position rule of 2026-10-02 for every room
that framed by it, and Go To (L-479) becomes the same as a tick. For
Part 4's brief: the website session builds it (the page's
`frameOnPosition` and the four places that read it) and amends the
interactive-exhibit skill's sentence by this ruling; the walks and the
smoke tests that hold the old frame are found and changed with it.
