<!-- Doc-Kind: hand | Coordinating review of Part 3 of Pluto's fold (L-558), the orrery's half as pushed, Dec 7 2026, late (Claude Fable 5.2): the export and the stored records read at the pushed commit, Tony's four saved plots read by script against his look; the cause of Styx's "21 days", Tony's ruling at his look that the Pluto-centred view draws the moons' orbits, four smaller points, and a prompt for the fix. No code. -->
# Review: Pluto's fold, Part 3 as pushed (L-558 (the folds after Mars))

Built on orrery 75a7618e16d90d83ba46dd19f101edf5a3a83865 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website b306cfec2c3bdae619558696372c58d72130a652 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-07, 23:40 Chicago, from GitHub. No night
had committed on either since Tony's push of 23:12. Every line number
below is that of these commits.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: the coordinating session of Dec 7 (zero code), Claude Fable
5.2. Read: the design record's sections 4 and 5, the export and the
stored orbits at the pushed commit, and three of the four plots Tony
saved after his push, each read by a script: the barycentre view
(`solar_system_20261208_0516_pluto_system.html`), the Pluto-centred
view (`..._pluto_centered_system.html`) and the animation
(`Pluto_system_animation_20261208_0516.html`). Tony's look is in his
run record, `WHERE_WE_ARE_12-5-26_2233_run_record.md`.

THE VERDICT. What the website will read is right. Two things in the
orrery are not: a small moon's period in the barycentre view (point 1,
a fault), and the Pluto-centred view, which Tony ruled on at his look
(point 2). Neither reaches the website.

## What was checked, and holds

- THE EXPORT, `data/objects_export.json`, 149 objects. All six keys
  are there, each period taken around '@9', "the center of mass of
  Pluto and Charon", with its once-around figure: pluto 6.387222,
  charon 6.387222, styx 20.1619, nix 24.8547, kerberos 32.1680, hydra
  38.2020. Pluto's and Charon's words are the ruled ones. Pluto's
  id_type is blank. So the website's next night gives Pluto's and
  Charon's boxes their words and 6.387222 days, as the build session's
  two boxes show, and names the four small moons as not yet there.
- THE STORED ORBITS, `data/osculating_cache.json`: no '@999' record is
  left; the five plain moon records are around '@9', fetched Dec 8,
  each with its measure; 'Pluto@9' is measured, 80 trips; the plain
  'Pluto' is still the orbit around the Sun.
- SECTION 4 answers all seven points of the design record's review,
  each from code it names, and point 6 was put to Tony and ruled.
