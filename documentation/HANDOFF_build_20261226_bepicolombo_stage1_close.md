# HANDOFF: BepiColombo's arrival, stage 1 built; stage 2 next

December 26, 2026. A build session, Claude Opus 5.6 in Claude Code, on
website c82c7f8a and orrery 5d40a006. L-529 (guided encounters).

## Where it stands

Stage 1, the encounter, is built and NOT COMMITTED when this was written:
the package, the 3D view, the card, the row under Mercury, their checks.
Before stage 2, confirm that Tony has pushed it and looked at it on his
phone, and take what he says of it first.

Full offline run on the finished files: 69 rows pass, one red, the Box fit
walk, on the Moon's box (20 lines against 19). It is not this build's: see
L-529's second note of Dec 26. Do not mend it without his word.

## Read first

1. Both CLAUDE.md files.
2. L-529's two notes of Dec 26, in `LEDGER_CONSOLIDATED.md`: the rulings,
   the measurements, where the test scene of Part A is.
3. The website's `INTERACTIVE_AS_BUILT.md`, "A story: BepiColombo's
   arrival": how stage 1 works.
4. `COORD_L529_bepicolombo_build_brief_20261225.md`, item 9a: stage 2.

## Stage 2, Tony's words

"Stage 2, after I've pushed stage 1: Mercury's Hill sphere and sodium tail
as rows in the live rooms (item 9a), with their checks."

## Worth knowing

- The page's own room for Mercury is `?scene=mercury`; `?exhibit=mercury`
  is no room.
- The words and rows are already exported by the orrery:
  `encounter_words.bepicolombo_arrival.features` in
  `data/objects_export.json`, and the MERCURY_ rows in
  `data/constants_export.json`.
- `gallery/encounter_story.js` has the tail's width rule (`tailWidthKm`)
  and its dots (`tailDots`), approved with the encounter.
- A box in the live rooms holds 19 lines on the small phone; the Box fit
  walk measures it. The two feature boxes are 14 lines in the encounter's
  own, wider box, so measure them again in the room's.
- `python tools/headless/run_walk.py story` takes about 20 seconds; the
  whole run about 25 minutes, best left in the background.

## Open

- JAXA's page (the card's "Japanese" link) refuses an automated browser;
  only Tony's tap can say it opens.
- Mio: ESA and JPL say it separated 8,847 km up; JPL's path puts
  BepiColombo 8,489 km up at that minute. Not explained, not printed.
- The Story walk's dashboard button is owed in the orrery (L-550).
