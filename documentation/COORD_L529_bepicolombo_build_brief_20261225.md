<!-- Doc-Kind: hand | Brief for two Claude Code sessions (build): BepiColombo's arrival at Mercury as an encounter (L-529). First the orrery's half, the figures, words and drawings; then the website's half, the package, the player, the card and the row. -->
# Brief: BepiColombo's arrival at Mercury (L-529 (guided encounters))

Tony Quintanilla, PE | Claude Opus 5.6 (coordinating session) | December 25, 2026

Built on orrery 9008b6e7dde6b6c543367c1b1fe491468858281c at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 641d75109d1d0a653f5484605e861d0b9f20fcf6 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 25, 2026, evening.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: BRIEF for TWO Claude Code sessions, one after the other, opened through
the python_work door, Opus, high effort. Session 1 is the orrery's half.
Session 2 is the website's, after session 1 is pushed and a website night has
carried it. Each part ends in a report and a stop for Tony's go-ahead.

Read first, whole, in the orrery's `documentation/`:
- `DESIGN_L529_bepicolombo_arrival_20261224.md`: the story, the card, JPL's
  figures.
- `WORDS_L529_sodium_tail_20261225.md` and
  `WORDS_L529_hill_sphere_20261225.md`: approved, word for word.
- `DESIGN_L454_changing_features_20261225.md`: how a changing feature is drawn.
- `DESIGN_L529_player_phone_20261225.html`: the approved 3D view, a picture of
  the design and not code to paste; and the card's two drawings,
  `DESIGN_L529_card_phone_20261224.html` and
  `DESIGN_L529_card_computer_20261224.html`.
Then the ledger: L-529 (guided encounters), L-177 (Mercury's Hill sphere
size), L-454 (a drawn device for edges that move).

## 1. What it is, in one paragraph

A visitor opens "BepiColombo's arrival" from Mercury's part of the list. On a
first visit a card tells the story with a distance chart; its button opens a
3D view, played from about October 12 to December 9, 2026: the craft falls in,
passes Mercury on October 26, drifts out past the Hill sphere, falls back, and
stays. The Hill sphere shrinks and grows, and the sodium tail swings, as it
plays.

## 2. The rulings

In the design record: the dates, the separate card, the card first on a first
visit, the changing Hill sphere, what the first build draws, the card's words,
the row's name. Since then:
1. The 3D view as drawn: "I think it's a good design." (Dec 25, 18:12.) That
   is: the sphere drawn for each date; two still dashed circles, its smallest
   and its largest; the stretch flown outside it in gold; the two distances
   (the craft's, and the sphere's edge) in the craft's box, not on the
   picture; the box below the picture; the player at the bottom.
2. The player is on the website only, and the orrery supplies the pieces
   ("Yes", 18:20). The orrery's own animation is not changed.
3. The two sets of words (16:08 and 18:29), under "use ESA's words where
   applicable" (Dec 24, 23:35).
4. In the orrery and in the website's rooms the Hill sphere is one fixed size,
   the smallest, 71.85 Mercury radii, with a dashed circle at the largest
   (Dec 24, 19:10; Dec 25, 16:10). Only the encounter draws it changing.
5. The tail is one tail that runs past the picture's edge and swings with the
   Sun; its changing length is in words (Dec 25, 16:03).

NOT IN THIS BUILD: the magnetosphere and the close views of the burn and the
small loops; the long stay, L-555 (orbiters in general); Mio's own path; the
sunshield; a change to the orrery's animation.

## 3. Found, and easy to trip on

- THE FIRST FLYBY IS THE WRONG ONE. `flyby_event` in `tools/encounter_fetch.py`,
  `flyby` in `tools/check_encounters.py` and `rowDates` in
  `gallery/encounter.js` each take the FIRST flyby of the center on a craft's
  plan. BepiColombo's first at Mercury is October 1, 2021. This encounter needs
  the flyby of 2026-10-26 12:57 (88,203.9 km) and the event of kind "arrival",
  2026-11-21 18:44 (3,071.2 km), a kind none of the three looks for. ESCAPADE
  must come out unchanged.
