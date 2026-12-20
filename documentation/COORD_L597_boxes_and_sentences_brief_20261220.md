<!-- Doc-Kind: hand | Build brief, from the coordinating session of Dec 20, 2026, 16:05: every text box of the room fits the small phone, the 27 the last build left out included, and four approved sentences (Jupiter's three, Saturn's one). One website session that also edits the orrery's words. Replaces the three-sentences brief. Carries the one starter prompt. -->
# Build brief: L-597, the tall boxes and the four sentences (orrery, then website)

Built on orrery 3a4aa940ffbf4da1ff72ab6768e85ec36b002505 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 18872863a4640def0ee58a6e031d5581fcab8f63 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 20, 2026, 15:25 Chicago. NOT IN THAT COMMIT
when this was written: this brief and the close of Dec 20, 16:05 (the
ledger, Where We Are, a handoff, the older brief's superseded line), in
Tony's orrery folder for his push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Fable 5.2, no code). Tony's
words are on L-597 (a press opens the words), its note of Dec 20,
16:05. This brief REPLACES
`COORD_L597_three_sentences_brief_20261220.md`: do not start from that
one's prompt. Every "read" below was read at the commits above; what
was not read says so.

## The job, in one sentence

Make every text box of the room fit the small phone, the boxes the
last build left out included, and put four approved sentences in place
of four built ones.

## What Tony ruled

- Dec 19, 20:59, "Yes the Small phone": every box fits a phone of
  375 x 667. 21:27, "A": a short box is chosen whole sentences, stored
  as numbers beside the words, never a second copy. The i panel keeps
  every word. His reason: "A text wall just will be ignored."
- Dec 20, 15:37, when the session proposed a Deferred line for the 27
  other tall boxes: "I don't think the top boxes should be deferred
  items." Read as the tall boxes, said to him so, not corrected.
- Dec 20, 15:41, "Yes.": the sentences and the tall boxes in one
  website session, closing L-597 on one phone look; L-595 (the guide's
  last card and the front page's words) after it, a session of its own.
- Dec 20, 15:42, "Yes.": the four sentences below, as written.

## Part A: the four sentences, approved; build as written

| Row | Built now (orrery 3a4aa940) | Replace with |
|---|---|---|
| JU-5a, 1 | "Radio signals passing through Jupiter's atmosphere give its radius directly at a higher level, where the pressure is 100 millibar, a tenth of a bar." | "Radio signals passing through Jupiter's atmosphere give its radius directly where the pressure is 100 millibar, a tenth of a bar." |
| JU-5a, 2 | "The radius at the 1 bar level, lower down, is worked out from the radius at that higher level, not measured directly." | "The radius at the 1 bar level, lower down, is worked out from the radius at 100 millibar, not measured directly." |
| JU-5b, 1 | "A later reading of the Voyager 1 radio measurements gives 170.3 kelvin at one place and 167.3 kelvin at another, at this level." | "A later reading of the Voyager 1 radio measurements gives 170.3 kelvin at one place and 167.3 kelvin at another, at the 1 bar level." |
| SA-5d, 1 | "The Voyager and Pioneer 11 data on Saturn's size are for a higher level, where the pressure is 100 millibar, a tenth of a bar." | "The Voyager and Pioneer 11 data on Saturn's size are for the level where the pressure is 100 millibar, a tenth of a bar." |

- WHY JU-5b: its source gives those temperatures at 1 bar (MIGUEL2023,
  the WORDS file's row JU-5b: "T1bar = 170.3 +/- 3.8 K"). Since Dec
  19's rewrite of JU-5a the sentence before it no longer ends on the 1
  bar level, and with today's wording it ends on "100 millibar", so
  "this level" would read as the wrong one. Found by the coordinating
  session Dec 20; the other three are Tony's line 3 of his look.
- The sources for the other three, checked Dec 19 and again Dec 20:
  Helled (2011), "refer directly to this pressure-level"; Nettelmann
  and others (2013), "refer to the isobar-surface at 100 mbar".
- Every figure stays a stored row, never typed: "100" is
  `row_text('GIANT_OCCULTATION_LEVEL_MBAR')`, "1" is
  `row_text('GIANT_RADIUS_LEVEL_BAR')`. JU-5a's second sentence gains
  the first; JU-5b's first gains the second.
- READ: `jupiter_visualization_shells.py`, the `infer` list from line
  353 (the comment "L-597 (Dec 19, 2026): the two sentences of row
  JU-5a"; JU-5b's sentence is the third string, ending line 366);
  `saturn_visualization_shells.py` from line 346. Rows JU-5a, JU-5b
  and SA-5d in `documentation/WORDS_L558_surfaces_rewrite_20261214.md`.
  No other planet's shells file holds "higher level".
- The short boxes' numbers do not change: Jupiter's infer keeps
  (1, 2, 10, 11), Saturn's (2, 3, 4). No sentence is added or removed.
  JU-5b's and SA-5d's show in the i panel and the orrery only.

The order, as in the last build (Tony's "Yes as recommended", Dec 19,
22:06, was for that build: name the arrangement at the start and ask
him once before writing in his orrery folder):

1. The orrery: the four strings, each with a comment naming Tony's
   words of Dec 20; the three WORDS rows marked reworded Dec 20. The
   orrery's checks that read the shells.
2. Tony commits and pushes the orrery. An orrery push alone cannot
   turn a website night red: the website's check reads its own
   committed record, at night too (READ, `tools/surface_words.py`).
3. The website: `python tools/surface_words.py` (the comparison names
   the sentences that differ: these four and no other), `--write`,
   then `--record`, which refuses before Tony's orrery commit; the
   served cache rebuilt, as in the last build.

Part A does not wait for Part B's stops. It does wait for Tony's push
of the close of 16:05 (the section below).

## Part B: the tall boxes

READ, website 18872863:
- The Box fit walk (`tools/headless/walk_box_fit.js`, run by
  `run_walk.py fit`) opens nine lines: the Sun's room, the Earth room,
  the seven planets' scenes. The band holds 21 lines
  (`SUN_LABEL_BAND_LINES`), wrapped at `SUN_LABEL_WRAP_CHARS`. It
  FAILS only on each line's own rows. Any other body's box over the
  band, with no view pressed, is printed by name and does not fail.
- It measures a body only where the line's plot holds a one-point
  trace with words for it. Whether that is every row of the list is
  NOT READ.
- The walk is a gate of the website's whole run, at night too
  (`gallery_maintenance_run.py`, the row "Box fit walk"; `NIGHT_SKIPS`
  holds only "Module atlas").
- The short box: `box_short`, a map from a view's box depth to the
  numbers of the sentences kept, and `box_shorts` for a group served
  as parallel lists, written only through `tools/store_writer.py`; the
  page's `sunLabelWords` and `RoomViews.shorten`; a moon's lines
  numbered by kind (`meta.box_numbering`, from `SolarSystemFigures`
  childBox); the i panel prints the whole box for each row given a
  short box (`sunInfoBoxLines`). `INTERACTIVE_AS_BUILT.md`, "Every box
  fits the small phone".
- The count: 27 on Dec 20, by that as-built section and L-597's note
  of Dec 20, 00:30: comets, craft, Lagrange points, Pluto and its
  system, the belt's cloud; Halley's at 30 lines, the tallest 36.

NOT READ by the coordinating session: the 27 names (the walk prints
them; it had no shell on Tony's computer); how a comet's, a craft's, a
Lagrange point's, the Pluto system's and the belt's cloud's boxes are
built, and whether their lines carry numbers yet.

### Part 1: on a scratch copy, reported to Tony before any edit of Part B

Plain sentences, one finding to a line; a number told to Tony is
measured first.

- THE COUNT IS WHOLE. How many rows of the room's list open a box, how
  many the walk measures, and each row it cannot measure, by name. The
  front page's other lines are not among the walk's nine (Where We
  Are's Settled names the belt's cloud, the Pluto system, Haumea,
  Makemake, Eris, Halley and Encke, the Voyagers): say whether their
  scenes show a box the nine do not.
- THE BOXES OVER THE BAND, each by name with its line count, grouped
  by how the box is built. One group is a class.
- A CUT FOR EACH CLASS: which kinds of line stay in the box and which
  go to the i panel, shown on the class's tallest box as it would
  read. The precedent is Pan, Prometheus, Pandora and Europa, whose
  orbital period went to the i panel. STOP: each cut is Tony's. Bring
  him all the classes in one numbered list, the whole setup at once,
  one class to a line (his way of Dec 17), not one question at a time.
- WHAT A STANDING RULING KEEPS IN THE BOX. Before proposing a cut,
  name each kind of line a ruling places in the box, with the ruling's
  date and words: L-560 (a digit is earned) has the box say when its
  figures are the four-figure fallback; a held body's sentence; a
  prediction's sentence; a comet's JPL class (Dec 10, "in the
  information field": read which field that was built as). If a box
  cannot fit without moving one of those, STOP and bring Tony that
  ruling. Do not move it on the session's own reading.
- BOXES THAT CHANGE BY THE DAY. Europa's box ran to 22 lines on Dec 20
  because its distance figures change with the date; Io stood at 19,
  Ganymede at 20, the Sun's Corona at 21. Say which lines of a box
  change length by the day and how tall each near box can get, or that
  it cannot be measured; propose the room a cut leaves. The walk gates
  the night, and Tony's ruling of Dec 12, 20:22 (L-525, hold the bad
  data) is that one body is never cause to fail the whole night: say
  what a night does when one box crosses the band, and STOP if that
  needs his ruling.
- WHERE THE NUMBERS LIVE, class by class: the config through
  `store_writer`, or lines numbered by kind in the page's code. No
  second copy of any words. STOP before any orrery edit beyond Part
  A's.
- THE SIZE: if Part B is more than this session, propose the split,
  the tallest classes first.
- STOP for anything here the code contradicts.

## Checks

- The Surface walk passes against the new record; the comparison
  names exactly the four sentences.
- The Box fit walk fails on ANY box of the room over the band, the
  nine lines' own rows and every other row alike. Its passing line
  prints how many rows the list holds and how many boxes it measured,
  and a row it cannot measure is named and fails it. Shown red on
  today's page, by the names; its planted fault kept.
- The i panel prints every sentence of a row newly given a short box,
  checked on one row of each class.
- The website's whole run, read from its output; the orrery's checks
  that read the shells.
- Each new check shown red once on a planted fault, by name.

## Tony's phone look

A Mode 5 checklist written after the push and the live check, each
line read against the page first, controls named by their words on
the screen. At least: Jupiter's line, Everything, the first two
bullets; Jupiter's 1 Bar Level row, the i panel, the Voyager 1
sentence; Saturn's 1 Bar Level row, the i panel; then one box of each
class, Halley's first, whole and clear on the phone, and its i panel
holding every word.

## Not in this build, by name

L-595's items 1, 3, 4 and 5, the "5 not drawn" button and push 8's
two checks (the next website session); the dashboard buttons for the
Scene, Surface and Box fit walks and the skills' sentence for the
short box (slice 4's orrery session); the Galactic Tide's kilometres
(L-562, the other distance printers); Earth's mean radius row (L-600,
a store row on a fact sheet alone).

## Closing

A note on L-597, its first line its stamp: the build, the checks as
read, each cut in Tony's words, the files changed by name, his run
order (the orrery first, then the record, then the website, then the
live check) and his phone look; the token count as the environment
prints it. Where We Are by section. `python ledger_index.py
LEDGER_CONSOLIDATED.md`, `--check`, `doc_index.py --caps`. Tony's look
closes L-597.

Written December 2026 with Anthropic's Claude Fable 5.2.

## While Tony is away from his computer (his words of Dec 20, 15:55)

"I am not at my computer, so I won't be able to commit and push in the
near term, but if you can start the next code session, we can do
that." And: "for the review of the sentences, I like to hand that off
to an Opus session to conserve my Fable credits."

The coordinating session wrote this brief and the handoff into his
orrery folder, and could not write the ledger, Where We Are or the
older brief there: a linked session cannot replace a file it cannot
first read, and those three refused a read as "hardlinked". Their
edits are in `documentation/patch_L597_close_20261220.diff`,
which this session applies first, with `git apply`, on Tony's word in
the prompt below.

So the session starts from his phone, on the un-pushed close in his
orrery folder, and does Part B's Part 1 alone. It writes one file, its
report, `documentation/REPORT_L597_tall_boxes_part1_20261220.md`, and
stops. An Opus coordinating session reviews the report's cuts and
brings them to Tony (its prompt is in the handoff
`HANDOFF_coord_20261220_tall_boxes_brief_close.md`). Part A and the
build of Part B start when he is back, has pushed, and says so.

## The one starter prompt

```
This is a build session in the website, tonyquintanilla.github.io.
Read the website's CLAUDE.md and follow it from its first step. The
job is in the orrery folder's
documentation/COORD_L597_boxes_and_sentences_brief_20261220.md.

I am away from my computer, and a coordinating session has left its
close in my orrery folder, not committed or pushed. Before you read
Where We Are, apply its record edits there, which it could not write
itself: in the orrery folder run
git apply --check documentation/patch_L597_close_20261220.diff
and, only if that prints nothing, the same command without --check;
then python ledger_index.py --check and python doc_index.py --caps.
It edits five record files: the ledger, Where We Are, that brief, a
handoff, and the older three-sentences brief. Tell me each command's
last line. If the check fails, change nothing and tell me. After it,
read the records from the folder, not from GitHub.

For now do only Part B's Part 1, on a scratch copy: the tall boxes by
name, and a proposed cut for each class. Write one file, your report,
documentation/REPORT_L597_tall_boxes_part1_20261220.md in my orrery
folder, and give me its findings here in one list. Write nothing else
in either folder, and do not start Part A or any build, until I am
back, have pushed, and tell you to go on. Stop and tell me if anything
in the brief disagrees with the code.
```
