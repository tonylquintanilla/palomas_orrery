<!-- Doc-Kind: hand | Build brief for one Code session in both repositories: the Pluto system's box fitted to Tony's screen (L-596), Venus's and Jupiter's surface crosses stepped aside (L-590), Go To no longer a change and a walk that says it is working (L-607). Tony's word of Dec 22, 2026. Carries the one starter prompt. -->
# Build brief: four small pieces, in one session

Built on orrery c0ebd7a622bb0bf5c05fb11f308de269a23e1ee8 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 7a5247d3b04e3251c6c4e56cd08ea19afd2de91b at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 22, 2026, 20:27 Chicago. NOT IN THAT COMMIT
when this was written: this brief and its close, for Tony's push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Opus 5.6, no code). "Read" is
read at the commits above. "Measured" was run on scratch copies of them:
the orrery's own functions, and the real page under the walks' library.

TONY'S WORD, Dec 22, 19:42: one Code session for the four pieces, in
both repositories. It replaces the plan to carry them with L-588
(Earth's crust and the Sun's photosphere).

## The job, in one sentence

Make one hover fit the screen, move two crosses, stop Go To from
counting as a visitor's change, and have a walk say that it is running.

The four do not depend on each other. Orrery first, its own commit; then
the website, its own commit.

## 1. The Pluto system's box fits the screen (L-596), orrery

TONY, his look of Dec 22: "the hover is cut off. moving around does not
fix it. from a barycenter center, same issue but only the last line is
cut off. i would suggest removing blank lines."

MEASURED, the hover with a date and a sky position, as the plot gives it:

| | Sun at the center | Itself at the center |
|---|---|---|
| Today | 37 lines | 34 lines |
| The box's three blank lines out | 34 | 31 |
| Lines up to 96 characters, blanks kept | 34 | 31 |
| Both | 31 | 28 |

His screen's room is about 33 lines: inferred, since at 34 he loses only
the last. So it takes both. With both the longest line is 95 characters
at a box width of 96 and 97 at 98; at 94 the count is 33, no better than
the room, so 96 is the least that does it.

READ, the places:
- `celestial_objects.py`: `BODY_BOX_WIDTH` is 78, and `body_box` joins
  its parts with a blank line. It is called only for an entry with
  `measured_note` or `inferred_note`; the Pluto system is the one.
- `surface_box` (`planet_visualization_utilities.py`) puts the blank
  lines between the parts. The eight planets' surfaces use it too, and
  THEY DO NOT CHANGE.
- `format_detailed_hover_text` (`visualization_utils.py`) wraps every
  body's words again at 80. A box laid out at 96 would be wrapped twice.
  Raising that 80 for all would change other bodies' hovers: it must not.
- The blank line above "Distance" is every body's. It stays.

THE CHECK, `test_once_around.py`, `check_system_box`:
- It gains a count of lines, 31 at most with the Sun at the center, 28
  with itself. Its hover today is built with no date and no sky
  position, so it would count too few: give it both.
- Its planted fault `_box_too_wide` sets the width to 98, which stops
  being a fault. Plant one that still is, and plant a box too tall.
- Every other body's hover is the same before and after, to the byte.
  Say how many were compared, and name any that differ.

## 2. Venus's and Jupiter's surface crosses (L-590), orrery

TONY, the same look: "visible but better to step them aside."

`'info_polar_deg': 10.0` on `SHELL_CONFIGS['Venus']['crust']` and on
`SHELL_CONFIGS['Jupiter']['one_bar_level']`, as the Moon's crust has.

MEASURED, each shell alone, in the planet's radii (the view is 1.2):

| | From the axis line, today | At 10 degrees | Nearest other cross then |
|---|---|---|---|
| Venus | 0.023 | 0.163 | the axis's own, 0.175 |
| Jupiter | 0.041 | 0.201 | the magnetic axis's, 0.159 |

No other cross stands where either would land: beside each inner shell
and the atmospheres, the nearest is 0.13 of the view away or more. (In a
view as wide as a magnetosphere all crosses near the planet fall
together, today and after.) `test_info_crosses.py` holds the two, by its
0.08 of the view, each planted back on the pole and caught by name.

NOT ASKED, and left: the crosses of the shells above and below, which
keep the pole. The website places its own crosses; not read.

## 3. Go To is not a change (L-607), website

TONY, Dec 22, 19:05, to "Go To on a planet stops counting as a change,
his own ticks and unticks still counting": "b".

WHICH ROWS. Every row that is not a moon of a planet and not a shell:
the planets, the Pluto system, dwarf planets, asteroids, comets,
spacecraft. Put to Tony, 20:45: A, only the planets and the Pluto
system; B, "anything that isn't a moon or a shell", so that after Halley,
Center on Mars brings the buttons and Halley stays ticked. Tony, 20:47:
"B".

READ. `ssGoHere` calls `roomViewsTickLeave`, which does three things:
the buttons go, the open box closes, and `roomViewsChanged` is set. Only
the third is to stop, and only for the rows above.
- A MOON or a planet's SHELL counts as today. A press on a view sets the
  rows of the body in the middle, so it would untick a moon the visitor
  had gone to. A row's `under` names its planet.
- THE SUN'S SHELLS have no `under`: they are told by
  `SolarSystemDrawer.isShell`. They count as today.
- THE SUN'S ROOM. The middle does not move on Go To a planet there, so
  dropping the whole call would leave the Sun's three buttons up with
  the list button reading "Mars". They go, as today; Center on Mars then
  brings Mars's.

