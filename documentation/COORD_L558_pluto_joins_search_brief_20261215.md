<!-- Doc-Kind: hand | Brief for a short search, L-558 (the folds after Mars): one page at level 1 to 3 for each of the two joins Pluto's words wait on, and one line that says Tharsis is volcanic, each matched on its page by script. A search only: no visitor's words written. Communication; written once. -->
# Brief: a short search for Pluto's two joins and one line on Tharsis (L-558 (the folds after Mars))

Built on orrery e6c45318f8ab879289f875a1841949dd4116ddc5 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website d0831740fc7733a2d6ec036e80518d7aedd6fb8e at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-15, 21:20 Chicago. NOT IN THAT COMMIT:
the words file as corrected at 21:08 and this brief, placed in Tony's
orrery folder after it. Tony's push of them is the commit this search
builds on.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: a coordinating session (zero code), Claude Fable 5.2.
For: a Claude Code session with Opus, standard effort, in the orrery
folder. Tony, Dec 15, 21:18, asked whether to start the search:
"Please assign the search to an Opus Code session."

## Who this is for

Tony Quintanilla, PE: a retired civil and environmental engineer, an
artist and an anthropologist, not a programmer or an astronomer by
training. He reads the closing message, not the worksheet. Write it
plainly: which statements were found, where, and what he must do.

## The job, in one sentence

For each of the three statements below, find one page at level 1 to 3
whose own words say it, quote those words exactly, and match them on
the page by script.

Why. Seven planets' words are approved. Pluto's are not shown to Tony
yet: its rows speak of one plain under three names, and nothing in
hand better than Wikipedia says the three are one place
(`documentation/WORDS_L558_surfaces_rewrite_20261214.md`, "Held", 3,
and Pluto's own HELD line). Mars's row MA-2b lost the word "volcanic"
because no quotation in hand says it of Tharsis.

## The three statements

J1. THE PLAIN IN THE HEART IS SPUTNIK PLANITIA. PL-2a rests on FROZEN
    PLAINS (level 3): "In the center left of Pluto's vast heart-shaped
    feature ... lies a vast, craterless plain". PL-2b and PL-2c name
    "Sputnik Planitia" (KEANE2016; GAZ_SPUTNIK). Wanted: words that
    put the heart, or its plain, and the name Sputnik Planitia (or
    Sputnik Planum, if J2 is found) in one passage.
J2. "SPUTNIK PLANUM" IS THAT PLACE UNDER ITS EARLIER NAME. PL-4b,
    PL-5a and PL-5b rest on papers that say "Sputnik Planum"
    (MCKINNON, TRILLING); PL-2c says the IAU adopted "Sputnik
    Planitia" in 2017. Wanted: words that name both, and say one
    replaced the other or that they are one feature.
J2b. "SP" IN MOORE2016 (PL-4a: "along the west margin of SP").
    Wanted: the words on that paper's own page that say what "SP"
    stands for.
J3. THARSIS IS VOLCANIC. MA-2b rests on SMITH1999_REC: "the Tharsis
    province". Wanted: one sentence that calls Tharsis volcanic, or
    says volcanoes built it.

WHAT COUNTS AS SAYING IT. Both ends of a join are in the words you
quote: one sentence, or sentences that follow one another in one
passage. A join you make yourself from two pages is not a source; if
that is all there is, the statement is NOT FOUND, and you say what
each page does say.

THE LEVELS are provenance-discipline's, "Which source, in order of
priority" (`skills/provenance-discipline/SKILL.md`): read that
section. These are descriptions with no figure in them, so a level 3
page is a source for them. Wikipedia is level 4, a lead only.

## Where to look, in this order

1. THE PAGES ALREADY SAVED OR NAMED. The join may sit a few sentences
   from a quotation already in hand. Fetch again, with the tool, the
   pages of FROZEN PLAINS, KEANE2016, GAZ_SPUTNIK, MOORE2016,
   MCKINNON, TRILLING and NIMMO2016 for J1 to J2b, and SMITH1999_REC
   for J3. All eight have an address in
   `documentation/worksheets/check_L558_words_20261214.json` (its
   "pages" record) or in the second read's script (its SOURCES),
   counted Dec 15 by search for each name. PL-4b's block already shows
   MCKINNON's "informally named Sputnik Planum" after "The vast, deep,
   volatile-ice-filled basin": read what stands around it.
2. ONLY IF A STATEMENT IS STILL NOT FOUND: new pages, at most six
   opened for each statement. Leads, not facts: the IAU's and the
   USGS Gazetteer's pages on Pluto's names; NASA's and the New
   Horizons mission's own pages; an abstract at level 1.
Stop at the first page that says a statement. If a second, higher
level page turned up on the way, report both; do not go looking for
one. The limit of six is this brief's, so the search ends; a statement
not found inside it is reported NOT FOUND, with every page tried.

## The script

Copy `documentation/worksheets/check_L558_words_recheck_20261215.py`
to `check_L558_pluto_joins_<date>.py` and change the copy: its
sources, and your quoted strings in place of its eleven. It imports
the second read's matching (`check_L558_quotations_20261214.py`, its
rules 1 to 15); leave that file as it is. Outcomes as before: FOUND;
FOUND, DIFFERENT (name what differs); NOT FOUND; NOT REACHED.
FIRST SHOW IT CAN FAIL: change one word in two of your strings and
report what the script says of each.

## Rules

- WRITE NO VISITOR'S WORDS, and propose none. The coordinating session
  writes Pluto's words from what you bring back, and Tony approves
  them.
- Change nothing but your own report and your worksheet files. Not the
  words file, not the ledger, not Where We Are, no skill.
- Scripts and their output go in `documentation/worksheets/`. Fetched
  pages stay in the session's scratch folder, outside both
  repositories.
- Complete no human check and no bot check. A page that stops at one
  is NOT REACHED, for Tony. A page that refuses a download and shows
  its text in the built-in browser with no check may be read there, as
  on Dec 14 and 15.
- Install nothing without asking Tony first.
- What you know of Pluto or Mars from elsewhere does not count. A
  statement is found when a page's words are quoted and matched.
- A number or a count you tell Tony is measured in this session.
- Tony's saved papers are in `papers/` at the orrery's root (git
  ignores it), not `documentation/papers/`. None is needed here.
- Tony alone commits and pushes.

## What comes back

`documentation/REPORT_L558_pluto_joins_search_<date>.md`, opening with
the "Built on" line and Tony's two folders:
1. One paragraph: for J1, J2, J2b and J3, found or not, and at what
   level.
2. A table, one row for each statement found: the source's short name
   and what it is, its address, its level and why, the page's words
   exactly, and the script's outcome.
3. The two changed strings' outcomes.
4. Every page opened and not used, by address, each with one line on
   what it does say.
5. Pages not reached, each with its address and answer code.
6. Not chased.
The closing message to Tony: which statements were found and which
were not, the file list for his run record, his run order, and the
token count as Claude Code prints it (or, where none prints, the
context size the app shows and the sizes read and written).

## Starter prompt

    This is a research session in the orrery repository
    (palomas_orrery_for_github). Read CLAUDE.md and follow it, then
    documentation/COORD_L558_pluto_joins_search_brief_20261215.md,
    whole, and do what it says. It is a short search: three
    statements, each to be found in a page's own words and matched by
    script. Write no visitor's words and change no file but your own
    report and worksheet.

Session written December 2026 with Anthropic's Claude Fable 5.2.
