<!-- Doc-Kind: hand | Report of a short search, L-558 (the folds after Mars): Pluto's two joins and one line on Tharsis, each looked for in a page's own words and matched by script. A search only: no visitor's words. Communication; written once. -->
# Report: Pluto's two joins and one line on Tharsis (L-558 (the folds after Mars))

Built on orrery 7a94c8eedfc8392a73dfe50ce86aeda09c8676dd at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website d0831740fc7733a2d6ec036e80518d7aedd6fb8e at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-15, 21:49 Chicago; the orrery working
copy equal to it, with one line changed in Tony's own run record copy
(WHERE_WE_ARE_12-15-26_1135_run_record.md). That commit holds the brief
(documentation/COORD_L558_pluto_joins_search_brief_20261215.md) and the
words file.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: a research session in Claude Code, Claude Opus 5.5.
Skill read: provenance-discipline, version 2.45 (2026-12-14), its
"Which source, in order of priority".
Script: documentation/worksheets/check_L558_pluto_joins_20261215.py
(a copy of check_L558_words_recheck_20261215.py; it imports the second
read's matching, check_L558_quotations_20261214.py, rules 1 to 15,
unchanged). Its output: check_L558_pluto_joins_20261215.json beside it.
Fetched pages: the session's scratch folder
(C:\Users\tonyq\AppData\Local\Temp\claude\s\372267712667\scratchpad\L558p_pages),
outside both repositories.

No visitor's words are written or proposed here.

Second round, 2026-12-16 UTC: J2 is FOUND, at level 2 (section 7).
Sections 1 to 6 are the first round's record, left as written.

## 1. In one paragraph

Three of the four were found, and one was not. J1 (the plain in the
heart is Sputnik Planitia) is FOUND at level 3, on an MIT News page of
November 16, 2016, the fifth new page opened. It puts Pluto's
heart-shaped region and its left "ventricle," named Sputnik Planitia,
in two sentences that follow one another. It uses the name Planitia,
so J1 does not wait on J2. J2 ("Sputnik Planum" is the same place
under its earlier name) is NOT FOUND. Of the seven named pages read
for it, and six new ones, none says that the two names are one
feature or that one replaced the other. KEANE2016's page uses both
names, Planitia in its title and Planum in the titles of its
supplementary videos, but never says they are one place. J2b ("SP" in
MOORE2016) is FOUND at level 1: the paper's own text says "Sputnik
Planum (SP)". J3 (Tharsis is volcanic) is FOUND at level 3, on JPL's
image page for PIA00408, the first new page opened. It speaks of "the
Tharsis bulge", not "the Tharsis province" that SMITH1999_REC names. One
page was not reached at all: the IAU's press release iau1704, at both
of its addresses. Three pages refused a plain download and were read
in the built-in browser with no check (section 5). The script matched
all 13 of its strings: the three in section 2 and ten in section 4.

## 2. The statements found

| Statement | Source, and what it is | Address | Level, and why | The page's words, exactly | Script |
|---|---|---|---|---|---|
| J1 | MIT_NEWS2016: "Pluto's icy, slushy heart", MIT News Office (Jennifer Chu), November 16, 2016, a university news story on the New Horizons team's Nature paper | https://news.mit.edu/2016/new-horizons-water-ice-ocean-pluto-1116 | 3: a university page; it says the result is in "a paper published today in the journal Nature" but gives no citation | During its flyby of Pluto, New Horizons collected measurements of surface features, including the dimensions of Pluto's bright, heart-shaped region. In particular, the spacecraft focused on a circular region in its left "ventricle," named Sputnik Planitia, which is thought to be a giant impact basin. | FOUND |
| J2b | MOORE2016: "The Geology of Pluto and Charon Through the Eyes of New Horizons", Jeffrey M. Moore, William B. McKinnon, John R. Spencer and others (title and first authors as printed on the PDF's first page); arXiv's copy of the paper | https://arxiv.org/pdf/1604.05702 | 1: the work itself, opened | the ~1000 km wide uncratered plain, Sputnik Planum (SP), centered on the EH | FOUND |
| J3 | JPL_PIA00408: "Tharsis", JPL image page, June 8, 1998, credit NASA/JPL/USGS; read in the built-in browser (the download was refused, HTTP 403) | https://www.jpl.nasa.gov/images/pia00408-tharsis/ | 3: an agency page that names no source, here for a description with no figure in it | The Tharsis bulge encompasses the most intensely and most recently active volcanic region of the planet. | FOUND |

Notes for the coordinating session, not words for a visitor:
- J1: MIT News calls the place a "circular region" and "a giant impact
  basin", not a plain. KEANE2016's abstract supplies the plain for the
  same name: "The interior of Sputnik Planitia is characterized by a
  smooth, craterless plain three to four kilometres beneath the
  surrounding rugged uplands" (matched, section 4).
- J2b: in MOORE2016, "EH" is defined a few words earlier on the same
  page as "the encounter hemisphere (EH)". PL-4a's "along the west
  margin of SP" stands on that page too (two passages found by the
  context command, at characters 6663 and 53085).
