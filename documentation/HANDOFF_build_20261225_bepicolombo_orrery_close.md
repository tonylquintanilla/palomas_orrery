<!-- Doc-Kind: hand | Closing handoff of BepiColombo's build, session 1, the orrery's half (L-529, L-177): the rows, Mercury's Hill sphere and sodium tail, the story's words in the export, what the sources said, and what session 2 must know. -->
# Handoff: BepiColombo's arrival, the orrery's half

BUILD. Built on orrery 100c3b90e85f65daf5bc01e4d558b956c48eacdd at
https://github.com/tonylquintanilla/palomas_orrery (branch main), read live
Dec 25, 2026. The website was read and not changed. The pushed commit is in
Tony's run record.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    website
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

By a Claude Code session, Claude Opus 5.6, by
`COORD_L529_bepicolombo_build_brief_20261225.md`, its session 1.

## Tony's rulings of the evening, in his words

- The tail's width, on a picture at phone size: "Choice 2", "Draw it widening
  with distance". Told to him with it: the orrery draws the tail whole, so the
  widening stops there where the 2008 paper found the width levels off.
- The six sentences reworded for any date, for the orrery and later for
  Mercury's rooms: "Approve all six". The story keeps the originals.
- The "first pass" fix, and three sentences on the width: "Approve all four".
- "Go ahead", to build all of the orrery's half and stop for his look.

## What the next session must check is there

- `constants_new.py`: the MERCURY_SODIUM_TAIL_ rows, MERCURY_HILL_SPHERE_PER_
  SUN_DISTANCE, _SMALLEST_KM (175,297) and _LARGEST_KM (266,054). All are in
  `data/constants_export.json`, which serves each at the figures it prints
  with: 175,000 and 266,000 km, the tail's length 3,400,000 km, its sides
  85,000 km. And Mercury's axis, MERCURY_POLE_RA_J2000_DEG and _DEC_, 281.0103
  and 61.4155, from NAIF's pck00011.
- `mercury_visualization_shells.py`: the two tables of sentences,
  `sodium_tail_width_km()`, and the dashed circle's own builder.
- `encounter_words.py`, and "encounter_words" in `data/objects_export.json`:
  the story's two features (short box, i panel, sources) and the card. The
  module's docstring gives the shape. And "room_words" beside it, for the
  live rooms.
- `test_encounter_words.py`, a row of the maintenance run.

## For session 2, the website

1. THE WINDOW STARTS ABOUT 5 HOURS EARLIER than the brief says. Asked of JPL
   again (record -121, revised Dec 15, 2026, its clock, TDB): the last
   crossing inward before the pass of October 26 is October 12, 05:13, not
   10:07. Out November 1, 15:11; in November 15, 16:49. No approved sentence
   changes. The session measures it again.
2. The record is fitted to data through December 14, 2026, a prediction after,
   so the whole story is inside the fit. Farthest while outside: about
   222,500 km, November 6. Mio has no record at JPL yet; JPL says it will be
   added if ESA's data becomes available.
3. THE TAIL IS DRAWN BY ONE RULE: its full width at half brightness is
   20,000 km times the square root of (the distance behind Mercury / 17,500
   km), no wider than its faint sides reach from the middle; brightness across
   it falls as a bell curve; nothing is drawn farther out than those sides,
   MERCURY_SODIUM_TAIL_SIDE_KM (85,379 km in the orrery, 85,000 as exported).
   The figures are exported rows; the rule itself is only here and in
   `sodium_tail_width_km()`.
4. THE HILL SPHERE ON A DATE is Mercury's distance from the Sun times the
   exported MERCURY_HILL_SPHERE_PER_SUN_DISTANCE, 0.00381, rounded from
   0.0038107. The exported smallest size is rounded too, to 175,000 km, so at
   Mercury's nearest point the sphere comes to about 175,264 km, a little
   outside the dashed circle for its smallest. A check allows for that, 0.2
   percent.
5. A TRAP, from the brief: the encounter tool, its check and the row's dates
   each take a craft's first flyby, which for BepiColombo at Mercury is
   October 1, 2021.
6. The card's 88,000 km and 600 km, the crossings, and the dates of the
   strongest push are typed in the approved words, not rows. They come from
   JPL's path, so the website's check compares them with the package.
7. THE LIVE ROOMS, the brief's item 9a, added this evening by the
   coordinating session: the Hill sphere and the tail also become rows under
   Mercury. Their words are in "room_words": the short box, the i panel and
   its sources, true on any date (Tony: "Yes, add them, with the two short
   boxes as written"). The figures in them are filled in already. The dashed
   circle lies in the plane of Mercury's equator, by the two axis rows. A
   room draws the tail whole, as its words say.
8. `tools/surface_words.py` takes the one box a planet's file asks
   surface_box for as that planet's surface. Mercury's two new boxes go
   through box_from_table() in `planet_visualization_utilities.py`, so the
   tool still finds the crust; it does not carry the two new boxes.

## What the sources said, against the words

Each page was opened, except where a line says otherwise. A sentence not named
here is carried by its source as it stands.

- "BepiColombo's first pass" was wrong: it first passed Mercury on October 1,
  2021. Reworded, approved.
- Boston University's release (orange, like a street light) is gone from its
  address; the Internet Archive has it, and the box links that copy.
- Baumgardner and others (2008) was read whole, not only its abstract, from
  the Internet Archive's copy of http://sirius.bu.edu/people/2007GL032337.pdf .
  Its image is of May 30, 2007. Section 2.2 and Figure 2: from about 35 radii
  outward the tail's sides are fairly even, 35 radii from the middle. So the
  brief's proposal, 20,000 km and no wider, disagreed with the paper already
  cited for the length.
- Potter, Killen and Morgan (2002): the width near Mercury was read in the
  authors' meeting abstract (DPS 34, [8.01]); the paper itself was not read.
- Burger and others (2025), Milillo and others (2020), Fabrycky (2010): read,
  and they carry their sentences.
- Schmidt and others (2012): only its abstract was read; its publisher's site
  asks for a human check.
- "Solar activity" as a cause of the tail's length is in none of these
  sources, and it is out of the box.
- JAXA's page, which the card links, refused this session's request (403), so
  it was not read. Session 2 opens it in a browser before the card links it.

## Session written by, and the prompt for session 2

```
Work in the website repository, and read the orrery's. Read each CLAUDE.md
and follow it, then the orrery's
documentation/HANDOFF_build_20261225_bepicolombo_orrery_close.md and
documentation/COORD_L529_bepicolombo_build_brief_20261225.md, with what they
say to read first. Do session 2, the website's half, Part A only: measure the
window, time a moving picture at phone size, then stop and report. One question
at a time, in plain words.
```

Written December 25, 2026 with Anthropic's Claude Opus 5.6.
