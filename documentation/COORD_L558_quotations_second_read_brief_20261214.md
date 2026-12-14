<!-- Doc-Kind: hand | Brief for a second read of the quotations in the two L-558 research reports (the planets' surfaces, the giants' outer parts), written by the coordinating session of Dec 13 and 14 2026 (Claude Fable 5.2): why, which quotations, how they are checked by a script against each page's own text, what is reported, and the starter prompt. A check only: it repairs nothing. -->
# Brief: a second read of the surfaces' quotations, by script (L-558 (the folds after Mars))

Built on orrery e20d4b39016aa6266f8a519ce0fc1713b714d906 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website d51e480e2123e66bb662aeb30c92c666cf33e0c4 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-14, 16:40 Chicago. The giants' report was
read from Tony's folder (57,011 bytes, 818 lines), not yet on GitHub;
Tony pushes it with this brief before the session starts. Line numbers
below are those of the two reports as they stood then.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: a coordinating session (zero code), Claude Fable 5.2.
Type: A CHECK. One script, its output, one report. It repairs nothing.

## Why

Tony, Dec 14, 16:48: "are you satisfied that the sourcing meets our
requirements and that unsourced information is removed?" The answer
was no, and he agreed (17:00, "Yes") to a second read now, before any
words reach him, by a session that did not write the reports. What was
measured:
- `REPORT_L558_surfaces_research_20261213.md` had no second read of its
  quotations at all.
- `REPORT_L558_giants_structure_20261214.md` has 163 quotations in its
  four planets' sections; 35 are marked checked, 5 are marked "summary
  only", and the rest were copied once and not read again. Its own
  checkers found three of a fetch tool's summaries wrong.
- A fetch tool that answers with a model's summary of a page is not a
  read of the page. That is the weakness this check removes.

The skill's rule (provenance-cross-check, The Exhibit Requirement):
"The evidence of record is the source text READ IN CONTEXT". This
check establishes one thing only: that each quotation the reports give
is in the page's own text, word for word. It does not judge what a
quotation means, and it finds no new source.

## The job, in one sentence

For every source quotation and every sourced figure in the sections
named below, fetch the page's own text and show by a script whether
the quotation is in it, naming every one that is not.

## Which quotations

THE SECTIONS, and how many quoted strings of 12 or more characters
each holds, counted Dec 14 with the pattern `"[^"]{12,}"` on the lines
given. These counts are the check's denominator: the report accounts
for every one, by section.

`documentation/REPORT_L558_surfaces_research_20261213.md`, 280:

| Section | Lines | Quoted strings |
|---|---|---|
| The four giants: what the surface is | 166-201 | 18 |
| 1. Mercury | 202-269 | 26 |
| 2. Venus | 270-341 | 26 |
| 3. Mars | 342-437 | 31 |
| 4. Jupiter | 438-516 | 24 |
| 5. Saturn | 517-605 | 30 |
| 6. Uranus | 606-676 | 28 |
| 7. Neptune | 677-772 | 31 |
| 8. Pluto | 773-909 | 66 |

`documentation/REPORT_L558_giants_structure_20261214.md`, 122:

| Section | Lines | Quoted strings |
|---|---|---|
| The findings in brief | 68-105 | 6 |
| 1. Jupiter, The outer part | 391-432 | 18 |
| 2. Saturn, The outer part | 488-531 | 27 |
| 3. Uranus, The outer part | 579-616 | 18 |
| 4. Neptune, The outer part | 659-694 | 21 |
| 6. The first report's figures | 725-740 | 32 |

Not in this check: the giants' interior divisions (the giants report's
four "The divisions" sections and its section 5). They wait for each
giant's own fold.

EACH QUOTED STRING IS ONE OF THREE KINDS, and the script's list says
which, so nothing is dropped silently:
- SOURCE: words a report gives as a source's, with the source's short
  name beside them. These are checked.
- OURS: the orrery's own words being judged (the start of a claim
  line), a row's or a file's text, a brief's words, Tony's words. Not
  checked; listed and counted.
- UNCLEAR: the script or the session cannot tell which. Listed, with
  the line, and counted; never guessed into either pile.

AND THE FIGURES OUTSIDE QUOTATION MARKS. A report often gives a
table's figure unquoted (JPL's page, Mercury's row: "Mean Radius"
2439.4 [D] +/-0.1). For the eight "Radius" subsections of the first
report, its eight "Figures" subsections, and section 6 of the giants
report, each figure given as a source's is a FIGURE row: the number as
the source prints it, found in the page's text beside its label.

## How it is checked

