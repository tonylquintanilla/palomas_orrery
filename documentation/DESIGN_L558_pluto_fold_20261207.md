<!-- Doc-Kind: hand | Design record of Pluto's fold (L-558, the folds after Mars), Dec 7 2026: the measured slip, solutions, two centres, planes, poles and once-around periods of Pluto, Charon and the four small moons (Part 1), every ruling of the talk (Part 2) with what was read for it, Pluto's own position read (L-564), the old Pluto-centred code ruled out (L-509), L-150 closed, and what Parts 3 to 5 build. A Claude Code design session; no repository code changed. For the coordinating session's review before Part 3. Section 4, added the same night by the Part 3 session: the review's seven points answered, point 6 for Tony. Section 6, Dec 8: the review of Part 3 answered, Styx's period and the Pluto-centred orbits. -->
# Design record: Pluto's fold (L-558), December 7, 2026

Built on orrery 9333f856f193c264bceadaa668c2bf41b1c38859 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 768d1c9892709dba50b4bb65a32970caf80b0f6a at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), Tony's folders as read at this record's writing (20:18 Chicago).
GitHub is one night ahead of each: orrery ccccf8a1d2b8288e19c520adbbc6f2a8b16e43df
(github-actions, Dec 8 00:38 UTC, data only: `data/horizons_solutions.json`,
`data/nightly_run_record.json`, `data/spacecraft_sheets.json`; its
Solution watch "48 bodies watched ... no solution changed") and website
b20f86c87d2c3be231e3f5152009af0f83a4c67c (the night read in section 0).
Tony pulls both before Part 3. The only file waiting in his orrery
folder is the coordinator's brief,
`documentation/COORD_L558_pluto_fold_brief_20261207.md` (not
committed); this record and its worksheets are added beside it.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: CLAUDE CODE DESIGN SESSION (Claude Opus 5.5), held by
`documentation/COORD_L558_pluto_fold_brief_20261207.md` (written by the
coordinating session, Claude Fable 5.2), Parts 1 and 2. The same
session earlier closed Neptune's Part 5 and made interactive-exhibit
1.50 (its handoff, `documentation/HANDOFF_coord_20261207_neptune_part5_close.md`).
Skills read: interactive-exhibit 1.50 (the repository's copy, in full,
as its author this day) and the protocol v4.1. The skills the build
fires (orrery-coding-conventions 1.17, horizons-orbital-mechanics
1.23, provenance-discipline, gallery-cache-builder,
ledger-and-session-records, safe-file-editing, agentic-pre-test) are
read in full before the part each governs. Tony said on Dec 7 that he
reinstalled interactive-exhibit 1.50; the next session's comparison
settles it.

Read for the talk, besides the brief whole: CLAUDE.md,
PROJECT_INSTRUCTIONS.md (v4.1), `documentation/WHERE_WE_ARE.md`, the
Part 5 handoff; L-150, L-509, L-558's notes, L-564's notes naming
Pluto; Neptune's design record (the model of this one); Brozovic and
Jacobson (2024), AJ 167:256, from the PDF Tony uploaded (section 2,
rulings 10 and 11); NAIF's `plu060.cmt` and `pck00011.tpc`; the IAU
WGCCRE 2015 report (Archinal et al. 2018).

THE CONTEXT WAS COMPACTED once, during Decision 7. The rulings below
are from the session's notes, written as each was made, and the
transcript; Part 1's figures are from its output files, filed below.

Times are Chicago. Tony's words are quoted as typed.

## 0. Neptune's fold: done

- WEBSITE, b20f86c8 (the first night after 768d1c98): 61 of 61 checks
  PASS, 145 objects served, no "NOT YET ON THE WEBSITE" in its title.
- ORRERY, f1ed04e: every row clean (22 rows).
So Neptune's fold is closed by its nights; L-558 and Where We Are say
so at this fold's close (not edited by this session).

## 1. The measure (Part 1)

THE INSTRUMENT. The scripts ran outside both repositories and are
filed with their output in `documentation/worksheets/` (line endings
made LF; otherwise byte for byte as run). All were run as
`python -I -B <script> ...`.
- `measure_L558_pluto_moons_slip_20261207.py`, Neptune's slip script
  with its scratch centre line replaced by a comment: '@9' is already
  in the builder's `CENTER_SLUG_MAP` (website line 352). It imports the
  website's `tools/gallery_cache_builder.py` and runs its own functions
  (the method `page_place_vs_jpl_v1`). Output `..._20261207.json`; the
  control, `..._control_20261207.json` (JD 2461381.5) and
  `..._control_dec6_20261207.json` (JD 2461380.5).
- `measure_L558_moon_solutions_survey_20261205.py`, run unchanged with
  `Pluto:999:9 Charon:901:9 Styx:905:9 Nix:902:9 Kerberos:904:9
  Hydra:903:9 PlutoSun:999:10` (a first run with '@9' was refused by
  its centre lookup); output `measure_L558_moon_solutions_survey_pluto_20261207.json`.
- `measure_L564_barycenter_first_leg_20261206.py`, run unchanged (the
  same bytes as filed for Neptune); output
  `measure_L564_barycenter_first_leg_pluto_20261207.json`.
- `measure_L558_pluto_two_centres_20261207.py`: the builder's
  `fetch_elements_series` every 4 hours over one trip of Charon, around
  '@9' and around '@999'; output `..._20261207.json`.