- ONLY THE BODIES MOVE TODAY. `Encounter.compose` draws the Hill sphere once
  and moves markers and names. Here the sphere, the tail and the gold stretch
  change with each frame. `encOpen` takes the sphere from the served
  `hill_sphere`; Mercury serves none (its only served feature is `interior`).
- THE FRAMES. An hour a frame gives about 1,400 frames; ESCAPADE's 639 took
  about 90 s on a desktop, and the approved design plays in about 40 s. The
  last loops take 9 to 10 hours, so frames many hours apart jump round them.
  MEASURE, then propose. The path itself needs points finer than an hour near
  each low point, or its curve is cut.
- "COMPLETED": JPL's record for -121, revised December 15, 2026, is fitted to
  tracking through December 14, past the whole window. Quote it again.
- MIO: a search of JPL for "Mio" found nothing on December 25, 2026, and the
  record for -121 says the Japanese orbiter will be added if ESA's data
  becomes available. So: a mark where it separated (ESA: December 9, 23:47
  CET, 22:47 UTC) and a sentence that JPL has no path for it yet. Look again.
- THE ORRERY'S TAIL IS TOO THIN. `create_mercury_sodium_tail` opens it at 7
  degrees, a number with no source: about 4,300 km across at the place where
  the tail was MEASURED at about 20,000 km. The approved picture's is about
  8,000 km there. The source: Potter, Killen and Morgan (2002), "The sodium
  tail of Mercury", Meteoritics and Planetary Science 37, 1165, abstract, free
  at http://hdl.handle.net/10150/655558: the half-power full width of the
  glow, about 17,500 km behind Mercury, June 5, 2000. The same authors'
  meeting abstract gives the same width and adds April 25, 2002.
- THE ORRERY SAYS THE TAIL VARIES WITH "SOLAR ACTIVITY", and no source for it
  was found. The approved words do not say it.

## 4. Session 1: the orrery

PART A, read and propose; nothing changed.
1. Open every source in the two words files and the one above. Report each
   sentence its source does not carry, with the smallest change that fits.
2. THE TAIL'S WIDTH, Tony rules, on a picture at phone size. It is measured at
   one distance only. Look first for an open paper that measures it farther
   out. If none, proposed: about 20,000 km across there and no wider beyond,
   thinning out at the sides, with one more i panel sentence, NOT YET
   APPROVED: "It was about 20,000 km across where astronomers measured it,
   about 17,500 km behind Mercury. Farther out, its width here is our choice."
