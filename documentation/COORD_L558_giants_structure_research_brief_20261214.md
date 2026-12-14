<!-- Doc-Kind: hand | Brief for the research on how the four giant planets are layered (L-558, the second pass), written by the coordinating session of Dec 13 and 14 2026 (Claude Fable 5.2): Tony's word, the layers the orrery draws today, what a research session must read and report, the source rule it runs under, and its starter prompt. Research only: one report, no code. -->
# Brief: how the four giants are layered, by the sources (L-558 (the folds after Mars))

Built on orrery 66b82d1fd974dfb9d40e0b8e49e737417abe24bc at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website d51e480e2123e66bb662aeb30c92c666cf33e0c4 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-14, 00:20 Chicago, and read from GitHub.
Every line number below is that of these commits.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: a coordinating session (zero code), Claude Fable 5.2.
Type: RESEARCH (zero code). One report is its whole output.
It follows `documentation/REPORT_L558_surfaces_research_20261213.md`,
whose section "The four giants: what the surface is" is where this
begins; read that section and the four giants' sections first.

TONY'S WORD, Dec 14, 00:01, on that report's finding that every source
names the giants' radius by a pressure level and none calls that level
a cloud layer: "this was an early legacy demarcation based on some
information not ours. We should research the consensus on the
structures of the gas giants. Even earth's atmosphere has a range."

## The job, in one sentence

For Jupiter, Saturn, Uranus and Neptune, say how the sources divide
each planet from its centre to the top of its atmosphere, where each
division lies and over what range, and how each of the orrery's
layers stands against that; change nothing.

## What the orrery draws today (measured Dec 13 and 14)

`shell_configs.py`, `SHELL_CONFIGS`; each layer is a ball at a
fraction of the planet's radius. The Hill sphere, the rings, the belts
and the magnetosphere are not in this research.

| Planet (line) | Layers, in order, with the radius fraction each is drawn at |
|---|---|
| Jupiter (1576) | `core` 0.1; `metallic_hydrogen` 0.8; `molecular_hydrogen` 0.97; `cloud_layer` 1.0; `upper_atmosphere` 1.1 |
| Saturn (1718) | `core` 0.6; `metallic_hydrogen` 0.9; `molecular_hydrogen` 0.99; `cloud_layer` 1.0; `upper_atmosphere` 1.1 |
| Uranus (1795) | `core` 0.2; `mantle` 0.7; `cloud_layer` 1.0; `upper_atmosphere` 1.16 |
| Neptune (1862) | `core` 0.25; `mantle` 0.85; `cloud_layer` 1.0; `upper_atmosphere` 1.01 |

Each layer's words are a string named `<planet>_<layer>_info` in
`<planet>_visualization_shells.py` (Jupiter's core at line 79, its
cloud layer at 289; Saturn's at 41 and 277; Uranus's at 45 and 188;
Neptune's at 46 and 201). Eighteen layers in all: five, five, four
and four.

What is already known, from the first report: the stated radius of
each giant is its equatorial radius "at the 1 bar level"; NASA's pages
say each has no true surface; where the cloud decks sit against 1 bar
was found only in leads (Wikipedia, its cited papers not opened).

## What the report gives

1. THE DIVISIONS THE SOURCES USE, per planet. The regions a current
   review of that planet's interior and atmosphere names, in the
   sources' own terms, from the centre out. For each: what sets it
   apart (a change of state, of composition, a pressure level, a
   temperature turn), and whether the sources call it a sharp boundary,
   a gradual one, or a matter still disputed. Where recent work has
   replaced an older picture, say so and give both, the newer first.
2. WHERE EACH DIVISION LIES, AND ITS RANGE. As the source gives it: a
   pressure, a depth below or height above the 1 bar level, a fraction
   of the radius, or a range between models. Quote it with its place.
   Where sources give a range, the range is the finding (the skill,
   "When the source gives a range"); do not pick a middle. Tony: "Even
   earth's atmosphere has a range."
3. HOW EACH IS KNOWN. For each division, one of three, in the source's
   words where it says: seen or measured directly (an entry probe, an
   occultation, imaging); measured from outside and fitted (gravity,
   magnetic field); or inferred from a model.
   The website's three views are cut the same way (what we see, what
   we measure, what we infer), so this decides where a layer would sit.