- `measure_L558_pluto_planes_once_around_20261207.py`, on Neptune's
  model, with four poles (the stored row, the IAU's, JPL's PLU060
  pole, the ecliptic's) and each body's reach; output `..._20261207.json`.
- `measure_L558_pdftext_20261207.py`: text out of a PDF with Python's
  own zlib (no PDF tool on this computer), used once on Tony's copy of
  the 2024 paper; the paper's text is not filed.

THE CONTROL, FIRST. At JD 2461381.5 the script reproduced the served
index exactly: Charon orbit print 6e393876c7e95542, slip 0.5766372 km
at two days; Pluto 6aa645839ee6048c, 0.2365526 km. Re-run at JD
2461380.5, Charon's print (63a170d6cc5ac968) and slip (0.238 km)
moved with the date: the instrument is live.

### 1.1 Which solution serves them

All six (Pluto and Charon around the barycentre, the four small moons,
and Pluto from the Sun) are served from `plu060_merged`, whose span is
1800 to 2199. None is served past its span: no moon is on a
prediction (L-577).

### 1.2 The slip

km and degrees of the orbit; the distance's miss in km after the
semicolon. Every body around the barycentre ('@9').

    Body      a, km     one day                 two days                served
    Charon    17,464      0.1, 0.0004; 0.1        0.6, 0.0018; 0.2        one orbit
    Pluto      2,131      0.1, 0.0010; 0.1        0.2, 0.0018; 0.2        one orbit
    Styx      42,771     86.5, 0.0263; 84.3     325.8, 0.2545; 266.2      one orbit
    Nix       49,521     58.1, 0.0531; 36.3     299.9, 0.0681; 294.2      one orbit
    Kerberos  58,350     17.5, 0.0113; 13.3      80.7, 0.0161; 79.1       one orbit
    Hydra     65,338     10.4, 0.0029; 9.8       32.1, 0.0275; 7.0        one orbit

None is over the 2.4 deg limit at one orbit a day; none needs several
orbits a day (L-567).

### 1.3 The two centres (Tony's ruling of 16:03: the moons go around the barycentre)

Eccentricity range, semi-major axis range and the farthest point,
from the osculating elements every 4 hours over one trip of Charon
(39 samples), around the barycentre and around Pluto's centre:

    Moon       around '@9'                          around '@999'
    Styx       e 0.011-0.037, a 42,099-43,819 km     e 0.10-0.56, a 32,813-103,117 km
               farthest 45,455 km                    farthest 161,302 km
    Nix        e 0.007-0.023, a 49,056-49,751        e 0.12-0.52, a 37,051-104,007
               farthest 50,896                       farthest 158,133
    Kerberos   e 0.003-0.016, a 57,915-58,528        e 0.14-0.64, a 43,951-167,251
               farthest 59,437                       farthest 274,583
    Hydra      e 0.000-0.009, a 64,937-65,350        e 0.16-0.66, a 48,346-198,499
               farthest 65,745                       farthest 329,930
    Charon     e 0.0002, a 17,464                    e 0.0002, a 19,596

Around Pluto's centre the drawn orbits change shape hour by hour and
reach up to five times too far: Pluto's own 6.4-day circling of the
barycentre is read as the moon's motion. This is the distortion of
Tony's ruling of Nov 6 (L-150).

### 1.4 The barycenter (L-564, the first leg)

Pluto from the Sun, Dec 6 and 7: `plu060_merged`'s barycentre minus
the DE441 barycentre Horizons gives alone is 0.000 km. NAIF's
`plu060.cmt` names DE440 as the planetary ephemeris the file carries.

### 1.5 The planes and the poles

    Pole                                   RA        Dec
    stored (constants_new.py 1192)         132.99    -6.16     no source line
    IAU 2015 (pck00011.tpc, BODY999)       132.993   -6.163
    JPL PLU060 (plu060.cmt ZACPL9/ZDEPL9)  133.0073 + 0.0036 T, -6.2449 + 0.000025 T

Median tilt of each orbit from each pole, deg (JPL's table of mean
elements after the arrow):

    Body       stored   IAU     PLU060   ecliptic    JPL's table
    Charon     0.086    0.082   0.002    112.888     0.0
    Pluto      0.086    0.082   0.002    112.888     --
    Styx       0.093    0.090   0.049    112.892     0.0
    Nix        0.081    0.078   0.022    112.882     0.0
    Kerberos   0.423    0.420   0.421    112.756     0.4
    Hydra      0.244    0.247   0.279    112.878     0.3

JPL's PLU060 pole reproduces JPL's table best. The IAU's positive
pole (the right-hand rule, for dwarf planets) is 119.61 deg from the
axis of Pluto's path around the Sun, and 112.82 deg from the
ecliptic's; the system's pole (PLU060) is 119.69 deg from that path's
axis; the two poles are 0.083 deg apart. Every moon goes around the
way Pluto spins.

A CONFLICT FOUND: `planet_visualization_utilities.py` line 607 types
Pluto's spin as `'6.39 d (retrograde)'`, `'sense': 'retrograde'`,
obliquity `'122.53 deg'`, no source; `constants_new.py`
`planet_spin_sense` (line 1225) stores Pluto +1; the docstring at
`idealized_orbits.py` lines 1640 to 1646 says "System inclination to
ecliptic: ~119.6 deg (retrograde)" (from the ecliptic it is 112.9).
Ruled in section 2 (rulings 7 and 9).

### 1.6 Once around

By `once_around.measure` (80 trips, 8 samples a trip), around the
barycentre, in the stored plane; none refused. The digits each period
earns by its measure alone, then the digits shown and typed today:

    Body      days            measure error, d   earned       shown   typed (mission_info)
    Charon    6.3872219766    2.5e-7             6.387222     6.39    6.39
    Pluto     6.3872219589    2.7e-7             6.387222     6.39    6.39
    Styx      20.1619213317   3.2e-5             20.1619      20.2    20.16
    Nix       24.8547159750   1.7e-5             24.8547      24.9    24.86
    Kerberos  32.1679500239   3.9e-5             32.1680      32.2    32.17
    Hydra     38.2019975277   2.8e-5             38.2020      38.2    38.20

### 1.7 The reach

Widest side of each drawn orbit around the barycentre: Charon 16,090
km, Pluto 1,964, Styx 39,609, Nix 45,872, Kerberos 53,602, Hydra
60,532. The opening (Pluto and Charon ticked) frames Charon's 16,090
plus 20 percent, 19,308 km; with Hydra ticked, 72,639 km
(interactive-exhibit 1.50, One framing rule).

### 1.8 What the website's night does with the orrery's half alone (step 10)

- The orrery's keys must be `pluto` and `charon`, to meet the served
  entries; the small moons take `styx`, `nix`, `kerberos`, `hydra`.
- `mirror_objects.py` REPLACES name, horizons_id and id_type, INSERTS
  description, info_url, period and the rest, and never touches parent
  or canonical_center: the served barycentre setup stays. ONE CARE FOR
  PART 3: the orrery's Pluto entry has `'id_type': None`
  (`celestial_objects.py` line 286); the website's `pluto` is
  'majorbody'. The keyed entry carries 'majorbody', or the mirror
  replaces it (L-548, a missing id_type read two ways).
- The four small moons are named "NOT YET ON THE WEBSITE (4)" and the
  night is not red.
- The website's confirmations check (`check_horizons_confirmations`,
  `judge()`) fails any exported key the orrery's Horizons check has
  not confirmed: each new key is confirmed before the push.
- The moons' period centre would be '@999' by
  `orbit_data_manager.py` line 1199 ('9' -> '999'); nothing on the
  website compares centres. Ruled in section 2 (ruling 13).

### 1.9 The old code, and the unsourced text

- THE PLUTO-CENTRED VIEW, nine places in three files as L-509's map of
  Nov 6 (re-found at 9333f856): eight run, one is in effect
  unreachable; 'Pluto' is offered in the centre menu, and the orbit
  cache shows the view was used in October.
- `BINARY_PARAMS` (`idealized_orbits.py` line 1660), typed with no
  source, live as a fallback when the barycentric elements are not
  cached; its figures checked in ruling 13.
- One reader at `orbit_data_manager.py` line 1173 sits in a docstring
  block and never runs.
- Tier-1 (the provenance audit of Dec 6): six hover lines in
  `idealized_orbits.py` (2244, 2267, 2290, 2312, 2327, 2345, all in
  the barycentre-view hovers BINARY_PARAMS feeds); and, outside the
  brief's list, eight Pluto shell descriptions in `shell_configs.py`
  (lines 637 to 830).