3. WHERE THE STORY'S WORDS LIVE. Some approved sentences belong to this
   encounter only (dates of October to December 2026, "This picture shows only
   its start", "drawn for the date shown"). Propose how they reach the website
   by the export, typed nowhere on the page, and which sentences the orrery's
   own boxes and Mercury's rooms take instead. List any reworded sentence for
   Tony.
4. REPORT, STOP.

PART B, build.
5. The rows in `constants_new.py`, with their status, unit, figures, read and
   source lines: the Hill sphere's smallest and largest size, worked out from
   rows and never typed; the tail's lengths, its measured width and where.
6. Mercury's Hill sphere at the smallest size, its dashed circle, its words in
   the three parts; L-177 closes on Tony's look. The sodium tail: its width,
   its words, "solar activity" gone. Map every live drawing path first.
7. The export carries what the website needs. Tier-1 on the gate path is 0.
8. The maintenance run green, read from its output; Tony's look at his desk;
   the ledger and Where We Are; his push.

## 5. Session 2: the website

PART A, measure and prove; nothing served.
1. THE WINDOW: from the hour before the craft's last crossing inward before
   its first pass (October 12, about 10:07) to the hour after Mio separated
   (December 9, 22:47 UTC). Measure the crossing again from JPL.
2. THE FRAMES AND THE PATH'S POINTS (section 3): the time to play and the size
   of the package, for two or three choices, on a phone-sized page.
3. THE SUN'S DIRECTION AND DISTANCE from Mercury at every moment, asked of JPL
   with the rest. The tool works out each moment's Hill sphere size by the
   exported factor and stores it with a line saying so, as it does a speed.
   The page works out nothing.
4. ONE MOVING SCENE, headless: the sphere, tail, gold stretch and craft, about
   twenty moments. Report the time a frame takes, with turning and zooming.
5. REPORT, STOP, with pictures at phone size: October 12, October 26, November
   10 with the craft outside, December 9.

PART B, build.
6. The package, made by adding to the tool that made ESCAPADE's.
7. The 3D view: Mercury with its surface; the sphere, dashed circles and gold;
   the tail; marks at October 26, at the burn and where Mio separated. The
   craft's box gives the date, whether it is inside or outside, and the two
   distances, and says of the gold: "Gold marks where it was outside at the
   time." The Hill sphere's and the tail's boxes and i panels carry the
   approved words.
8. The card: its words, chart and links as settled, its curve from the
   package's points and not from the drawing. First on a first visit in this
   browser; after that the 3D view opens directly, with a button back to it.
9. The row "BepiColombo's arrival" in an Encounters fold under Mercury, by
   ESCAPADE's pattern; its dates from the plan's events; Find finds it; Back
   returns to the fold.
9a. THE LIVE ROOMS. The Hill sphere and the sodium tail also become rows
   a visitor can tick under Mercury. The Hill sphere is drawn at its smallest
   size, with a dashed circle at its largest. The sodium tail points away
   from the Sun. Mercury's line on the front page opens on its globe with the
   tail. The opening view stays framed on the globe; the tail runs out of the
   picture. Tony, December 17: "add the shells as we rewrite them. ... Mercury
   on its globe and the sodium tail when we rewrite it."
10. The checks, each shown failing once on a planted fault: the encounter rows
    take both encounters; a planted 2021 flyby is refused; the sphere's size
    in each frame agrees with JPL's distance; the gold stretch agrees with the
    crossings; the tail points away from the Sun in every frame; the drawn
    ends of the tail and the sphere match their rows; the walks open the card
    and the 3D view. Box heights: 19 lines at the most.
11. `INTERACTIVE_AS_BUILT.md` in the same commit.
12. REPORT, with every string a visitor reads; the maintenance run green;
    records; Tony's push; the live run; his phone look.

## 6. Done when

- The row under Mercury opens the card on a first visit and the 3D view after.
- It plays the whole story on an even clock, and a visitor can turn and zoom.
- The Hill sphere and the sodium tail are rows under Mercury in the live
  rooms, and Mercury's line opens with its tail.
- Every figure a visitor reads comes from the package or an exported row, and
  every sentence is an approved one with its source in the i panel.
- ESCAPADE's encounter is unchanged.
- Every new check has failed once on a planted fault, by name.
- Tony's look, at his desk for the orrery and on his phone for the website.

AMENDED Dec 25, 2026, night: session 1 is built. Session 2 reads
`HANDOFF_build_20261225_bepicolombo_orrery_close.md` first: it corrects section
5's window (the last crossing inward is October 12 at 05:13, not 10:07), says
how the tail is drawn and where the words are, and holds session 2's prompt.

## 7. Prompt for session 1

```
Work in the orrery repository. Read CLAUDE.md and follow it, then
documentation/COORD_L529_bepicolombo_build_brief_20261225.md and what it says
to read first. Do session 1, the orrery's half, Part A only: open the sources,
draw me the tail's width at phone size, propose where the story's words live,
then stop and report. One question at a time, in plain words.
```

Session written December 25, 2026 with Anthropic's Claude Opus 5.6.
