<!-- Doc-Kind: hand | Build brief for the website, from the coordinating session of Dec 19, 2026: a press on World, Measured or Everything opens the surface's words; the three buttons leave on a new tick; the guide's step 4 in Tony's order, with Earth's Hill sphere (L-597); and the list landing on the guide's row (L-595 item 2). Carries the one starter prompt. -->
# Build brief: a press opens the words, the buttons leave on a tick, and the guide's step 4 (website; L-597, L-595 item 2)

Built on orrery 2520ace2f72ecef2655f30fd471b2d00052e595e at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 1395d9e90cdfe1ad5c8865683395a3483d6fdc97 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 19, 2026, 13:15 Chicago. NOT IN THAT COMMIT
when this was written: this brief and the close of Dec 19, 13:20 (the
ledger, the history file, Where We Are, a handoff), in Tony's orrery
folder for his push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Opus 5.5, no code). Every
"read" below was read at the two commits above; every "not read" is
yours to read. Tony's words are on L-597 (a press opens the words),
its notes of Dec 18 and Dec 19, in his words; this brief does not
repeat them. Search the ledger and `LEDGER_HISTORY.md` together:
`python ledger_index.py --find WORDS`. The earlier brief,
`COORD_L597_L595_short_website_session_brief_20261218.md`, part B,
and that session's Part 1 readings on L-597's note of Dec 19, 12:00,
are your starting point; do not repeat that Part 1.

## The job, in one sentence

Make World, Measured and Everything open the surface's words when
pressed, take the three buttons away when the visitor ticks a row the
view did not tick, and rebuild the guide's step 4 in Tony's order
with Earth's Hill sphere.

## What a visitor gets, as Tony ruled it

1. A PRESS OPENS THE WORDS (Dec 18, rulings 1 and 3; Dec 19, the
   guide included). A press on World, Measured or Everything opens
   the surface's box in that view's words, on all nine lines, the
   guide's Earth included. Nothing opens on arrival or after Reset;
   a press on World, though already pressed, opens World's words.
   One tap on the picture closes the box. Earth's and the Sun's boxes
   grow by view until L-588 (Earth's crust and the Sun's photosphere).
2. THE BUTTONS LEAVE ON A NEW TICK (Dec 19, 10:53 and 12:43). A tick
   or an untick of any row the pressed view did not tick takes the
   three buttons away, as a move of the middle does today
   (`roomViewsLeave`). A view's own ticks, and opening the list, do
   not count. Reset brings them back with World pressed (11:00,
   "Yes").
3. THE GUIDE WORKS BY THE SAME RULES (12:43), no exception of its
   own. Its step 4 ("Step 4 of 5") becomes, in Tony's order (12:09,
   12:53): "Tap Measured." first; the list lands on Earth's rows; a
   tick of Earth's Hill sphere, which takes the three buttons away by
   rule 2; then "Take me there", to Halley. Earth's crust box opens
   at the press, by rule 1.
4. THE LIST LANDS ON THE GUIDE'S ROW (L-595 item 2, ruled Dec 18,
   moved here Dec 19). While a guide card points at a row, opening
   the list lands on that row. Today the list left open moves to the
   row; the list the visitor opens opens at the highlighted body
   (Tony's two screenshots of Dec 19, 12:41).

## What was read

- `interactive.html`: a press runs `roomViewSet(key, false)`; arrival
  and Reset run it with `opening` true; it ticks what the step draws
  and closes any open box (`sunLabelClose`). The buttons leave in
  `viewShiftTo` when `roomViewsLeaving` says the middle has left the
  starting body; `roomViewsLeave` hides them; `roomViewReset` brings
  them back, World pressed. While the list is open a style rule hides
  them (`body.sun-exhibit.sun-drawer-open .room-views`).
- `gallery/first_guide.js`: STEPS, in order, turn, earth, menu,
  centre, moon (`wait: "tick"`, key moon), views (`wait: "view"`),
  comet (button "go", "Take me there"), halley, end. The step-4 cards
  are moon, views and comet. Their words are in WORDS.
- The guide's Center on Earth holds the Moon back on opening only
  (`roomViewsGuestOpen`). Earth's three served steps
  (`data/objects_config.json`) each draw the Moon ("moon": true), so
  "Tap Measured." draws it. Earth's Hill sphere (`hill_sphere`) is
  drawn by Everything alone, so after Measured it is unticked.
- `guideScrollTo` moves the list to the guide's row when the card
  comes up; the guide walk checks the Moon's row within 2 pixels of
  the list's top (`walk_first_guide.js`), the list left open.
- Not read: how a tick reaches the room's views (the tick's own path,
  `ssTick` and what calls it); which call opens the list from its
  button and where it lands (`ssOpenAsked`); the Hill sphere's row
  key and name in the list, and what its tick does to the frame;
  what the guide walk, the Scene walk and the drawer walk hold of a
  press closing a box and of the step-4 order.

