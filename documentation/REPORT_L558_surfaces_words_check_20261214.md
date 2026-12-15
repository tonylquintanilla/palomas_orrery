<!-- Doc-Kind: hand | The check of L-558's rewritten surface words (the folds after Mars): Part 1, each quotation against its page; Part 2, each of the 103 sentences against its quotation; the writer's six points; the hover rule's list; the six known sentences against the table. A check only: no words written, nothing repaired. Communication; written once. -->
# Report: the check of the surfaces' rewritten words (L-558 (the folds after Mars))

Built on orrery 6e4a5c6df5a4f9e87cfac369d7d42052428a24d8 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website d51e480e2123e66bb662aeb30c92c666cf33e0c4 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main). The orrery was read at this session's start, 2026-12-14:
`git rev-parse HEAD` equal to `git ls-remote origin HEAD`, the only
waiting edit Tony's run record copy
(`WHERE_WE_ARE_12-13-26_2222_run_record.md`). Since the brief's base
(6cda439) the orrery gained one commit, 6e4a5c6 "L558 words" (Tony's:
the brief, the words file, the tripwires file and records). The
website was not opened; its line is the brief's.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written 2026-12-14 with Anthropic's Claude Opus 5.5, a check session in
Claude Code, by `documentation/COORD_L558_surfaces_words_check_brief_20261214.md`.
It did not write the words or the research.

## 1. The answer

The check found 3 of the writer's 6 known sentences (ME-3b, SA-4b,
UR-2c) and missed 3 (MA-5b and JU-4c, given SAYS IT; JU-4b, faulted
for other reasons only). So it has shown it can fail, but only in part,
and the misses have one cause: where a sentence's extra words were on
the page around the quotation, this check judged the sentence against
the page instead of against the quotation, and called it SAYS IT. The
SAYS IT count below is therefore too high by those 3, and by any of
the 10 rows named in section 6 that were judged the same way. The table
is left as it was written, as the brief rules.