- J3: the page's name for the place is "the Tharsis bulge" (also "the
  Tharsis region" and "the Tharsis area"). MA-2b's source,
  SMITH1999_REC, says "the Tharsis province". The same JPL page also
  says "a huge ridge covered by the 3 large aligned Tharsis Montes
  shield volcanoes".

## 3. The script can fail: two strings, one word changed in each

| Statement | Word changed | Outcome as given | Outcome changed |
|---|---|---|---|
| J3 | "volcanic" to "tectonic" | FOUND | FOUND, DIFFERENT: replace, report "tectonic" / page "volcanic" |
| J1 | "its left" to "its right" | FOUND | FOUND, DIFFERENT: replace, report "right" / page "left" |

Both changes were caught: the script does not report a changed string
as FOUND, and it names the word that differs.

## 4. Every page opened and not used for a found statement

What each page does say. Where a page's words are quoted here, they are
matched by the same script (rows marked J1-said, J2-said, J3-said in its
list; outcomes in the JSON).

The eight pages the brief names:
- FROZEN_PLAINS, https://www.nasa.gov/news-release/nasas-new-horizons-discovers-frozen-plains-in-the-heart-of-plutos-heart/
  (NASA release 15-154, July 17, 2015): it joins the heart and its plain
  to the name Sputnik Planum, not Planitia: "In the center left of
  Pluto's vast heart-shaped feature - informally named "Tombaugh Regio"
  - lies a vast, craterless plain", then two sentences later "This frozen region is north of
  Pluto's icy mountains and has been informally named Sputnik Planum
  (Sputnik Plain), after Earth's first artificial satellite." The word
  Planitia is not on the page.
- KEANE2016, https://doi.org/10.1038/nature20120 (Nature's page): the
  title "Reorientation and faulting of Pluto due to volatile loading
  within Sputnik Planitia"; its supplementary videos are titled
  "Reorientation and faulting of Pluto due to the progressive loading of
  Sputnik Planum". Both names, one page, but no words say they are one
  feature or that one replaced the other. The heart appears only in the
  title of an audio link.
- GAZ_SPUTNIK, https://planetarynames.wr.usgs.gov/Feature/15669 (the
  USGS Gazetteer, for the IAU): Sputnik Planitia, approval status
  "Adopted by IAU", approval date Aug 08, 2017, origin Sputnik 1. No
  earlier name, and no heart.
- MOORE2016's abstract page, https://arxiv.org/abs/1604.05702: no "SP"
  and no Planitia. (The PDF, its first address, is used for J2b.)
- MCKINNON, https://pubmed.ncbi.nlm.nih.gov/27251279/ (PubMed): the
  download answered HTTP 203; read in the built-in browser with no
  check. Its abstract says "The vast, deep, volatile-ice-filled basin
  informally named Sputnik Planum"; the word Planitia is on the page only in
  the title of another paper (Keane's) listed beside it. Not saved, so
  not matched by script.
- TRILLING, https://pmc.ncbi.nlm.nih.gov/articles/PMC4720356/ (PMC):
  "the region informally known as Sputnik Planum (SP)"; no Planitia, no
  heart.
- NIMMO2016, https://arxiv.org/abs/1903.05574 (arXiv's page for the
  paper "Reorientation of Sputnik Planitia implies a Subsurface Ocean on
  Pluto", F. Nimmo and 62 others, submitted there 13 Mar 2019): "The
  deep nitrogen-covered Sputnik Planitia (SP; informal name) basin on
  Pluto". No Planum and no heart.
- SMITH1999_REC, https://authors.library.caltech.edu/52119 (Caltech's
  record of the paper): "Dominant features include the low northern
  hemisphere, the Tharsis province, and the Hellas impact basin." and
  "The topography of Tharsis consists of two broad rises." No word
  "volcanic" or "volcano" on the page.

