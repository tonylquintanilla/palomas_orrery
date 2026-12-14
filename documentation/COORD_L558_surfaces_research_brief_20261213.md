<!-- Doc-Kind: hand | Brief for the research on the eight planets' surfaces (L-558, the second pass's first build), written by the coordinating session of Dec 13 2026, night (Claude Fable 5.2): what each surface's words and figures are in the orrery today, what a research session must read and report for each, and its starter prompt. Research only: one report, no code. -->
# Brief: the sources for eight planets' surfaces (L-558 (the folds after Mars))

Built on orrery 6e1dee5b3a938576f3cd202602445da2ddb26516 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 21c4e85896d948e80375625b9ec84cbff92658fe at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-13, 21:00 Chicago, and read from GitHub.
Tony's copies of Where We Are and the close handoff were read from his
folder and equal GitHub's, byte for byte. Every line number below is
that of these commits.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: a coordinating session (zero code), Claude Fable 5.2.
Type: RESEARCH (zero code). One report is its whole output.

TONY'S WORD, Dec 13, 21:53, to the coordinating session's order of work:
"Yes, but Opus can conduct the research work while you do the schemas."
So two things run side by side: this research, and the coordinating
session's brief for the build (how a surface is served, drawn and
framed). The build does not wait for the research: a surface can be
served with its name and its radius alone, and its words join when this
report is in.

## The job, in one sentence

For each of eight surfaces, say which of the orrery's words and figures
a source read this session supports, which it does not, and what the
source says instead; change nothing.

## Why

Tony's "B" of Dec 12 (L-558's note of that date): the second pass starts
with every planet's surface, served at once in one small build. The
website serves no planet's surface today but Earth's. Earth's is the
model of the finished thing: every figure in its box has a row in
`constants_new.py` with a source, and its words are served from the
orrery's side (website `data/objects_config.json`, object `earth`,
`features.earth_interior.crust`: `description`, `about` with its slots,
`oceanic`, `continental`, `coldest`, `hottest`, each with `value`,
`unit`, `source` and `orrery_constant`, and `info_url`). The eight
below are not there yet. Their words were written before the project's
provenance rules, and most carry no source.

## The eight, as measured Dec 13

The shell is the one each planet draws at radius fraction 1.0 in
`shell_configs.py` (`SHELL_CONFIGS`). Earth is not in the list: it is
served.

| Planet | Shell (key, line) | Words | Figures seen in the words | Source comment at the words |
|---|---|---|---|---|
| Mercury | `crust`, 262 | inline, 255 characters | 26 km "(Sori 2018)" | none |
| Venus | `crust`, 1055 | inline, 534 characters | "10 to 30 kilometers" | none |
| Mars | `crust`, 1270 | inline, 812 characters | "70 kilometers (43 miles)" | none |
| Jupiter | `cloud_layer`, 1641 | inline, 523 characters | 120 K, 200 K | none |
| Saturn | `cloud_layer`, 1753 | `saturn_cloud_layer_info`, `saturn_visualization_shells.py` 277 | 75%, 25%, 1,800 km/h | "NASA Saturn Fact Sheet; Cassini Mission Results" ... "all confirmed" |
| Uranus | `cloud_layer`, 1820 | `uranus_cloud_layer_info`, `uranus_visualization_shells.py` 188 | 100 bar, 50 km, 0.1 bar, 320 K, 53 K | "Lindal et al. (1987) JGR; Sromovsky et al. (2011)" |
| Neptune | `cloud_layer`, 1887 | `neptune_cloud_layer_info`, `neptune_visualization_shells.py` 201 | 80%, 19%, 1.5%, 2,100 km/h | "NASA Neptune Fact Sheet; Chavez et al. (2023, Icarus)" ... "confirmed" |
| Pluto | `crust`, 693 | inline, more than 1,400 characters | none with a unit in the first 1,400 | none |

The figures column is what a quick pattern found, not a full list; the
research makes the full list. A source comment that says "confirmed"
is a claim, not a read: none of the three carries a `# Read:` line.

