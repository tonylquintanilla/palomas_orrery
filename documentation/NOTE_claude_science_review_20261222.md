# Note for the coordinating session: the Claude Science review

Tony Quintanilla, PE | Claude Fable 5.2 (a chat session linked to his computer) | December 22, 2026, 21:25; corrected 21:35

CORRECTED 21:35: the first copy of this note said Vasavada (1999) was
opened in full. It was not. Tony tried the link and it failed; the page
returns 404. The fetch tool had read a stored copy. Lines changed: item 3,
the Vasavada and Denevi entries, the paragraph after them, and the routine.

Built on c0ebd7a622bb0bf5c05fb11f308de269a23e1ee8 at https://github.com/tonylquintanilla/palomas_orrery (branch main).
Website at 7a5247d3b04e3251c6c4e56cd08ea19afd2de91b at https://github.com/tonylquintanilla/tonyquintanilla.github.io.

Tony's local folders: orrery
C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
gallery
C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Which copy was read: GitHub at HEAD (a clone), not Tony's working copy.
The papers/ folder was read through the link to his computer at 21:16.
This session edited no file in either repository. This note is its only write.
No ledger item was opened and Where We Are was not edited: both are yours.

## Why this note exists

Tony turned on the Claude Science capability and asked for a review:
"i turned on the Claude Science capability for research and analysis. i am
not a researcher, but this capability may be useful or may streamline how
we work already. could you review our project instructions and skills with
this view?" He then asked: "what i don't know is if Science can help access
documents or find documents we might otherwise miss." A trial followed, and
he asked for this note: "please give me a note for the Coordinator session."

## What you are asked to do

1. Correct the papers line under "Needs you now" on Where We Are. It still
   asks Tony for all four papers. The state is in the table below.
2. Bring Tony one ruling: the search routine below, as an addition to
   provenance-discipline's Access Standard. He has not ruled on it.
3. Treat Vasavada (1999) as still closed. Two candidate copies are named
   below; neither was confirmed.
4. Hold the three smaller proposals at the end until he asks for them.

## The four papers (checked December 22, 2026)

All four DOIs resolve in Crossref to the paper named. Crossref lists no
retraction and no correction for any of them.

- Denevi and others (2013), Mercury's plains, doi 10.1002/jgre.20075.
  OPENED, WITH ONE CAVEAT: the publisher's typeset version, pages 891 to
  907, in the Smithsonian's repository. The fetch tool read a stored copy.
  Live, the repository's page for the paper loaded in Tony's browser pane
  at 21:32 with the right title; the PDF itself was not loaded live:
  https://repository.si.edu/handle/10088/21748
  https://repository.si.edu/server/api/core/bitstreams/217c0969-a48f-41eb-a098-612d8e3d595f/content
- Vasavada, Paige and Wood (1999), Mercury's temperatures,
  doi 10.1006/icar.1999.6175. STILL CLOSED. A University of Arizona course
  page held the full paper, and the fetch tool read a stored copy of it;
  live, that page returns 404 (seen in Tony's browser pane at 21:30, after
  he reported "search failed"). Candidates, neither confirmed: co-author
  Paige's publications page, https://luna1.diviner.ucla.edu/~dap/pubs/019.pdf
  (Tony tried it at 21:30: "this site can't be reached"); and Vasavada's
  1998 Caltech thesis, https://thesis.library.caltech.edu/7447/ (failed to
  load in the browser pane, cause unknown; Tony has not tried it), which is
  the earlier work and a different document from the paper.
- Sori (2018), Mercury's crust, doi 10.1016/j.epsl.2018.02.033. NOT OPENED
  BY THIS SESSION. OpenAlex lists a free accepted manuscript on
  ScienceDirect; the fetch tool could not follow its five-minute link. Tony
  opened it himself and saved it: papers/"A thin dense crust for Mercury,
  Sori.pdf", 653,579 bytes, at 21:13. Nobody has read it yet.
- Lindal, Sweetnam and Eshleman (1985), Saturn, doi 10.1086/113820. STILL
  CLOSED. OpenAlex lists no free copy. A candidate stand-in, not yet read
  against the Access Standard: New Mexico State's planetary atmospheres
  data page carries the paper's temperature and pressure table and names
  the paper as its source:
  https://atmos.nmsu.edu/planetary_datasets/saturn_temppres.html

Tony was given the Denevi address to save a copy to papers/ himself (this
session's network refused the site). Neither paper was in papers/ at 21:27:
check the folder.

So the trial's count is: one of four opened by a session (Denevi), one
opened by Tony from a free copy the session found (Sori), two still closed.
No figure was taken from any of them. The reading is still owed, by the
session that uses them.

## The search routine proposed for Tony's ruling

What found the copies was a way of searching, not the Science tools.
Earlier sessions are recorded as stopping at the publisher's page. Draft
wording, for provenance-discipline's Access Standard:

    Before a source is recorded as out of reach, try these in order and
    stop at the first that gives the full text: (1) the publisher's page,
    from the DOI; (2) the paper's OpenAlex record
    (api.openalex.org/works/doi:<DOI>), which lists free copies; (3) a web
    search for the exact title, opening an open archive, a preprint server
    or an author's or institution's repository before the publisher. The
    Source row still names the document opened, with its title and authors
    as printed. Never a shadow library or someone else's access. An open
    counts only when the live page was read this session: a fetch tool can
    answer from a stored copy of a page that is gone, and says so in its
    result ("stored copy").

It needs no Science tool, so a Code session can follow it. It is a skill
change: a version bump, skills_index.py, and a reinstall owed.

## What was measured about Claude Science

- It is on for every chat in Tony's account. Plugin version 0.7.73, 21 skills.
- Auto-review is off, on Tony's word at 20:50 ("I turned auto review off.").
  A session cannot see that setting.
- Science code is not turned on in his desktop app (its state there:
  not started, not turned on in settings). Its code runs on Anthropic's
  servers and sees GitHub or a staged snapshot, never un-pushed work.
- The skill gate tonight: all twelve installed skills equal the
  repository's copies at c0ebd7a6.
- Science's own contribution to the trial: the Crossref check of each DOI,
  and a routine for the OpenAlex lookup.
- Not tested: whether its citation-following search finds papers we would
  miss; whether its code can reach JPL Horizons.

## Held, not ruled (three one-line edits, only if Tony keeps Science)

- A row in METHOD_MODEL_EFFORT.md for finding and opening a source.
- A sentence in provenance-discipline: a Science lookup finds and opens a
  source and is never a cross-check; it is still Claude, not an outside model.
- A sentence in the protocol's skill gate: it covers the twelve skills the
  manifest names. 38 other skills are installed with no repository copy
  (17 of Anthropic's own, 21 of Science's).

Advice given to Tony, his to accept or not: no protocol or skill change for
Science itself until it shows something our sessions cannot do.

Written December 22, 2026 with Anthropic's Claude Fable 5.2.
