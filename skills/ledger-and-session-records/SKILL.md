---
name: ledger-and-session-records
description: Ledger and session-record conventions for the Paloma's Orrery project. Use when creating, updating, or closing items in LEDGER_CONSOLIDATED.md or reading its companion LEDGER_HISTORY.md, running or modifying ledger_index.py, RICE-scoring items, writing or reading session handoffs or build manifests, recording protocol or skill version changes, regenerating MODULE_ATLAS.md via module_atlas.py, or tracing dependencies with dep_trace.py. Also use when writing or updating documentation/WHERE_WE_ARE.md, Tony's plain-language page of where the project is and where it is going, which every session updates at its end. Trigger words include L-handle references (L-001, L-078...), "ledger", "handoff", "manifest", "RICE", "module atlas", "dependency trace", "where we are". Do not use for projects other than Paloma's Orrery.
fires_when: Ledger edits, ledger_index.py, RICE, handoffs, manifests, atlas, dep_trace, WHERE_WE_ARE.md at every session's end
---

# Ledger and Session Records

Read this file in 4 parts: lines 1-180, 181-435, 436-651, 652-805.

Skill version: 1.29 | 2026-12-28, with Anthropic's Claude Opus 5.6, at
palomas_orrery @ 71ba56e0. v1.29 (L-522, the reviews of 1.28 by Fable and
GPT; Tony's rulings of Dec 28): the coordinator trims, at the close, and
a build session deletes nothing; the trim's check covers warnings and
the order of steps; the planning search has five parts and ends in one
line on the brief; a build searches before a question, never for work.
Earlier: 1.28 | 2026-12-28, with Anthropic's Claude Opus 5.6, at
palomas_orrery @ f4c54937. v1.28 (L-522, the document talk; Tony's
rulings of Dec 28): an item opens with Now and keeps only rulings and
findings; an item written in is trimmed whole, by a method; the ledger is
reviewed once for each stage of the road, into its brief; L-423 lists the
maintenance; his four priorities.
Earlier: 1.27 | 2026-12-27, with Anthropic's Claude Opus 5.6, at
palomas_orrery @ 221ac0de. v1.27 (L-396, Tony's page cut short; his
rulings of Dec 27): Where We Are has eight short parts and at most 4,000
characters above the marker; its open questions live on L-617, its
deferred work on L-618, its rulings on their items; the marks beside
headings and the Settled, Signals and Waiting sections are gone.
Older entries are in documentation/SKILL_HISTORIES.md, moved there
on 2026-10-05 (L-418), 2026-10-07 (L-422), 2026-10-08 (L-418),
2026-10-10 (L-395), 2026-10-11 (L-421), 2026-10-14 (L-442),
2026-10-22 (L-469), 2026-11-10 (L-522), 2026-11-23 (L-522),
2026-11-25 (L-559), 2026-12-18 (L-522), 2026-12-27 (L-396) and
2026-12-28 (L-522, twice).

Note: READING the ledger at session start is resident Part-1 behavior,
not this skill's job. This skill carries the maintenance mechanics.

## Contents

Generated from this file's headings. skills_index.py --check fails
if this list and the headings disagree (L-418).

- The Document Stack (seven kinds of document)
  - Where We Are -- Tony's page [QUALITY]
- Ledger Block Format
  - A Closing Item Re-homes Its Loose Ends [QUALITY]
  - How an Item Is Written, and Trimmed [QUALITY]
  - The Ledger Is Reviewed Along the Road [QUALITY]
- Anchor Requirement (all outbound documents)
- Where a File Goes [QUALITY]
  - Tony's Local Folders [QUALITY]
- Handoff Structure (the load-bearing lines)
- Protocol and Skills Change Log (v3.30 addition)
- Codebase Tooling
- Field Notes

## The Document Stack (seven kinds of document)

Tony's ruling of 2026-10-13 (L-442), in his words, in the order he gave
them: "master plan: strategic - where we are: tactical - handoffs:
orders and reports - ledger: logistics." Then: "by handoff I am
conflating different documents, briefs, design manifests, closing
reports and maybe others. But they are still all communication
documents." "And of course there are code builds. Which is the work
itself." And: "the ledger is like a maintenance management system, both
history and work orders with priority, but by itself is not a schedule
or a plan. Skills and the project instructions as you said is how we
work together. You could say it's our field manual. There are other
documents that are references like the module atlas and the provenance
scanner report." He said "Yes" to the statement below.

Seven kinds, each with what it is for and WHEN IT IS READ:

1. STRATEGY: The Project, the first section of the protocol (Tony's
   ruling of 2026-11-25, L-559; until then the master plan, archived
   that day at v38). What the project is for, what its parts are and
   how they connect. Read every session, because the protocol is
   resident. Never read to learn what is next.
2. TACTICS: Where We Are, and on it the road. What is next and in what
   order. Read at the start of every session and written at the end.
   The ONLY place sequencing lives.
3. COMMUNICATION: briefs, design records, manifests, closing reports
   and handoffs, coordination notes, review prompts and returns, and
   the run record in Tony's hand. A document that carries work from
   one session, person or model to another. Written once, read by its
   receiver, then history. A ruling in one of them is not recorded
   until it reaches the ledger.
4. LOGISTICS: the ledger. A maintenance management system: the history
   of every job, and the open work orders with their priority. Never a
   schedule. Read two ways: as the work-order list when sizing or
   choosing a slice; as the archive when asking what was already
   decided, and the archive is two files, the ledger and
   LEDGER_HISTORY.md, searched together (The History File, under
   Ledger Block Format). It wins on STATUS (what is done, what was
   ruled).
5. THE FIELD MANUAL: the protocol, below The Project, and the skills.
   How we work together. The protocol is read every session because it
   is resident; a skill when its trigger fires. Neither says what to
   build.
6. REFERENCE: generated documents that make no claim of their own and
   are read to learn the current state of the code or the data: the
   module atlas, PROVENANCE_AUDIT.md, DATA_INVENTORY, the worksheet
   check, the scanner's run history, the exports. Not communication
   (written to nobody); not logistics (no priority).
7. THE WORK: the code builds. Everything above exists to get them done
   well and keep them from drifting. The render is the ground truth
   for the work; the SHA for its state.

Under COMMUNICATION, the documents a build passes through go in one
order, the round trip: protocol -> ledger -> handoff -> manifest ->
code -> repo -> ledger.
- Handoff: a session record -- decisions, deliveries, open scope. A
  handoff is a CLAIM, not a verification; the render and the repo are the
  facts. Design-session handoffs (zero code) are first-class outputs: the
  reasoning trail for WHY the design is what it is.
- Manifest: the executable build contract, written against HEAD at build
  time (never on an un-pushed base); opens with the anchor (built on
  <SHA> at <URL>) per the requirement below. If handoff and manifest
  disagree, that is a flag to raise, not a thing to silently resolve.
- A design record carries rulings until they are moved out of it: to
  the ledger if they are decisions, to a skill if they are method (the
  protocol's Method Belongs to the Skill). The record is then history.

Under LOGISTICS, the ledger is also the change log for the protocol's
version history and the skills layer (v3.30). Under THE FIELD MANUAL,
the protocol is the constitution: it evolves slowly, and Tony ratifies
its amendments.

**Where a file's kind is written.** A documentation file's first line
carries a Doc-Kind comment, which `doc_index.py` reads. Its three values
in use at 9248845c (hand 95, zoned 48, generated 6) say HOW a file is
written, not which of the seven kinds it is, so the table maps one onto
the other:

| Doc-Kind | How it is written | Kinds of document carrying it |
|---|---|---|
| hand | by hand throughout | tactics (Where We Are), communication (briefs, handoffs, records), the archived master plan |
| zoned | by hand around a zone a tool writes | strategy and the field manual (the protocol and its archived copies), logistics (the ledger), the README |
| generated | wholly by a tool | reference (MODULE_ATLAS.md, MODULE_INDEX.md, PROVENANCE_AUDIT.md, DATA_INVENTORY.md, WORKSHEET_CHECK.md, EXACT_ROWS_PRINTED.md) |

No value is added: every kind in use has one, and a second tag per file
for its kind would be a second store. A file's kind of document is read
from its name (HANDOFF_, DESIGN_, MANIFEST_, SURVEY_, REVIEW_) and its
place. A skill opens with frontmatter and carries no Doc-Kind; the
work carries its Role: and Domain: tags.

**The master plan is archived** (Tony's ruling, 2026-11-25, L-559).
`documentation/MASTER_PLAN_INTERACTIVE_GALLERY.md` stands at v38, its
last version, a dated record with a retirement line, like its two
summaries and `documentation/MASTER_PLAN_HISTORY.md`. Its place as
STRATEGY is The Project's, which changes only as the protocol does: by
a new version that Tony ratifies. (The plan's rules, one document at
two zooms and a restamp at every design build, stood here until v1.25
and are in documentation/SKILL_HISTORIES.md.)

Where any two documents disagree about what is done, the ledger wins:
that is STATUS. The order of the work is the road's on Where We Are:
that is SEQUENCING. L-221 gave sequencing to the plan on 2026-08-20;
Tony's ruling of 2026-10-13 moved it to the road (L-442), which had
been doing that job since 2026-10-10 (L-433). RICE ranks items in
isolation; bundling several items to complete a step on the road
SUPERSEDES RICE order. The ledger already calls RICE "prioritization
for planning" -- this names what the planning is and says it outranks
the score.

**The same rule reaches past handoffs and manifests** (Tony's
ruling, 2026-08-20, L-221). Any session document -- a review
return, a design note, an analysis written this session -- can
assert that a question is open when the ledger has already settled
it. Being the newest file in the room makes a document's BYTES
current; it does not make it right about what was decided. Context
Priority ranks uploads above the repo for exactly the first reason
and not the second. So check a document's status claims against the
ledger before acting on them, and raise the disagreement rather
than resolving it silently. (Origin, 2026-08-20: a document's
closing section said a decision "belongs to Tony"; the ledger had
ruled it two sessions earlier and a build step depended on the
ruling.)

### Where We Are -- Tony's page [QUALITY]

`documentation/WHERE_WE_ARE.md` is the one document written for Tony
rather than for the work (v1.13, L-396). It is not a rung in the status
ordering and it is not another zoom of the master plan: the ledger wins
on status and the road on this page on sequencing (moved from the plan
on 2026-10-13, L-442). It restates the status in plain words and carries
the order itself, for a reader who cannot hold the detail. Tony, 2026-09-30: "i
struggle to keep the big picture. it's the old dilemma of loosing the
forest for the trees." The plan's summary and critical path had been
tried for that job and had not really helped, by his account: they are
written for the work, and they move only at design builds.

- ONE file, edited IN PLACE, never versioned. Git holds the history.
  Old changes drop off the page; the ledger and git keep them.
- Updated at the END OF EVERY SESSION that changed the picture, inside
  that session's ledger patch, so it moves in the same transaction and
  costs Tony no extra run. A session with no patch that still changed
  the picture delivers a small one.
- A PATCH EDITS THE PAGE BY SECTION, AT EACH SECTION'S OWN ANCHOR
  (v1.17, L-422), never by rewriting the whole page. Two sessions
  closing the same day then each change their own lines and neither
  loses the other's. The failure this prevents: patch_L418_2, built on
  fbd223ee before the Horizons design session, rewrote the page whole
  and left it saying that design round was still ahead after it had
  happened. A whole-page rewrite is the exception, for a change of the
  page's SHAPE, and it copies every line of the page it replaces into
  the session's handoff first.
- THE RUN-RECORD ZONE (v1.17; Tony, 2026-10-07: "I use the where we are
  to record the run record and rename it with a time stamp."). The
  page ends with the marker line `--- Your run record below this line`,
  and everything under it is Tony's. He pastes the patch output and the
  test checklist there and answers each line in place ("-- yes", "--
  not clear", "-- let's discuss"), then saves the whole page as a
  timestamped copy, `documentation/WHERE_WE_ARE_<m-d-yy>_<hhmm>_run_record.md`,
  flat beside the live page (no subfolder: "I already mix handoffs,
  patches, design documents. Subfolders are more steps and also I scan
  the files to see what the recent changes were."). Three rules
  follow. No patch edits below the marker. The length cap counts only
  the lines above it. And a session's close READS HIS LATEST COPY
  before it writes anything: his verdicts there are the primary record
  of his rulings, so the ledger quotes them from the copy and names the
  copy, instead of re-pasting them into the handoff. His "-- not
  clear" and "-- let's discuss" lines are the open design items in his
  own words and go onto L-617 (the design-talk list) verbatim, with the
  date. Nothing below the marker is touched, and Tony writes only in
  his copy (his ruling of 2026-10-28).
- TONY ANNOTATES THIS PAGE, THE HANDOFFS AND THE LEDGER, and a patch
  never refuses his notes (L-419; Tony, 2026-10-03, and 2026-10-05: "i
  am using our handoffs or the where we are as run records"). So a
  patch checks each of the three only at the lines it edits -- an
  anchor that must match there -- never by a fingerprint of the whole
  file. `documentation/patch_L413_4_session_close_20261005.py` is the
  worked example of carrying his notes; the failure it answers:
  patch_L413_3 fingerprinted the whole page and refused on two "--
  done" marks; Tony, "i though annotations would not be refused."
- EIGHT SHORT PARTS, AT MOST 4,000 CHARACTERS ABOVE THE MARKER (v1.27,
  L-396; Tony, 2026-12-27: "I see this wall of text and I basically
  ignore it."; the parts and the limit, 22:07: "yes"). THE TEST: he
  reads everything above the marker on his phone in two minutes. In
  order: (1) LAST UPDATED, the date and one sentence; (2) DO NEXT, one
  job in one or two sentences, with the name of the file that carries
  its brief or prompt; (3) NEEDS YOU NOW, one short line per action;
  (4) CHANGED SINCE YOU LAST READ THIS, at most five bullets; (5) THE
  ROAD, one line per coming stage, marked [next] or [goal], all done
  work in one line; (6) DEFERRED, one short line per item and what it
  waits behind, the larger ones here and the rest on L-618; (7) DETAILS,
  one line on where they are; (8) the marker and the run-record zone.
  *Italics* are the must-reads; there are no other marks.
- A SESSION REPLACES LINES, IT DOES NOT ADD THEM. Changed starts empty
  at every update. A line that wants a second sentence belongs in the
  ledger, and the page keeps its handle and label. The page had
  reached 98,700 characters in 130 lines, each close adding what it had
  done, and the cap stayed green, because the lines grew and not their
  number.
- NOTHING LEAVES THE PAGE UNTIL IT HAS A HOME, and most things never go
  on it: a ruling goes on its item, or in a skill if it is method; an
  open question on L-617 (the design-talk list), in Tony's words; work
  set aside on L-618 (the deferred list); the documents a session wrote
  in its handoff; the last cache build, the Tier-1 count and the caps in
  the files and runs that print them. Before raising a question, search
  both ledger files: the page no longer says what is settled.
- PLAIN WORDS IN SHORT BULLETS, one idea per bullet, no paragraphs.
  Tony, 2026-09-30: "the wall of text even a paragraph is an obstacle."
  A LEDGER HANDLE ON THIS PAGE ALWAYS CARRIES A SHORT LABEL IN
  PARENTHESES -- "L-421 (the typed facts)", never a bare L-421 --
  wherever it appears (Tony, 2026-10-07: "all ledger L-xxx items
  should have a brief parenthetical label"). Prefer the plain name in
  the body, and the handle where he will go and look the item up. The
  same holds in handoffs and in chat: a handle is the name of a thing,
  and only one of us can read it (the Register Rule). The Register
  Rule applies in full: this page is in the chat's register, not the
  reference register of this skill.
- At the end of a TURN that changes the picture, Claude's reply closes
  with two or three bullets under "Where this leaves us", in the page's
  own words. The page itself moves at session end. After them a session
  may add one line, "One final thought:", a criticism or a concern
  nobody asked for, saying what it would do differently: optional,
  absent most days, never invented to fill it (Tony, 2026-11-10, L-522).
- THE CHECK, half built (L-522). The 130-line half is the run's row
  "Document caps" (`doc_index.py --caps`, this page's row on
  `DOCUMENT_CAPS.md`): red, by name, when more than 130 lines stand
  above the run-record marker, read from the exact filename so a
  timestamped copy cannot stand in. The 4,000 characters are not checked
  yet: count them at every close until that build is done (L-396). The date half (the page's date
  against the ledger's newest note, whose first line is its stamp since
  step 4 of L-522 moved the top stamps out) stays on L-396.

## Ledger Block Format

Write ONLY the detail block; then run ledger_index.py to regenerate all
index tables. NEVER hand-edit the index zone (between
<!-- INDEX:START --> and <!-- INDEX:END -->) and never hand-paste summary
rows.

```
#### [L-NNN] Title (track/category)
<!-- L:NNN status:OPEN upd:2026-07-01 section:A flag: rice: -->
**Now:** (date) where it stands and what is next.
**Note:** (rulings, oldest first), one bullet each.
**Note:** (findings), one bullet each.
**Tony:** his own comments to the next session -- address before building.
**Gap:** (amended date) see Now, at this item's top.
**Ref:** related files, handoffs, cross-linked L-handles.
```

- **Tony:** is reserved EXCLUSIVELY for Tony's own hand-written comments --
  never a label Claude applies to its own text, even when proposing
  something for Tony to react to (a RICE score, a verification result).
  Claude's own annotations use **Note:** or **Claude:** instead.
  Mislabeling a Claude-authored proposal as **Tony:** makes a draft read
  as if Tony already said something he didn't -- caught in this project's
  own ledger drafts (L-126/L-127, July 2026) before they were pasted in,
  not after.
- **Tony-action (do)** and **Tony-action (decide)** tag individual
  bullets -- inline, wherever they occur in the body or the Gap -- not a
  single top-level field like Gap:/Ref:, since an entry can carry several.
  **(do)** marks a mechanical, hands-on-keyboard action only Tony can
  perform: a file move via GitHub Desktop, a skill reinstall, running a
  script via VS Code's Run button, a push. No judgment required, just
  execution. **(decide)** marks a confirmation or judgment call only
  Tony's authority can give: approving an archive list, confirming a
  deletion, picking between two options -- an AI could often reason its
  way to a recommendation, but sole commit authority means it waits for
  Tony's explicit word before acting on it. Rollup rule: every
  Tony-action item, of either kind, gets swept into one consolidated
  list at the close of any ledger session or handoff -- never left
  scattered across the body where it was first raised. Applies whether
  the document is addressed to Tony, to another AI session, or both.
  (Surfaced when a design handoff's Tony-only items had no consistent
  tag and had to be hunted down by hand across a builder session's own
  report -- see the version-header note above.)
- Header regex: `#### [L-NNN] title` (an optional `| #tag` after the
  number is supported). The metadata comment's L number MUST match the
  header -- the indexer flags disagreement.
- status vocabulary: OPEN, BLOCKED, PENDING-GATE (these show Gap in the
  index), DONE and friends for closed. Sections: A (active), B/PENDING,
  C (closed: the tag stays, the detail lives in LEDGER_HISTORY.md),
  D.* (categorized backlogs).
- THE HISTORY FILE (v1.26, L-522 step 4; Tony's rulings of Nov 10 and
  Dec 18, 2026). `LEDGER_HISTORY.md`, beside the ledger, holds word for
  word what left it, under the same handles: every closed item, which
  moves there at ledger_index.py's next run and keeps its index row,
  saying so; the stamps the ledger's top carried until Dec 18; and the
  oldest whole notes of any item over THE LIMIT FOR ONE ITEM, 300
  lines. The run moves whole notes, oldest first, never part of one,
  and the item keeps its title, metadata line, opening, current Gap,
  Refs, newest notes, and one line saying how many older notes are
  there and to which date (what a note is: ledger_history.py). Only
  the tool writes the file, and only when its proof finds every moved
  line there byte for byte. Each line carries its date, and the ledger takes no
  stamp at its top (Tony, Dec 18, 15:32: "A").
- SEARCH BOTH FILES, never one: `python ledger_index.py --find WORDS`
  prints each hit with its handle and its file. A search of the ledger
  alone cannot show that something was never ruled (Tony, Dec 18,
  16:01: "you have to search 2 files").
- RICE: rice:R/I/C/E with / separators (decimals allowed).
  Score = R x I x (C/100) / E. Scored items sort to the top of their
  section descending; unscored show --.
  AN ITEM INSIDE AN ORDERED LIST NEEDS NO RICE SCORE (v1.17; Tony's
  ruling of 2026-10-07, L-412). A list such as the Sun's slice (L-412)
  or Earth's list (L-413) IS the priority, under the road's
  sequencing authority (L-221, moved to the road 2026-10-13, L-442),
  and a score beside it would only
  disagree with it. An item outside any list keeps RICE, and gets a
  coarse score when it is next opened rather than at creation. The
  index shows -- for the unscored; for list items that is expected.
- New items get the NEXT L-handle; NOTHING is ever renumbered. Reference
  work by L-handle, never by per-handoff item numbers (handoff numbering
  gets rebased across versions and items LEAK at the rebase -- the v23-v27
  chain lost real items that way; one authoritative running ledger is the
  cure).
- Capture an observation at its first mention, in the item that already
  covers it if one does; a new item is its title and a Now.
- Verification honesty tags where useful: [verified @<sha>] vs
  [per chain] vs [render-gated] -- the ledger states which of its own
  claims are checked vs carried.

### A Closing Item Re-homes Its Loose Ends [QUALITY]

Before an item's status goes to DONE, read its body for work it
records as NOT done -- "not done, recorded", "add when X is next
open", a Gap saying another item carries something. Each one gets one
of two outcomes in the closing patch:

- a line in an OPEN item whose files that work will open (by files
  touched, as in The Ledger Is Reviewed, below), naming the closing item; or
- struck in the closing item, with the reason.

The closing item's own record then says where each one went, by
handle.

The reason is where readers look. A closed item moves to
LEDGER_HISTORY.md, which is institutional memory, not a backlog: no
session opens it to find the next job. A not-done line inside it is a floating
item that happens to have a handle -- Capture on First Mention
satisfied in form and defeated in effect.

Check a pointer as well as a line. A Gap saying "L-NNN carries it" is
a claim about another block; open that block and find the work in it.

### How an Item Is Written, and Trimmed [QUALITY]

(v1.28, L-522; Tony, 2026-12-28: "it seems to me that this is the
problem, verbosity." He left the form to Claude, "as the main reader".)

- NOW COMES FIRST: where the item stands and what is next, at most 600
  characters, REWRITTEN every session and never added to.
- Below it stand two kinds of line only, each at most 300 characters
  beside his quoted words: a RULING, with its date and his words; and a
  FINDING a later session would otherwise get wrong.
- NO SESSION NOTES. Who wrote it, what was read, what passed and what
  was counted are not written here, nor moved to the handoff to swell
  it. Git keeps each earlier Now.
- WHO TRIMS, AND WHEN. Tony, 2026-12-28: "the coordinator is the planner
  and lead. The final edit would come at the close." PLAN: the
  coordinating session reviews the items and writes the brief. BUILD: the
  build session rewrites Now and adds its rulings and findings; it deletes
  nothing, and its handoff names each item it wrote in. CLOSE: the same
  coordinating session checks the work, trims each of those items whole,
  and closes what is finished. For a very long job in several parts "the
  trim can be carried by the handoff." Reading an item is not updating it,
  and nothing is trimmed in bulk. L-617 and L-618 are lists and keep their
  own shape.
- THE METHOD: (1) only text already pushed, so git has it; (2) sort each
  old line: a ruling, kept; open work, into Now; a finding, one line;
  anything else, deleted; (3) look for each of these in the new text or
  its named home: every quotation of his; every line marked open, owed or
  not ruled; every WARNING; every step that must come BEFORE another; and
  never write "ruled" where he did not; (4) report the size before and
  after, and where each open obligation went. The first trims lost seven
  lines, a warning and an order of steps among them, and one session then
  proposed the very thing warned of. No cap in characters: "i would
  prefer a method than a cap, which is arbitrary."

### The Ledger Is Reviewed Along the Road [QUALITY]

- ONCE, WHEN A STAGE IS PLANNED. The session that writes a stage's brief
  reviews the ledger for it and names in the brief every item that fits.
  THE BUILD SESSION OPENS THOSE ITEMS AND NO OTHERS: it never searches the
  ledger for work, and nobody reviews it for that stage again. It does
  search, both files, before it asks Tony a question or opens an
  item. Tony, 2026-12-28: "stop reading the ledger as a routine matter"; what fits
  "should already be identified when we do the planning and not have to
  be re-read every session."
- THE PLANNING SEARCH, `python ledger_index.py --find` with each of:
  (1) the stage's subject; (2) each file its build opens; (3) that file's
  family name; (4) the organization the data comes from; (5) the exhibit
  or page it changes. Read the titles, then each likely item's Now, or
  its Gap where it has no Now yet. Sort hits by the FILES they touch:
  shared words are not shared work. An item found finished is closed on
  the spot (L-521 stood open a month after its work was done).
- THE BRIEF ENDS WITH ONE LINE: the date, the commit, the words searched,
  the items named, the likely ones left out and why. (The first review
  missed L-086, IPC's terms of use, filed under neither the subject nor a
  file of Sudan's.)
- MAINTENANCE IS NOT HUNTED FOR. L-423 (the maintenance list) names every
  broken check, broken test and skill in need of a correction. Whoever
  finds one writes its handle there in the same session.
- PRIORITIES, his scheme: E, drop everything (the site broken, a night
  failed); 1, as soon as possible (the road's builds); 2, on schedule
  (dated work, and L-423's list); 3, "do as the schedule permits" (all
  the rest). A piece that waits goes with the road stage it belongs to;
  cleanup waits until its item is opened.

## Anchor Requirement (all outbound documents)

Any document that leaves the live session -- handoff, manifest,
as-built, review request, or a prompt/audit carried to another AI
(Mode 7 relay) -- opens with: built on <SHA> at <URL>, and after a
push, pushed at <new SHA>. Multi-repo work pins EACH repo's SHA+URL
separately (orrery and gallery move independently):
  - orrery: https://github.com/tonylquintanilla/palomas_orrery
  - gallery: https://github.com/tonylquintanilla/tonyquintanilla.github.io
This is the document-layer form of the protocol's SHA Round Trip
CRITICAL gate -- applies uniformly regardless of document type or
audience.

**Every handoff, brief and design record also names Tony's two local
repository folders, beside the GitHub line** (v1.20; Tony, 2026-10-10:
"since we are using cowork, the location of the local files should be
included in the handoff header along with the github info"):

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

The GitHub line says which bytes; this line says where on his machine
they live. A session linked to his computer reads it from the document
it was handed and saves its patch in that repository's root folder,
where Tony runs it, with no question asked and no folder guessed
(Tony's Local Folders, below). A document carried to a partner outside
this Project keeps the line too: it costs nothing and tells the partner
which machine the work runs on.

**A document leaving this Project needs a SECOND anchor line** when the
receiving partner has no resident protocol and no installed skills --
true for GPT, Gemini, and any Claude session outside this account and
Project (L-290). The code anchor says WHICH BYTES to read; this one
says WHAT RULES the work runs under. Without it a partner operates on
the code with none of the conventions governing how the work is done.

NAME THE SKILLS THE TASK FIRES, not a blanket list. Same judgment the
resident protocol already asks for, to load by name a relevant skill
that has not fired: a provenance review needs provenance-discipline, a
review prompt carried to another model needs provenance-cross-check
beside it, a patch needs safe-file-editing, and sending them all
teaches the partner to skim.

The wording depends on what the partner can actually do:

- **Claude or GPT (fetch-capable).** Name the files as fetch targets at
  the same pinned SHA: "also fetch PROJECT_INSTRUCTIONS.md and
  skills/<name>/SKILL.md at <SHA>." These partners pull the exact bytes
  the way they pull code -- L-191 records Fable running `git ls-remote`
  against a pinned SHA and parsing the source.
- **Gemini (snapshot-only, L-276).** Split by WHICH REPO WAS IMPORTED,
  not by whether it can fetch. `PROJECT_INSTRUCTIONS.md` and `skills/`
  live IN the orrery repo, so a Gemini that imported the orrery ALREADY
  HAS both -- unpinnable, fixed to whenever the import happened, but
  present. Name the import state and point at the paths: "operating
  from an orrery snapshot imported [date]; the protocol and skills are
  in that snapshot at `PROJECT_INSTRUCTIONS.md` and `skills/`."
  Gemini imports ONE repository, so a GALLERY import leaves it with no
  protocol and no skills at all -- they are in the other repo. THAT is
  the paste case: state the limitation and put the relevant excerpt in
  the document itself rather than pointing at a path.
- **Gemini 4 Neon, in the Gemini app (found 2026-11-23, L-522).** It
  cannot fetch GitHub, and the orrery cannot be imported: at 2,549
  files and 295 MB it is past Google's stated limit of 5,000 files and
  100 MB, and a ZIP is limited to 10 files. So it is given a folder of
  copies of the files the task needs, with a list of what the folder
  holds. Make the folder before the request goes.

A request with a "paste below this line" divider puts its commit lines
BELOW the divider: the part pasted is all the partner reads, and on
2026-11-23 a request's lines sat above it, so a pasted copy lacked them.

**ASK FOR THE READ-BACK.** The outbound document asks the partner to
state which rule files it actually read. A return document that does
not name them is telling you it did not read them. This is the only
part of the mechanism that can FAIL VISIBLY; the anchor line itself
cannot, because a document that omits it looks exactly like one that
did not need it (A Check That Cannot Fail Is Not Passing).

Either way the requirement is the one above, one layer up: an
un-anchored document does not say what it describes, and for a partner
with no resident layer, "what it describes" includes the rules and not
only the code.

(Origin, 2026-09-06: a parallel Claude Sonnet session, outside this
account and Project, reached a correct conclusion and then proposed a
handle already taken and offered a ledger entry "ready to paste" --
both exactly the failures this rule prevents. It had the code and none
of the ledger skill's delivery rules. Tony ruled it in the same
session, his reason being that work now moves between Opus, Fable and
GPT under credit limits, so the relay discipline is load-bearing
precisely when the flexibility is wanted.)

## Where a File Goes [QUALITY]

Two directories, and the test is not how finished the file is.

  documentation/            read by a PERSON, occasionally
  documentation/worksheets/ read by a TOOL, on every run

A worksheet is the most finished thing in the project -- immutable
evidence, fixed at its date, never edited -- and it lives in
worksheets/ because worksheet_checker.py opens it every run. A handoff
is equally frozen and lives in documentation/ because no code opens
it. So "active versus archived" is the wrong cut; "input versus
record" is the right one.

Applied:
- worksheets, request files the builder emits, prompt templates,
  pinned key lists, site lists  -> documentation/worksheets/
- handoffs, as-builts, manifests, design reviews, spent patch scripts,
  archived protocol copies                      -> documentation/

WHICH REPOSITORY, AND NO SUBFOLDERS (v1.17, L-422). Tony's practice,
stated 2026-09-22: "my practice is to put all documentation in the
orrery documentation/ folder. i reserve the gallery documentation/
folder for the patch files." So every RECORD -- a handoff, a
manifest, a design note, a session record, a timestamped run-record
copy of Where We Are -- goes to the ORRERY's documentation/, whichever
repository the work touched; a spent GALLERY patch script goes to the
gallery's documentation/. The gallery's documentation/ also holds the
tool inputs its maintenance run reads (smoke suites, fixtures,
recorded payloads): those are inputs by the test above and stay where
the code reads them. And documentation/ stays FLAT. Tony, 2026-10-07,
declining a run_records/ folder: "I already mix handoffs, patches,
design documents. Subfolders are more steps and also I scan the files
to see what the recent changes were." A file's name carries its kind;
the folder does not.

Two consequences worth stating.

A tool input must not be filed by resemblance. The as-built describing
a batch of request files is a record and stays in documentation/, even
though it is about files that live in worksheets/.

A non-.md file is invisible to the checker's loader, which takes only
.md from that directory. That is why a .txt pin list can sit in
worksheets/ without becoming a phantom uncited worksheet -- checked,
not assumed, before the two files were moved there.

(Origin, August 14, 2026: the L-192 site list and key pins were first
written to documentation/ among the handoffs and the roughly one
hundred spent patch scripts. Tony moved them and named the reason. The
wording here is the corrected form of his rule -- his "live versus
finished" cut would have sent the worksheets themselves the other
way.)

### Tony's Local Folders [QUALITY]

Both repositories are clones on Tony's Windows machine, under
`C:\Users\tonyq\OneDrive\Desktop\python_work\` (Tony, 2026-10-10):

- orrery: `palomas_orrery_for_github\`. The folders named `orrery` and
  `palomas_orrery` beside it are not the repository.
- gallery: `tonyquintanilla.github.io\`

Every handoff, brief and design record names both folders in its
header, beside the GitHub line (v1.20; Anchor Requirement, above).

When the session is linked to his computer, a patch is saved straight
into that repository's root folder, and Tony runs it there from VS
Code. When it is not linked, the patch goes as an attachment and Tony
saves it there. Either way the patch still checks the files it edits,
so a copy saved in the wrong folder refuses rather than editing it.

(Tony's request, 2026-10-10, after a session had held a patch back
because three folders could have been the orrery: "palomas_orrery_for_github
is the repo folder.")

## Handoff Structure (the load-bearing lines)

Every handoff opens with:
- Base SHA and URL per the Anchor Requirement above.
- Tony's two local repository folders, beside the SHA line (v1.20;
  Tony's Local Folders).
- Type declaration: BUILD / DESIGN SESSION (zero code) / DOCUMENTATION.
- Supersedes / companion lines (what this replaces; which manifest pairs
  with it). Superseded handoffs remain authoritative AS SESSION RECORDS
  by reference; their embedded ledgers do not.
Body: what was done (verified vs claimed), discrepancies surfaced,
open decisions for Tony, next-session scoping. Close with the credit
line ("Session/entry written [Month Year] with Anthropic's Claude
[model]").

## Protocol and Skills Change Log (v3.30 addition)

The protocol's version history lives in
`documentation/PROJECT_INSTRUCTIONS_HISTORY.md`, PART 1. Since v4.0
(2026-11-23, L-522) the protocol keeps one line for its current
version and every entry lives there; a new version is made only when
a rule in the protocol changes. (Until 2026-08-23 this paragraph said
the history lived in the ledger's appendix. v3.41 replaced that
appendix with a pointer on 2026-08-18 and this sentence did not follow
-- the section that owns the change-log convention carrying a stale
claim about where the log lives. The Correction Does Not Travel,
safe-file-editing 1.8.)
Skill revisions are ledger entries: each skill's SKILL.md carries a
version line + source SHA; a skill update gets a ledger note recording
skill name, new version, the SHA it was cut from, and why. The table of
versions is `skills/SKILL_MANIFEST.md`, which skills_index.py writes.
The resident gate The Installed Skill Equals the Repository's Copy
[CRITICAL] compares each installed skill with the repository's copy at
session start, and a difference STOPS the session and names Tony's two
actions (push the SKILL.md, reinstall the skill to the account).

**A skill keeps three version entries [QUALITY]** (L-418, Tony,
2026-10-05). The protocol's own rule, applied to the skills: a SKILL.md
keeps its three latest version entries under its version line, and the
patch that adds a fourth moves the oldest, word for word, to the end of
that skill's section in `documentation/SKILL_HISTORIES.md`. A skill
over Anthropic's 500-line guideline also opens with a `## Contents` list
of its headings, which `skills_index.py --check` holds to the headings
item by item; a patch that adds, removes or renames a heading updates
the list in the same edit. A file longer than one read -- 16,000
characters or 2,000 lines, the smaller of the two readers measured --
opens, just under its title, with a READ PLAN naming the line ranges
to read it in, one read each (v1.18, L-418). A patch puts the seed
line there, `Read this file in parts.`, and `skills_index.py` writes
the plan; `--check` fails on a long file with none, a part over one
read, or a line no part covers. A long skill still waiting for its
plan is named on the list `PLAN_NOT_YET` in `skills_index.py`, which
every run prints; it gets the plan at its next version, and comes off
the list in the same patch. A skill's extra files live in its
`references/` folder, each named in its SKILL.md with the moment to
open it; `--check` fails on one named and missing, or present and
never named. All of this for one reason: a plain read of a long file
shows only part of it -- its start and end in one reader, its start
alone in another -- so what opens a skill is the one part every
session is sure to see.

**Binding rule [QUALITY].** A skill version bump is not done until the
manifest agrees AND the ledger says what changed. FOUR steps travel in
ONE commit:

1. Bump the version line in `SKILL.md`.
2. Run `skills_index.py`, which rewrites `skills/SKILL_MANIFEST.md`.
3. Write the ledger note: the skill, the new version, and WHY.
4. Commit `SKILL.md`, the manifest and the ledger together.

A skill bump makes no protocol version-history entry and asks for no
paste of the protocol (v4.0, L-522). Tony still reinstalls the skill.

Do not leave any of it to a later checkpoint someone has to remember.

**ONE SESSION, ONE BUMP [QUALITY].** A session does not ship two
versions of one skill. Everything a session decides about a given skill
rides a SINGLE version number, in a single commit, under the four steps
above. Two amendments arriving the same evening do not become 1.10 and
1.11; they become one 1.10 carrying both. (Tony's ruling, 2026-09-06,
when L-290's relay-anchor amendment and L-296's plan-version rule both
wanted 1.10. Each bump costs a manifest regeneration and a reinstall,
and until v4.0 cost a protocol history entry too, so splitting them
multiplies the ceremony and the chances of a step not firing -- and it
makes the version history harder to read, since two entries then
describe one evening.)

**A WRONG SENTENCE IN A SKILL: BUMP NOW, OR CARRY IT [QUALITY].**
(v1.14, L-405.) A skill loads every session and is followed without
being noticed, so the test is what a session would DO if it followed the
wrong sentence as written.

- **It would do something wrong** -- edit the wrong file, skip or trust
  the wrong check, write a wrong number, tell Tony something false.
  Correct it in THIS session. If the session is not otherwise bumping
  that skill, this is a bump of its own: one wrong instruction is
  enough to earn one.
- **It would do nothing different** -- the sentence is a description
  that has gone out of date, a count or a list that has grown, a claim
  no step depends on. Carry it on a ledger item for the skill's next
  version, name it in the patch output (The Correction Does Not
  Travel), and correct it then. The ceremony of a bump -- a ledger
  note, a manifest run, a reinstall -- is not spent on a sentence no
  one acts on.
- **If the session is already bumping that skill**, any wrong sentence
  in it rides that bump, whichever kind it is. One Session, One Bump.

When it is unclear which of the first two a sentence is, treat it as
the first. The worked case: interactive-exhibit 1.8 said every reader of
`data/objects_config.json` ignores its `"rooms"` section. A session
following it would at worst have looked in fewer places for a reader,
so on 2026-10-01 it was carried (L-404 to L-405), and corrected at 1.9.

Detection is the resident gate The Installed Skill Equals the
Repository's Copy [CRITICAL], which compares each installed skill with
the repository's copy at session start. (The paragraphs on step 3
that stopped firing, its unbuilt detector L-230 and a stale manifest
moved to documentation/SKILL_HISTORIES.md on 2026-11-23, L-522: since
v4.0 a skill bump makes no protocol entry, and the protocol holds no
versions to go stale.)

## Codebase Tooling

- module_atlas.py generates MODULE_ATLAS.md (roles, functions,
  dependency graph). Role classifications feed the provenance scanner's
  role-driven gate. A new module is picked up by adding a Role:/Domain:
  tag to its OWN docstring -- ROLE_MAP is a generated mirror since L-163
  Phase 3, rebuilt from those tags by regenerate_role_map() into a
  START/END marker zone (the pattern ledger_index.py uses for its INDEX).
  Hand-editing ROLE_MAP does nothing: the next module_atlas.py run
  overwrites it. Coverage-gap findings point at modules missing a tag.
- add_docstrings.py batch-inserts the module docstring standard.
- dep_trace.py builds the interactive dependency graph -- use it before
  multi-file changes to map touchpoints.
- ledger_index.py: regenerates the index zone in place, from both
  files, and moves closed items, older notes and top stamps to
  LEDGER_HISTORY.md (ledger_history.py, proved before it writes);
  `--check` checks both files, `--find WORDS` searches both. The run's
  row "Ledger history" (test_ledger_history.py) plants faults in copies
  and must catch each by name.
- skills_index.py: writes `skills/SKILL_MANIFEST.md`, the table of
  skills, versions and triggers, from the skills/*/SKILL.md files, and
  the skills' names into the protocol's SKILL-NAMES zone (v4.0, L-522),
  and consistency-checks them; --check also fails when a folder under
  skills/ is missing from the names or a name has no folder. It targets
  the LIVE protocol only (PROJECT_INSTRUCTIONS.md in the repo root); the
  versioned copies under documentation/ are archival snapshots the tool
  deliberately never rewrites, so do not hand-sync them either -- an
  archive that keeps changing is not an archive. The run PRINTS what
  the manifest file was advertising before it overwrites it, so drift
  is reported rather than silently absorbed. See the binding rule
  under Protocol and Skills Change Log.

## Field Notes

- Enumerate the full /documentation set before reviewing a handoff chain
  (the protocol reads an upload as a whole set before reporting on it,
  Know Which Copy You Are Reading, and repo docs the same way).
- Verify load-bearing chain claims against live code at HEAD, not
  handoff prose -- the v28 consolidation found "open" items already done
  and done-claims still open.
- A stale erratum can outlive its truth; when the code at HEAD
  contradicts a recorded status, the code wins and the record gets
  corrected.
- A skill can go stale on an installed account even while the repo copy
  is current -- diff the two directly rather than trusting either one's
  version line (L-163 build-prep, July 2026: an installed copy read 1.1
  while the repo carried 1.2; the delta was itself a rule governing the
  session's own deliverables).