1. THE PAGE'S OWN TEXT, NEVER AN ANSWER ABOUT THE PAGE. Each source is
   fetched as the bytes the server sends (the address is in each
   report's list of sources): HTML with its tags stripped; a PDF's
   extracted text; for a page that only a browser shows, the text the
   browser shows, saved. A tool that returns a model's summary or
   answer is not used for this check at all.
2. THE PAGES ARE NOT COMMITTED. They are saved outside both
   repositories, in a scratch folder the report names. The output
   keeps, for each: the address, the time fetched, the byte count and
   the SHA-256 of what was saved, so a later reader can tell whether
   the page has changed.
3. THE MATCH IS A SCRIPT'S. Both sides are normalised the same way
   (runs of white space to one space; a word broken by a hyphen at a
   line's end rejoined; curly quotation marks and long dashes to
   plain ones; and the reports' own stated substitutions, "+/-",
   "micro", "deg", "M_Earth", "~"), every rule listed in the report's
   head. A quotation the report joins with "..." is matched part by
   part, in order.
4. FOUR OUTCOMES for a SOURCE quotation or a FIGURE row:
   - FOUND: in the page's text. The output keeps about 60 characters
     of the page either side, so the context can be read.
   - FOUND, DIFFERENT: the nearest passage, with exactly what differs.
     A missing or added word, a changed number, a changed unit.
   - NOT FOUND: with the nearest passage the script could find, or
     none.
   - NOT REACHED: the page's text was not obtained; the reason, and
     the address, for Tony to try.
5. THE CHECK IS SHOWN ABLE TO FAIL. Before the real run: change one
   character in each of three quotations that are known to be there,
   and show each comes back FOUND, DIFFERENT or NOT FOUND; and match
   one planet's quotations against another planet's page and show
   they are NOT FOUND. The report gives those results by name.
6. NO REPAIR, NO NEW SEARCH. A quotation that is not found is
   reported. Looking for where it might really come from is a later
   session's, with Tony's word. Neither research report is edited.

## What it writes

- `documentation/worksheets/check_L558_quotations_20261214.py`, the
  script, and `documentation/worksheets/check_L558_quotations_20261214.json`,
  its output: one record per quoted string and per figure row, with
  the report, the section, the line, the kind, the source's short
  name and address, the outcome and the context.
- `documentation/REPORT_L558_quotations_second_read_<date>.md`: the
  anchor lines and Tony's two folders; the rule files read; the
  normalising rules; the planted faults' results; then, per section, a
  line that reconciles with the table above (so many SOURCE, OURS,
  UNCLEAR; of the SOURCE ones so many FOUND, FOUND DIFFERENT, NOT
  FOUND, NOT REACHED); then EVERY quotation and figure that is not
  FOUND, in full, with its report, section and line; the pages not
  reached with their addresses; and the size.
- NOTHING ELSE. No row, no words, no ledger note, no edit to Where We
  Are or to either research report. The coordinating session records
  from the report.

## The rules it runs under

- Read `skills/provenance-discipline/SKILL.md` whole (2.45) and, in
  `skills/provenance-cross-check/SKILL.md`, The Exhibit Requirement and
  Quoting a Worksheet Is Transcription, Not Interpretation. The report
  names each rule file read, with its version line.
- A PACKAGE NOT ALREADY INSTALLED on Tony's computer (a PDF reader,
  say) is not installed without asking him first, naming it and what
  it is for.
- THE ORDER, if the context runs short. First: the eight "Radius"
  subsections and the giants report's four "THE 1 BAR LEVEL" bullets.
  Second: the claims marked SUPPORTED or CHANGED for Mercury, Venus,
  Mars and Pluto. Third: the giants' cloud decks and section 6. Fourth:
  the rest. The report says how far it got, by section.
- A REPORT NAMES ITS ITEMS: every count is followed by what it counts,
  and every quotation not found is given in full.

## Afterwards, for the coordinating session (not this session's)

By provenance-cross-check's Slice Relay, once the words are drafted
from what this check leaves standing, the slice's sources go once to
one outside model, with a discovery row for each claim the words had
to leave out, before the build writes any row. Tony carries it.

## Starter prompt (a check session in Claude Code, Opus)

    This is a check session in the orrery repository,
    palomas_orrery_for_github. It writes one script, its output and
    one report. It repairs nothing.

    Start from documentation/WHERE_WE_ARE.md. Then read
    documentation/COORD_L558_quotations_second_read_brief_20261214.md
    whole, and the skills it names.

    First the session-start gates: both HEADs, git status in the
    orrery folder, and the skills you read with each one's version
    line. An edit waiting in my run record copy does not stop you.

    Then do the brief's job. Use each page's own text, never a tool's
    summary of it. Show the check can fail before you trust it. Ask
    me before installing anything.

    Tell me in a sentence what you are doing as you go. Close with
    the counts by section, every quotation not found, the pages you
    could not reach with their addresses, and the context size the
    app shows.

Session written December 2026 with Anthropic's Claude Fable 5.2.