Of the 103 rows (counted by script from the words file: GI 6, Mercury
10, Venus 17, Mars 12, Pluto 14, Jupiter 11, Saturn 11, Uranus 11,
Neptune 11), 71 SAY IT, 16 SAY MORE, 15 SAY SOMETHING ELSE, and 1 has
NO QUOTATION of its own (VE-5b). Part 1 compared 151 quotations,
figures, data-file rows and titles: 149 FOUND on their pages (61 of
them by the second read, 88 here), 2 FOUND, DIFFERENT (VE-3a's
figure in IAU's Table 4, where the PDF's text sets the column a line
too high; NE-5b's H2S formula, written in TeX on its page, the second
read's finding), none NOT FOUND and none NOT REACHED. Two pages that
refused the download were read in the built-in browser with no human
check (JAMES2013, KNAPMEYER). The writer's six points are answered
from the pages in section 4; the two that matter most: TAYLOR2018's
"100 metres" sentence names no source, and NE-4a's "72 +/- 2" with
Lindal (1992) named stands in GUILLOT2005's Table 2, a page reached
here.

## The rule files read

- `CLAUDE.md` (the orrery's door; no version line) and
  `PROJECT_INSTRUCTIONS.md`, v4.1, November 25, 2026.
- `documentation/WHERE_WE_ARE.md`, its "Do next" line, which names the
  brief.
- The brief, whole; the words file, whole (860 lines).
- `skills/provenance-discipline/SKILL.md`, "Skill version: 2.45 |
  2026-12-14": The Access Standard, with "Which source, in order of
  priority".
- `skills/interactive-exhibit/SKILL.md`, "Skill version: 1.55 |
  2026-12-13": "Hover text is written for the visitor", with its test.
- `skills/anthropic-skills:built-in-browser` (the app's own skill, for
  the two browser reads).
- `documentation/REPORT_L558_quotations_second_read_20261214.md`,
  whole; its script's normalising and matching code; its JSON, by
  lookup.
- `documentation/REPORT_L558_surfaces_rewrite_research_20261214.md`
  (R): its method, its list of sources, its gaps, pages not reached and
  not chased.

`documentation/papers/` does not exist, so no paper was read from
Tony's folder. Nothing was installed.

## How it was done

`documentation/worksheets/check_L558_words_20261214.py`, run from the
orrery folder as `python -I -W ignore
documentation/worksheets/check_L558_words_20261214.py <command>`
(`rows`, `fetch`, `plant`, `check`), writes
`documentation/worksheets/check_L558_words_20261214.json`.

- THE ROWS are counted from the file by the row pattern (an id such as
  "VE-4a" followed by "V:"): 103, the "XX-0a" of "How to read a row"
  left out. The ids are in the JSON.
- THE QUOTATIONS are a table in the script, row by row, 151 entries.
  The script stops if any quotation, title or data row in the table is
  not in the words file after normalising, so the table is the file's
  and not a retyping; it found none missing.
- THE MATCH is the second read's own: its rules 1 to 15 and its
  functions, imported from `check_L558_quotations_20261214.py` (whose
  SHA-256 is in the JSON), so both checks read a page the same way. A
  data file's row is matched as its tokens, in order, on one whole line
  of the file. A table figure is matched as label, value and "+/-"
  value on one line.
- (R) pages were fetched, 45 addresses, 2026-12-15 about 03:20 to
  03:40 UTC, into the session's scratch folder
  `C:\Users\tonyq\AppData\Local\Temp\claude\s\233231177692\scratchpad\L558w_pages`
  (outside both repositories; cleared by a reboot, so the JSON's
  `pages` record, with each address, time, status, size and SHA-256, is
  what lasts). Two refused the download and were read in the built-in
  browser (section 7).
- (S) and (G) quotations were not fetched: each was looked up in the
  second read's JSON, and the record that holds it is named in the
  JSON. Six were not there (five titles from the reports' source lists,
  and Saturn's polar radius in IAU's Table 4); they are named in
  section 2 and were matched on pages fetched here.
- For Part 2 the page around each quotation was read: from the pages
  fetched here, and for (S) and (G) from the second read's saved copies,
  still on disk at
  `C:\Users\tonyq\AppData\Local\Temp\claude\s\916658153404\scratchpad\L558_pages`.
  No (S) or (G) page was fetched again.

THE CHECK CAN FAIL, shown by `plant` before the results were used and
again in `check`:
- ME-4a, PADOVAN_CU, "35 +/- 18 km" changed to "35 +/- 19 km": as given
  FOUND; changed, FOUND, DIFFERENT, with the differing word named.
- MA-4a, MOLA_CAT, "3411.522" changed to "3411.523": as given FOUND;
  changed, FOUND, DIFFERENT.
- SA-4a, NMSU_SAT's data row "0.0 1000.00 134.8" changed to "134.9":
  as given FOUND; changed, NOT FOUND.
All three caught. The brief's word for the outcome is NOT FOUND; the
second read's matcher, used here unchanged, reports a quotation that
is 70 percent or more alike as FOUND, DIFFERENT and names what
differs, as the second read also reported its plants. Neither is
FOUND. Also: Mercury's 9 (R) quotations matched against two Pluto
pages (MOORE2016, KEANE2016), 18 tries: none FOUND.

A first planted change, on JAMES2013, could not show anything because
that page had refused the download at the time; it was replaced by
MA-4a's before any result was used.

## 2. Part 1: is each quotation on its page

Each line: the source as the words file names it, the report, how many
quotations, figures, rows and titles were compared, their outcomes,
the rows, and for (S) and (G) the second read's record ids. "FOUND" is
matched here; "FOUND (second read)" is the second read's outcome.

| Source | Report | Compared | Outcomes | Rows | Second read |
|---|---|---|---|---|---|
| ARCHINAL2018 | R | 8 | FOUND 7, FOUND, DIFFERENT 1 (below) | GI-1b, ME-3a, ME-3b, VE-3a, MA-3a, MA-3b, UR-3a | |
| NIST811 | R | 1 | FOUND 1 | GI-1c | |
| CGPM10R4 | R | 1 | FOUND 1 | GI-1c | |
| NOAA_PRESS | R | 2 | FOUND 2 | GI-1c, JU-5a | |
| MIGUEL2023 | R | 7 | FOUND 7 | GI-1d, JU-4b, JU-5b, SA-4a, UR-4a, NE-4a | |
| GUILLOT2005 | R | 2 | FOUND 2 | GI-1e, JU-5c | |
| JPL_GENESIS | R | 3 | FOUND 3 | GI-3x | |
| PJ_MERC_CRUST | R | 2 | FOUND 2 | ME-2b | |
| PADOVAN_CU | R | 2 | FOUND 2 | ME-4a | |
| BEUTHE2020 | R | 2 | FOUND 2 | ME-5a, ME-5b | |
| ESA_BEPI_SCI | R | 1 | FOUND 1 | ME-5c | |
| TAYLOR2018 | R | 7 | FOUND 7 | VE-2a, VE-2d, VE-5f, VE-5g | |
| MGN_TOPODS | R | 2 | FOUND 2 | VE-3b | |
| NMSU_VEN | R | 2 | FOUND 2 (one a data row) | VE-4a | |
| JAMES2013 | R | 1 | FOUND 1 (in the browser) | VE-4c | |
| NASA_VEN_2023 | R | 2 | FOUND 2 | VE-5c | |
| SULCANESE2024 | R | 1 | FOUND 1 | VE-5d | |
| MA2026 | R | 1 | FOUND 1 | VE-5e | |
| MA2026R | R | 1 | FOUND 1 | VE-5e | |
| BJONNES2012 | R | 1 | FOUND 1 | VE-5f | |
| SMITH1999_REC | R | 2 | FOUND 2 | MA-2a, MA-2c | |
| MOLA_CAT | R | 2 | FOUND 2 | MA-3b, MA-4a | |
| MOLA2001_REC | R | 1 | FOUND 1 | MA-3b | |
| KEANE2016 | R | 3 | FOUND 3 | PL-2b, PL-5d, PL-5f | |
| GAZ_SPUTNIK | R | 2 | FOUND 2 | PL-2c | |
| MOORE2016 | R | 2 | FOUND 2 | PL-4a, PL-5a | |
| NIMMO2016 | R | 4 | FOUND 4 (one a title) | PL-5e, PL-5f | |
| JUPOCC | R | 2 | FOUND 2 | JU-5a | |
| NETT2013SAT | R | 4 | FOUND 4 | SA-3b, SA-4a, SA-5b, SA-5d | |
| NMSU_SAT | R | 1 | FOUND 1 (a data row) | SA-4a | |
| FORTNEY2023 | R | 1 | FOUND 1 | SA-5c | |
| MILITZER2019 | R | 1 | FOUND 1 | SA-5c | |
| FLETCHER2021 | R | 2 | FOUND 2 | UR-2a, UR-2c | |
| NASA_URANUS | R | 1 | FOUND 1 | UR-2a | |
| NMSU_URA | R | 1 | FOUND 1 (a data row) | UR-4a | |
| CATLING_LAY | R | 1 | FOUND 1 | UR-4c | |
| ORTON2014 | R | 3 | FOUND 3 (one a title phrase) | UR-5a | |
| NMSU_NEP | R | 1 | FOUND 1 (a data row) | NE-4a | |
| NASA FACTS Jupiter, Saturn, Uranus | S | 1 | FOUND (second read) 1 | GI-1a | S-00-06, S-00-07 |
| NASA FACTS Neptune | S | 2 | FOUND (second read) 2 | GI-1a, NE-2b | S-00-08, S-07-08 |
| NASA FACTS Mercury | S | 3 | FOUND (second read) 3 | ME-1a, ME-2a | S-01-09, S-01-12, S-01-14 |
| JPL PHYS | S | 3 | FOUND (second read) 3 | ME-3a, VE-3a, MA-3a | F-02, F-03, F-04, F-05 |
| NASA FACTS Venus | S | 4 | FOUND (second read) 4 | VE-1a, VE-2c, VE-5a | S-02-06, S-02-20, S-02-21, M-008 |
| NASA FACTS Mars | S | 2 | FOUND (second read) 2 | MA-1a, MA-4c | S-03-08, S-03-18 |
| KNAPMEYER | S | 3 | FOUND (second read) 2; title FOUND 1 (in the browser) | MA-4b, MA-5b | S-03-12, S-03-13 |
| CONNERNEY | S | 2 | FOUND (second read) 2 | MA-4c, MA-5a | S-03-21, S-03-24 |
| MAVEN MAP | S | 1 | FOUND (second read) 1 | MA-4d | S-03-26 |
| NASA FACTS Pluto | S | 2 | FOUND (second read) 2 | PL-1a | S-08-14, S-08-27 |
| FROZEN PLAINS | S | 1 | FOUND (second read) 1 | PL-2a | M-032 |
| NIMMO | S | 4 | FOUND (second read) 4 (one a title) | PL-3a, PL-3b | S-08-02 to S-08-05, S-08-59, S-08-60 |
| MCKINNON | S | 3 | FOUND (second read) 3 | PL-4b, PL-5b | S-08-18, S-08-19, S-08-48 |
| TRILLING | S | 1 | FOUND (second read) 1 | PL-5a | S-08-56, M-036 |
| FLOATING HILLS | S | 1 | FOUND (second read) 1 | PL-5c | S-08-31 |
| NASA FACTS Jupiter | S | 3 | FOUND (second read) 3 | JU-2a, JU-2b, JU-5d | S-04-09, S-04-13, S-04-16 |
| NASA FACTS Saturn | S | 2 | FOUND (second read) 2 | SA-2a, SA-2c | S-05-13, M-011 |
| NEPTUNE CYCLE | S | 1 | FOUND (second read) 1 | NE-2c | S-07-25 |
| PRSA2016 | G | 1 | FOUND (second read) 1 | JU-3a | G-10-02 |
| MILITZER2022 | G | 1 | FOUND (second read) 1 | JU-3b | G-09-03, G-10-01 |
| LINDAL1981 | G | 2 | FOUND (second read) 1; title FOUND 1 | JU-3b, JU-4a | G-14-01 |
| GUPTA2022 | G | 1 | FOUND (second read) 1 | JU-4b | G-14-04 |
| SEIFF1998 | G | 1 | FOUND (second read) 1 | JU-4c | G-10-10 |
| IRWIN2025 | G | 1 | FOUND (second read) 1 | JU-5d | G-10-08 |
| FLETCHER2016 | G | 1 | FOUND (second read) 1 | SA-2b | G-11-10 |
| ARCHINAL2018 | G | 3 | FOUND (second read) 2; polar figure FOUND 1 | SA-3a | F-09, F-18, G-09-04, G-11-03 |
| ATREYA2024 | G | 1 | FOUND (second read) 1 | SA-4b | G-11-07 |
| LINDAL1987 | G | 4 | FOUND (second read) 3; title FOUND 1 | UR-3a, UR-3b, UR-4b, UR-4c | G-09-01, G-12-01, G-12-02, M-044, M-050 |
| FLETCHER2021 | G | 1 | FOUND (second read) 1 | UR-5b | G-12-04 |
| HELLED2025 | G | 1 | FOUND (second read) 1 | UR-5c | M-039 |
| LINDAL1990 | G | 4 | FOUND (second read) 3; title FOUND 1 | NE-2a, NE-3a, NE-3b | G-09-02, G-13-01, M-057, M-058 |
| CONRATH1991 | G | 1 | FOUND (second read) 1 | NE-2a | M-056 |
| HAMMEL1989 | G | 3 | FOUND (second read) 2; title FOUND 1 | NE-4b | G-14-28, G-14-29 |
| MF2022 | G | 1 | FOUND (second read) 1 | NE-5a | M-052 |
| IRWIN2022 | G | 1 | FOUND (second read) 1 | NE-5b | G-13-04 |
| IRWIN2019H2S | G | 1 | FOUND, DIFFERENT (second read) 1 | NE-5b | G-13-06 |

Totals: 151 compared (R 83, S 39, G 29). FOUND 149: by the second
read 61, here 88. FOUND, DIFFERENT 2. NOT FOUND 0. NOT REACHED 0.

THE TWO NOT FOUND AS WRITTEN:
- VE-3a, ARCHINAL2018 (R), Venus's mean radius "6051.8 +/- 1.0" in
  Table 4. The script reports NOT FOUND: it looks for the figure on
  Venus's line. The PDF's text, read with its layout kept, sets the
  whole mean-radius column one line above its planets' names: "(Sun)
  2439.4 +/- 0.1 695,700 ...", "Mercury 6051.8 +/- 1.0 2440.53 ...",
  "Venus 6371.0084 ...", "Earth 3389.50 ...". The column in order is
  Mercury, Venus, Earth, Mars, so 6051.8 +/- 1.0 is Venus's, on the
  page, one line from its name in the text. Read by eye in the text,
  not by the script: FOUND, DIFFERENT. (Mars's equatorial 3396.19 +/-
  0.1 is in a column that stands on its own line, and was FOUND.)
- NE-5b, IRWIN2019H2S (G): the second read's G-13-06, FOUND, DIFFERENT:
  the page writes "H$_2$S ice"; the words are the same.

NOT IN THE SECOND READ'S JSON, named, then matched here (all FOUND):
KNAPMEYER's title (MA-4b; PubMed, read in the browser); LINDAL1981's
title (JU-3b; EarthRef, which prints "occulation" as the words file
does); LINDAL1987's title (UR-3b); LINDAL1990's title (NE-3b);
HAMMEL1989's title (NE-4b; NASA's Technical Reports); Saturn's polar
radius "54364 +/- 10" in IAU's Table 4 (SA-3a; on Saturn's line).

