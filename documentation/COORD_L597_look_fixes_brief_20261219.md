<!-- Doc-Kind: hand | Build brief for the website, from the coordinating session of Dec 19, 2026, evening: the eight things Tony's phone look of L-597's build found, on his rulings of that evening -- short boxes, the box kept clear, the buttons and the box, Center on, the guide's Go To card, the doubled distance lines, load times. Carries the one starter prompt. -->
# Build brief: L-597 after Tony's phone look (website)

Built on website 5f3b10321f67f05bf92725cfcd055e6faca64251 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main) and orrery 78fb120a111b057cd60c075902d023b6f388bee3 at
https://github.com/tonylquintanilla/palomas_orrery (branch main), both
read live Dec 19, 2026, 19:30 Chicago. NOT IN THAT COMMIT when this
was written: this brief and the close of Dec 19, 19:40 (the ledger, the
history file, Where We Are, a handoff), in Tony's orrery folder for
his push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Opus 5.5, no code). Tony's
look and his rulings are on L-597 (a press opens the words), its note
of Dec 19, 19:40, in his words; this brief does not repeat them. Every
"read" below was read at the commits above; "not read" is yours.

## The job, in one sentence

Make every box readable on a phone and keep it clear of the controls,
tie the box and the buttons to Tony's rules of the evening, let Center
on bring the buttons while nothing is changed, and add Go To to the
guide's step 4.

## The eight things, as Tony ruled them

1. SHORT BOXES (18:10). A box that does not fit a phone gets a short
   version, "similar to Earth's"; the i panel keeps every word. Only
   the boxes that do not fit, measured; each named with its length.
2. ROOM FOR THE BOX. It sits clear of the arrow and home buttons above
   and the views bar below (his pictures of 18:09).
3. A TAP ON A NAME (18:12). Opening a row's box from the list keeps the
   buttons; only a visitor's tick or untick takes them. As built.
4. A TICK CLOSES THE VIEW'S BOX (18:25). The tick that takes the
   buttons closes the box a view opened. A box opened after it, by Go
   To, a name or a marker, shows the row's own words, never a view's.
5. CENTER ON (18:44, 18:49). Center on brings the three buttons for a
   body with views only while the visitor has changed nothing: no tick
   or untick since the page opened or the last Reset. It opens on the
   view last pressed, World if none. Otherwise, as Dec 18: no buttons.
   The guide's Center on Earth then needs no exception of its own.
6. THE GUIDE'S STEP 4 (18:31, 19:25, "3"). "Tap Measured."; the Hill
   Sphere's tick; then Go To on the Hill Sphere, which opens its box;
   then the comet. One card more, or new words on one; and the Hill
   Sphere's box clear of the card. Mars is not added.
7. THE DOUBLED DISTANCE LINES. Earth's crust's "Radius: 0.9988811 Earth
   radii = 6,371.000 km (0.0000426 AU)" and the Hill Sphere's
   "Altitude: 1,490,000 km (0.00998 AU) = 1,500,000 km (0.0100 AU)",
   against L-560's whole kilometre (a digit is earned).
8. LOAD TIMES. Tony's phone: about 10 seconds for Mars's line, 3 to 4
   for the others.

## What was read

- The box is a Plotly annotation (`sunLabelShow`; on a portrait phone a
  page annotation in the view's middle), so it cannot scroll. The
  as-built counts Jupiter's Measured at 35 lines and Venus's Everything
  at 36 at 34 characters, and says "the ceiling of 17 holds", a ceiling
  counted at 70 characters. The walks checked that a box opens and a
  card avoids it, not that a box fits.
- A view's words: `roomViewBoxText`, `RoomViews.boxText`; a planet's
  surface has `meta.box_parts` (measure, infer), Earth's and the Sun's
  rows `meta.box_cut`; with no view pressed or the buttons gone, every
  box shows its trace's own text.
- `roomViewSet` sets the body's own rows (`roomViewRows`: shells,
  moons, guides) to the view's, and unticks the body's others; rows
  elsewhere it never touches. Center on: `ssCentreOn`, `roomViewsWorld`.
