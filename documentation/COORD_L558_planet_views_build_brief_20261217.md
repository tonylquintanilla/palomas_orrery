<!-- Doc-Kind: hand | Build brief for the website, from the design talk of Dec 17, 2026: two builds, each its own Code session and push. Build 1, four things from Tony's phone look (the list bug L-592, a shell's frame at 20 percent, the i panel closed by a tap elsewhere, the i panel holding every sentence). Build 2, a planet's three views for seven planets. Starter prompts at the end. Communication; written once. -->
# Build brief: Tony's four from the phone look, then a planet's three views (website; L-558, L-592)

STATUS, Dec 17, 2026, 20:50 (a coordinating session, Claude Fable 5.2):
Build 1 below is BUILT AND PUSHED (website 09689d28). BUILD 2 BELOW IS
SUPERSEDED; do not start it. Tony's phone look of Build 1 led to a
second design talk, L-593 (the five controls), which changed what the
three view buttons are, where Home goes, the grid in World and a
shell's frame. Build 2 is now
`documentation/COORD_L593_five_controls_build_brief_20261217.md`. A
planet's three views become Build 3, briefed after that build's phone
look; L-558 (the folds after Mars), its note of Dec 17, 20:50, lists
what Build 3 keeps from the section below and what changes.

Built on orrery bfd078bf29047f5c2fd605f71ad32b3ce256f7bd at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website b036fd2078e697b6b81de067f2cd6aa0d74dcc6b at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 17, 2026, 11:45 Chicago. NOT IN THAT COMMIT
when this was written: this brief and the close of Dec 17, 11:20 (the
ledger, Where We Are, `HANDOFF_coord_20261217_planet_views_talk_close.md`),
in Tony's orrery folder for his push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Fable 5.2, no code). Every
"read" below was read at the two commits above; every number was
measured there. The talk, Tony's words and the measurements are on
L-558 (the folds after Mars), its note of Dec 17, 11:20. The bug is
L-592 (the list opens at the wrong row). The frame's ruling is on
L-578 (visitors may stop at the opening view), its note of that hour.

## The job, in one sentence

Build 1 fixes four things Tony found on his phone; Build 2 makes a
planet's front-page line open as Earth's does, on its globe, with its
moons and three view buttons.

Two builds, each a Code session in the website and a push of its own,
Build 1 first. They are separate problems, and Build 2 stands on the
frame and the i panel as Build 1 leaves them. The instrument for each:
`METHOD_MODEL_EFFORT.md` (Build 1 holds a fault whose cause is not
known, so its row is "A page misbehaving, cause unknown").

## Tony's rulings both builds stand on (Dec 17, his words)

- THE FRAME: "I think this view of the sun argues for a +20% framing."
  Taken as his ruling, said to him and not corrected: a ticked shell,
  and Go To on a shell, are framed at the shell plus 20 percent in
  every room. This replaces "A tick or Go To on a shell in the Solar
  System room keeps its 10 percent." (his ruling of Dec 9 and 10).
- THE I PANEL CLOSES: "we should be able to close the i panel with a
  tap elsewhere like the hover."
- THE I PANEL HOLDS EVERYTHING: "the i panel should consistently hold
  all the words of the 3 views too."
- THE BUG: "Bug: when on a row and I tap it to open it again to see its
  hover, the tree jumps back to the first checked item. See the
  uploaded example with Mars."
- A PLANET OPENS AS EARTH DOES: "I am thinking of each planet similar
  to earth in the 3 views, with Pluto shown with the barycenter and
  the double planets." Asked whether a planet's front-page line should
  open on its globe, with its moons, as Earth's line does: "Yes, and
  add the shells as we rewrite them. Venus would open on its globe.
  Mercury on its globe and the sodium tail when we rewrite it." This
  replaces his Dec 13 word for what a planet's line opens on (the
  symbol, the surface unticked).
- SEE AGAINST MEASURE: "what we can see vs what we can measure should
  center on visual whether by telescope or eye. Measured are other
  sensors than visual, infrared, temperature, etc." And of a
  spacecraft's camera in visible light: "I would say yes for the
  visual spectrum. It's what the lay reader thinks as "see".
  Telescopes are mostly cameras too."
- THE BOX UNDER A VIEW: "A", to "Each view's box shows its own part"
  (World what we see, Measured what we measure, Everything what we
  infer; the i panel holds all three).
- THE PLUTO SYSTEM: "A", to "Seven planets now, the Pluto system
  after". Its line is not touched by either build (L-587 (a feature of
  a body drawn at another's place)).