## 3. Part 2: does each sentence say what its quotation says

In the words file's order. "At fault" quotes the sentence's words, then
the page's. The level column names a FIGURE that rests on a level 3
page, or on a sentence that names no source; blank where the level
allows the use.

| Row | Verdict | At fault, and the page | Level |
|---|---|---|---|
| GI-1a | SAYS IT | | description, level 3: allowed |
| GI-1b | SAYS MORE | "in its atmosphere": ARCHINAL2018 says only "a one-bar-pressure surface"; its page does not say atmosphere there. Small. | |
| GI-1c | SAYS IT | "close to" rests on the file's OURS arithmetic (0.987), which is stated. | "sea level" is tied to the standard atmosphere only by NOAA_PRESS, level 3; no figure printed |
| GI-1d | SAYS IT | | |
| GI-1e | SAYS IT | | |
| GI-3x | SAYS IT | The page's method begins "By applying certain assumptions on the variability of the index of refraction"; the sentence leaves the assumptions out, which a one-line gloss may. The page describes GPS signals received in Earth orbit, and names the planetary use in the third quotation. | description, level 3: allowed |
| ME-1a | SAYS MORE | "outer layer": the quotation lists "a central core, a rocky mantle, and a solid crust", not which is outer. The page's next paragraph has "Mercury's outer shell, comparable to Earth's outer shell", which is the lithosphere, not the crust. Small. | |
| ME-2a | SAYS IT | | |
| ME-2b | SAYS IT | | |
| ME-3a | SAYS IT | | |
| ME-3b | SAYS MORE | "the MESSENGER spacecraft's": the quotation names the data's kinds, not the spacecraft. The page's sentence before has "The MESSENGER PDS products use a mean radius for Mercury of 2439.4+/-0.1 km" and the one after "maps ... based on MESSENGER data": the page supports it by context, not in the sentence. Also "comes from" for "is motivated by analysis of"; Perry's own figure is 2439.36. | |
| ME-4a | SAYS SOMETHING ELSE | A condition lost. The page: "For an Airy model for isostatic compensation of variations in topography, we infer an average crustal thickness of 35+/-18 km." The sentence keeps "worked out" but drops the model it is worked out in. It stands under question 4, "measured facts". | |
| ME-4b | SAYS SOMETHING ELSE | "Those measurements cover the northern half of the planet": the page says the data were used "to calculate geoid-to-topography ratios over the northern hemisphere of the planet". The limit is on where the ratios were calculated, not on what MESSENGER measured. | |
| ME-5a | SAYS MORE | "produced the crust": the quotation has "produced a secondary magmatic crust". "The crust" claims the whole of it. | |
| ME-5b | SAYS IT | | |
| ME-5c | SAYS IT | | description from the mission's owner: allowed |
| VE-1a | SAYS IT | The page: "the thinnest of skins forms a rocky, exterior crust". | |
| VE-2a | SAYS IT | | |
| VE-2b | SAYS IT | | FIGURE "100 metres" rests on a sentence that names no source (point 1): a lead |
| VE-2c | SAYS IT | | "thousands" of volcanoes is a count on a level 3 page |
| VE-2d | SAYS IT | "plains of broken volcanic rock" for "fragmented volcanic plains": a fair reading. | |
| VE-3a | SAYS IT | | |
| VE-3b | SAYS IT | "nearly the same" rests on the file's OURS comparison (0.35 km inside 1.0 km). | |
| VE-4a | SAYS IT | The data row is at altitude 0.00, and the file: "Altitudes are relative to the sounder probe landing site." See point 4. | |
| VE-4b | SAYS IT | as GI-1c | as GI-1c |
| VE-4c | SAYS IT | | |
| VE-5a | SAYS SOMETHING ELSE | A hedge dropped: "Its surface is young" for "a relatively young surface". | |
| VE-5b | NO QUOTATION | Rests on VE-5c, 5d and 5e. The dispute they carry is about the 2024 study only: MA2026 replies to Sulcanese et al. 2024, and its page has "Robust evidence for present-day volcanism on Venus will require ...". No quotation disputes VE-5c's 2023 study. The three together carry "disputed" for the 2024 reading; "today" is MA2026's "present-day". | |
| VE-5c | SAYS IT | | |
| VE-5d | SAYS IT | The page: "we compared radar images of the same regions observed from 1990 to 1992 with the Magellan spacecraft. We found variations in the radar backscatter". | |
| VE-5e | SAYS IT | | |
| VE-5f | SAYS IT | The page goes on: "The debate on resurfacing history continues". | |
| VE-5g | SAYS IT | | FIGURE "about one thousand" rests on a sentence that names no source (TAYLOR2018; the sentence has no citation): a lead |
| MA-1a | SAYS MORE | "outer shell": the quotation lists core, mantle and crust. The page supports it: "Surrounding the core is a rocky mantle ... and above that, a crust". Small. | |
| MA-2a | SAYS MORE | "high in the south": not in its quotation. The same abstract supports it, in MA-2c's quotation: "the high elevation of the southern hemisphere". Small. | |
| MA-2b | SAYS MORE | "largest" for "Dominant": dominant is not a measure of size. Small. | |
| MA-2c | SAYS IT | | |
| MA-3a | SAYS IT | | |
| MA-3b | SAYS MORE | "mapped ... over the whole planet": MOLA_CAT's quotation is an objective ("The primary objective ... is to determine globally"). The page that supports it is MOLA2001_REC's abstract: "has measured the topography ... to produce global data sets". | |
| MA-4a | SAYS IT | | |
| MA-4b | SAYS SOMETHING ELSE | A step lost. The page: "Global maps of gravity and topography allow extrapolation of this point measurement to the whole planet, showing that the average thickness of the martian crust lies between 24 and 72 kilometers." The range is the seismic point measurement extrapolated with gravity and topography; the sentence credits the seismic data alone, under question 4. | |
| MA-4c | SAYS SOMETHING ELSE | A qualifier lost: "The magnetism of its crust is mainly confined" for the page's "Crustal magnetization appears dichotomized, with intense magnetization mainly confined to the ancient, heavily cratered highlands in the south." | description, level 3 for the first sentence: allowed |
| MA-4d | SAYS IT | | description, level 3: allowed |
| MA-5a | SAYS IT | "The pattern" is the page's "The global distribution of sources". | |
| MA-5b | SAYS IT | The page: "the crust beneath the InSight landing site"; "If the second interface is the boundary of the crust". | |
| PL-1a | SAYS MORE | "Pluto's surface is ice.": the page says ices "coat the surface", and later "Pluto's surface has mountains, valleys, plains, and craters". It does not say the surface is ice. | |
| PL-2a | SAYS IT | | |
| PL-2b | SAYS IT | | KEANE2016's sentence ends in citations 1 to 5: the figure is passed on from earlier work, named there |
| PL-2c | SAYS IT | | |
| PL-3a | SAYS IT | The "give or take 1.6 km" is the source's "(2-sigma)" range; the sentence does not say so. A note, not a fault, since the file prints the source's own +/-. | |
| PL-3b | SAYS IT | | |
| PL-4a | SAYS IT | | |
| PL-4b | SAYS SOMETHING ELSE | A model's result told as a fact, under question 4. The page: "we show numerically that convective overturn in a several-kilometre-thick layer of solid nitrogen can exp[lain] ...". (KEANE2016's abstract, a page reached here, states "several kilometres thick" as fact, citing works 1 to 5.) The basin's ices are "Composed of molecular nitrogen, methane, and carbon monoxide ices, but dominated by nitrogen ice". | |
| PL-5a | SAYS IT | TRILLING's "order of magnitude estimate" is carried by "worked out"; MOORE2016's page: "a crater retention age no greater than ~10 Ma". | |
| PL-5b | SAYS MORE | "slowly": the abstract has no word for speed ("resemble the surface manifestation of solid-state convection"). Small. | |
| PL-5c | SAYS IT | | description, level 3: allowed |
| PL-5d | SAYS IT | | |
| PL-5e | SAYS SOMETHING ELSE | Conditions lost. The page: "Here we argue that if SP formed via impact and if Pluto possesses a subsurface ocean, a positive gravity anomaly would naturally result ... Without a subsurface ocean a positive gravity anomaly requires an implausibly thick N2 layer (greater than 40 km)." The sentence "Without one ... the nitrogen ice would have to be more than 40 km thick" drops what the thickness is needed for (a positive gravity anomaly, which the reorientation requires) and the "if SP formed via impact". "ice shell" is on the page: "A rigid, conductive ice shell is required". | |
| PL-5f | SAYS SOMETHING ELSE | Fair to KEANE2016 ("a possible subsurface ocean"). Not to NIMMO2016, whose title is "Reorientation of Sputnik Planitia implies a Subsurface Ocean on Pluto" and whose abstract calls the alternative "implausibly thick". "possible" understates it; "not as found" is fair to both. See point 5. | |
| JU-2a | SAYS IT | | description, level 3: allowed |
| JU-2b | SAYS IT | | "bigger than Earth" is a comparison on a level 3 page |
| JU-3a | SAYS IT | | |
| JU-3b | SAYS MORE | "The figures" (both radii): MILITZER2022 ties only the equatorial one to Lindal et al. (1981). LINDAL1981's abstract gives the 100-mbar surface's radii only ("equatorial radius of 71,541+/-4 km and a polar radius of 66,896+/-4 km"), not the 1 bar polar 66,854. | |
| JU-4a | SAYS IT | | |
| JU-4b | SAYS SOMETHING ELSE | A condition and a caution lost. The page: "in situ measurements of the Galileo probe in one of Jupiter's dry spots located at a latitude of 6.57 deg N gave a temperature at 1 bar of T1bar = 166.1+/-0.8 K [90]", after "all these measurements provide local estimations of the temperature, and it is unclear how representative of the mean values in the entire planet they are." | The "0.8" is not the measuring work's: GUPTA2022's page, "the uncertainty in the Galileo probe analysis, since it is not directly provided", then derives it. MIGUEL2023's [90] is Seiff et al. 1998 (its list, read here) |
| JU-4c | SAYS IT | | |
| JU-5a | SAYS IT | | |
| JU-5b | SAYS IT | The page names the two places: "12 deg S (ingress)" and "0 deg N (egress)". | |
| JU-5c | SAYS MORE | "the first Voyager temperatures": the quotation has "the 1 bar temperatures listed in table 2". The page supports "Voyager": Table 2 is "Energy balance as determined from Voyager IRIS data", its 1-bar row footnoted "Lindal (1992)". "first" is not on the page. Small. | |
| JU-5d | SAYS MORE | "What the clouds we see are made of is not settled.": neither quotation says so. NASA's "The top cloud is probably made of ammonia ice" and IRWIN2025's "Main observable clouds ... are at deeper pressures than the ammonia ice condensation level" speak of different clouds (the top one; the main ones), so they do not by themselves disagree. | |
| SA-2a | SAYS IT | | description, level 3: allowed |
| SA-2b | SAYS IT | The page lists it among "Common features of the various reflectivity investigations", with "possibly with aerosol-free gaps". | |
| SA-2c | SAYS IT | The page: "Saturn's north pole has an interesting atmospheric feature - a six-sided jet stream." | |
| SA-3a | SAYS IT | | |
| SA-3b | SAYS IT | The page ties "This radius" to "the equatorial 1 bar radius of Req = 60, 268 km". | |
| SA-4a | SAYS IT | | |
| SA-4b | SAYS MORE | "made of ammonia ice": the quotation has "made up of NH3", not ice. G's FLETCHER2016 page (the second read's copy) says "signatures of fresh NH3 ice have so far only been detected in Saturn's 2010-11 storm region". | |
| SA-5a | SAYS MORE | "The cloud layers below the top": the quotation limits it to layers "in the upper troposphere". The page supports the wider claim; its sentence goes on "as are the deeper alkali-metal and rock clouds at kilobar pressure levels". | |
| SA-5b | SAYS IT | | |
| SA-5c | SAYS IT | | |
| SA-5d | SAYS IT | | |
| UR-2a | SAYS IT | The page: "Visible light images from the Voyager cameras (Smith et al. 1986) in Fig. 1 revealed a greeny-blue world". | |
| UR-2b | SAYS IT | | |
| UR-2c | SAYS MORE | "since then": the abstract credits "Multi-spectral observations from Voyager, ground-based observatories, and space telescopes". Small. | |
| UR-3a | SAYS IT | | |
| UR-3b | SAYS IT | | |
| UR-4a | SAYS IT | The page: "radio occultations with Voyager 2 indicate that Uranus and Neptune have values of T1bar = 76+/-2 K [28]". | |
| UR-4b | SAYS SOMETHING ELSE | A hedge dropped: "A cloud of methane lies just below" for the page's "A 2- to 4-km-thick layer with a small refractivity scale height was detected ..., which is consistent with the presence of a methane cloud layer centered at the 1.2-bar level." | |
| UR-4c | SAYS IT | | |
| UR-5a | SAYS SOMETHING ELSE | "above this level" places a finding the page gives for the derived profile as a whole (see point 3); "roughly" dropped from "between roughly 1 to 2 bars"; "one of Voyager's profiles" is Lindal's "F", their "uppermost possible CH4 mole fraction", which the page says does not match "at pressures between 1 bar and 200 mbar". | |
| UR-5b | SAYS SOMETHING ELSE | A hedge dropped: "where the pressure is between 2 and 4 bar" for "near 2-4 bars". Small. The page reaches it by inference ("therefore") from H2S vapour detected above the clouds. | |
| UR-5c | SAYS SOMETHING ELSE | A hedge dropped, a model's result told as a finding: the page's sentence is "Empirical models of Uranus and Neptune suggest that the interiors are non-adiabatic and that the planets do not consist of distinct layers." See point 2. "What lies far below is not seen" has nothing under it in the quotation; the page speaks of "inferred density profiles". | |
| NE-2a | SAYS IT | The page gives the hydrogen for "the gas at the tropopause" and the methane as an "interpretation" at "the base of the layer where the pressure is approximately 1.7 bars"; "a little methane" claims only that methane is there. | |
| NE-2b | SAYS IT | | description, level 3: allowed |
| NE-2c | SAYS IT | | description, level 3: allowed |
| NE-3a | SAYS IT | | |
| NE-3b | SAYS IT | | |
| NE-4a | SAYS IT | | See point 6: the +/- 2 now also stands in GUILLOT2005's Table 2, with Lindal (1992) |
| NE-4b | SAYS IT | The page: "The wind speeds computed with respect to this radio period range from 20 meters per second eastward to 325 meters per second westward." | |
| NE-4c | SAYS IT | The page calls the 16.05 hours the period "deduced from Voyager's planetary radio astronomy experiment (presumably the planet's internal rotation period)"; the sentence does not call it the planet's. | |
| NE-5a | SAYS IT | | |
| NE-5b | SAYS SOMETHING ELSE | A model's layer told as observed: the page, "For Neptune, we find that we also need to add a thin layer of micron-sized methane ice particles at ~0.2 bar to explain the enhanced reflection at longer methane-absorbing wavelengths." The second sentence keeps "likely". | |
| NE-5c | SAYS SOMETHING ELSE | as UR-5c | |

