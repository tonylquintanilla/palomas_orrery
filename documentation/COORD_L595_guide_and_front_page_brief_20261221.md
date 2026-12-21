<!-- Doc-Kind: hand | Build brief for the website: the guide's last card and the front page's words (L-595, items 1, 3, 4 and 5) and push 8's two checks (L-578). Ruled Dec 18 and 21, 2026. Carries the one starter prompt. -->
# Build brief: the guide's last card and the front page's words (website; L-595, L-578)

Built on orrery c10309ec910b7f127bb3dc5e5eb28c62431df4e8 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 9ae740e05a9fc75192a17ed5472a19fdd1493361 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 21, 2026, 15:12 Chicago. NOT IN THAT COMMIT
when this was written: this brief and its close (the ledger, Where We
Are, a handoff), in Tony's orrery folder for his push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Opus 5.6, no code). Every
"read" below was read at the two commits above, not run, unless it
says measured. Tony's words are on L-595 (the guide's last card and the
front page's words) and L-578 (visitors may stop at the opening view).
It takes over what was left of the brief of Dec 18
(`COORD_L597_L595_short_website_session_brief_20261218.md`), now spent.

## The job, in one sentence

Give the guide an end that leads back to the front page's two buttons,
and make the front page's words match those buttons.

## What a visitor gets, as Tony settled it

L-595 (his rulings of Dec 18; item 2 is built and passed):

1. THE TUTORIAL SWITCH'S TWO SENTENCES become:
   - "On. The short guide runs the next time you tap Explore the solar
     system."
   - "Off. Turn it on to see the short guide again the next time you
     tap Explore the solar system."
3. THE LAST CARD'S BUTTON reads "Take me where we started". A tap ends
   the guide, turns Tutorial off as now, and opens the front page at
   its foot, where "Explore the solar system", "Everything in the
   orrery" and the Tutorial switch are.
4. A SMALL LINK ON THE LAST CARD, "Stay here", where the other cards
   have "Skip the guide". It closes the card and changes nothing else.
5. "EVERYTHING IN THE ORRERY" opens the list at its top, the Sun's row
   first. Everything else about that opening is as today: the inner
   planets drawn, no guide. Tony, Dec 21, 15:50: "Let's keep it."
   The page's own list button still lands on the highlighted body.

Both front-page buttons stay. No other word on the cards changes.

"EXPLORE THE SOLAR SYSTEM" OPENS AS TODAY. Tony, Dec 21, 15:42: "no.
opening the Explore the solar system button should start as today: the
inner planets and the Earth row, with nothing outside the scene." So
the "5 not drawn" button (Dec 14) is withdrawn; a session that meets it
in an older record does not build it.

L-578, one thing owed: PUSH 8'S TWO DRAWER-WALK CHECKS go into the
walk's planted run, so every night proves they can fail.

## What was read

- The old sentences are in `gallery/first_guide.js` (`FRONT.tutorialOn`,
  `FRONT.tutorialOff`), and typed again in
  `documentation/smoke_first_guide.js` and
  `tools/headless/walk_first_guide.js` (`TUTORIAL_ON`, `TUTORIAL_OFF`).
- The last card is `STEPS`' "end", its button's word `WORDS.explore`; a
  tap runs `guideButton`, then `guideClose`, as "Skip the guide" does:
  Tutorial written "off", the card gone, the i note shown if it has not
  been seen. THE SESSION'S READING of item 4: "Stay here" does exactly
  what that button does today, Tutorial off included, since the guide
  has run.