MEASURED, by clicks, today's page against a trial of that rule:

| Go To, then Center on | Today | Trial |
|---|---|---|
| Saturn, Saturn | none | World |
| Saturn, Mars | none | World, Saturn still ticked |
| the Pluto system, itself | none | World |
| Ceres, Halley or Voyager 1, then Mars | none | World, each still ticked |
| Phoebe, Saturn | none | none, Phoebe still ticked |
| the Sun's room: Mars, Mars | none | World |
| the Sun's room: the Streamer Belt, Mars | none | none |
| Mars's line: Jupiter, Jupiter, then Mars | none | World, World |

CHECKS. `walk_solar_system_drawer.js`: section 50 gains Go To then
Center on, by clicks, for a planet, Halley, a moon and the Sun's room,
today's page planted and caught. Section 49 plants its fault by the exact text
of the line in `ssGoHere`; if that line changes, its plant changes with
it.

THE WORDS that state the rule: `INTERACTIVE_AS_BUILT.md`, "The buttons
leave on a new tick" and "Center on brings the buttons"; the page's
comments at `roomViewsChanged` and `roomViewsTickLeave`; and
interactive-exhibit, "While the visitor has changed nothing".

## 4. A walk says that it is working (on L-607), website

TONY, Dec 22, 19:37: "What confused me in the walk was that nothing was
being written."

READ, `tools/headless/run_walk.py`: `node_walk` keeps a walk's output
and prints it when the walk ends. The dashboard's buttons print each
line as it comes, so a line printed is a line he sees.

WHAT IT PRINTS. Before each pass, one line with about how long it takes.
Then a line every half minute while it runs, with the time so far. The
walk's own lines, the final line and the exit code do not change.

FOUR THINGS TO HOLD
- NO WORKING LINE MAY CONTAIN A WALK'S TITLE WITH ITS COLON ("SCENE
  WALK:"). The maintenance run takes the FIRST line holding that text as
  the row's verdict (`line_containing`), so a working line would replace
  it.
- The 600 second limit on a pass still stops it, and stops the node
  process with it.
- The Scene walk runs two passes at once: one working line, not two.
- "About how long" comes from a measured run. The last night's, in
  seconds: Scene 620 (before its passes ran side by side; about 435
  since, on Tony's computer), Drawer 271, Reset 67, Box fit 52, Surface
  20, Encounter 16, Held 13, Clock 8.

HOW IT IS SHOWN TO WORK: a stand-in walk that sleeps past two working
lines, at a short interval; one that outlives the limit; and the row's
verdict read back unchanged through `line_containing`.

## Part 1: before any edit

On scratch copies, reported to Tony in plain sentences: the box as it
will read, whole, with its two counts; the two crosses' distances; the
table of item 3 again; one walk's screen from start to end. STOP for
anything here that the code contradicts, and for any visitor's sentence
that would change: none should.

## Checks

- The orrery's maintenance run and the website's, whole, read from their
  output. The Drawer walk is the one item 3 changes.
- The orrery's generated files, as its run writes them. The website's
  cache is NOT rebuilt: nothing served changes.

## Tony's look

Numbered lines, each with a "Look for:" and a "--".
- In the orrery: the Pluto system's square, the Sun at the center, then
  itself; Venus's crust cross; Jupiter's 1 Bar Level cross.
- On his phone, after the website's push: go to Mars, then Center on
  Mars, the three buttons; Reset; go to Halley, Center on Mars, the
  buttons, Halley still ticked; Reset; go to a moon, Center on its planet, no
  buttons, the moon still ticked; tick any row, Center on, no buttons.
- The dashboard's Scene Walk: a line at the start, then one every half
  minute.

## Not in this build, by name

L-588's words. Any other body's hover. The planets' surface boxes. The
website's own crosses. The maintenance run's screen, which is silent
while a walk runs too.

## Is it too big for one sitting

No. It is five files of code and checks in the orrery, three in the
website, and no visitor's words. The time goes to the two maintenance
runs. If one must wait, it is item 4, which touches nothing a visitor
sees.

## Closing

The checks as read; every file changed, by name; Tony's run order, two
commits; his look; what is owed. Records, in the orrery: notes on L-596,
L-590 and L-607; Where We Are (AT its cap of 130 lines: replace, do not
add); one version of interactive-exhibit (AT its cap of 738: move out
before adding) for the rule of item 3. orrery-coding-conventions is at
its cap too, and nothing here needs it. One writer in a folder: ask Tony
whether another session is working before the first edit in either.

## The one starter prompt

```
This is a build session in both repositories, palomas_orrery_for_github
(the orrery) and tonyquintanilla.github.io (the website): four small
pieces, the orrery's two first. Start from
documentation/WHERE_WE_ARE.md in the orrery, then read its
documentation/COORD_L596_L590_L607_four_small_pieces_brief_20261222.md
whole, and L-596, L-590 and L-607 in the ledger. First the session-start
gates on both repositories, that the orrery's HEAD holds this brief, and
both last nights: they are the first on the pushes of Dec 22. Ask me
whether another session is working in either folder before you edit. Then
Part 1 on scratch copies; report it before any edit, and stop at the
brief's stops. Tell me in a sentence what you are doing as you go. Close
with the checks as read, the files changed, my run order with one commit
in each repository, my look, and the token count.
```

Brief written December 2026 with Anthropic's Claude Opus 5.6.
