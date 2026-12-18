<!-- Doc-Kind: hand | Build brief for the website, from the design talk of Dec 18, 2026, 14:16 to 15:16: Build 3, a planet's three views for seven planets under L-593's rules, and Center on a body ticking that body's World rows. It takes what stands of the superseded Build 2 in COORD_L558_planet_views_build_brief_20261217.md. The Pluto system's three views are not in it (L-596). Carries the one starter prompt. -->
# Build brief: Build 3, a planet's three views for seven planets, and the new Center on (website; L-558, L-593)

Built on orrery 51c3d399b166c56e0c5b604ae9cd84274e1df7fd at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 47259cba at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 18, 2026, 15:20 Chicago. NOT IN THAT COMMIT
when this was written: this brief and the close of Dec 18, 15:40 (the
ledger, Where We Are, a handoff), in Tony's orrery folder for his
push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Fable 5.2, no code). Every
"read" below was read at the two commits above. Tony's words of Dec
18 are on L-558 (the folds after Mars), its note of Dec 18, 15:40.
The rules the buttons follow are the setup on L-593 (the five
controls), closed, with its item 7 amended that day. What each view
draws comes from the superseded Build 2 of
`COORD_L558_planet_views_build_brief_20261217.md`, restated here so
that file need not be opened.

## The job, in one sentence

Give each of the seven planets' front-page lines the three views,
World, Measured and Everything, opening on World, and make Center on
a body tick that body's World rows, so a planet looks the same by
either route.

## What a visitor gets, as Tony settled it (Dec 18)

The session's list, sent after his word of 14:43, nine items. Items 1 to 6 and 9 were
ruled on Dec 17; item 7 is his ruling of 14:41 and 14:43, item 8 his
"Yes, I do." of 15:09. Item 9 is restated after his design for the
Pluto system (L-596).

1. Each of the seven planets' front-page lines (Mercury, Venus, Mars,
   Jupiter, Saturn, Uranus, Neptune) opens on World, with World,
   Measured and Everything, World pressed, labeled as Earth's.
2. WHAT EACH VIEW DRAWS, each view inside the next:

   | Planet | World | Measured adds | Everything adds |
   |---|---|---|---|
   | Mercury, Venus, Mars, Uranus, Neptune | the surface; the scene's moons | nothing yet | nothing yet |
   | Jupiter | the surface; its eight moons; its four rings | its radiation belts | nothing yet |
   | Saturn | the surface; its nine moons; its seven rings | nothing yet | nothing yet |

   So Jupiter's radiation belts leave what its line opens on (R4 of
   Dec 12 drew them there) and come with Measured. Why Jupiter's rings
   are in World, by Tony's cut (visible light, a camera's included):
   three JPL pages, read Dec 17 and cited in the older brief, its
   item 3; they are drawing choices and reach no visitor's sentence.
3. THE BOX a tap opens on a surface follows the view: World, and no
   view pressed, its name, what we see and the radius line, as built;
   Measured, its name and what we measure; Everything, its name and
   what we infer (his "A" of Dec 17, 11:10). For five planets the
   three buttons change no row, only this box. A row with no three
   parts (a ring, the belts, a moon) keeps its whole box in every
   view. The i panel holds all three parts in every view, as built.
4. The grid is on in all three views (L-593, item 5).
5. Mercury's and Venus's lines open on the lone globe, framed at the
   shell's wider frame, 1.92 times its reach, as the Sun's World has
   opened since Build 2 (`SHELL_FRAME_MARGIN`).
6. The three buttons go when the middle leaves the planet by any
   control and return only with Reset, World pressed (L-593, items 8
   and 10). Built in Build 2 for any starting body (`ssStartMark`,
   `roomViewsLeave`); Build 3 gives the planets' lines the buttons.
7. CENTER ON A PLANET, new. It moves the middle to the planet and
   ticks that planet's World rows, the globe included. It unticks
   nothing, shows no three buttons, and frames as the planet's line
   opens. Tony, 14:35: "there is a third option, having the center on
   button open that system view." To "Center on adds the planet's
   front-page rows, unticks nothing, and shows no three buttons?",
   14:41: "Yes". To "Should Center on draw the planet's globe too, as
   its front-page line will?", 14:43: "Yes".
