<!-- Doc-Kind: hand | Review of Uranus's design record (L-558) and its two findings on L-564, before Part 3 builds, by the coordinating session of Dec 4 2026, still open (Claude Fable 5.2): what was checked and how, what could not be, the points to settle before the orrery half is built, the seven questions Tony set answered in order, and what the close owes the ledger. No code. -->
# Review: Uranus's design record, before Part 3 (L-558 (the folds after Mars))

Built on orrery 364dda5a5ba5168033e86ca746d3e96f0bbddefb at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 68aa8f6b3260f3b8f1b376db438d223aa4f7ec45 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-05, 16:53 Chicago. Tony's orrery folder
points at the same orrery commit.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Reviewed, each read whole from Tony's folder, none on GitHub:
`documentation/DESIGN_L558_uranus_fold_20261205.md` (26,189 bytes),
`documentation/FINDING_L564_uranus_itself_ura184_20261205.md` (10,033)
and `documentation/FINDING_L564_saturn_itself_sat441l_20261205.md`
(7,612). Against, each equal in the folder and on GitHub:
`documentation/COORD_L558_uranus_fold_brief_20261204.md`,
`documentation/FINDING_L564_jupiter_itself_jup365_20261202.md` and
`documentation/REVIEW_L558_saturn_design_record_20261203.md`. Of the
eleven worksheet files of Dec 5, the six output files were opened and
compared with the record's and the findings' figures, and two scripts
were read in part (the planes' and the barycenter's); Saturn's GM file
and the other two scripts were not. Written by a coordinating session
(zero code), Claude Fable 5.2, linked to the folder with no shell on
it.