- THE BARYCENTRE VIEW, from the plot: the white open square at the
  centre; Pluto's mark 2,132 km from it, with Pluto's shells on Pluto
  (the core's middle 20 km from the mark); six paths and six dashed
  orbits; the frame reaches 78,332 km from the centre.
- THE ANIMATION, from the plot: one barycentre mark, and it is the
  Pluto-Charon Barycenter itself, which Tony ticked: it moves through
  the 29 frames and has its own path, 2,132 km from Pluto. The extra
  mark the old Pluto view added is gone (`palomas_orrery.py`, the
  REMOVED note at line 8086). This answers the look's item 7.
- THE PLUTO-CENTRED VIEW, from the plot: the five moons' paths are
  drawn from JPL's places (51 points each), Styx's hover prints
  "20.1619 days", and the one legend line is there.

## The points

1. STYX'S "21 DAYS" IS A FAULT, AND ITS CAUSE IS ONE BODY STORED TWICE.
   - WHAT THE PLOT PRINTS, barycentre view, Styx's hover: "Orbital
     period: 21 days / Around the center of mass of Pluto and Charon,
     from JPL Horizons, fetched 2026-12-08 UTC. / JPL gives no
     uncertainty for this period, so only the digits that stay the
     same over a year are shown." That is JPL's fitted period for the
     orbit of the moment, at two figures (the pushed store's plain
     record has 20.75 days). The time once around is 20.1619 days. In the Pluto-centred view
     the same moon's hover prints 20.1619.
   - WHY. Each small moon has two records around the one centre: the
     plain 'Styx', which holds the measure, and the view's own
     'Styx@9'. `orbital_period._cache_entry_for` (line 685) lets the
     view's record yield to the plain one only while the view's record
     has no period. At the pushed commit 'Styx@9', 'Nix@9',
     'Kerberos@9' and 'Hydra@9' were the May 21 records, elements
     only, so the pre-test passed. Tony's first plot renewed them, as
     section 5 said it would ("SEEN AND LEFT"), each now with a
     fetched period and no measure, so the yield stopped.
   - THE CHECK DID NOT COVER THE FOUR. Section 4's point 5 promised
     the hover check for "each of the six bodies"; the build's report
     says it was extended "to Pluto and Charon", and
     `test_once_around.py` names the four small moons only in its
     table of uncertainty rows. The report told Tony Styx's period
     "should read 20.1619 days"; that was not tested in the state his
     plot would make.
   - OWED: one record for one body and centre, or the measure carried
     onto every record of the pair whenever one is fetched; the
     build session chooses and says which. The fitted period is never
     printed for any of the six, in the object's hover or the orbit's.
     The check covers all six, in both views, AFTER the view's
     records have been renewed, with a planted fault (the view's
     record given a fetched period and no measure) that must fail.
2. THE PLUTO-CENTRED VIEW DRAWS THE MOONS' ORBITS. TONY'S RULING at
   his look, in his run record: "removing the orbits from a pluto
   center is not correct because we draw "distorted" orbits for many
   centers that are not orbital centers. for example, we can draw the
   sun from an earth center, etc." It replaces the second half of "A,
   keep Pluto" (Dec 7, 21:21) and his words of Nov 6 on L-509, "we
   don't need this option". The first ruling of the day stands for
   everything a visitor reads: the moons circle the barycentre, and
   the period, the export and the website take that centre.
   - WHAT THE VIEW DRAWS TODAY: the moons' paths, yes; their dashed
     orbits, no; five "Keplerian Perihadion" marks, one a moon, for
     orbits that are not drawn (the same five in the animation); the
     barycentre's own path as a single point in the still plot.
   - OWED: centred on Pluto, each moon's orbit drawn again, from the
     elements JPL gives around Pluto's centre ('@999'), fetched and
     never typed: `BINARY_PARAMS` and its typed angles stay removed,
     and a moon JPL does not answer for draws no orbit and says so
     (Graceful Fallback). Those records are the view's own
     ('<moon>@999'); the plain records stay around '@9'. The legend
     line goes. Each of the five periapsis marks sits on the orbit it
     belongs to, worked from the same elements. The period line stays
     the once-around figure around the center of mass. The two
     barycentre marks (places 3 and 8 of section 4) stay removed: the
     barycentre is a body the user ticks. The session says what the
     watch on "Charon from Pluto" does now.
   - ONE SENTENCE for the orbit's hover in that view: "Drawn as seen
     from Pluto's center. The moons circle the center of mass of Pluto
     and Charon, so this orbit looks stretched here; the Pluto-Charon
     Barycenter view shows its true shape." RULED Dec 8, 08:52. Asked
     whether he wanted that line or the orbits with no extra words,
     Tony: "yes, that would be helpful." It is written as it stands.
     AMENDED Dec 8: this item alone, and the prompt's line on it; the
     review as pushed at bcb100c said "not written until he says".
   - L-509 (obsolete code): its second case is withdrawn as obsolete.
     What stays removed from it, and why, is said in its note.
3. THE FRAME, recorded and not chased. With the same shells ticked,
   the Pluto-centred plot reaches 0.048 au from its centre, which is
   Pluto's Hill sphere (5,990,220 km) plus 20 percent, and the
   barycentre plot reaches 0.00052 au, Hydra's reach plus 20 percent,
   the Hill sphere outside it. Whether a shell of a body that is not the centre sets
   the frame is one line for the ledger.
4. THREE SIGMA. Section 5 says the paper's rows are "used at three
   sigma". Ruling 11, as recorded, names the paper's uncertainty, and
   section 4 said each figure would be shown to Tony before it was
   stored. The printed periods are the same either way, and three
   sigma is the PLU060 distance row's own habit. The record says so
   under ruling 11, and Tony is told.
5. CHARON'S OWN ERROR MOVES. Its measure's error was 2.5e-7 days in
   Part 1, 2.9e-7 at Part 3's first measure and 3.2e-7 at its second,
   all on Dec 7. The print's last place is 1e-6, so 6.387222 holds
   today. One more case for L-576 (a check close to its limit).

## Not verified by this review

- The fourth plot, New Horizons' flyby of 2015, was not opened; Tony's
  look calls it correct.
- No code was run and no test run again: "13 of 13", "25 of 25" and
  "41 of 42" are the build session's.
- The orbit drawer's hover code was not traced; point 1's cause is
  read from `_cache_entry_for`, the two plots and the store.
- Where the five "Perihadion" marks are made, and around which centre
  their elements are taken, was not traced.
- The website's night on 75a7618e had not run; Tony's phone look at
  Pluto's and Charon's boxes waits for it.
- Tony's folders were not read: his plots were made after his commit,
  so his store now differs from the pushed one in the records his
  plots renewed.

## The ledger and Where We Are

Not edited by this session: the Part 3 Code session is open in the
orrery folder and wrote both tonight. Owed with the fix: L-558 (Tony's
look and its ruling, this review); L-509 (point 2); L-576 (point 5);
one line for point 3.

## Prompt: for the Part 3 Code session, still open

    Read documentation/REVIEW_L558_pluto_part3_build_20261207.md
    whole, and my look in my run record.

    First record both HEADs and git status in both folders, and pull
    if a night has committed.

    Then fix points 1 and 2 in the orrery, map first. The hover
    sentence of point 2 is ruled; write it as it stands. Answer
    points 3 to 5 in the design record.

    Before your report, draw both views yourself the way I do: plot
    the barycentre view once so its records renew, then read all six
    hovers in both views from the saved plots. The checks cover all
    six moons, each with a planted fault. Then the maintenance run
    whole.

    STOP with your report, the six periods as each view prints them,
    and my look list.

Review written December 7, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
