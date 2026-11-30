<!-- Doc-Kind: hand | Relay prompt for Gemini: check the two sources read for how well Jupiter's eight moons' positions are known (L-558, the folds after Mars) and search for a newer one for the four inner moons. Copy everything below the line into Gemini. -->
# Relay prompt for Gemini -- how well Jupiter's moons' positions are known (L-558)

Written 2026-11-30 by Anthropic's Claude Opus 5.5, in the design talk
on Jupiter's fold, for Tony to carry to Gemini. Copy everything below
the line. Ask for the highest effort tier Gemini offers: one row is a
DISCOVERY row, which is only as good as how long the checker keeps
looking. Nothing from either repository is needed: every value is
written out here.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

---

Built on palomas_orrery 638401f9b5f910ac937f111b9e4ab149394e3fb7 at
https://github.com/tonylquintanilla/palomas_orrery and
tonyquintanilla.github.io 5f714b25528810bf5e93d93552f5fe5aee0ccfae at
https://github.com/tonylquintanilla/tonyquintanilla.github.io. The rows
below are NOT in either repository yet, so every value you need is
written out here.
Vocabulary: v2 (2026-08-13)

## Who you are working for

Tony Quintanilla, PE, a retired civil and environmental engineer, builds
Paloma's Orrery, a 3D astronomy visualization (a desktop program and the
website palomasorrery.com), through conversation with AI partners. He is
not a professional programmer or astronomer. Every number a visitor
reads must come from a source anyone can open. Please write plainly.

## What is being drawn

Jupiter's eight regular moons, each as a marker on its orbit around
Jupiter's centre, with a box giving its distance from Jupiter: the four
small inner moons, Metis, Adrastea, Amalthea and Thebe (about 128,000 to
222,000 km from Jupiter), and the four large Galilean moons, Io, Europa,
Ganymede and Callisto (about 422,000 to 1,883,000 km). Positions come
from NASA JPL's Horizons service.

How many digits a box prints depends on how well the moon's position is
known: a position known to about 10 km earns digits to the tens of
kilometres; one known to several hundred km earns fewer. So the project
needs, for each moon, an open source stating how well its position is
known today, in kilometres. JPL's Horizons serves no uncertainty for
these moons, and JPL's ephemeris file for them (JUP365) states no
accuracy, so the evidence has to come from papers.

## The rules this job follows

You are not expected to have imported either repository. If you have
imported palomas_orrery, read these two files and name them at the top
of your answer:

- skills/provenance-discipline/SKILL.md -- sections The Access Standard
  and A Computed Position Prints What Its Errors Earn
- skills/provenance-cross-check/references/worksheets.md -- section
  Worksheet Types

If you have not imported it, say so; the rules you need are restated
here:

1. **Open sources only.** A source counts only if its text can be read
   without a paywall: open full text, a free abstract that states the
   claim, an agency page or document, an arXiv preprint, a university
   repository's open copy of a thesis. A source behind a paywall does
   not count, whatever its authority.
2. **Name what you opened.** Give the title and authors as printed in
   the document you actually opened, not a paper it cites.
3. **Quote it.** Every row needs a short verbatim quote from the source
   containing the figure or statement, and a locator (section, table,
   page, or the exact URL). A row without both is recorded as
   UNVERIFIED whatever its verdict says. If you are recalling rather
   than reading, say so and leave the row UNVERIFIED. Silence is better
   than a guess.
4. **Say what the figure measures.** A figure can be a formal
   uncertainty of an ephemeris (and at what sigma), a difference
   between two independent ephemerides, the precision of one set of
   observations, or residuals of a fit. These are different things.
   Name which one each figure is, in the source's own terms, and which
   ephemeris and which years it applies to.
5. **Prefer JPL's own statements and peer-reviewed papers** over
   educational or news pages. Say which kind each source is.

## Before any row: a pre-flight

Open this page and quote one sentence from it, so we know your fetching
works:

```
https://arxiv.org/abs/2405.00562
```

## Your answer's header

Start with one line naming your MODEL and your EFFORT TIER, then the
list of rule files you read (or "not imported").

## The two kinds of row

[CITATION] -- the row names a source. Open it and confirm it states the
figure or statement, at the figure's precision. Then, separately, check
the value against one other open source of your own choosing,
preferably JPL's or a paper.