New pages (the brief's step 2). For J1 and J2 together, six opened:
1. The IAU press release iau1704 at the IAU archive: not reached
   (section 5).
2. The same release at www.iau.org: not reached (section 5).
3. NASA_NAMES2017, https://www.nasa.gov/solar-system/pluto-features-given-first-official-names
   (NASA, September 7, 2017): "Sputnik Planitia is a large plain named
   for Sputnik 1, the first space satellite, launched by the Soviet
   Union in 1957." and "The New Horizons science team had been using
   these and other place names informally". The heart is named
   Tombaugh Regio in the opening sentence; nothing puts the plain in
   the heart, and the word Planum is not on the page.
4. JPL_PIA21944, https://www.jpl.nasa.gov/images/pia21944-first-official-pluto-feature-names/
   (JPL, Sept. 6, 2017; read in the built-in browser): the same list of
   fourteen names as NASA's page; it says the IAU approved them "in
   August 2017". No Planum, and no heart. Not saved, so not matched.
5. MIT_NEWS2016: used for J1 (section 2). It does not say Planum.
6. NASA_HEART, https://www.nasa.gov/image-article/plutos-heart/ (NASA
   image article, Sep 17, 2015): "Sputnik Planum is the informal name
   of the smooth, light-bulb shaped region on the left of this
   composite of several New Horizons images of Pluto." No Planitia.

For J3, one new page opened: JPL_PIA00408, used (section 2).

## 5. Pages not reached

- https://iauarchive.eso.org/news/pressreleases/detail/iau1704/ : HTTP
  502 (Bad Gateway), both by download and in the built-in browser.
- https://www.iau.org/news/pressreleases/detail/iau1704/ : HTTP 404 in
  the built-in browser.
- By download only, then read in the built-in browser with no check:
  https://pubmed.ncbi.nlm.nih.gov/27251279/ (HTTP 203) and
  https://www.jpl.nasa.gov/images/pia00408-tharsis/ (HTTP 403), and
  https://www.jpl.nasa.gov/images/pia21944-first-official-pluto-feature-names/
  (HTTP 403, a download tried after the page had been read in the
  browser).

No page stopped at a human check or a bot check.

## 6. Not chased

- J2's leads beyond the brief's six pages. A web search's summary (not a
  page opened) says a Space.com story of November 2016, "Why Half of
  Pluto's 'Heart' Has a New Name" (https://www.space.com/34533-pluto-heart-gets-new-name.html),
  tells of the change from Planum to Planitia. A news site is not one of
  the four levels, but it may name who made the change. Wikipedia's
  "Sputnik Planitia" (level 4, a lead) and an Astronomy Now tag page
  are said by the same summaries to write "formerly Sputnik Planum".
  Level 1 leads seen in results and not opened: White and others,
  "Geological mapping of Sputnik Planitia on Pluto" (Icarus, 2017),
  https://ui.adsabs.harvard.edu/abs/2017Icar..287..261W/abstract, and
  Hamilton and others (Nature, 2016),
  https://www.nature.com/articles/nature20586.pdf.
- The IAU's own record of the 2017 names, at an address that answers;
  the two tried did not.
- What "planitia" and "planum" mean as descriptor terms (the Gazetteer's
  Descriptor Terms page): it would say what each word means, not that
  the two names are one place.

## 7. Second round: J2 only (2026-12-16 UTC; Chicago, the night of December 15)

