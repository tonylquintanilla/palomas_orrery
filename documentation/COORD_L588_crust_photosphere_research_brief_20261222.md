<!-- Doc-Kind: hand | Research brief for Earth's crust and the Sun's photosphere in three parts, what we see, what we measure, what we infer (L-588): what is in hand, what each question lacks, the leads, the rules, and the starter prompt. Research only: one report, no code, no visitor's words. -->
# Brief: research for Earth's crust and the Sun's photosphere (L-588)

Built on orrery c0ebd7a622bb0bf5c05fb11f308de269a23e1ee8 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 7a5247d3b04e3251c6c4e56cd08ea19afd2de91b at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 22, 2026, 20:27 Chicago.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Opus 5.6, no code).
Type: RESEARCH (zero code). One report is its whole output.

## The job, in one sentence

For two surfaces, find what the sources say in answer to the five
questions the planets' boxes answer; write no visitor's words and change
nothing.

## Why

On Mars, World, Measured and Everything change the box from what we see
to what we measure to what we infer. On Earth and the Sun the same
buttons only make the box grow. Tony, Dec 18: "That's basic, so
otherwise the visitor gets thrown off."

## The rulings this runs under

- THREE PARTS. Dec 17: "what we can see vs what we can measure should
  center on visual whether by telescope or eye. Measured are other
  sensors than visual, infrared, temperature, etc." A camera counts as
  seeing. What we infer is worked out from the two.
