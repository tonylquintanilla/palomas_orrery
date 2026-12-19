<!-- Doc-Kind: hand | Build brief for the website, from Tony's phone look of Build 3 and the design talk of Dec 18, 2026, 21:40 to 22:17: the short website session, first in slice 4. The list's search found before it is fixed (L-598); a press on World, Measured or Everything opens the surface's box (L-597); the guide's last card and the front page's words (L-595); the "5 not drawn" button and push 8's two checks (L-578). Carries the one starter prompt. -->
# Build brief: the short website session, first in slice 4 (website; L-598, L-597, L-595, L-578)

Built on orrery f15147f835a184fcd1bcb8fdbe3993a6ffd21fb1 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 386e27fcc01ce642212313c48156f6ffcc7f2e83 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 18, 2026, 22:25 Chicago. NOT IN THAT COMMIT
when this was written: this brief and the close of Dec 18, 22:30 (the
ledger, the history file, the caps page, Where We Are, a handoff), in
Tony's orrery folder for his push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Fable 5.2, no code). Every
"read" below was read at the two commits above; every "not read" is
yours to read. Tony's words are on the four ledger items named in
each part. Search the ledger and `LEDGER_HISTORY.md` together:
`python ledger_index.py --find WORDS`.

## The job, in one sentence

Make the three view buttons show their words when pressed, find and
fix the search that lands on a moon, and build the small changes to
the guide's last card and the front page that Tony ruled on Dec 18.

## What a visitor gets, as Tony settled it

Four parts, in the order they are built. Tony's "yes" of Dec 18,
22:17 put them in one session, first in slice 4.

A. THE SEARCH (L-598 (the list's search shows a moon's row)). Not
   ruled: its cause is not known. Tony's test, from Explore the solar
   system: a search for Mercury, Venus, Earth or Jupiter shows that
   row, and Pluto the Pluto system's; a search for Mars shows
   Phobos's row, Saturn Iapetus's, Uranus Umbriel's. Part 1 finds the
   cause. The fix is on his word.

B. A PRESS OPENS THE WORDS (L-597 (a press opens the words)). His
   rulings of Dec 18; line 4 is part of the choice he took in line 1:
   1. A press on World, Measured or Everything opens the surface's
      box in that view's words. ("yes"; "1")
   2. On all nine lines: the seven planets, Earth (its crust) and the
      Sun (its photosphere). Show me around stays as it is. ("1")
   3. Nothing opens on arrival or after Reset. A press on World,
      though already pressed, opens World's words. ("1")
   4. One tap on the picture closes the box, as now.
   Why: on six planets (Mercury, Venus, Mars, Saturn, Uranus,
   Neptune) the three views draw the same picture, and a press today
   closes any open box, so the buttons look dead.

C. THE GUIDE'S LAST CARD AND THE FRONT PAGE'S WORDS (L-595 (the
   guide's last card and the front page's words)), five changes, each
   with his words there:
   1. The Tutorial switch's two sentences become "On. The short guide
      runs the next time you tap Explore the solar system." and "Off.
      Turn it on to see the short guide again the next time you tap
      Explore the solar system."
   2. While a guide card points at a row, opening the list lands on
      that row.
   3. The last card's button reads "Take me where we started". A tap
      ends the guide, turns Tutorial off as now, and opens the front
      page at its foot, where the two buttons and the Tutorial switch
      are.
   4. A small link on the last card, "Stay here", where the other
      cards have "Skip the guide": it closes the card and changes
      nothing else.
   5. "Everything in the orrery" opens the list at its top, the Sun's
      row first. The page's own list button still lands on the
      highlighted body.
   Both front-page buttons stay. The Sun's row keeps no tick box, and
   Center on Sun stays as it is.

D. TWO SMALL THINGS OWED (L-578 (visitors may stop at the opening
   view)):
   1. The Sun-centred start's button. Tony, Dec 14: "this includes the
      sun from the front page. The four inner planets are drawn. The
      button should say, '5 not drawn' and open at Jupiter as the
      first one." Not ruled: which five. The coordinating session's
      reading is Jupiter, Saturn, Uranus, Neptune and the Pluto
      system.
   2. Push 8's two drawer-walk checks (a group's Reset after zooming;
      an untick with Jupiter at the middle) are folded into the
      walk's planted run, so a night proves they can fail.

## What was read