## 2. The rulings (Part 2)

Each was put to Tony alone, in plain words, Dec 7, evening.

1. WHICH MOONS: all five (Charon, Styx, Nix, Kerberos, Hydra), with
   Pluto and the barycentre as served. Tony: "Yes".
2. THE OPENING: the system's view opens on the barycentre's mark with
   Pluto and Charon ticked; the four small moons unticked. Tony: "Yes".
3. THE MARK: the barycentre an open white square on the website and in
   the orrery (the orrery today draws it in Pluto's colour; the
   website's square at `interactive.html` line 4724, size 7). Tony:
   "Yes".
4. PLUTO'S BOX: its NASA sentence, its distance from the barycentre to
   10 km, its period once around the barycentre; the 248 years stay on
   the Pluto system row. Tony: "Yes and Charon similarly because they
   are a double system." So Charon's box the same. (The period's
   digits: ruling 11.)
5. THE CENTER-OF-MASS WORDS (owed on L-566). Tony: "Add "barycenter"
   parenthetically." As ruled:
   - Pluto's and Charon's boxes: "Pluto and Charon are a double system.
     They circle each other around a point between them, their center
     of mass (barycenter), shown as a white square."
   - Pluto's box only: "That point lies outside Pluto, because Charon
     has about one eighth of Pluto's mass." (The mass ratio 0.1220,
     the PLU060 row's Read line; 2,131 km against a radius of 1,188
     km. The radius's source is read in Part 3 before the sentence
     ships.)
   - Each small moon's distance line: "<n> km from the center of mass
     of Pluto and Charon".
6. RETROGRADE, FIRST READING (Decision 4): Tony asked "But we say Pluto
   is retrograde?", and ruled "I would just explain it in the Pluto
   hover. Its retrograde in the ecliptic frame. The rest are not
   retrograde in their orbital frames." Where the explanation sits was
   replaced by ruling 9; its content kept. Asked whether Claude agreed:
   yes, with one care, that it is Pluto's SPIN that is backward, its
   path around the Sun is not (i about 17 deg).
7. THE SPIN LABEL (`planet_visualization_utilities.py` line 607): keeps
   "retrograde", worked out from Pluto's stored pole and its orbit
   around the Sun, not typed; 119.6 deg (measured) replaces the
   unsourced 122.53; 6.39 d from the IAU's rotation rate (W =
   56.3625225 deg/day). `planet_spin_sense` stays. Venus and Uranus in
   the same table: one class row, not chased. Tony: "Yes".
8. THE POLES (Decision 5): Pluto's pole row takes the IAU's 132.993,
   -6.163 with its source line (NAIF `pck00011.tpc`, BODY999,
   "unchanged in the 2015 IAU report"; Archinal et al. 2018, Table 3).
   The moons' plane takes JPL's PLU060 pole. Each figure is shown to
   Tony before it is stored. Tony: "Yes but I misunderstood plutos
   retrograde. So Charon should carry the same words as Pluto right?"
9. THE SYSTEM'S FRAME. Tony: "Wait, maybe the relevant spin axis for
   the system is not Pluto but the barycenter and all the bodies
   orbital rotation around it. This is the relevant spin not plutos."
   Agreed and measured (section 1.5). Ruled: the explanation sits in
   the "Pluto system" box (the white square): "The Pluto system is
   tipped over: Pluto and Charon circle their center of mass backward
   compared with their path around the Sun. Each spins in step with
   that circling, so the two always keep the same faces turned toward
   each other." Each small moon's last hover line reads "...so it goes
   around the same way Pluto and Charon circle each other" in place of
   "the same way Pluto spins", checked by the rule (`retrograde.py`)
   against the system's pole. Pluto's and Charon's boxes carry no spin
   sentence. Tony: "Yes".
10. THE SMALL MOONS' DISTANCES (Decision 6): the 2024 paper states no
   position uncertainty in km (its Figure 8 a graph, 1 sigma to 2050);
   Kerberos's and Styx's masses "remain unconstrained" (abstract).
   Tony asked "Is this the conventional framing": answered that it is
   the project's, in every fold (Tony's rule of Dec 1); astronomy's own
   is a plus-or-minus from the fit, for which four figures stands in
   when none is published in a citable form. Ruled: Styx, Nix,
   Kerberos and Hydra print four figures with the sentence. Tony:
   "Yes". Figure 8 recorded as a
   possible later source.
11. THE PERIODS (Decision 7). Tony uploaded the paper. Section 3.5,
   verbatim: "the fit to the slopes yields the mean motion
   uncertainties: 9 x 10^-7 deg day^-1 for Charon, 2 x 10^-5 deg
   day^-1 for Styx, 4 x 10^-6 deg day^-1 for Nix, 7 x 10^-6 deg day^-1
   for Kerberos, and 2 x 10^-6 deg day^-1 for Hydra. True uncertainties
   could be larger than this due to unknown systematic errors." Period
   error P^2/360 x sigma, the larger of it and the measure's own,
   printed by `orbital_period.printed`. Tony asked whether this is
   consistent with other bodies: every moon so far prints three
   figures (the Moon 27.3, Io 1.77, Titan 15.9, Triton 5.88, ...);
   planets print the digits that hold over a year. Offered A (three
   figures now) or B (these moons earn their digits now; the others
   when their sources are read); Claude recommended A. Ruled B: "B.
   But I thought we had read those papers". So Pluto and Charon
   6.387222, Styx 20.1619, Nix 24.8547, Kerberos 32.1680, Hydra
   38.2020 days; the typed `mission_info` periods removed; the paper's
   caution beside the citation. Answered: the papers read so far were
   read for positions (Morgado et al. 2022; Jacobson 2022; Jacobson and
   Park 2025), not periods. One class row: the other moons' papers,
   read for period uncertainty.
12. PLUTO'S OWN POSITION (Decision 8, L-564). Two legs: the Sun to the
   barycentre, DE440's in `plu060_merged` (0.000 km from DE441's,
   section 1.4); DE440 improved Pluto on DE430 (Park et al. 2021, the
   rows' header); DE441 within a meter of DE440 (JPL's export page).
   The barycentre to Pluto's centre: 2,131 km, known to 10 km (the
   PLU060 row). Ruled: `DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM`
   stands for Pluto; a Note on the row records Pluto read; Pluto leaves
   the header's "Still to be read" (`constants_new.py` line 5694);
   nothing printed changes. Tony: "yes".
