<!-- Doc-Kind: hand | Review of Neptune's Part 3 as pushed (L-558) and of Part 4's design (the record's sections 3 and 6), by the coordinating session of Dec 5 night 2026, still open (Claude Fable 5.2): what was checked and how, what was not, six points for Part 4's brief, and what is owed to the ledger. Part 4's starter prompt is not here: the night that carries the export has not run. No code. -->
# Review: Neptune's Part 3 as pushed, and Part 4's design (L-558 (the folds after Mars))

Built on orrery 4ab48c95766817eefd6c035471bbf2f0e3c98798 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 69db95abb19be9bcfbe3e84d8ef4b9cded05a344 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-06, 23:26 Chicago.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Reviewed, each from GitHub at the commits above: the twelve Python
files changed between 63af1745 and 4ab48c95; the design record
`documentation/DESIGN_L558_neptune_fold_20261206.md`, its sections 4
to 6 (801 lines in all); `data/objects_export.json`,
`data/horizons_solutions.json`, PROVENANCE_AUDIT.md, the ledger's index
and Where We Are; on the website, `interactive.html`, the served index,
the 42 served path files, and two of its checks. Tony's run record copy,
as he uploaded it at 23:25 (622 lines), was read whole. Written by a
coordinating session (zero code), Claude Fable 5.2. No skill changed
between 195ba99b and 4ab48c95, so the 12 installed copies still equal
the repository's.

## Verdict

PART 3 HOLDS AS PUSHED. PART 4'S DESIGN HOLDS, with six points for its
brief; the second of them goes back to Tony. THE BRIEF AND ITS STARTER
PROMPT ARE NOT WRITTEN YET: the website's last night (69db95ab, Dec 6,
14:46) ran before Part 3's export was pushed, so no night has carried
the six.

## Checked, and how

- THE RETROGRADE TEST, RUN HERE on the pushed code: 23 of 23, every
  planted fault caught; its check 7 counts 143 exported objects, Triton
  among the 18 that carry the rule's sentence.
- THE EXPORT: 143 objects, 36 of them moons. Despina, Galatea, Larissa,
  Proteus, Triton and Nereid each carry exactly the fields Ariel does;
  Triton's description ends with the rule's sentence.
- THE POLE: `planet_poles['Neptune']` is 299.505, 42.961; its note
  quotes NAIF's kernel, says the report was not opened, and gives
  JPL's figure as this session's reading and not stored. The five
  planes in `once_around.py` hold the same figure, and check 10 holds
  them equal.
- THE REMOVALS, by search of the pushed files: Triton's and Nereid's
  notes, the two "analytical orbits not shown" lines and
  `test_triton_rotations` are gone, each behind a REMOVED note; the
  old figures 299.36 and 43.46 stand only in those notes.
- TWO OF NASA'S SIX SENTENCES, Nereid's and Despina's, against NASA's
  pages (stored copies of Nov 3 and Oct 29): each is on its page word
  for word.
- THE SOLUTION WATCH: the six are watched, each from `nep098_merged`.
- THE GATE: PROVENANCE_AUDIT.md says no file's Tier-1 count rose; the
  ledger's index check is clean (570 blocks); Where We Are stands at
  129 lines above its marker.
- PART 4'S FRAMING, read in the page at 69db95ab and measured from the
  served index and path files: points 1 to 5 below.

## Not checked, and why

- The orrery's maintenance run, its once-around and position-digit
  tests, and the plots: they need a window, JPL, or Tony's computer.
  The figures "41 of 42" and "40 of 40" are the build session's.
- The other four NASA sentences; the ledger's six notes of Dec 6,
  night, beyond their being there.
- What the page DRAWS for a far body. Point 2's figures are the served
  elements and the served path points; a group may draw more (a craft's
  dashed year ahead).
- What the zoom buttons' limit does to a frame set past it.

## For Part 4's brief