THE SKILLS: all 12 installed copies equal the repository's at 364dda5a,
compared at 16:53. Read in full: provenance-discipline ("Skill version:
2.43 | 2026-12-01"), and of its `references/figures.md` the part named
The ceiling, with the Report test; ledger-and-session-records ("Skill
version: 1.25 | 2026-11-25"), loaded whole when this session began on
Dec 4 and equal now. Read in part: horizons-orbital-mechanics ("Skill
version: 1.23 | 2026-12-04"), its sections A Period Depends on Its
Centre, A Moon's Period Is the Time Once Around and Query Mechanics.

## Verdict

The record is careful and Part 3 can build once points 1 to 7 below
are settled. Point 1 needs Tony's word and changes what five boxes
print. Point 2 corrects an answer he was given. Point 7: the new
class's one number is not in any filed measure. Every decision the
brief listed has a ruling, and no two rulings contradict each other.

## Not checked, and why

- TONY'S WORDS AFTER 15:08. His run record copy
  (`WHERE_WE_ARE_12-5-26_1443_run_record.md`, the same in the folder
  and on GitHub) ends at "all seven". The quotes of 15:31 ("B so we can
  check the new pole figures"), 15:35, 15:48 and 15:57 ("A"), 16:00,
  16:08 ("Approved as recommended"), 16:24, 16:28 and 16:35 ("Yes")
  could not be compared with what he typed. He checks those himself.
- JACOBSON AND PARK (2025). The journal's page refuses the web tool
  ("robots_disallowed"). Read here only as search excerpts: its title
  and authors as an index prints them, "The Orbits of Uranus, Its
  Satellites and Rings, the Gravity Field of the Uranian System, and
  the Orientation of the Poles of Uranus and Its Satellites", Robert A.
  Jacobson and Ryan S. Park, AJ 169, no. 2, p. 65; and JPL's file list,
  which shows URA182 with reference 45 and the span 1550-01-10 to
  2650-01-03, and URA184 as M. Brozovic (2025), a personal
  communication. Table 7, Figure 4 and the pole equation were not seen.
- The IAU's report, NAIF's files, NASA's pages: not opened. Nothing was
  asked of JPL, and nothing was run on Tony's computer.

## Checked, and how

- THE TABLES AGAINST THE WORKSHEETS. The slip table, the plane table
  and the once-around table equal the three output files, figure for
  figure. The survey file holds 32 answers: 8 `ura184_merged`, and the
  24 served moons as the record groups them.
- THE REPORT TEST, worked again from the skill's words (a place is
  kept while the uncertainty is nearer, on a log scale, to half a unit
  of it; a tie goes coarser). The seven "earned by its halves" periods
  are right. For Uranus itself, 10,000 km is the place for any figure
  from 1,581 to 15,811 km, and 4,100 km sits 2.6 and 3.9 times from the
  two ends, as the finding says.
- THE FINDINGS' ARITHMETIC. One milliarcsecond at 18.457 au is 13.39
  km; the three components, tripled, combine to about 1,365 km; the
  offset vector's printed components give its printed length, 1,232.26
  km; Titan's share times its distance is 285.5 km. The second leg's
  figures equal the two output files: Uranus's centre 38.3359 km
  served and 38.3373 worked out, 1.53 m apart, and 3.07 m a day on;
  Saturn's 274.8131 both ways, 0.01 m apart; the masses at three sigma
  1.13 km for Uranus and 1.7 m for Saturn.
- THE CODE THE RECORD CITES, read at 364dda5a: the hover lines 1675 and
  1676 and the comment at 1664; line 736 reading
  `planet_poles['Uranus']`; the header at `constants_new.py` line 5648;
  each function in the L-509 list at the line given, and what calls it.
  The two Uranus test functions are named only inside their own error
  messages. `TOLERANCE_DEG` in `test_retrograde.py` is 1.5.
- JPL'S DESCRIPTION OF DE440, in Tony's `papers/JUP365 Satellite
  Ephemeris with Jupiter barycenter.txt`, lines 212 to 220: it names
  Jupiter, Saturn and Pluto as improved on DE430 and does not name
  Uranus. The rows' header in `constants_new.py` already says DE440
  "left Uranus and Neptune consistent with DE430".

## To settle before Part 3

1. THE FIVE ROWS' EXTRA PLACE (Tony's word). Item 3 works each row "as
   saved for Saturn": the radial figure tripled, the Report test, and
   "one place coarser by Tony's Titan reason". That reason, as the
   rows' header in `constants_new.py` quotes it, is a fact about
   Saturn's paper: "the paper's own Figure 14 shows its ephemeris
   differing from an independent one by several times the table's
   figure". The record shows nothing of the kind in the Uranus paper.
   Step 4 of Finding a body's evidence needs "the authors scaling their
   own figures, or a shown comparison that differs by more", and the
   reason goes on the row; written there, Saturn's reason would be a
   citation that is not true. A second departure, in the same
   direction: step 2 takes a figure "as stated where it gives none",
   and Table 7 states no sigma, yet the figures are tripled as
   Saturn's stated one-sigma figures were.

       Moon      R, km   as stated   tripled   with the extra place
       Miranda   11      10 km       100 km    1,000 km
       Ariel     19      100 km      100 km    1,000 km
       Umbriel   29      100 km      100 km    1,000 km
       Titania   44      100 km      100 km    1,000 km
       Oberon    44      100 km      100 km    1,000 km

   The page's own miss in distance, two days on (section 1.1: 50, 42,
   59, 90 and 150 km), reports to 100 km for all five, so nothing finer
   than 100 km would print either way. This session's lean: the rows at
   100 km, each saying that Table 7 names no sigma and is read as one
   sigma and tripled; the extra place only if the Code session finds in
   the paper a comparison like Saturn's Figure 14, quoted on the row.
   At 100 km a box prints four figures; at 1,000 km, three, one fewer
   than Portia and Mab on the fallback. Also to say on each row: what
   Table 7's growth column applies to, and whether R is the figure for
   2025 or the largest over 2025 to 2075 (Saturn's rows took the larger
   of two columns).
2. "NO MOON DRAWS AN ANALYTICAL ORBIT TODAY" IS NOT RIGHT (a correction
   owed to Tony). Item 6's check found every live moon in a branch
   named osculating. Inside those branches, typed elements are still
   drawn:
   - BY DESIGN, for three moons: `plot_tno_satellite_orbit`
     (`idealized_orbits.py`, line 2225) forces `planetary_params` for
     MK2, Xiangliu and Vanth, with the cache skipped, and the hover
     calls the orbit "Analytical".
   - AS A FALLBACK when the stored orbits lack a moon: Jupiter's
     function (line 1313, which the record names), the Pluto
     barycentre's (line 2035) and the far moons' (line 2281).
   So Tony's question of 16:00, whether the analytical orbits can go,
   has a different answer for these: they are what three moons draw,
   and they belong with L-549 (four moons JPL cannot place) and L-512
   (fallbacks when JPL cannot answer), not with L-509 (obsolete code).
   The line between "remove now" and "record" stands as ruled (question
   5 below).
3. THE WORD "INFERRED" MUST LEAVE EVERY PLACE, OR STAY IN EVERY PLACE.
   Item 4 rules the five large moons' plane cited, "NOT called
   inferred". Part 3 lists two comments in `retrograde.py` (lines 108
   and 32). It does not list the others that say the end is an
   inference: the same docstring's body (lines 32 to 46, "an inference,
   not a JPL statement"), check 5's own passing message in
   `test_retrograde.py` ("the end opposite IAU north, inferred, holds")
   and its comment, and the note above `planet_spin_sense` in
   `constants_new.py`, which says the stored pole is 0.14 degrees from
   NAIF's and will be false once the figures are corrected. One
   wording, in all of them, in the same build.
