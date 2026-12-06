<!-- Doc-Kind: hand | Review of Neptune's design record (L-558) and its finding on L-564, before Part 3 builds, by the coordinating session of Dec 5 night 2026, still open (Claude Fable 5.2): the nights read and Uranus's fold confirmed, what was checked and how, what was not, five points to settle before Part 3, and what is owed to the ledger. No code. -->
# Review: Neptune's design record, before Part 3 (L-558 (the folds after Mars))

Built on orrery d527eb489ccd8621ef5e63ccaaada8777bf57bda at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 2f82c0d6650164942b0c5d811b2ae0cbe646ec05 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-06, 14:21 Chicago. Tony's orrery folder
points at the same orrery commit.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Reviewed, each read from Tony's folder, none on GitHub yet:
`documentation/DESIGN_L558_neptune_fold_20261206.md` (24,554 bytes, 444
lines, read whole) and
`documentation/FINDING_L564_neptune_itself_nep098_20261206.md` (7,511
bytes, its first 75 lines of 138). Of the twelve worksheet files of Dec
6, seven output files were opened and compared with the record's
figures; the four scripts and the GM file were not. Against: the brief
`documentation/COORD_L558_neptune_fold_brief_20261205.md`, the code at
d527eb48, and the website's served index at 042a91a0 and 2f82c0d6.
Written by a coordinating session (zero code), Claude Fable 5.2, linked
to the folder with no shell on it. A Code session is open in that
folder, so this review places this one new file and edits no other.

THE SKILLS: all 12 installed copies equalled the repository's at
195ba99b (Dec 5, 22:41), and no file under `skills/` has changed
between that commit and d527eb48. No Python file has either: the
commits since are the nights' data and Tony's documents.

## Verdict

THE RECORD HOLDS, AND PART 3 CAN START once the five points below are
answered; none of them undoes a ruling. The nine rulings do not
contradict each other, the brief, or the standing rulings on Where We
Are. Every figure this review compared with a file agreed. URANUS'S
FOLD IS DONE: the nights are read below.

## The nights, read by this session

- ORRERY, two nights: e1cdcccb (16:25 UTC, Dec 6) and d527eb48 (19:23
  UTC), each from its `data/nightly_run_record.json`: 22 rows, none
  failing; nothing taken, held or differing from JPL; "42 bodies
  watched, 0 asked today; no solution changed". THE NIGHT ITSELF ASKED
  JPL NOTHING about solutions: the day's ask was already made, from
  Tony's computer, by the build session's run of Dec 5 evening (Dec 6
  UTC). The first night to ask for Uranus's seven itself is the next.
- "CONSTANTS CHANGE" CANNOT BE READ AT NIGHT. The Dec 5 handoff asked
  for it; the night skips that row by design
  (`orrery_maintenance_run.py`, line 744: it reads a git diff of code).
  The record read "Constants export check" in its place, which is
  clear (sha256 96ccc2130e28 on both sides).
- WEBSITE, one night: 2f82c0d6 (started 17:13 UTC, clean 17:17 UTC),
  which pulled orrery e1cdcccb: every row PASS, no hold, 141 served
  files changed. The seven moons of Uranus are served. Portia: orbits
  12 hours apart, seven of them, worst 0.310 degrees, not at the
  ceiling. Drawer walk 393 checks, against 388 on night #89, before
  Part 4. THE NIGHT'S TITLE was not seen by this session; that it has
  no "NOT YET ON THE WEBSITE" rests on the record's reading and on
  Tony's "both the nights have run green now" (11:54). His run record
  names them #75 and #90.
- THE TIMES, for L-569 (the nights fire late): the orrery's first
  committed at 10:25 Chicago against 01:17 set, its second at 13:23
  against 05:17; the website's first started at 11:13 against 02:17.
  Eight to nine hours each; the record says about nine.

## Not checked, and why

- TONY'S NINE RULINGS, HIS WORDS AND THEIR TIMES. They are in the Code
  session's transcript, which this session cannot read. His run record
  in his folder (252 lines) ends before that talk.
- Anything at JPL or NAIF: Horizons, JPL's table and files page,
  `pck00011.tpc`, the NEP098 notes. The four scripts were not run or
  read.
- The finding past its line 75, and the BepiColombo check.
- The record's line 4786 (`parent_planets[center_id]`), and whether
  the old Neptune branch can be reached.

## Checked, and how

- THE CONTROL, independently. The website's served index at 042a91a0
  holds Titan 18.550851 km, 0.000523141 degrees, print
  a9c3aa58cfad0323, and Oberon 103.645097 km, 0.00949404, print
  5c482e229bd4458c, at JD 2461380.5: the record's figures to the last
  digit shown.
- SECTION 1.2, all six rows and both 12-hour lines, against
  `measure_L558_neptune_moons_slip_20261206.json`: equal.
- SECTION 1.4. The two IAU figures worked again by this session from
  the formula the record quotes: 299.3337, 42.9504 and 299.5048,
  42.9610. All seven pole figures and the five moons' fifteen angles
  against `measure_L558_neptune_planes_once_around_20261206.json`:
  equal. The drift, worked again: 0.005 degrees in a year, 0.047 in
  ten, 0.103 in 22, 0.232 in 50, 0.450 in 100; the 688 years.
- SECTION 1.5, the six periods and Nereid's 0.345 and 0.323, against
  the same file: equal.
- SECTION 1.6: 9,637,380 km is 27.2 times 354,766; the two ends give
  the 5,520,527 km of section 1.2.
