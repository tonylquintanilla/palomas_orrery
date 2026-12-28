<!-- Doc-Kind: hand | The close of the front page's build (L-615): the new order, the "Happening now" cards and the gallery editor's boxes, built and waiting for Tony's push and phone look. Its report to the coordinating session is inside. -->
# HANDOFF: the new front page is built

Built on website 5becc9f0b1deb8d2d941dc458abddd6c58472a30 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io and orrery
71ba56e0bd06e8ea8b2994e91c1877c7f08616b4 at
https://github.com/tonylquintanilla/palomas_orrery (branch main).
Local folders, under `C:\Users\tonyq\OneDrive\Desktop\python_work\`:
`palomas_orrery_for_github\` and `tonyquintanilla.github.io\`.
Type: BUILD. December 28, 2026, L-615 (the front page's cards), by
`COORD_L615_front_page_build_brief_20261227.md`.

## Where it stands

Built and checked, not committed. The page has the brief's order; two cards
stand under "Happening now", with Tony's words, dates and picture of Dec 28;
the gallery editor has the boxes and a "Front page..." window. How it works
is in the gallery-pipeline skill, 1.4, "The Editor's Cards".

## Next, in order

1. Tony's push, website then orrery, and the live run.
2. His look, below. What he finds is this item's next work.
3. Sudan, a coordinating session, by the prompt in
   `HANDOFF_coord_20261225_bepicolombo_brief.md`.

## The look

1. On the phone, in a private window: the title and the line about Paloma;
   "Show me around"; "Happening now" with two cards; "The solar system
   today" with "What to expect inside" and the worlds; comets and
   spacecraft; "Everything in the orrery", then the page as it was.
2. Tap each card: it opens its exhibit, and Back returns to the front page.
3. In the ordinary window: no button at the top; "Explore the solar system"
   and the Tutorial switch at the bottom, as before.
4. In the gallery editor, El Nino's card: a last day of yesterday grays the
   front page check out and says why; February 28, 2027 frees it. Close
   without saving.

## For the coordinating session

- FOR L-578 (visitors may stop at the opening view), which this session did
  not write in, on Tony's word: "Show me around" is moved to the top of a
  first visit, in its own block, `lobby-show-ways`; the bottom block keeps
  its id, `lobby-start-ways`, and holds "Everything in the orrery", with
  "Explore the solar system" and the Tutorial switch on any other visit. A
  browser that keeps nothing between pages is landed, after the guide, at
  "Everything in the orrery", where "Show me around" used to stand.
- FOR L-312 (the gallery editor's copy and file slots): parts 1 and 2 are
  done. A copy drops `sibling` and the front page check; a copy that gains
  a live address drops its files, and the card copied keeps its own; a
  second file on a card is asked about first. Part 3, the two portrait
  titles, was not in the brief and stays open. Not written in the item.
- L-615 has its Now, rulings and findings; nothing in it was deleted.
- One phrase to weigh: the alt text says "where Mercury's gravity wins over
  the Sun's", Tony's words. L-578's note of Dec 24 calls that loose: the
  Sun's pull is the stronger there, and the exhibit itself says "about where
  Mercury's gravitational hold on a craft ends". It is the card's
  `picture_alt`, one box in the editor.
- The rule for showing a card is held twice, in `gallery/front_cards.js` for
  the page and `tools/front_page_card.py` for the editor; each has its own
  check with planted faults.

## What was checked

- The website's 66 offline checks, each run by the maintenance run's own
  code: 65 pass. Red: the Box fit walk, on the Moon's box alone, 40 checks,
  as before this build (L-612 (every hover box short and bulleted)).
- NOT RUN: the maintenance run's pulls from the orrery, so that nothing
  under `data/` changed. Nothing there is to be discarded.
- Two new rows: "Front page" draws the page's own code on a first visit and
  a return, and catches 13 planted faults, the brief's seven kinds among
  them; "Front page editor" catches 5.
- In Chrome at phone and computer size: the order, each card and Back, no
  sideways scroll; and with three and four cards by test data, three across
  on a computer and the fourth under them.
- The real editor, driven on a throwaway copy: every box, the window, the
  save questions, a copy, a second file. The form had outgrown a small
  window, so it now scrolls.
- The guide's walk in Chrome: the front page, 22 of 22; the return from the
  guide, 25 of 25 (its "kept page" cases fail when the computer is busy, on
  the old page too).

## Found, not this build's

THE GUIDE'S CARD COVERS EARTH'S BOX ON A SMALL PHONE. In a first visit's
guide, at the Hill Sphere step, at 375 by 667, the card lies over the box of
Earth's crust, and the walk stops there. The untouched page at 5becc9f0
fails in the same words, so it is on the live site now; at 390 by 844 the
step passes. When it began was not looked for. No nightly check covers it:
this walk is run by hand. For the coordinating session to place, beside
L-612 (every hover box short and bulleted), whose shorter boxes may mend it.