Standing, and not changed here: Centre on a planet from the list
keeps the symbol and opens no views (his rulings of Nov 6 and Nov 9),
as Centre on Earth does outside the guide; a planet's moons in its
scene are the lists chosen once on Dec 12 (R4, "a one-time rule"); a
view's opening and Reset frame the farthest thing drawn plus 20
percent (Dec 11); an untick keeps the view (Dec 13, 18:37); Reset in a
scene goes back to that scene (Dec 12, 16:06); the Hover budget's
ceiling of 17 lines is not raised (Dec 16, "C.").

## Session start, both builds

1. The gates: both HEADs; the website's working copy equal to GitHub
   and clean; each skill read, with its version line (CLAUDE.md).
2. The orrery's HEAD holds this brief. If it does not, stop: Tony has
   not pushed the close of Dec 17.
3. The website's last night is clean. Name the commit it pulled.
4. For Build 2 only: Build 1 is pushed, its night clean, and Tony's
   run record carries his phone look of it.

Each build has a Part 1 on a scratch copy, reported to Tony before
any edit in his folder, and waits for his go-ahead. Say in a sentence
what you are doing as you go.

# Build 1: the four from the phone look

## What was read, and what was not

- THE LIST'S LANDING. The list opens at the row its button names
  (`sunDrawerToHandle`, called by `setSunDrawer(true)`; the page's
  comment gives it as Tony's ruling of Nov 16). A tap on a ticked
  shell's name closes the list, frames the shell and shows its box
  (`drawerWireShell`, then `sunFocusOn` and `sunLabelShow`). In Tony's
  screenshot (L-592 has it in words) the trail reads "Solar system >
  Mars > Crust" and the list stands at "Earth: Crust", Earth's shells
  ticked in the same scene. NOT FOUND by reading: the cause. A shell's
  group is named by its label (`legendgroup: label`,
  `gallery/feature_renderers.js`), so the two crusts do not share a
  key there; `ssFoldBuild` keeps the focus by its key across a rebuild.
- THE FRAME. `SHELL_FRAME_MARGIN = 1.1` and `sunFrameMargin()`, whose
  default is 1.1 and the Solar System room's 1.2 (`frameMargin`), in
  `interactive.html`. Other 1.1s there are other things and are not
  this ruling's: `VIEW_FIT_MARGIN` (the phone's narrow side),
  `SUN_LINE_PAST` (Earth's Sun line), the arrival's own lines. A
  sphere's group is measured to its info cross, at 1.05 times its
  radius (the comment above `sunGroupRadius`).
- THE I PANEL. `wireInfoToggle` toggles it from the i button; no
  other closing was read. `renderSunInfo` prints a shell's words and
  reads no view, so a view does not cut it. NOT MEASURED: whether, for
  any served shell, the whole box holds a sentence the i panel lacks.

## Part 1: on a scratch copy, reported before any edit

1. THE BUG, on the real page in a browser. Reproduce: two bodies'
   shells ticked (Earth's and Mars's crust), a tap on the second's
   name, the list opened again. Report the cause in a sentence, the
   function, and whether it is older than the surfaces' build of Dec
   17 (website b9f861a7). Report which walk checks the list's landing
   and whether it holds a case with two bodies' shells.
2. THE FRAME'S MAP. Every place a frame's margin is set or used, by
   name, and for each: what it frames, its number today, and whether
   the ruling reaches it. Then, measured, the half-range before and
   after for: Mercury's crust ticked from its scene; the Sun's
   photosphere by Go To in the Sun's room in Everything (Tony's
   screenshot); Earth's crust by Go To in Earth's room; the Alfven
   surface ticked beside the inner planets. And every opening and
   Reset frame of the Sun's and Earth's three views, which must not
   move.
3. THE I PANEL'S WORDS. For every served shell and feature, by name:
   each sentence its whole box holds (no view pressed) that its i
   panel does not print. A count and the names. For the seven
   planets' surfaces the answer should be none.
4. THE I PANEL'S CLOSING. What closes the box today (the "hover"
   Tony names), and what a tap elsewhere would also reach: the
   picture, the list button, the view buttons. Say what you propose
   each does.

STOP and report to Tony, before any edit, if: the bug's cause lies
outside the list's own code (served data, the renderers, a fold's
build); the frame change would move any opening or Reset; item 3
finds sentences that need a served field the config does not hold;
anything would change a served word.