13. THE OLD CODE (Decision 9; L-509's second case, Tony's ruling of Nov
   6). Tony asked "Are these standard figures we cite for other
   bodies?": no; orbits are asked of JPL, and a stored figure is a
   constants row with a source. The one Pluto-Charon figure cited is
   the mass ratio, 0.1220 +/- 0.0003. BINARY_PARAMS against the
   measure: mass ratio 0.122 agrees; separation 19,596 km (19,593.5
   served); period 6.387 agrees; 'inclination_ecliptic' 119.6 is the
   tilt from Pluto's own path around the Sun, not the ecliptic (112.9),
   so the fallback would tip the orbit about 7 deg; Omega 223.0
   against 227.4. The barycentre hover types "2,035 km from Pluto's
   center" (2,131 measured) and says "calculated from mass ratio" even
   when the cache was used. Ruled, all four, "Yes remove":
   - the Pluto-centred view's nine places removed;
   - the moons' default centre for orbits and periods the barycentre
     ('@9'), `orbit_data_manager.py` line 1199;
   - the watch on Charon from Pluto dropped; Charon and Pluto from the
     barycentre kept;
   - BINARY_PARAMS removed: with no barycentric elements cached the
     orrery says so and draws no ideal orbit (JPL's positions still
     drawn); the hover takes its distance and period from what JPL
     served, the period at the paper's digits.
   L-509 stays open for its general talk.
14. NO MOON ON A PREDICTION (Decision 10): nothing to rule (section
   1.1). SHELLS (Decision 11): no new shell; Pluto's six orrery shells
   (core, mantle, crust, haze layer, atmosphere, Hill sphere) stay in
   the orrery; no box mentions them; their coming is a later fold.
   Tony: "Yes".
15. L-150 (Decision 12): read in `coverage_index.json` at 768d1c98,
   `pluto_barycenter` carries the orbit around the Sun and `pluto` and
   `charon` each their orbit around the barycentre; the small moons
   will too. The two orbits of Tony's July 20 ruling are two entries,
   one orbit each, each trust-measured (section 1.2); the served
   window is one for the cache (`resolver.py` line 160), and one
   body's failure holds that body (L-525). Ruled: L-150 closes with the
   fold; a later near-equal pair (Orcus and Vanth, Patroclus and
   Menoetius) comes the same way, the barycentre's id carrying the Sun
   orbit; their ids and Patroclus's Trojan caveat stay in the closed
   item. Tony: "Yes".

## 3. What is built (Parts 3 to 5)

PART 3, THE ORRERY. No moon is new to the orrery. Map first: the
Pluto-centred view's places and the default centre's readers
(`dep_trace.py`; Check All Parallel Pipelines). Then:
- KEYS in `celestial_objects.py`: `pluto` (id_type 'majorbody'),
  `charon`, `styx`, `nix`, `kerberos`, `hydra`, each with NASA's
  sentence and link read on its page (not read yet), and the period by
  `once_around.py` around '@9' in the PLU060 plane, printed at the
  paper's digits (ruling 11). The typed `mission_info` periods
  removed (Pluto 6.39, Charon 6.39, Styx 20.16, Nix 24.86, Kerberos
  32.17, Hydra 38.20).
- THE PLANES: `REFERENCE_PLANES` and `TABLE_TILT_DEG` in
  `once_around.py` gain the six in JPL's PLU060 pole, tilts 0.0, 0.0,
  0.0, 0.4, 0.3 (Charon, Styx, Nix, Kerberos, Hydra; Pluto with
  Charon), each with its source line (JPL's table of mean elements for
  the tilts, `plu060.cmt` for the pole); the paper's mean-motion
  uncertainties stored with their caution (ruling 11).
- `planet_poles['Pluto']` 132.993, -6.163 with its source line (ruling
  8); every reader of the row mapped first.
- THE SPIN LABEL (ruling 7): `planet_visualization_utilities.py` line
  607 works out "retrograde" and 119.6 deg from the stored pole and
  Pluto's orbit; the period from the IAU rate. The docstring at
  `idealized_orbits.py` 1640 to 1646 corrected or removed with the old
  code.
- THE MOONS' LAST LINE (ruling 9): `retrograde.py` says "the same way
  Pluto and Charon circle each other" for a moon of the Pluto system,
  checked against the PLU060 pole; `test_retrograde.py` holds it.
- THE OLD CODE (ruling 13): the nine places removed, each with a
  REMOVED note; the default centre '9' -> '@9'; `BINARY_PARAMS` and
  the barycentre hovers' typed lines removed (the six Tier-1 lines
  with them); the hover's distance and period from JPL's elements; the
  solution watch's "Charon from Pluto" dropped.
- THE MARK (ruling 3): the orrery's barycentre an open white square.
- ACCURACY: Pluto and Charon on the PLU060 row (10 km); the four small
  moons on the four-figure fallback with its sentence (ruling 10); the
  solution watch extended to the four (`plu060_merged`).
- L-564 (ruling 12): the Note on the row; Pluto off "Still to be read".
- EVERY WORD AND FIELD THE WEBSITE'S HALF WILL PRINT IS IN THE EXPORT:
  the five boxes' words (ruling 5), the Pluto system box's tipped-over
  sentence (ruling 9), the periods (ruling 11).
- The Horizons check confirms each new key before the push (section
  1.8).
- The scanner, `orrery_maintenance_run.py` whole, and the report. STOP.
  Tony looks in the orrery, centred on the barycentre: the white
  square, the five orbits, a small moon's hover, Pluto's spin label;
  marks the look; commits and pushes.
WHAT THE WEBSITE'S NIGHT DOES WITH THE FIRST HALF ALONE: names the
four small moons in its title, "NOT YET ON THE WEBSITE (4): ...", and
is not red; mirrors Pluto's and Charon's new words and periods into
their served entries at once.
PART 4, THE WEBSITE, after a night carries the export: the mirror; the
fold under the Pluto system row (the barycentre named "Pluto system",
found by "Pluto": L-515 ruling 19); the opening (ruling 2) and the
open white square (ruling 3); the boxes; the walk's Pluto section. No
`CENTER_SLUG_MAP` change ('@9' is there). The served cache is rebuilt
against JPL BEFORE the push. STOP.
PART 5: Tony's look on his phone; then the coordinating close.

## For the coordinating session's review and the ledger

- L-150 (a near-equal pair): closes with the fold (ruling 15).
- L-509 (obsolete code): its second case done by Part 3; the item
  stays open for its general talk.
- L-564 (the ruled sources not yet stored): Pluto from the Sun read.
  The rows' header then keeps Mars (mar099) and Neptune on "Still to
  be read" (Saturn and Uranus read Dec 5, Jupiter Dec 2).