- SECTION 1.1, the solutions: each of the six answers from
  `nep098_merged` in
  `measure_L558_moon_solutions_survey_neptune_20261206.json`.
- SECTION 1.3 AND THE FINDING: 352.153 and 352.203 km, Uranus's
  1,232.533 km, and Neptune's 74.107 km are in their two output files.
- THE CODE THE RECORD NAMES, at d527eb48: `NEPTUNE_MOONS` holds the six
  with Naiad and Thalassa; the hover's two lines are 1600 and 1601;
  `test_triton_rotations` is at 6125 and no Python file calls it;
  the rule's template (`retrograde.py`, lines 356 to 378) gives the
  lines quoted for the Moon and, with 157.3, for Triton, though the
  retrograde sentence itself was not read; the Moon's stored plane is
  the ecliptic and its tilt "5.16".
- THE BRIEF'S CLAIM THAT THE SEP 22 MANIFEST OPENED THE IAU'S REPORT:
  the manifest's section 2.5 says so ("Table 1 of the opened report").
  The record found the PDF in `papers/` to be the 2019 correction;
  which file the manifest opened is not settled by either.

## To settle before Part 3

1. NEREID'S PERIOD PASSES BY FOUR PARTS IN A HUNDRED, AND A REFUSAL IS
   A FAILED RUN. Its two halves differ by 0.345 days against a limit of
   0.36. The record says it is the closest of the six; it does not say
   what happens when a later measure crosses. `once_around.py` (its
   lines 81 and 82): a refused moon is named, nothing is saved for it,
   and the run exits 1. The halves differ because Nereid's orbit is
   pulled about, not from noise, so another span can cross. To be put
   to Tony before Nereid's period is stored: what its box prints then,
   and whether that run should fail. One more case for L-576 (a check
   close to its limit).
2. NEREID'S WORDS WERE NOT PUT TO TONY. Decision 5 showed Triton's
   lines and Decision 9 the Moon's. Nereid's hover will read "Not
   retrograde: its tilt from the plane its orbit slowly turns around
   like a wobbling top / is 5.1 deg in JPL's table, under 90 deg, so it
   goes around Neptune the same way Neptune spins. / (The i above is
   measured from the ecliptic.)" Its stored plane is the ecliptic, as
   JPL's table has it. Nobody read whether the ecliptic is the plane
   Nereid's orbit turns around; and the last line explains a
   difference that, for Nereid, is not there, since both figures are
   from the ecliptic. The 5.1 is NEP105's row, while Horizons serves
   NEP098's Nereid (5.023 measured). Add Nereid's hover to Tony's look
   at Part 3's stop, and the three facts to its source line.
3. WHAT A VIEW CENTRED ON NEPTUNE OPENS ON IS NOT DECIDED, AND PART 4
   BUILDS IT. The record leaves it to his phone look in Part 5. Uranus
   gained its opening ('arrival') in Part 4. Nereid's far end is 27
   times Triton's distance and 183 times Despina's, so an opening
   sized to Nereid shows the other five as a dot. Put it to him at
   Part 3's stop, after he has seen the six in the orrery, so the
   review of Part 3 can write it into Part 4's prompt.
4. ONE FIGURE, SEVERAL STORES. After Decision 4, 299.505 and 42.961
   stand in `planet_poles['Neptune']` and in five rows of
   `REFERENCE_PLANES`, which stores its own figures
   (`once_around.py`, line 222). The record names one typed copy, a
   comment "at line 4933"; it is at 4934. The others, at d527eb48:
   `neptune_visualization_shells.py` lines 1563 and 1564, which are
   CODE and draw from the typed figures, and 1207, a docstring;
   `idealized_orbits.py` line 1497, a docstring. Either the planes
   read the pole's row, or a check holds the six equal; and the map of
   the row's readers is in Part 3's report by name.
5. JPL'S NEP098 POLE "RECORDED BESIDE IT". The record says the file
   does not state which terms take sine and which cosine, and that
   299.523, 42.976 is the reading that agrees with the IAU. A source
   line that calls that figure JPL's, without saying it is a reading,
   asserts more than was read. Its source line says so, or the figure
   stays in this record and out of `constants_new.py`.

## Smaller, for Part 3's report

- "The six are Neptune's six largest by these figures": the figures
  listed are eight moons. The seven outer ones are not among them.
- Section 1.5 prints the two halves for Triton and Nereid only; the
  other four are in the output file.
- The periods were measured in JPL's pole and are stored in the IAU's;
  the record says Part 3's run decides. Its report prints the six
  again.
- Check 4 of `test_retrograde.py` allows 1.5 degrees. All six pass
  with room, and it will not see the pole's drift (0.45 degrees in a
  century), which fits Tony's "C".
- If `planet_poles` is among the exported rows, the pole's correction
  changes `data/constants_export.json`, and the website's night pulls
  it: the report says whether it did.

## For the ledger, at the coordinating session's close

- L-558 (the folds after Mars): Uranus's fold done, its nights read.
  Decision 2 answers the question left on Where We Are on Dec 6:
  Neptune's rings are a fold of their own, with Uranus's, after
  Pluto's moons.
- The Dec 5 handoff's "Constants change check clear" named a row the
  night never runs. The next handoff does not ask for it.
- L-576 (a check close to its limit): Nereid's period.
- L-569 (the nights fire late): Dec 6's three times.
- L-564 (the ruled sources not yet stored), L-509 (obsolete code): as
  the record lists them.
- The Code session writes L-558's and L-564's notes and Where We Are
  at its own close. This session writes none of those while that one
  is open.

Review written December 6, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