## Part 2: the build, on his go-ahead

1. L-592: fix the cause, not the symptom. Add the case to the walk
   that checks the list's landing, with a planted fault the walk
   catches.
2. The frame: a ticked shell, and Go To on a shell, at 20 percent in
   every room. One named constant for it. The walks' expected frames
   follow, each changed number named in the report.
3. The i panel closes with a tap elsewhere, as the box does. The i
   button still opens and closes it. A link inside the panel still
   opens. The first visit's note on the i button keeps working.
4. The i panel prints every sentence the whole box holds, for every
   shell item 3 named, in the box's order. No sentence is reworded.
5. `INTERACTIVE_AS_BUILT.md` in the website: each of the four.

## Checks, Build 1

- The website's run, whole, on a push copy (interactive-exhibit,
  "Phone first"): its closing line as printed, and the name of every
  row whose expected value changed.
- Each new or changed check, broken once to show it can fail.
- The Surface walk, unchanged: 156 sentences of 7 surfaces.
- No new row in the run is expected. If one is added, its dashboard
  button is owed in the orrery and the closing report says so (the
  rule in interactive-exhibit; Tony: "adding ths is part of the
  skill.").

## Tony's phone look, Build 1

1. Mercury's line, the surface ticked: the globe sits in the picture
   with room around it.
2. The Sun's room, Everything, Go To on the photosphere: the ball no
   longer touches the sides.
3. Earth's and Mars's crust both ticked; tap Mars's Crust row; open
   the list again: it stands at Mars's Crust.
4. Open the i panel; tap the picture: it closes. Open it again with
   the i button; tap a link in it: the link opens.
5. Earth's crust: the i panel holds every sentence its box does.

# Build 2: a planet's three views, for seven planets (SUPERSEDED Dec 17, 20:50)

## What was read

- THE THREE BUTTONS show on `?exhibit=earth` and `?exhibit=sun`
  (`ROOM_VIEWS_BODY`), and in one more case: while the guide's Center
  on Earth holds Earth at the middle of the Solar System room
  (`roomViewsGuest`, `roomViewsGuestOpen`, `roomViewsGuestOff`: "The
  middle has left Earth: the bar gone, the grid back, every box
  whole. The rows stay ticked"). The logic with no browser is
  `gallery/room_views.js` (`ROOMS`, `BOXES`, `STEP_FIELDS`, `read`,
  `draws`, `boxText`). A step is served, never typed: the body's
  `views` block in `data/objects_config.json`, written by
  `tools/store_writer.py` (`add_views`).
- A PLANET'S LINE opens `?scene=<planet>` in the Solar System room
  (`SCENE_ASKED`; `rooms.solar-system.scenes`). Mercury's scene today:
  `{"centre": "mercury", "drawn": ["mercury"]}`. Jupiter's draws
  Jupiter, its eight moons, `jupiter.halo_ring`, `jupiter.main_ring`,
  `jupiter.amalthea_gossamer`, `jupiter.thebe_gossamer` and
  `jupiter.radiation_belts`. Saturn's draws Saturn, nine moons and
  seven rings. No scene draws a surface (the Scene walk's
  `surfaceAddrs` says "unticked everywhere").
- SERVED TO DRAW for a planet's own part of the list: Mercury, Venus,
  Mars, Uranus, Neptune, the surface alone (`interior.crust` or
  `interior.one_bar_level`); Jupiter and Saturn, the surface and the
  rows their scenes name.
- THE BOX of a surface as built: its name, what we see in bullets,
  the radius line. Its `measure` and `about` words reach the i panel
  only (`GalleryFeatures.SURFACE_PARTS`).

## What a visitor gets

1. A planet's front-page line opens its scene as today, and now on
   its first view, World, with the three buttons, labeled as Earth's:
   World, Measured, Everything.
2. WHAT EACH VIEW DRAWS, each view inside the next:

   | Planet | World | Measured adds | Everything adds |
   |---|---|---|---|
   | Mercury, Venus, Mars, Uranus, Neptune | the surface; the scene's moons | nothing yet | nothing yet |
   | Jupiter | the surface; its eight moons; its four rings | its radiation belts | nothing yet |
   | Saturn | the surface; its nine moons; its seven rings | nothing yet | nothing yet |

   So Jupiter's radiation belts leave what its line opens on (Dec 12,
   R4, drew them there) and come with Measured. The grid: off in
   World, on in Measured and Everything, as Earth's.
3. WHY JUPITER'S RINGS ARE IN WORLD, by Tony's cut (visible light, a
   camera's included). JPL, "First Evidence of Jupiter Ring"
   (https://www.jpl.nasa.gov/images/pia01484-first-evidence-of-jupiter-ring/):
   a Voyager 1 photograph of March 4, 1979; the ring had been
   invisible from Earth. JPL, "Jupiter's Ring Halo"
   (https://www.jpl.nasa.gov/images/pia00658-jupiters-ring-halo/):
   four Galileo images of November 8, 1996, through the camera's
   clear filter, 610 nanometers. JPL, "Jupiter's Gossamer Ring"
   (https://www.jpl.nasa.gov/images/pia00659-jupiters-gossamer-ring/):
   the same camera; before it, seen in one Voyager image. All read
   Dec 17, 2026. NOT READ: a page that names Thebe's gossamer ring
   apart from Amalthea's; the two are served as two rows and go
   together. These are drawing choices and reach no visitor's
   sentence.
4. THE BOX A TAP OPENS on a surface, in bullets as today:
   - World, and with no view pressed: its name, what we see, the
     radius line. As built; Tony passed it Dec 17.
   - Measured: its name and what we measure.
   - Everything: its name and what we infer.
   Measured for this brief, the orrery's words, in the order Mercury,
   Venus, Mars, Jupiter, Saturn, Uranus, Neptune. On a phone (the
   page's wrap at 34 characters): what we measure 9, 13, 24, 35, 27,
   29, 33 lines; what we infer 25, 36, 25, 33, 22, 27, 15. At the
   desktop's 70 characters: what we see 8, 8, 7, 10, 11, 12, 11; what
   we measure 5, 7, 10, 15, 11, 13, 15; what we infer 11, 15, 11, 15,
   9, 12, 7. None passes the ceiling of 17. Counted without the page's
   bullets at 70; the Hover budget's own count decides.
   A row with no three parts (a ring, the belts, a moon) keeps its
   whole box in every view.
5. THE I PANEL holds all three parts in every view, as built.
6. THE BUTTONS LEAVE when the view's middle leaves the planet, as the
   guide's Earth does; the rows stay ticked. Reset brings back the
   scene on World. Centre on a planet from the list, the Sun-centred
   openings (Explore, Everything) and a row ticked there are as today:
   no buttons.
7. A SHARED LINK from a planet's view: do as Earth's room does (Dec
   9: "a shared Earth link keeps its rows, no view pressed"). Report
   in Part 1 what that means for a planet's scene.
8. NOT TOUCHED: Earth's and the Sun's rooms and their boxes (L-588
   (Earth's crust and the Sun's photosphere) changes those later);
   Show me around; the Pluto system's line; any served word.

## The served shape, to confirm in Part 1

Proposed; report a simpler one before building if the code shows it.
- Each of the seven gains a `views` block by `store_writer.add_views`,
  three steps keyed world, measured, everything, with a `_declared`
  that cites Tony's rulings of Dec 17, 2026 and this brief.
- A step's `drawn` names the planet's own served rows; `guides` is
  empty; `grid` as above; `moon` says whether the scene's moons stay
  drawn (true where the scene lists any).
- `box` takes three new values for a row with three parts: see,
  measure, infer (`RoomViews.BOXES`, the writer's allow list). Earth's
  and the Sun's blocks keep description, figures and whole.
- ONE STORE FOR EACH FACT. The moons' lists stay in the scene. What a
  line opens on must not be held in two places that can disagree: the
  scene's shell rows and World's `drawn` are either one store, or two
  with a check in the run that they agree.
- The page reads a planet's views where it reads the guide's Earth's
  today. Whether `roomViewsGuest` is widened or replaced is yours to
  propose; one mechanism, not seven cases.

## Part 1: on a scratch copy, reported before any edit

1. The served shape, as proposed or changed, with one planet's block
   in full.
2. How the page will know a planet's views are on, and what turns
   them off; the functions touched, by name.
3. Where a surface's three parts will reach the box (today two of
   them reach the i panel only), and the box's lines in each view as
   the page counts them, phone and desktop, for all seven.
4. The scene check: what each of the seven scenes draws on arrival
   after the change, as the Scene walk will expect it.
5. Item 7 above, the shared link.
6. Whether the served cache holds any of this (a config change is
   not deployed until the cache is rebuilt; gallery-cache-builder).

STOP and report to Tony, before any edit, if: a planet's views
cannot be had inside the Solar System room; any box passes 17 lines
in the Hover budget's count; a served word would change; Earth's
room, the Sun's room or Show me around would behave differently;
the Pluto system's line would change.

## Checks, Build 2

- The Scene walk: each of the seven scenes opens with its surface
  drawn and the three buttons shown, World pressed; Jupiter's belts
  not drawn on arrival and drawn in Measured. A planted fault for each
  new expectation.
- The views' smoke test (the website's `documentation/smoke_arrival.js`,
  its views section): the seven blocks read with no problem; a box value outside
  the list is refused.
- Each view's box on a surface shows its own part and no other, for
  all seven, checked on the real page; the Surface walk's 156
  sentences unchanged.
- The Hover budget; the guide walk's measure of the bar at 320 to 375
  px wide, now in a planet's views too; the Reset walk.
- Centre on Jupiter from the list: the symbol, no buttons. The plain
  opening: unchanged.
- The website's run, whole, on a push copy: its closing line as
  printed. A new row's dashboard button is owed in the orrery and
  named in the closing report.

## Tony's phone look, Build 2

1. Mercury's line: the globe, the three buttons, World pressed. Tap
   the globe in each view: what we see, then what we measure, then
   what we infer. The i holds all three in each.
2. Venus's line, Everything, tap the globe: the tallest box, 36
   lines. Does it fit the screen?
3. Jupiter's line: the globe, the moons and the rings; no belts.
   Measured: the belts come. Tap the globe: 35 lines.
4. Saturn's line: the globe, the moons and the rings.
5. In Jupiter's view, open the list and Center on another planet:
   the buttons leave and the rows stay. Back on Jupiter's line, Reset:
   Jupiter's scene again, on World.
6. Explore, then tick Mars's surface from the list: no buttons, the
   box as today.
7. Earth's line and the Sun's: as before.
8. The Pluto system's line: as today.

## Not in either build, by name

- The Pluto system's views and Pluto's globe (L-587).
- Earth's crust and the Sun's photosphere in three parts, and their
  boxes changed to one part a view (L-588).
- Any new shell for a planet; Mercury's sodium tail; Venus's clouds,
  and with them Venus's crust moving to Measured and its two radar
  sentences moving parts (L-558's note of Dec 17, 11:20).
- The skills' sentences for all of this, the two dashboard buttons,
  L-590 (the Moon's crust cross on its axis line) and L-591
  (Mercury's dipole cross out of view): the next orrery build.
- The "5 not drawn" button and push 8's two checks (L-578).

## Closing, each build

The checks as read; the files changed, by name; what changed in a
walk's expectations, by name; Tony's run order (the website, every
changed file and the cache in one commit; then the orrery's ledger
and Where We Are, edited by section; then the live check) and his
phone look; what is owed, by name; the token count as the environment
prints it. The ledger: a note on L-558, and for Build 1 on L-592 and
L-578. One writer in a folder: ask Tony before writing in his orrery
folder.

## Starter prompts

One at a time. Build 2's is used only after Build 1 is pushed, its
night is clean and Tony's phone look of it is in his run record.

BUILD 1 (DONE, website 09689d28; do not use again):

```
This is a build session in the website repository,
tonyquintanilla.github.io: four things from my phone look of Dec 17
(L-592, L-578, L-558). Start from the orrery's
documentation/WHERE_WE_ARE.md, then read
documentation/COORD_L558_planet_views_build_brief_20261217.md: its
rulings, its session start and Build 1 whole. Do not start Build 2.
First the session-start gates. Then Part 1 on a scratch copy, the
real page in a browser for the list bug; report it before any edit,
and stop at the brief's stops. Tell me in a sentence what you are
doing as you go. Close with the checks as read, the files changed, my
run order and phone look, and the token count.
```

BUILD 2 (SUPERSEDED Dec 17, 20:50; do not use this prompt):

```
This is a build session in the website repository,
tonyquintanilla.github.io: a planet's three views for seven planets
(L-558). Start from the orrery's documentation/WHERE_WE_ARE.md, then
read documentation/COORD_L558_planet_views_build_brief_20261217.md:
its rulings, its session start and Build 2 whole. First the
session-start gates, and that Build 1 is pushed, its night clean and
my phone look of it in my run record. Then Part 1 on a scratch copy;
report it before any edit, and stop at the brief's stops. Tell me in
a sentence what you are doing as you go. Close with the checks as
read, the files changed, my run order and phone look, and the token
count.
```

Brief written December 2026 with Anthropic's Claude Fable 5.2.
