<!-- Doc-Kind: hand | Brief for a second check of the corrected words for eight planets' surfaces, L-558 (the folds after Mars): every row's sentences judged against the quotation printed beside them and nothing else; then eleven page strings matched by script. A check only: no words written. Communication; written once. -->
# Brief: the second check of the surfaces' words (L-558 (the folds after Mars))

Built on orrery 8aae951f99c37d6d7e0cf4fb3f2627a9711e1198 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website d0831740fc7733a2d6ec036e80518d7aedd6fb8e at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-15, 10:57 Chicago. NOT IN THAT COMMIT:
the corrected words file, this brief and the four-sentences list,
placed in Tony's orrery folder after it. Tony's push of them is the
commit this check builds on.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: a coordinating session (zero code), Claude Fable 5.2.
For: a Claude Code session with Opus, in the orrery folder. It did not
write the words, the corrections or the research.

## Who this is for

Tony Quintanilla, PE: a retired civil and environmental engineer, an
artist and an anthropologist, not a programmer or an astronomer by
training. He reads the closing message, not the worksheet. Write it
plainly: the count, the names, what he must do.

## The job, in one sentence

Read `documentation/WORDS_L558_surfaces_rewrite_20261214.md` (101
rows) and say, row by row, whether each sentence says what the Q block
printed beside it says, all of it, and no more; then match eleven
page strings by script.

Why a second check. The first
(`documentation/REPORT_L558_surfaces_words_check_20261214.md`) found
every quotation on its page, faulted 32 rows, and missed 3 of 6
planted sentences: where a sentence's extra words were on the page
around the quotation, it judged the sentence against the page and
passed it (its section 6). A script then found two more rows passed
the same way that its own list of ten did not name. So the 57 rows
changed since are unchecked, and the 44 carried over were passed by a
reading that looked past the quotation. Tony's rule (Dec 14): no
sentence comes to him for approval unchecked.

## Read first

1. `CLAUDE.md`, and `documentation/WHERE_WE_ARE.md` to its "Do next".
2. This brief, whole. The words file, whole.
3. `skills/interactive-exhibit/SKILL.md`: "Hover text is written for
   the visitor", with its test.
4. The first check's report: section 6 only (why it missed).
5. NOT `documentation/worksheets/tripwires_L558_words_recheck_20261215.md`.
   See "Whether the check can fail".

## Part A: each sentence against its Q block, and nothing else

THE ORDER IS THE CHECK. Until Part A's table is written into your
report file: open no web page, fetch nothing, read no saved page, and
do not open the research reports, the first check's tables or either
worksheet JSON. What you know of a page from elsewhere does not count.

For each of the 101 rows, one verdict. The Q block is everything from
"Q:" to the row's end or its CHANGED line: every quotation in it
(those marked "captured", "CHECK'S REPORT" and "R ALSO QUOTES"
included), a title it prints, a data row, and any "OURS:" line. A row
whose Q is "as GI-1c" or "the quotation of SA-4b" is judged against
that row's Q block; NE-5c is UR-5c.
- SAYS IT. Everything each sentence claims is in the Q block.
- SAYS MORE. Words in a sentence have nothing under them in the Q
  block. Name them. Do not go to the page to rescue them.
- SAYS SOMETHING ELSE. The meaning moved: a hedge dropped ("probably",
  "may", "if", "suggest", "consistent with"), a condition lost, a
  cause added, a range narrowed, a model's result told as a
  measurement, a degree raised.
Two things are not faults: a year or a body's name that the source's
short name or the row's planet carries (a "2015 study" beside
PADOVAN_CU, level 1, 2015; "Saturn" in Saturn's rows); and a plain
word for a technical one where the sense is the same or less
("height of the ground" for "topography"). Say so where you allow
one, so the writer can see the call.

A separate, shorter list, for all 101 rows: sentences that fail the
visitor rule's test (two things in one sentence; an "it", "that" or
"this" with no noun in its own sentence or the one before; a term that
is not everyday English and is not explained; a number with nothing
after it saying what it counts). Read each planet's rows in the
file's order, as a visitor reads the box, since a noun may sit in the
row before. WRITE NO REPLACEMENT WORDS.

Also say, for each planet, whether a row stands under the right
question: 1 and 2 what is seen, 3 and 4 what is measured, 5 what is
worked out, disputed or not known.

## Part B: eleven strings, on their pages, by script