4. TWO FIGURES FOR ONE AXIS. After Part 3 the store holds Uranus's pole
   twice: `planet_poles` (the IAU's, 257.311 and -15.175) and the five
   moons' plane (Jacobson and Park's, 77.311258 and +15.171977), 0.003
   degrees apart once one is turned over. Both are sourced and both are
   ruled. Each row says the other exists, why there are two, and how
   far apart they are, so that no later session reads the gap as drift
   and joins them. The moons' figures were "read from the equation's
   image": the `# Read:` line says so, and names the kernel's figures
   (77.31186, 15.17140), under 0.001 degrees away, as a second reading.
5. URANUS'S NOTE, AND WHAT A VISITOR'S CITATION RESTS ON (Tony's word,
   after point 1). Jupiter and Saturn ride DE441's barycenter, the
   header's own case, and a note is the whole of it. Uranus is
   different in kind: the served barycenter is DE442's, and the visitor
   still reads the 2014 report on DE430 as the source of the row. Two
   supports exist, and the note carries both: the chain (DE440 left
   Uranus consistent with DE430, the header's words; DE442 is "an
   update of that in ephemeris DE440", the paper's abstract as the
   finding quotes it), and Figure 4 read by eye, marked so. Whether the
   2025 paper also joins what a visitor can open for Uranus is his;
   the row is shared with Neptune and Pluto, so a line added to its
   `# Source:` would show under all three.
6. JUPITER'S CHECK HAS NO FILE. Saturn's and Uranus's notes will each
   cite a script and its output in `documentation/worksheets/`.
   Jupiter's check of Dec 2 was made through a web tool and exists only
   as that finding's table. Part 3 runs the same script for Jupiter and
   files the output, so the three notes stand on the same footing; and
   it shows that `data/constants_export.json` does not change for the
   two rows, since a note is not what a visitor reads.
7. THE FIRST LEG HAS NO FILE EITHER. The filed script,
   `measure_L564_planet_from_barycenter_20261205.py`, asks the planet
   from its barycenter and the moons from the planet. Nothing in it,
   and nothing in its two output files, asks the planet or its
   barycenter from the Sun. So the figure the new class rests on, the
   served barycenter 1,232 km from DE441's, with its vector, and
   Saturn's "0.000 km", exist only as the findings' text. Part 3 adds
   the two questions to the script and files the output, before the
   class goes to the ledger or a skill.

## The seven questions, in order

1. THE RULINGS AGAINST EACH OTHER AND THE BRIEF. No contradiction
   found. Decision 4 is better than the brief's "inferred": the paper
   on the solution JPL's table names gives the pole at that end, so
   the end is cited; that JPL's table means that pole stays a reading,
   and the comment item 4 drafts says so honestly (the chain, then the
   measure). Decision 3 is point 1. Two smaller frictions: item 2 calls
   the orrery look "the check on the new pole" after saying no eye sees
   0.14 degrees, so the look checks that nothing turned over and the
   measure checks the figures; and item 3's table prints by JPL's
   rounded mean distances (Titania 0.4363) where section 1.1 gives
   436,402 km (0.4364).
2. DECISION 7'S WIDER SCOPE. Sound. The readings are done, the three
   notes are comments on two rows and their header in a file Part 3
   already opens, Tony ruled it, and it closes three of the six bodies
   L-564 lists. With points 5 and 6, and named apart in the report.