- L-566 (the panel's words): the center-of-mass words ruled (ruling 5).
- L-574 (retrograde by rule): the moons' line for a double system
  (ruling 9).
- CLASS ROWS, one each, not chased:
  - Venus's and Uranus's typed spin labels in the same table as Pluto's
    (ruling 7).
  - The other moons' papers, read for their period or mean-motion
    uncertainty (ruling 11).
  - The 2024 paper's Figure 8 as a possible source for the small
    moons' distances (ruling 10).
  - Eight Pluto shell descriptions in `shell_configs.py` with no
    source (Tier-1, outside this fold).
- Part 1 put Hydra's 72,639 km as "the opening frame"; the opening
  ruled (Pluto and Charon ticked) frames 19,308 km (section 1.7).

## Said to Tony and corrected

- Ruling 10 was put saying the PDF was not readable here; Tony then
  uploaded it and it was read by `measure_L558_pdftext_20261207.py`
  (ruling 11).
- Ruling 4's "6.39 days" in the boxes was replaced by ruling 11's
  digits.
- Decision 8 was put saying four planets would remain unread after
  Pluto, "Saturn, Mars, Uranus and Neptune", from L-564's note of Dec
  2. The rows' header says Saturn and Uranus were read Dec 5: two
  remain, Mars and Neptune. Said to Tony in the report that carried
  this record.

## Not verified by this record

- NASA's sentences and links for the six (read in Part 3).
- Pluto's radius, 1,188 km, in ruling 5's note: from the orrery's own
  hover, not read against a source here.
- The installed skills against the repository's.
- Which of the nine places is the unreachable one: Part 1's reading,
  not re-traced for this record.
- The live site; no walk; no maintenance run (no code changed).

Record written December 7, 2026 with Anthropic's Claude Opus 5.5, a
Claude Code design session. STOP: Part 3 waits for the coordinating
review and Tony's word.

## 4. The review's seven points, answered (Dec 7, night)

Answered by the Part 3 Code session (Claude Opus 5.5) before any build,
on orrery 041cce50ee33d5b10ac85d3b15ee9cc35c45b066 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website b306cfec2c3bdae619558696372c58d72130a652 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), Tony's two folders equal to GitHub at 20:40 Chicago (his run
record copy `WHERE_WE_ARE_12-5-26_2233_run_record.md` the only edit
waiting). The review is
`documentation/REVIEW_L558_pluto_design_record_20261207.md`. Every line
number below is that of these commits, read tonight. No code changed.

Six of the seven are method under rulings already made, and say what
Part 3 does. Point 6 needs Tony's ruling, and is put to him alone.

1. PLUTO'S PERIOD WOULD EXPORT AS 248 YEARS. Confirmed.
   - READ: `export_objects.period_block` (line 628) takes the stored
     record under the plain name (line 635). In
     `data/osculating_cache.json` the plain 'Pluto' is around '@0',
     90,578.40 days, target 9. 'Pluto@9' is around '@9', fitted 6.38736
     days, fetched 2026-11-29, with no once-around measure:
     `once_around.is_moon_record` (line 544) takes only entries typed
     'satellite', and Pluto is 'orbital'.
   - THE MOONS' STORED ORBITS TONIGHT: the plain 'Charon', 'Styx',
     'Nix', 'Kerberos' and 'Hydra' are around '@999', fetched
     2026-01-31, with no period. 'Charon@9' and 'Charon@999' each hold a
     period and a once-around measure. 'Styx@9', 'Nix@9', 'Kerberos@9',
     'Hydra@9' and the four small moons' '@999' entries hold elements
     only (2026-05-22).
   - PART 3 BUILDS: the orrery's Pluto entry names the centre its
     served period is taken around, '@9', in one new field read by
     `period_block` through `get_cache_key(name, centre)`; an entry
     without the field reads as today. The plain 'Pluto' stays the
     Sun-centred record the orrery's own Sun views draw. `once_around.py`
     measures a record whose entry names that centre as it measures a
     moon's, so 'Pluto@9' is measured around '@9' (ruling 11's
     6.387222). The map step says what keeps 'Pluto@9' fetched, which
     today only plotting the barycentre view writes.
   - The default's change (the map's '9' from '999' to '9', at
     `orbit_data_manager.py` line 1199) makes the period fetch ask each
     plain moon entry around '@9' once the five are keyed, since each has
     no period. The old entries then leave the store: 'Charon@999',
     'Styx@999', 'Nix@999', 'Kerberos@999', 'Hydra@999', and the second
     measure "Charon around Pluto" in `once_around.py`'s docstring.
     Part 3's report shows each plain entry's centre after the run.
   - THE CHECK: `test_objects_export.py` holds Pluto's exported period
     at its once-around figure around the centre of mass, with a planted
     fault, the export reading the plain record, that must fail.
2. THE FIRST NIGHT CHANGES TWO LIVE BOXES. Agreed; Tony's to know, not
   to rule. On the website's first night after the orrery's push,
   before any website build, Pluto's and Charon's live boxes gain their
   words and their period (the mirror, as the review read it). Part 3's
   report prints both boxes as the page will show them, worked from the
   export it writes; Tony's run order gains a phone look at the two
   boxes after that night.
3. THE ID_TYPE CARE IS DROPPED. Agreed. Read in the website's
   `tools/mirror_objects.py`, lines 26 to 29 and 484 to 485: a blank
   id_type in the orrery is passed over, and the website keeps
   'majorbody'. Pluto's entry keeps `'id_type': None`, written out, as
   Mars, Jupiter and Neptune write it; that meets L-548 (a missing
   id_type). Section 3's "`pluto` (id_type 'majorbody')" is struck.
4. RULING 11 NEEDS THE SKILL AND THE CODE'S CAP CHANGED. Agreed. Read:
   `orbital_period.py` line 903, `VISITOR_PERIOD_FIGURES = 3`, applied
   in `once_around_shown_error` and `once_around_text`; the skill's
   line 341. PART 3 BUILDS:
   - Three figures stay the fallback. A moon whose mean-motion
     uncertainty is stored as a constants row with its source prints the
     figures its error earns, that error the larger of the measure's own
     and the paper's (P squared over 360, times the uncertainty); every
     other moon keeps three. The cap's comment cites Tony's ruling of Dec
     4, 15:38 (three is a fallback, not a ceiling) and ruling 11.
   - Five rows in `constants_new.py`: Charon 9e-7, Styx 2e-5, Nix 4e-6,
     Kerberos 7e-6 and Hydra 2e-6 degrees a day, each with its Source
     line (Brozovic and Jacobson 2024, AJ 167:256, Section 3.5) and the
     paper's caution quoted. Pluto takes Charon's, on a line of its own:
     the two circle the centre of mass as one pair, in one period, and
     the paper gives none for Pluto. Before they are stored, the paper
     is read again for whether these figures are one sigma or already
     scaled, as its Section 3.2 scales the masses (the review's open
     item), and each figure is shown to Tony.
   - For all five the measure's own error is the larger (the review's
     working), so the measure sets every printed digit; the paper is
     what lets the print pass three.
   - horizons-orbital-mechanics 1.24: the rewording owed since Dec 4
     (L-536) and the sentence owed on L-564 (a planet and its barycentre
     asked as a pair from one file). Tony reinstalls it.