The radius each is drawn at, `constants_new.py`:

| Constant, line | Value | Its `# Source:` line says | Cross-checked or Read lines |
|---|---|---|---|
| `MERCURY_RADIUS_KM`, 5289 | 2439.7 | NASA Fact Sheet (volumetric mean) | none |
| `VENUS_RADIUS_KM`, 5292 | 6051.8 | NASA Fact Sheet (volumetric mean) | none |
| `MARS_RADIUS_KM`, 5302 | 3396.2 | Archinal et al. 2018 (equatorial; vol = 3389.5) | Claude, GPT, 2026-08-02 |
| `JUPITER_EQUATORIAL_RADIUS_KM`, 3338 | 71492.0 | IAU 2015 Resolution B3, nominal | Claude, GPT, 2026-08-02 |
| `SATURN_RADIUS_KM`, 5310 | 60268 | Archinal et al. 2018 (equatorial; vol = 58232) | Claude, GPT, 2026-08-02 |
| `URANUS_RADIUS_KM`, 5315 | 25559 | Archinal et al. 2018 (equatorial; vol = 25362) | Claude, GPT, 2026-08-02 |
| `NEPTUNE_RADIUS_KM`, 5320 | 24764 | Archinal et al. 2018 (equatorial; vol = 24622) | Claude, GPT, 2026-08-02 |
| `PLUTO_RADIUS_KM`, 5325 | 1188.3 | New Horizons occultation (Nimmo et al. 2017) | none |

The comment above line 5289 says of these rows: "Value and citation
carried forward unchanged from the dict entry each replaces -- no new
sourcing done in this pass." Two are a mean radius and five an
equatorial one; the report says so beside each, because the build's box
will say which radius a globe is drawn at.

EARLIER CHECKS ON RECORD, to read first, as leads and not as sources.
`documentation/worksheets/` holds fact-check worksheets of April to
August 2026 that list some of these same claims:
`worksheet_mercury_visualization.md` (its Group B is the crust, and
names a thickness of "about 35 km", where the words today say 26 km),
`worksheet_mars_visualization.md` with
`worksheet_claude_mars_visualization.md` and
`track1_gpt_independent_worksheet_mars_visualization.md`, and
`worksheet_jupiter_visualization.md` (its Group D is the cloud layer).
None exists for Venus, Saturn, Uranus, Neptune or Pluto. A "Confirm" or
a "Yes" in a worksheet is another model's answer of that day; it tells
you where to look, and the claim is still read against a page fetched
this session. Say in the report where a worksheet and today's read
disagree.

## What the report gives, for each of the eight

1. THE RADIUS. Read the source its row names. Quote the figure as the
   source prints it, with where it is (address, table or page, the day
   read). Say which radius it is in the source's own words: mean,
   equatorial, or other. For Mercury, Venus and Pluto, which carry no
   check on record, this is the first read. If the source cannot be
   reached or does not print the figure, say so; propose no value.
2. FOR THE FOUR GIANTS, WHAT THE SURFACE IS. They have no ground. Find
   what a standard source says the stated radius refers to (the level
   it is measured at), quote it, and say whether "Cloud Layer", the
   orrery's name for the shell drawn there, fits what that source
   says. A question of definition goes to the sources and is reported,
   not chosen (Tony, Dec 4: "as defined astronomically not my choice").