- Mars serves one feature, its crust; its three views draw the same
  rows.
- Not read: where the short words should live. A body's words are
  defined in the orrery and reach the website by the export, never
  typed there (the protocol's Two Machineries); read how the surface
  words travel (`tools/surface_words.py`, the export) and propose.
  Not read either: where the two "=" lines are built, or what makes a
  line slow.

## Part 1: on a scratch copy, reported to Tony before any edit

Plain sentences, one finding to a line; a number told to Tony is
measured first. Measure at 375 x 667 and 390 x 844, and at Tony's
phone's size, read from his pictures (1186 x 2576 pixels at 3 to a
point).

- THE BOXES THAT DO NOT FIT, by name: each surface box in each view,
  its height against the room between the buttons and the views bar.
- THE SHORT WORDS: for each, a short version cut from its approved
  sentences, and where it would be stored. STOP: the words are Tony's
  to approve, box by box.
- THE NEW CARD: its words for Go To on the Hill Sphere. STOP, the same.
- THE "=" LINES: where each is built, and what L-560 would print. STOP
  before changing a printed figure.
- LOAD TIMES: where the seconds go, measured; change nothing.
- CENTER ON: how "changed nothing" is known, and that a press after it
  never unticks a row the visitor ticked.
- THE SIZE: if the whole is more than one session, propose the split.
- STOP for anything here the code contradicts.

## Checks

- The website's whole run on a push copy, read from its output.
- A check that every box, in every view, fits the room at the phone
  sizes above: the check that would have caught Tony's two boxes,
  shown red on today's page.
- The drawer walk: a tick closes a view's box; a tap on a name keeps
  the buttons; Center on brings them only while nothing is changed, on
  the view last pressed, and never after a tick.
- The guide walk in Chrome at a phone's size: step 4 with Go To, the
  Hill Sphere's box clear of the card.
- Each new check shown red once on a planted fault, by name.

## Tony's phone look

A Mode 5 checklist written after the push and the live check, each line
read against the page before it goes to him, controls named by their
words on the screen. At least: Jupiter's Measured and Venus's
Everything boxes whole and clear; a tap on a name; a tick closing a
view's box; Center on Earth, Measured, then Center on Mars without a
change (Mars opens on Measured); a tick, then Center on (no buttons);
the guide's step 4 with Go To; the two distance lines; load times.

## Not in this build, by name

L-595's items 1, 3, 4 and 5 (the last card's button, "Stay here", the
Tutorial switch's sentences, "Everything in the orrery"); the "5 not
drawn" button and push 8's two checks (L-578); Mars in the guide;
interactive-exhibit's sentence on the cards (a coordinating session's);
the Hill Sphere row's label breaking mid-word.

## Closing

The checks as read; the files changed, by name; the walks' new
expectations, by name; Tony's run order (the website in one commit;
then the orrery's ledger and Where We Are, by section; then the live
check) and his phone look; what is owed, by name; the token count as
the environment prints it. The ledger: a note on L-597, its first line
its stamp; `python ledger_index.py LEDGER_CONSOLIDATED.md`, `--check`,
`doc_index.py --caps`. Ask Tony before writing in his orrery folder.

## The one starter prompt

```
This is a build session in the website repository,
tonyquintanilla.github.io: L-597 after my phone look, the eight things
it found. Start from the orrery's documentation/WHERE_WE_ARE.md, then
read documentation/COORD_L597_look_fixes_brief_20261219.md whole, and
L-597 in the ledger, its note of Dec 19, 19:40. First the
session-start gates, and that the orrery's HEAD holds this brief and
the website's last night is clean. Then Part 1 on a scratch copy;
report it before any edit, and stop at the brief's stops. Tell me in
a sentence what you are doing as you go. Close with the checks as
read, the files changed, my run order and phone look, and the token
count.
```

Brief written December 2026 with Anthropic's Claude Opus 5.5.