- THE FRONT PAGE AT ITS FOOT. `index.html`'s `handleHash` knows
  `about`, `room=` and a picture's name; no address names the two
  buttons (`#lobby-start-ways`) or the Tutorial box under them
  (`#lobby-tutorial-box`). Measured Dec 19 on a scratch copy at 375 by
  812 (L-595's note of that day): the front page scrolls inside
  `#vizContainer`; the buttons stand about 2,230 pixels down a page of
  3,230; the lines above them get their counts after the first drawing
  and push the buttons down. So a scroll made too early lands short.
- The room's "Paloma's Orrery" link steps Back when the visitor came
  from the front page (`stepBackIfCameFrom`). A visitor who took "Show
  me around" always did.
- ITEM 5: `ssOpenAsked` with `open=list` calls `setSunDrawer(true)`,
  which lands on the highlighted body (`sunDrawerToHandle`); nothing
  after it moves the list.
- PUSH 8'S CHECKS in `tools/headless/walk_solar_system_drawer.js`:
  section 36, unticking Io with Jupiter at the middle; and a group's
  Reset after zooming. They were shown red only by hand, with
  `WALK_FULL_PAGE`. Sections 48 to 50 show the pattern to follow: cut
  one line of the page, walk the copy, and require the failure by name.
- Not read: which walks and checks beyond those named hold the last
  card's old word; the Tutorial row's comments in `index.html`'s
  header.

## Part 1: on a scratch copy, reported to Tony before any edit

Plain sentences, one finding to a line. Stop for his word where marked.

- The way back to the front page's foot: say how the room goes there,
  how the landing waits for the counts, and what the phone's Back
  button does afterwards. It must not bring the finished guide up
  again.
- STOP for anything in this brief that the code contradicts.

## Checks

- The website's whole run on the built page, read from its output.
- The guide walk in Chrome at both phone sizes: the last card's button
  lands with "Explore the solar system", "Everything in the orrery" and
  the Tutorial switch all on screen, after the counts have come; the
  switch reads Off; "Stay here" leaves the visitor at Halley; the two
  new sentences.
- "Everything in the orrery" opens with the Sun's row at the list's
  top; closed and opened again by the page's own button, the list lands
  on Earth's row.
- "Explore the solar system" unchanged: the inner planets, the list
  closed, its button reading "Earth". Say which walk already holds it;
  add what is missing.
- Push 8's two checks caught on their planted pages, by name.
- Each new check shown red once on a planted fault, by name.

## Tony's phone look

A Mode 5 checklist of numbered lines, each with a "Look for:" and a
"--" for his answer, after the push and the live check. Name each
control by the words on the screen. At least: the Tutorial switch's two
sentences; "Show me around" to its last card; "Take me where we
started"; the phone's Back button after it; "Stay here"; "Everything
in the orrery", the list open at the Sun's row; "Explore the solar
system", as before. And,
for L-602 (a room's load time): Jupiter's line three times in a row,
the first from a closed browser, the seconds each time, and whether the
phone is on Wi-Fi or mobile data.

## Not in this build, by name

Center on for off-center objects (L-601); a box over 19 lines in the
night's title (L-576), unless Tony rules it in; any fix for load time
(L-602); the rest of slice 4, the orrery session (L-558); any served
word; what any view or scene draws, or how "Explore the solar system" opens; the
front page's lines and order.

## Closing

The checks as read; the files changed, by name; what changed in a
walk's expectations, by name; Tony's run order (the website, every
changed file in one commit; the live check; then the orrery's records)
and his phone look; what is owed, by name; the token count as the
environment prints it. The website's `INTERACTIVE_AS_BUILT.md` says
what the page now does. The ledger: notes on L-595 and L-578, each
note's first line its stamp; run `python ledger_index.py
LEDGER_CONSOLIDATED.md`, then `--check`, then `doc_index.py --caps`.
Where We Are is near its cap of 130 lines: replace lines, do not add.
One writer in a folder: ask Tony before writing in his orrery folder.

## The one starter prompt

```
This is a build session in the website repository,
tonyquintanilla.github.io: the guide's last card and the front page's
words (L-595), with push 8's two checks (L-578). Start from the orrery's documentation/WHERE_WE_ARE.md, then
read documentation/COORD_L595_guide_and_front_page_brief_20261221.md
whole, and L-595 and L-578 in the ledger. First the session-start
gates, and that the orrery's HEAD holds this brief and the website's
last night is clean. Then Part 1 on a scratch copy; report it before
any edit, and stop at the brief's stops. Tell me in a sentence what you
are doing as you go. Close with the checks as read, the files changed,
my run order and phone look, and the token count.
```

Brief written December 2026 with Anthropic's Claude Opus 5.6.