5. "THE PERIOD FROM WHAT JPL SERVED" IS THE ONCE-AROUND PERIOD. Read:
   `_build_barycenter_mode_hover_text` (`idealized_orbits.py` line
   2231) prints BINARY_PARAMS' typed 6.387 for Pluto and Charon (lines
   2244 and 2267) and, for the small moons, a typed list of near
   resonances, "~20.2 days" to "~38.2 days" (from line 2291). PART 3:
   the hover's period comes from `orbital_period.period_printed` on the
   body's record around '@9', the one formatter and the figure the
   export prints; the fitted period, 2 to 3 percent long for the four
   small moons, is never printed. The typed list goes with the six
   Tier-1 lines. THE CHECK: each of the six bodies' hover period equals
   the export's once-around figure, with a planted fault (the fitted
   period) that must fail; in `test_orbit_markers.py` if it reaches this
   hover, else beside it, as the map finds.
6. PLUTO'S SHELLS AND THE CENTRE MENU. FOR TONY'S RULING.
   - WHERE THE SHELLS DRAW: in a still plot centred on the centre of
     mass, at Pluto's own place, 2,131 km from the centre.
     `palomas_orrery.py` lines 5501 and 5502 store a shell body's
     plotted position, and lines 5599 to 5617 draw a non-centre planet's
     shells there; Pluto is in that list (line 5130). In an animation a
     body's shells are drawn only when it is the centre (lines 7186 to
     7198 say so on the console and grey the legend entry).
   - THE MENU OFFERS 'Pluto' BY A GENERAL RULE: any ticked body JPL can
     centre on (`update_center_options`, `can_be_horizons_center`, line
     9144); the marked comment at line 10797 sits under that list. To
     take 'Pluto' out is to filter it out by name.
   - 'Pluto' AS A CENTRE HAS TWO USES THE RULING DID NOT NAME: Pluto's
     own shells at the centre, still or animated; and New Horizons'
     Pluto flyby, whose close-up opens centred on Pluto
     (`spacecraft_encounters.py` line 166, `'center_closeup': 'Pluto'`,
     read at `palomas_orrery.py` lines 9321 and 9822).
   - WHAT THE MOONS DO IF 'Pluto' STAYS A CENTRE: JPL's places for the
     moons are true from any centre; only an ellipse drawn around Pluto
     is distorted. With the '@999' paths gone, nothing draws one.
   - THE QUESTION. A: Pluto stays a centre, for its shells and the
     flyby; in that view the moons' places are drawn and their orbits
     are not, with a line saying the orbits are drawn in the Pluto
     system's view; the other old places go. B: Pluto leaves the menu;
     the flyby's close-up then opens on another centre, and Pluto's
     shells animate nowhere. Claude recommends A.
   - THE NINE PLACES, by name, today's line, and whether each runs:
     1. `idealized_orbits.py`, the dispatch's Mode 2,
        `moon_name in PLUTO_MOONS and center_id == 'Pluto'`, line 4973:
        runs when Pluto is the centre and a moon is ticked.
     2. `idealized_orbits.py`, `plot_pluto_barycenter_orbit`'s Pluto
        mode, its docstring lines 1627 to 1631 and the '@999' suffix,
        line 1693: runs from place 1.
     3. `idealized_orbits.py`, `add_pluto_barycenter_marker`, line 2344
        (banner from 2337): runs from place 1 when Charon is ticked.
     4. `idealized_orbits.py`, `plot_satellite_orbit`'s
        `parent_planet == 'Pluto'` branch, line 3609: THE UNREACHABLE
        ONE. Its only live caller, line 5081, takes a moon of a Pluto
        centre not in PLUTO_MOONS, and all five moons are in it; the
        other callers (lines 834 and 848) are a test function for Mars
        and Jupiter.
     5. `palomas_orrery.py`, the centre menu, the comment at line 10797:
        runs whenever Pluto is ticked.
     6. `palomas_orrery.py`, the still plot's pre-fetch, its 'Pluto'
        half, line 4868: runs when Pluto is the centre.
     7. `palomas_orrery.py`, the animation's pre-fetch, its 'Pluto'
        half, line 6512: the same, animated.
     8. `palomas_orrery.py`, the animation's barycentre marker for the
        Pluto view, line 8086: runs when Pluto is the centre and the
        barycentre is ticked.
     9. `orbital_period.py`, `VIEW_TO_OSCULATING_CENTRE['Pluto']`,
        '@999', line 183: read by places 6 and 7 and by the hover.
     Under A, place 5 stays and loses its mark; the other eight go.
     Under B, all nine go and the flyby's close-up is changed.
   - RULED, Dec 7, 21:21. Tony: "A, keep Pluto". So ruling 13's first
     line reads: eight of the nine places removed; 'Pluto' stays in the
     centre menu, for its shells and New Horizons' flyby, and in that
     view the moons' places are drawn and their orbits are not, with a
     line saying the orbits are drawn in the Pluto system's view.
7. THE SMALLER POINTS.
   - THE SPAN, read tonight in NAIF's `plu060.cmt` and filed, its lines
     unchanged, in
     `documentation/worksheets/read_L558_plu060_cmt_20261207.txt`: the
     merged file runs 1800 JAN 01 to 2199 DEC 29, from two fits,
     02-JAN-1800 to 01-JAN-2013 and 01-JAN-2013 to 30-DEC-2199;
     "Planetary Ephemeris Number: DE-0440/LE-0440". Today is inside it:
     no moon is on a prediction.
   - THE PLU060 POLE: the file's constants are ZACPL9 133.0073, ZDEPL9
     -6.2449, DACPL9 0.0036, DDEPL9 0.000025, POLTIM 2451545.0 (J2000).
     The rates' unit is not printed; the worksheet's value at the date
     (133.0083) fits degrees a Julian century. Stored as the moons'
     plane: the J2000 figures, 133.0073 and -6.2449, with the rates and
     their effect today (0.001 degree) named in the source line, as
     Uranus's pole from Jacobson and Park is stored at J2000. Shown to
     Tony with ruling 8's figures before it is stored. The same lines
     carry RADIUS 1188.3 km, the file's reference radius; whether it is
     the source of ruling 5's 1,188 km is read against NASA's page in
     Part 3, not claimed here.
   - THE SPIN LABEL: one function works the label from a stored pole
     and `planet_spin_sense` together. For Pluto, the IAU's positive
     pole with sense +1 is the spin axis, 119.6 degrees from the axis of
     Pluto's path around the Sun: "retrograde". It is written for any
     body with both; Part 3 uses it for Pluto alone, and Venus's and
     Uranus's typed labels wait for their class row (ruling 7). The same
     table's note for Pluto, "High obliquity; tidally locked with
     Charon." (`planet_visualization_utilities.py` line 609), is typed
     with no source too, and is read or goes with the next point.
   - RULING 9'S SECOND SENTENCE ("Each spins in step with that
     circling, so the two always keep the same faces turned toward each
     other") is read on NASA's page with the six sentences in Part 3,
     or it goes and the first sentence stands alone. Tony sees which in
     Part 3's report.
   - THE CENTRE'S NAME IN THE PERIOD SENTENCE: ruling 5's words. The
     label for '9' in `orbital_period.CENTRE_LABELS` (line 226) becomes
     "the center of mass of Pluto and Charon", the small moons' distance
     line's words, so the period sentence reads "This is how long Charon
     takes to go once around the center of mass of Pluto and Charon."
     The boxes' own sentence keeps "their center of mass (barycenter)".
     Nothing else reads the label for '9'.