4. THE OUTER PART, IN FULL, since the surfaces build needs it first:
   the 1 bar level and what the sources call it; each cloud deck, its
   material and the pressures it spans; the layers of the atmosphere
   above and below (as the sources name them) with the pressure or
   height where each begins and ends; how far above 1 bar the
   atmosphere is still detected. Say plainly what a ball drawn at the
   stated radius is a ball OF, in a source's words.
5. THE ORRERY'S EIGHTEEN LAYERS AGAINST ALL THAT, one row each: its
   key, the fraction it is drawn at, what the sources have at that
   depth, and a finding: matches a division the sources use; matches
   one, at a different place (give the sources' place and range); is a
   division the sources do not make; or could not be judged (say what
   is missing). A finding, with its quotation, and not a decision:
   what is renamed, redrawn or removed is Tony's, later.
6. THE FIGURES OF THE FIRST REPORT THAT REST ON A PAGE NAMING NO
   SOURCE, for these four planets: the temperatures at 1 bar (165, 134,
   76 and 72 K), Saturn's and Neptune's compositions by volume, and the
   two held winds (Saturn's and Neptune's). For each, the work the
   figure comes from, opened, with its own uncertainty; or "not found".

## The rules the research runs under

- Read `skills/provenance-discipline/SKILL.md` whole; it governs, and
  this brief does not loosen it. In particular The Access Standard as
  written: a paper is read in an open copy or not cited; "An agency
  summary that names no source is a lead, not a source" for a FIGURE;
  and a paper that cannot be opened is re-homed to an accessible
  authority that carries the same result and names it.
- FOR A DESCRIPTION WITH NO FIGURE IN IT (that a planet has no true
  surface; that a cloud deck is ammonia ice), an agency's own page may
  be given as the source; mark each such claim "(agency page, names no
  source)", as the first report did, so the rule can be settled once.
  Whether that stands is before Tony.
- AN ENCYCLOPEDIA IS A LEAD ONLY. Wikipedia tells you which paper to
  open; it is never the source of a claim or a figure here.
- A SOURCE IS A PAGE FETCHED THIS SESSION. Nothing from memory: not a
  figure, not a citation, not a page number. A quotation is copied
  from the fetched page, short, with its place.
- PREFER A RECENT OPEN REVIEW of each planet's interior and one of its
  atmosphere, found by search this session, and the mission papers it
  rests on where a division's place is quoted. Say for each source the
  year, since the picture of these interiors has moved.
- PAPERS TONY SUPPLIES are in `documentation/papers/` (gitignored); a
  session in his folder reads them there. Papers not reached are
  listed with their addresses, for him to try.
- THE BOUND. These four planets' layers from the centre to the top of
  the atmosphere. Not the magnetospheres, the rings, the belts, the
  moons or the Hill spheres. Something wrong seen outside it is one
  line in the report's last section, and not chased.
- WHERE TWO GOOD SOURCES DISAGREE, report both and stop.
- A REPORT NAMES ITS ITEMS: every count is followed by the names it
  counts.

## What this session writes, and does not

- WRITES ONE FILE:
  `documentation/REPORT_L558_giants_structure_<date>.md` in the orrery:
  the anchor lines, Tony's two folders, the rule files read, the
  sources once with their addresses, the four planets' sections, the
  table of eighteen layers, the sources not reached, the not-chased
  list, and its size.
- IF THE CONTEXT RUNS SHORT, finish Jupiter and Saturn whole, write
  the report for those two, say so at its top, and stop. Uranus and
  Neptune are then a second session's, on this same brief. Two whole
  planets are worth more than four thin ones.
- WRITES NOTHING ELSE. No code, no row, no words, no ledger note, no
  edit to Where We Are. The coordinating session records from the
  report.

## Starter prompt (a research session in Claude Code, Opus)

    This is a research session in the orrery repository,
    palomas_orrery_for_github. It writes one report and no code.

    Start from documentation/WHERE_WE_ARE.md. Then read
    documentation/COORD_L558_giants_structure_research_brief_20261214.md
    whole, the report it names where it says to, and the skill it
    names.

    First the session-start gates: both HEADs, git status in the
    orrery folder, and the skills you read with each one's version
    line. An edit waiting in my run record copy does not stop you.

    Then do the brief's job. Fetch every source this session; quote
    nothing from memory. Change no file but the report.

    Tell me in a sentence what you are doing as you go. Close with
    the table of eighteen layers, the sources you could not reach
    with their addresses, and the context size the app shows.

Session written December 2026 with Anthropic's Claude Fable 5.2.