3. FIGURE 4 BY EYE, against steps 2 to 7. It holds. Step 2: formal one
   sigma, taken at three. Step 3: 10,000 km, margins as checked above;
   the distance alone (range, 260 km) gives 2,340 km and the same
   place. Step 4: the authors ask for their figures to be tripled; the
   finding applies the factor, where the step's letter takes the next
   coarser place. Worked the letter's way, the formal figure at three
   sigma is about 1,360 km, which reports to 1,000 km, and one place
   coarser is 10,000 km: the same row by both routes. The note says
   which was used. Step 5 is not stated and should be: JPL's own
   authors on JPL's own ephemeris. Step 6: by eye, said. Step 7: the
   first case, with the chain of point 5 beside it. Three things for
   the note: whether Figure 4's axis is linear or logarithmic, since a
   factor of 3.9 is a small slip on a log axis; that the figure was
   read at one date and the row serves every date shown; and the
   finding's label "step 3" on fitting the distance, which is step 1.
4. THE NEW CLASS. Recorded in the right words, and the finding names
   the cause from NAIF's own notes; its number is not yet filed (point
   7). It belongs in two places. On L-564, as the first step of each reading still owed
   (Mars, Neptune, Pluto from the Sun): which barycenter does the moon
   file carry. And in horizons-orbital-mechanics, under Which Record
   Serves a Body, at that skill's next version: a planet and its
   barycenter are asked as a pair from one file, never as two answers
   subtracted. Where to look first is Pluto, not Uranus: the
   Pluto-Charon barycentre (9) is drawn in both instruments and
   Pluto's period is asked of it, while 999 comes from `plu060_merged`.
5. OBSOLETE CODE. The line is right. The two Uranus test functions go
   now: one reads the row this fold corrects, and nothing calls either.
   The rest touches other planets and is recorded, one class. Two
   repairs to the record's list: `calculate_mars`, `_jupiter` and
   `_saturn_satellite_elements` are defined at lines 422, 478 and 534
   (3623, 3673 and 3744 are where they are called); and the fallbacks
   to typed elements are not obsolete code (point 2).
6. "SAID TO TONY AND CORRECTED" IS NOT COMPLETE. Three things the Part
   1 report told him (his run record, 15:08) changed in Part 2 and are
   not in the section: "which end of the axis is used is inferred from
   this measure; JPL doesn't state it" (item 4: JPL's paper gives it);
   "JPL doesn't say what the 'merged' file holds for the five large
   moons" (item 3: NAIF's notes do); and "Uranus's own pole fits four
   of the five better than the figures stored today", which is true of
   which angle is smaller and not of which is nearer JPL's table (two
   of five). With point 2's, four to add. The one the section says is
   still owed: the row Jupiter and Saturn share is 100 km, not 10,000.
7. WHAT PART 3 WOULD TRIP ON, beyond points 1 to 6:
   - "Agrees with JPL's table" is held to 1.5 degrees, which tells one
     end from the other and cannot tell the corrected pole from the
     stale one, 0.14 degrees away. If the comment says "within 0.1
     degrees", it is a dated measure: Oberon stood 0.09 from the table
     on Dec 5 (L-576 (a check close to its limit)).
   - The record names no skill change. If Part 3 writes the new class
     into horizons-orbital-mechanics, "at most three" is reworded in
     the same version (L-536), and a reinstall is owed.
   - The rows' `# Source:` lines need the paper's title and authors as
     printed (The Access Standard); the record gives neither.
   - What the website's night does with the first half alone is in the
     brief and not in the record: seven names in "NOT YET ON THE
     WEBSITE (7)", not red, as for Saturn's eleven. The builder's
     missing Uranus centre is reached only in Part 4.

## Smaller, for Part 3's report

- Horizons' header prints Ariel's GM as +- 1.40 where the paper's
  formal figure is 0.56. At that factor the masses move Uranus's centre
  under 3 km: nothing changes, and the note can say so.
- Portia's plane is named (its axis strays 0.61 degrees); the report
  says what the export carries for it.
- The token count, or the sizes read and written.

## For the ledger, at the coordinating session's close

- L-558: this review; points 1 and 5 with Tony's words when he rules.
- L-564: Saturn and Uranus read; the class of question 4 as the first
  step for Mars, Neptune and Pluto.
- L-509 (obsolete code): the record's class, with the three lines
  repaired. L-549 and L-512: point 2's two kinds.
- L-577 (moons on a prediction): the survey is done, 24 moons, three
  past their span.
- L-051 and L-322's class: Uranus's figures confirmed from the IAU's
  report by the Code session, to be corrected in Part 3.

Review written December 5, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