1. WHAT CENTRE ON NEPTUNE OPENS ON IS ALREADY DECIDED BY THE PAGE, AND
   IT IS NEREID'S REACH. The record's section 6 answered this for a
   tick. The opening is another function: `viewCentreFrameR`
   (`interactive.html`) frames a centre with no shell ticked on "the
   whole orbits of what circles it, at the room's 20 percent", every
   moon in its fold, ticked or not (L-514's ruling 1). So Neptune opens
   on its symbol alone in a box 0.077 AU across each way: Nereid's far
   end, 0.0643 AU, times 1.2. Triton's orbit is 3.1 percent of that
   and Despina's 0.46 percent. Saturn opens the same way today, on
   Phoebe's reach, 0.121 AU. No new ruling is needed to build it; Tony
   sees it at his phone look and says if a planet's opening should be
   nearer.
2. THE ONE RULE REACHES MUCH FARTHER THAN SEDNA. Tony ruled "A" on
   Sedna's 1,200 AU. From the served index at 69db95ab, the far end of
   each closed orbit around the Sun, and the frame a tick would then
   set (times 1.2), in AU:

       C/2025 K1-C    12,754   15,305     Ammonite      432     518
       Hyakutake       4,671    5,605     Hale-Bopp     362     434
       Leleakuhonua    2,522    3,026     MAPS          305     366
       2017 OF201      1,574    1,889     Lemmon        240     288
       Sedna           1,000    1,200     Ikeya-Seki    172     206
       NEOWISE           818      982     SWAN          170     204

   And the farthest served point of each path: Voyager 1 431 AU (frame
   517), Voyager 2 376 (451), New Horizons 131 (157), Pioneer 10 82
   (99), West 78 (94), 'Oumuamua 61 (73), Borisov 57 (68). The record
   named Sedna, 2017 OF201 and Leleakuhonua and said comets reach
   farther, unread. K1-C's far end has moved slowly, 12,953 AU on Nov
   15 to 12,754 on Dec 6. TO TONY BEFORE THE BUILD: whether "A" stands
   with no ceiling, the list on the page.
3. THE WALK'S WORD ON THE ZOOM LIMIT IS STALE. Its section 19 says no
   orbit served reaches past the zoom buttons' 5,000 AU limit and that
   Hyakutake's is the farthest. C/2025 K1-C's is 12,754 AU. Go To on it
   frames past the limit today; under the one rule a tick does. The
   website session reads what the limit does there, before the build.
4. TWO BUILDS, TWO PUSHES. Serving six moons is Uranus's pattern, proved
   by a night. The one rule changes how every row in the Solar System
   room frames. In one push a red walk cannot be laid to either, and
   Neptune's moons wait on the framing. The brief orders it: first the
   six, pushed and carried by a night; then the one rule, with its own
   stop and its own phone look (the room's opening, Saturn with Phoebe,
   Sedna ticked, Neptune with Nereid). Both in Part 4, as Tony asked.
5. WHAT HOLDS THE OLD RULE, by name, at 69db95ab.
   - The page: `frameOnPosition` set at line 4380 and read at 5878
     (`sunGroupRadius`), 5938 (`sunGroupMargin`), 6305
     (`viewTracePoints`) and 7235 (the room's opening); the comment
     above 4380; Home and Centre on the Sun, which frame "where they
     are now" (L-535).
   - The checks: `documentation/smoke_solar_system_drawer.js` lines 976
     (it requires `frameOnPosition: true` in the page) and 1049;
     `tools/headless/walk_solar_system_drawer.js` sections 12b (Pluto,
     line 1071) and 19 (Sedna), and line 1875.
   - The words: the interactive-exhibit skill's sentence on framing
     (its line 203), and the website's `INTERACTIVE_AS_BUILT.md`. A SKILL CHANGE MEANS A
     REINSTALL BY TONY, and the next session's gate compares the two
     copies.
   This list is from a search of two checks and the page, not of the
   whole website.
6. WHAT THE ONE RULE DOES NOT MOVE, AND WHAT IT MAY.
   - The Solar System room's opening ticks Mercury, Venus, Earth and
     Mars: Mars now 1.63 AU, its orbit's far end 1.67. The opening goes
     from 1.96 to 2.00 AU.
   - A shared link, and a gallery card's scene, open by the rule and
     not by a stored frame (`walk_scene_address.js`). One that ticks a
     far body will open wider than it does today. The website session
     names those cards.
   - Shells keep their own measure, as the record says.

## Smaller

- `constants_new.py`: Neptune's inline comment reads "Source: IAU 2018
  Table 1 at 2026-12-06; NAIF pck00011", as Uranus's does. Only NAIF's
  kernel was read; the note above it says so.
- NASA's Nereid page says, in the sentence after the one taken, that
  Nereid has one of the most eccentric orbits. That is a source for
  part of the note removed, for the second pass.
- "Constants change" was red in the build's run because the pole's two
  lines were uncommitted. They are committed now; the next maintenance
  run on Tony's computer shows whether it clears.

## Said by this session and corrected

- The first review's point 4 called `neptune_visualization_shells.py`
  lines 1563 and 1564 "code that draws". They were three assignments
  nothing read; the build session traced it and removed them. This
  session named them from a search for the figures and did not trace
  their readers.
- That review's point 3 asked what a Neptune-centred view opens on
  without reading the function that decides it. Point 1 above is that
  reading.

## For the ledger, at the coordinating session's close

- L-558 (the folds after Mars): this review; the reach table of point
  2 and Tony's answer; the order of point 4.
- L-479 (a far orbit's frame): Go To and a tick become one, by Tony's
  "A" of Dec 6.
- The brief for Part 4 and its starter prompt, written after the
  website's night has carried the six.

Review written December 6, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
