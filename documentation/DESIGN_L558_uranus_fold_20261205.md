<!-- Doc-Kind: hand | Design record of Uranus's fold (L-558, the folds after Mars), Dec 5 2026: the measured slip, solutions, planes and once-around periods of the seven moons (Part 1), every ruling of the talk (Part 2) with what was read for it, Saturn's and Uranus's own positions read (L-564), and what Parts 3 to 5 build. A Claude Code design/build session; no repository code changed. For the coordinating session's review before Part 3. -->
# Design record: Uranus's fold (L-558), December 5, 2026

Built on orrery 72cc98fce5a4ce8e464442939283cdc927d86381 at
https://github.com/tonylquintanilla/palomas_orrery (branch main), read
at the session's start (folder equal to GitHub; the only edit waiting
was Tony's run record copy,
`documentation/WHERE_WE_ARE_12-5-26_1443_run_record.md`), and website
68aa8f6b3260f3b8f1b376db438d223aa4f7ec45 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main). At the start the website folder was at a3597be0, one commit
behind GitHub (the Dec 5 night's data commit, 141 data files, no code);
Tony pulled it during the talk. During the talk Tony committed and
pushed his run record as orrery 364dda5a5ba5168033e86ca746d3e96f0bbddefb
(the run record only), read live at the record's writing, both folders
equal to GitHub and clean.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: CLAUDE CODE DESIGN/BUILD SESSION (Claude Opus 5.5), held by
`documentation/COORD_L558_uranus_fold_brief_20261204.md`, Parts 1 and
2. The skills read are the repository's copies, in the parts this talk
needed: horizons-orbital-mechanics 1.23 (its header, A Period Depends
on Its Centre, A Moon's Period Is the Time Once Around, Query
Mechanics), gallery-cache-builder 1.26 (its header, The Page's Own Miss
and Several Orbits a Day, Every Question Is Asked of JPL Fresh),
provenance-discipline 2.43 (A Computed Position Prints What Its Errors
Earn, with Finding a body's evidence; An Accuracy Stated in Words),
ledger-and-session-records 1.25 (Anchor Requirement, Where a File Goes,
Tony's Local Folders). Each is read in full before the build part it
governs.

Read for the talk, besides the brief whole: CLAUDE.md,
PROJECT_INSTRUCTIONS.md (v4.1), `documentation/WHERE_WE_ARE.md`;
L-577 and L-574 whole; L-558's notes of Dec 4 and 5 and its Gap; L-564
whole; the Gaps of L-570, L-567, L-557 and L-536;
`documentation/HANDOFF_coord_20261204_saturn_website_half_close.md`;
`documentation/REVIEW_L558_saturn_design_record_20261203.md`;
`documentation/DESIGN_L558_saturn_fold_20261203.md` (the model of this
record); the worksheets of Saturn's slip, of L-574 and of the
once-around trip spread. NOT read whole: Saturn's brief
(`COORD_L558_saturn_fold_brief_20261203.md`), searched only for its
lines on L-564; its record and review carry its rulings, and Tony was
told.

Times are Chicago. Tony's words are quoted as typed.

## 1. The measure (Part 1)

THE INSTRUMENT. Three scripts outside both repositories, now filed
with their output in `documentation/worksheets/` (line endings made LF,
each parsed again; otherwise byte for byte as run):
- `measure_L558_uranus_moons_slip_20261205.py`, a copy of Saturn's
  `measure_L558_saturn_moons_slip_20261203.py` with the moons and
  centre as arguments. It imports the website's
  `tools/gallery_cache_builder.py` and runs its own functions
  (`fetch_elements`, `build_osculating_block`, `measure_trust`,
  `add_miss_and_series`; method `page_place_vs_jpl_v1`). The builder
  has no Uranus centre, so the script adds '@799', '799' and 'Uranus'
  -> 'uranus' to `CENTER_SLUG_MAP` in memory only. Run as
  `python -I measure_L558_uranus_moons_slip_20261205.py <website folder>
  2461379.5 <out.json> titan:Titan:606:saturn:@699
  miranda:Miranda:705:uranus:@799 ariel:Ariel:701:uranus:@799
  umbriel:Umbriel:702:uranus:@799 titania:Titania:703:uranus:@799
  oberon:Oberon:704:uranus:@799 portia:Portia:712:uranus:@799
  mab:Mab:726:uranus:@799`. Output `..._20261205.json`; the first
  Titan-only run, `..._titan_control_20261205.json`.
- `measure_L558_moon_solutions_survey_20261205.py`, the orrery's own
  `solution_watch.question_url`, `live_ask` and `solution_named`, one
  day, each moon by name:id:centre. Output `..._20261205.json`.
- `measure_L558_uranus_planes_once_around_20261205.py`, the orrery's
  own `once_around.ask_positions` and `measure` (80 fitted periods,
  8 positions a period, ending JD 2461379.5), and `orbital_period`'s
  Report test. Output `..._20261205.json`.

One orbit moment for all: JD 2461379.5 (Dec 5, 00:00 UTC), the moment
of the served index. Nothing in either repository was written in Part
1; both folders' status was read again after the runs.

THE CONTROL. Titan first: 23.556734 km, 0.000176489 degrees, distance
23.248 km, orbit print dbfd61f11852270e; the served index's Titan
`miss` holds the same values. So the instrument measures what the
night measures.

### 1.1 The slip

Degrees are of the moon's own orbit seen from Uranus; the last figure
in each cell is the miss in distance from Uranus's centre, km.

| Moon | a, km | One day on | Two days on | Over 2.4? | Spacing | Worst at spacing |
|---|---|---|---|---|---|---|
| Portia | 66,159 | 1,495 km, 1.29 deg; 2 | 2,986 km, 2.58 deg; 9 | yes | 12 h, 7 orbits | 0.31 deg, 376 km; distance 120 |
| Mab | 97,778 | 510 km, 0.300 deg; 2 | 1,034 km, 0.607 deg; 20 | no | -- | -- |
| Miranda | 129,879 | 326 km, 0.142 deg; 49 | 492 km, 0.216 deg; 50 | no | -- | -- |
| Ariel | 190,942 | 88 km, 0.0241 deg; 36 | 146 km, 0.0421 deg; 42 | no | -- | -- |
| Umbriel | 266,003 | 22 km, 0.00403 deg; 11 | 123 km, 0.0234 deg; 59 | no | -- | -- |
| Titania | 436,402 | 29 km, 0.00150 deg; 27 | 148 km, 0.0154 deg; 90 | no | -- | -- |
| Oberon | 583,490 | 43 km, 0.000457 deg; 43 | 166 km, 0.00699 deg; 150 | no | -- | -- |

Portia alone is over 2.4 degrees; at 12-hour spacing its worst is 0.31
degrees, far from the one-hour ceiling.

### 1.2 The solutions

Horizons' answer ("Target body name ... {source: ...}") and the file
JPL's satellite page lists (https://ssd.jpl.nasa.gov/sats/ephem/, main
table) with its span (files.html), asked Dec 5.

| Moon | Horizons names | JPL's page lists | Span | Past its span? |
|---|---|---|---|---|
| Miranda, Ariel, Umbriel, Titania, Oberon | ura184_merged | URA182, ref 45 (Jacobson and Park 2025, AJ) | 1550-01-10 to 2650-01-03 | no |
| Portia, Mab | ura184_merged | URA184, ref 10 (Brozovic 2025, "Update of the Uranian rocks orbits with JWST data", personal communication) | 1900-01-01 to 2100-01-24 | no |
| Uranus itself | ura184_merged | -- | -- | -- |
| Moon | DE441 | (planetary ephemeris) | -13200-08-15 to 17191-03-15 | no |
| Phobos, Deimos | mar099 | MAR099, ref 7 | 1600-01-01 to 2600-01-02 | no |
| Metis, Adrastea, Amalthea, Thebe, Io, Europa, Ganymede, Callisto | jup365_merged | JUP365, ref 29 | 1600-01-10 to 2200-01-10 | no |
| Pan, Prometheus, Pandora | sat415_merged_DE437 | SAT415, ref 17 | 1990-06-14 to 2018-01-18 | YES |
| Mimas, Enceladus, Tethys, Dione, Rhea, Titan, Hyperion, Iapetus, Phoebe | sat441l | SAT441, ref 36 | 1749-12-30 to 2250-01-06 | no |
| Charon | plu060_merged | PLU060, ref 6 | 1800-01-02 to 2199-12-30 | no |

The survey L-577 asked for is done: of the 24 moons the website serves
(the brief's 23, and Charon), only Pan, Prometheus and Pandora are
answered past their solution's span.

### 1.3 The planes

JPL's table, read again Dec 5 (https://ssd.jpl.nasa.gov/sats/elem/sep.html):
"Satellites of Uranus mean equatorial orbital elements, Epoch
2000-01-01.5 TDB, Ephemeris URA182": i Miranda 4.4, Ariel 0.0, Umbriel
0.1, Titania 0.1, Oberon 0.1; no pole printed. "mean orbital elements
referred to the local Laplace planes, Epoch 2025-01-01.0 TDB, Ephemeris
URA184": Portia i 2.7, Mab 1.8, each R.A. 77.3, Dec. 15.2, Tilt 180.0.

Each moon's orbit axis from JPL's positions (the once-around
positions), its angle from each candidate pole, degrees:

| Moon | JPL i | Uranus's own pole (257.311, -15.175), other end | Stored pole (257.43, -15.10), other end | Stored pole, stored end | Table pole 77.3, +15.2 |
|---|---|---|---|---|---|
| Miranda | 4.4 | 4.42 | 4.53 | 175.47 | 4.42 |
| Ariel | 0.0 | 0.02 | 0.13 | 179.87 | 0.04 |
| Umbriel | 0.1 | 0.08 | 0.10 | 179.90 | 0.09 |
| Titania | 0.1 | 0.04 | 0.12 | 179.88 | 0.07 |
| Oberon | 0.1 | 0.19 | 0.11 | 179.89 | 0.22 |
| Portia | 2.7 | 2.65 | 2.52 | 177.48 | 2.67 |
| Mab | 1.8 | 1.82 | 1.93 | 178.07 | 1.80 |

Ruled since (item 4 below): the five large moons' plane is Jacobson
and Park's pole, 77.311258, +15.171977, 0.003 degrees from the third
column's; Portia and Mab keep the table's pole (the last column). The
0.003-degree shift changes no tilt by more than 0.003 degrees: worked
out from the gap between the poles, not measured again (Part 3's
check measures it).

### 1.4 Once around

`once_around.measure`, 80 fitted periods ending JD 2461379.5, 8
positions a period (641), in the plane to be stored.

| Moon | Measured, days | Halves | Trips | Span | Prints (3 figures) | Earned by its halves | Typed today |
|---|---|---|---|---|---|---|---|
| Portia | 0.5131911 | 0.5131909, 0.5131907 | 80 | 2026-10-24 to 12-05 | 0.513 | 0.513191 | 0.513196 |
| Mab | 0.9229513 | 0.9229530, 0.9229527 | 80 | 2026-09-22 to 12-05 | 0.923 | 0.92295 | 0.923293 |
| Miranda | 1.4134661 | 1.4134661, 1.4134659 | 80 | 2026-08-13 to 12-05 | 1.41 | 1.413466 | 1.41 |
| Ariel | 2.5203821 | 2.5203821, 2.5203822 | 80 | 2026-05-17 to 12-05 | 2.52 | 2.5203821 | 2.52 |
| Umbriel | 4.1441735 | 4.1441680, 4.1441734 | 80 | 2026-01-07 to 12-05 | 4.14 | 4.14417 | 4.14 |
| Titania | 8.7058668 | 8.7058652, 8.7058644 | 80 | 2025-01-07 to 12-05 | 8.71 | 8.70587 | 8.71 |
| Oberon | 13.4632367 | 13.4632404, 13.4632430 | 80 | 2023-12-23 to 2026-12-05 | 13.5 | 13.46324 | 13.46 |

Axis stray (how far any single orbit's axis leans from the mean):
Portia 0.61 degrees, over the half degree, so for Portia the plane
decides the figure (named); Miranda 0.24, Mab 0.19, the other four
under 0.01. No measure refused.

## 2. The rulings (Part 2)

1. WHICH MOONS. **RULED (15:08, Tony's run record): "all seven"**:
   Miranda, Ariel, Umbriel, Titania, Oberon, Portia, Mab.
2. WHICH SHELLS. READ: the website serves none for Uranus (its
   `feature_configs.json` entry is empty); Saturn's `orientation` pole
   is typed there by hand. First offered A (no shell), B (the axis,
   `orientation`) and C (rings and axis). Tony (15:31): "B so we can
   check the new pole figures". READ THEN, AND SAID TO HIM AS A
   CORRECTION: on the website `orientation` alone draws nothing; it
   only tilts rings (`gallery/feature_renderers.js`); a visible axis is
   drawn for the Sun and Earth only. And the correction moves the pole
   about 0.14 degrees, which no eye sees; the measure is the fine
   check. Re-offered: A with the orrery look, C (rings, about a dozen
   radii, each source read first) or D (an axis like the Sun's: new
   words, tested, and rows for period and tilt). **RULED (15:35):
   "A"**: no new shell with the fold; Part 3's look in the orrery is
   the check on the new pole: centred on Uranus, the rings lie in the
   plane of the five large moons' orbits and the spin arrow shows
   Uranus turning backward. SAID WITH IT: a pole that does go to the
   website later travels as exported rows of its own, as the Sun's
   does (SUN_POLE_RA_J2000_DEG, SUN_POLE_DEC_J2000_DEG), never typed
   there.
3. THE ACCURACY ROWS. READ: Jacobson and Park (2025), AJ 169:65,
   https://doi.org/10.3847/1538-3881/ad99d1, the journal's page, whole.
   Table 7, "Satellite Orbit Uncertainties for the Period 2025-2075",
   R / T / N km and growth km/yr: Ariel 19 / 600 / 60 / 6.2; Umbriel
   29 / 200 / 60 / 1.7; Titania 44 / 200 / 68 / 1.5; Oberon 44 / 200 /
   69 / 1.6; Miranda 11 / 800 / 290 / 8.7; Puck 11 / 175 / 31 / 1.6.
   The table names no sigma level; the text calls its figures larger
   than the formal ones, a more realistic appraisal. DOES IT DESCRIBE
   WHAT IS SERVED: NAIF's comment files for `ura184_part-1` to `-3`
   (Sep 25, 2025) record that bodies 701 to 705 came unchanged into
   ura184 from ura183 (merged Sep 24, 2025), which took them from
   ura182 (merged Jan 27, 2025, "URA182.21 Complete fit"). So it does,
   for the five. Horizons' Ariel header (revised Sep 24, 2025) prints
   GM 83.43 +- 1.40, the paper's Table 2 83.43 +- 0.56. WORKED AS
   SAVED FOR SATURN (the radial figure tripled, the Report test, one
   place coarser by Tony's Titan reason), shown to Tony before storing:

   | Moon | R, km | Tripled | Report test | One place coarser | Box prints at a (about) | Fallback |
   |---|---|---|---|---|---|---|
   | Miranda | 11 | 33 | 100 km | 1,000 km | 0.130 million km | 0.1298 |
   | Ariel | 19 | 57 | 100 km | 1,000 km | 0.191 | 0.1909 |
   | Umbriel | 29 | 87 | 100 km | 1,000 km | 0.266 | 0.2660 |
   | Titania | 44 | 132 | 100 km | 1,000 km | 0.436 | 0.4363 |
   | Oberon | 44 | 132 | 100 km | 1,000 km | 0.584 | 0.5835 |

   PORTIA AND MAB: Tony asked (15:44) what Brozovic's communication
   says. Said to him: nobody outside JPL can read a personal
   communication; JPL's list gives its title only. NAIF's notes head
   the "rocks" part "Voyager imaging data" (JWST in the title), span
   1900 to 2100, and state no uncertainty anywhere (searched:
   uncertainty, accuracy, sigma, error; the one figure is an
   interpolation error, how closely the file follows JPL's
   integration). So no source covers them. **RULED (15:48): "A"**:
   five rows at 1,000 km, each printing three figures; Portia and Mab
   on the four-figure fallback with its sentence. [CHANGED after the
   review, 17:30: the five rows at 100 km; section 4, point 1.]
4. THE POLE. READ: the IAU report (Archinal et al. 2018), Table 1, from
   USGS's free reprint
   (https://www.usgs.gov/media/files/report-iau-working-group; the
   PDF's text pulled with Python's zlib): Uranus alpha0 = 257.311,
   delta0 = -15.175, W = 203.81 - 501.1600928d. Its moons' poles: Ariel,
   Umbriel, Titania, Oberon 257.43, -15.10; Miranda 257.43, -15.08;
   Portia and the small moons 257.31, -15.18. So the stored 257.43,
   -15.10 is the four moons' figure, not Uranus's (the finding of Sep
   22, confirmed). NAIF's `pck00011.tpc`: BODY799_POLE_RA 257.311,
   BODY799_POLE_DEC -15.175, "unchanged in the 2015 IAU report".
   Jacobson and Park (2025), their pole equation (read from the
   equation's image): alpha = 77.311258 +- 0.000091, delta = 15.171977
   +- 0.000511 at J2000, formal one sigma, correlation -0.5293: the end
   opposite IAU north, 0.003 degrees from the IAU figures turned over.
   NAIF's ura184 kernels carry ZACPL7 77.31186370800411 and ZDEPL7
   15.17140155748226; read here as Uranus's pole as the moon files use
   it, the labels unexplained by the file. **RULED (15:57): "A"**:
   `planet_poles['Uranus']` becomes 257.311, -15.175, its end
   unchanged, its source line the IAU report and NAIF's file; the five
   large moons' plane is Jacobson and Park's pole, cited, NOT called
   inferred (this replaces the brief's comment that "says its end is
   inferred"). The comment, in substance: Uranus's pole as JPL's paper
   on URA182 gives it, at J2000, 77.311258 and +15.171977 degrees;
   URA182 is the solution JPL's table takes the five moons' elements
   from, and NAIF's notes show Horizons serves them from it unchanged;
   the end opposite the IAU's north (257.311, -15.175); measured, each
   moon's tilt from it reproduces the table's within 0.1 degrees.
   Portia and Mab keep the table's pole, 77.3, +15.2, as ruled Dec 4.
5. MOONS ON A PREDICTION. No ruling needed: Part 1 found none among the
   seven, and among the 24 served only Pan, Prometheus and Pandora,
   already ruled. Said to Tony (15:57), not objected to. The class
   rule waits for a new case.
6. THE FOLD'S TIER-1 LINE. **RULED (16:00): "A and check if we should
   also remove the analytical orbits from the orrery. This is legacy
   code."** The hover lines "Uranus analytical orbits not shown due to
   / extreme axial tilt (97.77 deg) complexity." go
   (`idealized_orbits.py`, lines 1675 and 1676 at 364dda5a, with the
   comment at line 1664), with a REMOVED note like Saturn's (lines 1559
   to 1563). THE CHECK, READ: every live moon goes to an osculating-only
   branch of `plot_idealized_orbits`' moon loop (line 5012): the Moon;
   Phobos and Deimos; Jupiter's, Saturn's, Uranus's (line 5127) and
   Neptune's; the Pluto barycentre's, Pluto's, Orcus's, Vanth's,
   Xiangliu's, Patroclus's; the far moons (`TNO_MOONS`, Dysnomia
   included). Every satellite in `celestial_objects.py` matches a
   branch (the one name that does not, "Eris/Dysnomia", is a
   commented-out line). So no moon draws an analytical orbit today.
   [WRONG, found by the review: three moons draw typed orbits by
   design, and three functions fall back to typed elements; section 4,
   point 2.]
   What remains of the analytical moon path: `plot_satellite_orbit`
   (line 3481) and `calculate_mars/jupiter/saturn_satellite_elements`
   (3623, 3673, 3744), reached only by the loop's last `else` (line
   5306), which no live moon reaches, and from debug code nothing
   calls; and Jupiter's osculating function (near line 1313), which
   falls back to "hardcoded analytical elements" from
   `planetary_params` when the cache lacks a moon. Uranus's share: two
   test functions nothing calls, `test_uranus_equatorial_transformations`
   (line 694; line 736 reads `planet_poles['Uranus']`, the row this
   fold corrects) and `test_uranus_rotation_combinations` (line 806).
   **RULED (16:08): "Approved as recommended"**: Part 3 removes the two
   Uranus test functions; the rest is recorded on L-509 (obsolete code)
   as one class, not chased (below).
7. URANUS'S OWN POSITION (L-564). Tony asked (16:24) "Should we do both
   Saturn and Uranus?" and (16:28) "Why did we not do this with Jupiter
   and Saturn". Said to him, read from the ledger: Jupiter was read on
   Dec 2 and its row note never built (L-564, "OWED, a small orrery
   build when Tony names it"); Saturn's brief passed the item on unread,
   its record and review named it owed "before the website half", and
   it went to the ledger's list, never to him as a decision. **RULED
   (16:35): "Yes"** to "Read Saturn and Uranus now, and put all three
   row notes (Jupiter, Saturn, Uranus) into Part 3", each a note on the
   existing row (the Dec 2 session's lean, Tony's to rule then, now
   ruled). Read the same evening; the findings:
   `documentation/FINDING_L564_saturn_itself_sat441l_20261205.md` and
   `documentation/FINDING_L564_uranus_itself_ura184_20261205.md`, the
   script and output
   `documentation/worksheets/measure_L564_planet_from_barycenter_20261205.py`
   (run as `python -I ... uranus <out.json>`, and `... saturn <out.json>
   measure_L564_planet_from_barycenter_saturn_gm_20261205.json`).
   In short: both rows stand, and nothing printed changes.
   - SATURN: the barycenter inside `sat441l` is Horizons' DE441
     barycenter to 0.000 km; JPL's DE440 description says Saturn's
     orbit improved on DE430 (Cassini range and VLBA); the centre's
     offset (about 275 km, Titan's pull) is worked out from Jacobson
     (2022) Table 4 and reproduces Horizons to 0.01 m; a few meters at
     worst. DE430_JUPITER_SATURN_POSITION_PLACE_KM (100 km) stands.
   - URANUS: the barycenter inside `ura184_merged` is DE442's, 1,232
     km from Horizons' own (DE441) today; Jacobson and Park built DE442
     and give its Uranus's formal uncertainty in their Figure 4, to be
     tripled. Read by eye, at three sigma, about 4,100 km: 10,000 km by
     the Report test, the row's own place. The centre's offset (about
     35 km) reproduces Horizons to 1.5 and 3.1 m; about a kilometre at
     worst. DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM stands.

## 3. What is built (Parts 3 to 5)

PART 3, THE ORRERY. As the brief's Part 3, with the rulings above:
- The seven keyed (`celestial_objects.py`, lines 1647 to 1680 at
  364dda5a), nearest first, each with NASA's sentence and link read on
  its page, its once-around period by `once_around.py` around Uranus's
  centre in its stored plane (the typed `mission_info` period removed).
- The planes: `REFERENCE_PLANES` and `TABLE_TILT_DEG` in
  `once_around.py` gain the seven, the five large moons in Jacobson and
  Park's pole with the comment of item 4, Portia and Mab in the table's
  pole; `test_retrograde.py` checks 3 (Ariel leaves NO_PLANE, line 95)
  and 5 (URANUS_EQUATORIAL, URANUS_LAPLACE, URANUS_LAPLACE_POLE, lines
  112 to 115) change with them; the two comments in `retrograde.py`
  (line 108's quote shown whole, "from the plane the moon's orbit
  turns around"; line 32 credits Tony's ruling of Dec 4, 21:47).
- The five accuracy rows of item 3 in `constants_new.py`, after
  Saturn's SAT441 group, in a group of their own with its header
  (URA182_<MOON>_POSITION_PLACE_KM, 100 km each (section 4, point 1), Table 7's radial
  figure for each, the construction on each row); Portia and Mab on the
  fallback. The solution watch extended to the seven (`ura184_merged`).
- `planet_poles['Uranus']` corrected to 257.311, -15.175 with a true
  source line; the typed copies in prose corrected with it
  (`idealized_orbits.py` line 1603; `uranus_visualization_shells.py`
  lines 694 and 814); every reader of the row mapped first. The dead
  reader at line 736 leaves with its function (item 6).
- The removals of item 6: the hover's two lines with a REMOVED note;
  the two Uranus test functions.
- The three row notes of item 7 on the DE430 rows, and the rows'
  header in `constants_new.py` (line 5648, "Still to be read") drops
  Jupiter, Saturn and Uranus, leaving Mars, Neptune and Pluto from the
  Sun.
- The three named checks (the rule decides each of the seven not
  retrograde; each moon's angle from its plane agrees with JPL's
  table; Uranus's rings and spin arrow stand where they did, moved
  only by the tenth of a degree), the scanner, `orrery_maintenance_run.py`
  whole, and the report, naming each data file the run rewrote and
  what changed in it. STOP. Tony looks at the seven in the orrery,
  centred on Uranus, with its rings, its spin arrow and one moon's
  "Not retrograde" hover (item 2's check: rings in the five moons'
  plane, the arrow showing Uranus turning backward), marks the look in
  his run record, then commits and pushes.
PART 4, THE WEBSITE, after a night carries the export: the mirror; the
builder's `CENTER_SLUG_MAP` gains '@799', '799' and 'Uranus' ->
'uranus' (today `resolve_center_slug` raises "Unmapped center_body");
the fold in the drawer under Uranus; the boxes; several orbits a day
for Portia (Part 1's 12-hour spacing, the night picking it). The served
cache is rebuilt against JPL BEFORE the push. STOP.
PART 5: Tony's look on his phone (the first planet whose moons' orbits
stand nearly on edge to the planets' plane: what a Uranus-centred view
opens on is his to judge); then the coordinating close.

## For the coordinating session's review and the ledger

- L-509 (obsolete code), ONE CLASS, not chased: the analytical moon
  path in `idealized_orbits.py` (`plot_satellite_orbit` and the three
  `calculate_*_satellite_elements`, the loop's last `else`), Jupiter's
  fallback to typed analytical elements, and the test and debug
  functions nothing calls: `test_mars_rotations` (582),
  `debug_satellite_systems` (1148) with the four helpers only it calls
  (`debug_planet_transformation`, `debug_mars_moons`,
  `compare_transformation_methods`, `test_mars_negative_tilt`),
  `test_triton_rotations` (6345), `test_pluto_moon_rotations` (6498),
  `very_fine_pluto_rotations` (6746), `pluto_system_final_transform`
  (6891), `calculate_phoebe_correction_from_normals` (7015); line
  numbers at 364dda5a. Removing them touches Mars, Jupiter, Saturn,
  Neptune and Pluto, outside this slice.
- L-564: Saturn and Uranus read (the two findings); Mars, Neptune and
  Pluto from the Sun remain. Jupiter's owed note rides Part 3.
- A CLASS, from Uranus's reading: a planet's barycenter asked of
  Horizons alone comes from DE441, while a moon file may carry another
  planetary solution's (Uranus: DE442, 1,232 km apart today). Anything
  drawing Uranus's barycenter (7) beside Uranus (799) or its moons
  would show the gap as a jump; none was looked for. Neptune's
  `nep098_merged` not asked.
- The website's builder has no Uranus centre (Part 4 adds it).
- Charon is the 24th moon the website serves; the export lists 23
  satellites, so counts of "moons served" differ by one depending on
  where they are read.
- Horizons' Ariel header prints "Inclination 179.69 (mean elements
  referred to equatorial plane & IAU pole)": from IAU north the large
  moons' orbits read near 180 degrees. Nothing in the orrery prints
  it; a visitor's word "retrograde" comes only from the rule.
- The kernels' ZACPL7 and ZDEPL7 (item 4), read as Uranus's pole; the
  file does not say.
- L-577 (moons on a prediction): the survey is done (section 1.2).

## Said to Tony and corrected

- Decision 2: B was first offered as the axis a visitor would see; on
  reading `feature_renderers.js`, `orientation` draws nothing alone.
  Corrected before the ruling (item 2).
- Decision 7's talk: the record of Jupiter's reading was said as "the
  10,000 km figure stands" for Jupiter and Saturn. Their shared row is
  DE430_JUPITER_SATURN_POSITION_PLACE_KM, 100 km; 10,000 km is Uranus,
  Neptune and Pluto's. The point stood (the moon file's share is
  meters), the figure did not. Corrected to Tony in the report that
  carried this record (Dec 5, evening).
- Added after the review (its question 6); each to be said to Tony
  with the review's answer:
  - Part 1's report: "which end of the axis is used is inferred from
    this measure; JPL doesn't state it". Item 4 found JPL's paper
    states it.
  - Part 1's report: "JPL doesn't say what the 'merged' file holds for
    the five large moons". NAIF's notes do (item 3).
  - Part 1's report: "Uranus's own pole fits four of the five better
    than the figures stored today". True of which angle is smaller; by
    nearness to JPL's table, two of five.
  - Item 6, at 16:03: "No moon in the orrery draws an analytical orbit
    today". Wrong (section 4, point 2).

## 4. After the coordinating review (Dec 5, evening)

The review: `documentation/REVIEW_L558_uranus_design_record_20261205.md`
(Claude Fable 5.2). Its points 1 to 7 stand as written there; this
section adds only what this session read or ran for them.
- POINT 1, THE FIVE ROWS' EXTRA PLACE (Tony's word, owed). The review
  is right: the extra place was carried over from Saturn's rows, whose
  reason is a fact about Saturn's paper (its Figure 14, an independent
  ephemeris differing by several times its table). READ FOR IT, in
  Jacobson and Park (2025), whole (the scratch text of the journal's
  page), searched for "differ", "compar", "independent", "accuracy",
  "optimistic", "realistic": no comparison of the satellite orbits with
  an independent ephemeris. The comparisons it does show are the pole
  (its Figure 3, against Ura111 and French et al. 2024) and the rings'
  radii (its Table 10). Table 7's own words, Section 3.4: "the expected
  uncertainties in the orbital positions in the R, T, and out-of-plane
  (N) directions for the 2025-2075 time frame. The column labeled ( )
  contains the growth rate of the T uncertainty due to the uncertainty
  in the orbital period ... These uncertainties are larger than the
  formal ones quoted by R. A. Jacobson (2014) and represent a more
  accurate appraisal of the orbit uncertainty." So R is one figure for
  the whole 2025 to 2075 span, the growth column is the downtrack's,
  and the authors' own scaling is already inside the figures (no
  further step 4). No sigma is named. The review's lean, rows at 100
  km, is the one this search supports.
- POINT 2, CONFIRMED: `idealized_orbits.py` line 2225,
  `ANALYTICAL_ONLY_SATELLITES = ['MK2', 'Xiangliu', 'Vanth']`, "Force
  analytical path - skip cache even if present", orbit_type
  "Analytical"; and the fallbacks at lines 1313 (Jupiter's moons) and
  2035 (the Pluto barycentre's). Item 6's "no moon draws an analytical
  orbit today" was wrong; the ruling of 16:08 (remove the two Uranus
  test functions, record the rest) is not changed by it. Seen in
  passing, not chased: line 1820, "Neptune analytical orbits not shown
  due to", the same kind of hover line as the one this fold removes.
- POINT 7, DONE: the first leg is now a filed measure,
  `documentation/worksheets/measure_L564_barycenter_first_leg_20261205.py`
  and `..._20261205.json`, run Dec 5 as `... <out.json> 799:7 699:6
  599:5`. Uranus: the barycenter `ura184_merged` carries is 1,232.256
  km (Dec 5) and 1,232.533 km (Dec 6) from Horizons' own (DE441), the
  vector as the finding prints it. Saturn (`sat441l`) and Jupiter
  (`jup365_merged`): 0.000 km on both dates.
- POINTS 3 TO 6 are Part 3's, as the review words them.
- THE PAPER FILED (Tony, Dec 5: "can you put this in papers/"):
  `papers/Jacobson_Park_2025_AJ_169_65.pdf`, the journal's PDF as
  downloaded Dec 5 (1,014,477 bytes), Creative Commons Attribution 4.0
  by the journal's page. `papers/` is git-ignored: local only, as
  Jacobson (2022) is.
- UNSOURCED TEXT IN THIS SLICE (Tony, Dec 5: "are we removing
  unsourced text pertinent to this slice?"), mapped from the audit of
  Dec 5 and the code at 364dda5a:
  - ALREADY IN PART 3: the orbit hover's two lines (the slice's one
    Tier-1, `idealized_orbits.py` 1675 and 1676) and the comment at
    1664; the seven typed periods in `celestial_objects.py`
    `mission_info` (lines 1649 to 1679), replaced by the measured
    once-around period; the typed pole in prose
    (`idealized_orbits.py` 1603, `uranus_visualization_shells.py` 694
    and 814); the word "inferred" wherever it stands (review point 3).
  - THE DOCSTRING AT 1603 also types "extreme axial tilt (97.77 deg)"
    with no source; Part 3 rewrites the sentence with no typed figure,
    not only the pole's.
  - NOT IN THE PLAN, FOUND NOW: the seven moons' tooltip cards in
    `info_dictionary.py` (lines 899 to 913) carry four wrong Horizons
    numbers: Titania "701", Oberon "702", Umbriel "703", Ariel "704";
    Horizons' answers of Dec 5 name Ariel (701), Umbriel (702), Titania
    (703), Oberon (704). Their sentences (no figures; Portia's
    "associated with outer ring Nu", Mab's "associated with outer ring
    Mu") are unsourced. The cards as a whole move to the website's
    words in their own orrery build (Tony, Dec 2, 13:49 and 13:54; the
    ledger's L-558 note of that date). The four numbers are simple
    errors a check found (A Simple Error a Check Finds Is Fixed and
    Reported): put to Tony whether Part 3 fixes them. **RULED (17:30):
    "I assume you mean the i button. Advice if you mean something
    else."** Said to him: the same card text shows in two places, the
    i button of a saved picture (`save_utils.py`, always on) and the
    hover over each moon's checkbox in the orrery's window
    (`palomas_orrery.py` lines 9273 and 9283); one fix corrects both.
    Part 3 fixes the four numbers and nothing else on the cards.
- POINT 1 RULED (17:30): "as recommended": the five rows at 100 km
  (URA182_<MOON>_POSITION_PLACE_KM), each saying Table 7 names no
  sigma, is read as one sigma and tripled, and takes no extra place
  (no comparison like Saturn's Figure 14 in the paper); R is the
  figure for the 2025 to 2075 span, and the growth column is the
  downtrack's. Each box prints four figures, sourced. This replaces
  item 3's 1,000 km.
  - OUTSIDE THIS SLICE, seen, not chased: `idealized_orbits.py` line
    1820, Neptune's moons' hover, "Neptune analytical orbits not shown
    due to", the same kind of line; `uranus_visualization_shells.py`
    line 930 (the Eta ring), a shell, not in this fold.

## 5. Part 3 as built (Dec 5, evening; Tony: "Proceed with part 3")

Built in Tony's folder on 364dda5a, uncommitted; Tony looks, then
commits and pushes. WHERE_WE_ARE and the ledger are not touched (the
coordinating session closes, as for Saturn).

WHAT CHANGED, by file:
- `celestial_objects.py`: the seven keyed, nearest Uranus first
  (Portia, Mab, Miranda, Ariel, Umbriel, Titania, Oberon), each with
  `key`, `horizons_name` (JPL's Lookup, read live: each one natural
  satellite; "Titania" also answers the asteroid 593 Titania) and
  NASA's sentence in place of the typed period. THE PICK, this
  session's, for Tony's look: the first sentence of each page's
  "Overview"; Ariel's opens on all the larger moons together, so its
  first sentence about Ariel alone. Each re-read word for word on its
  page; the pages print no date, so each source line gives the page
  metadata's "dateModified".
- `once_around.py`: REFERENCE_PLANES and TABLE_TILT_DEG gain the seven
  (item 4's comment, the paper's title and authors as printed, the
  kernel's figures as a second reading, the IAU pole and the 0.003
  degrees named).
- `retrograde.py`: words only. 30 moons; "inferred" gone from the pole
  paragraph, Jacobson and Park's pole cited; Tony's ruling of Dec 4,
  21:47 credited; LIMIT_DEG's source says the words its "..." cuts are
  on record only as the ledger restates them (L-574, RULED, 3).
- `test_retrograde.py`: Ariel leaves NO_PLANE; check 5 reads the
  stored planes and tilts (no typed copy of JPL's table), holds the
  five's pole within 0.01 degrees of IAU south and Portia's and Mab's
  within 1, and gains a planted fault (the five's plane turned over,
  each named). The "inferred" message is gone.
- `constants_new.py`: `planet_poles['Uranus']` 257.311, -15.175 with a
  Note naming the moons' plane and the 0.003-degree gap; the
  `planet_spin_sense` note corrected; five rows
  URA182_<MOON>_POSITION_PLACE_KM at 100 km under a group header;
  Notes on DE430_JUPITER_SATURN_POSITION_PLACE_KM (Jupiter and Saturn)
  and DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM (Uranus); the
  header's "Still to be read" now Mars, Neptune and Pluto.
- `position_accuracy.py`: the five rows imported, in
  SATELLITE_ROW_NAMES and ROW_VALUES. Portia and Mab stay on four
  figures with the unread sentence.
- `solution_watch.py`: ROW_SOLUTIONS gains the five ('ura184');
  DOCUMENTED_NO_WORSE['de430'] gains jup365, sat441l and ura184, by
  L-564's three findings. `test_solution_watch.py`: its "no source
  compares" case moves from sat441l to nep098 (Neptune, not read).
- `test_position_digits.py`: fixtures Miranda and Oberon by their rows,
  Portia on four figures, Ariel from the Sun by Uranus's row.
- `idealized_orbits.py`: the hover's two lines and the comment removed
  (REMOVED note); the docstring rewritten with no typed tilt or pole;
  the two Uranus test functions removed (235 lines, REMOVED note).
- `uranus_visualization_shells.py`: the two comments name the store,
  not the old figures. `info_dictionary.py`: the four Horizons numbers
  only.
- `documentation/worksheets/measure_L564_planet_from_barycenter_20261205.py`
  gains Jupiter (review point 6), run as `... jupiter <out.json>
  measure_L564_planet_from_barycenter_jupiter_gm_20261205.json`; output
  `..._jupiter_20261205.json`: Jupiter's centre 80.80 km from its
  barycenter on Dec 5, 164.60 on Dec 6, reproducing Horizons to 0.28 and
  0.20 m (the four large moons; GMs from JUP365's file, lines 73 to 83).

THE CHECKS, read from their output:
- The rule decides each of the seven not retrograde (verdict False,
  no sentence).
- Each moon's tilt from its stored plane, from the cache the run
  refreshed, against JPL's table: Ariel 0.02/0.0, Umbriel 0.08/0.1,
  Titania 0.04/0.1, Oberon 0.19/0.1, Miranda 4.43/4.4, Portia 2.70/2.7,
  Mab 1.80/1.8. Each within 0.1 degree (Oberon 0.09).
- The rings and the spin arrow read `planet_poles['Uranus']`: the pole
  moves 0.137 degrees (worked out; the render is Tony's look).
- test_retrograde 17 of 17; test_position_digits PASS, 38 of 38 planted
  faults, 61 hovers; test_solution_watch PASS, 6 of 6.
- The maintenance run: 41 of 42 checkers pass; Provenance scanner 0
  Tier-1, the push gate holds, no file's Tier-1 count rose. RED:
  Constants change, which reads the diff before a commit: the two
  lines of `planet_poles['Uranus']` (old and new) are a dict inside a
  dict, a shape it does not read, so it announces them; the five new
  rows it reads as added. Its Sep 23 run went red the same way when
  the table moved here (RUN_RECORD_L322_D2_20260923.md). It clears
  once the change is committed; the tool is not changed.
- Pre-test: every edited file parses, is ASCII and LF; the orrery's
  window from a throwaway copy ran until `timeout` stopped it (exit
  124, no traceback); the live moon loop of `plot_idealized_orbits`,
  centred on Uranus, drew all seven, each hover with its "Not
  retrograde" lines and without the removed line.

WHAT THE RUN REWROTE: `data/constants_export.json` (the five rows added
and the store's hash; the DE430 rows unchanged, review point 6);
`data/objects_export.json` (the seven added, 130 to 137 objects, each
with NASA's sentence and its once-around period in its stored plane;
nothing else changed); `data/osculating_cache.json` (the seven only);
`data/horizons_solutions.json` (the seven watched from Uranus);
`data/horizons_confirmations.json`; the reports the run always writes
(DATA_INVENTORY, EXACT_ROWS_PRINTED, MODULE_ATLAS, MODULE_INDEX,
PROVENANCE_AUDIT, WORKSHEET_CHECK, provenance_history,
worksheet_check_state, citation_review.jsonl).

CORRECTED IN THIS RECORD'S WORDS: item 3 says Table 7's text calls its
figures "a more realistic appraisal"; the paper's words are "a more
accurate appraisal of the orbit uncertainty" (the row's Read line
quotes them).

DONE OF "NOT VERIFIED" BELOW: NASA's sentences are read; the readers of
`planet_poles['Uranus']` were mapped before the edit (section 4).

TONY'S LOOK AND PUSH (his run record, Dec 5): pushed as 1a4c8d41
(read back: local HEAD equals origin). The rings lie in the five
moons' plane: "yes". The spin arrow shows Uranus turning backward:
"yes, clockwise". The orbit hover's "Not retrograde ... so it goes
around Uranus the usual way": "'the usual way' is unclear. do you mean
counter-clockwise which is the usual way in the solar system or
clockwise with the spin of Uranus?" Said to him: the rule's "usual
way" is the way the planet spins, and Uranus's moons go clockwise
with it, seen from the IAU north end. OPEN, his to rule, not built:
the words are L-574's, approved Dec 4 for every moon, so a change
reaches every moon's hover (L-574 (retrograde by rule)). The
sentences: "Miranda and Portia could have better choices. how are
they special?" Put to him with NASA's other sentences on each page.
**RULED: "Sentences C and B"**, read as Miranda's C and Portia's B, in
the order put: Miranda "Miranda's giant fault canyons are as much as
12 times as deep as the Grand Canyon."; Portia "It is known that
Portia has a diameter of 140 km, making it one of the largest of
Uranus' lesser satellites." Both re-read word for word on their pages
and stored in `celestial_objects.py` with their source lines (5
edits, after the push of 1a4c8d41).
His look's own orrery run refreshed `data/osculating_cache.json`
after the push (196 lines; the cache every run writes).

## Not verified by this record

- Nothing was drawn or looked at on a page or in the orrery.
- NASA's sentence for each moon is not yet read; Part 3 reads each.
- Jacobson and Park's Figure 4 is read by eye; Table 7 states no sigma.
- Whether the paper's pole moves over the span (its equation was read
  for its J2000 figures only) was not worked out.
- The 0.003-degree change of the five moons' plane is worked out, not
  measured again.
- One night's miss; the slip moves nightly.
- Every reader of `planet_poles['Uranus']` is not yet mapped: Part 3's
  first step.

Record written December 5, 2026 with Anthropic's Claude Opus 5.5, a
Claude Code design/build session.
