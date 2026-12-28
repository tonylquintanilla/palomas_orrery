<!-- Doc-Kind: hand | Build brief for a website Code session: the front page in its new order, with the "Happening now" cards and the gallery editor's boxes for them (L-615, L-578). -->
# Brief: the front page, "Happening now", and the editor's boxes

Built on website fa01589b76ceb1afbffa63724013c161da1a3a9d at
https://github.com/tonylquintanilla/tonyquintanilla.github.io and orrery
104a0483a5f5429f1a8df81de614c5c791dec15e at
https://github.com/tonylquintanilla/palomas_orrery (both branch main).
Tony's local folders: orrery
C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
website C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\
Written December 27, 2026, 22:55 Chicago, by a coordinating session, no code
(Anthropic's Claude Opus 5.6).

**The kind of session:** a website build, in Claude Code. It is next on the
road, before Sudan (Tony, Dec 27, 22:19, to "Shall I put the front page build ahead of Sudan?": "yes").

**Read first:** L-615 whole and the last notes of L-578 in the ledger; the
drawing `documentation/DESIGN_L615_front_page_cards_20261227.html`, which he
approved ("Yes, I like the setup"). Skills this fires: gallery-pipeline,
safe-file-editing, ledger-and-session-records.

## 1. The page's order (index.html, renderLobby)

A FIRST VISIT (`frontView` is "first"), from the title lines down:
1. "Show me around" and its note, alone.
2. "Happening now" and its cards.
3. The heading "The solar system today"; then "What to expect inside"; then
   "In true order, not to scale" and the worlds.
4. Comets and spacecraft, as now.
5. "Everything in the orrery" and its note.
6. Sources, More to explore, the guest book, as now.

ANY OTHER VISIT: nothing at 1. "Explore the solar system" stays at 5 beside
"Everything in the orrery", the Tutorial switch under them; with the switch on
that button runs the guide, as today.

WHAT TO WATCH, read in the code Dec 27:
- `lobby-start-ways` is drawn whole by `startWaysHtml()`, drawn again by
  `guideViewsRefresh()` (Back, or the switch), and is where `startLand()` and
  `startKeep()` land a visitor from the guide's last card. Keep that id on the
  block at the bottom; the block at the top is a new one, and must go when the
  setting is written while the page waits behind Back.
- "What to expect inside" moves into the lineup's box, which is drawn a second
  time when the counts arrive (`lobbyLineupHtml()`).

## 2. The cards

One home for each fact: the card's own record in
`gallery/gallery_metadata.json`. New fields, on a card that has them:
- `front_page`: true or false, the editor's check.
- `front_until`: "YYYY-MM-DD", the last day it shows.
- `front_line`: the line saying why now.
`featured`, `picture` and `picture_alt` exist already.

A CARD SHOWS when all three hold: `featured`; `front_page`; and `front_until`
is there and not past, by the visitor's own date, that day included. The page
decides it as it opens, so an expired card goes with nobody tending the site.
No number is set in the code. Newest `converted` first. With no card to show,
the heading goes too.

EACH CARD: picture, title (the card's own), `front_line`; the whole card opens
the exhibit. A card with no picture shows its words alone. On a computer, up
to three across. Nothing moves or pulses; no "new", no "Featured" on it.

THE FIRST TWO, by the words and dates Tony confirms (section 5). SUDAN'S CARD
WAITS for its page's words (L-001 (food insecurity)): not in this build.

THE PICTURE for BepiColombo: `bepicolombo_arrival.jpg`, beside this brief, to
`gallery/pictures/`. It is a frame of Tony's reel, at 9 seconds; the one at 14
that he said yes to has more labels over it. Mercury is not to scale in it,
and it says so. El Nino keeps `earth/el_nino.png`, shown from its right end,
as in the drawing.

## 3. The gallery editor (tools/gallery_editor.py)

- On the card's form: the end date, the front page check, the line, the
  picture's file name and its alt text.
- THE CHECK IS GRAYED OUT when the card is not featured, has no end date, or
  has a past one, with the reason in words beside it.
- "It should have its own checklist": one window, "Front page", listing every
  featured card with its check, its end date and whether it has a picture.
  Those that can be chosen first. No limit; he chooses.
- A date that is not a date, and a picture that is not in the folder, are said
  before saving.
- A copy of a card starts with no `front_page`, as it starts not featured.
- ADDED Dec 28, from the ledger's first review along the road: L-312 (the
  editor's copy and file slots), parts 1 and 2, since this build opens the
  file. A copy also drops `sibling`, and drops its files when it gains a live
  URL; the editor warns when a second file is set on a card that has one. Read
  in the code Dec 28: `_copy_to_room` still copies `sibling`.
- The label "featured (What's New)" becomes "Selected exhibit". The field
  stays `featured`.

## 4. The checks

A check in the offline run, with planted faults, each seen red: a past date
shown; no date shown; a card not featured shown; today's date hidden; the
heading standing over nothing; the top button on a return visit; the order of
the parts. The guide's walks and the guest book's must stay as they are.
Known red before this build: the Box fit walk, on the Moon's box alone (L-612
(every hover box short and bulleted)).

Then `gallery-pipeline`'s as-built words and index.html's own notes at its
top, where they describe the front page.

## 5. Words and dates, Tony's

| Card | Title, its own | Line | Last day |
|---|---|---|---|
| BepiColombo | BepiColombo's arrival | Watch two spacecraft reach Mercury together, October to December 2026. | April 30, 2027 |
| El Nino | as on its card | What NOAA has recorded since 1950, and what it expects next. | February 28, 2027 |

PROPOSED, NOT YET CONFIRMED. Show Tony this table and the picture in the
message that asks for his go-ahead, and nothing else to decide; his yes
settles them. He can change a date in the editor afterwards. The drawing said
"BepiColombo reaches Mercury"; the card's own title is proposed instead, so
that the exhibit has one name everywhere.

BepiColombo's arrival also gets `featured` true: it is the one of the two that
is not marked.

## 6. Not in this build

- The page "Selected exhibits", its links to the list, the reel's card, and
  what Storage lacks in the editor, and whether the halls keep a "Featured"
  label (L-616 (the Earth Science hall's cleanup)):
  the next website session.
- "This blue sphere is not the planet" (L-529 (guided encounters)): with the
  next change to the exhibit's words, which are the orrery's.

## 7. Tony's look, on his phone

1. A private window, for a first visit: the six parts in order.
2. Each card opens its exhibit, and Back returns to the front page.
3. The ordinary window: no button at the top; the switch and the bottom button
   work as before.
4. In the editor: El Nino's date set to yesterday grays its check, and set
   back frees it.

## 8. At the close

The records, by ledger-and-session-records 1.28: L-615 and L-578; the short
page, which holds at most 4,000 characters above the marker, so a line is
replaced, not added. Next on the road: Sudan, a coordinating session, by the
prompt in `documentation/HANDOFF_coord_20261225_bepicolombo_brief.md`.