- WRITTEN FROM SOURCES, not by asking which old sentence survives (Dec
  14, 19:38, on the planets' words). "Disagreement is not bad and is
  where the research is going." (20:02)
- TECHNICAL WORDS STAY (Dec 15).
- TWO BOXES ONLY: Earth's crust and the Sun's photosphere, not the
  shells above or below them.
- No outside model was asked for the planets' slice. Whether that holds
  here is not ruled. This session asks none and says so.

## The five questions

WHAT WE SEE
1. What is this: solid ground, or a level in a gas?
2. What does it look like?

WHAT WE MEASURE
3. How big is it, and how was that measured?
4. One or two measured facts, each with its uncertainty or its range.

WHAT WE INFER
5. What is worked out but not seen, and what is not known or disputed?

THE LIMIT. At most three candidate facts to a question, the strongest
first, then stop. Each question gets one or two sentences in the end.

## In hand, and what is wrong with it

Read in `data/objects_config.json` (website) and `constants_new.py`,
`earth_visualization_shells.py`, `solar_visualization_shells.py`
(orrery). By provenance-discipline, "Which source, in order of
priority", an outreach page is a source for a description and only a
LEAD for a figure. Four served figures rest on one.

EARTH'S CRUST

| Figure served | Its source today | For this research |
|---|---|---|
| mean radius 6371.0 km | NASA's fact sheet | settled by Tony, Sep 28 and Dec 19 ("already settled"); not reopened. Question 3 lacks only HOW it was measured |
| about 5 km under the oceans | NASA, Facts About Earth, outreach | a LEAD: find the measuring work |
| about 30 km under land | the same page | a LEAD: the same |
| coldest 184.0 K, hottest 329.8 K | the WMO's table of records | stands |

The orrery's own hover says other things with no such source: 5 to 10 km
and 30 to 50 km thick, and -80 to 60 degrees C, which leaves out the
WMO's coldest. So the two halves disagree today, and the new words
replace both.

THE SUN'S PHOTOSPHERE

| Figure served | Its source today | For this research |
|---|---|---|
| radius 695,700 km | IAU 2015 Resolution B3 | stands; it is a DEFINED value, so question 3 says so and names the measurement behind it |
| about 100 km thick | NASA Marshall, outreach | a LEAD: find the measuring or modelling work |
| about 5,700 K | the same site | a LEAD: see the gap below |

The orrery's hover also prints about 5,500 K, a peak wavelength of
527.32 nm and "yellowish-white", none with a source of its own. Each is
found in a source or left out.

## The gaps

EARTH, 1. What the crust is, and what its lower edge is (the Moho), in a
survey's or a paper's words.
EARTH, 2. What it looks like from space and from the ground: land,
ocean, ice. By eye and camera only. The share under water, from the work
that measured it.
EARTH, 3. How Earth's size is measured. One plain account, from a body
that does it.
EARTH, 4. The thickness under land and under the oceans, each with its
range and how it was found (seismic waves).
EARTH, 5. Nobody has drilled through the crust, if a source says so: how
deep the deepest hole goes. How old the oldest crust is, on land and
under the sea. When plate tectonics began, which is disputed: two views,
with their years.

THE SUN, 1. That it is not a solid surface, and what makes it look like
one (the depth where the gas turns opaque).
THE SUN, 2. Its color, to the eye and from space. Granulation; sunspots;
the darker edge. Tony's cut makes these seeing, since they are visible
light. Any sentence on LOOKING at the Sun must not invite a visitor to.
THE SUN, 3. How its radius is measured, and how good the figure is.
THE SUN, 4. Its temperature: an effective temperature is worked out from
the light and is not a thermometer's. Say which kind each source's
figure is. How much light reaches Earth, from the instruments.
THE SUN, 5. The convection beneath, inferred and not seen: how it is
known (waves on the surface). What is not settled: one question, both
sides, with years.

## Leads, found by a web search on Dec 22 and NOT READ

Each is an excerpt from a search. None is a source until its page is
opened.
- CRUST1.0, a global model of the crust's thickness, Laske and others:
  https://igppweb.ucsd.edu/~gabi/crust1.html ; its abstract:
  https://ui.adsabs.harvard.edu/abs/2013EGUGA..15.2658L
- CRUST 5.1, Mooney, Laske and Masters (1998), an open copy:
  https://data-ww3.ifremer.fr/BIB/Mooney_etal_JGR1998.pdf
- The onset of plate tectonics, Hawkesworth, Cawood and Dhuime (2020),
  open: https://pmc.ncbi.nlm.nih.gov/articles/PMC7116083 ; a second
  review that calls it an open debate:
  https://ora.ox.ac.uk/objects/uuid:40557a31-d11d-47e0-a80f-513bd840aebf
- IAU 2015 Resolution B3, https://arxiv.org/pdf/1510.07674 : the excerpt
  gives a defined solar effective temperature, 5772 K, and a best
  estimate, 5772.0 +/- 0.8 K. The page serves about 5,700 K. The paper
  that explains it: https://arxiv.org/pdf/1605.09788
- Granules, their size and lifetime, in a review of the Sun as a star:
  https://arxiv.org/pdf/2104.06072 . Look for the measuring work behind
  it.
- Supergranulation, whose cause the excerpt calls a challenge ever since
  its discovery: Rincon and Rieutord (2018), Living Reviews in Solar
  Physics 15:6, open access.

## The rules

- Read `skills/provenance-discipline/SKILL.md` whole (2.46); it governs.
  Mark each quotation with its source's level.
- THE PAGE'S OWN TEXT. Every quotation is copied from what the server
  sends, a PDF's text or what the browser shows, never from a tool's
  summary. `documentation/worksheets/check_L558_quotations_20261214.py`
  shows how; reuse it, do not edit it.
- NOTHING FROM MEMORY: no figure, date, name, citation or page number.
- A HUMAN CHECK IS NOT COMPLETED. The page is listed with its address,
  for Tony. Papers he saves are in `papers/` at the orrery's root, not
  `documentation/papers/`. Its list of
  files read Dec 22: by their names, none is on these two subjects.
- THE BOUND: two surfaces, five questions. Anything else seen is one line
  in the last section.
- A figure comes with its uncertainty or range, or with "none stated".

## What it writes

ONE FILE, `documentation/REPORT_L588_crust_photosphere_research_<date>.md`:
the anchor lines and Tony's two folders; the rule files read, with their
versions; the sources once, with addresses; two sections of five
questions, each candidate fact with its quotation, its place, its level
and its year; served figures whose source should change, by name; the
gaps that stayed open; the pages not reached; what was seen and not
chased; the size.

NOTHING ELSE: no visitor's words, no code, no stored row, no ledger
note, no edit to Where We Are.

It may run beside the four small pieces' build: it adds one new file and
edits none. Tony commits it when that build's commits are in.

## What comes after, so the report serves it

The words, written from the report by a coordinating session; a scripted
second read of the quotations, and each sentence held to its quotation by
a session that did not write it; Tony's approval, box by box; then the
two builds. For the website's build, read and not for this session: a
view's setting in Earth's and the Sun's rooms applies to every shell's
box, not to the surface's alone, and those other shells have no three
parts.

## The one starter prompt

```
This is a research session in the orrery repository,
palomas_orrery_for_github, for Earth's crust and the Sun's photosphere
(L-588). It writes one report and no code. Start from
documentation/WHERE_WE_ARE.md, then read
documentation/COORD_L588_crust_photosphere_research_brief_20261222.md
whole, L-588 in the ledger, and the skill the brief names. For the form,
read the Mercury section of
documentation/WORDS_L558_surfaces_rewrite_20261214.md. First the
session-start gates: both HEADs, git status in the orrery folder, that
HEAD holds this brief, and each skill you read with its version line.
Another session may be building in this folder: write only your one new
file, and tell me if git status shows its edits; they do not stop you.
Take every quotation from the page's own text, never from a tool's
summary. Complete no human check. Ask me before installing anything.
Tell me in a sentence what you are doing as you go. Close with the
served figures whose source should change, the gaps that stayed open by
name, the pages you could not reach with their addresses, and the
context size the app shows.
```

Brief written December 2026 with Anthropic's Claude Opus 5.6.
