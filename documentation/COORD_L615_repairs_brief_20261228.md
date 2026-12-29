<!-- Doc-Kind: hand | Build brief for Claude Code: five small repairs from Tony's phone look at the front page, the guide and BepiColombo's arrival, December 28, 2026, and one to the website's night. The last build of L-615 (the front page's cards). -->
# BUILD BRIEF: the repairs from Tony's look

Built on orrery d9de93c43a4696807b41bf3e278d0a572506dc60 at
https://github.com/tonylquintanilla/palomas_orrery
and website b2387151beaa5f87cc10381b61752a4665894e7f at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch main).
Read both HEADs again at the start; a night will have come since.
Local folders, under `C:\Users\tonyq\OneDrive\Desktop\python_work\`:
`palomas_orrery_for_github\` and `tonyquintanilla.github.io\`.
Type: BUILD, one session, in the website; the orrery's folder for records only.
Skills: interactive-exhibit (A guide asks for one action; the Mode 5 phone
sequence), gallery-pipeline (The Editor's Cards), safe-file-editing,
agentic-pre-test. For part F: gallery-cache-builder (daily_run.py's order).

Tony's words are from his run record,
`documentation/WHERE_WE_ARE_12-28-26_0942_run_record.md`.

## A. The X that does nothing while the story plays

"tapping the x in the text window does nothing while the animation is running."

- READ, not yet reproduced: `gallery/encounter_story.js` line 742 calls
  `boxFill()` on every frame while the craft's box is open, and `boxFill()`
  writes the box's innerHTML with the X inside it. The X pressed is gone before
  the finger lifts, so no click reaches it.
- REPRODUCE IT FIRST, with a real press: down, 100 ms, up, while it plays. The
  Story walk calls `click()` on the element, which cannot see this fault.
- THEN: the X is made once and only the words change; or any equal way. The box
  stays closed while the story goes on, until it is opened again.
- THE TEST: the Story walk presses and releases, playing and paused, and is red
  on the old code. Look for the same pattern in the other boxes that change
  while something moves, and name each place looked at.

## B. The guide shows the Hill sphere

"on the 4th card the hill sphere is obscured by the text box and then we move to
the 5th card. we never see the hill sphere."

`gallery/first_guide.js`, STEPS and WORDS. APPROVED by Tony, December 28, 2026,
21:08 Chicago, to the letter:

| Card | Words |
|---|---|
| `hill` (changed) | Now tick Earth's Hill Sphere: about as far out as Earth's gravity can hold a moon. |
| NEW, after `goto`, step 4 | To close a text box, tap the picture beside it. |
| `comet` (changed) | That's Earth's Hill Sphere. Next, a comet. |

- The new card waits for the visitor to close that box, by a tap on the picture
  or by any other way the box closes, and does not go on by itself.
- With the box closed, the sphere must be in sight behind the comet card: whole,
  or most of it, at 375 by 667 and at 390 by 844. If the card covers it, move
  the card, not the words.
- "beside it" must be true where the card shows: there is picture to tap that
  is not under the box or the card. If at 375 by 667 there is none, stop and
  show Tony.
- This also ends the fault recorded on L-612 (short boxes): the guide's card
  over Earth's box on a small phone. Check at both sizes that no card covers
  the box it asks the visitor to read.
- Five dots stay five. The First guide check and the guide's walk gain the card.

## C. The guide's last button lands at the top

'that is not "back to where we started" that is "Take me to Explore the solar
system".' "Take me where we started" keeps its words and lands at the TOP of
the front page, not at `lobby-start-ways`. The two ways there: `index.html`
about lines 3598 to 3607 (`po_front_start`, `#start`) and `interactive.html`
about line 3400. On that return there is no "Show me around" at the top; that is
right, by L-615.

## D. The Hill sphere at Mercury is not taken for a circle or a planet

"i interpret the grey circle as Mercury's Hill sphere, but it is not clear unless
one reads the header. maybe use the sphere graphic we made for the instagram
reel".

- TWO PICTURES FIRST, side by side at phone size, for Tony to choose: the sphere
  as it is (a mesh at opacity 0.1), and one shaded as a ball, like the reel's in
  `gallery/pictures/bepicolombo_arrival.jpg`. The planet, the paths and the tail
  stay plain to see through it. Nothing is built before he chooses.
- THE SENTENCE, approved December 27, 22:07: "This blue sphere is not the
  planet". On the picture as a label beside the sphere, shown at the opening; it
  must not cover a craft or the moment's label. If the sphere he chooses does
  not look blue, ask him about the word.
- If the frame time on a phone rises, say by how much.

## E. The gallery editor says so as you type

"the date change only changed the status after saving not before."
`tools/gallery_editor.py`: the front page box grays out, or frees, while the
last day is being typed, not on leaving the field. The rule stays in
`tools/front_page_card.py`.

## F. A night is not lost to a push that changed none of its files

APPROVED by Tony, December 28, 2026, 21:38 Chicago: "Yes".

`daily_run.py`: a website night ends red with "the pulled orrery commit moved
after the build" when the orrery's newest commit changes while it runs. On
December 28, night 159 built its cache and passed all 66 checks, then was thrown
away because Tony had pushed his run record (d3fc9067 to d9de93c4: that record,
and the orrery night's own). It happened on November 5 and December 7 too.

- THE CHANGE: compare what was PULLED, not the commit's name. If the constants
  export, the objects export and every drawing are byte for byte what the build
  read, the night is clean, says that the orrery moved and that nothing it
  serves changed, and records the newer commit. If any differs, it is red as
  today, naming the file.
- Fixtures for both, with a planted fault that lets a changed file through.

## Checks and records

- The rows these touch: First guide, Front page, Front page editor, Story walk,
  Encounter walk, Box fit walk, Daily run steps; then the whole offline run.
  Known red by day: the Box fit walk, on the Moon's box alone (L-612).
- Do not rebuild the cache.
- Open L-615 (the front page's cards) and L-529 (guided encounters), and for
  part F L-485 (the nightly run); no others. Rewrite Now, add rulings and
  findings, delete nothing. L-529 is long: its last three notes and its Gap.
- Do not edit Where We Are. A short handoff in the orrery's `documentation/`,
  naming each item written in.

## Tony's look, on his phone

The X while the story plays; the guide from its first card to its last button;
Mercury's sphere; and the editor's box on his computer.

Planning search: December 28, 2026, at orrery d9de93c4; the findings come from
Tony's look and the code read that day; named L-615, L-529, L-485, L-612; left
out L-578 (visitors may stop at the opening view), whose open questions are for
a talk.

Written December 28, 2026 with Anthropic's Claude Opus 5.6, coordinating.