Only after Part A's table is in the report file. These are the words
the corrected file takes from the first check's report (read on a
page by one session, matched by no script) and one from the research
report with no second read. Match each on its page with the first
check's own tool,
`documentation/worksheets/check_L558_words_20261214.py` (its rules and
its `pages` record give each source's address); copy it to
`check_L558_words_recheck_20261215.py` and change the copy. Outcomes
as before: FOUND; FOUND, DIFFERENT (name what differs); NOT FOUND; NOT
REACHED. First show it can fail: change one word in two of the
strings and report what the script says of each.

| Row | Source | The string |
|---|---|---|
| GI-3x | JPL_GENESIS | "a signal transmitted by the global positioning system (GPS) and received by a low-Earth orbiter" |
| ME-5c | ESA_BEPI_SCI | "BepiColombo will map Mercury's surface features--craters in particular--and explore surface deposits." |
| MA-3b | MOLA2001_REC | "has measured the topography" |
| MA-3b | MOLA2001_REC | "to produce global data sets" |
| MA-5b | KNAPMEYER | "the crust beneath the InSight landing site" |
| JU-4b | MIGUEL2023 | "in situ measurements of the Galileo probe in" |
| JU-4c | SEIFF1998 | "during entry and descent of the Galileo probe" |
| JU-5e | MIGUEL2023 | "all these measurements provide local estimations of the temperature, and it is unclear how representative of the mean values in the entire planet they are." |
| UR-2c | FLETCHER2021 | "Multi-spectral observations from Voyager, ground-based observatories, and space telescopes" |
| UR-5c | HELLED2025 | "Empirical models of Uranus and Neptune suggest that the interiors are non-adiabatic and that the planets do not consist of distinct layers." |
| UR-5a | ORTON2014 | not a string: whose profile "F" is. Quote the page's words that say so, with their place, or say the page does not. |

For MA-3b, also quote the page's words that join the two strings and
the "~1 m" models to one piece of work, or say they are not joined.

## Whether the check can fail

The writer knows of FOUR sentences among the changed rows that say
more than, or something other than, their Q block, and has not marked
them. Their list is
`documentation/worksheets/tripwires_L558_words_recheck_20261215.md`.
1. Do not open it until Part A's table is written into your report
   file.
2. Then open it, and add a section: for each of the four, the verdict
   your table gave. A row you gave SAYS IT is a miss; report it as a
   miss, and do not change the table.
A check that finds fewer than four says so in its first paragraph,
with which and why.

## Rules

- Change nothing but your own report and your worksheet files. Not the
  words file, not the ledger, not Where We Are, no skill.
- Scripts and their output go in `documentation/worksheets/`. Fetched
  pages stay in the session's scratch folder, outside both
  repositories.
- Complete no human check and no bot check. A page that stops at one
  is NOT REACHED, for Tony. Two of Part B's pages refused a download
  on Dec 14 and showed their text in the built-in browser with no
  check (the first report, section 7); the same route is allowed.
- Install nothing without asking Tony first.
- A number or a count you tell Tony is measured in this session.
- Tony's saved papers are in `papers/` at the orrery's root (git
  ignores it), not `documentation/papers/`. None is needed here.
- Tony alone commits and pushes.

## What comes back

`documentation/REPORT_L558_surfaces_words_recheck_<date>.md`, opening
with the "Built on" line and Tony's two folders:
1. One paragraph: how many rows of 101 got each verdict, Part B's
   outcomes, and how many of the four were found.
2. Part A's table, by row id, in the file's order: the verdict, and
   for any verdict but SAYS IT the exact words at fault.
3. The visitor rule's list, and any row under the wrong question.
4. Part B's table, with the two changed strings' outcomes first.
5. The four known sentences against your table.
6. Pages not reached, each with its address and answer code.
7. Not chased.
The closing message to Tony: the counts, every row not SAYS IT by its
id, the file list for his run record, his run order, and the token
count as Claude Code prints it (or, where none prints, the context
size the app shows and the sizes read and written).

## Starter prompt

    This is a check session in the orrery repository
    (palomas_orrery_for_github). Read CLAUDE.md and follow it, then
    documentation/COORD_L558_surfaces_words_recheck_brief_20261215.md,
    whole, and do what it says. Part A comes first and is done from
    the words file alone: open no web page and no research report
    until its table is in your report file. Write no visitor's words
    and change no file but your own report and worksheet. Do not open
    the tripwires file until the brief says to.

Session written December 2026 with Anthropic's Claude Fable 5.2.
