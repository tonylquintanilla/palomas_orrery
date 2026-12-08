<!-- Doc-Kind: hand | Coordinating review of Pluto's fold design record (L-558), Dec 7 2026, night (Claude Fable 5.2): every table read against its worksheet, the rulings read against each other and against the code and the standing rulings; seven points for the record before Part 3, the first of them a fault that would print Pluto's 248 years in Pluto's live box; a starter prompt for Part 3. No code. -->
# Review: Pluto's fold, the design record (L-558 (the folds after Mars))

Built on orrery 7f460626ff4e12ce93609e8c706a16cb33bde939 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website a0505f307d25acfdf697d196590d59a834eaf84b at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-07, 20:27 Chicago, from GitHub. Tony's
run record names the same two commits as his last push and pull. Every
line number below is that of these commits.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: the coordinating session of Dec 7 (zero code), Claude Fable
5.2, which wrote the brief. Reviewed:
`documentation/DESIGN_L558_pluto_fold_20261207.md` (485 lines) and its
eleven worksheets, as pushed. NO BUILD EXISTS YET: Part 3 has not
started, and no code of either repository changed in Parts 1 and 2.

THE VERDICT. The measure holds, and the fifteen rulings hold together.
Part 3 should not start as the record stands: point 1 is a fault in the
build list, and points 2 to 4 change what Part 3 must do. None of the
seven points reopens a ruling of Tony's.

## What was checked, and holds

- THE TABLES AGAINST THE WORKSHEETS, figure by figure: the control
  (Charon 6e393876c7e95542, 0.5766 km; Pluto 6aa645839ee6048c, 0.2366
  km), the slip (section 1.2), the two centres (1.3), the planes and
  poles (1.5), once around (1.6) and the reach (1.7). No figure in the
  record differs from its worksheet.
- THE ANGLES, worked again here from the served orbit of the
  barycentre around the Sun and the poles as given: the IAU's pole
  119.61 degrees from the axis of Pluto's path around the Sun, 112.82
  from the ecliptic's pole; the PLU060 pole 119.69; the two poles
  0.083 apart. All four as the record has them.
- THE IAU'S POLE, read in NAIF's `pck00011.tpc` (a stored copy of Nov
  30): BODY999_POLE_RA 132.993, BODY999_POLE_DEC -6.163, BODY999_PM
  rate 56.3625225, and "Values are unchanged in the 2015 IAU report."
