<!-- Doc-Kind: hand | The second read of L-558 (the folds after Mars): every source quotation and sourced figure in the named sections of the two L-558 research reports, checked by script against each page's own text. A check only: nothing repaired, no new search, neither research report edited. Communication; written once. -->
# Report: the L-558 quotations, read a second time against the pages (L-558 (the folds after Mars))

Built on orrery 87296e9878fafcddca8e5f590f7350314817a8c4 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website d51e480e2123e66bb662aeb30c92c666cf33e0c4 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read 2026-12-14 at this session's start: `git rev-parse
HEAD` equal to `git ls-remote origin HEAD` in each folder. The
orrery's only waiting edit was Tony's run record copy
(`WHERE_WE_ARE_12-13-26_2222_run_record.md`); the website was clean.
Since the brief's base (e20d4b39) the orrery gained two commits, both
documents: cc39151 (the giants report) and 87296e9 (the brief).

Tony's two folders: the orrery at
`C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github`
and the website at
`C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io`.

Written 2026-12-14 with Anthropic's Claude Opus 5.5, a check session in
Claude Code, by the brief
`documentation/COORD_L558_quotations_second_read_brief_20261214.md`.

## The answer

Of the 294 source quotations in the sections the brief names, 268 are
in their pages word for word, 11 are there with a small difference
(named below), 1 is not found as written (a formula the PDF prints with
superscripts), and 14 could not be checked because two pages refused
the download (Sori 2018 and Herbert 1987). Of the 38 figure rows, 37
are on their pages beside their labels and 1 is there in another
notation ("72(2)" for "72 +/- 2"). No quotation was found to be absent
from a page that was reached, apart from the one formula.

## The rule files read

- `CLAUDE.md` (the orrery's door; no version line) and
  `PROJECT_INSTRUCTIONS.md`, v4.1, November 25, 2026.
- `documentation/WHERE_WE_ARE.md`, whose "Do next" names the brief.
- The brief, whole.
- `skills/provenance-discipline/SKILL.md`, version 2.45 | 2026-12-14,
  whole.
- `skills/provenance-cross-check/SKILL.md`, version 1.1 | 2026-10-19:
  "Quoting a Worksheet Is Transcription, Not Interpretation" and "The
  Exhibit Requirement", as the brief names.
- `skills/safe-file-editing/SKILL.md`, version 1.16 | 2026-12-09: Line
  Endings, the Encoding Gate, Stamp What You Change.

Nothing was installed. PDFs were read with `pdftotext`, which came with
Git for Windows on Tony's computer; HTML with BeautifulSoup, already
installed.

## What the script does

`documentation/worksheets/check_L558_quotations_20261214.py`, run from
the orrery folder as `python -I -W ignore
documentation/worksheets/check_L558_quotations_20261214.py <command>`:
`fetch` saves the pages, `addbrowser` records a page's text taken in
the browser, `plant` runs the planted faults, `check` writes
`documentation/worksheets/check_L558_quotations_20261214.json` and
prints the counts by section.

THE QUOTATIONS. The brief's pattern (a double mark, at least twelve
characters that are not a double mark, a double mark) is run over each
section with its lines joined, and gives the brief's counts exactly:
402, of which 280 in the surfaces report and 122 in the giants report.
The script stops if any section's count differs from the brief's.

THE PATTERN PAIRS MARKS WRONGLY in two ways, and the script records
both rather than hiding either:
- 74 of the 402 strings are not quotations at all: the report's own
  words between one quotation's closing mark and the next one's
  opening mark, or a piece cut by a quotation nested inside another.
  The brief gives three kinds (SOURCE, OURS, UNCLEAR); these are given
  a fourth, GAP, so that every one of the 402 has a kind and the
  section lines still reconcile. A GAP string is not checked against
  any page. Each is in the JSON with `"kind": "GAP"`.
- 63 quotations the pattern did not pick up as a whole (cut by those
  wrong pairings, or under twelve characters) are found by a second
  reading that pairs an opening mark (after a space, a line's start,
  "(" or "[") with its closing mark. They are numbered M-001 to M-063
  and carry `"set": "missed by the pattern"` in the JSON. 48 are
  SOURCE and were checked; 15 are OURS.

Every string has a kind written in the script's table by ID, with the
line it stands on; the script stops if a line does not match.

THE PAGES were saved outside both repositories, in
`C:\Users\tonyq\AppData\Local\Temp\claude\s\916658153404\scratchpad\L558_pages`
(96 files, about 76 MB; the scratch folder is cleared by a reboot or a
cleanup, so the record that lasts is the JSON). For each page the JSON
keeps, under `"pages"`, the address, the time fetched (UTC), the HTTP
status, the byte count and the SHA-256 of the bytes saved. 89 page
records: 86 read, 3 refused (below). The script's requests name
themselves as a one-off quotation check.

Six pages refused the download but showed their text in the built-in
browser. Their text was taken from the browser (the page's own
`innerText`), saved, and recorded only if the SHA-256 of the saved
file equals the one computed in the browser; the script refuses a
copy whose hash differs, and did refuse one before the escaping was
made the same on both sides. For these the JSON has no HTTP status
(none is seen in the browser), and the time is when the copy was
recorded. Four of them are only part of the page:
- KNAPMEYER, https://pubmed.ncbi.nlm.nih.gov/34437117/ : title and
  abstract.
- MCKINNON, https://pubmed.ncbi.nlm.nih.gov/27251279/ : title and
  abstract.
- JPLINSIGHT,
  https://www.jpl.nasa.gov/news/nasas-insight-reveals-the-deep-interior-of-mars/ :
  the page's main text, whole (9,724 characters).
- MILITZER2022, https://iopscience.iop.org/article/10.3847/PSJ/ac7ec8 :
  only the one paragraph holding the quotation (510 characters); the
  whole page was too long to carry.
- ACHTERBERG2020, https://iopscience.iop.org/article/10.3847/PSJ/ab9cb6 :
  only the abstract's paragraph holding the quotation.
- RDCU, https://rdcu.be/b32V4 : the human-check screen's heading and
  sentence, which is what the report quotes from that address. Nothing
  on it was clicked.

One address was added beside a listed one: the surfaces report's B3
(Prsa et al. 2016, IAU 2015 Resolution B3) is listed at arXiv's
abstract page, arXiv:1605.09788; its PDF at the same arXiv number was
fetched too, since the quotation is in the paper's body. For Sori 2018
the report's DOI was tried beside its SciX address (both are in the
report's list).

THE MATCH. Report and page are normalised the same way, by these rules
(the JSON carries them under `"rules"`):
1. Unicode NFKC after the symbol rules below (ligatures, superscript
   and subscript digits, non-breaking and thin spaces become plain).
2. Every quotation mark and apostrophe, straight or curly, single or
   double, becomes one plain double mark on both sides.
3. Zero-width spaces and joiners, the word joiner and the byte-order
   mark are removed. (Added during the run, when an ar5iv page,
   MANKOVICH2021, was found to carry zero-width spaces.)
4. The hyphen, non-breaking hyphen, figure dash, en dash and minus
   sign become "-"; the em dash and horizontal bar become "--"; a
   soft hyphen is removed.
5. The plus-minus sign becomes "+/-", and so does EarthRef's inverted
   question mark (the giants report's stated substitution); spaces
   either side of "+/-" are removed.
6. The micro sign and Greek mu become "micro"; a hyphen or space just
   after "micro" is removed.
7. The degree sign becomes " deg ".
8. The circled plus (Earth symbol) becomes "_Earth".
9. The tilde operator, "approximately equal" and the small tilde
   become "~"; spaces just after "~" are removed.
10. The ellipsis character becomes "..."; the multiplication sign
    becomes "x".
11. Runs of white space become one space; " -- " is spaced the same
    on both sides.
12. In the report, a line ending in "-" joins the next line with no
    space. In the page, a word broken by a hyphen at a line's end is
    tried both rejoined and with the hyphen kept.
13. Wikipedia's footnote markers and the TeX copies of formulas that
    ar5iv and arXiv pages carry beside each formula are removed before
    the page's text is taken.
14. A quotation the report joins with "..." is matched part by part,
    in order, each part within 5,000 characters of the one before.
15. Letter case is kept: a quotation found only when case is ignored
    is FOUND, DIFFERENT (case only).

A PDF is read twice by `pdftotext`, as it flows and with its layout
kept; an HTML page twice, its text joined with and without spaces
between tags, and each table row as one line. A quotation is FOUND if
it is in any of these. Otherwise the nearest passage is found and
compared word by word; at least 70 percent alike is FOUND, DIFFERENT
with exactly what differs, below that NOT FOUND with the nearest
passage shown. A FOUND quotation keeps about 60 characters of the page
on each side in the JSON.

A FIGURE ROW is found when the label and the figure's parts, in order,
stand on one table row or line of the page; else within 300 characters
after the label (noted); a figure on the page but not beside its label
is FOUND, DIFFERENT. A figure the report writes "A +/- B" that the
page writes "A(B)", the error in the last digits in parentheses, is
FOUND, DIFFERENT and says so (this rule was added during the run, for
F-26 below, and shown able to fail: "72 +/- 3" and "73 +/- 2" against
the same page both come back NOT FOUND).

## The check can fail: the planted faults

Run by `plant` before the results were trusted, and again at the end.

One character changed in three quotations known to be there:
- S-03-12 (KNAPMEYER, Mars's crust), "24 and 72" changed to "24 and
  73": as given FOUND; changed, FOUND, DIFFERENT. Caught.
- G-12-01 (LINDAL1987, Uranus's radius), "25,559+/-4" changed to
  "25,558+/-4": as given FOUND; changed, FOUND, DIFFERENT. Caught.
- S-07-25 (NEPTUNE_CYCLE), "11-year" changed to "12-year": as given
  FOUND; changed, FOUND, DIFFERENT. Caught.

Mercury's 16 source quotations matched against Pluto's pages (Mercury's
fact sheet against Pluto's, NASA's Mercury page against NASA's Pluto
page, Sori against Nimmo, JPL's radii table against Pluto's fact
sheet): none FOUND. 12 NOT FOUND: S-01-07, S-01-09, S-01-10, S-01-12,
S-01-14, S-01-23, S-01-24, S-01-25, M-002, M-004, M-006, M-007. 4
FOUND, DIFFERENT: S-01-02, S-01-03, S-01-04 and S-01-05, which are
fact-sheet rows ("Equatorial radius (km)" and the like): the same
label stands on Pluto's sheet with a different number, and the script
names the number that differs. That is the outcome the brief asks for
in substance (a wrong page is never FOUND), though not in the word it
uses.

One figure changed: Mercury's JPL mean radius 2439.4 as given FOUND;
as 2439.5, NOT FOUND.

## Counts by section

Each line: the pattern's strings (the brief's count beside it) by kind;
the SOURCE ones by outcome; then the quotations the pattern missed, and
the figure rows. S is `REPORT_L558_surfaces_research_20261213.md`, G is
`REPORT_L558_giants_structure_20261214.md`. Every section was checked;
the brief's order for a short context was not needed.

| Section | Pattern (brief) | SOURCE / OURS / UNCLEAR / GAP | SOURCE outcomes | Missed by the pattern | Figure rows |
|---|---|---|---|---|---|
| S, The four giants: what the surface is | 18 (18) | 15 / 1 / 0 / 2 | FOUND 15 | 1: SOURCE 1, FOUND 1 | - |
| S, 1. Mercury | 26 (26) | 12 / 6 / 0 / 8 | FOUND 8, NOT REACHED 4 | 6: SOURCE 4 NOT REACHED; OURS 2 | 2: FOUND 2 |
| S, 2. Venus | 26 (26) | 16 / 9 / 0 / 1 | FOUND 16 | 1: SOURCE 1, FOUND 1 | 2: FOUND 2 |
| S, 3. Mars | 31 (31) | 18 / 11 / 0 / 2 | FOUND 18 | 2: OURS 2 | 2: FOUND 2 |
| S, 4. Jupiter | 24 (24) | 16 / 8 / 0 / 0 | FOUND 15, NOT FOUND 1 | 0 | 2: FOUND 2 |
| S, 5. Saturn | 30 (30) | 12 / 9 / 0 / 9 | FOUND 12 | 8: SOURCE 6 FOUND 6; OURS 2 | 2: FOUND 2 |
| S, 6. Uranus | 28 (28) | 12 / 11 / 0 / 5 | FOUND 12 | 3: SOURCE 2 FOUND 2; OURS 1 | 2: FOUND 2 |
| S, 7. Neptune | 31 (31) | 17 / 11 / 0 / 3 | FOUND 17 | 3: SOURCE 2 FOUND 2; OURS 1 | 2: FOUND 2 |
| S, 8. Pluto | 66 (66) | 33 / 16 / 0 / 17 | FOUND 31, FOUND DIFFERENT 2 | 14: SOURCE 8 (FOUND 7, FOUND DIFFERENT 1); OURS 6 | 2: FOUND 2 |
| G, The findings in brief | 6 (6) | 4 / 0 / 0 / 2 | FOUND 4 | 2: SOURCE 1 FOUND 1; OURS 1 | - |
| G, 1. Jupiter, The outer part | 18 (18) | 15 / 0 / 0 / 3 | FOUND 10, FOUND DIFFERENT 5 | 3: SOURCE 3 FOUND 3 | - |
| G, 2. Saturn, The outer part | 27 (27) | 26 / 0 / 0 / 1 | FOUND 25, FOUND DIFFERENT 1 | 0 | 2: FOUND 2 |
| G, 3. Uranus, The outer part | 18 (18) | 13 / 0 / 0 / 5 | FOUND 9, NOT REACHED 4 | 5: SOURCE 5 (FOUND 3, NOT REACHED 2) | - |
| G, 4. Neptune, The outer part | 21 (21) | 21 / 0 / 0 / 0 | FOUND 20, FOUND DIFFERENT 1 | 0 | - |
| G, 6. The first report's figures | 32 (32) | 16 / 0 / 0 / 16 | FOUND 15, FOUND DIFFERENT 1 | 15: SOURCE 15 FOUND 15 | 20: FOUND 19, FOUND DIFFERENT 1 |
| All | 402 (402) | 246 / 82 / 0 / 74 | | 63: SOURCE 48, OURS 15 | 38 |

All SOURCE quotations, the pattern's and the missed ones together: 294.
FOUND 268, FOUND DIFFERENT 11, NOT FOUND 1, NOT REACHED 14. Figure rows
38: FOUND 37, FOUND DIFFERENT 1.

## Every quotation and figure not FOUND, in full

NOT FOUND (1):
- S-04-02, S, 4. Jupiter, line 443, source B3 (Prsa et al. 2016,
  arXiv:1605.09788, the PDF): "1 R^N_eJ = 7.1492 x 10^7 m". Nearest
  in the page's text: "m 1RJNe = 7.1492 x 107 m". The PDF prints the
  symbol with a superscript N and subscript eJ and the power as a
  superscript 7, and its extracted text flattens them; the number
  7.1492 is the same. The report's way of writing the formula is not
  the page's text, so it is reported NOT FOUND, with this nearest
  passage.

FOUND, DIFFERENT (11 quotations and 1 figure):
- S-08-40, S, 8. Pluto, line 846, GAZETTEER (the IAU gazetteer's
  Belton Regio page, https://planetarynames.wr.usgs.gov/Feature/16257): "Approval Status: Adopted by IAU". The page
  has "Approval Status Adopted by IAU": the label and the value stand
  in two table cells, with no colon. The colon is the report's.
- S-08-41, S, 8. Pluto, line 847, GAZETTEER: "Approval Date: Sep 22,
  2023". The page has "Approval Date Sep 22, 2023", the same way.
- M-027, S, 8. Pluto, line 842, FROZEN_PLAINS: "Pluto's vast
  heart-shaped feature -- informally named "Tombaugh Regio"". The page
  has a single dash ("-") where the report has "--".
- G-10-03, G, 1. Jupiter, The outer part, line 398, LINDAL1981 (the
  EarthRef abstract): "which best fits the 100-mbar isobaric surface
  has an equatorial radius of 71,541+/-4 km". The page has "100-mbary",
  EarthRef's garbling; the rest is the same.
- G-10-05, G, 1. Jupiter, The outer part, line 402, IRWIN2025 (the
  Oxford repository's PDF): "aqueous-ammonia/water-ice, ammonium
  hydrosulfide (NH4SH) and ammonia at pressure levels 10, 2, and 0.7
  bar, respectively". The page has "~10," where the report has "10,":
  the report dropped the "~". The page's text also breaks after "and"
  for a page footer ("1 of 40 IRWIN ET AL. Journal of Geophysical
  Research: Planets 10.1029/2024JE008622") and then goes on "0.7 bar,
  respectively"; that break is the PDF's, not a difference.
- G-10-06, G, 1. Jupiter, The outer part, line 405, ATREYA2005: "at 500
  mb for 0.01x solar N/H... and at 1000 mb for 4x solar N/H". The page
  has "at ~500 mb for 0.01x solar N/H,": the report dropped the "~".
  The second part, "and at 1000 mb for 4x solar N/H", is in the same
  sentence. (The comma after "N/H" is where the report's "..." begins
  and is not a difference.)
- G-10-13, G, 1. Jupiter, The outer part, line 420, SEIFF1998: "a
  remarkably deep isothermal layer was found in the stratosphere from
  90 to 290 km with T~160 K". Found only with case ignored: the page
  begins the sentence "A remarkably".
- G-10-14, G, 1. Jupiter, The outer part, line 422, GARCIAMUNOZ2017:
  "near the 1 micro-bar level, close to the base of the thermosphere".
  The page's PDF text has a broken character where the micro sign
  stands; the report itself noted that loss. The words are the same.
- G-11-24, G, 2. Saturn, The outer part, line 521, STROBEL2016:
  "Inferred temperatures near the lower boundary are ~ 150 K, rising
  to an asymptotic value of ~ 400K at equatorial latitudes". The page
  has "~400 K", with a space before the K.
- G-13-06, G, 4. Neptune, The outer part, line 671, IRWIN2019H2S (the
  arXiv abstract page): "the principal constituent of the 2.5 - 3.5-bar
  cloud is likely to be H2S ice". The page writes the formula in TeX,
  "H$_2$S ice."; the words are the same.
- G-14-07, G, 6. The first report's figures, line 731, LINDAL1987 (the
  EarthRef abstract): "At the 2.3-bar level the nominal model has a
  temperature of 101 K with a 1 sigma uncertainty of 2 K". The page has
  "1&sgr" (an unconverted HTML entity for sigma) where the report has
  "1 sigma".
- Figure F-26, G, 6. The first report's figures, line 733,
  NETTELMANN2013 (ar5iv): Neptune's 1-bar temperature "72 +/- 2 K",
  given in a table citing Lindal (1992). The page's Table 1 has
  "72(2)" with footnote a, "Lindal (1992)", and the table's note says
  "Numbers in parenthesis are the observational error bars in the last
  digits." The same value, written another way. (F-22, Uranus's
  "76(2)" in the same table, footnote b, "Lindal et al. (1987)", is
  FOUND as the report writes it.)

## The pages not reached

Two sources, 14 quotations. Neither is a missing quotation: the
pages' text was not obtained.

- SORI, Sori, M. M. (2018), "A thin, dense crust for Mercury", Earth
  and Planetary Science Letters 489. Tried:
  https://scixplorer.org/abs/2018E&PSL.489...92S/abstract (HTTP 405, a
  "confirm you are human" page) and
  https://doi.org/10.1016/j.epsl.2018.02.033 (the download gets a
  redirect page with no text; in the browser, ScienceDirect shows "Are
  you a robot?" and a captcha). Neither human check was completed.
  Quotations, all in S, 1. Mercury:
  - S-01-10, line 222: "Mercury and the Moon have a similar proportion
    of their rocky silicates composing their crusts"
  - M-002, line 231: "25% lower than the most recently reported and
    previously thinnest number."
  - M-004, line 235: "Assuming Airy isostasy, I find the best fit value
    for Mercury's mean crustal thickness is 26 +/- 11 km"
  - M-006, line 245: "26 +/- 11 km"
  - S-01-23, line 246: "Assuming Airy isostasy"
  - M-007, line 246: "best fit value"
  - S-01-24, line 249: "A thin, dense crust for Mercury"
  - S-01-25, line 250: "Assuming Airy isostasy, I find the best fit
    value for Mercury's mean crustal thickness is 26 +/- 11 km"
- HERBERT1987, Herbert, F., Sandel, B. R., Yelle, R. V., et al.
  (1987), "The Upper Atmosphere of Uranus: EUV Occultations Observed by
  Voyager 2", JGR 92 (A13). Tried:
  https://spacewx.com/wp-content/uploads/2024/02/P_HEL_PSSD_U_JGR_1987.pdf
  (HTTP 403). A PDF's text cannot be taken from the browser pane, so
  the browser was not a way round. Quotations, all in G, 3. Uranus,
  The outer part:
  - M-046, line 604: "The atmospheric temperature above about 0.01 to
    0.001 micro-bar is 800 +/- 100 K"
  - G-12-15, line 611: "from about 150 to 6500 km above 1 R_U"
  - M-048, line 611: "by convention defined as 1 R_U"
  - G-12-16, line 612: "nearly opaque at an altitude of about 4000 km"
  - G-12-17, line 612: "up to the vicinity of the exobase near 1.25
    R_U, where atomic H becomes the major constituent"
  - G-12-18, line 614: "with number densities of several hundred cm-3
    at 2 R_U"

## What this check does not say

FOUND means the words are on the page at the address listed. It does
not say the report read them rightly, or that the page is the right
authority; that judgment is the coordinating session's. The OURS
strings (82 in the pattern, 15 missed) are the reports' own words,
rows, file names and labels, and were not checked against any page. No
quotation was looked for anywhere but the address its report lists.

## The size

Read: the rule files and the brief, 262,295 bytes (CLAUDE.md 5,798;
PROJECT_INSTRUCTIONS.md 43,624; WHERE_WE_ARE.md 52,823; the brief
10,230; provenance-discipline 79,949 whole; provenance-cross-check and
safe-file-editing in the parts named, of 31,971 and 37,930); the two
research reports in their named sections and source lists, of 57,013
and 57,011 bytes. Saved outside the repositories: 96 files, about 76
MB of pages. Written in the orrery: the script (55,515 bytes), its
output (327,537 bytes) and this report.
