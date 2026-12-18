<!-- Doc-Kind: hand | Build brief for the website, from the design talk of Dec 17, 2026, 18:53 to 20:45: Build 2, the five controls (L-593) in the Sun's and Earth's rooms, a shell's wider frame (L-578), the list button as two ovals. It replaces Build 2 of COORD_L558_planet_views_build_brief_20261217.md. Build 3, a planet's three views, is briefed after Tony's phone look of this build. One starter prompt. Communication; written once. -->
# Build brief: Build 2, the five controls, a shell's wider frame, two ovals (website; L-593, L-578)

Built on orrery 89fa391f0d069294e252dfca85880362ca9684cf at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website a534cfcc21477369599d93a59570db48f77d838a at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 17, 2026, 20:45 Chicago. NOT IN THAT COMMIT
when this was written: this brief and the close of Dec 17, 20:50 (the
ledger, Where We Are, the older brief marked), in Tony's orrery folder
for his push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Fable 5.2, no code). Every
"read" below was read at the two commits above. The design, Tony's
words and what the page does today are on L-593 (the five controls).
The frame is on L-578 (visitors may stop at the opening view), its
note of Dec 17, 20:50. The two ovals come from L-592 (the list opens
at the wrong row), closed that hour.

THIS REPLACES Build 2 of
`COORD_L558_planet_views_build_brief_20261217.md`, which is marked
superseded there. Build 1 of that brief is built and pushed (website
09689d28).

## The job, in one sentence

Make the page's five controls each own one thing, in the Sun's and
Earth's rooms: the three view buttons become an entry aid that leaves
when the middle leaves the starting body, Home returns to the starting
body, the grid is on in World, a shell gets a wider frame, and the
list button becomes two ovals.

The planets get no views in this build. They follow in Build 3, under
the rules this build makes.

The instrument: a Code session in the website, by
`METHOD_MODEL_EFFORT.md`.

## The setup, as Tony settled it (Dec 17, 20:27: "Okay. All the possibilities are hard to anticipate. I think this is settled as far as I can see.")

His objectives, 19:44: "1) the three views to ease entry for the new
visitor apply only upon the first entry from the front page 2)
transitions to new centers within the tree should not lose ticked rows
unless we reset but also do not keep the view buttons. Any other
ticked rows also remain. 3) center button only moves the center body
without changing ticked rows 4) home goes back to the starting center
object without changing ticked rows"

The twelve items, numbered as on L-593:

1. A front-page line opens a scene: one starting body at the middle,
   its opening rows ticked.
2. The lines for the Sun, Earth and, when built, the seven planets
   also show World, Measured and Everything, World pressed. An entry
   aid, not a menu.
3. Each ticks the starting body's rows for that view.
4. On entry nothing is ticked but what World ticks. The three buttons
   set the starting body's own rows and nothing else; a row of another
   body ticked by hand is not unticked by them.
5. The grid is on in all three. Tony: "the World view should have the
   grid. This is the most glaring change."
6. A tick changes that one row.
7. Centre on moves the middle to that body and changes nothing ticked.
8. When the middle leaves the starting body, World, Measured and
   Everything go and do not come back; everything ticked stays ticked,
   the starting body's guide lines too. Tony, asked whether they come
   back when the middle returns: "no. The 3 views are an entry point
   only not a menu."
9. Home moves the middle back to the starting body and changes
   nothing ticked; it frames every ticked body, as Home does today.
10. Reset puts everything back as the line opened it: the rows, the
    middle, the frame, the three buttons with World pressed.
11. A box opened by the visitor's own tick shows what we see; a shell
    not yet written in three parts shows its whole text.
12. The i panel always holds every sentence.

Two edges he ruled, 20:31 and 20:34:
- Go To moves the middle too, so it can take the three buttons away
  ("1. Yes"). From Earth's line, Go To on the Moon keeps them (the
  middle stays Earth); Go To on Mars removes them (the middle becomes
  the Sun).
- A shell gets the wider frame wherever it sets the frame, a view's
  opening included ("Yes"); a body or its orbit keeps 20 percent, and
  with both drawn the farther decides.

Settled by the coordinating session as method, said to him and not
corrected: a shared link does as it does today; Show me around is not
touched.

## What was read