- JPL'S TABLE OF MEAN ELEMENTS, read here (a stored copy of Dec 6),
  which the record uses and does not describe: "mean equatorial
  orbital elements", solution PLU060, reference Brozovic and Jacobson
  (2024), AJ 167:256; no pole columns; tilts Charon 0.0, Styx 0.0, Nix
  0.0, Kerberos 0.4, Hydra 0.3; periods 6.387222, 20.16, 24.85, 32.17
  and 38.20 days. So the paper is the paper of the solution JPL's
  Horizons serves, and the rule of Dec 1 is met. The record should say
  so in its section 1.1 (the brief's step 1).
- THE PERIODS' ERRORS (ruling 11), worked again: the paper's
  mean-motion uncertainty gives Charon 1.0e-7 days, Styx 2.3e-5, Nix
  6.9e-6, Kerberos 2.0e-5, Hydra 8.1e-6. For all five the measure's own
  error is the larger (2.5e-7, 3.2e-5, 1.7e-5, 3.9e-5, 2.8e-5), so the
  measure sets every printed digit and the paper is what lets the box
  go past three figures. The six printed periods agree with JPL's
  table to every digit the table prints.
- THE MIRROR (section 1.8), read in the website's
  `tools/mirror_objects.py`: REPLACED is name, horizons_id, id_type
  (line 242); INSERTED begins description, info_url, period (line
  243); parent and canonical_center are in neither. As the record says,
  but for point 3.
- THE WHITE SQUARE: `interactive.html` line 4724, "square-open", size
  7, white. As the record says.
- NEPTUNE'S FOLD (section 0): the website's two nights after 768d1c98
  (b20f86c, Dec 7, 16:03 Chicago; a0505f3, 20:18) carry no "NOT YET ON
  THE WEBSITE" in their titles; the second's record is clean with
  nothing held. The orrery's f1ed04e was read clean this afternoon.
- THE BRIEF'S TWELVE DECISIONS are each covered by a ruling.
- RULINGS 10 TO 12 were put before provenance-discipline was read (the
  record's own list of skills). Read here against the standing
  rulings they fall under (the source rule of Dec 1; four figures as
  the fallback, Nov 28; three figures for a period as a fallback and
  not a ceiling, Dec 4, 15:38): they agree.

## The points, for the record before Part 3

1. PLUTO'S PERIOD WOULD EXPORT AS 248 YEARS. The build list says each
   of the six keys gets "the period by `once_around.py` around '@9'".
   Two things in the code say otherwise.
   - `export_objects.py`, `period_block` (line 628), reads the stored
     record under the PLAIN name (line 635, `cache.get(name)`). In
     `data/osculating_cache.json` the plain 'Pluto' is the orbit around
     the Sun: 90,578 days, centre '@0'. The record around the
     barycentre is under 'Pluto@9', which `period_block` does not read.
   - `once_around.py` measures entries of type 'satellite' (its
     docstring, WHICH BODIES, lines 60 to 68). Pluto is 'orbital';
     'Pluto@9' holds no once-around measure today.
   So a keyed `pluto` exports 247.99 years, the mirror inserts it, and
   Pluto's live box prints the period ruling 4 says stays on the Pluto
   system row. The orrery's own Sun-centred Pluto needs the plain
   record as it is. OWED IN THE RECORD: how the export gives `pluto`
   its period around '@9' and how Pluto comes to be measured once
   around, with a check in `test_objects_export.py` and a planted
   fault. The same reading for the five moons: the plain 'Charon',
   'Styx', 'Nix', 'Kerberos' and 'Hydra' are today orbits around '@999'
   with no period record (fetched Jan 31), so the record says that the
   default's change refetches each plain entry around '@9', and that
   the old entries leave the store: those five plain ones, 'Charon@999',
   'Styx@999', 'Nix@999', 'Kerberos@999', 'Hydra@999', and the second
   measure "Charon around Pluto" that `once_around.py`'s docstring
   keeps. Part 3's report shows each plain entry's centre after the
   run.
2. THE FIRST NIGHT CHANGES TWO LIVE BOXES. The record says the night
   "mirrors Pluto's and Charon's new words and periods into their
   served entries at once." In every fold before this one the first
   half alone changed nothing a visitor reads. Here Pluto's and
   Charon's boxes gain their words and their period on the night after
   the orrery's push, before any website build and before a phone
   look. Not a fault, and the words are ruled; it is Tony's to know.
   OWED: Part 3's report prints both boxes as the page will show them,
   worked from the export it wrote (a draft is tested before he sees
   it, Dec 1, L-566); and his run order gains a phone look at Pluto's
   and Charon's boxes after that night.
3. THE ID_TYPE CARE IS MISTAKEN, AND IS DROPPED. Section 1.8 says the
   keyed Pluto must carry 'majorbody' "or the mirror replaces it", and
   the session's report told Tony the same. The mirror skips a blank:
   `mirror_objects.py` lines 26 to 29, "A blank in the orrery is not a
   value: the planets leave it blank there and say "majorbody" here",
   and lines 484 and 485, where a None id_type is passed over. Mars,
   Jupiter and Neptune each write `'id_type': None`
   (`celestial_objects.py` lines 188, 193, 265). So Pluto's entry keeps
   its id_type as the planets do, and the website keeps 'majorbody'.
   Changing it would change how the orrery asks JPL for Pluto, for no
   gain. Section 3's "`pluto` (id_type 'majorbody')" is corrected.
4. RULING 11 NEEDS THE SKILL AND THE CODE'S CAP CHANGED, and the build
   list names neither. horizons-orbital-mechanics 1.23 says a moon's
   once-around period prints "at most three" figures (lines 13 and
   341, "Tony, Dec 4, 2026: a visitor reads three"), and
   `orbital_period.py` line 903 has `VISITOR_PERIOD_FIGURES = 3`. A
   session reading the skill whole meets that sentence against ruling
   11, and a later one would put three back. OWED IN PART 3: three made
   the fallback in the code, with more figures only where a stored
   source earns them; the paper's five mean-motion uncertainties as
   rows of `constants_new.py`, each with its Source line and the
   paper's caution, each figure shown to Tony before it is stored;
   Pluto's row saying it takes Charon's, since the two circle as one
   pair and the paper gives none for Pluto; the skill's next version
   with the rewording owed since Dec 4 (L-536) and the sentence owed
   on L-564 (a planet and its barycentre asked as a pair from one
   file); Tony reinstalls it. The website prints the export's count
   (`documentation/smoke_solar_system_figures.js`, line 63), so
   nothing there holds three.
5. "THE PERIOD FROM WHAT JPL SERVED" (ruling 13, last line) must mean
   the once-around period. JPL's fitted period for the orbit of the
   moment is 2 to 3 percent long for the four small moons (the
   worksheet's `fitted_days`): Styx 20.60 against 20.16 once around,
   Nix 25.66 against 24.85, Kerberos 32.82 against 32.17, Hydra 38.89
   against 38.20. A hover printing the fitted figure would stand
   beside a box printing the other. The record says which, and
   `test_orbit_markers.py` or the hover's own check holds it.
6. RULINGS 13 AND 14 MEET AT THE CENTRE MENU. L-509's map marks the
   menu's 'Pluto' entry as part of the Pluto-centred view, and leaves
   unmarked "Pluto as the centre of its own interior and atmosphere,
   which the ruling did not name". Ruling 13 removes the nine places;
   ruling 14 keeps Pluto's six shells in the orrery. The record does
   not say where those shells are drawn once the moons' view is the
   barycentre's, or what the moons do if 'Pluto' stays a centre for
   its shells. OWED: before the menu's entry is touched, Part 3 reads
   and reports where Pluto's shells draw in the barycentre view (they
   belong on Pluto, 2,131 km from the centre, not at the empty point),
   and Tony's look gains Pluto's shells. If the shells can only be
   drawn at a view's centre, that is a question for Tony, not a
   build choice. The nine places are also owed BY NAME, each with
   today's line and whether it runs: the record gives the counts
   ("eight run, one is in effect unreachable") and says the
   unreachable one was not re-traced (A Report Names Its Items; the
   brief's step 11).
7. SMALLER, each a sentence in the record or a step in Part 3.
   - The span "1800 to 2199" is not in the filed survey output, which
     holds each body's solution and no span. Say where it was read, or
     file the reading. "No moon on a prediction" rests on it.
   - The PLU060 pole has a rate. The worksheet used its value at the
     date (133.0083, -6.2449), the table in 1.5 prints the J2000
     figure with the rate. Which is stored as the moons' plane is said,
     and shown to Tony with the others (ruling 8's own condition).
   - The spin label (ruling 7) is worked out from the spin's
     direction, the stored pole taken with `planet_spin_sense`, not
     from the pole alone. For Pluto the two agree; for Venus and
     Uranus, the class row, they do not, and one function should serve
     all three.
   - Ruling 9's second sentence, "Each spins in step with that
     circling, so the two always keep the same faces turned toward each
     other", is a fact with no source named. It is read on NASA's page
     with the six sentences, or it goes, as the record already says of
     Pluto's radius.
   - Three wordings now name the centre: "their center of mass
     (barycenter)" in the boxes, "the center of mass of Pluto and
     Charon" in the distance lines, and "the Pluto-Charon center of
     mass" in `orbital_period.py`'s `CENTRE_LABELS` (the row '9'),
     which the period's sentence prints. The record says which the
     period's sentence uses, in ruling 5's words.

## For Tony

- THE TALK'S WORDS. The session's context was compacted once, during
  Decision 7, and rulings 1 to 7 are quoted from its notes. Your run
  record does not hold the talk. Section 2 of the design record is
  short; a reading of it by you is the only check there is that each
  quote is yours.
- RULING 11, as you ruled it, B: until the other moons' papers are
  read, Charon will print 6.387222 days while the Moon prints 27.3 and
  Triton 5.88. That is the class row's debt, and it will show.

## Not verified by this review

- NAIF's `plu060.cmt` could not be read from this session (it came
  back unreadable): the PLU060 pole and its rate, "DE440", and the
  span are the record's.
- The 2024 paper was not opened: the quoted Section 3.5 is the
  record's. Whether its mean-motion uncertainties already carry the
  factor of two its Section 3.2 gives the masses was not read.
- The first-leg figure, 0.000 km, was read in the worksheet, not asked
  of JPL again.
- No script was run again; no walk, no maintenance run; nothing was
  looked at on a page.
- L-509's nine places were not traced, and the Pluto branches of
  `idealized_orbits.py` were not run.
- How the osculating cache treats a plain entry whose stored centre
  differs from the centre now asked for (point 1) was not read.
- The installed skills against the repository's: compared this
  afternoon at 7302b783, 12 of 12 equal; no file under `skills/` has
  changed since.

## The ledger and Where We Are

Not edited by this session: a Code session was open in the orrery
folder. Owed at the next coordinating write, by item: L-558 (Tony's
ruling of Dec 7, 16:03, the fifteen rulings by pointer to the record,
Neptune's fold done by its nights, this review); L-150 (closes with
the fold, ruling 15); L-509 (its second case ruled out, Dec 7); L-564
(Pluto read, ruling 12); L-566 (the center-of-mass words, ruling 5);
L-574 (the moons' line for a double system, ruling 9); L-536 (ruling
11, and the skill's rewording now needed, point 4); the record's four
class rows; and one line that the website's `INTERACTIVE_AS_BUILT.md`
still says "by its far end" (the Part 5 handoff), which is on no item
yet. Where We Are still names Pluto's brief as the next step.

## Starter prompt: Part 3, a new Code session

    This is a Code session in the orrery repository,
    palomas_orrery_for_github: Part 3 of Pluto's fold (L-558), the
    orrery's half.

    Start from documentation/WHERE_WE_ARE.md. Then read, whole:
    documentation/DESIGN_L558_pluto_fold_20261207.md,
    documentation/REVIEW_L558_pluto_design_record_20261207.md, and
    Parts 3 to 5 of documentation/COORD_L558_pluto_fold_brief_20261207.md.

    First the session-start gates: both HEADs, git status in both
    folders, and the skills you read.

    Then answer the review's seven points in the design record, as a
    new section, reading the code each one names. Put to me, one at a
    time and in plain words, any that needs my ruling. STOP there, and
    change no code before I say so.

    Then Part 3, when I say: map first, then the build, the scanner
    and the maintenance run whole. STOP with your report, the two
    boxes' text for Pluto and Charon as the page will print them, and
    my look list.

Review written December 7, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