## Part 1: on a scratch copy, reported to Tony before any edit

Report in plain sentences, one finding to a line. A number or a
behaviour you tell him is measured or read first.

- THE TICK RULE. Say where a visitor's tick and untick reach the room,
  and how a view's own ticks are told apart from the visitor's.
- THE GUIDE'S STEP 4. Draft the three cards' new words for Tony's
  order. Say what the visitor sees at each card on a phone: the box
  opened by "Tap Measured.", the card, the list, the Hill sphere's
  frame. STOP: the words are his to approve, word for word.
- THE LIST'S LANDING. Say how the list's button will land on the
  card's row, and that it changes nothing outside the guide.
- THE SIZE. If the whole is more than one session's work, say so and
  propose the split: rules 1 and 2 first, as one push; rules 3 and 4
  second.
- STOP for anything in this brief that the code contradicts.

## Checks

- The website's whole run on a push copy, read from its output.
- The Scene walk: on each of the nine lines, a press on each view
  leaves the surface's box open in that view's words; arrival and
  Reset leave no box; a tap on the picture closes it.
- The drawer walk: a tick and an untick each take the buttons away; a
  view's own ticks and opening the list do not; Reset brings them
  back with World pressed.
- The guide walk in Chrome at a phone's size: step 4 in the new
  order; the crust box at "Tap Measured."; the Hill sphere's tick
  taking the buttons away; the list, opened by its button, landing
  on the card's row; all else as before. Its new expectations named.
- Each new check shown red once on a planted fault, by name.

## Tony's phone look

A Mode 5 checklist of numbered lines, each with a "Look for:" and a
"--" for his answer, written after the push and the live check and
read against the code before it goes to him: what each tap hits, and
which box opens. Name each control by the words on the screen. It
covers at least: Mars's line, a press on each view; Jupiter's line,
Measured, and Venus's line, Everything, the two tallest boxes (line
12 of his look of Build 3, never yet tested); Earth's line and the
Sun's line, a press on each view; no box on arrival or after Reset; a
tick taking the buttons away and Reset bringing them back; Show me
around through step 4, with the list closed and opened by its button
at the Hill sphere's card.

## Not in this build, by name

L-595's items 1, 3, 4 and 5 (the Tutorial switch's sentences, the
last card's button and "Stay here", "Everything in the orrery"); the
"5 not drawn" button and push 8's two checks (L-578 (visitors may
stop at the opening view)); Voyager 1 in the guide (an idea of Tony's
for a later card, recorded on L-597); the Pluto system's three views
(L-596); any served word; any change to what a view draws.

## Closing

The checks as read; the files changed, by name; what changed in each
walk's expectations, by name; Tony's run order (the website, every
changed file in one commit; then the orrery's ledger and Where We Are,
edited by section; then the live check) and his phone look; what is
owed, by name; the token count as the environment prints it. The
ledger: notes on L-597 and L-595, each note's first line its stamp;
run `python ledger_index.py LEDGER_CONSOLIDATED.md`, then `--check`,
then `doc_index.py --caps`. One writer in a folder: ask Tony before
writing in his orrery folder.

## The one starter prompt

```
This is a build session in the website repository,
tonyquintanilla.github.io: a press on a view opens the words, the
buttons leave on a new tick, and the guide's step 4 (L-597, with
L-595's item 2). Start from the orrery's documentation/WHERE_WE_ARE.md,
then read documentation/COORD_L597_press_and_guide_brief_20261219.md
whole, and L-597 and L-595 in the ledger. First the session-start
gates, and that the orrery's HEAD holds this brief and the website's
last night is clean. Then Part 1 on a scratch copy; report it before
any edit, and stop at the brief's stops. Tell me in a sentence what
you are doing as you go. Close with the checks as read, the files
changed, my run order and phone look, and the token count.
```

Brief written December 2026 with Anthropic's Claude Opus 5.5.