NOT VERIFIED BY THESE ANSWERS: the 2024 paper was not opened again
(point 4's scaling question is Part 3's); the 2025 paper by Brozovic (AJ 170:42;
its file in Tony's papers folder carries an accented c in its name), could not be read as text here, so whether it
bears on PLU060 is unread; `smoke_solar_system_figures.js` line 63 is
the review's reading; nothing was run, plotted or looked at on a page.

Section 4 written December 7, 2026 with Anthropic's Claude Opus 5.5, a
Claude Code session. Point 6 ruled A the same night (21:21). STOP:
Part 3 waits for Tony's word.

## 5. As built: Part 3, the orrery (Dec 7)

Built in a Claude Code session on orrery 041cce50, in Tony's folder,
not yet committed. Map first (the dispatch read before each leaf), then
the build, the live runs, the tests, the scanner and the maintenance run.

- THE KEYS: `pluto`, `charon`, `styx`, `nix`, `kerberos`, `hydra` in
  `celestial_objects.py`, each with JPL's exact name (the Horizons
  check: "identity agrees" for all six) and NASA's sentence and link,
  read on NASA's pages on Dec 7. The typed periods are gone from the
  words. Pluto's id_type is blank (point 3 of section 4).
- RULING 9'S SECOND SENTENCE STAYS: NASA's Charon page says "the same
  side of Charon always faces Pluto" and that a Pluto day and Charon's
  orbit both take 6.4 days; its facts page says the four small moons
  are not tidally locked. So the barycentre's box keeps "Each spins in
  step with that circling", which speaks of Pluto and Charon only.
- PLUTO'S RADIUS: `PLUTO_RADIUS_KM` 1188.3, `# Source:` New Horizons
  occultation (Nimmo et al. 2017). No box prints it; "That point lies
  outside Pluto" rests on 2,131 km against it.
- THE PERIOD'S CENTRE, NEW: an entry may name `period_centre` ('@9' for
  Pluto). The export, the period fetch and the Horizons check read the
  record `name@centre` (`export_objects.period_key`, held equal to the
  cache's key by `test_objects_export.py`, with a planted fault). So
  the website will show Pluto's 6.387222 days around the center of
  mass; its 248 years stay on the Pluto system row.
- THE MOONS' DEFAULT CENTRE is '@9' (`orbit_data_manager`); the five
  records around Pluto's own centre (`<moon>@999`) and the watch's
  "Charon from Pluto" are removed.
- THE DIGITS (ruling 11): `MEAN_MOTION_SIGMA_ROWS` in
  `orbital_period.py`, the paper's 1-sigma rows in `constants_new.py`,
  used at three sigma, the larger of that and the measure's error.
  Today: Pluto, measure 2.5e-7 days, the paper's 3.06e-7 governs;
  Charon, measure 3.2e-7, larger than the paper's (it was 2.9e-7 at
  the first measure, Dec 7). Both print 6.387222. The small moons'
  measures govern: Styx 20.1619, Nix 24.8547, Kerberos 32.1680, Hydra
  38.2020 days.
- THE SPIN LABEL (ruling 7) is worked out: retrograde, 119.6 deg from
  the barycentre's path, 6.39 d from the IAU rate (pck00011). FOUND
  BUILDING IT: Pluto's spin arrows were drawn backward (the IAU's
  positive pole with a sense of +1, then turned by "retrograde"); now
  the arrows turn by the worked-out sense. On Tony's look list.
- FOUND BUILDING IT: in the barycentre view a small moon would have
  printed its typed period; a view's own record now yields to the plain
  record when that record's period centre is the view's centre.
- THE OLD CODE (ruling 13): the Pluto-centred mode, its hover and the
  barycentre mark removed with REMOVED notes; centred on Pluto, one
  legend line, "Pluto's moons: orbits drawn in the Pluto-Charon
  Barycenter view". The three old test functions in `idealized_orbits.py`
  (`test_pluto_moon_rotations`, `very_fine_pluto_rotations`,
  `pluto_system_final_transform`), called from nowhere, are left for
  L-509's talk (its note of Dec 7).