3. THE WORDS, CLAIM BY CLAIM. Cut each surface's words into single
   claims. For each claim: a source read this session that supports
   it, with a short quotation and where it is; or "not supported",
   with what the source says instead, if it says something; or "no
   source found", with where you looked. A claim with no source found
   is reported for removal, never kept with a loose citation (the
   protocol's Fetched vs Recalled: source, or remove and note the gap).
   An in-text name such as "(Sori 2018)" is a claim to check like any
   other.
4. THE FIGURES. Every number in the words, listed. For each one a
   source supports: the value as the source prints it, its unit, the
   source line a `constants_new.py` row would carry, and what the
   source says about how well it is known (a range, an error, "about").
   That last part sets how many digits a visitor may read (L-560 (a
   digit is earned)). Propose the row; do not write it.
5. ONE LINK. The page a visitor's "Read more" would open, by
   interactive-exhibit's rule: a NASA page where one is specific to the
   feature, else the English Wikipedia article; fetched live the day
   it is chosen, never recalled.
6. A DRAFT FOR A VISITOR, marked as a draft. From the supported claims
   only: one sentence saying what this surface is, and one or two
   sentences carrying the supported figures. Plain words, by
   interactive-exhibit's test (Hover text is written for the visitor).
   Tony judges the words; nothing here ships.

Not carried, and listed once in the report: the orrery's notes to its
own user inside the words ("toggle off the crust layer in the legend
..."). They are instructions for the desktop legend, not facts.

## The rules the research runs under

- Read `skills/provenance-discipline/SKILL.md` whole; it governs. Read
  interactive-exhibit's two rules named above, and
  ledger-and-session-records' Anchor Requirement for the report's
  opening lines. The report names each rule file it read.
- A SOURCE IS A PAGE FETCHED THIS SESSION. Nothing from memory: not a
  figure, not a citation, not a page number. A quotation is copied from
  the fetched page, short, with its place.
- WHICH SOURCES. Tony, Nov 27: "we can rely on their own sourcing. We
  don't have to drill down to primary sources unless there is nothing
  else". So NASA's fact sheets and science pages, JPL, the IAU's
  reports and a mission's own pages come first; a journal paper where
  those say nothing. A paper behind a paywall is named for Tony to
  supply to `documentation/papers/` (gitignored); its abstract alone
  supports only what the abstract says.
- THE BOUND. Only these eight shells and their eight radius rows. The
  other layers of each planet (cores, mantles, atmospheres, Hill
  spheres) are the second pass's later folds. Something wrong seen
  outside the eight is written in the report's last section, one line
  per kind, and not chased (the protocol's Braid).
- WHERE TWO GOOD SOURCES DISAGREE on a figure, report both and stop
  there. A cross-check by another model is the coordinating session's
  call with Tony, not this session's.
- A REPORT NAMES ITS ITEMS. Each count in the report is followed by
  the names it counts: the claims supported, the claims to remove, the
  figures proposed, the sources that could not be read.

## What this session writes, and does not

- WRITES ONE FILE: `documentation/REPORT_L558_surfaces_research_<date>.md`
  in the orrery, with the anchor lines, Tony's two folders, the eight
  sections, a summary table (planet; claims supported, changed, to
  remove; figures proposed), the list of sources that could not be
  read, the not-chased list, and its size (the token count as the
  environment prints it).
- WRITES NOTHING ELSE. No code, no `constants_new.py` row, no words in
  `shell_configs.py`, no ledger note, no edit to Where We Are. The
  coordinating session records the research on L-558 from the report,
  so two sessions never edit one file.
- The coordinating session may place one new file, the build's brief,
  in `documentation/` while this session runs. It is not this
  session's, and it is not a fault.

## Starter prompt (a research session in Claude Code, Opus)

    This is a research session in the orrery repository,
    palomas_orrery_for_github. It writes one report and no code.

    Start from documentation/WHERE_WE_ARE.md. Then read
    documentation/COORD_L558_surfaces_research_brief_20261213.md
    whole, and the skills it names.

    First the session-start gates: both HEADs, git status in the
    orrery folder, and the skills you read with each one's version
    line. An edit waiting in my run record copy does not stop you.

    Then do the brief's job: for each of the eight surfaces, read the
    sources, and write the report the brief describes. Fetch every
    source this session; quote nothing from memory. Change no file
    but the report.

    Tell me in a sentence what you are doing as you go. Close with
    the report's summary table, the sources you could not read, and
    the token count.

Session written December 2026 with Anthropic's Claude Fable 5.2.