[DISCOVERY] -- the claim may have no source at all. Do not assume one
exists, and do not reconcile it with any other row. Find whether an
open source states it. UNSOURCED is a valid and useful answer, but a
negative must show its search: list the queries you actually ran and
the places you looked, in a SEARCH LOG under the table. A negative with
no search log is recorded as UNVERIFIED.

## The table

One row per numbered item below, in this exact layout:

| # | Job | Claim | Code value | Your value | Source unit | Source (URL opened, access word) | Value correct? | Citation correct? | Read by | Quote | Locator | Notes |

- **Code value** for these rows: the figure as we read it (nothing is
  in the code yet).
- **Read by**: who opened the source -- your model name.
- **Access word**: one of open full text, abstract, agency page, open
  document, educational page, news page.
- Each verdict cell holds EXACTLY ONE token, and the tokens belong to
  their column:

```
Value correct?     YES  NO  APPROX  UNVERIFIED
Citation correct?  YES  NO  PARTIAL  DERIVED  UNSOURCED  UNVERIFIED
```

  APPROX qualifies a value (right to a stated tolerance; say the
  tolerance in Notes). PARTIAL qualifies a citation (the source supports
  part of the claim). UNSOURCED means the named source does not publish
  the figure at all; NO means it publishes a different one. For a
  DISCOVERY row, "Citation correct?" answers whether the source you
  found states the claim.

- Put every URL as a bare address inside a code block, after the table,
  numbered by row. Links pasted as chips lose their address.
- Please deliver the whole answer as a downloadable Markdown file named
  worksheet_gemini_<effort tier>_L558_jupiter_moons_20261130.md, as
  well as in the chat.

## The rows

### Citation rows (a source is named)

C1. For Io, Europa and Ganymede, two independent ephemerides, JPL's
jup380 and IMCCE's NOE-5-2023, differ on average by 10 to 15 km over
2015 to 2030; for Callisto's position along its orbit (tangential) the
difference is about 40 km on average. Source named: S. Fayolle,
"Natural satellites ephemerides: The Galilean moons' dynamics in the
JUICE-Europa Clipper era", doctoral thesis, TU Delft (2025), doi
10.4233/uuid:667192b7-5555-49df-b2c6-2479942fc5f2, Chapter 3, Section
3.4.2 "Latest Galilean Moons' Ephemerides", printed page 75, and its
Fig. 3.4. We read it through a web tool's quotation of the PDF, not
the PDF itself. Please also say: whether the thesis states these as
the moons' current accuracy or only as the difference between the two
solutions; whether it gives Callisto's difference in the other two
directions; and whether it says anything of jup365, the ephemeris file
named above.
https://repository.tudelft.nl/record/uuid:667192b7-5555-49df-b2c6-2479942fc5f2
https://repository.tudelft.nl/file/File_0f960aed-285e-4d1c-815c-c7a94759b93b

C2. The ephemerides of the four inner moons (Metis, Adrastea, Amalthea,
Thebe) are uncertain by 0.1 to 0.2 arcseconds, or several hundred km at
Jupiter's distance from Earth, against a few tens of km for the
Galilean moons. Source named: the paper at arXiv 1104.0042,
"Observational detection of eclipses of J5 Amalthea by the Galilean
satellites", its introduction (we have read only a search tool's
excerpt of it; we have not read its authors from the paper itself, so
please give them as printed). Please also say: which ephemeris or
ephemerides that figure refers to, and the year; whether it is stated
for all four inner moons or for Amalthea alone; and its journal and
year of publication.
https://arxiv.org/abs/1104.0042

### Discovery row (a newer source wanted)

D1. How well the positions of Metis, Adrastea, Amalthea and Thebe are
known in a CURRENT ephemeris. Find an open source, published after
2010, that states in kilometres (or in arcseconds with a distance to
convert) how well these four moons' positions are known in a recent
ephemeris: JPL's own (for example a paper describing the JUP-series
solutions that include the inner moons, such as those by R. A.
Jacobson) or an independent one (for example IMCCE's, or N. V.
Emelyanov's). Per moon if the source gives it; for the four together if
not. Give the ephemeris name, the years it applies to and what the
figure measures (rule 4). Report every figure you find with its source;
do not average them, and do not convert a figure unless the source
gives what you need to convert it, and then show the arithmetic.

## What not to do

- Do not propose wording for the website.
- Do not work out how many digits a box should print; that is ours.
- Do not combine rows, or reconcile one row's figure with another's.
- Do not fill a cell from memory. If you could not open a source, the
  cell is UNVERIFIED and Notes says what stopped you.