- THE LIVE RUNS (Dec 7, late; JPL's clock already Dec 8): the period
  fetch PASS, fetched 5 (Charon, Styx, Nix, Kerberos, Hydra, around
  '@9'); once around PASS, measured 7; the Horizons check PASS, 13
  checked, the six keys' identity and period agreeing; the export
  pass, 149 entries confirmed.
- THE TESTS: once around 13 of 13 planted faults caught, with the new
  one (the paper's figure ignored); objects export pass; period fetch
  39 checks; retrograde 25 of 25, check 13 new (the Pluto system's
  words, its planted fault the pole turned over).
- THE SCANNER: gate path 0 Tier-1; the orrery's whole-tree Tier-1 fell
  from 100 to 94 (the typed lines removed with the old code).
- THE MAINTENANCE RUN, whole, twice. The first: 2 of 42 red, "Constants
  change" (the new rows, until Tony commits) and "Derived figures":
  Pluto's mean-motion row, Charon's figure taken whole, named no input
  on its # Figures: line. The line now names Charon's row, and the row
  has its # Derived: line. The second: 41 of 42 green, "Constants
  change" alone red, reporting the six new rows, the one derived row,
  and Pluto's pole line as a shape it does not read.
- THE PRE-TEST: a throwaway copy of `palomas_orrery.py` ran 30 seconds
  (exit 124, no error); the live orbit dispatch drew, centred on the
  barycentre, six orbits with their hovers, and centred on Pluto the
  one legend line.
- SEEN AND LEFT: the barycentre view draws the four small moons from
  the view's own records of May 21, which the orrery's pre-fetch
  renews when stale, as before; their period lines read today's.
- SKILL: horizons-orbital-mechanics 1.24 (the fallback wording owed
  since Dec 4, the sentence owed on L-564, the period's centre); Tony
  reinstalls it.

Section 5 written December 7, 2026 with Anthropic's Claude Opus 5.5, a
Claude Code session. STOP: Tony's look, then his commit and push.

## 6. The review of Part 3, answered (Dec 8)

The review is `documentation/REVIEW_L558_pluto_part3_build_20261207.md`
(the coordinating session of Dec 7, late). Built in this Claude Code
session on orrery 91e6271815919d17d17d3ed6d90410c7b90a4176 (the review's
commit; no night had committed), website b306cfec, in Tony's folder,
not yet committed. Map first, then the fix, then both views drawn the
way Tony draws them, then the tests and the maintenance run.

1. STYX'S "21 DAYS". THE CHOICE: one record for one body and centre.
   The moons' default centre is already '@9', so the barycentre view's
   pre-fetch now renews the plain record ('Styx') and never makes a
   'Styx@9' beside it (`osculating_cache_manager.view_record_centre`,
   called by both of `palomas_orrery.py`'s pre-fetches; the default
   centre is worked out in one place,
   `orbit_data_manager.default_elements_centre`). Pluto keeps
   'Pluto@9', since its plain record is its orbit around the Sun. The
   four duplicates and 'Charon@9' were taken out of the store; a
   refetch keeps the measure (`once_around.carry_forward`, unchanged).
   DRAWN AFTER THE RENEWAL: the barycentre view plotted once through
   the real orrery (its records renewed at 15:18 UTC, each keeping its
   measure, no '@9' twin made), then both views saved and all hovers
   read from the files: section 6's table, below. THE CHECK: check 11
   of `test_once_around.py`, all six in both views, object hover and
   orbit hover, as the store stands; ten planted faults, one for each
   of the six (its record given a fetched period and no measure, caught
   naming that body), a twin stored, the pre-fetch keyed to the view
   again, the Pluto view printing its own record, the sentence changed.
2. THE PLUTO-CENTRED VIEW DRAWS THE MOONS' ORBITS (Tony's ruling at his
   look). Each moon's orbit is drawn from JPL's elements around Pluto's
   centre, the view's own record '<moon>@999', fetched by the
   pre-fetch (VIEW_TO_OSCULATING_CENTRE 'Pluto': '@999' restored);
   `BINARY_PARAMS` stays removed. A moon with no such record draws no
   orbit and a legend line says so ("<moon>: no orbit drawn, no
   elements from JPL around Pluto's center"); the check plants it for
   Charon. The legend line of Part 3 is gone. The orbit's hover opens
   with the ruled sentence of Dec 8, 08:52, word for word, and prints
   the time once around the center of mass (PRINT_PERIOD_FROM names the
   five moons in that view, and a view named there prints that
   centre's record first). The barycentre marks (places 3 and 8 of
   section 4) stay removed. NEW, FOUND BUILDING IT: a record that only
   draws is not a moon to measure (`orbital_period.printed_elsewhere`,
   read by `once_around.is_moon_record`). Without it the night would
   have measured the five '@999' records, whose fitted periods around
   Pluto's centre are not a time once around anything (Nix's prints
   100 days, Hydra's 200).
   THE MARKS. The undated "Keplerian Perihadion" and "Apohadion" marks
   are worked from the drawn elements and sit on their orbits (0.0 km,
   measured on the saved plot). The five dated marks, "Keplerian
   Perihadion (Epoch: ...)", take their date from the same '@999'
   elements and stand where JPL places the moon on that date, as the
   dated marks do in every view; their hover gives the angle between.
   Off the drawn orbit: Charon 0.2 km, Nix 180, Hydra 339, Styx 11,022,
   Kerberos 21,928. Styx's and Kerberos's dates fall 6 and 10 days
   before the elements' epoch, and an orbit drawn from Pluto's centre
   leaves the moon's path fast. In the barycentre view the same marks
   stand 1 to 467 km off. On Tony's look list.
   THE WATCH. "Charon from Pluto" stays dropped, and none of the five
   joins it: the watch lists moons by `is_moon_record`, which now
   leaves out the '@999' records (with it they would have come back,
   five "from Pluto" entries; read Dec 8). The five are watched from
   the center of mass, from the same JPL solution (plu060), so a change
   of solution is still seen.
   L-509: its second case is withdrawn as obsolete; its note says what
   stays removed and why.
3. THE FRAME, recorded, not chased. Tony's plots with the same shells:
   the Pluto-centred plot reaches 0.048 au, Pluto's Hill sphere
   (5,990,220 km) plus 20 percent; the barycentre plot 0.00052 au,
   Hydra's reach plus 20 percent. This session's plots, with no shell
   that reaches past the moons: the barycentre view 0.000522 au, Hydra
   plus 20 percent; centred on Pluto 0.00245 au, Hydra's orbit around
   Pluto's centre (305,606 km at its far end) plus 20 percent. One line
   on L-558: whether a shell of a body that is not the centre sets the
   frame.
4. THREE SIGMA, under ruling 11. The paper's rows are stored as the
   paper gives them, at one sigma (`constants_new.py`), and the print
   uses three times them (`orbital_period.MEAN_MOTION_SIGMAS`), the
   habit of the PLU060 distance row. Ruling 11 as recorded names the
   paper's uncertainty without a multiple, so this record says so here,
   and Tony is told. The printed periods are the same at one sigma and
   at three, worked on Dec 8 for all six: 6.387222, 6.387222, 20.1619,
   24.8547, 32.1680, 38.2020 days.
5. CHARON'S OWN ERROR MOVES: 2.5e-7 days in Part 1, 2.9e-7 and 3.2e-7
   at Part 3's two measures, 3.22e-7 today (Dec 8). Its print holds
   while the error stays under about 1.6e-6 days, five times today's
   (worked on Dec 8 by growing the halves' spread); past it Charon
   prints 6.38722. Below, the paper's 3.06e-7 sets the floor. One more
   case on L-576.

THE SIX PERIODS, as each view prints them, read from the saved plots
(object hover and orbit hover agree in every case):

    body      centre of mass view   centred on Pluto
    Pluto     6.387222 days         (the centre; its hover prints the
                                     Pluto system's 247.990 years)
    Charon    6.387222 days         6.387222 days
    Styx      20.1619 days          20.1619 days
    Nix       24.8547 days          24.8547 days
    Kerberos  32.1680 days          32.1680 days
    Hydra     38.2020 days          38.2020 days

Each line goes on "This is how long <body> takes to go once around the
center of mass of Pluto and Charon."

THE MOON, FIXED THE SAME WAY (Tony, Dec 8, after the report: "Please
fix the moon too."). It was stored twice around Earth, 'Moon' and
'Moon@399', both around '@399' with the same measure. Centred on Earth
the pre-fetch now renews the plain record (`view_record_centre` in the
Earth and Moon branch of both pre-fetches), and the twin was removed.
Drawn through the orrery after: centred on Earth, the plain 'Moon'
renewed at 15:50 UTC, its measure kept, no twin made; the Moon's dot
prints "27.3 days. This is how long the Moon takes to go once around
Earth." in both Earth's view and the Earth-Moon barycentre's, and so do
its orbit hovers in the barycentre's view (centred on Earth its orbit's
hover carries no period line, as before). Check 12 of
`test_once_around.py` holds the whole store to one record for one body
and centre, the Moon's twin planted. SEEN AND LEFT, Earth's fold's:
centred on the Earth-Moon barycentre, Earth's own dot prints JPL's
fitted "28 days" around it, not a measured time once around, and the
barycentre's own hover still types "Period: 27.32 days".

Section 6 written December 8, 2026 with Anthropic's Claude Opus 5.5, a
Claude Code session. STOP: Tony's look, then his commit and push.
