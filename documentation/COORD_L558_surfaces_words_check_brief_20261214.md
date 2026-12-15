<!-- Doc-Kind: hand | Brief for a check session on the rewritten words for eight planets' surfaces, L-558 (the folds after Mars): a second read of the quotations no second session has read, and a judgment of every sentence against its quotation. A check only: no words written, no code but its own worksheet script. Communication; written once. -->
# Brief: the check of the surfaces' rewritten words (L-558 (the folds after Mars))

Built on orrery 6cda439af892882b406574585f6560b0fae2483d at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website d51e480e2123e66bb662aeb30c92c666cf33e0c4 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-14, 20:45 Chicago.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: a coordinating session (zero code), Claude Fable 5.2.
For: a Claude Code session with Opus, in the orrery folder. It did not
write the words and did not write the research.

## Who this is for

Tony Quintanilla, PE: a retired civil and environmental engineer, an
artist and an anthropologist, not a programmer or an astronomer by
training. He reads the closing message, not the worksheet. Write it
plainly: the count, the names, what he must do.

## The job, in one sentence

Read `documentation/WORDS_L558_surfaces_rewrite_20261214.md` (103
rows, each a sentence a visitor would read beside the quotation it
rests on) and say, row by row, whether the quotation is on its page
and whether the sentence says what the quotation says, all of it, and
no more.

Tony's rulings behind it, Dec 14: to a second read by a session that
did not write the reports, "Yes" (17:00); to no outside model for this
slice, with this sentence check in its place, "Yes" (19:57).

## Read first

1. `CLAUDE.md`, and `documentation/WHERE_WE_ARE.md` to its "Do next".
2. This brief, whole. The words file, whole.
3. `skills/provenance-discipline/SKILL.md`: The Access Standard, with
   "Which source, in order of priority". `skills/interactive-exhibit/
   SKILL.md`: "Hover text is written for the visitor", with its test.
4. `documentation/REPORT_L558_quotations_second_read_20261214.md`: how
   it read a page, and its outcomes. Its script,
   `documentation/worksheets/check_L558_quotations_20261214.py`, and
   its `.json` are yours to copy from.
5. NOT `documentation/worksheets/tripwires_L558_words_20261214.md`.
   See "Whether the check can fail".

## Part 1: is each quotation on its page

In the words file a quotation's source carries a letter: (R), (S) or
(G), the report it came from.
- (R), the rewrite's research,
  `REPORT_L558_surfaces_rewrite_research_20261214.md`. Its own session
  checked these and nobody else has. Fetch each page's own text (raw
  HTML, a PDF's text; never a tool's summary of a page), normalise as
  the second read did, and match each quotation. Outcomes: FOUND;
  FOUND, DIFFERENT (say the difference); NOT FOUND; NOT REACHED (the
  address and the answer code). The addresses are in R's list of
  sources.
- (S) and (G): the second read covered these. Do not fetch them
  again. Look each up in the second read's `.json` and report its
  outcome there. One that is not there, or was not FOUND there, is
  named and then fetched.
- A row of a data file (in backticks) is matched as a row.
- A source's TITLE quoted as evidence (LINDAL1981, LINDAL1987,
  LINDAL1990, HAMMEL1989, KNAPMEYER, NIMMO, NIMMO2016) is matched like
  a quotation.

FIRST, SHOW IT CAN FAIL: three quotations changed by one character
come back NOT FOUND, as the second read did. Print what was compared,
against what, and how many.

## Part 2: does each sentence say what its quotation says

For each row, one verdict, and for any verdict but the first the
exact words at fault:
- SAYS IT. Everything the sentence claims is in the quotation.
- SAYS MORE. Words in the sentence have nothing under them in the
  quotation. Name them. Then read the page around the quotation: if
  the page supports them, quote the page's words and their place; if
  not, say so.
- SAYS SOMETHING ELSE. The meaning moved: a hedge dropped ("probably",
  "may", "if"), a condition lost, a cause added, a range narrowed, a
  model's result told as a measurement.
- NO QUOTATION. The row has none of its own. Say whether the rows it
  points to carry it.
Also, for each row, whether its source's level allows the use: a
FIGURE resting only on a level 3 page is named.

A separate, shorter list: sentences that fail the hover rule's test
(two things in one sentence; an "it" or "that" without its noun; a
term that is not everyday English and is not explained). Name the row
and the fault. WRITE NO REPLACEMENT WORDS. The writer corrects; you
check.

## Points the writer asks you to settle from the page

1. VE-2b: does TAYLOR2018's sentence name a source for "100 metres"?
   If it names none, the figure is a lead.
2. UR-5c (and NE-5c): the whole sentence around HELLED2025's clause
   "that the planets do not consist of distinct layers", and its
   hedge.
3. UR-5a: is "above this level" a fair reading of where ORTON2014's
   warmer temperatures apply?
4. VE-4a: what the data file's lowest rows are (measured, or carried
   down from higher), if its page or header says.
5. PL-5f: is "possible, not found" fair to both papers' abstracts?
6. NE-4a: MIGUEL2023 cites the Uranus paper for Neptune's 72 K. Does
   any page reached give "72 +/- 2" with Lindal (1992) named?

## Whether the check can fail

The writer knows of SIX sentences that say more than the quotation
beside them, and has not marked them. Their list is
`documentation/worksheets/tripwires_L558_words_20261214.md`.
1. Do not open it until Part 2's verdict table is written into your
   report file.
2. Then open it, and add a section: for each of the six, the verdict
   your table gave. A row you gave SAYS IT is a miss; report it as a
   miss, and do not change the table.
A check that finds none of the six has not shown it can fail, and the
report says so in its first paragraph.

## Rules

- Change nothing but your own report and your worksheet files. Not the
  words file, not the ledger, not Where We Are, no skill.
- Scripts and their output go in `documentation/worksheets/`:
  `check_L558_words_<date>.py` and `.json`. Fetched pages stay in the
  session's scratch folder, outside both repositories.
- Complete no human check and no bot check. A page that stops at one
  is NOT REACHED, for Tony.
- Install nothing without asking Tony first.
- A number or a count you tell Tony is measured in this session.
- `documentation/papers/`: if it exists by then, a paper there is read
  from there and named as read from his folder.
- Tony alone commits and pushes.

## What comes back

`documentation/REPORT_L558_surfaces_words_check_<date>.md`, opening
with the "Built on" line and Tony's two folders:
1. One paragraph: how many rows of 103 got each verdict, how many
   quotations each Part 1 outcome, and whether the six were found.
2. Part 1's table, by source.
3. Part 2's table, by row id, in the file's order.
4. The six points above, each answered from the page.
5. The hover rule's list.
6. The six known sentences against your table.
7. Pages not reached, each with its address and answer code.
8. Not chased.
The closing message to Tony: the counts, every row not SAYS IT by its
id, the file list for his run record, his run order, and the token
count as Claude Code prints it.

## Starter prompt

    This is a check session in the orrery repository
    (palomas_orrery_for_github). Read CLAUDE.md and follow it, then
    documentation/COORD_L558_surfaces_words_check_brief_20261214.md,
    whole, and do what it says. Write no visitor's words and change no
    file but your own report and worksheet. Do not open the tripwires
    file until the brief says to.

Session written December 2026 with Anthropic's Claude Fable 5.2.