8. CENTER ON EARTH, outside the guide, does the same: Earth's World
   rows, Earth's Sun line among them, no three buttons. This replaces
   his Nov 10 "leave it out" for the Sun line on Centre on Earth from
   the Solar System view. Inside the guide nothing changes: the
   guide's Center on Earth still opens Earth's World with the three
   buttons.
9. NOT CHANGED: Center on Sun (his "Yes, like Home" of Nov 15), Home,
   Reset, Go To, a row's own tick, a shared link, the Sun's and
   Earth's own lines and their boxes, Show me around. Center on the
   Pluto system keeps what it ticks today (Pluto and Charon); its
   three views are L-596 (the Pluto system's three views), a later
   build.

WHAT ITEM 7 REPLACES, so no later session reads the old rule as
standing: his objective 3 of Dec 17 ("center button only moves the
center body without changing ticked rows"; L-593's item 7) now reads
"moves the middle and adds the body's World rows; never unticks";
his ruling of Nov 15 that Centre on keeps the symbol alone (L-535),
whose reason was the crust as a default ("the crust view is a legacy
default. we should remove it"); and his word of Dec 13 that Centre on
stays on the symbol alone. Told to him in the session's replies to his
words of 14:35 and 14:41, before each "Yes".

## What was read

- A PLANET'S LINE opens `?scene=<planet>` (`rooms.solar-system.scenes`
  in `data/objects_config.json`): `{centre, drawn}`. Rows drawn today:
  Mercury 1, Venus 1, Mars 3, Jupiter 14, Saturn 17, Uranus 8, Neptune
  6, the Pluto system 3. No scene draws a surface.
- CENTER ON (`ssCentreOn`, `interactive.html`) moves the middle and
  ticks what `ViewCentre.openingKeys` returns from the body's served
  `arrival` block: the shells in `drawn`, and what circles the body
  where `moon` is true ("Nothing is unticked: what was ticked stays
  ticked"). Served today for the seven and for Earth: `{"drawn": [],
  "moon": false}`, the symbol alone; the Pluto system's names
  `children` Pluto and Charon. Written by `tools/store_writer.py`
  (`add_arrival`). A centre whose part of the list is not drawn yet is
  drawn first (`ssFoldNeeds`, `ssFoldBuild`).
- THE THREE BUTTONS: `gallery/room_views.js` (`ROOMS`, `BOXES`,
  `STEP_FIELDS`, `read`, `draws`, `boxText`); a body's `views` block,
  served for the Sun and Earth only, written by `add_views`. Since
  Build 2 the page reads the starting body from the address
  (`ssStartMark`) and Home returns to it at the line's opening frame
  in the planets' lines (`navHomeButton`, `ssHomeAtStart`).
- THE GUIDE'S EARTH is the one case where Center on shows the three
  buttons (`roomViewsGuest`, set in `ssCentreOn` when the guide's card
  is "centre").
- EARTH'S SUN LINE is drawn in Earth's part of the list only in
  Earth's room (`roomViewsBody() === "earth"`, in `ssFoldBuild`), its
  length set by `sunLineFit`.
- NOT READ: what a shared link from a planet's view carries; how long
  three planets' World rows take to draw on a phone; whether the guide
  walk's Center on Earth and the new one share one path or two.

## What to build

1. The seven planets' `views` blocks, by `add_views`: three steps,
   world, measured, everything, each `drawn` as the table above, the
   grid on, a `_declared` that cites Tony's rulings of Dec 17 and 18
   and this brief.
2. The box's three values for a row with three parts, see, measure
   and infer (`RoomViews.BOXES` and the writer's allow list). Earth's
   and the Sun's blocks keep description, figures and whole; L-588
   (Earth's crust and the Sun's photosphere) changes those later.
3. A planet's line shows the three buttons and opens on World. One
   mechanism for every body with views, not seven cases.
4. Center on a body with a `views` block ticks its World rows and
   frames as its line opens, with no buttons. Center on Earth outside
   the guide the same, with Earth's Sun line.
5. ONE STORE FOR EACH FACT. After this build three served things
   could say what a planet opens on: its scene's `drawn`, its World
   step's `drawn`, and its `arrival`. They must be one store, or
   stores with a check in the run that they agree. Propose the
   simplest in Part 1.
6. The walks and checks changed to match, each new rule broken once
   on a planted copy and caught by name; the website's
   `INTERACTIVE_AS_BUILT.md`.

## Part 1: on a scratch copy, reported to Tony before any edit

Report in plain sentences, one finding to a line, and stop for his
word where marked.

- The served shape you propose for items 1, 2 and 5, and what the
  page reads where.
- Center on Mars from the Sun-centred start, as the visitor would see
  it: the rows ticked, the frame in AU at 375 x 812, the list
  button's words.
- THE PILE-UP, measured: Center on Jupiter, then Saturn, then Uranus
  from the Sun-centred start. Rows ticked, the time each Center on
  takes in Chrome at a phone's size, and the "N outside" count. STOP
  if any takes longer than the same tap does today by more than a
  second; say the number.
- Center on Earth outside the guide: the rows, the Sun line's length,
  and what in the guide's path is shared with it. STOP if the guide's
  Earth would change in any way a visitor sees.
- From Mars's own line, Center on Mars again after unticking a moon:
  what happens to the moon's row and to the buttons. Say it; the
  session's reading is that the row is ticked again and the buttons
  stay, since the middle has not left.
- A shared link from a planet's view: what it carries today and what
  it would carry. Do as Earth's room does (Dec 9: "a shared Earth
  link keeps its rows, no view pressed") unless the code makes that
  wrong; say so if it does.
- The box's line count in Measured and Everything for each of the
  seven, by the Hover budget's own count, against its ceiling. The
  older brief's counts (its item 4) were by a rough wrap.
- STOP for anything in this brief that the code contradicts.

## Checks

- The website's whole run on a push copy, read from its output.
- The Scene walk: each planet's line on World with the buttons; each
  view's rows; the buttons leaving and returning; Center on a planet
  from the Sun-centred start and from another planet's line.
- The Surface walk: each surface's box in each view, to the letter.
- The guide walk in Chrome, unchanged in what a visitor sees.
- A dashboard button for any new run row, in the orrery (the
  interactive-exhibit skill's rule; Tony, Dec 16: "adding ths is part
  of the skill.").

## Tony's phone look

Write it as a Mode 5 checklist of numbered lines, each with a "Look
for:" and a "--" for his answer, after the push, the night and the
live check. It covers at least: Mercury's line on World and its
frame; Mars's box in each of the three views; Jupiter's belts
arriving with Measured; the buttons leaving on Center on another
body and returning on Reset; Center on Mars from Explore the solar
system; Center on Earth from Explore, its Sun line; three planets
centred in turn; Show me around, as before.

## Not in this build, by name

The Pluto system's three views (L-596); Pluto's own globe and any
moon's surface (L-587 (a feature of a body drawn at another's
place)); Earth's crust and the Sun's photosphere in the three parts
(L-588); the guide's last card and the front page's words (L-595);
Mars's crust cross (L-594), an orrery change; any served word.

## Closing

The checks as read; the files changed, by name; what changed in a
walk's expectations, by name; Tony's run order (the website, every
changed file and the cache if it changed in one commit; then the
orrery's ledger and Where We Are, edited by section; then the live
check) and his phone look; what is owed, by name; the token count as
the environment prints it. The ledger: notes on L-558 and L-578. One
writer in a folder: ask Tony before writing in his orrery folder.

## The one starter prompt

```
This is a build session in the website repository,
tonyquintanilla.github.io: Build 3, a planet's three views for seven
planets and the new Center on (L-558, L-593). Start from the orrery's
documentation/WHERE_WE_ARE.md, then read
documentation/COORD_L558_build3_planet_views_brief_20261218.md whole,
and L-558's note of Dec 18, 15:40 in the ledger. First the
session-start gates, and that the orrery's HEAD holds this brief and
the website's last night is clean. Then Part 1 on a scratch copy;
report it before any edit, and stop at the brief's stops. Tell me in
a sentence what you are doing as you go. Close with the checks as
read, the files changed, my run order and phone look, and the token
count.
```

Brief written December 2026 with Anthropic's Claude Fable 5.2.
