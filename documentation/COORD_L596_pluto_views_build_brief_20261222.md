<!-- Doc-Kind: hand | Build brief for the website: the Pluto system's three views (L-596), the list button's name beside "N not drawn" (two ovals, seven lines), the list's row "Beyond Neptune", and Mars's white crust cross (L-594). Ruled Dec 18, 21 and 22, 2026. Carries the one starter prompt. -->
# Build brief: the Pluto system's three views, on the website (L-596)

Built on website e59bbbc75fb1625931868584ac5b8380226b3ba2 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main) and orrery 7b231a189e90f61674947bbbdcc24ab1ce45141f at
https://github.com/tonylquintanilla/palomas_orrery (branch main), both
read live Dec 22, 2026, 10:15 Chicago. NOT IN THAT COMMIT when this was
written: this brief and its close, in Tony's orrery folder for his push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Opus 5.6, no code). "Read" is
read at the commits above. "Measured" was run on a scratch copy at
website 80ab386f, the same code: the real page under the walks' library,
the scene of Dec 22. Tony's words are on L-596.

## The job, in one sentence

Give the Pluto system's line World, Measured and Everything as a planet's
line has them, put the name back on the list button of the seven lines
that leave bodies out, rename one row of the list, and serve one white
border.

## 1. The Pluto system's three views

WHAT THE VISITOR GETS
- The front page's Pluto line opens as today, the same three rows (the
  Pluto system, Pluto, Charon), the same frame, now with the three
  buttons, World pressed.
- The buttons change the words, not the picture: the white square, its
  row ticked, Pluto and Charon are the same in all three (Tony, Dec 21,
  17:02).
- The buttons leave and return, and Center on brings them, by the
  planets' own rules (L-593 (the five controls), L-597 (a press opens
  the words)).

THE BOX, one bullet to a sentence, as the surfaces' (measured in lines
at 34 characters, the small phone's limit being 19):
- WORLD, 15 lines: the name, and today's four sentences.
- MEASURED, 18 lines: the distance, the period around the Sun and the
  orbit line, each as printed today, then "Pluto and Charon each take
  6.387222 days to go once around their center of mass." The orbit line
  is Tony's "Yes" of Dec 22, 10:07.
- EVERYTHING, 4 lines: the name, and "Their center of mass lies outside
  Pluto, because Charon has about one eighth of Pluto's mass."
- With no view pressed (another line, a shared link, after a tick):
  today's box, unchanged.
- THE I PANEL holds every sentence of the three, always, each once.

THE NEW PART. A planet's three boxes belong to its SURFACE's row. The
Pluto system has no surface: its box is the BODY'S OWN, and no view cuts
a body's own box today. Read, each a place that must learn it:
- `roomViewOwnTrace` counts only what is folded under the body, so
  `roomViewBoxDepth` gives the body's own row no depth. Earth's and the
  planets' own rows must stay whole as today: the test is that the row
  carries parts, not which body it is.
- `RoomViews.boxText` returns the whole text for `see`, because a
  surface's whole text is what we see. Here it is not.
- `RoomViews.shortOf` takes a row with `box_parts` to have `see` as its
  own box. This row's short numbers are served under `whole`, so with
  parts added and nothing else, the box with no view pressed would lose
  its cut and run long.
- `roomViewSurfaceShow` opens the row of World's first shell. World
  names no shell here, so a press would open nothing; it opens the
  body's own row.
- A WARNING DAY (the box carries the held sentence): `box_short` is
  replaced by what a warning day keeps. Say in Part 1 what each view
  shows then. The warning is in every view; 19 lines still holds.

THE WORDS COME FROM THE ORRERY. Its export carries `measured_note` and
`inferred_note` on this one body, the days already filled in. The
website's copy of the export has had them since the night of Dec 22
(orrery 7b231a18), and the mirror passed them by, as it should: add both
to `INSERTED` in `tools/mirror_objects.py`, with its suite. Type
neither. A body that loses one is refused, as a description is.

