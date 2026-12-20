<!-- Doc-Kind: hand | Report of Part B's Part 1 of the L-597 build brief of Dec 20, 2026 (the tall boxes): every row's box measured on a scratch copy of the website, the boxes over the small phone's band by class, a proposed cut for each class, and the stops for Tony. Nothing built. -->
# Report: L-597 (a press opens the words), Part B, Part 1: the tall boxes

Built on website 18872863a4640def0ee58a6e031d5581fcab8f63 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main) and orrery 3a4aa940ffbf4da1ff72ab6768e85ec36b002505 at
https://github.com/tonylquintanilla/palomas_orrery (branch main), both
read live Dec 20, 2026, 16:0x Chicago and equal to Tony's folders; the
orrery folder also held the un-pushed close of Dec 20, 16:05, applied
by this session (below). Measured on a scratch copy of the website (the
folder copied without its git history into the session's scratch
space); nothing in either folder was edited but this file.

Written by a Code session (Claude Opus 5.5), Dec 20, 2026, for the brief
`documentation/COORD_L597_boxes_and_sentences_brief_20261220.md`, Part
B, Part 1. Read next by an Opus coordinating session, which brings the
cuts to Tony.

Skills read, the repository's copy: interactive-exhibit, "Skill
version: 1.56 | 2026-12-15", in the parts this job needs (Provenance is
part of the build; A room's three views; Only two tools write the
served config; Scene text is scenery; Phone first; Hover text is written
for the visitor); ledger-and-session-records, "Skill version: 1.26 |
2026-12-18", its header only (no record is closed by this session).

## The record edits, applied first

`git apply --check documentation/patch_L597_close_20261220.diff` printed
nothing; the patch was applied (five files: the ledger, Where We Are,
the brief, the handoff, the older three-sentences brief). Last lines:
`ledger_index.py --check`: "OK: 314 L-blocks parsed in the ledger, 279
in LEDGER_HISTORY.md, no consistency problems."; `doc_index.py --caps`:
"DOCUMENT CAPS: PASS -- 18 document(s) within their caps, 12 skill(s)
all listed".

A SLIP, AND ITS CHECK: this session ran `python ledger_index.py --help`
to read its options; the tool has no help and regenerated the ledger's
index in place. Read back: `LEDGER_CONSOLIDATED.md` is byte for byte
HEAD's copy with the patch's ledger edit applied (compared with line
endings made equal; `git diff --stat` shows only the patch's 22 added
lines). So no change came of it; it is named so the record holds it.

## How it was measured

- The Box fit walk as it stands (`python tools/headless/run_walk.py
  fit`, on the scratch copy): PASS, 830 checks, 812 boxes of the nine
  lines' own rows, the tallest 21 (the Sun's Corona); 27 other boxes over
  the band, named, the scene at 2026-12-20 22:10 UTC.
- A scratch walk on the same harness (`page_harness.js`, the real page
  and served files), not kept in either folder: it opens all fifteen
  places a visitor starts from (the Sun's room, the Earth room, the
  Solar System room as it opens, and the twelve scenes the front page's
  lines open: the seven planets, the belt, beyond Neptune, the Pluto
  system, the comets, the spacecraft), reads every row of the list, and
  wraps every box at 34 characters as the phone does: the box a tap on
  each marker opens and the box naming the row opens, with no view
  pressed and in each view.