By Tony's prompt of that night: J2 only, the leads section 6 lists
(White and others 2017, Hamilton and others 2016, the IAU's own record
of the 2017 names at an address that answers), at most six more pages,
stopping at the first page at level 1 to 3 whose own words say the two
names are one place. The same script, the same rules, one more planted
change. Built on orrery 8861aa25ac26694974e56b58c2f8b802b9d4a636 (the
commit holding this report's first round), the working copy equal to
it but for the same one line in Tony's run record copy; GitHub's orrery
was one commit ahead, 18e46269a0929bb4f5771ef88e9fb3275dbc5788, the
nightly run of 2026-12-16 UTC, which changes only
data/nightly_run_record.json. Website at GitHub:
f909903562dc9a08952ab463f797a8f992f0d938. Read live 2026-12-16, 05:41
UTC.

### 7.1 J2 found

| Statement | Source, and what it is | Address | Level, and why | The page's words, exactly | Script |
|---|---|---|---|---|---|
| J2 | BERTRAND2016: Nature's page for "Observed glacier and volatile distribution on Pluto from atmosphere-topography processes", Tanguy Bertrand and Francois Forget, Nature volume 540, pages 86-89 (2016), published 19 September 2016; the words stand under the page's heading "Editorial Summary" | https://www.nature.com/articles/nature19337 | 2: the journal's own summary of the paper, on the paper's page, which names the paper and its authors. Not 1: the paper's own text is behind the paywall and was not opened | This points to atmospheric-topographic processes as the origin of the prominent equatorial N2 glacier known as Sputnik Planitia (formerly Sputnik Planum). | FOUND |

The same page's "Change history", dated 30 November 2016, says it
again in the publisher's words: "Sputnik Planum" was replaced with
"Sputnik Planitia" throughout, and ref. 13 was updated. (Matched,
J2-said.)

Notes for the coordinating session, not words for a visitor:
- The page joins the two names to "the prominent equatorial N2
  glacier", not to the heart or to a plain. The summary goes on: "This
  is one of four papers on the geology of Sputnik Planitia in this
  issue of Nature."
- "Formerly" says the earlier name; the page does not say who changed
  it or why.

### 7.2 The planted change

| Statement | Word changed | Outcome as given | Outcome changed |
|---|---|---|---|
| J2 | "formerly" to "also" | FOUND | FOUND, DIFFERENT: replace, report "(also" / page "(formerly" |

The first round's two plants, run again, are still caught.

### 7.3 The six pages, in the order opened

1. WHITE2017 at ADS, https://ui.adsabs.harvard.edu/abs/2017Icar..287..261W/abstract :
   the download answered HTTP 405; in the built-in browser the address
   moved to scixplorer.org and stopped at a page headed "Let's confirm
   you are human". NOT REACHED, for Tony. Nothing was clicked.
2. WHITE2017, the paper itself (Icarus 287, 2017, pages 261-286), at
   https://www.boulder.swri.edu/~layoung/eprint/White+2017_Icarus_287_261.pdf :
   the script's download was refused by Python's certificate check on
   the host it redirects to (www2.boulder.swri.edu); the same address
   was then downloaded by curl, whose certificate check passed, and
   recorded in the manifest with that route (SHA-256 39d55ea8...).
   Level 1, read whole. It does not join the names. Its abstract says
   "The geology and stratigraphy of the feature on Pluto informally
   named Sputnik Planitia is documented through geologic mapping at
   1:2,000,000 scale." and its introduction "Note that all feature
   names used in this paper are presently informal." The word Planum
   is on it only in the titles of two cited abstracts.
3. HAMILTON2016, https://www.nature.com/articles/nature20586.pdf : the
   address redirected to the article's page, behind the paywall: the
   abstract, references and figure legends. A legend says "Sputnik
   Planitia, the informally named western lobe of the white
   heart-shaped feature, is approximately 1,000 km across". Planum is
   on it only in a cited title, "Formation of the Sputnik Planum basin
   and the thickness of Pluto's subsurface ocean". No join.
4. IAU1704_B, https://www.iau.org/news/pressreleases/detail/iau1704 :
   HTTP 404. Not reached.
5. IAU1704_C, the IAU's release at its current address,
   https://www.iau.org/Iau/News/PR2017/pluto-features-first-official-names.aspx
   (published 7 September 2017): reached. "Sputnik Planitia is a large
   plain named after Sputnik 1, the first space satellite, launched by
   the Soviet Union in 1957." and "Other names had been used informally
   by the New Horizons science team". The word Planum is not on the
   page.
6. BERTRAND2016: found (7.1). The search stopped here.

The Space.com story was not opened: a lead to a source, not a source,
and the six pages were spent on sources. The page found came from a
web search for the two names together, not from section 6's list.

Two notes for J1, which was already found, and not words for a
visitor: White's paper (level 1) says "The high albedo plains of
Sputnik Planitia, which have an area of 870,000 km2 and form the
western lobe of the heart-shaped region dubbed Tombaugh Regio", and
Hamilton's legend (above) says the same in fewer words. Both matched,
J1-said.

### 7.4 The check

The run compared 22 strings, the first round's 13 and this round's 9,
and all 22 came back FOUND. The three plants, two from the first
round and this round's one, were all caught. The outcome of each, the
plants and the pages record are in the JSON,
check_L558_pluto_joins_20261215.json, rewritten by this round's run.

Session written December 2026 with Anthropic's Claude Opus 5.5.