- `interactive.html`: a view button's click runs `roomViewSet(key,
  false)`, whichever button is pressed; arrival and Reset run
  `roomViewSet(first step, true)`. `roomViewSet` closes any open box
  (`sunLabelClose`). The same click also signals the guide
  (`guideSignal("view", ...)`), so the guide's views card presses
  through this code; the guide's Earth is told apart by
  `roomViewsGuest`.
- The served `data/objects_config.json`: on all nine lines the first
  shell World names is the surface: the Sun's `photosphere`, a rocky
  planet's `crust`, a giant's `one_bar_level`. The Sun's World also
  draws `chromosphere`.
- `gallery/room_views.js` (`boxText`) and
  `gallery/feature_renderers.js` (`box_parts`, `box_cut`): the
  surface's box already follows the view on all nine. Tony's retest on
  Mars's crust, Dec 18: "yes, the words change."; "the 3 texts are
  printed."
- The search: typing calls `ssFindSet`, then `renderSunDrawer`
  (`ssFindMount`); the rows come from `SolarSystemDrawer.searchHits`.
  The page moves the list's scroll in `ssOpenAsked`,
  `ssSceneScrollNow`, `guideScrollTo`, `ssPicScroll`, `ssFold` and
  `sunDrawerToHandle`; `renderSunDrawer` itself names none of them.
  The coordinating session's reading, not proven: the shortened list
  shows from wherever the list stood before.
- Not read: what `renderSunDrawer` calls; where the front page stands
  when the room goes back to it, and how it is opened at its foot;
  what the walks and the front page's checks hold of the old words
  and of a press closing a box; how the scene count is worked out at
  the Sun-centred start (`ssSceneLeftOut` counts for a front-page
  scene only, as read Dec 14).

## Part 1: on a scratch copy, reported to Tony before any edit

Report in plain sentences, one finding to a line, and stop for his
word where marked. A number or a behaviour you tell him is measured
or read first.

- THE SEARCH. Repeat his eight steps in Chrome at a phone's size.
  Say what shows after each, and the cause. Say whether the planet's
  row is in the results and off the screen, or not in them; and
  whether the fault is older than Build 3 (website 47259cba is the
  commit before it). Propose the smallest fix. STOP for his word.
- A PRESS. Say how the page knows which row is the surface on each
  of the nine, and which trace's box opens. Say what a press does
  when the visitor has unticked the surface. STOP if the guide's
  views card would change in any way a visitor sees.
- THE FRONT PAGE AT ITS FOOT. Say how the room returns to the front
  page and how it lands at the two buttons and the Tutorial switch.
- "5 NOT DRAWN". Say which bodies the count would name at the
  Sun-centred start and why. STOP: the five are his to confirm.
- THE SIZE. If the whole is more than one session's work, say so and
  propose the split: A and B first, as one push.
- STOP for anything in this brief that the code contradicts.

## Checks

- The website's whole run on a push copy, read from its output.
- The Scene walk: on each of the nine lines, a press on each view
  leaves the surface's box open in that view's words; arrival and
  Reset leave no box; a tap on the picture closes it.
- The drawer walk: his search test, with a check that fails on
  today's page; push 8's two checks in the planted run.
- The guide walk in Chrome: the last card's new button and its "Stay
  here" link; the list landing on the pointed row; all else as
  before.
- Each new check shown red once on a planted fault, by name.
- A dashboard button for any new run row, in the orrery.

## Tony's phone look

Write it as a Mode 5 checklist of numbered lines, each with a "Look
for:" and a "--" for his answer, after the push and the live check.
Name each control by the words on the screen. It covers at least:
Mars's line, a press on each of the three; Jupiter's line, Measured,
and Venus's line, Everything, the two tallest boxes (line 12 of his
look of Build 3, not yet tested); Earth's line and the Sun's line, a
press on each view; no box on arrival or after Reset; his eight
search steps; Show me around to its last card, "Take me where we
started" and "Stay here"; the Tutorial switch's two sentences;
"Everything in the orrery"; the Sun-centred start's button.

## Not in this build, by name

The Pluto system's three views (L-596); Mars's crust cross (L-594),
an orrery change; Earth's crust and the Sun's photosphere in the
three parts (L-588); any served word; any change to what a view
draws; Center on, Home and Go To.

## Closing

The checks as read; the files changed, by name; what changed in a
walk's expectations, by name; Tony's run order (the website, every
changed file in one commit; then the orrery's ledger, history file
and Where We Are, edited by section; then the live check) and his
phone look; what is owed, by name; the token count as the environment
prints it. The ledger: notes on L-598, L-597, L-595 and L-578, each
note's first line its stamp; run `python ledger_index.py
LEDGER_CONSOLIDATED.md`, then `--check`, then `doc_index.py --caps`
(the ledger's cap is 22500 since Dec 18). One writer in a folder: ask
Tony before writing in his orrery folder.

## The one starter prompt

```
This is a build session in the website repository,
tonyquintanilla.github.io: the short website session, first in slice
4 (L-598, L-597, L-595, L-578). Start from the orrery's
documentation/WHERE_WE_ARE.md, then read
documentation/COORD_L597_L595_short_website_session_brief_20261218.md
whole, and L-597, L-598 and L-595 in the ledger. First the
session-start gates, and that the orrery's HEAD holds this brief and
the website's last night is clean. Then Part 1 on a scratch copy;
report it before any edit, and stop at the brief's stops. Tell me in
a sentence what you are doing as you go. Close with the checks as
read, the files changed, my run order and phone look, and the token
count.
```

Brief written December 2026 with Anthropic's Claude Fable 5.2.