- The same at three later minutes inside the served window (the scene
  made by `run_room_driver.py` at 2027-01-20 12:00, 2027-02-20 12:00
  and the window's last minute, 2027-03-18 16:42 UTC), and with every
  body held (the page's `?hold=` test word), today and on Jan 20.
- The band is 21 lines (`SUN_LABEL_BAND_LINES`, interactive.html).

## Findings

1. THE COUNT IS WHOLE, AND THE WALK SEES EVERY ROW. The room's list
   holds 209 body rows that open a box: 168 as it opens, and 41 more
   that a planet's or Earth's fold adds (Earth's 20 shells and guides,
   Jupiter's 8, Saturn's 8, the four other surfaces and Mercury's,
   Venus's and Mars's crusts). Every one opens a box; 15 group rows open
   none (a tap folds them). The walk measures every one of the 209 in
   its nine lines; there is no row it cannot measure. The front page's
   five other lines (the belt, beyond Neptune, the Pluto system, the
   comets, the spacecraft) list the same 168 rows with the same boxes,
   to the line: no box there that the nine do not show.

2. 27 BOXES ARE OVER THE BAND TODAY, ALL OUTSIDE THE NINE LINES' OWN
   ROWS, IN SIX CLASSES BY HOW THE BOX IS BUILT (lines, no view
   pressed):
   - A. A body on an orbit around the Sun (the page's compose loop,
     `interactive.html` near line 5403, distance, period and orbit
     lines), 8: Halley 30, Ikeya-Seki 29, the Pluto system 27, Bennu 25,
     Patroclus and Menoetius 22, Lemmon 22, MAPS 22, SWAN 22.
   - B1. A comet or a visitor on an open path (the same loop, its path
     branch), 13: 1I/'Oumuamua 29, 2I/Borisov 27, 3I/ATLAS 27, ATLAS
     (C/2024 G3) 23, Borisov (C/2025 V1) 23, C/2025 K1 23, C/2025 K1-B
     23, C/2025 K1-D 23, McNaught 23, PANSTARRS (C/2025 R3) 23,
     Tsuchinshan-ATLAS 23, West 23, Wierzchos 23.
   - B2. A spacecraft (the path branch), 1: Akatsuki 24.
   - C. A Lagrange point (`SolarSystemFigures.pointBox`), 2: Earth-Sun L2
     24, Earth-Sun L4 22.
   - D. A moon (`SolarSystemFigures.childBox`), 2: Pluto 24, Kerberos 23.
   - F. The belt's cloud (its row's words in the rooms section of
     `data/objects_config.json`), 1: 36, the tallest box of the room.

3. WHAT A STANDING RULING KEEPS IN THE BOX, by kind of line:
   - The sentence saying what four figures rest on, or that JPL states
     no accuracy: L-560 (a digit is earned), Tony, Nov 27, 20:36, "yes"
     to one sentence when the box shows fewer than four figures, and
     21:02, "let's go with this option and say so." (Halley, Ikeya-Seki,
     Bennu, the Lagrange points).
   - A held body's sentence: L-525 (hold the bad data), settled on his
     phone look of Nov 11 ("The hover is fine."), the hold "said only in
     the body's box".
   - A prediction's sentence: L-554, Tony, Nov 28, 10:58, "yes": a
     craft's box says so when JPL's path is a prediction, in JPL's own
     sentence. No box over the band carries one today.
   - A comet's JPL class: Dec 10, 15:41, "Closed and open with JPL
     classification in the information field." It was built as a
     bullet in the text box and in the i panel alike (the row's
     `class_about`, interactive.html near line 5411), on the lobby
     brief's reading "Each comet's box keeps its JPL class". Whether
     Tony's "information field" meant the box or the i panel was not
     asked of him; the cuts below keep it in the box.
   - Also placed in the box by a ruling, and touched by a cut below: the
     orbital period, "periods are basic data, for all bodies and should
     be part of the hover text" (Tony, Oct 11, L-431; the precedent of
     Pan, Prometheus, Pandora and Europa moved it to the i panel with
     his "Yes" of Dec 19, 22:57 and his Europa words of Dec 20, 10:01);
     a group's class sentence first in the box (L-443, his "Approved" of
     Oct 26; the skill's "A group's class is explained first"); the
     drawing caveats, kept in the twelve short boxes by his "Yes" of
     Dec 19, 22:57.
   - The sentence for a position past what the night checked ("The
     position shown was worked out from JPL's orbit dated ... outside
     that orbit's best-accuracy window"), built with L-557; no ruling of
     Tony's placing it was found; L-572 records its words as not plain.

4. THE PROPOSED CUTS, one class to a line, each Tony's (shown on the
   class's tallest box below):
   1. A, a body on an orbit: the orbital period and the orbit line
      (perihelion to aphelion) go to the i panel. Halley 30 to 18;
      every one of the class's 8 then fits today, the tallest 18.
   2. B1, a comet or visitor on an open path: the group's "Open orbit"
      sentence and the drawn-span sentence ("It is drawn from a year
      before its perihelion ... our choice for the picture") go to the
      i panel. 'Oumuamua 29 to 18, West 23 to 12. The group's sentence
      says what the JPL class sentence after it says again ("Hyperbolic:
      on an open path around the Sun, not a closed loop.").
   3. B2, a spacecraft: the sentence on the planets drawn where they are
      today ("Its path covers the mission's own dates ...") goes to the
      i panel. Akatsuki 24 to 18; for every craft, so ESCAPADE's 22 on
      a later date becomes 16.
   4. C, a Lagrange point: the description's first three sentences stay
      (JPL's name for the point, the barycenter, NASA's "tend to stay
      put"); the two later NASA quotations go to the i panel. L2 24 to
      13, L4 22 to 13.
   5. D, a moon: the period to the i panel, as Pan's. Pluto 24 to 17,
      Kerberos 23 to 15.
   6. F, the belt's cloud: it keeps what the cloud shows, that the dots
      are not asteroids, how near and far the belt reaches, and "Which
      asteroids to measure was our choice"; JPL's main-belt definition,
      the nine-tenths sentence and the 5,429 brightest go to the i
      panel. 36 to 17.
   Each fits the band TODAY. Item 5 below says what none of them fits.

5. BOXES THAT CHANGE BY THE DAY, AND A HELD BODY: TWO SENTENCES ADD SIX
   LINES EACH, AND NO CUT ABOVE FITS BOTH. Measured: on a date more
   than two days from the body's served orbit (a link that carries a
   date, `at=`, or a body whose orbit is old), every body on an orbit
   and every moon gains the past-the-check sentence, 6 lines (Halley 30
   to 36; Ganymede 20 to 26). A held body gains its held sentence, 6
   lines; both together, 12 (Halley 42). The other lines that change by
   the day change by one line at most (a distance's digits, a comet's
   "as far as" date: Wierzchos 23 to 24). After the cuts: Halley 18
   today, 24 held or on a later date, 30 both; Pluto 17, 23, 29. And
   the nine lines' own rows, which pass today, do not on a later date:
   Earth 26, Ganymede 26, Triton 26, Enceladus 25, Pan 22 (in its short
   box). Neither sentence can be moved without one of item 3's rulings.
   STOP: Tony's.

6. WHAT A NIGHT DOES WHEN ONE BOX CROSSES THE BAND: THE WHOLE NIGHT
   TURNS RED, AGAINST L-525. Read in `gallery_maintenance_run.py`: the
   Box fit walk runs at night (`NIGHT_SKIPS` holds only the Module
   atlas) and is not one of the four rows a hold mends (`HOLDABLE_ROWS`:
   Solar System figures, View centre, Curve error, Compose children).
   So if the night holds a moon of the nine lines whose box is 16
   lines or more today (27 of them: Enceladus 21; the Moon, Ganymede,
   Triton, Tethys, Dione and Portia 20; Io, Amalthea, Thebe,
   Prometheus, Pandora, Larissa and Proteus 19; and 13 more), its held
   sentence takes it over the band, the walk fails, and the night is
   red: one body failing the whole night, which Tony's ruling of Dec
   12, 20:22 forbids ("single bodies failed for some reason is not
   cause to make the entire night fail"). This is so today, before Part
   B; it is by reading the code and by the `?hold=` measure, not seen
   on a night. When the walk is made to fail on every row (the brief's
   check), any held body near the band does it. STOP: Tony's.

7. WHERE THE NUMBERS LIVE, class by class. Only a moon's box numbers
   its lines by kind today (`childBox`: 1 description, 2 distance, 3
   drawn-within, 4 prediction, 5 rounding, 6 period, 0 always shown),
   and `tools/store_writer.py` writes `box_short` only on a named shell,
   the orientation group, an object serving its own description (a
   moon), and a parallel-list group.
   - A, B1, B2: the lines numbered by kind in the page's compose loop,
     as `childBox` does; the numbers kept, one list per class, served in
     the config. `store_writer` takes none of these today; its allow
     list grows by one kind.
   - C: `pointBox` cuts the description into its sentences, numbered;
     the numbers on each point's object entry through `store_writer`
     (a point serves its own description, so it may already fit the
     writer's rule; not tried).
   - D: as Pan's, `box_short` on Pluto's and Kerberos's entries through
     `store_writer`.
   - F: the belt's cloud is a row of the rooms section, which the
     skill says `store_writer` never writes; a build session places its
     numbers beside its words by an in-place edit, checked as JSON and
     by the drawer walk.
   No second copy of any words in any class.

8. THE SIZE: TWO BUILDS, THE TALLEST FIRST. Build 1: the belt's cloud,
   bodies on an orbit, and comets and visitors on open paths (22 of the
   27; the page's compose loop and one rooms row), with the Box fit walk
   made to fail on every row and to name a row it cannot measure. Build
   2: moons, the Lagrange points and the spacecraft (5 of the 27). Both
   wait on item 5's and item 6's rulings, since the walk's rule for a
   held or dated box decides what each cut must leave room for.

9. WHERE THE BRIEF AND THE CODE DIFFER, three small ones, none stopping
   the work:
   - The brief's and the as-built page's list of the 27 (comets, craft,
     Lagrange points, Pluto and its system, the belt's cloud) leaves
     out two asteroids: Bennu (25) and Patroclus and Menoetius (22).
   - The brief says the numbers live in "the config through
     store_writer" or in the page's code; the belt's cloud's words live
     in the rooms section, which `store_writer` does not write (item 7).
   - The brief's Europa at 22 lines is 16 now: its short box was built
     on Dec 20 (L-597's note, Tony's 10:01).

## What the Opus coordinating session brings to Tony

Item 4's six cuts as one numbered list, and the two stops, items 5 and
6, which decide how much room each cut must leave. The as-read text of
each class's tallest box after its cut is below, wrapped as the phone
wraps it.

A, Halley (30 to 18):

    Halley
    * Closed orbit: a path around the
    Sun that closes into a loop, an
    ellipse, so on its present path
    the comet comes back.
    * Halley-type: a comet that
    returns after decades to
    centuries; JPL names the class for
    Halley's Comet.
    * 35.00 au from the Sun (5,236
    million km)
    * Worked out from JPL's orbit and
    shown to four figures. JPL does
    not say how precisely it knows
    this position. Measurements by
    other astronomers agree with JPL's
    place closely enough for four
    figures.

B1, 1I/'Oumuamua (29 to 18):

    1I/'Oumuamua
    * Hyperbolic asteroid: JPL's class
    for an object other than a comet
    on an open path around the Sun,
    not a closed loop.
    * The I in 1I, 2I and 3I stands
    for interstellar: the IAU's
    numbering for objects that came
    from another star system.
    * 55.92 au from the Sun (8,366
    million km)
    * Shown to four figures: JPL's own
    uncertainty for this position is
    not yet included.
    * Its path is solid where it has
    already travelled, and dashed
    where JPL predicts it will go, as
    far as 25 November 2027.

B2, Akatsuki (24 to 18):

    Akatsuki
    * This mission ended on 18
    September 2025. Contact was lost
    at the end of April 2024. The path
    is drawn to 26 April 2024, the
    last day JPL's solution is fitted
    to tracking, and the marker is
    where it was that day.
    * It was orbiting Venus at the
    time.
    * 0.7246 au from the Sun (108.4
    million km) on the last day drawn
    * Taken from JPL's path and shown
    to four figures. JPL states no
    uncertainty for this distance.
    * Its path is solid all the way,
    since all of it was flown, from 22
    May 2010 to 26 April 2024.

C, Earth-Sun L2 (24 to 13):

    Earth-Sun L2
    * JPL names it SEMB-L2, the Sun &
    Earth-Moon Barycenter Lagrange-2
    point. The Earth-Moon barycenter
    is the center of mass of Earth and
    the Moon. NASA: "Lagrange points
    are positions in space where
    objects sent there tend to stay
    put."
    * 0.99373707 au from the Sun
    (148.660949 million km).
    * JPL states no accuracy for this
    position.

D, Pluto (24 to 17):

    Pluto
    * One of the five dwarf planets
    the International Astronomical
    Union (IAU) recognizes. NASA:
    "Pluto was once our solar system's
    ninth planet, but has been
    reclassified as a dwarf planet."
    Pluto and Charon are a double
    system. They circle each other
    around a point between them, their
    center of mass (barycenter), shown
    as a white square. That point lies
    outside Pluto, because Charon has
    about one eighth of Pluto's mass.
    * 0.00213 million km from the
    center of mass of Pluto and Charon
    (0.0000142 au).

F, the belt's cloud (36 to 17):

    The belt's cloud
    * This cloud shows how far the
    main asteroid belt reaches,
    measured from 5,429 of JPL's
    main-belt orbits.
    * The dots are not asteroids: they
    are placed at random inside that
    measured spread, so the cloud is
    the same on every date.
    * Following those orbits all the
    way round, the asteroids come as
    near as 1.67 AU (about 250 million
    km) and go as far as 4.26 AU
    (about 638 million km).
    * Which asteroids to measure was
    our choice, made to keep the cloud
    readable; it is not a measurement.

## Not done, by the prompt

Part A (the four sentences), any build of Part B, any edit in either
folder but this file. The scratch copy and its walk stay outside both
folders and are not kept.

Written December 20, 2026 with Anthropic's Claude Opus 5.5.