THE SERVED BLOCK, by `store_writer.add_views`: three steps, World,
Measured, Everything; `drawn` and `guides` empty; `moon` false;
`children` Pluto and Charon; the grid on; `box` see, measure, infer.
- ONE STORE (Tony's ruling 5 of Dec 18): the line's scene then names its
  center alone, and the arrival block names no rows, so its `children`
  goes. The Arrival check fails otherwise.
- `_declared` says what this one is; the planets' text names surfaces.
- Then the cache builder, so what is served agrees.

## 2. The list button: two ovals on seven lines

TONY, Dec 21, 21:46: "Yes. I thought that was what we had decided." It
replaces "3 not drawn" in the name's place (Dec 12, 22:35).
- The first oval names the row or the group, with its arrow, as every
  line's does. The second reads "3 not drawn"; "2 outside"; or, where
  both hold, "3 not drawn, 2 outside". No count, no second oval.
- A tap on the name opens the list at that row or group. A tap on the
  count lands as today: at the first, in the list's order, of the first
  body not drawn and anything outside.
- A tick or an untick still takes "N not drawn" away until Reset.
- The seven lines and counts, measured Dec 22: Saturn 3, Neptune 1, the
  Pluto system 4, the main asteroid belt 7, beyond Neptune 13, Comets
  25, Spacecraft 19.
- Places, read: `sunDrawerButtonWords`, `ssButtonLanding`,
  `ssSceneMark` (it points the list's next opening, and the folds, at
  the first body not drawn; the name's tap needs the row or the group),
  `wireSunDrawer`. The arrow in front of the words
  (`#sun-drawer-chev-lead`) has no use left: remove it with its style.
- WIDTHS, measured in Chrome with the page's own style and font: name
  and "N not drawn" fit one row at 320, 360, 375 and 390 pixels, every
  line, with the new name in item 3. With both counts the name is cut
  short on a narrow phone; that is the rule in force (the name gives
  way, the count is never cut).
- LOOK AT ONE THING: the "palomasorrery.com" credit sits at the lower
  right in the same strip (from Tony's screenshots, its left edge near
  296 of 395 pixels). A wide pair of ovals reaches it. Say what is seen,
  and change nothing for it without Tony.

## 3. The row "Beyond Neptune"

TONY, Dec 22, by voice, to that name: "Yes, let's do that, Claude. Let's
rename it for the sake of the small phones." The group's label in the
Solar System room's list, "Trans-Neptunian objects" today
(`data/objects_config.json`, rooms, solar-system, drawer, the row
`"group": "tno"`).
- Its key stays `tno`. Its sentence stays: "Trans-Neptunian: a body whose
  orbit lies beyond Neptune's."
- Its `find` words gain "trans-Neptunian", so a search by the old name
  still finds it, beside "TNO" and "Kuiper belt".
- Not "Kuiper belt": six of the row's bodies go far past it (Eris,
  Gonggong, Sedna, Leleakuhonua, 2017 OF201, Ammonite).
- The front page's line already reads "Beyond Neptune: the Kuiper belt"
  and does not change.

## 4. Mars's crust cross, white (L-594)

The orrery has drawn it with a white border since May 29
(`'info_border': 'white'` on Mars's crust in `shell_configs.py`). The
website's served crust has no `info_border`. `tools/surface_words.py`
wrote that row from the orrery's color and opacity; it carries the
border too, where the orrery sets one. Mars is the only one of the seven
that does. The renderer already reads the field.

## Part 1: on a scratch copy, reported to Tony before any edit

Plain sentences, one finding to a line.
- The three boxes as they will read, whole, at 34 characters, counted;
  the box with no view pressed; the i panel's list; a warning day.
- The Pluto line's opening frame before and after, equal.
- The two ovals on the seven lines, with the credit, as pictures at 375
  and 320 pixels.
- STOP for anything in this brief that the code contradicts, and for any
  visitor's sentence this brief does not give.

## Checks

- The website's whole maintenance run, read from its output.
- Kept in step, each shown red once on a planted fault:
  - the Scene walk: the Pluto line on World with its rows; the button's
    two ovals and where each tap lands, on all seven lines (today it
    holds the old words);
  - the drawer walk: Center on the Pluto system brings the buttons
    (its section on Pluto's fold), and Earth's and the planets' own
    rows still whole in every view;
  - the Box fit walk: the Pluto line joins the nine, in every view, on
    the scene of the minute and on the warning day;
  - the Arrival check's planet views, with a body that has no surface;
  - the mirror's suite: the two new fields, each dropped and caught;
  - the words: the three boxes and the orrery's export, to the letter.
- The Surface walk's record is made again only if `surface_words.py`
  changes what it compares, and only after the orrery is committed.

## Tony's look, on his phone

Numbered lines, each with a "Look for:" and a "--". At least: the Pluto
line's opening; each button's box; a tick, the buttons leaving, Reset
bringing them back; Center on the Pluto system from another line; the i
panel; the two ovals on Saturn, Neptune, the Pluto system, the belt,
beyond Neptune, Comets and Spacecraft, a tap on each oval; "Beyond
Neptune" in the list and found by "Kuiper"; Mars's crust cross.

## Not in this build, by name

Pluto's globe (L-587 (a feature of a body drawn at another's place)).
Earth's crust and the Sun's photosphere (L-588). A cloud for the Kuiper
belt (L-604). Any orrery code.

## Closing

The checks as read; every file changed, by name; Tony's run order; his
look; what is owed, by name; the token count as the environment prints
it. Records: the website's `INTERACTIVE_AS_BUILT.md` ("A scene's button
counts what it leaves out", "A planet's three views"); in the orrery,
notes on L-596, L-594 and L-578, Where We Are (AT its cap of 130 lines:
replace, do not add), and one version of interactive-exhibit (at its cap
of 738: move out before adding) for the two ovals and for views on a body
with no surface. One writer in a folder: ask Tony whether another
session is working before the first edit in either.

## The one starter prompt

```
This is a build session in the website repository,
tonyquintanilla.github.io: the Pluto system's three views (L-596), the
list button's two ovals, the row "Beyond Neptune" and Mars's white
cross. Start from documentation/WHERE_WE_ARE.md in the orrery
(palomas_orrery_for_github), then read its
documentation/COORD_L596_pluto_views_build_brief_20261222.md whole, and
L-596 and L-594 in the ledger. First the session-start gates on both
repositories, that the orrery's HEAD holds this brief, and both last
nights. Ask me whether another session is working in either folder
before you edit. Then Part 1 on a scratch copy; report it before any
edit, and stop at the brief's stops. Tell me in a sentence what you are
doing as you go. Close with the checks as read, the files changed, my
run order and my phone look, and the token count.
```

Brief written December 2026 with Anthropic's Claude Opus 5.6.