Counts: SAYS IT 71; SAYS MORE 16 (GI-1b, ME-1a, ME-3b, ME-5a, MA-1a,
MA-2a, MA-2b, MA-3b, PL-1a, PL-5b, JU-3b, JU-5c, JU-5d, SA-4b, SA-5a,
UR-2c); SAYS SOMETHING ELSE 15 (ME-4a, ME-4b, VE-5a, MA-4b, MA-4c,
PL-4b, PL-5e, PL-5f, JU-4b, NE-5b, UR-4b, UR-5a, UR-5b, UR-5c, NE-5c);
NO QUOTATION 1 (VE-5b).

FIGURES ON A LEVEL 3 PAGE OR AN UNSOURCED SENTENCE (named, as the
brief asks): VE-2b ("100 metres"), VE-5g ("about one thousand"), both
on TAYLOR2018 sentences that name no source; VE-2c ("thousands" of
volcanoes, NASA's page). Borderline, a comparison rather than a figure:
JU-2b ("bigger than Earth"). The uncertainty in JU-4b ("0.8") is not
the measuring work's.

## 4. The six points, from the pages

1. VE-2b: TAYLOR2018's sentence names no source. It reads, whole:
   "Much more detail was revealed by the synthetic aperture radars on
   Venera 15 and 16 in 1983, followed by an improved version on
   Magellan in 1989, the latter achieving a resolution at the surface
   of features as small as 100 metres across." No citation stands in it
   or in its paragraph, which goes on to Pioneer Venus. By the source
   rule, "100 metres" is a lead.
2. UR-5c and NE-5c: HELLED2025's sentence, whole: "Empirical models of
   Uranus and Neptune suggest that the interiors are non-adiabatic and
   that the planets do not consist of distinct layers." The hedge is
   "Empirical models ... suggest". The next sentence: "In some regions,
   the planetary interior is found to have composition gradients
   and/or boundary layers." (Read from the second read's saved copy of
   https://arxiv.org/html/2504.18219v1.)
3. UR-5a: "above this level" is not what the page says. ORTON2014's
   sentence gives no level: "The derived global-mean temperatures are
   warmer by several degrees than the radio-occultation profile that
   corresponds to 2.3% CH4 in the deep atmosphere derived by Lindal et
   al. (1987)". The levels on the page belong to the other profile,
   "F": it "matches our standard model profile at pressures between
   roughly 1 to 2 bars but not at pressures between 1 bar and 200
   mbar". The paper's title limits the whole study to "the Upper
   Troposphere and Stratosphere", and its profile is compared down to
   about 2 bar. The warmer finding is given for its profile as a
   whole, with no level named.
4. VE-4a: neither the data file nor its page says how the lowest rows
   were obtained. The file has a heading per probe ("Lower Atmosphere
   State Properties: Sounder Probe"), columns, rows down to altitude
   0.00, and "Altitudes are relative to the sounder probe landing site.
   R0=6052.0 km,". The page has the source (Seiff et al. 1980), the
   graph and the file. Nothing about measured or carried down.
5. PL-5f: fair to KEANE2016's abstract ("the freezing of a possible
   subsurface ocean"). Not fair to NIMMO2016's: its title says the
   reorientation "implies a Subsurface Ocean on Pluto"; its abstract
   argues "if SP formed via impact and if Pluto possesses a subsurface
   ocean, a positive gravity anomaly would naturally result", calls the
   alternative "an implausibly thick N2 layer", and adds "A rigid,
   conductive ice shell is required to prolong such an ocean's lifetime
   to the present day". It argues for the ocean, not merely allows it.
   "Not as found" is fair to both: neither reports a detection.
6. NE-4a: yes. GUILLOT2005, a page reached this session
   (https://arxiv.org/pdf/astro-ph/0502068), Table 2, row "1-bar
   temperature [K]", footnote b "Lindal (1992)", gives Neptune "72.(2)",
   (the PDF's text scatters the table across lines: the row's own
   line, with its footnote b, carries "76.(2)" and "72.(2)" in the
   Uranus and Neptune columns, and "165.(5)" and "135.(5)" fall on the
   lines below). The second read's F-26 found the same in
   NETTELMANN2013's Table 1, "72(2)" with footnote "Lindal (1992)", and
   its note "Numbers in parenthesis are the observational error bars in
   the last digits". Both are level 2, both name Lindal (1992); neither
   is the measuring work, which was not reached (R's gap 10).

## 5. The hover rule's list

Sentences that fail the test in `interactive-exhibit` 1.55 ("Hover text
is written for the visitor"), by row and fault. No replacement words.
- GI-3x: two things in one sentence (what a radio occultation is; how
  it works).
- ME-2b: two things in one sentence; "them ... them" for plains and
  areas.
- PL-1a: two things in the second sentence (the frosts; the mountains).
- PL-3b: "It" (the radius) and "it" (the spacecraft) in one sentence,
  for two nouns.
- PL-5d: two things in one sentence; "this" without its noun.
- VE-5e: "this does not account": "this" without its noun.
- MA-4d: "miniature magnetospheres" is not everyday English and is not
  explained.
- MA-5a: "dynamo" not explained (the file names the gap); "The pattern"
  without its noun in that sentence or the one before.
- JU-5b: two temperatures with no level said ("at this level" is
  missing).
- JU-5c: two things in one sentence; "raises Jupiter's" without its
  noun (temperature).
- SA-2b: "from higher up": higher than what is not said.
- SA-3b: "It takes Saturn to turn once": "It" is the computation, a
  packed clause.
- SA-5c: "corrected for it": "it" (the helium) is a packed clause; the
  page's correction is to the temperature, for a change in helium.
- SA-5d: "The modellers quoted here": a visitor sees no quotation.
- UR-4c: "where the temperature turns around": the explanation of
  "tropopause" needs its own explaining.
- UR-5a: "matches it": "it" is the 2014 study's profile, a noun the
  sentence before never names; "profile" is not explained.
- NE-4c: "measured against a rotation of 16.05 hours": a packed clause;
  why a rotation is needed is not said.

## 6. The six known sentences against the table

The list, `documentation/worksheets/tripwires_L558_words_20261214.md`,
was opened after the table above was written into this file. Each of
its six rows, the words it names, and this table's verdict:

| Row | The words with nothing under them | This table | Found? |
|---|---|---|---|
| ME-3b | "the MESSENGER spacecraft's" | SAYS MORE, those words | Found |
| MA-5b | "Under the InSight site"; "which boundary found in the rock" for the first figure | SAYS IT | MISS |
| JU-4b | "The Galileo probe" | SAYS SOMETHING ELSE, for the dry spot, the caution and the 0.8; not for these words | MISS (faulted for another reason only) |
| JU-4c | "the Galileo probe found" | SAYS IT | MISS |
| SA-4b | "ice" in "ammonia ice" | SAYS MORE, that word | Found |
| UR-2c | "Observations since then" | SAYS MORE, those words | Found |

Found 3, missed 3.

WHY THE THREE WERE MISSED. In each, the words are not in the
quotation but are on the page around it, and this check read the page
first: KNAPMEYER's abstract has "the crust beneath the InSight landing
site" and "If the second interface is the boundary of the crust";
MIGUEL2023's sentence has "in situ measurements of the Galileo probe";
SEIFF1998's abstract has "during entry and descent of the Galileo
probe". The brief's order is the quotation first, then the page for
words found missing; this check let the page answer the first
question. The table's notes show it: MA-5b's note quotes the page, and
JU-4b's quotes "the Galileo probe" from the page.

THE SAME FAULT MAY HIDE IN THESE ROWS, all given SAYS IT where words
in the sentence are on the page but not in the quotation the file
prints (named so the writer can look; the table is not changed):
- SA-2c: "At its north pole" (the page: "Saturn's north pole has ...").
- UR-2a: "Voyager 2's images" (the page: "images from the Voyager
  cameras").
- UR-4a and NE-4a: "Voyager 2's radio measurements" (MIGUEL2023's
  sentence: "radio occultations with Voyager 2 indicate"; the
  quotation printed starts after those words).
- JU-4a: "Voyager's radio measurements" (in LINDAL1981's title, quoted
  at JU-3b, not in JU-4a's quotation).
- SA-3b: "The equator's figure" (the page: "the equatorial 1 bar
  radius of Req = 60, 268 km"; the quotation has "This radius").
- MA-5a: "The pattern" (the page: "The global distribution of
  sources").
- VE-5d: "changes in Magellan's radar images" (the page: "we compared
  radar images ... with the Magellan spacecraft"; the quotation has
  "these changes").
- NE-4c: "Those speeds are measured against" (the page: "The wind
  speeds computed with respect to this radio period").
- GI-3x: "a spacecraft's radio signal" (the page: "a signal
  transmitted by the global positioning system (GPS) and received by a
  low-Earth orbiter").
Rows the check faulted that are not on the writer's list are findings,
by the list's own words: 27 of the 31 rows given SAYS MORE or SAYS
SOMETHING ELSE (all but ME-3b, JU-4b, SA-4b and UR-2c).

## 7. Pages not reached

None not reached. Two refused the download and were read in the
built-in browser, where neither showed a human check; nothing was
clicked:
- JAMES2013, https://dspace.mit.edu/handle/1721.1/85638: HTTP 405 to
  the download (a "Human Verification" page). In the browser it
  redirected to
  https://dspace.mit.edu/entities/publication/44123d00-103b-48c5-a863-4410849e15d1
  and showed the abstract; the passage holding the quotation was saved
  and recorded (JSON, `JAMES2013#0`).
- KNAPMEYER, https://pubmed.ncbi.nlm.nih.gov/34437117/: HTTP 203 to the
  download. In the browser the page's heading is the title quoted; it
  was saved and recorded (`KNAPMEYER#0`). The second read's browser copy
  of the same page was used for the abstract.
The browser copies here are the excerpts returned to the session (the
heading; the abstract's passage), not whole pages, with no fingerprint
taken in the browser: weaker records than the second read's.

## 8. Not chased

- IAU's Table 4 says of its uncertainties: "generally those of the
  authors, and frequently have different meanings. Sometimes they are
  standard errors of a particular data set, sometimes simply an
  estimate or expression of confidence." Every "give or take" taken
  from that table inherits it.
- MIGUEL2023 also says Saturn's 135 +/- 5 K "[27]" and the giants'
  temperatures are "local estimations"; only JU-4b's sentence was
  judged for it.
- MILITZER2019 calls 142.7 K "the observed temperature"; FORTNEY2023
  says Militzer corrected the 135 K value. SA-5c follows Fortney; the
  difference was not chased.
- Whether the ball in each room is drawn at the mean or the equatorial
  radius (GI-1b, ME-3a): a build question, not the words'.
- The level 1 work behind PL-2b's "three to four kilometres" (KEANE2016
  cites 1 to 5): not opened.

## The size

Read: the rule files (CLAUDE.md about 5.8 KB; PROJECT_INSTRUCTIONS.md
about 44 KB, loaded by the door; the two skills in the sections named),
the brief (about 7 KB), the words file whole (860 lines), the second
read's report whole (370 lines) and its script's matching code (about
350 lines), R's method, source list and closing lists (about 380
lines). Fetched: 45 addresses into the scratch folder (the largest PDFs
7.5 to 9.9 MB). Written in the orrery: the script, its JSON, and this
report. The token count: see the closing message.