- THE THREE BUTTONS belong to the room: `ROOM_VIEWS_BODY` is fixed by
  the address (`?exhibit=earth`, `?exhibit=sun`), and `roomViewRows`
  returns Earth's fold or the Sun's shells wherever the middle is.
  Only the guide's Earth ends: `viewShiftTo` calls `roomViewsGuestOff`
  when `roomViewsGuest` is on and the new middle is not Earth ("The
  middle has left Earth: the bar gone, the grid back, every box
  whole. The rows stay ticked").
- WHAT MOVES THE MIDDLE: Centre on; Go To (`ssGo`: "what the body
  circles at the middle -- a moon's planet, else the Sun"); Home
  (`ssHome`: the Sun); Reset (`ssReset`, then `ssSceneReset` in a
  front-page line's scene).
- HOME (`ssHome`, `ssHomeAtSun`): the middle to the Sun, the opening
  camera angle, the list closed, the frame holding every body ticked;
  with nothing ticked, what the room opened on is put back.
- THE GRID: served. Earth's and the Sun's `views` blocks in
  `data/objects_config.json` have `grid: false` in World and `true`
  in Measured and Everything.
- A VIEW'S OPENING AND RESET (`roomViewSet`, `roomViewFrameR`): each
  shell of the step by its whole shape, the Moon by its whole orbit,
  each times `sunFrameMargin()` (1.2 in this room), the farthest
  taken, then fitted across the picture's narrow side.
- A SHELL'S FRAME since Build 1: `SHELL_FRAME_MARGIN = 1.2`, used for
  a tick and Go To, and for the upright phone's fit in `sunFrameOn`
  and `viewFoldFrameR`. One tap of the zoom buttons is
  `NAV_ZOOM_FACTOR`, 1.6.
- THE LIST BUTTON since Build 1: one element, `#sun-drawer-btn`, with
  the count inside it, `#sun-drawer-outside`; `ssButtonLanding(onCount)`
  sends a tap on the count to what is outside and any other tap to the
  row the button names.

## What to build

1. THE STARTING BODY. The page knows, from how it opened, which body
   it started on: Earth for Earth's line, the Sun for the Sun's line
   and for every Sun-centred opening, a scene's centre for a planet's
   line. Part 1 says how each way in sets it, a shared link included.
2. THE BUTTONS LEAVE (item 8). In the Sun's and Earth's rooms, when
   the middle leaves the starting body by any control, World, Measured
   and Everything go. Nothing ticked changes, guide lines included.
   Each box then shows what it shows with no view pressed. They do
   not return when the middle comes back. One mechanism for the rooms
   and the guide's Earth, not two.
3. RESET (item 10) brings them back, World pressed, with the opening.
   A new entry from the front page does too.
4. HOME (item 9) moves the middle to the starting body. Its frame,
   its camera angle, the closed list and its one case of putting the
   opening back are as today. In a Sun-centred opening nothing
   changes.
5. THE GRID (item 5): on in World for Earth and the Sun, by the store
   writer, with a `_declared` that cites Tony's words of Dec 17, 2026
   and this brief. A config change is not deployed until the cache is
   rebuilt (gallery-cache-builder); Part 1 says whether this one
   reaches the cache.
6. A SHELL'S WIDER FRAME. Where a shell sets the frame, the frame is
   one zoom tap wider than Build 1's: 1.2 times 1.6, so 1.92 times the
   shell. It reaches a tick, Go To, the upright phone's fit for
   those, and a view's opening and Reset where the farthest thing the
   step draws is a shell. A body, a moon's orbit and any orbit keep
   20 percent. Named constants, one for the shell and one for the tap
   it is derived from; no bare 1.92 in the code.
7. TWO OVALS. Tony: "the visitor read the button as one button. I
   would suggest two ovals one with the name and a second if there
   are outside objects". The first oval holds the name; a tap opens
   the list at that row. The second holds the count ("2 outside") and
   shows only when something ticked is outside the picture; a tap
   opens the list at those rows. A long name is cut short so the
   second oval fits beside it at 320 px wide. The button that reads
   "N not drawn" names no row and stays one oval.
8. `INTERACTIVE_AS_BUILT.md`: each of the seven.

NOT CHANGED by this build: which rows each of Earth's and the Sun's
views ticks; their boxes under a view (description, figures, whole,
until L-588 (Earth's crust and the Sun's photosphere)); any served
word; Centre on; a tick; Show me around; the seven planets' scenes;
the Pluto system's line.

## Part 1: on a scratch copy, reported to Tony before any edit

1. THE STARTING BODY for each way in, by name: the Sun's line, Earth's
   line, a planet's line, the Pluto system's line, Explore,
   Everything, the plain address, a shared link, Show me around.
2. THE MAP of every place the three buttons are shown, pressed or
   hidden, and the one mechanism proposed for item 8.
3. THE FRAMES, measured on the page at 375 x 812 and at a desktop
   size, before and after, in AU: the Sun's three openings and their
   Resets; Earth's three and their Resets; Go To on the Sun's
   photosphere in Everything; Earth's crust by Go To; Mercury's crust
   ticked from its line; the Alfven surface ticked beside the inner
   planets; the heliopause ticked. Say for each which thing sets the
   frame. Expected from reading, not measured: the Sun's three and
   Earth's Measured and Everything widen; Earth's World does not (the
   Moon's orbit).
4. HOME: what it does from Earth's line after Centre on Mercury, and
   after Go To on Mars, before and after.
5. THE TWO OVALS: a sketch in words of the markup, and the widths at
   320 px with the longest served name.
6. Whether the grid's change reaches the served cache.

STOP and report to Tony, before any edit, if: Earth's World opening
would move; a way in has no clear starting body; Show me around would
behave differently; Reset cannot bring the buttons back; a served
word would change; anything in a planet's scene would change.

## Checks

- A walk case for each rule, each shown red once on a planted copy:
  from Earth's line, Centre on Mercury removes the buttons and
  changes no row; Go To on the Moon keeps them; Go To on Mars removes
  them; Home returns to Earth with no buttons and the same rows;
  Reset restores World with its buttons. The same from the Sun's line
  with Centre on Earth.
- The grid on in all three views of both rooms.
- The frames of Part 1, as expected numbers in the walks.
- The two ovals: the name's tap and the count's tap, each landing
  where it should; one oval when nothing is outside; one oval for "N
  not drawn"; nothing cut off at 320 px.
- The guide walk, the Scene walk, the Reset walk, the Surface walk
  (156 sentences of 7 surfaces), the Hover budget: each named in the
  report with what, if anything, changed in its expectations.
- The website's run, whole, on a push copy: its closing line as
  printed.
- No new row is expected. If one is added, its dashboard button is
  owed in the orrery and the closing report says so.

## Tony's phone look

1. Earth's line: World, with the grid.
2. Measured, then Everything: the grid stays on.
3. Centre on Mercury: the three buttons are gone; everything is still
   ticked, Earth's Sun line too; Mercury is its symbol.
4. Home: Earth at the middle; no buttons; everything still ticked.
5. Reset: Earth's World again, with its buttons.
6. Earth's line: Go To on the Moon, the buttons stay. Go To on Mars,
   the buttons go.
7. The Sun's line, each of the three views: where the Sun's ball or a
   shell is the farthest thing, it fills about half the width.
8. The Sun's line: Centre on Earth, the buttons go. Home: the Sun at
   the middle, no buttons.
9. Mercury's line, tick its crust: the globe fills about half the
   width.
10. Tick two things so one is outside the picture: two ovals. The
    name opens the list at that row; the count opens it at what is
    outside.
11. Show me around: as before.

## Not in this build, by name

- A planet's three views for seven planets: Build 3, briefed after
  this build's phone look. L-558 (the folds after Mars), its note of
  Dec 17, 20:50, lists what Build 3 keeps and what changes.
- Earth's crust and the Sun's photosphere in three parts, and their
  boxes one part a view (L-588).
- The Pluto system's views (L-587 (a feature of a body drawn at
  another's place)).
- Mars's crust cross (L-594 (Mars's crust cross)), the two dashboard
  buttons, L-590 (the Moon's crust cross on its axis line), L-591
  (Mercury's dipole cross out of view), the skills' sentences: the
  next orrery build.
- A link on a planet's row to its front-page scene: an idea, not
  ruled (L-593).

## Closing

The checks as read; the files changed, by name; what changed in a
walk's expectations, by name; Tony's run order (the website, every
changed file and the cache in one commit; then the orrery's ledger
and Where We Are, edited by section; then the live check) and his
phone look; what is owed, by name; the token count as the environment
prints it. The ledger: notes on L-593, L-578 and L-558. One writer in
a folder: ask Tony before writing in his orrery folder.

## The one starter prompt

```
This is a build session in the website repository,
tonyquintanilla.github.io: Build 2, the five controls (L-593), a
shell's wider frame (L-578) and the list button as two ovals. Start
from the orrery's documentation/WHERE_WE_ARE.md, then read
documentation/COORD_L593_five_controls_build_brief_20261217.md whole,
and L-593 in the ledger. Do not use the older brief's Build 2. First
the session-start gates, and that the orrery's HEAD holds this brief
and the website's last night is clean. Then Part 1 on a scratch copy;
report it before any edit, and stop at the brief's stops. Tell me in
a sentence what you are doing as you go. Close with the checks as
read, the files changed, my run order and phone look, and the token
count.
```

Brief written December 2026 with Anthropic's Claude Fable 5.2.
