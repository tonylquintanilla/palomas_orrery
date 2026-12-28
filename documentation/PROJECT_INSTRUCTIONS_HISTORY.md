PROJECT INSTRUCTIONS -- HISTORY

Cut from b65ac115fc0f820e8270c0807249813c67bde7bc at https://github.com/tonylquintanilla/palomas_orrery (branch main).
Assembled 2026-08-18 under L-199, from two records that were previously
in two different files.

THIS FILE IS A RECORD, NOT A STORE OF RULES. Nothing in it fires. No
session needs to read it to work correctly; it exists so that a
question about how the protocol got here can be answered by reading
rather than from memory.

  PART 1  The protocol's version history, v1.0 through v3.38. Moved
          here from the Appendix at the end of LEDGER_CONSOLIDATED.md,
          which now holds a pointer. The protocol document keeps the
          THREE most recent entries resident and a fourth pushes the
          oldest down into PART 1, so every entry lives in exactly one
          place and there is nothing here to keep in step.

  PART 2  The twenty-seven lessons removed from the protocol at v3.37,
          kept verbatim, each naming where the same instruction is
          still stated. This file used to be called LESSONS_ARCHIVE.md
          and was exactly this record; the rename adds the history
          beside it and takes nothing away.

  PART 3  The stories behind the rules, and the rules retired,
          moved 2026-11-23 (L-522, step 3), when v4.0 reduced the
          protocol from 1,394 lines to 795: every line of v3.145
          not kept in v4.0, word for word, in the old order.
          The philosophy went to PROJECT_ORIGIN.md instead, and
          the skill table to skills/SKILL_MANIFEST.md, which
          skills_index.py writes. So PART 2's "STILL STATED IN:
          Part 4" pointers now lead to PROJECT_ORIGIN.md for the
          passages that moved there.

  PART 4  The lines that left at v4.1, moved 2026-11-25 (L-559), when
          The Project went first and the protocol took over the
          archived master plan's job: every line of v4.0 not kept
          exactly in v4.1, word for word, in the old order.

Why they sit together. Both answer the same kind of question -- what
the protocol used to say and why it stopped saying it -- and neither
has a trigger, which is precisely why neither belongs in the resident
document. Keeping them in one file makes that shared property visible
instead of leaving two triggerless records in two places.

================================================================
PART 1 -- PROTOCOL VERSION HISTORY (v1.0 through v3.38)
================================================================

The protocol's change log lives here as of v3.30; the protocol document
keeps only the most recent entries. Skill-layer changes are logged here
too (or as L-items when they warrant one): skill name, new version, and
the SHA it was cut from.

v1.0-v3.12 (Oct 2025 - Feb 2026): Foundation through Gallery Studio workflow redesign.
  Covers: modes, alignment, discovery pathway, Einstein proof, platform integration,
  Windows encoding, Horizons center patterns, agentic/targeted guidance, xvfb pre-test,
  bottom-up editing, Unicode-safe editing, Mode 7, LF line endings, JPL binary IDs,
  parallel pipeline lesson, iterative design planning, irreducibility argument,
  Gallery Studio session, _studio flag, pan arrows, Hassabis corroboration,
  featured trace labels, gallery badges, studio workflow redesign.

v3.13 (Mar 5, 2026): Studio source vs export distinction. 3D axis dtick+range convention. Hover text AU convention.

v3.14 (Mar 9, 2026): The Epistemic Dialogue. Polycrisis framework. Gemini elevated to dialogue partner.

v3.15 (Mar 14, 2026): Adaptive encounter resolution design. Two-length-scale insight. Double-Helix as safety mechanism.

v3.16 (Mar 25, 2026): Verify base against handoff before building on multi-session files.

v3.17 (Apr 3, 2026): Competitive Mode 7. Activation vs provision. Interpretation gap as signal. Fog of war is the experiment.

v3.18 (Apr 10, 2026): Single info marker pattern. Credit line convention. Ghost tail legendgroup. MAPS elegy.

v3.19 (Apr 13, 2026): Marker symbol convention. Two-tier label system. Renderer refactor. Celestial sphere complete.

v3.20 (Apr 14, 2026): Module Docstring Standard. Module Atlas tooling (99 modules, 785 functions, 86K lines).

v3.21 (May 4, 2026): Project file staleness rule formalized. Object Encyclopedia. Encounter Export design.

v3.22 (May 12, 2026): Collegial Mode 7 pattern. The Weasley Principle. Single info marker codebase-wide refactor: 141 conversions, 18 files, 3 Claude models, 9-13 MB savings per render.

v3.23 (May 16, 2026): Procedural criticality framework -- three-tier taxonomy (CRITICAL / QUALITY / PRACTICE), a Part-2 principle with markers across Part 3. Broad-first methodology validated; procedure-to-judgment ratio scales with experience and shared context. Grounded in Tony's ops-management experience (LOTO, normalization of deviance).

v3.24 (May 29, 2026): Verify Execution, Not Appearance [CRITICAL] -- map the dispatch before editing leaves; compile != used != edited; swallowed exceptions hide render bugs. Agentic Pre-Test refined: data-content sweeps need a runtime smoke against the LIVE dispatch. Platform Neutrality [QUALITY]. Plotly facts (Scatter3d ignores border width, 8-symbol palette); transactional binary-mode patching. From the shell-consolidation dispatch discovery -- an inline-marker sweep editing dead code, an osculating marker silently absent 11 weeks; Tony's eyes caught both.

v3.24 re-issue (May 29, 2026): Enumerate Uploads Before Claiming a Review [CRITICAL] -- ls the uploads dir, read the whole set; the in-context subset is invisible to Tony and not authoritative. Recovered lessons the first pass missed (itself built on 9 of 19 handoffs -- the exact failure it names): floating-items-capture, verify-propagation-with-grep, central-factory-migration-intent, testing-in-dependency-order, smoke-test-deferred-pipelines, handoff-numbering-rebase drift.

v3.25 (May 31, 2026): Provenance Audit named as a Part-3 skill (scanner, Tier-1=0 goal, lookback-window mechanics, exceptions-file over-report gotcha). Fetched-vs-Recalled extended: three outcomes (cite / remove-and-note-the-gap / never cite-to-clear); a citation is a provenance claim that must be TRUE [CRITICAL]. From provenance Phase 1, after nearly papering a # Source over recalled data.

v3.26 (June 2, 2026): Session-Start Repo Pull [CRITICAL] -- the GitHub repo at HEAD is ground truth; pull and SHA-pin, build on repo or fresh upload, /mnt/project + project knowledge demoted to orientation. From the stale-Earth thread: a duplicate upload shadowed the current file and a true ghost was served through a project-knowledge replacement; repo-pull validated byte-for-byte.

v3.27 (June 4, 2026): Project knowledge now auto-syncs from the repo (no manual add/delete), retiring v3.26's stale-snapshot + served-ghost class at source. Session-Start reframed around "The SHA is the round trip" -- a matching remote HEAD confirms commit + push + sync in one unforgeable check. Foundation gains "access is not understanding." Quotable: "Our work is not just right -- it's beautiful."

v3.28 (June 6, 2026): Two additions (Movement-2 dipole-cone session, handoff v27). (1) Live repo vs snapshots -- the repo is live-readable any time (re-pull after a push; reading HEAD is the round-trip check, run live: de12f56 -> c25bdd7); project knowledge does NOT re-sync mid-session; un-pushed edits live only in uploads, which stay tier 1. (2) Show the Envelope of the Unknowable -- companion to Fetched-vs-Recalled: where a value is genuinely unknowable (rotation phase / instantaneous azimuth), show the envelope, not a faked point, and say so in the hover where the shape is approximate; faking an unknowable value is the cite-over-recalled failure class [CRITICAL].

v3.29 (June 22, 2026): Three amendments from the animation-refactor sessions (L-003). (1) Agentic Pre-Test [CRITICAL] corrected -- the SystemButtonFace<->gray90 sed round trip is NOT idempotent (palomas_orrery.py has 26 native gray90 literals), so swap on a THROWAWAY copy and discard it; never restore-in-place on the deliverable. (2) Live-dispatch smoke test folded into the data-sweep gate -- exec the whole module under xvfb with the tk mainloop suppressed, to exercise the real path rather than a lookalike. (3) grep -c in && chains [QUALITY] -- grep -c exits non-zero on a zero count, silently breaking the chain; run verification greps standalone or join with ;. Cleanup: merged the duplicate data-sweep paragraphs, trimmed the redundant Uploads-Before-Project-Files block to a pointer, corrected the stale xvfb archive line, dropped the [NEW v3.23] tag.

v3.30 (July 1, 2026): The skills refactor (L-002). The protocol becomes the
constitution of a two-layer system: Part 3's task-triggered conventions and
procedures extracted into eight repo-authored skills (skills/<name>/SKILL.md,
each versioned and SHA-stamped; installed to the account as a deployment
step), with the resident document keeping the checkpoint CRITICAL gates, the
modes, the principles, the Foundation, and the quotables. Skill set at 1.0:
orrery-coding-conventions, safe-file-editing (portable), agentic-pre-test,
horizons-orbital-mechanics, provenance-discipline, earth-system-pipeline,
gallery-pipeline, ledger-and-session-records -- all cut from palomas_orrery
@ b29ad3f8 (gallery-pipeline also from tonyquintanilla.github.io @ 89c8bf30).
Part-3 technical lessons distributed into skills as field notes; the full
v3.29 Technical lessons list is preserved verbatim below for institutional
memory. Skill Manifest table added to Part 3 as the under-trigger backstop
and version drift check; a Triggers row added ("Relevant skill unfired ->
load it"). Skills 6-8 are first-time capture: Earth System pipeline +
human-cost restraint discipline, gallery pipeline + WYSIWYG authority,
ledger/handoff/manifest conventions -- knowledge that previously lived only
in handoffs and code. Version history moved here; the ledger is now the
change log for protocol and skills. Extraction audit trail:
documentation/MAPPING_TABLE_L002.md. Designed with Claude Opus 4.6; built
with Claude Fable 5 via collegial relay; Tony integrated.

v3.31 (July 4, 2026): Project-knowledge GitHub sync removed; Context Priority
simplified to 7 tiers (the repo, the protocol+skills, and uploads are the
three stores). skills_index.py devtool (L-097) auto-generates the Skill
Manifest table between markers, same pattern as ledger_index.py; fires_when
frontmatter field added to all 8 skills for editorial control of the manifest.
Protocol header still reads v3.30; filename bumped to v3_31. Reviewed and
built with Claude Opus 4.6.

v3.32 (July 19-20, 2026): Two additions. (1) The anchor requirement
generalized from handoffs to any document leaving a session -- audit
prompts, review requests, relay manifests, as-builts -- each opens with
"built on <SHA> at <URL>"; an un-anchored document is unverifiable by a
receiving AI with no repo access of its own (Part 1 Key Principles, Part 3
SHA Round Trip; line 326 corrected to match). (2) The Orrery and the
Assembler added to Foundation, plus a matching quotable: the assembler
inherits knowledge from the orrery, not machinery -- it exists to solve a
problem the orrery never has -- surfaced via M2 Layer 2 live-Horizons
testing (L-149, L-150, L-151). Corrected mid-push: ledger-and-session-
records was already at 1.2 (July 19) when this version was drafted; the
Skill Manifest table was still showing 1.0, and this entry's own first
draft nearly re-generalized already-generalized content before the
mismatch was caught (L-152, retroactive entry). Skill Manifest bumped to
1.2/1.1/1.1 (ledger-and-session-records / provenance-discipline /
gallery-cache-builder) to match actual repo state, and a new row added
for gallery-assembler (L-151).

v3.33 (July 30, 2026): The Register Rule added to Part 2. The protocol's compressed reference voice is distinguished from explanation voice -- lead with the claim, one idea per sentence, no aphorisms in an explanation, gloss project terms on first use each session. Two yes-or-no checks before sending (does this paragraph do one job; does any sentence point at a label instead of saying the thing), with the test being "can Tony act on this without a follow-up question." Backstop: Tony says "opaque" at the point it fails, Claude rewrites that passage, and the miss is captured as a field note so it accumulates rather than repeating. Manifest table refreshed to 1.2/1.1/1.6.

v3.34 (August 5, 2026): Two amendments, both from the Fable skills-layer review. (1) WHO TONY IS: the GitHub Desktop / Run-button preference is stated as a preference where practical, not a prohibition. The earlier "never the git command line" wording read as a ban and put the section in conflict with safe-file-editing's git apply delivery format (Fable Job 2 #16); Tony's ruling keeps the GUI as default and treats a terminal step as a fallback. The surviving obligation is unchanged: don't hand over an operation outside Tony's known working set without explaining what it does and what could go wrong. (2) Stale Skill = Stop [CRITICAL] added under the Skill Manifest. A skill lives in three stores -- repo skills/, the account install Claude actually loads, and the generated manifest table. When a loaded skill's version disagrees with its manifest row, the session STOPS rather than proceeding and mentioning it later, and asks Tony to push to skills/ and reinstall in Settings. The prior wording asked only to "reconcile before trusting it," and the manifest still advertised 1.1/1.4 against an actual 1.2/1.6 for about three weeks with nothing surfacing it. Supporting change outside the protocol: skills_index.py now prints what the manifest was advertising before overwriting it, so running the tool reports drift instead of silently absorbing it; the prevention side is the binding rule in ledger-and-session-records v1.5.

v3.35 (August 7, 2026): Updated skill safe-file-editing (v1.3).

v3.36 (August 8, 2026): Register Rule amended (Part 2). A
message-level Check 0 added ahead of the two paragraph-level checks --
does this message ask Tony for one thing. The prior checks were
paragraph-scoped and could all pass while a message carried four
separate jobs, which is the load that actually fails. Two supporting
defaults added: answer first with evidence only on request, and
capture goes in a file rather than in the conversation. Backstop
corrected -- "opaque" is a repair, not the mechanism, because Tony has
stated he cannot sustain flagging density in real time; the check runs
on Claude's side before sending. "Just the decision" added as a second
Tony-side lever. Origin: a full mobile session in which the rule did
not fire once.

v3.37 (August 11, 2026): Two changes. (1) "The Artifact Bounds the
Audit" added to Part 3 -- Tony's August 8 ruling, drafted for the first
time. (2) Protocol trimmed from 882 lines to 849: version history
v3.29-v3.33 dropped (the ledger carries it) and twenty-seven Part 5
lessons removed as restatements of rules already stated where they
fire. A first cut moved ALL forty-one lessons to an archive file and
was reversed the same day -- an archive has no trigger, so the fourteen
with no counterpart elsewhere would have left. A lesson duplicated by a
firing rule is redundant; a lesson that is nowhere else IS the archive.

v3.37.1 (August 11, 2026): provenance-discipline skill v1.8 -> v1.9.

v3.38 (August 11, 2026): Two changes, both from Fable's document-layer
claim audit. (1) Two dead pointers to documentation/PROJECT_ORIGIN.md
corrected -- the file is at the repo root (finding F11). (2) Stale
Skill = Stop gains its two known limits. The gate is LOAD-TRIGGERED, so
a manifest that changes later in the same session creates a mismatch
with nothing to fire on -- which is exactly what happened when
provenance-discipline went 1.8 to 1.9 mid-session and the mismatch
surfaced only because a later check re-read the file for an unrelated
reason. And a mid-session reinstall CANNOT be verified from inside the
session: the loaded copy appears bound at conversation start, so the
reinstall lands in the account and stays invisible until the next
session. Tony's ruling: do not add an assertion-based clear. "Tony
reinstalled it" is a claim, not a check, and accepting it in place of a
read is cite-to-clear moved into the skill layer. The verification is
deferred into the handoff and discharged by the next session's load.
Skill-layer companion: provenance-discipline v1.9 narrows the push gate
to the ACTIVE BUILD PATH (L-184, ratified 2026-08-05), keeping global
Tier-1 = 0 as the destination rather than the firing rule (finding F1).

v3.39 (August 12, 2026): One change. "A Check That Cannot Fail Is Not
Passing" added to Part 3 as a CRITICAL gate, immediately after Verify
Execution, Not Appearance, which it extends: that gate asks whether the
edited code is the code that runs, this one asks whether the check being
trusted can produce a failure at all. Origin was three instances in a
single session, each in a different layer and each indistinguishable
from a pass -- the provenance-discipline skill teaching an annotation
format its own parser could not read, test_constants_provenance.py
pinning 55 values in a file no routine executed, and
constants_change_report.py reporting clean both for an edit shape it
could not parse and for a path git does not track. The gate's three
moves are: make success carry evidence, make the blind spot announce,
and put the check where it actually runs. Tony's confirming question --
what tells us it is working -- is the one that found the third instance.
(Moved down from the resident protocol on 2026-08-23 when v3.42 made a
fourth entry.)

v3.41 (August 18, 2026): Records restructure and a skill bump.
No rule changed. (1) The version history left this document: v1.0-v3.38
now live in documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1, the
file that was LESSONS_ARCHIVE.md and still carries the v3.37 lessons
record verbatim as PART 2. The ledger's appendix is replaced by a
pointer. Three entries stay resident and a fourth pushes the oldest
down, which is the cap L-199 asked for; its part 1, a sizing section,
is still unbuilt. (2) The header gained an anchor and lost a
contradiction -- the repo copy read August 16 and the copy installed in
the Claude UI read August 17 under the SAME version, two stores with
nothing watching them the way Stale Skill = Stop watches the skills.
(3) provenance-discipline 2.3 -> 2.4 (L-203, L-204): the visibility
convention got a home, and the annotation grammar now accepts a .jsonl
or .json worksheet reference, because a returned verdict could be
checked and routed and then refused when written back into the code.
The reinstall cannot be verified from inside the session that makes it,
so the NEXT session confirms its loaded copy reads 2.4 before doing
provenance work.

(Moved down from the resident protocol on 2026-08-26 when v3.44 made a
fourth entry.)

v3.40 (August 16, 2026): No change to the protocol's own rules. Two
skills gained conventions, and both were earned the same way -- a
session hit the problem, Tony ruled, the rule went into the skill that
fires on it rather than into this document.

safe-file-editing 1.3 -> 1.4, two additions. (1) Fix In Passing, Report
It. Where a patch is already fingerprinting a file and finds a violation
of an ALREADY-RULED convention in it, fix it in the same patch and say
so, rather than noting it and moving on. Origin: a patch touching eight
files blocked itself on two Unicode arrows in a comment that predated
the work by months. Claude's first instinct was to report and leave it,
citing "fix only what asked." Tony's ruling: the convention was already
ruled, the file was already fingerprinted, and a separate sweep for two
characters would never be scheduled, so leaving it means it never gets
fixed. The anti-pattern "fix only what asked" guards against is
unreviewed DESIGN change, not mechanical compliance with a standing
rule. The encoding gate was rescoped with it -- hard-fail on non-ASCII
in inserted lines, sweep pre-existing where the conditions hold, and
print which of the two happened, because a gate that fails on somebody
else's bug blocks a correct patch and a gate that stays silent is how a
convention quietly stops being true. (2) Naming and Archiving a Patch
Script: name it patch_<handle>_<what>.py leading with the ledger handle,
number a sequence so sort order carries run order, archive to
documentation/ once run, and state which parts of the change are
permanent when the script is not. That convention was already 96 scripts
deep in documentation/ and written down nowhere, so a session that read
the delivery format still produced three unprefixed scripts and had to
be told.

orrery-coding-conventions 1.3 -> 1.4, two additions. (1) Marker
Separation for Near-Equal Radii. Where two shells sit within about 10%
of each other, the standing r*1.05 north-pole marker puts both in the
same place and Plotly shows one where the user expects two -- geometry
correct, legend correct, affordance silently absent. The inner shell
keeps the pole; each subsequent shell steps 20 degrees in polar angle at
its own radius. Separate angularly, never radially. Origin: the
chromosphere moved to true physical scale and its marker landed 0.003
solar radii from the photosphere's, about one pixel. The section says
explicitly that this is NOT the May 2026 ring-marker fix, which solved a
collision radially and cannot help at 0.29% -- reaching for it is the
trap. (2) Harvest the Conventions You Find. When you touch a file and
find a convention this skill does not hold, report it in the same
message as the work; do not silently follow it, because following
without naming is how it stays invisible. Promotion is Tony's judgment,
not the finder's. Origin: Tony's observation that "there are many
unrecorded conventions except in local files," which the patch-script
naming convention had just demonstrated.

Process note, recorded because it is the reason this entry exists at
all. Both skill files were delivered wrong before they were delivered
right, and neither error was caught by a check. The conventions file was
named for download disambiguation rather than for its destination and
was filed in documentation/, leaving two pushed source comments citing a
20-degree rule that existed in no store the skill loader reads --
cite-to-nonexistent-authority, live in the repo. Then the corrected file
was built by an insert written as a replace, which deleted its own
version block, Source line, criticality note, and the paragraph
recording what v1.2 added. Tony found that by reading the new file
against its sibling. The rebuild added a pure-addition check -- every
line of 1.3 must still be present in 1.4 -- which is the check that
should have run the first time. Deliverables now ship inside a folder
named for their destination.

(Moved down from the resident protocol on 2026-08-25 when v3.43
made a fourth entry.)

v3.42 (August 23, 2026): No rule changed in this document. THREE skill
bumps, recorded here because the recording is the point.
(1) safe-file-editing 1.7 -> 1.8 (L-226), two of Tony's rulings. The
Encoding Gate now says PROSE explicitly -- it read "ASCII only in
delivered code" and a session took that as excluding markdown, leaving
23 non-ASCII characters in a master plan it was already patching, while
Stamp What You Change had said all along that markdown is not an
exception. The skill's two halves disagreed and the reader followed the
narrower one. And a new section, The Correction Does Not Travel, one
scope out from Stamp What You Change: that governs the file the patch is
editing, this governs the OTHER files quoting the value it just changed.
Founding case -- constants_new.py read 15 R_sun from August 22 and the
critical path summary still said 17 the next day, inside the paragraph
written to correct an earlier wrong claim about the same row.
(2) orrery-coding-conventions 1.4 -> 1.5 (L-227): Hover Line Width Is a
Convention, Not an Accident. Found by Mode 5 when a tooltip ran off the
viewport -- a hover string wrapped at 72 characters in the SOURCE with
no breaks on the lines, rendering as one 378-character run. Canonical
Text Format already governed which break character and said nothing
about how often.
(3) ledger-and-session-records 1.8 -> 1.9 (L-230), and it is why this
entry exists at all. Tony observed that a skill bump runs a four-link
chain -- SKILL.md, skills_index.py, the manifest zone, a protocol
version entry -- and that only the first three fire. The binding rule
gains its fourth step. Detection is designed and unbuilt: a
maintenance-suite checker that watches the TRANSITION, because the
naive form reports 10 of 10 skills and would be ignored by its second
run.

(Moved down from the resident protocol on 2026-08-27 when v3.45
made a fourth entry.)

v3.43 (August 25, 2026): One rule added, and it is a generalization
rather than a new idea. "The Braid -- The Artifact Orders the Work"
enters Part 3 directly after The Artifact Bounds the Audit, which it
extends by one axis: that rule bounds which values are in scope, this
one bounds which are in scope NEXT, for any correctness program rather
than for provenance alone. Origin: Tony's August 22 ruling had lived
only in the master plan, where it carries SEQUENCING authority for the
gallery. He was applying it across the constants work too -- from
memory, because it was written nowhere that fires. On August 25 a
constants migration ran global and did not terminate: one conversion
factor led to a shadow name, to three aliases, to a second constant at
38 sites across 11 modules, in one evening, with zero movement on the
artifact that ships. Tony's own framing, and the reason this entry
exists: "it is a meta-principle. its not even in the protocol as such."
The section's operative additions beyond the master plan's version are
the discovery/remediation split -- discovery enumerates and fixes
nothing, so it terminates -- and one ledger row per CLASS rather than
per instance. Handle L-250. Version history: v3.40 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-08-28 when v3.46
made a fourth entry.)

v3.44 (August 26, 2026): No rule changed in this document. TWO skill
bumps and one long build, recorded here because the recording is the
fourth link of the chain L-230 named and the only one that does not
fire on its own.

(1) provenance-discipline 2.6 -> 2.7, three sections, all gaps rather
than refinements. One Value, One Home [CRITICAL] states positively what
No Shadow Constants only prohibited: a numeric value's home is
constants_new.py, and everything else -- drawing, hover string, tooltip,
comment, and code that cannot run -- references it. Its scope boundary
is stated in the same breath, because without it the rule reads as
hauling n_points and marker_size into the constants file: measured
values migrate, declared drawing parameters do not. Report to the
Figures You Have [QUALITY] had no home in any skill; compute at full
precision, report to the figures the least precise input supports, and
a subtraction is governed by decimal places. A Breadcrumb Must Not Cite
[CRITICAL] records that a Ref line or a bare URL inside the scanner's
thirty-line lookback becomes a citation for the unit beside it, so an
honest pending-sourcing note carries a ledger handle and nothing else.

(2) orrery-coding-conventions 1.5 -> 1.6 (L-249): the angular step in
Marker Separation for Near-Equal Radii becomes an outcome rather than a
fixed 20 degrees, with 20 for the solar skin stack and 10 for Earth's
crust as the two worked cases. The required step depends on frame width
and frame width depends on which shells are enabled, so one global
number was always going to be wrong somewhere.

The founding build was L-249, Earth's interior boundaries. Five patches
in one evening took four radius fractions that had been approximate
values taken by hand in 2024 and made them derivations of sourced radii
in constants_new.py, with the hover prose interpolating the same
constants. Three shells moved; the lower mantle moved 290 km. Two
defects of the class this protocol exists to catch were found in the
work itself rather than afterwards: a reference true of a constant and
false of the note beneath it, and a region check whose slice came out
empty so it passed having examined nothing. Handles L-249, L-253,
L-254, L-255. Version history: v3.41 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-08-29 when v3.47
made a fourth entry.)

v3.45 (August 27, 2026): One rule added, one skill bumped, and the
rule was earned in the same session that produced the bump.

Method Belongs to the Skill [Part 3, after The Braid]. A question about
how the work is done is a skill rule; a question about what the project
should be is Tony's. Origin: three method questions escalated to him in
one evening -- the status-line format, the mechanism for checking a
citation, and which end of a sourced range to draw. He sent all three
back, the third with "Isn't #4 also a skill method?" after Claude had
conceded the principle two sentences earlier and then escalated anyway.
Both independent Mode 7 reviewers, working from the same prompt on the
same day and without seeing each other, had already named this as a
finding: decisions reach the sole integrator that a rule should absorb.

provenance-discipline 2.7 -> 2.8 (L-256), nine sections and four
revisions. The Gate Binds at SERVING moves the binding point from
drawing to publication -- a visitor takes what the site shows as true,
and nothing downstream of the orrery knows what a correct radius is. The
Access Standard makes reachability a precondition of a citation: open
full text, a free abstract, or a Scholar or Books snippet carrying the
qualifier, and no paywalls, because Tony has no research library. The
Status Line has every value in constants_new.py declare its own
provenance state so the scanner reads instead of inferring -- which
deletes the inference machinery behind four measured failures, the
thirty-line lookback among them. Measured Is the Goal, Declared Is the
Fallback carries the range rule: store the range as data, derive the
drawn value by a stated rule, and put the reason for the pick on the
row. The Exhibit Requirement makes a verdict without a quotation
UNVERIFIED, with the quotation demoted from the clearance to a routing
aid and the source text read in context becoming the evidence of record.
Retired in the same bump: the two-annotation criterion for
V_CROSS_CHECKED, which measures concurrence, and concurrence is what
kept a wrong Alfven surface alive while the dissenting leg carried the
evidence.

One defect worth recording rather than quietly fixing. The skill had
taught the chromosphere drawn at 1.1 solar radii as its worked example
of a declared visualization boundary, for eleven days after the code
promoted that value to the physical figure. A session read it and
reported the retired value to Tony as current -- the third superseded
state that session pulled forward from a document rather than from the
store, which is the argument for the status line stated as evidence
instead of as an idea. Examples Go Stale Like Values [QUALITY] is the
rule that follows.

Version history: v3.42 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-08-29 when v3.48
made a fourth entry.)

v3.46 (August 28, 2026): No rule changed in this document. One skill
correction, recorded here because the recording is the fourth link of
L-230's chain and the only one that does not fire on its own.

provenance-discipline 2.8 -> 2.9 (L-256). The Gate Binds at SERVING
becomes The Gate Binds at EXPORT. 2.8 was written earlier the same
evening and placed the gate where the harm lands -- a visitor taking a
served value as true. Tony's ruling of 2026-08-28 moves it upstream to
where a check can still run: "I think provenance should be settled
before it leaves the orrery to the gallery cache. There is no
provenance checker in the gallery."

Verified rather than assumed before the edit was written.
provenance_scanner.py exists only in the orrery repo. The nightly
builder lives in the GALLERY repo and scores nothing -- two mentions of
provenance in the whole file, one a docstring line recording where its
copied constants came from, one a warning string. The two repositories
do not share a checker, so a gate at publication sits downstream of the
last instrument in existence. That is A Check That Cannot Fail Is Not
Passing in the pipeline layer rather than in code.

The section now separates WHY from WHERE explicitly, because the
correction is exactly the kind a future session would undo by
reasoning from harm rather than from enforceability. Why: serving.
Where it fires: export. What stays free: drawing.

One consequence raises a priority. objects_config.json is maintained by
hand in the gallery repo, so the export boundary the gate names is
today a human copy with no check on it. The cross-repo transport
becomes the gate's missing enforcement point rather than a defence
against later drift -- higher than MASTER_PLAN_INTERACTIVE_GALLERY.md
currently places segment 2, and an amendment that document is owed.

Version history: v3.43 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-08-30 when v3.49
made a fourth entry.)

v3.47 (August 29, 2026): One rule amended, and one skill bump
recorded a day late.

The Register Rule [Part 2] makes PLAIN SPEECH THE DEFAULT. Tony's
instruction, 2026-08-29: "please use plain speech in your chat as the
default." The earlier wording made plain speech a REGISTER -- one
entered for explanations, design rationale and as-built narrative --
so ordinary delivery prose sat outside the three checks and passed
them by not being subject to them. The compressed voice keeps its
home in this document and in the skills, where a line is reference
somebody scans because they already own the idea. It leaves the chat.

The case that earned it, from the same session and about this same
patch: "I left it out of the patch rather than expand scope into the
protocol without your word; it's captured as L-258's Gap with a
Tony-action." Tony: "I don't follow." Three project labels in one
clause, in a sentence that was not explaining anything. Handle L-261.

provenance-discipline 2.9 -> 2.10 (L-258). The Store Carries the
Verified Figure [CRITICAL], added under Report to the Figures You
Have, which governed REPORTING and left the stored value uncovered.
Where a source gives a verified figure more precise than the stored
value, the store carries the verified figure; rounding happens at the
reporting step, never at rest. Founding case: RADIATIVE_ZONE_AU held
0.7 beside its own comment saying it rounded 0.713 -- the store
recording that it was rounding, and rounding anyway, in a value drawn
on a public page. Narrowed in the same breath against the two cases
it would damage: a pick from a range stays a declared choice, and a
visibility stylization promotes when the physical value becomes
drawable rather than for want of digits.

Tony's ruling, 2026-08-29, and his reason for making it a SKILL rule
rather than a decision: it resolves the same way next month, for a
different constant, in a different file. That is Method Belongs to
the Skill applied to its own layer.

The bump's own record is its own lesson. Steps 1, 2 and 4 travelled
together on August 29 -- the version line, skills_index.py, the
commit. Step 3, this entry, did not. The manifest going current on
its own DISGUISED the omission, exactly as the binding rule warns:
the protocol looked updated because half of it was. It surfaced the
same day, in the next session, by reading the manifest against the
history -- not by any check, because the check that would catch it is
L-230, designed and unbuilt.

Recorded a day late and said so, rather than backfilled as though it
had been here. A document whose subject is anchors being true is the
wrong place to be casual about when something was written.

Version history: v3.44 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-08-31 when v3.50
made a fourth entry.)

v3.48 (August 29, 2026): No rule changed in this document. One skill
bump, recorded in the same commit that made it -- which is the whole
of the improvement over this morning.

safe-file-editing 1.8 -> 1.9 (L-236). Compare Content, Not Bytes
[QUALITY]. A guard or a check that compares RAW BYTES across a
Windows working copy refuses, or cries wolf, on files nobody has
changed: any tool writing in text mode leaves CRLF behind, git
normalises it back to LF on commit, and the two copies then differ
byte-for-byte while agreeing on every character. Compare the
LF-normalised content, write each file back in the style it was
found in, and SAY when normalisation was what saved it.

Two instances in one day earned it. A four-file patch refused
because ledger_index.py had left the ledger CRLF; the md5 was
reproduced exactly by converting the repo copy, which proved the
content was identical. Then the new gallery runner called a correct
deploy stale for the same reason. The second is the lesson: the
first had been diagnosed and fixed in the patch scripts hours
earlier and was not carried to the runner already written. One
producer, two consumers, one of them moved.

Kept at [QUALITY] on purpose. Both failure directions are loud, so
nothing is silently corrupted and nothing passes that should not;
what it costs is trust in the check. The critical tier stays short.

One obligation this bump cannot discharge from inside the session
that made it. A skill lives in three stores, and the account install
is the copy Claude actually loads; a reinstall is invisible to the
running conversation. So: safe-file-editing went to 1.9 at
`bfa9de2f`, the session that bumped it had loaded 1.8, and the next
session confirms its loaded copy reads 1.9 before doing patch work.

Version history: v3.45 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-08-31 when v3.51
made a fourth entry.)

v3.49 (August 30, 2026): One rule added, in two pieces and two tiers.
No skill changed. Landed in two commits the same evening; this entry
describes the settled form, and says below what the first commit got
wrong.

A Report Names Its Items [QUALITY], Part 3, immediately after A Check
That Cannot Fail Is Not Passing -- and a FOURTH move inside that gate,
make the delta name what moved. Tony's ruling, 2026-08-30. A count
states a size; names state what is there. A report giving only the size
is complete only for a reader who can go and find out what, and neither
reader here can -- Claude resets and will not open the file, Tony
cannot read everything and does not grep. A report has to be complete
enough to act on where it lands.

The first write-up had this as an attention problem, a number being
easy to skip past. Tony corrected it, and the correction is the rule:
a count is not a weak signal, it is a signal that only works for a
reader who can perform a lookup neither reader performs.

NOT a runner convention, and deliberately not a skill. Method Belongs
to the Skill was applied and answered the other way -- the grounds are
the two READERS rather than how any one tool reports, and the two
readers are what this protocol is for.

The scope is broader than the sweep that raised it, on Tony's
instruction of the same day: scanner and runner summaries, ledger and
handoff enumerations, counted claims in this document and in the
skills, and findings and backlogs. Not only counts of grouped features.

THE SPLIT IS THE PART THE FIRST COMMIT GOT WRONG. It put the whole rule
in at [CRITICAL]. This document's own promotion test is that a check
moves up when a failure demonstrates it was load-bearing. The naming
half has failed repeatedly and in view -- the scanner summary, the
audit's coordinates, the L-268 sweep, the pipeline count below -- and
every one of those was recoverable. The count-delta half has NOT been
witnessed here: nobody has yet cleared one Tier-1 finding and gained
another with the total unchanged. It is inferred, and it is the half
that can pass while blind. So the sharp case went into a gate that is
already [CRITICAL] and the general habit went in at [QUALITY], which
keeps the critical tier short and leaves a promotion path if the delta
case ever bites. A second Opus session argued it; Tony carried it.

THE FOUNDING CASE IS CORRECTED TOO, and how it was wrong is the lesson.
Check All Parallel Pipelines had read "5 parallel pipelines in
palomas_orrery.py" and named none, in the sentence telling the reader
to map ALL consumers. The five WERE named -- in README.md, which the
gate does not point to. And a second candidate list existed on a
DIFFERENT AXIS: six FETCHERS inside palomas_orrery.py against the
README's five CONSUMERS across the project. Two entries appear in both,
three of the consumers fetch nothing, and neither list is a subset of
the other. The gate had merged them, taking a cross-file count and
attaching a single-file scope, describing a set that does not exist --
then half-naming the real list in the next sentence, four of five,
missing social export. Tony's ruling: the gate means the CONSUMERS, the
names belong in the gate rather than in another document, and the
in-file scoping goes. All five paths were verified present at a667e128
before being written in, and two of them turn out to live in the
GALLERY repository under tools/, which the old scoping actively hid.
The fetcher list is kept on L-269 as the answer to a different
question. A count does not carry the axis it was counted on.

Ledger, first commit: L-265 through L-269 placed, and L-262's diagnosis
amended in view rather than corrected in place. The framing smoke test
was never about interactive.html, its row in the gallery runner gates,
and the fix is two lines needing no Mode 5. Confirmed the same evening:
the Page framing row now passes twelve checks in the gallery runner.

Version history: v3.46 moved down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-02 when v3.52
made a fourth entry.)

v3.50 (August 31, 2026): No rule changed in this document. One skill
bump, and a correction finally travelling.

orrery-coding-conventions 1.6 -> 1.7 (L-269), plus the same correction
in documentation/CLAUDE.md and README.md. v3.49 fixed Check All
Parallel Pipelines HERE and left three live stores carrying the old
merged sentence -- a cross-file count of five wearing a single-file
scope. One of the three is a skill that loads on every orrery session,
so the wrong instruction was being handed to whoever read it, including
Claude.

That is The Correction Does Not Travel in the shape the rule predicts:
the fix went into the document being edited and stopped there. It was
found by asking, on the day the rule landed, which OTHER stores carry
the sentence -- 46 documents, 43 of them archives and session records
correctly left alone.

All three now name the five consumers with their files and repos, and
say plainly that two of the five are in the GALLERY repository. That
last part is the load-bearing half: a reader following the old
instruction as written would grep one repo and find three of five.

The fetcher list is recorded beside the consumer list in
orrery-coding-conventions, labelled as the answer to a different
question, because the two are on different axes and neither is a subset
of the other.

One obligation this bump cannot discharge from inside the session that
made it. A skill lives in three stores, and the account install is the
copy Claude actually loads; a reinstall is invisible to the running
conversation. So: orrery-coding-conventions went to 1.7 at
`04bba3ca`, the session that bumped it had loaded 1.6, and the next
session confirms its loaded copy reads 1.7 before doing orrery visual
work.

Version history: v3.47 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-03 when v3.53
made a fourth entry.)

v3.51 (August 31, 2026): No rule changed in this document. One skill
bump, and the end of a habit nobody had decided on.

safe-file-editing 1.9 -> 1.10 (L-271). Git Is the Backup [QUALITY]:
patch scripts stop writing `.bak` and print the Discard Changes path
instead.

The argument is structural, which is what makes it a rule. A patch
guards on a content fingerprint and refuses when the working copy does
not match, so at the moment it writes, the file on disk is the committed
version. Git holds it. The `.bak` can never be the only copy, and the
one case where it would earn its place -- uncommitted work -- is exactly
the case the gate refuses to run in.

A stale copy is an active hazard rather than clutter. The orrery's own
.gitignore records why, from the sweep of 2026-08-29: a session grepping
for a value can hit one and read it as current, and two of the nine
swept that day were a superseded master plan and a superseded skill.

Tony's question was the whole of it -- "why do we create them at all?" --
and his correction to the rate stands with it: days, not weeks. All
eight swept from the gallery on 2026-08-31 were made in the preceding
two days. He also believed the maintenance runner cleaned them up. It
does not; the word does not appear in that file. What existed was one
manual sweep, which is how a habit gets mistaken for a mechanism.

The .gitignore rule was widened in the same commit. `*.bak` matches only
names ENDING in .bak, so `.bak1`, `.bak2` and `.bak_L271` slipped
through the 2026-08-29 sweep and kept being committed -- which is why
two close-approach cache backups survived it, and why the gallery, whose
rule was narrower still, kept all eight of its own.

One obligation this bump cannot discharge from inside the session that
made it. A skill lives in three stores, and the account install is the
copy Claude actually loads; a reinstall is invisible to the running
conversation. So: safe-file-editing went to 1.10 at `ccd1ac96`, the
session that bumped it had loaded 1.9, and the next session confirms its
loaded copy reads 1.10 before doing patch work.

Version history: v3.48 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-06 when v3.54
made a fourth entry.)




v3.52 (September 2, 2026): No rule changed in this document. One skill
bump, and a header that had stopped travelling.

gallery-assembler 1.1 -> 1.2 (L-279). Mode 5 as MEASUREMENT, not just
acceptance, plus a field note on mutating a plot from inside a Plotly
event handler.

The skill already owned this and was not used. Its `fires_when` line
said "Mode 5 acceptance" before tonight, and Claude version-checked the
skill during a four-hour hang investigation without ever opening it --
including at the moment of handing over a patch whose own output said
"this one needs Mode 5". The wording was the reason: acceptance reads as
judging something FINISHED, and nothing about a page that will not
respond sounds like acceptance. The trigger now names the diagnostic
case in the words Tony would use -- it hangs, it is unresponsive, it
worked yesterday.

The seven rules in that section are each attached to a failure that
earned them. Three came from stating conclusions about trials whose
CONDITIONS had been inferred rather than recorded, and Tony carried
every one of those corrections. That is the load this protocol exists to
spare him, and it is why the placement question was worth the time it
took. Tony's ruling: the home existed; use it.

THE HEADER HAD BEEN STALE SINCE v3.50. This line read v3.49 while the
document's own Version History carried v3.50 and v3.51 entries -- the
correction travelled into the history and stopped there, which is The
Correction Does Not Travel pointed at the version stamp itself. Fixed
here, along with the SHA anchor, which had also sat at `ded99fbe` across
three versions.

One gap recorded rather than closed: documentation/ has no archived copy
for v3.50 or v3.51. Their content is carried in full by their resident
Version History entries and git holds the exact bytes, so nothing is
lost; reconstructing the two files is a separate decision.

One obligation this bump cannot discharge from inside the session that
made it. A skill lives in three stores, and the account install is the
copy Claude actually loads; a reinstall is invisible to the running
conversation. So: gallery-assembler went to 1.2 at `e71f38ae`, the
session that bumped it had loaded 1.1, and the next session confirms its
loaded copy reads 1.2 before doing gallery work.

Version history: v3.49 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-08 when v3.55
made a fourth entry.)


v3.53 (September 3, 2026): One clause corrected, one note added. No
skill changed.

MODE 7 SAID RELAY PARTNERS CANNOT READ THE REPO, AND THEY CAN (L-276).
The "Documents as handoffs" clause gave as its reason that "the
receiving AI has zero independent repo access." This project's own
records disproved it: the L-191 relay response records Fable running
`git ls-remote` against the pinned SHA and parsing the source, and
Tony ruled 2026-09-02 that every model queried here reaches GitHub.
The anchor requirement is unchanged. Its reason now covers both kinds
of partner: the repo moves, so an un-anchored document does not say
which state it describes; one that can fetch needs the anchor to fetch
the right bytes, one that cannot needs it to know what it is reading.

The failure that surfaced it is the lesson. A session read the L-191
relay response, which says plainly that Fable cloned the repo, and
then repeated the blanket sentence anyway -- a general claim in a
trusted document held over specific evidence already in hand. The
same shape as trusting a handoff over the render, one layer up.

THE GEMINI NOTE, on Tony's question 2026-09-03: how does Gemini see the
repo without an upload or Drive? Google's documentation for the Gemini
web app answers it: one public repository can be IMPORTED as a
snapshot, but a GitHub URL in a prompt is not read, nothing is fetched
at a SHA, commit history is not visible, and the feature is not on
mobile. Written under AI Roles so the next session does not rediscover
it. Gemini is the second case in the corrected clause.

Version history: v3.50 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-10 when v3.56
made a fourth entry.)


v3.54 (September 6, 2026): One clause extended, one skill bumped
carrying three changes, and a design round that produced no code.

THE RELAY ANCHOR NOW NAMES THE RULES, NOT ONLY THE CODE (L-290).
"Documents as handoffs" already required built on <SHA> at <URL> on
every outbound document, and v3.53 had just corrected its reason to
cover partners that can fetch and partners that cannot. What neither
said was that PROJECT_INSTRUCTIONS.md and the task-relevant SKILL.md
files are fetch targets too. So a relay partner got the code with none
of the governance and worked on it without the rules the work runs
under.

The failure that earned it is small and exact. A parallel Claude
Sonnet session, outside this account and Project, reasoned correctly
to the right conclusion -- and then proposed a ledger handle that was
already taken and offered its entry "ready to paste", which the ledger
skill rules out. It had the repo. It did not have the ledger skill or
the live handle count, and nothing in the document it was given told
it where to look.

Two amendments beyond the drafts, both Tony's. The skills named are
the ones THE TASK FIRES, not a blanket list, because sending all ten
teaches a partner to skim. And the document ASKS FOR A READ-BACK: the
partner states which rule files it actually read, because a return
that does not name them is telling you it did not read them. That
read-back is the only part of the mechanism that can fail visibly --
an omitted anchor line looks exactly like one that was not needed.

One correction to the draft, and it is the kind this project keeps
finding. The Gemini bullet said no SHA pin is possible for the
protocol or skills "any more than it is for the code", so paste them
inline. But those files LIVE IN the orrery repo: a Gemini that
imported the orrery already HAS them, unpinnable but present. Gemini
imports ONE repository (v3.53's own note, L-276), so the real paste
case is a GALLERY import, which leaves it with no protocol and no
skills at all because they are in the other repo. The rule now splits
by which repo was imported.

ledger-and-session-records 1.9 -> 1.10, carrying three things.
The anchor amendment above; ONE SESSION, ONE BUMP -- a session does
not ship two versions of one skill, so everything it decides rides a
single version (Tony's ruling when this amendment and L-296 both
wanted 1.10); and the master plan restamps once per DESIGN BUILD
rather than at "key junctures", which was not countable and so kept
sending the judgment back to Tony.

The Earth exhibit was designed the same evening in a zero-code round
(L-291) and the Sun's chrome closed (L-289). Neither changed a rule
here. Record:
documentation/PREDESIGN_earth_exhibit_20260906.md in the gallery repo.

One obligation this bump cannot discharge from inside the session that
made it. A skill lives in three stores, and the account install is the
copy Claude actually loads; a reinstall is invisible to the running
conversation. So: ledger-and-session-records went to 1.10 at
`50cbd2df`, the session that bumped it had loaded 1.9, and the next
session confirms its loaded copy reads 1.10 before doing ledger work.

Version history: v3.51 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-11 when v3.57
made a fourth entry.)


### Preserved verbatim: v3.29 Technical lessons (now field notes in skills)

- Cache: cache[name]['elements'] (nested dict)
- Reference frames can differ for same object; inclination reveals coordinate system
- Osculating elements must match viewing center (Charon@9)
- Horizons centers: Only numeric IDs work. helio_id vs center_id: opposite directions
- JPL binary IDs: 20XXXXXX (barycenter), 920XXXXXX (primary), 120XXXXXX (secondary). Derive primary from secondary via mass ratio
- Plotly camera: Axis ranges control zoom, not camera distance
- xvfb-run enables headless GUI testing; SystemButtonFace -> gray90 for Linux on a THROWAWAY copy -- the swap is NOT idempotent (26 native gray90 literals in palomas_orrery.py), so never restore-in-place on the deliverable
- Python binary mode (rb/wb) preserves line endings and Unicode; sed can corrupt multi-byte UTF-8
- Position data flows through 5 parallel pipelines in palomas_orrery.py -- ALL must be patched
- Plotly customdata survives JSON extraction; _studio flag survives -- downstream consumers can detect curated plots
- Plotly.js native touch works on mobile/tablet without custom code
- D-pad pan arrows: 2D uses Plotly.relayout on axis ranges, 3D uses camera eye/center shifting
- Stacked bugs: fixing one can reveal a second that was invisible before
- JS: JSON.stringify(undefined).substring() crashes; always guard with || ''
- position: fixed escapes CSS containment; position: absolute stays inside parent
- Plotly 3D annotations go on scene.annotations; 2D on layout.annotations
- Gallery Studio source vs export: source has figure-native values; export has _studio_config overlay
- Horizons step format: {number}{unit} (1m, 5m, 1h, 6h, 1d)
- Encounter resolution: cube scale (dist_km * 4) frames view; curvature scale drives fetch step
- Roche limit is not absolute: tensile strength allows survival inside it
- Celestial sphere in ecliptic frame: unit vectors rotated from equatorial via obliquity about X axis
- Sphere shells render via SHELL_CONFIGS -> build_sphere_shell -> create_info_marker (factory). Inline markers in *_visualization_shells.py are dead code for sphere shells; custom geometry (magnetospheres, rings, belts) routes via CUSTOM_SHELLS and uses the live inline path
- Plotly Scatter3d ignores marker border WIDTH (plotly.js #4118) -- the contrast lever is FILL color, not border. 3D symbol palette is only 8: circle, circle-open, cross, diamond, diamond-open, square, square-open, x
- A swallowed exception in try/except hides render bugs; an undefined variable can drop a marker silently for weeks. Check the console for the caught-error print
- grep -c exits non-zero on a zero count, silently breaking an && chain (the next command never runs while output looks complete) -- run verification greps standalone or join with ;
- GitHub is reachable in-environment: git ls-remote gives branch+HEAD SHA with no auth; raw.githubusercontent.com fetches files byte-exact. The HEAD SHA is the unforgeable current-state token AND the round-trip check -- a matching remote HEAD confirms commit + push + sync at once (project knowledge auto-syncs from the repo as of v3.27)
- The two surviving store failures are honest and visible -- no push, or no sync -- both show as a HEAD mismatch. (v3.26's stale-snapshot + served-ghost failures came from the manual step, retired in v3.27)

v3.55 (September 8, 2026): No rule changed in this document. TWO skill
bumps, taken BEFORE the build they serve rather than inside it.

gallery-assembler 1.2 -> 1.3 (L-304) and provenance-discipline
2.10 -> 2.11 (L-306). The assembler skill gains four field notes from
the 2026-09-07/08 gallery session -- three Plotly 2.35.2 behaviours read
out of the shipped bundle, one viewer lesson that is not Plotly's. The
provenance skill gains A Drawing Approximation Does Not Promote
[CRITICAL].

THE SEQUENCING IS THE POINT, and it is a correction to a habit rather
than to a rule. This protocol already records, twice, that a bump made
mid-build cannot be verified from inside the session that made it: the
session loads the old copy, the reinstall lands invisibly, and the
confirmation has to be written forward as an obligation the NEXT
session discharges. v3.52 did that for gallery-assembler 1.2 and v3.54
for ledger-and-session-records 1.10. Both discharged correctly. But an
obligation that travels is a check deferred, and it only works because
somebody reads the handoff.

Tony asked whether the bump could be taken first. It can, and it is
strictly better: the build session loads 1.3 and 2.11 against a
manifest that says 1.3 and 2.11, and the gate fires on something it can
actually read rather than on a promise. Nothing travels. The obligation
paragraph is absent from this entry for the first time in four
versions, and that absence is the whole of the improvement.

Two bumps in one session is not a violation of ONE SESSION, ONE BUMP.
That rule is per SKILL -- a session does not ship two versions of one
skill. Two different skills ride one protocol entry, which is what this
one is.

THE RULE ADDED TO THE PROVENANCE SKILL, in one sentence: a number typed
into a renderer because the result looked right is not a constant
waiting for a home. Earth's magnetosphere is the founding case -- a half
ellipsoid with typed axes, a conic eccentricity typed at the call site,
and a sweep cap the code itself labels a MODE-5 KNOB, all of them
candidates for promotion into constants_new.py during L-291's
migration. Tony refused it. The rebuild on a cited model is L-305; the
step-3 split that followed is in L-291.

The header stamp and the SHA anchor move with this entry. v3.52 records
that they sat stale for three versions because the correction travelled
into the version history and stopped there.

Version history: v3.52 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

v3.56 (September 10, 2026): No rule changed in this document. TWO skill
bumps, both from closing the Earth exhibit (L-291).

interactive-exhibit 1.0 -> 1.1. Earth step 3 moved the page from one
`EXHIBIT === "<key>"` branch per room to an `EXHIBITS` table, and the
skill still described the branch in four places: the anatomy's switch
and class rows, step 3, and step 7's scene picker. Step 3 also gains
the driver rule the build found by running the resolver -- the body is
the CENTER, and `objects` is whatever the resolver accepts against it --
and step 7 gains a check for an existing card before Studio is opened,
with the order Studio forces. The rename paragraph now points at L-309,
which deferred the rename with its trigger.

ledger-and-session-records 1.10 -> 1.11. A Closing Item Re-homes Its
Loose Ends [QUALITY]: before an item goes DONE, each thing its body
records as not done gets a home in an open item, or is struck with a
reason. Three were riding inside closing items, one behind a pointer to
an item that never mentioned it, and one had already fired -- the
gallery editor's copy defect, recorded inside L-303, hid the first Earth
card from the desktop lobby.

THE CARD IS THE LESSON, and it is Verify Execution, Not Appearance one
layer out. The 2026-09-09 handoff said step 7, the card, had not
started. A card for the exhibit had been in the gallery since that
afternoon, made by copying a static card, and the session never read
the metadata that showed it. A review read it the next morning,
replayed the viewer's Featured rule against it, and predicted what each
screen would show; Tony's eyes then agreed. A handoff's claim about a
step is checked against the artifact that step produces.

Both skills read the same in all three stores before the bump. This
session loaded 1.0 and 1.10, so the obligation travels as usual:
interactive-exhibit went to 1.1 and ledger-and-session-records to 1.11
in patch_L291_15; the next session confirms its loaded copies read 1.1
and 1.11 before exhibit or ledger work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.53 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

v3.57 (September 11, 2026): No rule changed in this document. THREE
skill bumps, taken together at the close of the 2026-09-10 evening
session and BEFORE the builds they serve.

orrery-coding-conventions 1.7 -> 1.8 (L-317), interactive-exhibit
1.1 -> 1.2 (L-316, L-318), safe-file-editing 1.10 -> 1.11 (L-315).

TWICE IN ONE EVENING THE INTERACTIVE LACKED A SOLUTION THE ORRERY
ALREADY HAD, and that is what the first bump is for. The gallery drew
every info marker red, against orange and red shells, because Tony's
two-standards outline rule of May 2026 lived in the code and in
shell_configs.py comments and had never been written into the skill a
marker session loads (L-317). Separately, the orrery declares a marker
angle per shell where one is needed, while the gallery stepped from the
pole and left nine markers on the drawn axis (L-320). Only the first
was a skill gap; Tony ruled the second directly, keeping the gallery's
own steps.

The rule the first case earns is this document's own Context Priority
read from the other end: A CONVENTION THAT IS NOT IN THE SKILL DOES NOT
TRAVEL. The code is not the store a fresh session reads. The session
that drew those markers loaded the skill and could not have known.

interactive-exhibit gains the chrome the phone changed -- the arrow
cluster and its portrait placement, the drawer label -- and two Plotly
rules read out of v2.35.2's own source rather than recalled: a scene
relayout must carry the live camera, because a 3D replot re-applies the
layout's stored copy and a touch rotation never updates it; and a hover
box keeps its pointer only when it fits to one side of its point.

safe-file-editing gains A Guard Must Not Fence What a Generator
Rewrites. Three chained ledger patches refused this session: each was
fingerprinted against the previous one's raw output, while every one of
them told Tony to run ledger_index.py next -- which rewrites the zone
they were hashing. ledger_index.py now holds LF on write, as
skills_index.py already did one file away.

THREE BUMPS IN ONE ENTRY IS NOT A VIOLATION OF ONE SESSION, ONE BUMP.
That rule is per SKILL: a session does not ship two versions of one
skill. Three different skills ride one protocol entry, as two did at
v3.55 and v3.56.

These bumps are taken at the session's close rather than before its
builds, which v3.55 recorded as the better order. The builds they
describe had already happened; taking them now is what makes them
available to the NEXT session. So the obligation travels as usual: this
session loaded 1.7, 1.1 and 1.10, and a reinstall cannot be verified
from inside the session that made it. The next session confirms its
loaded copies read 1.8, 1.2 and 1.11 before doing marker, exhibit or
patch work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.54 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-16 when v3.60
made a fourth entry.)

v3.58 (September 14, 2026): No rule changed in this document. ONE
skill bump, taken as the session's FIRST action, ahead of the build it
serves.

provenance-discipline 2.11 -> 2.12 (L-326). Five rules from the L-321
cross-check round, and one that L-325 parked for this bump.

THE ROUND THAT EARNED THEM SURVIVED BECAUSE ITS LEGS FAILED
DIFFERENTLY, and that is the entry's one idea. Four checkers took the
same three worksheets on Earth's magnetosphere. One had the discipline
and marked three belt-extent rows UNSOURCED, where three open
full-text sources state those figures. One found the sources and lost
every URL in the clipboard. One could not fetch at all and said so
plainly. One found the thing nobody else did and misnamed two of the
three others. No single leg would have got there, and that was luck
rather than design.

Each rule is the shape of one of those failures. A Negative Verdict
Shows Its Search [CRITICAL], because UNSOURCED is the only verdict
pointing at no document anybody can open, so a DISCOVERY row carries
its search log. A Source Names What Was Opened, Not What It Cites
[CRITICAL], because the right URL under the wrong author name is
invisible without a second fetch. A Link Is an Object, Not Text
[QUALITY], with the file the checker exported kept as the record
rather than the paste. Two roster corrections: Gemini's fetching is
TIER-dependent, so L-276's constraint is about the interface and the
tier rather than the vendor, and a checker inside this Project is not
independent for a rerun, because past chats are searchable. And Route
the Effort Tier by Job Type [QUALITY], Tony's ruling of 2026-09-13.

A DERIVED ROW STORES THE FIGURE ITS SOURCES SUPPORT [CRITICAL] is the
sixth, and it is not from the round. It is L-325's Gap, parked on
2026-09-12 on the rule that a skill bump cannot be verified from
inside the session that makes it.

ONE ADDITION THE DRAFT DID NOT ASK FOR, recorded because a later
reader will find it and wonder. The draft's first and fifth notes both
use "DISCOVERY row" as established vocabulary. It was not: the term
was defined in the L-321 worksheet prompt and never travelled into the
skill. So Worksheet Types also gains the [CITATION] / [DISCOVERY]
definitions and the ten-column schema the three worksheets actually
ran, transcribed from the prompt rather than composed. This is v3.57's
lesson in a second store: A CONVENTION THAT IS NOT IN THE SKILL DOES
NOT TRAVEL.

THE ORDERING IS v3.55's, and this is the second entry to use it. The
bump is taken before the build it serves -- L-305 item 7, the citation
job on Earth's belt scalars -- so the stale-skill gate fires on a
matching manifest instead of on a promise carried in a handoff. The
2026-09-13 handoff made it the next session's first action for exactly
that reason, and declined to take it in the session that drafted it,
because a rushed edit to a CRITICAL skill is how a bad rule ships.
That gap earned its keep: the draft's third note was false when
written and was falsified four hours later in the same session.

The obligation still travels, because reinstalling is not something a
session can check on itself. This session loaded 2.11; the next
session confirms its loaded copy reads 2.12 before provenance work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.55 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-16 when v3.61
made a fourth entry.)

v3.59 (September 14, 2026): ONE RULE REWRITTEN, the Register Rule, on
Tony's instruction of the same evening. No skill bumped.

WHAT THE OLD WORDING GOT WRONG. It opened "plain speech is the default"
and then gave the compressed voice a home in this document and in the
skills. Read together, those two sentences describe a shared shorthand
that simply belongs in a different place. Tony's correction: it is not
shared. He cannot read it and Claude can, so it is a channel with one
party on it.

THE ASYMMETRY IS NOW THE RULE'S REASON rather than a footnote to it.
Claude holds the whole session at once and unpacks a compressed phrase
without effort. Tony is living through the session and cannot, and
noticing that a sentence is too dense already costs him the reading.
Compression is therefore free on one side and expensive on the other,
which is why every earlier version of this rule decayed: nothing in
writing a compressed sentence tells the writer it failed.

SUMMARIES ARE NAMED as where it fails, because that is where it failed
on 2026-09-14. A closing list of decisions names each one rather than
stating it, and a list of names is compressed prose wearing bullet
points. The evening produced four of those before Tony said so.

The three checks, the two supporting defaults and the backstop are
unchanged. What changed is the opening, which is the part that has to
carry the rule when a session is moving.

The header stamp and the SHA anchor move with this entry.

Version history: v3.56 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-19 when v3.62
made a fourth entry.)

v3.60 (September 16, 2026): No rule changed in this document. TWO
skill bumps, taken as the session's first action, ahead of the build
they serve.

interactive-exhibit 1.2 -> 1.3 (L-332) and orrery-coding-conventions
1.8 -> 1.9 (L-331).

THE EXHIBIT SKILL WAS FIVE ROUNDS STALE. Version 1.2 was cut on
2026-09-11 and described the rooms' chrome as L-316 round 2 and L-318
rounds 1 and 2 left it. Six more rounds ran on Tony's phone on
2026-09-15/16, each checked before the next was built, and the skill
that fires on any edit to that chrome did not know any of them: the
arrow cross's corner is now one CSS rule; a drawer row has a finger-
sized target and GO ticks an unticked shell; a break inside a sentence
is soft; the portrait phone's text box has no arrow and sits mid-view;
and a phone tap reaches a marker through a second Plotly rule read from
v2.35.2's pick pass. The skill also gains the hover budget suite in its
pre-test step, with the note that the suite does not build the Sun
room -- which is how four Sun hovers missed the move to the i panel
(L-331). A checker passes on what it does not look at.

THE ONE NEW RULE IS TONY'S, and it rides both skills. On 2026-09-16,
reading the Sun room's Galactic Tide hover -- "DECLARED --" at the top,
"Not a measurement." at the bottom -- he said that declared-not-
measured means little to a visitor, and then made it general: "In
general we should avoid compressed language in the hovertext." That is
this document's Register Rule pointed the other way: the Register Rule
governs what Claude writes to Tony; this governs what the plot says to
a visitor, who has been through none of the conversation. It is written
into interactive-exhibit for the gallery's hovers and into
orrery-coding-conventions for the orrery's, because the orrery's hovers
are where it reaches next (L-321), and a convention that is not in the
skill a hover session loads does not travel. The rule changes the
words, not the facts or the caveats; reworded hovers go to Tony first.

THE ORDERING IS v3.55's: the bumps precede L-331's build, so the next
exhibit session's stale-skill gate fires on a matching manifest. The
obligation still travels: this session loaded 1.2 and 1.8, and a
reinstall cannot be verified from inside the session that makes it. The
next session confirms its loaded copies read 1.3 and 1.9 before exhibit
or hover work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.57 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-19 when v3.63
made a fourth entry.)

v3.61 (September 16, 2026): No rule changed in this document. ONE
skill bump, taken ahead of the store work it serves.

provenance-discipline 2.12 -> 2.13 (L-335). L-322 (d), significant
figures, is ruled, and one ruling of four days earlier is withdrawn.

THE PROCEDURE IS THE TEXTBOOK ONE, written down once. Tony asked for
standard methods and named the reference. The skill now says: the
figure count is a declared field, "# Figures:", beside every value, the
way the unit is; a literal is counted by the standard rules; a derived
row keeps the fewest figures of its measured inputs for a product or
quotient and the coarsest decimal place for a sum or difference, with
exact and declared numbers never limiting the result; the arithmetic
runs from the primary inputs at full precision and rounds ONCE, half to
even; and the export is where that rounding happens, carrying the count
beside the value so the gallery formats without guessing.

THE RULING WITHDRAWN IS L-325's, that a derived row stores a rounded
literal so a test can announce when an input moves. Tony withdrew it in
the same message that adopted the procedure, because a rounded literal
at rest is a rounded intermediate for every row that chains from it.
The objection that earned the ruling, sixteen digits copied into a
gallery config, is now answered at the export rather than at rest. The
skill keeps a stub where the rule stood, so a reader who meets the two
literal rows knows why they look the way they do.

WHAT MADE IT URGENT was measured, not recalled. The store holds 27
derived rows and the checker could see 2 of them, because it found
derived rows by a word on a Status line that 25 rows do not carry. It
ran green this session on the 2. The skill also disagreed with itself:
one section said a derived row stays an expression and the withdrawn
one said it stores a literal, and 21 rows followed the first while 2
followed the second. Rule 8 has the checker enumerate by the
"# Derived:" line and name every row it cannot judge.

ONE ADDITION BEYOND THE EIGHT RULES. The new section says the figure
field works "like # Unit:", and the skill had never defined "# Unit:";
L-322 ruling 1 lived only in the ledger. The Status Line gains The Unit
Field. A convention that is not in the skill does not travel -- v3.57's
lesson, a third time.

THE ORDERING IS v3.55's: the bump precedes the Earth-slice walk that
writes the field. The obligation travels: this session loaded 2.12, and
a reinstall cannot be verified from inside the session that makes it.
The next session confirms its loaded copy reads 2.13 before provenance
or store work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.58 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-19 when v3.64
made a fourth entry.)

v3.62 (September 19, 2026): No rule changed in this document. TWO skill
bumps, taken after the build they record rather than before it, which is
the exception to v3.55's ordering and is stated here so it is not read as
a precedent: these rules were LEARNED in the build, and there was nothing
to write before it ran.

interactive-exhibit 1.3 -> 1.4 (L-334) and gallery-cache-builder
1.4 -> 1.5 (L-336, L-216).

WHAT THE EXHIBIT SKILL GAINS is what a room opens on and who may write
the file it is read from. The arrival block is served rather than coded,
and it is the one part of a room's data the page reads directly, so a
change to it reaches a visitor on the push while a change to a shell's
words waits for the cache builder. Every trace belonging to a served
shell now carries that shell's key, and a trace that loses its stamp is
DRAWN rather than hidden, which is why that rule is CRITICAL and why a
check reads every trace the renderers build. Two tools write the served
config and each has an ALLOW list rather than a refusal list. And Tony's
ruling of 2026-09-18 is in it: logic that needs no browser lives in its
own file, his reason -- the size of interactive.html -- first, and the
testability reason second.

WHAT THE BUILDER SKILL GAINS was true long before anyone wrote it down.
A CONFIG CHANGE IS NOT DEPLOYED UNTIL THE CACHE IS REBUILT, and the two
are committed together. On 2026-09-17 the config went out ahead of the
cache and both rooms broke on the live site -- the Sun showing 9 drawer
rows instead of 18 -- while eleven checks passed, because every one of
them read the config or a fixture and none read the file the browser
fetches. The same bump corrects this skill's own claim that the failed
folder swap was "one data point": there have been three, and the
exposure is established rather than unlucky.

THE OBLIGATION TRAVELS, as it always does. This session loaded 1.3 and
1.4, and a reinstall cannot be verified from inside the session that
makes it. The next session confirms its loaded copies read 1.4 and 1.5
before exhibit or cache work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.59 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-20 when
v3.65 made a fourth entry.)

v3.63 (September 19, 2026): No rule changed in this document. ONE
skill bump, taken ahead of the walk it serves, which is v3.55's
ordering.

provenance-discipline 2.13 -> 2.14 (L-322). The READ is written down.

IT HAD BEEN A RULING SINCE 2026-09-11 AND LIVED ONLY IN THE LEDGER.
L-322 ruling (b) said a bare literal's check is a human reading the
source against it, "where critical", and the skill that fires on every
constants session did not carry any of it. This is the same lesson as
v3.57 and v3.61: a convention that is not in the skill does not travel,
and the field the walk is about to write has to be defined before the
walk writes it.

WHAT "CRITICAL" MEANS IS TONY'S, AND IT IS ABOUT ACCESS. Asked on
2026-09-19 what the word meant, he said it is "where your own search
tools cannot read a needed source but I can", and glossed "need" in the
same message: a number is in the store and needs a source. So the split
is not by importance. An unimportant number behind a wall only Tony can
open still goes to him; a load-bearing number Claude can open never
does. Three branches follow -- the builder reads what it can open and
names itself on the row, a row only Tony can open goes to him in a FILE
with the link, where to look and the number to expect, and a source
neither can open fails The Access Standard and is re-homed or removed.
His reading list is his WHOLE share: nothing else in a slice walk asks
him to read a source.

A MODEL'S READ COUNTS, AND THE LINE SAYS SO. Tony confirmed this
directly rather than leaving it to be inferred: the model may read a
source. The fourteen magnetosphere rows already work that way. What
does NOT count is a read reconstructed from training, because the line
then stops the next reader from looking while recording nothing that
was checked -- a `# Source:` over recalled data, one layer out.

THE WORDING WAS APPROVED BEFORE IT WAS CUT. It is his ruling being
written down, so the section was brought to him in full and he answered
four questions about it point by point. Three smaller things ride the
same bump: The Unit Field now points at `constants_tokens.py`, which
owns the token table, the retired list and the "named number" marker;
Rule 8's enumeration names both routes to a derived row, its arithmetic
and its `# Derived:` line, which are not the same set; and the
worksheet schema gains the "Read by" column promised on 2026-09-11 and
missed by 2.13.

THE OBLIGATION TRAVELS, as it always does. This session loaded 2.13,
and a reinstall cannot be verified from inside the session that makes
it. The next session confirms its loaded copy reads 2.14 before any
provenance or store work, and that session is Stage C, the walk itself.

The header stamp and the SHA anchor move with this entry.

Version history: v3.60 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-21 when
v3.66 made a fourth entry.)

v3.64 (September 19, 2026): No rule changed in this document. ONE
skill bump, taken after a review found a rule being decided in the
wrong place.

provenance-discipline 2.14 -> 2.15 (L-342). THE FIGURE RULES ARE
REPAIRED AGAINST THE SOURCE THEY CITE.

WHAT WENT WRONG IS INSTRUCTIVE AND IS NOT A COUNTING ERROR. L-322's
Earth walk met PREM's `3480.0` and had to decide whether that trailing
zero counted. The skill's Rule 2 said it did, full stop. The walk
decided it did not, wrote a reason into that one constant's comment
line -- that a zero in a padded decimal place is the table's formatting
-- and moved on. Both were wrong, and the page the skill cites settles
it: a trailing zero after a decimal point counts WHEN IT FALLS WITHIN
THE SOURCE'S REPORTING RESOLUTION. Rule 2 had dropped four words, which
made it wrong for the page's own example of 1500 m; the walk's
replacement was wrong the other way and, worse, was settled inside a
comment where it read as fact and would have been followed without
being noticed. That is the second failure direction Method Belongs to
the Skill names, and this is what it looks like in practice.

RULE 3 GAINS A SENTENCE IT NEVER HAD: a row may declare fewer figures
than its inputs support when the relation ITSELF is approximate, with
the reason in words on the row. Counting governs how precision flows
through arithmetic and says nothing about a formula that is an
idealisation to begin with. Earth's Hill sphere declared seven figures
by counting and told the reader in its own next sentence to report
three, and the gallery, which formats from the declared count, showed a
visitor 234.6388 Earth radii.

THE ASTM REFERENCE IS DEMOTED TO AN ASIDE, on Tony's ruling. E29 costs
$86, so a rule this project works from could not be opened by anybody
in the loop -- the skill-layer form of a citation nobody read, and a
failure of our own Access Standard. Its scope is conformance with
specification limits, which this store does not have. The reference is
now the open page alone, so every rule can be checked against it by
anybody. Asked whether to adopt the standard verbatim instead of
restating it, the answer is that verbatim would not have helped: what
failed was that nobody could check the restatement against its source
without opening the source.

THE OBLIGATION TRAVELS, as it always does. This session loaded 2.14,
and a reinstall cannot be verified from inside the session that makes
it. The next session confirms its loaded copy reads 2.15 before any
provenance or store work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.61 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-22 when
v3.67 made a fourth entry.)

v3.65 (September 20, 2026): No rule changed in this document. ONE
skill bump, taken AFTER the build it records, which is v3.62's
exception rather than v3.55's ordering: three of these rules were
learned while the build ran and there was nothing to write before it.

gallery-cache-builder 1.5 -> 1.6 (L-216). THE CACHE SWAP STOPS
DEPENDING ON TONY NOTICING.

WHAT LANDED, in the gallery at `a1a516cf`. Each rename inside the swap
is retried for about fifty seconds. A swap that still cannot finish
renames the previous generation back, so the working copy is never left
without a served cache and GitHub Desktop never shows the pile of
deletions. And every run that reaches the swap writes one line to
`data/cache_swap_log.jsonl`, a tracked file OUTSIDE the generation --
which L-216 has said since 2026-08-19 must come first, because a run
whose swap fails strands its own record where `.gitignore` hides it.
The offline suite went from 167 checks to 190, and each of the three
pieces was removed on purpose to confirm the matching checks go red by
name.

THE COUNT IS FIVE, and the two ends of the list are the argument. The
first occurrence, 2026-07-24, was a SCHEDULED run: nobody knew a build
was in flight, the mass deletion was read as routine cleanup, and it
was committed and pushed before being reverted. The human check did not
merely risk failing; it failed once. The last two, both on 2026-09-20,
happened with OneDrive syncing PAUSED, so pausing is not the cure it
looked like. Tony's words are in L-216: "catching the failures depended
on me stopping with the malformed commit lists, but the fix was not
obvious."

TWO RULES IN THE SKILL CAME FROM MISTAKES MADE DURING THE BUILD, and
both are the same shape. A patch script called plain `shutil.rmtree` on
the cache tree and was refused by the read-only attribute OneDrive sets
-- the exact failure `_rmtree_force` was written for, in a docstring
the session had read an hour earlier. And the build manifest described
a folder by a COUNT, "42 published files that serve nothing", written
by an author who had not opened them; they were the only copy of 38
days of run history. Knowledge that lives only inside a function does
not fire, and a count does not say what is there. Both now live in the
skill.

THE MOVE OFF ONEDRIVE IS NOT DECIDED and is not to be pressed. Tony
ruled "do option 1 and take it from there as needed" on 2026-09-20; the
analysis he asked to have recorded, including what a move would need
first, is written into L-216.

THE OBLIGATION TRAVELS, as it always does. This session loaded 1.5, and
a reinstall cannot be verified from inside the session that makes it.
The next session confirms its loaded copy reads 1.6 before cache work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.62 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-23 when
v3.68 made a fourth entry.)

v3.66 (September 21, 2026): No rule changed in this document. ONE
skill bump, taken ahead of the build it serves, which is v3.55's
ordering.

provenance-discipline 2.15 -> 2.16 (L-322). HOW A STATED UNCERTAINTY
DECIDES A FIGURE COUNT IS WRITTEN DOWN.

THE RULE WAS ALREADY THERE, AND IT WAS NOT APPLIED. Rule 3 said a
stated uncertainty decides and counting is the fallback, and the
procedure it was adopted from says to propagate. The C2 design session
missed both and put a choice to Tony between counting digits and two
uncertainty conventions. His answer was "See the Skill on significant
digits." It was method, which Method Belongs to the Skill had already
said. What the skill lacked was HOW -- which uncertainty, how to
propagate it, how to report it, and when it applies -- and the
checker counts only, so the C2 build implements the new text.

THE WORKED CASE. Shue's five coefficient uncertainties propagate to
+/- 0.13 Earth radii at the declared solar wind, which the reference
page's single-number rule reports to tenths: 10.3, where the store had
carried 10.25. In kilometres the same uncertainty supports two
figures, 65,000 km. Two more of Tony's corrections the same day shaped
the design around it: compute with all the digits and round only at
the end, which is Rule 4, and "The single source of truth is
constants_new.py", which put the kilometre and AU figures in the store
rather than in the page.

WHAT IS OURS IS MARKED AS OURS. The page says to report so that the
implied range is close to the measured one. That closeness is measured
on a log scale is this project's choice, and it is written apart from
the page's words with its reason -- 2.14 went wrong by restating a
source with words changed and nobody able to see it.

TWO REVIEWS BEFORE THE CUT. Claude Fable 5.1 reviewed the text in the
C2 manifest twice. The first review found that the propagated figure
is the fit's precision and not the magnetopause's -- real crossings
scatter 1.23 Earth radii -- which became the show-or-cap sentence and,
on Tony's ruling, a scatter line in each hover. The second found that
an earlier form of the ceiling rule would have failed fifteen finished
C1 rows; the rule now fails a row only for claiming more than its
uncertainty supports, and measured over every derived Earth row, none
does.

THE OBLIGATION TRAVELS, as it always does. This session loaded 2.15,
and a reinstall cannot be verified from inside the session that makes
it. The next session confirms its loaded copy reads 2.16 before any
provenance or store work, and that session is the C2 build, from
documentation/BUILD_MANIFEST_L322_C2_magnetosphere_20260920.md.

The header stamp and the SHA anchor move with this entry.

Version history: v3.63 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-25 when
v3.69 made a fourth entry.)

v3.67 (September 22, 2026): No rule changed in this document. ONE
skill bump, the second taken ahead of the C2 build, which is v3.55's
ordering applied twice to one build.

provenance-discipline 2.16 -> 2.17 (L-322). A DISPLAY NEVER CHOOSES A
COUNT, AND THREE STORAGE FORMS ARE WRITTEN DOWN.

THE QUESTION THAT STARTED IT WAS TONY'S. Asked whether Earth's dipole
tilt should print 9.4 or 9.4105, the reviewing session offered a
readability call. Tony, 2026-09-21: "when it comes to a decision,
what is the basis? the basis should be in the skill not arbitrary."
There was none. Rule 7 let a display show fewer figures and said
nothing about when, so every use of it reached the integrator, which
is the failure Method Belongs to the Skill names. Rule 7 is replaced
whole: a display prints the declared count; a number that reads as
too many figures is a finding about the row, fixed under Rule 3 where
it is recorded, never by the page. That takes item 9 -- the
geocorona, LEO's inner edge, the outer belt -- off Tony's decision
list, because each resolves on its row.

THE TILT WAS THE WORKED CASE, AND IT WAS WRONG IN THE STORE. IGRF-13
prints no tilt; it prints the three degree-1 coefficients and says the
pole is computed from them. The stored 9.6 is in no epoch of the
cited source, and the row's drift rate was off by a factor of ten.
Three forms are now in the skill. A whole the source defines from
parts it prints is a derived row over rows for the parts, never a
typed result with its working in a comment. A rate is the derivative
expression, never a difference of two evaluations, because the
difference form takes its count from the largest inputs and not from
the quantities the rate rests on. An angle computed from a pure
number multiplies by the exact row DEG_PER_RAD instead of calling
degrees, because the unit check sees a bare number and refuses the
call -- found only when Opus ran the unit checker on the tilt, which
nobody had done, including the session that had said the checkers
accepted everything the tilt needed.

THE OUTER BELT TAUGHT THE DECLARED CONSTRUCTION. Its peak is typed
4.5 with its L = 4 to 5 band in prose, which When the source gives a
range already did not allow. Making it an expression over two
one-figure band rows met three rules at once: Rule 2 says a declared
pick is exact, the checker counts an expression from its measured
inputs, and the export rounds to the count -- and measured, that
exported 4.0 for the gallery while the orrery drew 4.5 from the
float, two consumers drawing two rings. Rule 2 now names a declared
construction: exact as a rule, accepted by the checker only on a row
whose status begins declared, served unrounded so every consumer
draws the same value, and shown to the visitor as the range and the
rule rather than as a measurement.

EACH ROUND WAS TESTED BEFORE THE NEXT. Five documents on 2026-09-21,
by Claude Fable 5.1 and Claude Opus 5 with one round reviewed by GPT
6, and each one's proposals were run through the figures walker, the
unit checker and the export on a throwaway copy of the store before
the next was written. Three of Fable's own proposals failed those
runs and were corrected in the next revision: a row that was at once
an expression over measured rows and exact, a rate counted at two
figures where the sum inside it carries three, and a function the
checkers do not know. The reach of the new Rule 7 was enumerated
before it was adopted, as The Braid requires: the gallery's Earth
room gains no failure, and the orrery's Earth hovers carry 47 format
sites on 35 lines, named by line in the rev2 addendum, of which four
come into C2 and the rest are one ledger class with no automated
coverage, stated as such so a closed slice is not read as covering
them.

THE OBLIGATION TRAVELS, as it always does. The session that cut this
bump had 2.15 mounted, the protocol in its context having refreshed
to 2.16 mid-session, which is the note owed to Stale Skill = Stop
since the C2 manifest; it worked from the repo copy at 1f6e55a9 and
said so. The next session confirms its loaded copy reads 2.17 before
any provenance or store work, and that session is the C2 build, from
documentation/BUILD_MANIFEST_L322_C2_magnetosphere_20260920.md with
its section 17.

The header stamp and the SHA anchor move with this entry.

Version history: v3.64 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-27 when
v3.70 made a fourth entry.)

v3.68 (September 23, 2026): No rule changed in this document. ONE
skill bump, taken ahead of the build it serves, which is v3.55's
ordering.

provenance-discipline 2.17 -> 2.18 (L-322). WHERE A DRAWING NUMBER
LIVES, AND HOW AN EXACT NUMBER PRINTS.

THREE KINDS OF DRAWING NUMBER ARE TONY'S RULING. A physical value, such
as a size, an edge or a cut angle, lives in constants_new.py, sourced
or declared. A value chosen by eye does not promote, and is replaced as
the braid reaches it, published rooms first. A rendering setting, such
as opacity, point count, colour, marker or font, stays in the drawing
code. Tony, 2026-09-22: "these are defined in the code not in
constants new." The skill had contradicted itself on this for two
versions, one section keeping opacity and point count in the drawing
code and another listing them as stored. The test between the kinds is
whether changing the number moves where something is drawn. Earth's
belt thickness was the case that needed it: it looks like a setting,
it moves where the rings sit, and with no source it is replaced by the
belts' served edges.

THE EXACT ROW CAME FROM A QUESTION NOBODY COULD ANSWER. The Stage D
manifest asked how many figures Earth's obliquity should print. It is
exact, because Horizons defines its ecliptic frame by it, and Rule 7
said nothing about exact rows. Measured, the gallery printed every
exact row by a width chosen at each call site. Claude Fable 5.1's
answer: store a definition in the form it is printed, 84381.448
arcseconds, and print its own digits. Claude Opus 5.5 added the print
count as a field on the row, because a Python literal cannot tell a
meant trailing zero from a typing habit: counted from the literal, a
floor chosen as 200 km would print as 200.0.

THE CONVERSION ROW CAME FROM A CHECK THAT PASSED WHILE WRONG. Fable
ran the unit checker on the draft rotation-period row, written with a
bare divide-by-3600, and it failed: the checker converts units by
itself and found 0.0066 hours against 23.93 stored. The figures checker
passed the same row, so one checker alone looked green. A conversion is
now an exact row with its own unit.

THE MIDPOINT BECAME THE DEFAULT ON TONY'S READING. Asked where the
magnetotail's flare should end inside its sourced 100 to 120 Earth
radii, Tony said he thought the midpoint was already the skill's rule.
It was the practice in every case and not written anywhere. It is
written now: the midpoint, unless the row states a reason for an end.

THE OBLIGATION TRAVELS, as it always does. This session loaded 2.17,
and a reinstall cannot be verified from inside the session that makes
it. The next session confirms its loaded copy reads 2.18 before any
provenance or constants_new.py work, and that session is the Stage D
build, from documentation/BUILD_MANIFEST_L322_D_earth_pole_20260922.md
revision 2, with Fable's review filed beside it.

The header stamp and the SHA anchor move with this entry.

Version history: v3.65 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-28 when
v3.71 made a fourth entry.)

v3.69 (September 25, 2026): No rule changed in this document. ONE
skill bump, taken ahead of the build that will next read the rule it
touches.

provenance-discipline 2.18 -> 2.19 (L-322). A WORKED EXAMPLE THAT HAD
GONE STALE IS REPLACED.

WHAT WAS WRONG. Rule 7's exact row gave Earth's obliquity as its
example: it "prints 23.439291 degrees". That was written on the
morning of 2026-09-23. Later that day the Stage D manifest's revision 3
changed the axis hover to print the tilt of date, worked out from the
pole Horizons serves, and D6 and D7 built it. Since then no display
prints the obliquity; its row is only the angle that defines the
ecliptic frame. The example described a hover that no longer exists.

HOW IT WAS FOUND. Two handoffs carried it as a ledger class, the
second without re-checking it. Tony asked what "stale" meant, and then
two questions: were the consumers of the obliquity using a correct
number, and should the skill change now so it is not forgotten. The
consumers were checked in the orrery, in the export and in the
gallery's served cache: all carry 23.439291111 degrees, and all use it
to turn equatorial directions into Horizons' ecliptic frame, never as
Earth's tilt and never printed. Nothing on screen was wrong.

THE NEW EXAMPLE is the gallery's magnetopause hover, which prints the
exact row EARTH_MAGNETOPAUSE_CUT_ANGLE_DEG today with a width chosen at
its call site, the thing the rule forbids. The obliquity stays in the
text as the case of an exact row no display prints, which carries no
print count.

WHY NOW. Tony: update it now so it is not forgotten. The next two
Stage D sessions both reach this rule: gallery patch 3 edits the Earth
room's hovers, where the cut angle is printed, and manifest section 6
builds the print-count field itself. A stale example in a skill that
loads every session is followed without being noticed.

THE OBLIGATION TRAVELS, as it always does. This session loaded 2.18,
and a reinstall cannot be verified from inside the session that makes
it. The next session confirms its loaded copy reads 2.19 before any
provenance or constants_new.py work, and that session is gallery patch
3, from documentation/HANDOFF_L322_D_orrery_magnetosphere_built_20260925.md.

The header stamp and the SHA anchor move with this entry.

Version history: v3.66 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-28 when
v3.72 made a fourth entry.)

v3.70 (September 27, 2026): No rule changed in this document. ONE
skill bump, provenance-discipline 2.19 -> 2.20 (L-322). WHERE A
TRAILING ".0" COMES FROM IS WRITTEN DOWN.

WHAT PROMPTED IT. The session that opened the Stage D print-count
build, manifest section 6, settled the print counts of the seven
printed exact rows from what each row's own comment says it was chosen
with: the declared solar wind pressure prints "2 nPa" because Shue's
paper uses 2 nPa, not "2.0". Tony confirmed that, and asked that the
claim behind it be checked and put in the skill: that the trailing
zero in a value like 2.0 comes from Python, not from significant
figures.

WHAT THE CHECK FOUND. Checked by running Python 3 and Node. The claim
holds, by three routes rather than one. Python needs a decimal point to
make a number a float, so rows are typed 200.0, and the stored float
keeps no record of how it was typed. Python's division always returns
a float, so 4 / 2 is 2.0. And a float printed without a format,
including by json.dumps into constants_export.json, always shows ".0".
The gallery's "2.0 nPa" turned out to be a fourth case: the page's own
toFixed(1), applied to a value JavaScript had read as plain 2.

WHAT THE SKILL NOW SAYS. Rule 2 gains one paragraph naming the three
routes and what follows from them: a row's figure count is never read
from its literal, its printed form or its exported form, which is why
the count and an exact row's print count are both fields. A choice
that really was made to a trailing zero says so on its # Declared:
line.

RULE 7'S EXACT ROW MATCHES THE CODE THAT BUILDS IT, orrery patch D15,
built the same session. The print count is read only directly after
"exact --". A declared construction prints the digits of the value its
rule gives, so the outer belt's midpoint of 4 and 5 prints 4.5. The
checker refuses a count with more digits than the number has, one too
small to write it in full, and anything but 1 on a zero. And
exact_rows_report.py --check fails the maintenance run while a printed
exact row is not printed by its count. The second refusal and the
declared construction's count were Claude's additions while building
D15; Tony approved both on 2026-09-27, on the condition that the code,
the provenance rules and the significant-figure rules all agree.

THE OBLIGATION TRAVELS, as it always does. This session loaded 2.19,
and a reinstall cannot be verified from inside the session that makes
it. The next session confirms its loaded copy reads 2.20 before any
provenance or constants_new.py work. That session is gallery patch 4,
the gallery half of section 6.

The header stamp and the SHA anchor move with this entry.

Version history: v3.67 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-28 when
v3.73 made a fourth entry.)

v3.71 (September 28, 2026): No rule changed in this document. ONE
skill bump, provenance-discipline 2.20 -> 2.21 (L-322). A SUM SCALED
BY AN EXACT NUMBER KEEPS ITS DECIMAL PLACE.

WHAT PROMPTED IT. Settling the Sun room's chromosphere hover, which
printed its radius as 1.002874802357338 solar radii. The top of the
chromosphere is the Sun's radius, 695,700 km, exact by the IAU's
definition, plus a depth Carroll & Ostlie give as about 2,000 km, one
figure. The sum is good to thousands of kilometres, 698,000 km. Divided
by the exact solar radius, the counting rule as written gave 1.00:
three figures, an implied error of about 3,500 km on a 2,000 km layer.
Written the other way, 1 + 2,000 / 695,700, the same rule gave 1.003,
and the unit check forced the coarser form. And the export rounds each
row to its count, so at 1.00 the chromosphere would have been drawn on
the photosphere, erasing the 2,000 km hairline ruled on 2026-08-16.

WHAT THE SKILL NOW SAYS. Rule 3 gains one paragraph: a sum or
difference, scaled by an exact row, keeps its decimal place carried
through the scaling, not its figure count. 1,000 km is 0.0014 solar
radii, nearest the thousandths, so the chromosphere prints 1.003. The
reference page, Wikipedia's Significant figures, names this as the
unit-conversion exception to its multiplication guideline: 8 inches
becomes 20. cm, not 20 cm. A single measured value scaled by an exact
row is deliberately left under the fewest-figures rule for now. Rule 1
gains the form that carries it, the ceiling says a converted place is
not an implied uncertainty, and Rule 8 specifies the checker, which is
built with the chromosphere rows.

WHO DECIDED. Claude Fable 5.1 recommended the rule; Tony ruled for it
on 2026-09-28. Claude Opus 5.5 checked the reference and the numbers
the same day and added the scope sentence, which Tony confirmed.

THE OBLIGATION TRAVELS. This bump was written in Fable's session and
lands from this one, which had already shipped 2.20. The next session
confirms its loaded copy reads 2.21 before any provenance or
constants_new.py work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.68 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-09-30 when
v3.74 made a fourth entry.)

v3.72 (September 28, 2026): No rule changed in this document. TWO
skill bumps, one version each, for one ruling (L-345):
provenance-discipline 2.21 -> 2.22 and interactive-exhibit 1.4 -> 1.5.
A VALUE IN ANOTHER UNIT IS COMPUTED, NEVER STORED.

WHAT PROMPTED IT. Planning the Sun room's chromosphere hover. Served
from its own kilometre row, the kilometre line would read 698,000 km,
but the page works out the AU by dividing the kilometre figure it is
served, and the served figure is already rounded: 0.00467 AU, where
the full digits give 0.00466. That was ledger item L-345's open
question -- a second row per unit, or the export doing the
conversion. And constants_new.py already held 13 rows that were
another row in a different unit, each stating its own precision a
second time.

TONY'S RULING, 2026-09-28: "follow the single source of truth
principle. use the single best source for the store with provenance.
compute all conversions instead of duplicating. we should build this
architecture now. add to the skill if clarification is needed." Then,
on the count rule, after Claude Fable 5.1's review: "confirmed as
recommended", as the skill's method rather than his judgment.

WHAT THE SKILLS NOW SAY. provenance-discipline Rule 3 gains the rule
and replaces 2.21's "for now" sentence: each quantity is one row, in
the unit its best source gives it; its value in any other unit is
worked out from the row's full digits and rounded once, and its count
comes from the source row alone -- the source's uncertainty scaled by
the exact factor, then the Report test's place. The chromosphere
keeps 1.003 solar radii and 0.00466 AU; the bow shock's 13.5 Earth
radii becomes 86,000 km, two figures, because its last figure is
worth 638 km. Rule 8's checker paragraph is widened to match.
interactive-exhibit gains one rule: a hover prints a unit it is
served and never converts a served number to print it.

ONE WORDING CORRECTION to Fable's text, recorded in the skill. It said
"the power of ten nearest that scaled uncertainty"; its own worked
numbers and the Report test it names compare the uncertainty with
half a unit in each place. Read literally, the bow shock's AU would
have kept three figures, against the ruling's own table.

THE BUILD. Orrery patch D19 carries the mechanism with these bumps:
constants_rows.conversions() and the export's "in" field, schema 6,
with test_constants_export.py re-computing every served conversion
and holding eight worked cases. D20 retires the 13 conversion rows;
one gallery patch then prints from "in".

THE OBLIGATION TRAVELS. This session loaded 2.21 and 1.4. The next
session confirms its loaded copies read provenance-discipline 2.22 and
interactive-exhibit 1.5 before any provenance, constants_new.py or
exhibit work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.69 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-01 when
v3.75 made a fourth entry.)

v3.73 (September 28, 2026): No rule changed in this document. TWO
skill bumps, one version each, for one design build (L-345, patch
D20): ledger-and-session-records 1.11 -> 1.12 and interactive-exhibit
1.5 -> 1.6.

WHAT PROMPTED IT. Patch D20 finished L-345: the fifteen rows in
constants_new.py that were another row in a different unit became
names computed from that row, marked "# Conversion: of <ROW>", with no
count, status or source of their own, and test_derived_figures.py now
names any row shaped like a conversion that is not marked. It was
shown failing on the real store before it was trusted. The same patch
moved the orrery's crust to Earth's mean radius, in the words Tony
approved on 2026-09-28, and restamped the master plan to v34.

LEDGER-AND-SESSION-RECORDS 1.12, The Document Stack. The master plan
is ONE document at two zooms: an executive summary at the top, and the
body, with the critical path kept inside it as Section 5a. The summary
is rewritten at every restamp. Tony's ruling of 2026-09-28: "i think we
should integrate these reports. the summary as an executive summary.
the body should keep its critical path section." The two companion
files had not moved since August while the plan went from v21 to v33
(L-333, L-362); they are retired as dated records.

INTERACTIVE-EXHIBIT 1.6, three rules under Provenance is part of the
build, each describing what the L-345 gallery patch built. Where
cutting a served AU to three figures would round a tie, the served
digits print in full and the hover check names the case (Tony's ruling
of 2026-09-28; the inner core's 0.000008165 AU). The mirror writes a
slot measured in another unit from its row's "in". And a shell may
serve a radius_note, a sentence under its radius line, as the crust
does.

THE OBLIGATION TRAVELS. This session loaded 1.11 and 1.5. The next
session confirms its loaded copies read ledger-and-session-records
1.12 and interactive-exhibit 1.6 before any ledger, handoff or exhibit
work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.70 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-01 when
v3.76 made a fourth entry.)

v3.74 (September 30, 2026): No rule changed in this document. ONE
skill bump, ledger-and-session-records 1.12 -> 1.13 (L-396). TONY'S
PAGE: WHERE WE ARE.

WHAT PROMPTED IT. Tony, 2026-09-30: "i struggle to keep the big
picture. it's the old dilemma of loosing the forest for the trees."
The master plan's summary and critical path had been tried for that
and had not really helped: both are written for the work, and both
move only at design builds. He asked for one running document he can
read at the end of every turn and every session, practical both to
write and to read. Then he asked for the parts changed this session
and the immediate next steps to be marked, because "attention is a
human limitation", and for bullets in place of paragraphs.

WHAT THE SKILL NOW SAYS. The Document Stack gains Where We Are:
documentation/WHERE_WE_ARE.md, one file rewritten in place and
updated inside every session's ledger patch. It has a fixed shape: a
Read This First box, the road from start to goal, right now, the next
three steps, and what waits on Tony. This session's changes are
marked, the must-reads are in italics, and the marks are cleared at
each update. And a turn that changes the picture ends with two or
three bullets under "Where this leaves us". Nothing checks the page
yet; the candidate check is recorded on L-396.

THE SAME SESSION (2026-09-29 and 30) brought three strands of work
together and recorded Tony's order of work: the Solar System room's
second half first, then the Sun's numbers, then the room becomes the
website's home page. After that, the orrery's other objects come to
the website from its own object list, checked against JPL Horizons
(L-363, L-395; master plan v35).

THE OBLIGATION TRAVELS. This session loaded 1.12. The next session
confirms its loaded copy reads 1.13 before any ledger, handoff or
session-record work -- which every session does at its end.

The header stamp and the SHA anchor move with this entry.

Version history: v3.71 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-02 when
v3.77 made a fourth entry.)

v3.75 (October 1, 2026): No rule changed in this document. TWO
skill bumps, one version each, for one build (L-398):
provenance-discipline 2.22 -> 2.23 and interactive-exhibit 1.6 -> 1.7.
A COMPUTED DISTANCE PRINTS WHAT ITS ERRORS EARN.

WHAT PROMPTED IT. Tony's question on 2026-10-01 about the Solar System
room: "does Horizons serve the distance to pluto with 9 significant
digits?" It did not. The room's figures came from how closely the page
reproduces Horizons, not from how well JPL knows where the planet is,
and Pluto printed ten figures where JPL's own report says several
thousand kilometres.

WHAT THE SKILLS NOW SAY. provenance-discipline gains A Computed
Position Prints What Its Errors Earn: a distance worked out at display
time prints to the Report test's place for the LARGER of the measured
drift and the source's own accuracy (Tony: "use whichever is larger").
Its second half is the case the source forced: an accuracy stated only
in words is stored as the place those words report to, the place the
Report test gives for every value the words can mean, the coarser where
they could mean two, and never as a number the source does not print.
JPL's 2014 report gives 1 km, 100 km and 10,000 km for its three groups.
interactive-exhibit records the rooms section of objects_config.json
and the words a drawer row may carry, the "position_accuracy" link
and Tony's sentence for a body with none, and the second file moved
out of interactive.html.

ONE PLACE COARSER THAN THE PLAN. The session plan said the place the
words name, thousands for "several thousand". Every value those words
allow reports to ten-thousands, so that is what the rule gives. Tony
confirmed it as recommended on 2026-10-01.

THE BUILD. Orrery patch patch_L398_1 adds the three rows to
constants_new.py; gallery patch patch_L398_2 links nine bodies to them
and prints by them, with a new gating check.

THE OBLIGATION TRAVELS. This session loaded 2.22 and 1.6. The next
session confirms its loaded copies read provenance-discipline 2.23 and
interactive-exhibit 1.7 before any provenance, constants_new.py or
exhibit work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.72 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-02 when
v3.78 made a fourth entry.)

v3.76 (October 1, 2026): No rule changed in this document. TWO
skill bumps, one version each, for one build (L-395):
provenance-discipline 2.23 -> 2.24 and interactive-exhibit 1.7 -> 1.8.
THE ORRERY'S OBJECT LIST FEEDS THE WEBSITE.

WHAT PROMPTED IT. The Solar System room's info panel had no description
and no NASA link, and the website's object facts were typed by hand
from the orrery's list. Tony's rulings of 2026-10-01: the website keeps
copies written by a tool and checked (the constants pattern); each
served entry gains a 'key' spelled as the website's slug; one
description and one link per object, cleaned in the orrery; and
"simple errors such as the Apophis naming discrepancy should be fixed
and reported."

WHAT THE SKILLS NOW SAY. provenance-discipline gains A Simple Error a
Check Finds Is Fixed and Reported: what counts as simple, that the fix
rides the same patch and is named, what comes to Tony instead, how a
number in a served description is sourced or removed, and how this
sits beside The Braid. interactive-exhibit records that a body's name,
Horizons id, description and link on the website are copies written by
tools/mirror_objects.py, and what the room's panel shows.

THE BUILD. Orrery patch_L395_1 adds the key, export_objects.py and its
check; gallery patch_L395_2 adds the pull, the mirror and its suite,
and the panel's words and link.

THE OBLIGATION TRAVELS. This session loaded 2.23 and 1.7. The next
session confirms its loaded copies read provenance-discipline 2.24 and
interactive-exhibit 1.8 before any provenance or exhibit work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.73 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-02 when
v3.79 made a fourth entry.)

v3.77 (October 2, 2026): No rule changed in this document. TWO
skill bumps, one version each, for one session (L-405):
interactive-exhibit 1.8 -> 1.9 and ledger-and-session-records 1.13 ->
1.14. THE SKILLS CATCH UP WITH THE SESSION'S TWO BUILDS.

WHAT PROMPTED IT. The session made the Exhibit Store Editor list every
room (L-404) and built the Solar System room's drawer (L-363 step 3b).
Tony then asked to sort what the session did into method already in
the skills, method that needed a skill, and drawing decisions and
judgement -- and, the review done, to "take care of the skills now and
the numbers in the next session."

WHAT THE SKILLS NOW SAY. interactive-exhibit corrects its sentence that
every reader of objects_config.json ignores the "rooms" section; says
what the store writer may change in a room that is not one body, and
that the editor lists rooms from both places a room can live; records
the Solar System room's drawer as the shared drawer with four
additions, and Tony's framing ruling of 2026-10-02 -- where each body
is now, plus 20%; and gives step 4 the headless test recipe, now filed
in the gallery's tools/headless/. ledger-and-session-records gains A
Wrong Sentence in a Skill: Bump Now, or Carry It. The test is what a
session would do if it followed the sentence: something wrong means
correct it now, nothing different means carry it on the ledger to the
next version.

JUDGEMENT KEPT OUT OF THE SKILLS. Five calls Claude made inside the
drawer build were put to Tony as his, and he confirmed them. They are
recorded as his rulings on L-363, not written as method.

THE OBLIGATION TRAVELS. This session loaded 1.8 and 1.13. The next
session confirms its loaded copies read interactive-exhibit 1.9 and
ledger-and-session-records 1.14 before any exhibit, ledger, handoff or
session-record work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.74 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-04 when
v3.80 made a fourth entry.)

v3.78 (October 2, 2026): No rule changed in this document. ONE
skill bump, one version (L-406): interactive-exhibit 1.9 -> 1.10.
THE GALACTIC TIDE IS DRAWN IN THE GALAXY'S PLANE.

WHAT PROMPTED IT. Sorting the Sun room's 43 unlinked numbers (L-371)
found the galactic tide's words saying its bodies are thinned near the
galaxy's plane while the drawing thinned them near the ecliptic. Tony's
ruling of 2026-10-02: fix it now, as a drawing choice made more
correct. The source then showed the pattern was wrong too: comets the
tide sends in avoid the galaxy's plane AND its poles. Tony confirmed
drawing both, and drawing the tide between the outer Oort cloud's two
stored edges instead of a typed 50,000 AU.

WHAT THE SKILL NOW SAYS. Asked whether the skills cover how a feature's
hover, info panel and drawing are written, the answer was that the
hover and the drawing were covered and the info link was not: Tony's
rule lived only on L-265. interactive-exhibit 1.10 writes it down -- a
NASA page where one is specific to the feature, otherwise English
Wikipedia, the corona the one named exception.

THE BUILD. Orrery patch_L406_1 adds the galactic pole of J2000 to
constants_new.py, gives the pole matrix its own function, and redraws
the orrery's tide; gallery patch_L406_2 redraws the website's tide in
Tony's approved words and corrects the check that measured the
ecliptic under the galactic plane's name.

THE OBLIGATION TRAVELS. This session loaded 1.9. The next session
confirms its loaded copy reads interactive-exhibit 1.10 before any
exhibit work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.75 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-05 when
v3.81 made a fourth entry.)

v3.79 (October 2, 2026): No rule changed in this document. TWO
skill bumps, one version each (L-407): earth-system-pipeline 1.1 ->
1.2 and provenance-discipline 2.24 -> 2.25. A SKILL'S HEADER IS READ
AS YAML.

WHAT PROMPTED IT. Settings refused interactive-exhibit 1.10 with
"malformed YAML frontmatter": patch_L406_1 had put new fires_when words
on a line of their own; patch_L406_3, pushed at 81e19ef, put them back
on one line, still 1.10. skills_index.py had read the same header by its
own looser rules and built the manifest without complaint, and as a
generator its exit code did not count, so the maintenance run passed 19
of 19 on a skill that could not be installed. Tony's word, 2026-10-02:
do L-407 now.

WHAT CHANGED. skills_index.py reads every header as YAML, with PyYAML
where installed and built-in rules otherwise, names which, and fails on
a header YAML refuses, one with no name or description as text, or a
value YAML silently cuts short at " #". orrery_maintenance_run.py runs
it with --check as the checker Skill headers. The check found two more:
earth-system-pipeline's description held ": ", which YAML refuses; and
provenance-discipline's held "# Source:", so YAML read only its first
200 characters, and the installed skill has been chosen by that cut
description. Both descriptions are now quoted. No rule in any skill
changed.

THE OBLIGATION TRAVELS. This session loaded interactive-exhibit 1.9,
earth-system-pipeline 1.1 and provenance-discipline 2.24. The next
session confirms its loaded copies read 1.10, 1.2 and 2.25, and that
provenance-discipline's description no longer ends at "adding or
reviewing".

The header stamp and the SHA anchor move with this entry.

Version history: v3.76 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-05 when
v3.82 made a fourth entry.)

v3.80 (October 4, 2026): No rule changed in this document. ONE
skill bump, one version (L-415): safe-file-editing 1.11 -> 1.12. A
PATCH WRITES LF AND SAYS SO.

WHAT PROMPTED IT. A ledger patch's test notes said a CRLF copy of the
ledger kept its CRLF. Tony: "why do we leave windows line endings
uncorrected. I thought the rule was to convert to lf when found and
report." The skill said both: Fix In Passing lists CRLF as a violation
to fix, while Line Endings Are Not Content and Compare Content, Not
Bytes said to write each file back in the style found, because
flipping the endings shows every line changed.

WHAT THE TEST SHOWED. Under `* text=auto eol=lf`, which both repos
carry, that reason is false: a CRLF working copy shows as modified with
nothing inside it, and writing it LF clears the mark. The reason holds
only for a file committed CRLF before the rule existed; 22 such files
remain, named on L-133.

WHAT THE SKILL NOW SAYS. A patch writes LF and reports a file that
arrived CRLF. A file committed CRLF keeps its endings, is named, and
waits for L-133's one-commit sweep. Patches and generators now follow
the same convention.

THE OBLIGATION TRAVELS. This session loaded 1.11. The next session
confirms its loaded copy reads safe-file-editing 1.12 before any patch
work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.77 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-06 when
v3.83 made a fourth entry.)

v3.81 (October 5, 2026): No rule changed in this document. SIX
skill bumps, one version each (L-418): provenance-discipline 2.25 ->
2.26, interactive-exhibit 1.10 -> 1.11, safe-file-editing 1.12 ->
1.13, orrery-coding-conventions 1.9 -> 1.10,
ledger-and-session-records 1.14 -> 1.15 and gallery-cache-builder 1.6
-> 1.7. A LONG SKILL OPENS WITH ITS CONTENTS.

WHAT PROMPTED IT. A Claude Sonnet 5.5 session checked the skills
against Anthropic's documented limits. All eleven pass the hard rules,
which skills_index.py --check now enforces (L-417). Five are over
Anthropic's 500-line guideline, provenance-discipline almost six times.
Measured here: a plain read of a file that long shows its start and its
end and leaves out the middle, and provenance-discipline's first 423
lines were version history, so a plain read showed the history and the
field notes and none of the rules. Tony asked whether a contents
section would help, and that the sections be arranged so more of them
are read whole; then that all five be done, and gallery-cache-builder
with them, which is under 500 lines but long enough to be cut the same
way.

WHAT CHANGED. Each of the six opens with a contents list of its
headings, and skills_index.py --check fails a skill over 500 lines that
has none, and any skill whose list and headings disagree. Version
history older than three entries moved, word for word, to
documentation/SKILL_HISTORIES.md. provenance-discipline's sections are
ordered critical, then quality, then untiered, then its two long
procedures, then the field notes; every section's text was checked
unchanged. One rule is new, in ledger-and-session-records: a skill
keeps three version entries, and a long skill keeps its contents list
true. No other skill's rules changed.

THE OBLIGATION TRAVELS. This session's loaded copies were the versions
before these. The next session confirms its loaded copies read
provenance-discipline 2.26, interactive-exhibit 1.11, safe-file-editing
1.13, orrery-coding-conventions 1.10, ledger-and-session-records 1.15
and gallery-cache-builder 1.7, and that each opens with its contents.

STILL OPEN. Moving provenance-discipline's two long procedures into
reference files loaded only when needed is recorded on L-418, not
scheduled.

The header stamp and the SHA anchor move with this entry.

Version history: v3.78 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-06 when
v3.84 made a fourth entry.)

v3.82 (October 5, 2026): No rule changed in this document. ONE
skill bump, one version (L-419): ledger-and-session-records 1.15 ->
1.16. A PATCH NEVER REFUSES TONY'S NOTES.

WHAT PROMPTED IT. The session's closing patch, patch_L413_3, guarded
documentation/WHERE_WE_ARE.md by a fingerprint of the whole file and
refused: Tony had marked two lines "-- done" and dated the header.
Tony: "i though annotations would not be refused." His rule of
2026-10-03 had said exactly that, but it lived only in one earlier
patch's code, so a later session did not have it. Asked whether it goes
into the skill now or later: "yes because I am using our handoffs or
the where we are as run records."

WHAT CHANGED. ledger-and-session-records, under Where We Are: a patch
checks Where We Are, a handoff or the ledger only at the lines it
edits, never by a whole-file fingerprint; a rewrite of Where We Are
first copies every line Tony changed into the session's handoff and
prints them. patch_L413_4 is the worked example. Its v1.13 entry moved
to documentation/SKILL_HISTORIES.md, by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
ledger-and-session-records 1.16, along with the five other skills
v3.81 named.

The header stamp and the SHA anchor move with this entry.

Version history: v3.79 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-07 when
v3.85 made a fourth entry.)

v3.83 (October 6, 2026): No rule changed in this document. ONE
skill bump, one version (L-027): agentic-pre-test 1.2 -> 1.3. THE
PRE-TEST RUNS THE FILE AS IT IS.

WHAT PROMPTED IT. A session reported that the maintenance run's Reset
completeness check fails in the sandbox because it needs a screen
colour only Windows has. Tony: "We should not have any windows only
requirements. This is a cross platform project." The file history
showed it was a regression, not the starting state: Tony's commit of
2026-01-09 had replaced the Windows-only Tk colour name
SystemButtonFace with gray90, and commit ec333df of 2026-06-12 swapped
all 26 back -- the reverse of the pre-test's own colour swap, applied
to the real file. Since then the orrery's window could not open on
Linux, and every headless run passed because the test swapped the
colour out of its copy first.

WHAT CHANGED. patch_L027_1 names the colour once in palomas_orrery.py,
PANEL_BG = 'gray90', at all 23 sites. agentic-pre-test 1.3 drops the
swap: the headless run uses an unedited copy, and an error naming
something only one system has is a finding to fix, never to swap past.
Its throwaway rule keeps its place, with the founding case as the
history shows it. Tony, on the colour: "Confirmed as recommended. And
should we improve the skill also?"

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
agentic-pre-test 1.3 before any pre-test.

The header stamp and the SHA anchor move with this entry.

Version history: v3.80 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-08 when
v3.86 made a fourth entry.)

v3.84 (October 6, 2026): No rule changed in this document. ONE
skill bump, one version (L-421): interactive-exhibit 1.11 -> 1.12. A
FACT ABOUT A FEATURE IS SERVED, NOT TYPED.

WHAT PROMPTED IT. Building Earth's website patch, Claude told Tony the
skill already required the inner belt's word "protons" to be served.
It did not: it required served numbers, and let page text carry its
source in the page. Tony: "I thought the only source of truth is the
constants py and the objects list ... not from the code." Asked then
where the info panel's facts are stored, a search of both rooms found
17 facts typed in code. Tony ruled them part of finishing the Earth and
Sun slices, "the work is here", not backlog.

WHAT CHANGED. interactive-exhibit, under Provenance is part of the
build: code may type only sentences about the picture; a fact about
nature, about a paper, or a source is served on its feature's row and
printed as given. Its v1.9 entry moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule. The 17 are
listed in documentation/MANIFEST_L421_typed_facts_20261006.md, for a
fresh session to build.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
interactive-exhibit 1.12 before any exhibit work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.81 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-09 when
v3.87 made a fourth entry.)

v3.85 (October 7, 2026): No rule changed in this document. ONE
skill bump, one version (L-422): ledger-and-session-records 1.16 ->
1.17. TONY'S PAGE IS EDITED BY SECTION, AND ITS END IS HIS.

WHAT PROMPTED IT. The Fable 5.1 ledger sweep of October 4 to 7 read
Where We Are and found the same facts in four sections, and found that
a closing patch built before a parallel session had rewritten the page
whole and erased that session's lines. Tony then said how he uses the
page: "I use the where we are to record the run record and rename it
with a time stamp." His timestamped copies hold the patch output and
his verdict beside each test line -- the primary record of his rulings.

WHAT CHANGED. ledger-and-session-records, under Where We Are -- Tony's
page: each fact once, the READ THIS FIRST box is the page, Settled and
Signals added; a patch edits the page by section, never whole; the page
ends with a marker, and below it is Tony's run-record zone, which no
patch edits and which the close reads from his latest timestamped copy;
every ledger handle on the page carries a short label ("all ledger
L-xxx items should have a brief parenthetical label"); the check to
build is the date and a cap of 130 lines above the marker. Under Ledger
Block Format: an item inside an ordered list needs no RICE score, his
ruling of the same day (L-412). Under Where a File Goes: records go to
the orrery's documentation/, flat, no subfolders ("Subfolders are more
steps and also I scan the files to see what the recent changes were").
The skill's v1.14 entry moved to documentation/SKILL_HISTORIES.md, by
the three-entry rule. Where We Are itself was rewritten in the new
shape, this once, the page it replaced copied into the handoff.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
ledger-and-session-records 1.17 before any ledger, handoff or
session-record work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.82 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-10 when
v3.88 made a fourth entry.)

v3.86 (October 8, 2026): No rule changed in this document. THREE
skills, one version each (L-418): provenance-discipline 2.26 -> 2.27,
the new skill provenance-cross-check 1.0, and
ledger-and-session-records 1.17 -> 1.18. PROVENANCE-DISCIPLINE IS
SPLIT, AND A LONG FILE CARRIES ITS READ PLAN.

WHAT PROMPTED IT. provenance-discipline was 137,837 characters in 2,590
lines, and one read of a file does not show that much. The design
session's viewer showed 16,000 characters, from the start and the end;
this session's reader showed the first 1,106 lines and said it had
stopped. So the skill that guards facts and sources was the one least
likely to be read whole. Tony ruled the split on 2026-10-06 ("Read and
confirmed"), and a trial skill showed on 2026-10-08 that an installed
skill keeps the extra files in its folder.

WHAT CHANGED. The relay procedure, the Review-Repair Protocol, is the
new skill provenance-cross-check, with its worksheet sections in a
reference file. provenance-discipline keeps its rules, with the
figure-count rules and the field notes in two reference files, each
opened when its pointer says. Every moved section is word for word
apart from the edits the patch lists, and the patch proves it. Riding
2.27: L-371 (the Sun room's served numbers), L-390 (the conversion
marker) and L-252 (the checker's fourth outcome). skills_index.py
writes a read plan into every file longer than one read, and its
--check fails on a part too long, a line no part covers, or a reference
file named and missing or present and never named.
ledger-and-session-records 1.18 records those two conventions and names
provenance-cross-check for review prompts. Four other long skills get
their read plans at their next version, by Tony's ruling of the same
day, and skills_index.py names them on every run. The manifest has a
twelfth row.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copies read
provenance-discipline 2.27, provenance-cross-check 1.0 and
ledger-and-session-records 1.18; lists both skill folders and finds
their reference files; and, on its first figures task, says whether it
opened the figures reference file before writing a figure count.

The header stamp and the SHA anchor move with this entry.

Version history: v3.83 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-10 when
v3.89 made a fourth entry.)

v3.87 (October 9, 2026): No rule changed in this document. ONE
skill bump, one version (L-414): provenance-discipline 2.27 -> 2.28.
THE SCANNER READS A ROW'S OWN COMMENT BLOCK, AND PRINTS THE GATE BY
NAME.

WHAT PROMPTED IT. The scanner read a constant's sources through a
fixed window, 30 lines above and 15 below. In constants_new.py, where
rows sit with no blank line between them, it failed both ways: it
missed EARTH_MEAN_RADIUS_KM's own Source line 16 lines down
(2026-10-04), and when the planted-fault run of 2026-10-09 removed the
thermopause row's Source lines it credited the stratopause row's
instead. It scored three declared rows as uncited measurements. And no
tool printed the push gate's own figure: the console said its count
was not the gate and named nothing.

WHAT CHANGED. provenance-discipline, under Scanner Mechanics and The
Goal State: a constants_new.py row is read through its own comment
run; a declared row with its reason written down is named and never
Tier-1; the gate path is read from data/constants_export.json and
data/objects_export.json and printed by name, on the console, in the
audit and in the run history. provenance_scanner.py and
provenance_history.py build it; test_row_run.py pins it, and
orrery_maintenance_run.py runs those pins and quotes the GATE PATH
line. Measured at aa46bb10: whole-tree Tier-1 296 to 293; gate path 4
to 0, the four being the scanner's own faults. CENTER_BODY_RADII
entered Tier-1 off the gate path (L-427).

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
provenance-discipline 2.28 before any provenance work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.84 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-10 when
v3.90 made a fourth entry.)

v3.88 (October 10, 2026): No rule changed in this document. ONE
skill bump, one version (L-429): interactive-exhibit 1.12 -> 1.13. A
ROOM IS ONE TAP AWAY IN THE SOLAR SYSTEM ROOM'S LIST.

WHAT PROMPTED IT. Tony, on the phone, 2026-10-10: "Can we put the
'Enter the ___ room' button on the same row with the Go button rather
than below? So the visitor does not need to tap the row to see the
button then tap again to enter the room." Gallery patch_L428_3_L429_1
builds it. The skill described the old list, where the button showed
only on an opened row, so a session following it would have told Tony
the wrong thing about the room.

WHAT CHANGED. interactive-exhibit, under The Solar System room's
drawer: a body with a room shows its button on its own row, before GO,
always, on every screen; a body with none still opens to "No room or
cards yet". The skill gets its read plan, at its next version as Tony
ruled on 2026-10-08, and leaves skills_index.py's PLAN_NOT_YET list.
Its v1.10 entry moved to documentation/SKILL_HISTORIES.md, by the
three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
interactive-exhibit 1.13 before any exhibit work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.85 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-11 when
v3.91 made a fourth entry.)

v3.89 (October 10, 2026): No rule changed in this document. TWO
skills, one version each: interactive-exhibit 1.13 -> 1.14 (L-429) and
gallery-cache-builder 1.7 -> 1.8 (L-216). GO TO IN THE MIDDLE OF EVERY
ROW, AND NO ONEDRIVE PAUSE.

WHAT PROMPTED IT. Tony, after a look on the phone, 2026-10-10: "For
uniformity rename the Go buttons in all rooms to Go To and center",
with the room button to its right; shown that this cut most layer
names on an upright phone, he confirmed letting them wrap. And on the
Daily Run: "you can remove the pause check from the daily run. the
retry is sufficient." Gallery patch_L429_3 builds both, with the
Artifact 1 test's date (L-237).

WHAT CHANGED. interactive-exhibit, in the drawer's anatomy row and the
Solar System room's drawer: the three-column row, Go To in the true
middle, the room button after it, names that wrap. A second version in
one session, against One Session, One Bump, because 1.13 was installed
before the ruling came. gallery-cache-builder: the routine's pause step
is retired, and the skill gets its read plan and leaves PLAN_NOT_YET.
Their v1.11 and v1.5 entries moved to documentation/SKILL_HISTORIES.md,
by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copies read
interactive-exhibit 1.14 and gallery-cache-builder 1.8 before exhibit
or cache-builder work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.86 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-12 when
v3.92 made a fourth entry.)

v3.90 (October 10, 2026): No rule changed in this document. TWO
skills, one version each: ledger-and-session-records 1.18 -> 1.19 and
horizons-orbital-mechanics 1.1 -> 1.2 (L-395). TONY'S FOLDERS ARE
NAMED, AND A COMET'S RECORD NUMBER IS NOT A NAME.

WHAT PROMPTED IT. The Horizons check was built and ran live for the
first time: 13 of 13 served objects agree with JPL. Two things came out
of the session. Tony asked that his local folders be written into the
handoff skill, after a session had held a patch back because three
folders could have been the orrery: "palomas_orrery_for_github is the
repo folder." And re-fetching JPL's answers showed record 90004956
holding MAPS on 2026-10-07 and another comet three days later.

WHAT CHANGED. ledger-and-session-records gains Tony's Local Folders,
under Where a File Goes. horizons-orbital-mechanics gains Checking an
Entry Against JPL: the Lookup cannot see record numbers, the three-step
find, JPL's names, a recent comet's record number moving, and live
answers over documented ones; and two corrected lines under Small-Body
Record Pinning. The brief for this build asked for at most one skill
version; Tony's request made it two. Their v1.16 entry (the ledger
skill) moved to documentation/SKILL_HISTORIES.md, by the three-entry
rule; the Horizons skill had one entry.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copies read
ledger-and-session-records 1.19 and horizons-orbital-mechanics 1.2
before ledger or Horizons work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.87 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-12 when
v3.93 made a fourth entry.)

v3.91 (October 11, 2026): No rule changed in this document. ONE
skill bump, one version (L-351, L-421): ledger-and-session-records
1.19 -> 1.20. YOUR TWO FOLDERS IN EVERY HEADER.

WHAT PROMPTED IT. Tony, in his run record of 2026-10-10: "since we
are using cowork, the location of the local files should be included
in the handoff header along with the github info." 1.19 named the
folders under Where a File Goes; a session reading a brief cold did
not see them there. The brief for the inner Oort cloud's website half
carried them in its header, and its session saved both patches where
Tony runs them. Tony asked for this version at that session's close,
one version only.

WHAT CHANGED. ledger-and-session-records, under Anchor Requirement,
Handoff Structure and Tony's Local Folders: every handoff, brief and
design record names both folders beside the GitHub line. Its v1.17
entry moved to documentation/SKILL_HISTORIES.md, by the three-entry
rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
ledger-and-session-records 1.20 before ledger or handoff work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.88 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-13 when
v3.94 made a fourth entry.)

v3.92 (October 12, 2026): No rule changed in this document. ONE
skill bump, one version (L-401, L-431): horizons-orbital-mechanics
1.2 -> 1.3. A SMALL BODY'S UNCERTAINTY COMES WITH ITS POSITION.

WHAT PROMPTED IT. Build 1 of L-401 (the distance digits), the orrery's
body hover, asks Horizons for a small body's position and JPL's own
uncertainty for the date in one query, VEC_TABLE='2xr', which
astroquery cannot ask for or read. L-431 (orbital periods) owed the
skill its two-centre test and the Small-Body Database's lookup of a
pinned record. Both items asked for one version between them.

WHAT CHANGED. horizons-orbital-mechanics gains A Small Body's
Uncertainty Comes With Its Position and A Period Depends on Its
Centre, and Small-Body Record Pinning gains the Small-Body Database's
lookup by the name Horizons gives a record. It keeps three version
entries, 1.3, 1.2 and 1.1, so none moves.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
horizons-orbital-mechanics 1.3 before Horizons work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.89 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-13 when
v3.95 made a fourth entry.)

v3.93 (October 12, 2026): No rule changed in this document. ONE
skill bump, one version (L-431, with L-401): horizons-orbital-mechanics
1.3 -> 1.4. THE DRAWN ORBIT FOLLOWS THE PERIOD'S CENTRE.

WHAT PROMPTED IT. L-431's second build draws each body's ellipse
around the same centre as its period and dates the perihelion and
aphelion markers from the period JPL gave (Tony's ruling 7 of
2026-10-11); it carried L-401's second slice, the markers' and orbit
hovers' digits. Its brief asked for one version if the build added
method, and it did.

WHAT CHANGED. horizons-orbital-mechanics gains The Drawn Orbit Follows
the Period's Centre: the period record keeps Horizons' elements around
its own centre; a barycentre ellipse in a Sun-centred plot is moved to
where the barycentre is, found from the body's two element sets at one
date; a record from another date is not paired; a marker's date comes
from the period of the drawn elements; a date carries its period's
error; and the comparison with mean elements stays Sun-centred. Its
v1.1 entry moved to documentation/SKILL_HISTORIES.md, by the
three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
horizons-orbital-mechanics 1.4 before Horizons work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.90 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-14 when
v3.96 made a fourth entry.)

v3.94 (October 13, 2026): No rule changed in this document. ONE
skill bump, one version (L-431): horizons-orbital-mechanics 1.4 -> 1.5.
NO PERTURBATION LINES FOR AN ORBIT DRAWN AROUND THE BARYCENTRE.

WHAT PROMPTED IT. Tony's look at L-431's second build was accepted; his
saved plot showed Sedna's orbit hover comparing its orbit around the
Sun with a stored "mean" orbit, beneath elements drawn around the
barycentre. The first fix labelled the comparison "both around the
Sun". Tony asked why, when Sedna is worked out around the barycentre.
For a body that far out the orbit around the Sun moves with the Sun's
own wobble about the barycentre. Sedna's stored elements are JPL's
around the Sun at its 2018 solution epoch (Tony's Horizons file showed
the centre and the epoch), so the difference from today's mostly shows
that wobble, not a change in Sedna's path.
His ruling, 2026-10-13: remove the lines for orbits drawn around the
barycentre.

WHAT CHANGED. horizons-orbital-mechanics 1.5 replaces 1.4's bullet
"the comparison with mean elements stays Sun-centred" with the ruling.
A second version in one session, as interactive-exhibit 1.14 was,
because the ruling came after 1.4 was installed. Its v1.2 entry moved
to documentation/SKILL_HISTORIES.md, by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
horizons-orbital-mechanics 1.5 before Horizons work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.91 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-14 when
v3.97 made a fourth entry.)

v3.95 (October 13, 2026): No rule changed in this document. ONE
skill bump, one version (L-437): provenance-discipline 2.28 -> 2.29.
THE TIER-1 TOTAL PRINTS WITH ITS DOMAINS.

WHAT PROMPTED IT. Tony, 2026-10-12: "the provenance checker is still
reporting 288 tier 1 items. Can we separate this into meaningful
groups, like orrery, earth science and stars in the checker report?"
The split was in the audit's table and nowhere the total printed. And
a module's domain had two homes, the scanner's hand list and the
module's own docstring tag, which disagreed on 12 files at c5dff25.

WHAT CHANGED. provenance-discipline rewrites Report Domain
Classification -- the docstring Domain: tag is the store, the hand list
is gone, and a file with no tag the report knows is counted as
unclassified and named -- and Scanner Mechanics gains a bullet: the
whole-tree total prints with its split everywhere it prints, and in
the run history tier1_by_domain is the Tier-1 split while domain_counts
stays the all-tier count. Its v2.26 entry moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
provenance-discipline 2.29 before provenance work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.92 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-15 when
v3.98 made a fourth entry.)

v3.96 (October 14, 2026): No rule changed in this document. THREE
skill bumps, one version each (L-431 build 3, with L-395's move):
horizons-orbital-mechanics 1.5 -> 1.6, gallery-cache-builder 1.8 ->
1.9, interactive-exhibit 1.14 -> 1.15. THE WEBSITE PRINTS THE ORRERY'S
PERIOD, AND THE HORIZONS CHECK LIVES IN THE ORRERY.

WHAT PROMPTED IT. Tony, 2026-10-13: "I've gotten away from the gallery
work. What's our path back?" L-431's third build carries each body's
period from the orrery's export to every room's hover, and draws an
orbit around its period's centre. He asked the same day whether the
Horizons check's move (L-395) should ride the build -- yes -- so the
period comparison was written once, where the check now lives.

WHAT CHANGED. horizons-orbital-mechanics gains Where the Check Lives,
and What It Compares: a generator row of the orrery's maintenance run,
asking JPL only what is due, comparing each fetched period with JPL's
PR within its own error, and re-reading the spacecraft data sheets on
the same 30-day cycle; its pinning line no longer puts the check in
the website's Daily Run. gallery-cache-builder gains The Builder Reads
the Period's Centre (the served "drawn_orbit" and check #D) and The
Daily Run's Steps (three since the move). interactive-exhibit gains
two provenance bullets: a body's period is the orrery's, printed as
served in one of three forms and read from the config, so it reaches a
visitor on the push; the orbit drawn around a period's centre is cache
data and needs the builder. Each skill's oldest entry moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copies read
horizons-orbital-mechanics 1.6, gallery-cache-builder 1.9 and
interactive-exhibit 1.15 before work that fires them.

The header stamp and the SHA anchor move with this entry.

Version history: v3.93 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-15 when
v3.99 made a fourth entry.)

v3.97 (October 14, 2026): No rule changed in this document. ONE
skill bump, one version (L-442): ledger-and-session-records 1.20 ->
1.21. THE PLAN IS STRATEGY; THE ROAD IS THE ORDER.

WHAT PROMPTED IT. Tony, 2026-10-13: "We should update the master plan
soon," then "the master plan for the interactive gallery is our
planning roadmap. Is it doing its job?" It worked as the record of the
architecture and had stopped working as the order of the work; the road
on Where We Are had taken that job on 2026-10-10 (L-433). His ruling the
same day named seven kinds of document: "master plan: strategic - where
we are: tactical - handoffs: orders and reports - ledger: logistics."

WHAT CHANGED. ledger-and-session-records rewrites The Document Stack as
the seven kinds -- strategy, tactics, communication, logistics, the
field manual, reference, the work -- each with when it is read, and
maps the Doc-Kind values in use onto them. Sequencing moves from the
master plan to the road on Where We Are; the ledger keeps status.
The plan restamps to v36 beside it: strategy only, its dated history
and its lineage moved to documentation/MASTER_PLAN_HISTORY.md (Tony's
ruling of 2026-10-14). The skill's v1.18 entry moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule. This
document's one mention of the plan (The Braid: Section 5a carries the
braid's sequencing form) stays true: 5a keeps the braid.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
ledger-and-session-records 1.21 before ledger work. This session
confirmed its loaded copies read horizons-orbital-mechanics 1.6,
gallery-cache-builder 1.9 and interactive-exhibit 1.15, discharging
v3.96's obligation.

The header stamp and the SHA anchor move with this entry.

Version history: v3.94 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-16 when
v3.100 made a fourth entry.)

v3.98 (October 15, 2026): No rule changed in this document. ONE
skill bump, one version (L-444): horizons-orbital-mechanics 1.6 -> 1.7.
THE RUN FETCHES A SERVED BODY'S MISSING PERIOD BEFORE THE CHECK.

WHAT PROMPTED IT. Tony, 2026-10-14, in his run record: "should the
30-day Horizons checker initiate a fetch of the missing data as well as
report, including a new object as never having been fetched?" Ruled the
same day: a separate step before the check, with the orrery's own
fetching code; the check stays a check. On 2026-10-15 he chose option
A: the elements and the period together, the same call as plotting.

WHAT CHANGED. horizons-orbital-mechanics gains one bullet under Where
the Check Lives, and What It Compares: period_fetch.py runs just before
the check and fetches, with plotting's own call and save, the period of
each served object that has none fetched, so the check compares it with
JPL the same day. Its v1.4 entry moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
horizons-orbital-mechanics 1.7 before work that fires it. This session
confirmed its loaded copy of ledger-and-session-records reads 1.21,
discharging v3.97's obligation.

The header stamp and the SHA anchor move with this entry.

Version history: v3.95 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-16 when
v3.101 made a fourth entry.)

v3.99 (October 15, 2026): No rule changed in this document. ONE
skill bump, one version (L-445): horizons-orbital-mechanics 1.7 -> 1.8.
EARTH'S PERIOD IS THE EARTH-MOON BARYCENTRE'S.

WHAT PROMPTED IT. L-444's first live run printed Earth's period as 366
days: JPL's period for Earth's centre, which circles the Earth-Moon
barycentre once a month and so swings through the month. Tony's ruling,
2026-10-15: "Confirmed as recommended, the barycenter."

WHAT CHANGED. horizons-orbital-mechanics gains one bullet under A
Period Depends on Its Centre: a body's period may be asked of another
target than the body. Earth's, around the Sun, is asked of Horizons
target 3; its identity and position stay 399. The one home of the map
is orbital_period.PERIOD_TARGETS, applied only around the Sun; the
record carries the target, and every reader takes it from the record.
A session following 1.7 would ask 399. Its v1.5 entry moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
horizons-orbital-mechanics 1.8 before work that fires it. This session
confirmed its loaded copy read 1.7, discharging v3.98's obligation.

The header stamp and the SHA anchor move with this entry.

Version history: v3.96 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-17 when
v3.102 made a fourth entry.)

v3.100 (October 16, 2026): No rule changed in this document. ONE
skill bump, one version (L-446, with L-380 and L-388):
gallery-cache-builder 1.9 -> 1.10. THE WEBSITE'S DAILY RUN PULLS
BEFORE IT BUILDS.

WHAT PROMPTED IT. Tony, 2026-10-15, after L-444's first live run:
"Wait, shouldn't the horizons check come before the cache build?" The
check already runs in the orrery, before the export; what came after
the build was the website's pull of that export, so each build read
the previous run's pull. Ruled the same day: the pulls run before the
builder. At the build's start Tony chose option A for a pull that
cannot reach the orrery: the Daily Run stops before the builder.

WHAT CHANGED. gallery-cache-builder rewrites The Daily Run's Steps:
four steps, the pulls (gallery_maintenance_run.py --pull, reading the
one pull list in its GENERATORS) before the builder; a pull that
cannot fetch fails by name and its mirror does not run; the Daily Run
stops there; "Pull failures" tests those branches every run. Its
description and trigger name the Daily Run's order. Its v1.8 entry
moved to documentation/SKILL_HISTORIES.md, by the three-entry rule.
Built at 77245ea8; rebuilt on 54c27d7 after L-445's build (v3.99)
landed first, so this entry is v3.100.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
gallery-cache-builder 1.10 before work that fires it. This session
confirmed its loaded copies read gallery-cache-builder 1.9,
safe-file-editing 1.13, agentic-pre-test 1.3 and
ledger-and-session-records 1.21, as the manifest expected. v3.99's
obligation, horizons-orbital-mechanics 1.8, still travels: no work
this session fired that skill.

The header stamp and the SHA anchor move with this entry.

Version history: v3.97 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-17 when
v3.103 made a fourth entry.)

v3.101 (October 16, 2026): No rule changed in this document. ONE
skill bump, one version (L-421 parts 2 and 3, with L-262):
interactive-exhibit 1.15 -> 1.16. A CITATION IS SERVED LIKE A NUMBER,
AND THE TYPED-FACT RULE IS A GATING CHECK.

WHAT PROMPTED IT. L-421's Gap held two parts: whether each served
number's citation in the website's config agrees with its row in
constants_new.py, and the typed-facts survey as a check. The brief put
one decision to Tony at the session's start: which side owns the
citation. Tony, 2026-10-16: "Yes, A as ruled": the orrery does.

WHAT CHANGED. interactive-exhibit adds three rules to its served-data
provenance contract. The citation beside a served number is the
orrery's: the export (schema 7) carries each row's source, own, through
an "as <ROW>." pointer, or inherited from its inputs; the mirror writes
it beside the number; the Config mirror check compares it word for word
and fails on a difference. The website's own words about a citation
are a served word, `source_note`, written by the store writer, never by
the mirror, and the i panel prints them after the citation. And the
typed-fact rule of 1.12 is now the gallery run's "Typed facts" row,
which masks every served word, fails on a typed sentence not on its
allowed list, and reads the served-word vocabulary from one home in
store_writer.py. Its v1.13 entry moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
interactive-exhibit 1.16 before exhibit work. This session confirmed
its loaded copies read gallery-cache-builder 1.10 (discharging v3.100's
obligation), interactive-exhibit 1.15 and ledger-and-session-records
1.21, as the manifest expected. v3.99's obligation,
horizons-orbital-mechanics 1.8, still travels: no work this session
fired that skill.

The header stamp and the SHA anchor move with this entry.

Version history: v3.98 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-19 when
v3.104 made a fourth entry.)

v3.102 (October 17, 2026): No rule changed in this document. THREE
skill bumps, one version each (Earth's round 1: L-452 with L-450,
L-330, L-449): provenance-discipline 2.29 -> 2.30, interactive-exhibit
1.16 -> 1.17, gallery-cache-builder 1.10 -> 1.11. FIVE PRINCIPLES FOR
WHAT A VISITOR READS; THE BELTS ARE STORED DOTS; THE RUN RECORDS ARE
KEPT AND CHECKED.

WHAT PROMPTED IT. Earth's design talk of 2026-10-16 and this build's
words list. Tony, 2026-10-16: "Wording that is relevant to the citation
should be moved to the store. Notes should be dropped unless they are
drawing choices." Tony, 2026-10-17, on the belts' render: "Yes, random.
And it shows the density better too." On a claim a visitor reads whose
source would have moved out of sight: "why drop the source?" On a lost
run record: stop and name, as recommended.

WHAT CHANGED. provenance-discipline gains What a Visitor Reads: the
five principles Tony approved for every word a visitor reads -- a
citation names what was read and where; the store's bookkeeping never
goes in a Source line; a website note says only what was chosen for the
drawing; a claim a visitor reads keeps a citation the visitor can see,
and a drawn thing with no source is settled in the build that finds it;
one number in one place, in plain words. Tony: "my decision based on
principles should be implemented in the skill so that it is uniformly
applied." interactive-exhibit narrows `source_note` to a drawing
choice beside a citation: wording that bears on a citation lives in the
store, on the row; words written for the store never go in its
`# Source:` line, which a visitor reads word for word; and a claim a
visitor reads keeps a citation the visitor can see. It also records
Earth's radiation belts as the second stored drawing, dots scattered at
random along dipole field lines, which the website draws as given.
gallery-cache-builder records the run records rule (every record kept
until L-449's cause is found, then a limit with each removal named) and
the Daily Run's records check after the builder, which stops on a loss
and names each record. Each skill's oldest resident entry moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copies read
interactive-exhibit 1.17 and gallery-cache-builder 1.11 before work
that fires them, and provenance-discipline 2.30 before provenance
work. This session confirmed its loaded copies read
interactive-exhibit 1.16 (discharging v3.101's obligation),
gallery-cache-builder 1.10, orrery-coding-conventions 1.10,
provenance-discipline 2.29, safe-file-editing 1.13, agentic-pre-test
1.3 and ledger-and-session-records 1.21, as the manifest expected.
v3.99's obligation, horizons-orbital-mechanics 1.8, still travels: no
work this session fired that skill.

The header stamp and the SHA anchor move with this entry.

Version history: v3.99 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-20 when
v3.105 made a fourth entry.)

v3.103 (October 17, 2026): No rule changed in this document. ONE
skill bump, one version (L-411, in the Sun's numbers build, L-412):
provenance-discipline 2.30 -> 2.31. A TEMPERATURE IS IN KELVIN.

WHAT PROMPTED IT. The first wording list for the Sun's numbers gave
the interior's temperatures in degrees Celsius, as NASA/Marshall
prints them. Tony, 2026-10-17: "don't we standardize on degrees
Kelvin? the conversion is routine." Then: "we should add this to the
skill."

WHAT CHANGED. provenance-discipline's The Unit Field gains one
paragraph: a temperature is stored in kelvin, the store's one
temperature token; a source in degrees Celsius is converted exactly,
adding 273.15, the row saying so and keeping the source's place; the
words a visitor reads give kelvin, and a Celsius or Fahrenheit figure
typed into them is a typed number like any other. Its v2.27 entry
moved to documentation/SKILL_HISTORIES.md, by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
provenance-discipline 2.31 before provenance work. This session
confirmed its loaded copies read provenance-discipline 2.30,
interactive-exhibit 1.17 and gallery-cache-builder 1.11 (discharging
v3.102's obligation), horizons-orbital-mechanics 1.8 (discharging
v3.99's), ledger-and-session-records 1.21, safe-file-editing 1.13
and agentic-pre-test 1.3, as the manifest expected.

The header stamp and the SHA anchor move with this entry.

Version history: v3.100 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-20 when
v3.106 made a fourth entry.)

v3.104 (October 19, 2026): No rule changed in this document. TWO
skill bumps, one version each (L-385, the first of the Sun's drawings,
L-412; and L-410, the Sun's fades designed): orrery-coding-conventions
1.10 -> 1.11, provenance-cross-check 1.0 -> 1.1. EVERY VIEW OPENS ON
THE FARTHEST THING DRAWN, PLUS 20 PERCENT; A SLICE'S SOURCES GO OUT
ONCE FOR AN OUTSIDE CHECK BEFORE ITS BUILD.

WHAT PROMPTED IT. Tony, 2026-10-18, in his run record: "the auto
scale should be set to the farthest shell drawn plus say 20%. the sun
pointer should be ignored unless it is the only feature drawn," and
"this should be the rule for all rooms or system views." On
2026-10-19 he confirmed that the center body's rotation axis and
dipole cone end just past the farthest shell, and that orbits count
as drawn, in the still plot and the animation alike. The ledger had
said the rule goes into this skill at its build. Then, after the
second Gemini prompt of its kind (the Sun's fades): "This is a good
search method. Can we add it to the skill?"

WHAT CHANGED. orrery-coding-conventions gains The Opening View: what
counts as drawn (a shell's radius or a custom shell's measured reach;
a plotted object's orbit; a moon only when plotted), what does not
(the line toward the Sun unless nothing else is drawn; the axis and
cone, which are drawn to the view), where the two rendering settings
live, and the two parallel paths that apply it. Its description and
trigger name the opening view. The file gets its read plan and leaves
skills_index.py's PLAN_NOT_YET list. Its v1.8 entry moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule.
provenance-cross-check gains The Slice Relay: after a slice's design
talk has read its sources and drafted its words, and before the build,
one prompt goes to an outside model at its highest tier, with a
citation row for every source the session opened and a discovery row
for every claim the slice wants and cannot yet source; the prompt's
fixed shape, with RELAY_L455 and RELAY_L410 as its templates; the
return saved, reviewed, and every adopted figure re-opened before it
becomes a row. Its worksheets reference records how Gemini 4 did on
the first.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copies read
orrery-coding-conventions 1.11 and provenance-cross-check 1.1 before
work that fires them. This session confirmed its loaded copies read
orrery-coding-conventions 1.10, provenance-cross-check 1.0,
provenance-discipline 2.31 (discharging v3.103's obligation),
safe-file-editing 1.13, agentic-pre-test 1.3 and
ledger-and-session-records 1.21, as the manifest expected.

The header stamp and the SHA anchor move with this entry.

Version history: v3.101 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-21 when
v3.107 made a fourth entry.)

v3.105 (October 20, 2026): No rule changed in this document. ONE
skill bump, one version (L-410 with L-131, the Sun's two fades):
provenance-discipline 2.31 -> 2.32. A CITATION'S ADDRESS GOES ON ITS
SOURCE LINE.

WHAT PROMPTED IT. The website half of the Sun's fades sent Tony the
labels of the i panel's citations. He answered: "the citation should
have a live url link." The Alfven surface's citation, Kasper and
others (2021), carried its open address only on its Access line, which
no visitor reads. Asked whether to add it: "we should add this to the
skill."

WHAT CHANGED. provenance-discipline's What a Visitor Reads, principle
1, gains a paragraph: the open copy's address goes on the Source line
itself, as a web address a visitor can open, a DOI as its doi.org
address, a bibcode as its ADS page; an address on the Access line alone
stays in the store. The 98 served citations with no web address on
2026-10-20 are one ledger class (L-456), and whether a written address
still answers is L-266. Its v2.29 entry moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
provenance-discipline 2.32 before provenance work. This session
confirmed its loaded copies read orrery-coding-conventions 1.11 and
provenance-cross-check 1.1 (discharging v3.104's obligation),
provenance-discipline 2.31, interactive-exhibit 1.17,
agentic-pre-test 1.3, safe-file-editing 1.13 and
ledger-and-session-records 1.21, as the manifest expected.

The header stamp and the SHA anchor move with this entry.

Version history: v3.102 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-22 when
v3.108 made a fourth entry.)

v3.106 (October 20, 2026): No rule changed in this document. ONE
skill bump, one version (L-456, what a visitor reads):
interactive-exhibit 1.17 -> 1.18. THE I PANEL LISTS ITS SOURCES, ONE
TO A LINE, EVERY ADDRESS A LINK.

WHAT PROMPTED IT. Tony, 2026-10-20, from his phone, looking at the
corona's i panel, where the sources ran as one paragraph: "need
hyperlinks" and "need some kind of itemization for readability." Then:
"can we do L456 in this session so we are ready for the sun's 14
pairs?"

WHAT CHANGED. interactive-exhibit's Provenance is part of the build
gains one rule: the i panel prints "Sources:" and a bulleted list, each
citation after its label, every web address a link; a renderer that
gathers citations serves them as a list, source_items, beside the
joined source line, which stays as it was; gallery/source_list.js
decides what the list holds and where an address ends; the gallery
run's Source list check names each feature's count of citations and
links. Its trigger names the source list. Its v1.15 entry moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
interactive-exhibit 1.18 before exhibit work, and provenance-discipline
2.32 before provenance work (v3.105's obligation). This session
confirmed its loaded copies read interactive-exhibit 1.17 and
provenance-cross-check 1.1, as the manifest expected.

The header stamp and the SHA anchor move with this entry.

Version history: v3.103 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-22 when
v3.109 made a fourth entry.)

v3.107 (October 21, 2026): No rule changed in this document. TWO
skill bumps, one version each (L-460, the drawer order, with L-466,
where drawings end; and L-411's talk C ruling):
interactive-exhibit 1.18 -> 1.19, provenance-discipline 2.32 -> 2.33.
A ROOM'S DRAWER LISTS ITS SHELLS WHERE EACH BEGINS; A DRAWING STARTS
AND STOPS WHERE A SERVED ROW SAYS.

WHAT PROMPTED IT. Tony, 2026-10-20, at his phone look at the Sun's i
panel: "check the order of the sun shells, they should be ordered by
lower distance limit." On 2026-10-21, looking at the order: "the order
goes by the distance of the nearest part of the feature ... this is
not a visual judgement." His look at the drawer then found the corona
before the chromosphere: the corona's dots began at the Sun's surface,
where the paper they follow puts its base 3,000 km up. Then: "we
should check all the drawings to be sure they reflect sourced
distances," and "after the sun please double check the earth too and
this should be added to the skill."

WHAT CHANGED. interactive-exhibit gains A room's drawer lists its
shells where each begins: the order read from the served rows by
gallery/drawer_order.js when the page opens, which field says where a
shell begins, the ties, and the Drawer order check; its description
and trigger name the drawer order. provenance-discipline's What a
Visitor Reads, principle 4, gains a paragraph: a drawing starts and
stops where a served row says, an end no row sets is held by name with
its reason, and the gallery run's Drawn ends check holds both rooms to
it. Its Access Standard gains the paragraph Tony ruled method on
2026-10-21 (talks part 2, talk C): an agency summary that names no
source is a lead; read one layer down. Each skill's oldest entry moved
to documentation/SKILL_HISTORIES.md, by the three-entry rule
(interactive-exhibit 1.16, provenance-discipline 2.30).

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copies read
interactive-exhibit 1.19 and provenance-discipline 2.33 before work
that fires them. This session confirmed its loaded copies read
interactive-exhibit 1.18 and provenance-discipline 2.32 (discharging
v3.106's and v3.105's obligations) and ledger-and-session-records
1.21, as the manifest expected.

The header stamp and the SHA anchor move with this entry.

Version history: v3.104 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-24 when
v3.110 made a fourth entry.)

v3.108 (October 22, 2026): No rule changed in this document. THREE
skill bumps, one version each (L-434 with L-454, L-465 with L-468, and
L-469): interactive-exhibit 1.19 -> 1.20, provenance-discipline 2.33 ->
2.34, ledger-and-session-records 1.21 -> 1.22. HOW A RANGE IS DRAWN;
THE STORED DRAWINGS NAMED; A GUIDE THE RENDERERS DRAW; A DEFERRED LIST.

WHAT PROMPTED IT. The day's build stored the galactic tide and the
outer Oort cloud, and added the Alfven surface's usual range. At his
first look at the orrery's Oort plot Tony said the five Oort features,
some clouds and some spheres, were confusing, then gave the principle:
"Edges are better drawn with a cloud across the range. While a
fluctuation is more like graph whiskers so there the concentric
circles would be a graphical device. In both cases the hover should
explain." And: "the concentric spheres were an early attempt at this
idea. They can be removed." From his phone the same day: "The sun's
pole and rotational axis like the orrery?" And in the coordination
session Claude Fable 5.1 recorded the same morning: "keep the deferred
list prominent so we can come back to it."

WHAT CHANGED. provenance-discipline, under When the source gives a
range, gains How a range is drawn: an edge nobody can place is a cloud
across its range; an edge that moves stays sharp with two dashed
circles at its range's ends; the hover says which. interactive-exhibit
names the stored drawings, records that a drawer row opens its own
feature's words (the Label words check), records a frame element the
renderers draw (the Sun's rotation axis, marked meta.frame_element,
never a shell key), and replaces its note on Earth's magnetotail,
whose reading was fixed. ledger-and-session-records gives Where We Are
a Deferred section between Settled and Signals. Each skill's oldest
entry moved to documentation/SKILL_HISTORIES.md, by the three-entry
rule (interactive-exhibit 1.17, provenance-discipline 2.31,
ledger-and-session-records 1.19).

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copies read
interactive-exhibit 1.20, provenance-discipline 2.34 and
ledger-and-session-records 1.22 before work that fires them. This
session confirmed its loaded copies read interactive-exhibit 1.19 and
provenance-discipline 2.33 (discharging v3.107's obligation) and
ledger-and-session-records 1.21, as the manifest expected.

The header stamp and the SHA anchor move with this entry.

Version history: v3.105 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-24 when
v3.111 made a fourth entry.)

v3.109 (October 22, 2026): No rule changed in this document. TWO
skill bumps, one version each (L-443, slice 1 of the objects, with
L-470): interactive-exhibit 1.20 -> 1.21, horizons-orbital-mechanics
1.8 -> 1.9. THE DRAWER'S GROUPS FOLD OPEN; EVERY COMET IS DRAWN FROM
TODAY; A BARE LINK OPENS THE SOLAR SYSTEM ROOM; ONE RECORD SERVES A
BODY, AND A SKIP SAYS WHAT FAILED.

WHAT PROMPTED IT. L-443's design session. Tony, at the drawer mock-up:
"B. this is the right view. the "room" would only apply if the object
has additional features beyond the symbol." Asked whether the comets
should be drawn from their elements of today, since a perihelion anchor
is trusted only near its date and Encke's and Halley's spans had ended:
"Yes." And stage 10, his ruling of 2026-10-01, built with the slice.
Asked why Gonggong has no period, and whether the next session should
test taking it off the skip list: "yes but only if it accords with our
method or requires a method revision. and we should document our
method developed in this session in the skill. ... some idiosyncrasies
in Horizons are addressed with specific record numbers, which can
change"

WHAT CHANGED. interactive-exhibit's The Solar System room's drawer
gains three bullets: groups fold open, with what a group row is, does
and never is, and where its logic and checks live; every comet is drawn
from today; the front door. Its rooms-section paragraph names the group
rows, and the anatomy table's default room is corrected from the
Explorer to the Solar System room. Its v1.18 entry moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule.
horizons-orbital-mechanics gains Which Record Serves a Body: one record
per body and centre in every reader, the helio_id around the Sun; a
TNO's small-body record as the pair's centre; a pinned comet re-pinned
to its newest record on Tony's word; JPL's exact name read before
serving; an open orbit not served as an ellipse; a skip list's name
saying which record failed around which centre, and the test for
taking one off. Its v1.6 entry moved to documentation/SKILL_HISTORIES.md.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copies read
interactive-exhibit 1.21 before exhibit work and horizons-orbital-mechanics
1.9 before Horizons work. This session confirmed
its loaded copies read interactive-exhibit 1.20, provenance-discipline
2.34 and ledger-and-session-records 1.22 (discharging v3.108's
obligation), gallery-cache-builder 1.11, horizons-orbital-mechanics
1.8, gallery-assembler 1.3, safe-file-editing 1.13 and agentic-pre-test
1.3, as the manifest expected.

The header stamp and the SHA anchor move with this entry.

Version history: v3.106 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-25 when
v3.112 made a fourth entry.)

v3.110 (October 24, 2026): No rule changed in this document. ONE
skill bump, one version (L-477, L-478, L-479, L-480):
interactive-exhibit 1.21 -> 1.22. THE SOLAR SYSTEM ROOM HAS NO SEE MORE
AND NO "ALL"; RESET PUTS IT BACK; GO TO FITS THE WHOLE ORBIT.

WHAT PROMPTED IT. Tony's phone look of Oct 23 found five things, ruled
at the design talk of Oct 24
(documentation/DESIGN_L477_drawer_and_view_rulings_20261024.md). On the
controls: "What's confusing is the the referent is different. See
more/fewer rows all/none celestial objects." Then: "No "see more" Let
that be permanent. And change all/none to "Reset" that resets the view
to the starting view when the visitor wants a fresh start. Simple." And
for the groups: ""All" is very confusing with too many orbits all at
once. It is better for the visitor to develop the view." On Sedna's
orbit cut off: "Let's try B1." The same day's build made them.

WHAT CHANGED. interactive-exhibit's The Solar System room's drawer
replaces its See more bullet with No See more and One body at a time,
and Reset; its Groups fold open bullet loses the group's box; it gains
the count line (with L-478's place) and the orbit line; FRAMING gains
Go To fits the whole orbit; the anatomy table's drawer and i-panel rows
name Reset and the About line's return. Its v1.19 entry moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copy reads
interactive-exhibit 1.22 before exhibit work. This session confirmed
its loaded copies read interactive-exhibit 1.21 (discharging v3.109's
obligation), ledger-and-session-records 1.22, safe-file-editing 1.13
and provenance-discipline 2.34, as the manifest expected.

The header stamp and the SHA anchor move with this entry.

Version history: v3.107 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-25, evening, when
v3.113 made a fourth entry.)

v3.111 (October 24, 2026): No rule changed in this document. TWO
skill bumps, one version each (L-482 with L-481's descriptions; L-443,
slice 2): interactive-exhibit 1.22 -> 1.23, horizons-orbital-mechanics
1.9 -> 1.10. RESET IN EVERY ROOM; HOW A PATH'S FLYBYS ARE FOUND.

WHAT PROMPTED IT. Tony's ruling of Oct 24, 15:26, on L-482: "Yes all
rooms should use the same Reset button and no 'see more'."
(documentation/COORD_L482_reset_all_rooms_20261024.md). The same
evening's build made it (gallery patch_L482_1). And slice 2's orrery
half, build A (orrery patch_L443_7): the path plan, by rulings 1, 5 and
7 of documentation/DESIGN_L443_slice2_rulings_20261023.md. Its first
offline run found that the curvature rule alone takes nearest
approaches tens of millions of km away for flybys, so a flyby must lie
inside the body's Hill sphere, worked out from JPL's own GM.

WHAT CHANGED. interactive-exhibit: the drawer's One body at a time,
and Reset bullet says the Sun and Earth rooms have the same button,
putting back their arrival (sunReset, from sunOpening, recorded once at
boot); the anatomy table's drawer row names Reset in every room; the
headless recipe names walk_shell_reset.js; Hover text is written for
the visitor gains L-481's three readability descriptions. Its v1.20
entry moved to documentation/SKILL_HISTORIES.md, by the three-entry
rule. horizons-orbital-mechanics gains How a Path's Events Are Found:
the Hill sphere gate from JPL's GM, the curvature rule, the two passes,
the window and step, the 30-day cycle, and why a spacecraft is keyed
in the same round as its website entry. Its v1.7 entry moved down.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copies read
interactive-exhibit 1.23 and horizons-orbital-mechanics 1.10 before
work that fires them. This session confirmed its loaded copies read
interactive-exhibit 1.22 (discharging v3.110's obligation),
horizons-orbital-mechanics 1.9, gallery-cache-builder 1.11,
safe-file-editing 1.13 and ledger-and-session-records 1.22, as the
manifest expected.

The header stamp and the SHA anchor move with this entry.

Version history: v3.108 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-26 when
v3.114 made a fourth entry.)

v3.112 (October 25, 2026): No rule changed in this document. FOUR
skill bumps, one version each (L-443 build B, L-461, L-470, L-471,
L-484): horizons-orbital-mechanics 1.10 -> 1.11, gallery-cache-builder
1.11 -> 1.12, interactive-exhibit 1.23 -> 1.24, safe-file-editing 1.13
-> 1.14. THE ORBITER RULE; A SPACECRAFT FETCHED BY ITS PLAN AND DRAWN
SOLID THEN DASHED; A PULL THAT DOES NOT MATCH THE PUSH STOPS THE DAILY
RUN; A DELIVERED PATCH IS FINAL.

WHAT PROMPTED IT. Build B of slice 2, from
documentation/HANDOFF_L443_slice2_buildB_brief_20261024.md, with the
night's two notes: COORD_L443_drawer_groups_ruling_20261024.md (the
spacecraft a group after Earth's row; every group by JPL's class) and
COORD_L461_stop_ruling_20261025.md (Tony, 08:38: "stop. confirmed.").
The orbiter rule is Tony's of 2026-10-24 ("yes that would work well").
The spacecraft's visitor words are his of 2026-10-25. L-470's two
record rules and L-471's three patch rules were carried to these
versions by their items; L-484's rule by its own.

WHAT CHANGED. horizons-orbital-mechanics: How a Path's Events Are Found
gains the orbiter rule, the rule among a plan's inputs, a long run that
prints, saves and keeps under 15 minutes, and KEYING without its
preview; Which Record Serves a Body gains a comet whose designation
matches its own pieces, asked by JPL's permanent number, and a path
cache keyed by name that does not notice a new record; past 500 lines,
it opens with a contents list. gallery-cache-builder: A Spacecraft Is
Fetched by Its Plan, new; under The Daily Run's Steps, a pull that does
not match the push is a failed pull. interactive-exhibit: the
spacecraft in the Solar System room's drawer section, Go To on a whole
path, and the L-484 rule under Provenance. safe-file-editing: A
Delivered Patch Is Final, new, and its read plan, leaving
skills_index.py's PLAN_NOT_YET. Each skill's oldest of four version
entries moved to documentation/SKILL_HISTORIES.md, by the three-entry
rule (safe-file-editing had two).

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copies read
horizons-orbital-mechanics 1.11, gallery-cache-builder 1.12,
interactive-exhibit 1.24 and safe-file-editing 1.14 before work that
fires them. This session confirmed its loaded copies read
interactive-exhibit 1.23 and horizons-orbital-mechanics 1.10
(discharging v3.111's obligation), safe-file-editing 1.13,
agentic-pre-test 1.3 and ledger-and-session-records 1.22, as the
manifest expected.

The header stamp and the SHA anchor move with this entry.

Version history: v3.109 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-26, night, when
v3.115 made a fourth entry.)

v3.113 (October 25, 2026, evening): No rule changed in this document.
ONE skill bump, one version (L-443, L-487): interactive-exhibit 1.24 ->
1.25. A SPACECRAFT TICKS ITS COMPANIONS; THE I PANEL IS ONE SENTENCE TO
A BULLET.

WHAT PROMPTED IT. Tony's phone look of the spacecraft, the evening of
Oct 25, after orrery patch_L443_16 and gallery patch_L443_17 had brought
the Voyagers: "put bullets on all sentences for readability including
the source paragraph," and "in addition to the default inner planets,
add the farthest planet orbit that the object has reached ... This
gives perspective to a spacecraft plot," then "Maybe flyby planets too."
Asked to approve the two rules: "Yes please on all your suggestions."

WHAT CHANGED. interactive-exhibit: the Solar System room's drawer gains
A spacecraft's companions, and One body at a time names its one
exception; Hover text is written for the visitor gains The i panel, one
sentence to a bullet. Its v1.22 entry moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copies read
interactive-exhibit 1.25, horizons-orbital-mechanics 1.11,
gallery-cache-builder 1.12 and safe-file-editing 1.14 before work that
fires them. This session bumped interactive-exhibit twice (1.24 at the
close, 1.25 this evening) and worked from the repo's copy of each, which
it wrote.

The header stamp and the SHA anchor move with this entry.

Version history: v3.110 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-27 when
v3.116 made a fourth entry.)

v3.114 (October 26, 2026): No rule changed in this document. THREE
skill bumps, one version each (L-443, slice 2, build B part 2):
interactive-exhibit 1.25 -> 1.26, horizons-orbital-mechanics 1.11 ->
1.12, gallery-cache-builder 1.12 -> 1.13. THE COMETS ON OPEN PATHS;
ONE JPL CLASS TO A DRAWER ROW; JPL'S TERMS KEPT AND EXPLAINED.

WHAT PROMPTED IT. Build B's second part, the comets, from
documentation/HANDOFF_L443_slice2_buildB_spacecraft_20261025.md section
6, and Tony's rulings of Oct 26 in chat: the class check's split, "Split
with asteroids in the correct order among the planets"; on the comets'
words, "I don't want to drop JPL's words, Ellipse, Predicted,
hyperbolic, perihelion, aphelion, etc. We should keep these correct
words and explain them when they should be explained"; and "Yes on all
and bring the sourcing into the ledger and into this slice," which made
L-491 (the comet nucleus sizes).

WHAT CHANGED. interactive-exhibit: the comets on open paths in the
Solar System room, the groups one JPL class to a row, the orbit line's
new words, a name keyed with an underscore shown with a space, and
JPL's terms kept and explained under Hover text is written for the
visitor. horizons-orbital-mechanics: A Comet on an Open Path, under How
a Path's Events Are Found, and two lines on the Horizons check (an
entry asked by JPL's number; a path serves no period).
gallery-cache-builder: a comet on an open path is a path body. Each
skill's oldest of four version entries moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copies read
interactive-exhibit 1.26, horizons-orbital-mechanics 1.12 and
gallery-cache-builder 1.13 before work that fires them. This session
confirmed its loaded copies of gallery-cache-builder 1.12 (discharging
that part of v3.113's obligation), gallery-assembler 1.3,
agentic-pre-test 1.3, ledger-and-session-records 1.22 and
safe-file-editing 1.14 (discharging that part), as the manifest
expected. It worked from the repo's copies of interactive-exhibit 1.25
and horizons-orbital-mechanics 1.11, at the manifest's versions, by
Tony's instruction to go by the manifest; it did not load them, so
v3.113's obligation for those two is not discharged and passes to the
1.26 and 1.12 above.

The header stamp and the SHA anchor move with this entry.

Version history: v3.111 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-28 when
v3.117 made a fourth entry.)

v3.115 (October 26, 2026, night): No rule changed in this document. ONE
skill bump, one version (L-494): orrery-coding-conventions 1.11 ->
1.12. THE WEBSITE'S HOVERS END WITHOUT A POINTER.

WHAT PROMPTED IT. Tony's choice that evening for L-494, from the design
canvas of four options: "Or remove the sentence everywhere and just add
the banner", then "C". Built in gallery patch_L494_1, pushed at
ab8f6b5e: no hover on the website ends with "For more information and
references please click on the info "i" button top right." any more,
and a first visit is greeted by a note on the i button.
orrery-coding-conventions still said a pointer goes under the hover. A
session following it would put the removed sentence back, so by
ledger-and-session-records' rule for a wrong sentence a session would
act on, it is corrected this session.

WHAT CHANGED. orrery-coding-conventions: under Hover Text Is Written for
the Visitor, the website's hovers carry no pointer and its Hover budget
check fails on one that does; the orrery's own hovers keep theirs. Its
v1.9 entry moved to documentation/SKILL_HISTORIES.md, by the
three-entry rule.

NOT DONE HERE, AND WHY. interactive-exhibit 1.26 says the same thing
("one pointer line under each hover (L-231)") and is wrong the same way.
It was bumped once today (v3.114), so under One Session, One Bump its
correction rides 1.27, the next session's first skill work, with the
rest of tonight's items carried on L-443: the search box, the i
button's note, the AU note, the whole triad, the direction arrows, and
the comets' farthest planet. The website's Hover budget check fails on
a hover ending with the old sentence, so the wait cannot let it back in
unnoticed.

THE OBLIGATION TRAVELS. A reinstall during a session is not visible to
that session. The next session confirms its loaded copies read
orrery-coding-conventions 1.12, and, from v3.114, interactive-exhibit
1.26, horizons-orbital-mechanics 1.12 and gallery-cache-builder 1.13,
before work that fires them. This part of the session loaded
ledger-and-session-records 1.22, as the manifest expected; it worked
from the repo's copy of orrery-coding-conventions at 1.11, the
manifest's version, without loading it.

The header stamp and the SHA anchor move with this entry.

Version history: v3.112 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-29 when
v3.118 made a fourth entry.)

v3.116 (October 27, 2026): No rule changed in this document. TWO skill
bumps, one version each (L-443, carrying L-493, L-494 and L-495):
interactive-exhibit 1.26 -> 1.27, provenance-discipline 2.34 -> 2.35.
THE NIGHT OF OCTOBER 26 WRITTEN INTO THE SKILLS; JPL'S WORDS KEPT IN
BOTH INSTRUMENTS.

WHAT PROMPTED IT. The night's website builds (gallery patch_L494_1 to
patch_L494_3, pushed at ab8f6b5e, 1e6f6691 and b7e2edd4) left
interactive-exhibit 1.26 saying that a website hover ends with a
pointer line to the i panel, which a session following it would put
back, and that a comet on an open path ticks no companions. It had been
bumped once that day, so under One Session, One Bump its corrections
waited for this session, carried on L-443. Tony's ruling of Oct 26, "we
should always keep the correct JPL words and explain them when needed"
(documentation/COORD_jpl_words_ruling_20261026.md), waited for
provenance-discipline's next version the same way. This is the first
session run in Claude Code, by the door CLAUDE.md opened on Oct 26.

WHAT CHANGED. interactive-exhibit: no website hover ends with a
pointer, and a first visit gets a note under the i button; a comet
ticks a companion planet (on an open path the farthest its path has
reached so far, on a closed orbit the farthest its orbit reaches by its
aphelion), and no asteroid or dwarf planet does; a group's class is
explained first in each member's text box and panel; the Find a body
box; the grid chip's AU note and the whole triad opening the frame
note; the orbit line wrapped at 60; the direction arrows; a candidate
for the headless recipe; and the Hover budget check's description
corrected. provenance-discipline: What a Visitor Reads, principle 5,
plain words keep the authority's word, explained, never replaced. Each
skill's oldest of four version entries moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule. Not a skill:
the orrery dashboard gained its Direction Arrows button, which the
Dashboard parity check had found missing on the run after patch_L494_4.

THE OBLIGATION TRAVELS. A Claude Code session reads each skill as the
file in the repo, so its loaded copy is the repo's. This one read in
full safe-file-editing 1.14, agentic-pre-test 1.3,
ledger-and-session-records 1.22, interactive-exhibit 1.26 and
provenance-discipline 2.34, each as the manifest expected, and read the
version lines of orrery-coding-conventions 1.12,
horizons-orbital-mechanics 1.12 and gallery-cache-builder 1.13, which
this work did not fire. The account's installed copies cannot be seen
from Code. The next session that loads skills from the account confirms
its copies read interactive-exhibit 1.27 and provenance-discipline
2.35, and, from v3.114 and v3.115, orrery-coding-conventions 1.12,
horizons-orbital-mechanics 1.12 and gallery-cache-builder 1.13, before
work that fires them.

The header stamp and the SHA anchor move with this entry.

Version history: v3.113 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-10-31 when
v3.119 made a fourth entry.)

v3.117 (October 28, 2026): No rule changed in this document. ONE
skill bump, one version (L-443, carrying L-497, L-496 and L-458):
interactive-exhibit 1.27 -> 1.28. FOUR WRONG SENTENCES CORRECTED; THE
ONE TEXT BOX, THE GROUP SEARCH AND THE REPORT LINK RECORDED.

WHAT PROMPTED IT. The gallery's first Claude Code session, of Oct 27,
late night (built on gallery 7a4a03a), built L-497's one text box and
the streamer belt's own row, L-496's group search and L-458's Report a
problem link. L-497's note listed four sentences in interactive-exhibit
1.27 that the builds made wrong, each one a session following it would
act on, and three new things to record. The gallery session reads the
orrery's skills and does not edit them, so the correction waited for
this orrery session (section 5, item 1 of
documentation/HANDOFF_coordination_20261026_28.md).

WHAT CHANGED. interactive-exhibit: a group IS found by a word such as
"comet", by its row's find words; the streamer belt has its own row,
and no member is drawn with another; Plotly's own hover box is off in
every room, so a marker tap opens the page's one text box, in the Phone
first sequence and The touch path; and the anatomy table's drawer row
says a tap on a marker opens the text box too, not only naming its
row. Recorded new: gallery/text_box.js (the box's words, one sentence
to a bullet), the find words on the drawer's rows, and the Report a
problem link in every room's i panel. Riding the bump, from L-501
(2026 ED138): a body the served cache does not hold yet turns the
Solar System figures check red as well as Cache in step. Each fact was
read from the gallery's code at acbf206b before it was written. The skill's oldest of
four version entries, 1.25, moved to documentation/SKILL_HISTORIES.md,
by the three-entry rule.

NOT DONE HERE, AND WHY. ledger-and-session-records stays at 1.22. Its
sentence that Tony pastes into the live page and then copies is wrong
(Tony, Oct 28, 13:27-13:29: he writes only in the timestamped copy, one
session per copy), and the kinds of session (L-499) wait for its next
version too; both go to a records session, by the coordination
handoff's queue, item 6. Meanwhile CLAUDE.md in both repositories says
the run-record zone is empty by design.

THE OBLIGATION TRAVELS. A Claude Code session reads each skill as the
file in the repo. This one read in full horizons-orbital-mechanics
1.12, orrery-coding-conventions 1.12, provenance-discipline 2.35,
interactive-exhibit 1.27, agentic-pre-test 1.3 and
ledger-and-session-records 1.22, each as the manifest expected, and
safe-file-editing 1.14, also as expected, read in full partway through
the work rather than before its first edits. The account's installed copies
cannot be seen from Code. The next session that loads skills from the
account confirms its copy reads interactive-exhibit 1.28, and, from
v3.116 and v3.115, provenance-discipline 2.35 and
orrery-coding-conventions 1.12, before work that fires them.

The header stamp and the SHA anchor move with this entry.

Version history: v3.114 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-01 when
v3.120 made a fourth entry.)

v3.118 (October 29, 2026): No rule changed in this document. FOUR
skill bumps, one version each (L-504, L-399, L-503, L-502, L-484):
interactive-exhibit 1.28 -> 1.29, gallery-cache-builder 1.13 -> 1.14,
horizons-orbital-mechanics 1.12 -> 1.13, provenance-discipline 2.35 ->
2.36. THE ORRERY'S CLOCK, AND THE WEBSITE'S BUILDS OF OCTOBER 29,
WRITTEN INTO THE SKILLS.

WHAT PROMPTED IT. The orrery's Claude Code session of Oct 29-30, built
on orrery 571b9bf4 with the gallery at b55109f2 read only, from
documentation/COORD_orrery_clock_session_brief_20261029.md (item 2 of
documentation/HANDOFF_coordination_20261028_29.md, section 5). It built
L-504's first slice: the data path reads the clock as UTC through
utc_clock.py and asks JPL fresh. The gallery's two Code sessions of Oct
29 (L-399, L-502, L-503) had left sentences in four skills that a
session following them would act on, listed on L-503; the gallery
session reads the skills and does not edit them, so they waited for
this one.

WHAT CHANGED. horizons-orbital-mechanics: The Clock Is Read as UTC;
astroquery's week of saved answers and the one switch each instrument
passes as cache=; a 2xr answer reading "n.a." is JPL stating none, and
the website's 2xr is a second question held to the served point;
Pluto's period asked of the Pluto-Charon barycentre (Tony, Oct 29:
"Centre of mass"). gallery-cache-builder: the builder serves each small
body's position_uncertainty by a match rule held to the body's own
3-sigma, floored at 1e-7 AU and capped at 1e-3 AU by the closest comet
pieces, a refusal naming its numbers; every question asked fresh
(HORIZONS_CACHE); serve_drawings reads a room's rows.
interactive-exhibit: the six corrections listed on L-503 -- a small
body's own uncertainty used whole and the room's sentence printed when
no source error is served; the main belt's cloud among the stored
drawings; the drawing row in the Solar System room's drawer; the frame
HUD as a row across the bottom and the count line beside the triad; a
stored drawing's cross off the axes, held by the Label words check; and
the source line's clocks. provenance-discipline: A Computed Position
Prints What Its Errors Earn no longer says the asteroids wait for
L-399, and a sentence saying why a figure is missing says the true
reason. Each skill's oldest of four version entries moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule. Every
sentence was read from the code at 571b9bf4 and b55109f2, and JPL's
answers fetched, before it was written.

NOT DONE HERE, AND WHY. ledger-and-session-records stays at 1.22: its
next version is the records session's (the coordination handoff's
queue, item 6), with the sentence on the run-record zone and the kinds
of session. orrery-coding-conventions is unchanged.

THE OBLIGATION TRAVELS. A Claude Code session reads each skill as the
file in the repo. This one read in full horizons-orbital-mechanics
1.12, orrery-coding-conventions 1.12, provenance-discipline 2.35,
safe-file-editing 1.14, agentic-pre-test 1.3, interactive-exhibit 1.28,
gallery-cache-builder 1.13 and ledger-and-session-records 1.22, each as
the manifest expected. The account's installed copies cannot be seen
from Code. The next session that loads skills from the account confirms
its copies read interactive-exhibit 1.29, gallery-cache-builder 1.14,
horizons-orbital-mechanics 1.13 and provenance-discipline 2.36, and,
from v3.115, orrery-coding-conventions 1.12, before work that fires
them.

The header stamp and the SHA anchor move with this entry.

Version history: v3.115 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-02 when
v3.121 made a fourth entry.)

v3.119 (October 31, 2026): No rule changed in this document. ONE
skill bump, one version (L-485, carrying L-461, L-443 and L-501):
gallery-cache-builder 1.14 -> 1.15. THE WEBSITE'S NIGHT WRITTEN INTO
THE SKILL; THE ORRERY'S ROUNDING, ITS SECOND NIGHTLY LINE AND THE HOLD
BUILT.

WHAT PROMPTED IT. The orrery's Claude Code session of Oct 31, built on
orrery f4994ffc with the gallery at c1c578f5 read only, from
documentation/COORD_L485_orrery_rounding_hold_pins_brief_20261031.md.
The website's nightly run was built by the gallery session of Oct 31
and ran clean on GitHub that day (commit c1c578f5). gallery-cache-builder
1.14 still said the builder runs only by hand ("manual, as of August 10
2026") and that the deletions-only guard was designed and not built; a
session following it would tell Tony the builder never runs unattended.
That is the wrong-sentence kind (ledger-and-session-records, A Wrong
Sentence in a Skill), so it is bumped here; a gallery session reads
the skills and does not edit them.

WHAT CHANGED. gallery-cache-builder: Operating mode rewritten (the
builder runs every night at 08:17 UTC on GitHub's computer through
daily_run.py --night, and the deletions-only guard is built in the
night's gate); the routines that said "by hand" say what the gate does
at night; Layer 3 is live again in the GitHub Action form; the
Validation stance names the night's log; The Daily Run's Steps gains
the night form, the guest book skipped by Tony's ruling of Oct 31, the
runner form of pull matches push, and L-461's second honest cause of a
mismatch, not yet pulled. Riding the bump, from L-443's and L-501's
closes: a comet is drawn from its elements of today; a new body the
room draws from its elements onboards on a Daily Run; a config change
turns the Solar System figures check red too; the orrery's orbit cache
is saved in text mode. And from this session: the orrery's export marks
a held body (schema 4), which the builder does not honour yet. The
skill's oldest of four version entries, 1.12, moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule. Every
sentence was read from the code at f4994ffc and c1c578f5 before it was
written.

Not a skill, built the same session: the export's rounding of a
conversion that carries into a new leading digit (L-484, L-503;
constants_rows._to_place, and test_constants_rounding.py, a new
checker row); the dashboard's second nightly line, the website's; the
orrery workflow's concurrency group; and the hold (L-485; Tony's
ruling of Oct 31, 18:38, "we hold only where a project choice
matters"): a period JPL gives differently is taken, an identity it no
longer gives as the list does holds that one body.

NOT DONE HERE, AND WHY. horizons-orbital-mechanics stays at 1.13: the
periodic comets' record pins (the brief's section 4) moved to the next
orrery session, so Small-Body Record Pinning stays true; the hold's
lines for its next version are carried on L-485.
ledger-and-session-records stays at 1.22, its next version the records
session's.

THE OBLIGATION TRAVELS. A Claude Code session reads each skill as the
file in the repo. This one read in full safe-file-editing 1.14,
agentic-pre-test 1.3, ledger-and-session-records 1.22,
provenance-discipline 2.36 with references/figures.md,
horizons-orbital-mechanics 1.13, gallery-cache-builder 1.14 and
orrery-coding-conventions 1.12, each as the manifest expected. The
account's installed copies cannot be seen from Code. The next session
that loads skills from the account confirms its copy reads
gallery-cache-builder 1.15, and, from v3.118, interactive-exhibit 1.29,
horizons-orbital-mechanics 1.13 and provenance-discipline 2.36, before
work that fires them.

The header stamp and the SHA anchor move with this entry.

Version history: v3.116 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-02 when
v3.122 made a fourth entry.)

v3.120 (November 1, 2026): No rule changed in this document. ONE
skill bump, one version (L-484, with L-485): gallery-cache-builder
1.15 -> 1.16. THE LESSON OF THE WEBSITE'S RED NIGHTS WRITTEN INTO THE
SKILL; THE ORRERY'S BACKSTOP LINE BUILT; THE COMETS' TEST RUN, THEIR
SWITCH NOT BUILT.

WHAT PROMPTED IT. The orrery's Claude Code session of Nov 1, built on
orrery 6a434ed8 with the gallery at b6574a0f read only, from
documentation/COORD_L470_orrery_comet_pins_backstop_brief_20261101.md.
On Nov 1 the website's night went red twice ("1 of 36 gating checkers
FAILED: Display figures") on a served number the orrery's export had
changed on purpose, Earth's inner Van Allen belt, 9,600 km to 10,000
km: the website's acceptance lines and hover fixture still held the
old number. The gallery session wrote the lesson on L-484 for the
orrery's skills, which a gallery session does not edit. And Tony ruled
at noon (12:04 Chicago) that each nightly schedule gains a second line
and the morning pulls without waiting for the run.

WHAT CHANGED. gallery-cache-builder: a new section, A Served Number
That Changes on Purpose (a number the export changes on purpose is
looked for in the website's checks before the push; the brief for the
change names the pins that move, or says none does and how that was
found; a change meant to move nothing is proved by a diff of the
export). Under The Daily Run's Steps, the night form: the morning does
not wait for the night, because GitHub's schedule is best-effort (its
page quoted, the three late starts named), and a dropped night is
caught by a second scheduled line, the orrery's at 11:17 UTC, the
website's at 12:17 with its next gallery session. The skill's oldest
of four version entries, 1.13, moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule. Every
sentence was read from the code at 6a434ed8 and b6574a0f, and GitHub's
page fetched, before it was written.

Not a skill, built the same session: the orrery workflow's second
scheduled line, `cron: '17 11 * * *'` (L-485). And the test of the six
periodic comets asked by designation with JPL's CAP directive (L-470):
24 answers, four forms for each of Tempel 2, Schaumasse, Howell,
Churyumov-Gerasimenko, Halley and Encke, every one live on JPL's clock
of Nov 1 and naming today's pinned record
(documentation/CHECK_L470_comet_cap_answers_20261101.md).

NOT DONE HERE, AND WHY. The comets' switch from record number to
designation (the brief's sections 4.5 to 4.9) was not built: reading
the readers found that the orrery's plotting knows a periodic comet by
its record number or its id_type in places the brief did not list
(`_is_comet`, and the comet-tail tests in palomas_orrery.py), so the
switch needs a sweep of those and Tony's look at a plot, more than the
session's room. The brief's rule is to stop before section 4 rather
than leave it half built. So horizons-orbital-mechanics stays at 1.13,
and its Small-Body Record Pinning stays true. ledger-and-session-records
stays at 1.22, its next version the records session's.

THE OBLIGATION TRAVELS. A Claude Code session reads each skill as the
file in the repo. This one read in full safe-file-editing 1.14,
agentic-pre-test 1.3, ledger-and-session-records 1.22,
provenance-discipline 2.36 with references/figures.md,
horizons-orbital-mechanics 1.13, gallery-cache-builder 1.15 and
orrery-coding-conventions 1.12, each as the manifest expected. The
account's installed copies cannot be seen from Code. The next session
that loads skills from the account confirms its copy reads
gallery-cache-builder 1.16, and, from v3.118, interactive-exhibit 1.29,
horizons-orbital-mechanics 1.13 and provenance-discipline 2.36, before
work that fires them.

The header stamp and the SHA anchor move with this entry.

Version history: v3.117 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-02 when
v3.123 made a fourth entry.)

v3.121 (November 2, 2026): ONE rule added to this document: Token
Economy [QUALITY], in Part 2 after Method Belongs to the Skill, with
two rows in the Anti-Patterns table. No skill bump. TOKENS SPENT WHERE
THEY BUY VERIFICATION OR A DECISION, AND COUNTED.

WHAT PROMPTED IT. Tony, Nov 2, 09:24 Chicago, in the coordinating
session (Claude Fable 5.1, orrery fd3551cc and gallery b7ddf775 read
live), after it had written a 176-line brief for a Code session to
change one marker symbol and dropped it when he asked for a patch
instead: "I am becoming very concerned about the environmental cost
of token generation ... I would like to make part of our protocol
token economy." Asked whether the rule should carry a measured half,
a token count in every Code report and run record: "yes" (09:29).

WHAT CHANGED. The section's one sentence and its seven instances: the
smallest instrument; no speculative documents; a skill read in the
parts the job needs; tool output sliced, not loaded; records at the
reader's length; cross-model review for domain uncertainty; and the
count, as Claude Code prints it, in the report and in the run record.
The orrery's CLAUDE.md, the Code door, amends two sentences to match:
a skill is read in full when its rules govern the work and in parts
otherwise, and the report ends with the count. L-506 opens for it.
ledger-and-session-records carries the shape of the count in the
report and the run record at its next version, the records session's.

THE OBLIGATION TRAVELS. The Project's instructions on claude.ai read
v3.120 until Tony pastes this version in; a chat session reads the
Project page, so the rule reaches chat sessions only then. No skill
changed; nothing to reinstall.

The header stamp and the SHA anchor move with this entry.

Version history: v3.118 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-03 when
v3.124 made a fourth entry.)

v3.122 (November 2, 2026): No rule changed in this document. ONE
sentence added to Token Economy [QUALITY], after its instances:
where the table of method, model and effort lives. No skill bump.
THE TABLE MADE FINDABLE FROM THE PROTOCOL AND THE DASHBOARD.

WHAT PROMPTED IT. Tony, Nov 2, 10:01 Chicago, in the coordinating
session (Claude Fable 5.1): "What would help would be recommendations
regarding model and effort as well as method meaning snippet, patch or
Code for our various actions and tasks." That session wrote the table,
placed it as METHOD_MODEL_EFFORT.md at the orrery's root, and left its
wiring to a patch by an Opus session, by the table's own row for
records-only work (HANDOFF_coordination_20261102_morning.md, section
8).

WHAT CHANGED. Token Economy gains one sentence naming the table and
where it opens. The dashboard's documents list gains the table's row
after Running a Patch File (palomas_orrery_dashboard.py, LOCAL_DOCS).
L-506 records the second slice. Built by the coordinating session of
Nov 2, afternoon (Claude Opus 5.5), on orrery 7277aa4c, as
patch_L506_2_method_table.py.

THE OBLIGATION TRAVELS. The Project's instructions on claude.ai read
v3.121 until Tony pastes this version in. No skill changed; nothing to
reinstall.

The header stamp and the SHA anchor move with this entry.

Version history: v3.119 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-04 when
v3.125 made a fourth entry.)

v3.123 (November 2, 2026): No rule changed in this document. FOUR
skill bumps, one version each (L-507, carrying L-505):
interactive-exhibit 1.29 -> 1.30, orrery-coding-conventions 1.12 ->
1.13, horizons-orbital-mechanics 1.13 -> 1.14, gallery-cache-builder
1.16 -> 1.17. HISTORICAL MISSIONS, SLICE 1: AN ENDED MISSION DRAWN AS
VOYAGER IS, ITS MARKER WHERE IT WAS ON ITS LAST DAY; AND THE X MARKS
WRITTEN INTO THE SKILLS.

WHAT PROMPTED IT. The Claude Code session of Nov 2, evening (Claude
Opus 5.5), through the python_work door, built on orrery 15dc8e34 and
gallery c77f87f6, from
documentation/COORD_L507_gallery_historical_missions_slice1_brief_20261102.md.
Tony's rulings of Nov 2 (14:32, and the Fable talk after it): past
voyages are drawn in the Solar System room on today's date over the
mission's own dates, an ended mission's marker where it was on its
last day. The brief's end-date check stopped the session once: JPL's
positions for Galileo run nine days past its impact into Jupiter, on a
path leaving Jupiter as if it never hit. Tony: "Yes stop at impact".
And L-505's two skill corrections, re-homed to this session when L-505
closed.

WHAT CHANGED. interactive-exhibit: the Frame HUD row's right end is a
ruler keying x marks on the axis lines, the edge numbers off (L-505);
the Historical missions group after the Spacecraft; every spacecraft's
box carries the dates sentence; and An ended mission, end to end, from
the orrery's mission_end to the text box Tony approved
(documentation/WORDS_L507_historical_missions_20261102.md).
orrery-coding-conventions: the Marker Symbol Convention's cross row is
info markers alone and a new x row holds the coordinate ticks; an ended
mission's marker is the spacecraft's open diamond. horizons-orbital-
mechanics: An Ended Mission Ends on Its mission_end, under How a Path's
Events Are Found. gallery-cache-builder: an ended mission's last day
asked for itself (fetch_path_last_day). Each skill's oldest of four
version entries (1.27, 1.10, 1.11 and 1.14) moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule. Every
sentence was read from the code, or from JPL's and NASA's answers of
Nov 2, before it was written.

THE OBLIGATION TRAVELS. This session read each skill as the file in the
repo, each as the manifest expected: interactive-exhibit 1.29,
gallery-assembler 1.3, gallery-cache-builder 1.16,
horizons-orbital-mechanics 1.13, orrery-coding-conventions 1.12,
provenance-discipline 2.36, safe-file-editing 1.14, agentic-pre-test
1.3 and ledger-and-session-records 1.22. The account's installed copies
cannot be seen from Code. Tony reinstalls the four bumped skills
(Settings > Skills) and pastes this version into the Project's
instructions on claude.ai; the next session that loads skills from the
account confirms its copy reads interactive-exhibit 1.30,
orrery-coding-conventions 1.13, horizons-orbital-mechanics 1.14 and
gallery-cache-builder 1.17 before work that fires them.

The header stamp and the SHA anchor move with this entry.

Version history: v3.120 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-04 when
v3.126 made a fourth entry.)

v3.124 (November 3, 2026): No rule changed in this document. ONE
skill bump: horizons-orbital-mechanics 1.14 -> 1.15 (L-476). THE
ORRERY'S PLOT DRAWS A PLANNED PATH BY ITS PLAN, ONLY AROUND THE SUN.

WHAT PROMPTED IT. The Claude Code session of Nov 3, afternoon (Claude
Opus 5.5), through the python_work door, built on orrery 81fa7b8a and
gallery 3a211a8c, from
documentation/COORD_L476_orrery_plots_by_path_plan_brief_20261103.md.
Tony's rulings of Oct 23 (one path rule, the orrery's; solid to today,
dashed after), of Oct 24 (the orrery's dates match the website's), and
of Nov 3, 12:06 Chicago, on whether only Sun-centred plots switch to
the plan: "yes and the orrery and the website should both follow
this."

WHAT CHANGED. horizons-orbital-mechanics: A Plan Draws a Path Only
Around the Sun, under How a Path's Events Are Found; and the 30-day
cycle's list of a plan's inputs, which no longer carries a typed end.
Its oldest of four version entries (1.12) moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule. Every
sentence was read from path_plan.py, path_drawing.py and the website's
builder at 3a211a8c, and from Galileo drawn from JPL that afternoon,
before it was written.

THE OBLIGATION TRAVELS. This session read each skill as the file in the
repo, each as the manifest expected: horizons-orbital-mechanics 1.14,
orrery-coding-conventions 1.13, gallery-cache-builder 1.17,
provenance-discipline 2.36, safe-file-editing 1.14, agentic-pre-test
1.3 and ledger-and-session-records 1.22. Tony reinstalls
horizons-orbital-mechanics (Settings > Skills) and pastes this version
into the Project's instructions on claude.ai; the next session that
loads it from the account confirms its copy reads 1.15 before work
that fires it.

The header stamp and the SHA anchor move with this entry.

Version history: v3.121 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-05 when
v3.127 made a fourth entry.)

v3.125 (November 4, 2026): No rule changed in this document. ONE
skill bump: horizons-orbital-mechanics 1.15 -> 1.16 (L-510, part 1). A
SMALL BODY IS DRAWN AS A PATH OR AN ORBIT BY ITS DATABASE e.

WHAT PROMPTED IT. The Claude Code session of Nov 4 (Claude Opus 5.5),
through the python_work door, built on orrery eab623f5 and gallery
5abca2c6, from
documentation/COORD_L510_drawn_by_eccentricity_brief_20261103.md.
Tony's rulings of Nov 3, 15:33 to 15:55 Chicago ("They should be drawn
as all the Hyperbolic objects"; "How does JPL determine the class? By
e"), and of Nov 4, at the brief's stop point, on which e: "Use the e
that JPL classes by: the orbit solution's eccentricity in JPL's
small-body database, refreshed on the 30-day cycle. Not today's
heliocentric osculating e."

WHAT CHANGED. horizons-orbital-mechanics: A Small Body Is Drawn by Its
Database e, a new section (the rule's one home, path_or_orbit.py; which
e and why not today's, McNaught's numbers; the store and its 30-day
cycle in period_fetch.py; the named failure; two sides of 1 refused by
name; the first run, where only piece C of C/2025 K1 changed side).
Which Record Serves a Body, the Period Fetch's bullet and A Comet on an
Open Path follow it; and L-485's carried sentence: the orrery's drawing
of a plan keeps the website's daily tail and leaves out only its
last-day pair. Its oldest of four version entries (1.13) moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule. Every
sentence was read from the code built that day and from JPL's answers
of Nov 4 before it was written.

THE OBLIGATION TRAVELS. This session read each skill as the file in the
repo, each as the manifest expected: horizons-orbital-mechanics 1.15,
orrery-coding-conventions 1.13, gallery-cache-builder 1.17,
provenance-discipline 2.36, safe-file-editing 1.14, agentic-pre-test
1.3 and ledger-and-session-records 1.22. Tony reinstalls
horizons-orbital-mechanics (Settings > Skills) and pastes this version
into the Project's instructions on claude.ai; the next session that
loads it from the account confirms its copy reads 1.16 before work
that fires it.

The header stamp and the SHA anchor move with this entry.

Version history: v3.122 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-06 when
v3.128 made a fourth entry.)

v3.126 (November 4, 2026): No rule changed in this document. ONE
skill bump: horizons-orbital-mechanics 1.16 -> 1.17 (L-512, part 1 and
slice a's part A1). THE SAVED-PATH FILE IS RETIRED, AND EVERY JPL
QUESTION IN THE REPOSITORY IS ASKED FRESH.

WHAT PROMPTED IT. Two Claude Code sessions of Nov 4 (Claude Opus 5.5),
through the python_work door. Part 1, built on orrery 3fb14c26, from
documentation/COORD_L512_jpl_fallbacks_brief_20261104.md: the orrery's
plot decides path or orbit by the e of a body's typed elements when JPL's
database has no record (6AC4721). Part A1, built on orrery 79018c0c, from
documentation/COORD_L512_slice_a_prompt_20261104.md, on Tony's rulings of
Nov 4, 12:36 to 12:56 Chicago, in
documentation/MAP_L512_jpl_fallbacks_20261104.md. Ruling 0: "a heavy file
that is wrong and nobody reads is a bad breadcrumb leading nowhere." And
the prompt's change to the rulings: "the fresh switch's check covers the
whole repository".

WHAT CHANGED. horizons-orbital-mechanics: under Which Record Serves a
Body, the L-470 paragraph no longer sends a session to compare saved
paths in data/orbit_paths.json, which is retired, and the skip lists are
five (SKIP_HORIZONS_TRAJECTORY went with the file's writer; Gonggong's
line corrected to its removal of Oct 23). Under A Small Body Is Drawn by
Its Database e, the named failure carries part 1's second link. Under
Query Mechanics, nine calls that asked without the fresh switch, and
test_orbit_cache.TestFreshCalls, which now holds every .py in the
repository to it on Python's parser. Its oldest of four version entries
(1.14) moved to documentation/SKILL_HISTORIES.md, by the three-entry
rule. Every sentence was read from the code at 79018c0c and the session's
own edits before it was written.

THE OBLIGATION TRAVELS. This session read each skill as the file in the
repo, each as the manifest expected: horizons-orbital-mechanics 1.16,
orrery-coding-conventions 1.13, gallery-cache-builder 1.17,
provenance-discipline 2.36, safe-file-editing 1.14, agentic-pre-test
1.3 and ledger-and-session-records 1.22. Tony reinstalls
horizons-orbital-mechanics (Settings > Skills) and pastes this version
into the Project's instructions on claude.ai; the next session that
loads it from the account confirms its copy reads 1.17 before work
that fires it.

The header stamp and the SHA anchor move with this entry.

Version history: v3.123 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-07 when
v3.129 made a fourth entry.)

v3.127 (November 5, 2026): No rule changed in this document. THREE
skill bumps, one session's: horizons-orbital-mechanics 1.17 -> 1.18,
gallery-cache-builder 1.17 -> 1.18 and interactive-exhibit 1.30 ->
1.31 (L-507, more voyages, with L-510's carried sentences). FIVE MORE
ENDED MISSIONS ON THE WEBSITE, AND JPL'S LAST WEEKS READ BEFORE ITS
LAST DAY IS TRUSTED.

WHAT PROMPTED IT. The Claude Code session of Nov 5 (Claude Opus 5.5),
through the python_work door, built on orrery fb0a8dce and gallery
3660993e, from
documentation/COORD_L507_historical_missions_more_voyages_brief_20261105.md:
Pioneer 10, Pioneer 11, Rosetta, DART and Akatsuki. Tony's rulings of
Nov 5: "A. but indicate the craft is still flying but not tracked."
(15:17 Chicago); "Akatsuki stays in. mission_end = 2025-09-18"; and,
that evening, after JPL's positions for Akatsuki were found to stop
following Venus on 2025-07-31, "cut the path at 2024-04-26, the last
day JPL's solution is fitted to tracking" and "The Sun-pass filter is
accepted, on your BepiColombo measurement."

WHAT CHANGED. horizons-orbital-mechanics: An Ended Mission Ends on Its
mission_end takes the agency's own page, with cases for a craft that
flew on (end_note), an end after JPL's data, a page with several dates,
and JPL's last weeks read before its last day is trusted (path_cutoff,
cutoff_note); A Capture's Passes of the Sun Are Its Loops, new
(riding_passes); piece C's website drawing corrected against L-484.
gallery-cache-builder: the mirror's side change across e = 1 and the
offline test's comparison by name (L-510's carried sentence), the
mirror's new fields, and a path cut before its mission ended.
interactive-exhibit: the ended box's day from mission_end, the
end_note, and a cut path's opening in Tony's words. Each skill's oldest
of four version entries moved to documentation/SKILL_HISTORIES.md, by
the three-entry rule. Every sentence was read from the code, JPL's
answers of Nov 5 and the session's checks before it was written.

THE OBLIGATION TRAVELS. This session read each skill as the file in the
repo, each as the manifest expected: horizons-orbital-mechanics 1.17,
gallery-cache-builder 1.17, interactive-exhibit 1.30, gallery-assembler
1.3, orrery-coding-conventions 1.13, provenance-discipline 2.36,
safe-file-editing 1.14, agentic-pre-test 1.3 and
ledger-and-session-records 1.22. Tony reinstalls the three bumped
skills (Settings > Skills) and pastes this version into the Project's
instructions on claude.ai; the next session that loads them from the
account confirms its copies read 1.18, 1.18 and 1.31 before work that
fires them.

The header stamp and the SHA anchor move with this entry.

Version history: v3.124 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-07 when
v3.130 made a fourth entry.)

v3.128 (November 6, 2026): No rule changed in this document. ONE
skill bump: interactive-exhibit 1.31 -> 1.32 (L-513, the Moon's
standards). AN ORBITAL PERIOD UNDER A YEAR PRINTS IN DAYS ONLY.

WHAT PROMPTED IT. The Claude Code session of Nov 6 (Claude Opus 5.5),
through the python_work door, built on orrery 1422a96 and gallery
6c93d0a, from documentation/COORD_stage14_moon_standards_brief_20261106.md,
brought the Moon to the other bodies' standards; its period printed
"0.08 years (27 days)". At his look Tony ruled, in his run record
documentation/WHERE_WE_ARE_11-6-26_1625_run_record.md: "My ruling on
periods under a year: print them in days only, with no years figure,
for every moon, in the orrery and on the website. The days keep the
digits the rule earns, so the Moon reads '27 days'."

WHAT CHANGED. interactive-exhibit: the period bullet gains the
days-only form, "M days" for "N years (M days)", fetched or typed; the
orrery decides (orbital_period.days_only, the rule's one home, the full
period against the Julian year) and the export serves the choice as the
period's days_only, with years null, so the page decides nothing. On
Nov 6 that was Mercury, Venus, the Moon, 2025 PN7 and Apophis. The same
bullet's sentence that the Moon has no period to serve is corrected,
and so is the words-and-link bullet's, that no box carries the
description: the Moon's box does. Both were carried on L-513 for this
version.
Its oldest of four version entries (1.29) moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule. Every
sentence was read from the code with this session's edits, at orrery
f87d3aee and gallery 0f99f2b5, before it was written.

THE OBLIGATION TRAVELS. This session read each skill as the file in the
repo, each as the manifest expected: interactive-exhibit 1.31,
horizons-orbital-mechanics 1.18, provenance-discipline 2.36,
safe-file-editing 1.14, agentic-pre-test 1.3 and
ledger-and-session-records 1.22. Tony reinstalls interactive-exhibit
(Settings > Skills) and pastes this version into the Project's
instructions on claude.ai; the next session that loads it from the
account confirms its copy reads 1.32 before work that fires it.

The header stamp and the SHA anchor move with this entry.

Version history: v3.125 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-07 when
v3.131 made a fourth entry.)

v3.129 (November 7, 2026): No rule changed in this document. ONE
skill bump: interactive-exhibit 1.32 -> 1.33 (L-515, one nested tree,
step 1 and step 2a's part 2). THE WEBSITE'S ROOMS BECOME ONE TREE: ONE
DRAWER FOR EVERY CENTRE, AND EACH OBJECT UNDER THE CENTRE JPL SERVES IT
AROUND.

WHAT PROMPTED IT. The Claude Code session of Nov 7 (Claude Opus 5.5),
through the python_work door, built on orrery 9117505a and gallery
9c6093af, from documentation/COORD_L515_steps1_2a_brief_20261107.md, on
Tony's twelve rulings of Nov 7 on L-515. Its question at the start,
whether a gallery session may make this bump in the orrery: "Yes, bump
it here". His instruction after part 2: "Then stop here: make the
interactive-exhibit skill bump now, with parts 1 and 2's rules. Part 3
goes to a fresh session after I've looked at part 2 on my phone."

WHAT CHANGED. interactive-exhibit: a new rule, One drawer for every
centre -- one builder and one plan for the root and the Sun and Earth;
a fixed row for the centre in every centre, Earth's new; the trail line
"Solar system > Earth"; "Centre on <name>" where "Enter the <name> room"
stood, and "Not built yet" on a centre in the tree with none built,
both read from the config; the root's ticks kept on leaving by Centre
on and put back once (rulings 2 and 10); and two rules of method the
brief asked the session to write, a centre's children listed after its
shells and which Reset a centre gets. Under Only two tools write the
served config, the store writer's parent path, which accepts only the
object's own center_slug (ruling 6), held by the gallery run's new Tree
parents check. Its oldest of four version entries (1.30) moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule. Every
sentence was read from the gallery's code with this session's edits
before it was written.

THE OBLIGATION TRAVELS. This session read each skill as the file in the
repo, each as the manifest expected: interactive-exhibit 1.32 in full,
gallery-cache-builder 1.18 in the parts its brief named,
safe-file-editing 1.14 and ledger-and-session-records 1.22. Tony
reinstalls interactive-exhibit (Settings > Skills) and pastes this
version into the Project's instructions on claude.ai; the next session
that loads it from the account confirms its copy reads 1.33 before
work that fires it.

The header stamp and the SHA anchor move with this entry.

Version history: v3.126 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-08 when
v3.132 made a fourth entry.)

v3.130 (November 7, 2026): No rule changed in this document. ONE
skill bump: interactive-exhibit 1.33 -> 1.34 (L-515, one nested tree:
Tony's phone look at part 2, and step 2a's part 3). THE ROOT HOLDS THE
SUN: ITS SHELLS ARE ROWS IN THE SOLAR SYSTEM ROOM, AND A DRAWER LISTS
EVERYTHING AFTER ITS CENTRE BY DISTANCE.

WHAT PROMPTED IT. The Claude Code session of Nov 7, evening (Claude
Opus 5.5), through the python_work door, built on orrery cba62f22 and
gallery 49d1bae1, from Tony's prompt of 17:47 Chicago and
documentation/COORD_L515_steps1_2a_brief_20261107.md. His phone look
at part 2: "Sun direction line, Earth room. Make it reach about 10
percent past the farthest orbit or shell currently drawn"; "Order
everything after the fixed centre row by distance, moons included ...
This replaces the rule 'shells, then moons' in interactive-exhibit
1.33, so correct the skill too"; "Remove 'Not built yet' and 'No room
or cards yet.'" Asked in the session whether the Moon goes by strict
distance, which puts it after the magnetotail: "Strict distance". Then
part 3, his ruling 7.

WHAT CHANGED. interactive-exhibit: a centre's children placed by
distance among its shells; a body with no centre built shows nothing
where Centre on would be; the Earth room's Sun line follows the ticks;
the Sun's shells as rows in the root, placed by distance
(placeShells); how the root frames a shell beside the planets (method:
whole, at 10 percent, a body where it is now at 20); ?exhibit=sun as an
address that opens the root on the Sun's own opening
(EXHIBIT_ADDRESSES), the Sun room's row in EXHIBITS gone; the root's
Reset closing the text box. Its oldest of four version entries (1.31)
moved to documentation/SKILL_HISTORIES.md, by the three-entry rule.
Every sentence was read from the gallery's code with this session's
edits before it was written.

THE OBLIGATION TRAVELS. This session loaded interactive-exhibit from
the account and it read 1.33, as the manifest expected, discharging
v3.129's obligation; it read gallery-cache-builder 1.18 in the parts its
prompt named, safe-file-editing 1.14 and ledger-and-session-records
1.22. Tony reinstalls interactive-exhibit (Settings > Skills) and pastes
this version into the Project's instructions on claude.ai; the next
session that loads it from the account confirms its copy reads 1.34
before work that fires it.

The header stamp and the SHA anchor move with this entry.

Version history: v3.127 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-08, night, when
v3.133 made a fourth entry.)

v3.131 (November 7, 2026, night): No rule changed in this document.
ONE skill bump: interactive-exhibit 1.34 -> 1.35 (L-515, one nested
tree, part 4, with L-165, site continuity). PAST THE SERVED WINDOW A
ROOM DRAWS AT THE LAST DAY ITS DATA COVERS, AND SAYS SO.

WHAT PROMPTED IT. The Claude Code session of Nov 7, night (Claude Opus
5.5), through the python_work door, built on orrery 4ac3903a and
gallery 722ad57b, from Tony's prompt of 19:50 Chicago and part 4 of
documentation/COORD_L515_steps1_2a_brief_20261107.md, on Tony's ruling
of Nov 7, 12:53 Chicago, on L-165: "Yes." Past the served window a room
draws at the last day its data covers and says so plainly; it never
goes blank.

WHAT CHANGED. interactive-exhibit: a new paragraph under What a Room
Opens On Is Served: the page asks gallery/scene_moment.js for the
moment it hands the driver -- the minute asked, or, past the window's
end, the window's last whole minute -- while the resolver stays
unchanged and still refuses anything outside the window (method: the
page chooses inside the gate); a frozen room says so under its title
and right under its heading in the i panel; the two sentences that say
"today" take the frozen room's words; the Mode 5 knob ?freeze=1; the
gallery run's Scene moment check, which asks the real resolver, and the
walk. Riding the same bump, Tony's three asks of the same night: a
frozen comet's span sentence names the day its data was fetched; the
text box is opaque, and the HUD row hides while the box covers its
triad or ruler; and parent groups in the Solar System room's drawer, a
sub-group naming its parent in "in" (Comets over the six comet groups,
Spacecraft over Active missions and Historical missions, Apollo and
Amor asteroids over those two), counted, reset and found through their
sub-groups. Its oldest of four version entries (1.32) moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule. Every
sentence was read from the gallery's code with this session's edits
before it was written.

THE OBLIGATION TRAVELS. This session loaded interactive-exhibit from
the account and it read 1.34, as the manifest expected, discharging
v3.130's obligation; it read gallery-assembler 1.3,
safe-file-editing 1.14 and ledger-and-session-records 1.22. Tony
reinstalls interactive-exhibit (Settings > Skills) and pastes this
version into the Project's instructions on claude.ai; the next session
that loads it from the account confirms its copy reads 1.35 before
work that fires it.

The header stamp and the SHA anchor move with this entry.

Version history: v3.128 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-09, when v3.134 made
a fourth entry.)

v3.132 (November 8, 2026): No rule changed in this document. ONE
skill bump: interactive-exhibit 1.35 -> 1.36 (L-517, the lobby for a
first-time phone visitor, part 1). THE SOLAR SYSTEM PICTURES SIT BESIDE
THEIR ROWS IN THE SOLAR SYSTEM ROOM'S DRAWER.

WHAT PROMPTED IT. The Claude Code session of Nov 8 (Claude Opus 5.5),
through the python_work door, built on orrery c275fcb7 and gallery
e9d0c5e2, from Tony's prompt of that afternoon and part 1 of
documentation/COORD_L517_lobby_brief_20261108.md, on his rulings 4 and
5 of Nov 8 on L-517: the pictures go into the live tree, "temporary
drawers ... groups with the items upon opening them", "beside its row.
It's temporary but not quick." His order of 11:03: "I would say the
picture first then the lobby."

WHAT CHANGED. interactive-exhibit: a new bullet under The Solar System
room's drawer, Saved pictures beside their rows: every Solar System
card that is not a live room's sits in a fold under its body's row,
placed by one field on its gallery metadata entry, drawer_row (which
row is method, written out); a picture mark on the fold, an arrow where
a tick box would be, one line saying each opens on its own page, closed
when the room opens; a phone offered a card's portrait twin and a
desktop its landscape one, by the gallery's own rule
(gallery/picture_folds.js); Find finding a picture's words, adding rows
only when no body or group matches by its own; Back returning to the
room as it was left, and index.html's way back on a card the room
opened; each fold leaving its row when the encounter that replaces it
is built. Checked by the gallery run's new Picture folds row and the
walk's section 29. Its oldest of four version entries (1.33) moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule. Every
sentence was read from the gallery's code with this session's edits
before it was written.

THE OBLIGATION TRAVELS. This session loaded interactive-exhibit from
the account and it read 1.35, as the manifest expected, discharging
v3.131's obligation; it read gallery-pipeline 1.2 in the parts on
gallery_metadata.json, safe-file-editing 1.14 and
ledger-and-session-records 1.22. Tony reinstalls interactive-exhibit
(Settings > Skills) and pastes this version into the Project's
instructions on claude.ai; the next session that loads it from the
account confirms its copy reads 1.36 before work that fires it.

The header stamp and the SHA anchor move with this entry.

Version history: v3.129 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-09, evening, when
v3.135 made a fourth entry.)

v3.133 (November 8, 2026, night): No rule changed in this document.
ONE skill bump: interactive-exhibit 1.36 -> 1.37 (L-518, the shared
scene link). THE ADDRESS CARRIES THE ROWS TICKED AND THE MINUTE SHOWN.

WHAT PROMPTED IT. The Claude Code session of Nov 8, night (Claude Opus
5.5), through the python_work door, built on orrery 0283834d and gallery
d96b9989, from Tony's prompt of that night and
documentation/DESIGN_shared_view_rulings_20261029.md, section 7 first,
read again against the one tree (L-515) and the freeze (L-165); his
go-ahead to the link described: "Go ahead".

WHAT CHANGED. interactive-exhibit: a new paragraph under What a Room
Opens On, The Shared Scene Link: ?show= (every row ticked, by key) and
?at= (the minute shown, UTC), written by the page with replaceState, at
once when the room opens and the rows at every tick and Reset; a room
opened from a link draws them, with a third line under the title, "Tap
to update.", bringing the visitor's now (Tony's first phone look: the
first build's "as shared" on the title's own line did not take the tap); a minute older than the served
window opens at now and says so, one past it freezes by the freeze's
rule, a row the room no longer has is named; a minute the tab wrote
itself opens at now; Reset keeps the room's own opening. Checked by the
gallery run's new Scene address row and walked
(walk_scene_address.js). And 1.36's sentence "The Explorer's own page
keeps its chain", received on L-518 from L-517's close, corrected: it
draws none since L-517 part 3. Its oldest of four version entries (1.34)
moved to documentation/SKILL_HISTORIES.md, by the three-entry rule.
Every sentence was read from the gallery's code with this session's
edits before it was written.

THE OBLIGATION TRAVELS. This session read interactive-exhibit 1.36 from
the repo's copy, as a Code session does, so v3.132's obligation (a
session that loads the account's copy confirms it reads 1.36) is not
discharged and is overtaken by this one; it read gallery-assembler 1.3,
safe-file-editing 1.14 and ledger-and-session-records 1.22 in the parts
the work needed. Tony reinstalls interactive-exhibit (Settings > Skills)
and pastes this version into the Project's instructions on claude.ai;
the next session that loads it from the account confirms its copy reads
1.37 before work that fires it.

The header stamp and the SHA anchor move with this entry.

Version history: v3.130 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-10, when v3.136 made
a fourth entry.)

v3.134 (November 9, 2026): No rule changed in this document. ONE
skill bump: interactive-exhibit 1.37 -> 1.38 (L-519, Featured's
rethink). SCENES: A SHARED LINK KEPT AS A CARD, IN THE TREE AND ON
FEATURED.

WHAT PROMPTED IT. The Claude Code session of Nov 9 (Claude Opus 5.5),
through the python_work door, built on orrery c7cf3490 (Tony's ledger
commit of that morning, not yet pushed) and gallery 6a153716, from
Tony's prompt of that morning and L-519's design talk of Nov 9; his
go-ahead to the window and the group described: "Go ahead".

WHAT CHANGED. interactive-exhibit: a new bullet under The Solar System
room's drawer, Scenes: a card in gallery_metadata.json marked "scene":
true, its live address a shared link with no minute; made by the
gallery editor's New Scene window (tools/scene_card.py, the gallery
run's new Scene cards row), which takes the website's address and the
minute off the pasted link, names any row it cannot find, refuses a
link already on a card and suggests a name; listed in one fold, Scenes,
under the Sun's row ahead of its saved pictures, a tap opening the
link at the visitor's now and Back returning to the room at Scenes
(PictureFolds.returnFor); with Featured on, also a card on the lobby's
Featured. A fold now has an id of its own; Find counts a scene apart.
Checked by the Picture folds row and the walk's section 30. And the
shared scene link's paragraph as the repo carried it after Tony's phone
look ("Tap to update."). Its oldest of four version entries (1.35)
moved to documentation/SKILL_HISTORIES.md, by the three-entry rule.
Every sentence was read from the gallery's code with this session's
edits before it was written.

THE OBLIGATION TRAVELS. This session loaded interactive-exhibit from
the account and it read 1.37, as the manifest expected, discharging
v3.133's obligation -- but it was 1.37's first cut: the repo's copy had
taken Tony's phone look under the same number, so the account's copy
still said "as shared". 1.38 carries the repo's words. It read
gallery-pipeline 1.2, safe-file-editing 1.14 and
ledger-and-session-records 1.22 in the parts the work needed. Tony
reinstalls interactive-exhibit (Settings > Skills) and pastes this
version into the Project's instructions on claude.ai; the next session
that loads it from the account confirms its copy reads 1.38 before work
that fires it.

The header stamp and the SHA anchor move with this entry.

Version history: v3.131 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-10, night, when
v3.137 made a fourth entry.)

v3.135 (November 9, 2026, evening): No rule changed in this document.
ONE skill bump: interactive-exhibit 1.38 -> 1.39 (L-519, Featured's
rethink, part 2). PLACES: A CARD BESIDE ONE OR SEVERAL ROWS, AND THE
GALLERY EDITOR'S TREE AS THE ROOM'S OWN DRAWER.

WHAT PROMPTED IT. The Claude Code session of Nov 9, evening (Claude Opus
5.5), through the python_work door, built on orrery 09fb6934 and gallery
66c9f698, from Tony's prompt and L-519's part 2, designed that afternoon
(14:53: "I should be able to put the ED138 scene next to the ED138 body
instead of the one scenes drawer"; 14:58: "can we put it next to more
than one body"; 15:00: "B so I can decide what goes where"). Before
building it told Tony how the tree would look and how a card is placed,
with the two calls the design left as method; he asked how a scene of
Voyager 1 past the Heliopause would sit, and ruled the Sun's shells and
the belt's cloud places too ("Yes we can add them"), asking that the
architecture take planet features later.

WHAT CHANGED. interactive-exhibit: a card's drawer_row is one place or a
list; a place is any row the Solar System room's drawer lists -- a body,
a group, one of the Sun's shells by its served shell key, the belt's
cloud by its drawing's name; a card shows in each place and is counted
once; a scene sits in a Scenes fold under each row it names, under the
Sun when it names none; Back returns to the fold a card was opened from.
The gallery editor's Solar System door lists the room's own drawer in
the website's order, and a card's form has Places in the drawer, Add
place... and Remove place (tools/drawer_places.py; the gallery run's new
Drawer places row). A planet's feature becomes a place the same way once
the Solar System room draws it as a row. And Tony's phone look of the
afternoon: Find shows a scene whose name holds a body's name beside the
body. Its oldest of four version entries (1.36) moved to
documentation/SKILL_HISTORIES.md, by the three-entry rule. Every sentence
was read from the gallery's code with this session's edits before it was
written.

THE OBLIGATION TRAVELS. This session loaded interactive-exhibit from the
account and it read 1.37, not the manifest's 1.38: the session had begun
before Tony reinstalled 1.38, and the account's copy on disk read 1.38,
byte for byte the repo's, so the session worked from that copy and said
so to Tony. It read gallery-pipeline, safe-file-editing and
ledger-and-session-records in the parts the work needed. Tony reinstalls
interactive-exhibit (Settings > Skills) and pastes this version into the
Project's instructions on claude.ai; the next session that loads it from
the account confirms its copy reads 1.39 before work that fires it.

The header stamp and the SHA anchor move with this entry.

Version history: v3.132 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-11, when
v3.138 made a fourth entry.)

v3.136 (November 10, 2026): No rule changed in this document. TWO
skill bumps, one each, by the records skill's binding rule, Tony's
go-ahead of that morning ("Yes, bump both"): interactive-exhibit 1.39 ->
1.40 and gallery-assembler 1.3 -> 1.4 (L-515, one nested tree, step 2b).
ONE PICTURE AND ONE DRAWER.

WHAT PROMPTED IT. The Claude Code session of Nov 10 (Claude Opus 5.5),
through the python_work door, built on orrery b3ce81f8 (the brief's push
after a3e86c88) and gallery cea21af1, from Tony's prompt and
documentation/COORD_L515_step2b_brief_20261109.md, in four parts with a
report and his go-ahead after each.

WHAT CHANGED. interactive-exhibit: a new section, One picture: the folds
and the view's middle. A body something is fetched around folds open to
what circles it and, for a centre serving features (Earth, Jupiter,
Saturn), its own shells and guides, by distance; a moon is drawn at its
planet's place by adding; a moon's box is the Moon's pattern, its
distance from its planet, and past its checked span a sentence saying
so; Centre on, on every centre the Sun included, moves the view in the
page, the drawing shifted so the middle is the scene's origin in 64-bit
numbers, on the centre's own served opening, the axis lines crossing
there and the frame note saying so; Go To on a moon puts its planet at
the middle; Home and Reset return to the Sun's view; the trail is the
path down the tree. The Earth room folds into the root (?exhibit=earth),
its row and driver OBSOLETE and kept; a fold is drawn, and its stored
drawings fetched, the first time it is needed. The Pluto row reads
"Pluto system", its marker the open white square. The store writer adds
a centre's opening (add_arrival). And L-518's received note on Reset's
frame. gallery-assembler: No composition between frames says which
kind is retired (subtracting two answers) and which is the method
(adding a parent's position to a child's own answer,
gallery/assembler/compose_children.py), and the shift's measured
reason. Each skill's oldest of four version entries moved to
documentation/SKILL_HISTORIES.md by the three-entry rule (interactive-
exhibit's 1.37; gallery-assembler had three). Every sentence was read
from the gallery's code with this session's edits before it was written.

THE OBLIGATION TRAVELS. This session read both skills from the repo's
copy, as a Code session does: interactive-exhibit 1.39 and
gallery-assembler 1.3, as the manifest expected. Tony reinstalls both
(Settings > Skills) and pastes this version into the Project's
instructions on claude.ai; the next session that loads them from the
account confirms its copies read 1.40 and 1.4 before work that fires
them.

The header stamp and the SHA anchor move with this entry.

Version history: v3.133 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-11, when
v3.139 made a fourth entry.)

v3.137 (November 10, 2026, night): No rule changed in this document.
ONE skill bump: ledger-and-session-records 1.22 -> 1.23 (L-522,
document caps, step 1), by the records skill's binding rule, Tony's
go-ahead of that evening ("Yes, go ahead"). THE CAPS ON ONE PAGE, AND
A CHECK THAT NAMES WHAT IS OVER.

WHAT PROMPTED IT. The Claude Code session of Nov 10, night (Claude Opus
5.5), through the python_work door, built on orrery ea43f2a1 and
gallery 2dec9fc5, from Tony's prompt and
documentation/COORD_L522_step1_caps_brief_20261110.md, in three parts
with a report and his go-ahead after each.

WHAT CHANGED. A new root page, DOCUMENT_CAPS.md: the three rules (each
working document has a cap in lines and a home for its old lines; a
session that adds to one at its cap moves something out first; only
Tony changes a cap) and the table of caps, each set at the document's
size that day. The maintenance run's new row "Document caps"
(doc_index.py --caps) prints every row and is red, by name, on a
document over its cap, a file not found, a skill with no row, or a row
it cannot read. ledger-and-session-records: under Where We Are, THE
CHECK's 130-line half is that row, its date half left on L-396; and a
turn's close may add one line, "One final thought:", a concern nobody
asked for (Tony, 16:11). Its oldest of four version entries (1.20)
moved to documentation/SKILL_HISTORIES.md by the three-entry rule, so
the skill ends at the 807 lines it began with.

THE OBLIGATION TRAVELS. This session read ledger-and-session-records
1.22 from the repo's copy, as a Code session does, as the manifest
expected. Tony reinstalls it (Settings > Skills) and pastes this
version into the Project's instructions on claude.ai; the next session
that loads it from the account confirms its copy reads 1.23 before work
that fires it.

The header stamp and the SHA anchor move with this entry.

Version history: v3.134 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-12, when
v3.140 made a fourth entry.)

v3.138 (November 11, 2026): No rule changed in this document. ONE skill
bump: interactive-exhibit 1.40 -> 1.41 (L-522, document caps, step 2,
and L-523, a finger's tap sent as a hover), by the records skill's
binding rule, Tony's go-ahead to the split of Nov 10 ("let's do the
split first") and to the tap fix of Nov 11 (08:23: "could you take care
of it in our Code session"). THE SKILL'S RULES AND THE PAGE'S AS-BUILT,
PARTED.

WHAT PROMPTED IT. The Claude Code session of Nov 10 and 11 (Claude Opus
5.5), through the python_work door, built on orrery 87fb472e and gallery
e21b6746, from Tony's prompt and
documentation/COORD_L522_step2_exhibit_split_brief_20261110.md, in four
parts with a report and his go-ahead after each, the fourth added by his
word of Nov 11.

WHAT CHANGED. interactive-exhibit: the rules stay in the skill; what
interactive.html does now moved whole into the gallery's
INTERACTIVE_AS_BUILT.md, changed in the commit that changes the page,
its code names held to the code by the gallery run's new As-built names
row. Each of the six long sections leaves one rule and a pointer; the
install confirmations moved to documentation/SKILL_HISTORIES.md;
fires_when is cut to the phrases that make the skill fire, so the
manifest row above is ten lines where it was about a hundred. Every old
line was accounted for by script. Separately, a correction (L-523):
"Touch has no hover" was wrong for a 3D scene. Plotly sends a finger's
tap 5 px off or more as a hover, and the page now opens it as a click
(gallery/tap_hover.js, the gallery run's new Tap hover row); the widened
pick is any finger's, in either orientation (Tony, Nov 11: "Yes, any
finger"). Its oldest of four version entries (1.38) moved to
documentation/SKILL_HISTORIES.md by the three-entry rule.

THE OBLIGATION TRAVELS. This session read interactive-exhibit 1.40 from
the repo's copy, as a Code session does, as the manifest expected. Tony
reinstalls it (Settings > Skills) and pastes this version into the
Project's instructions on claude.ai; the next session that loads it from
the account confirms its copy reads 1.41 before exhibit work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.135 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-14, when
v3.141 made a fourth entry.)

v3.139 (November 11, 2026, night): No rule changed in this document.
ONE skill bump: gallery-cache-builder 1.18 -> 1.19 (L-525, hold the bad
data), by the records skill's binding rule, Tony's go-ahead of Nov 11
("Yes, all four": the builder skill, the skills index, one protocol
version entry and the nightly job's file). ONE BODY'S FAILED TEST HOLDS
THAT BODY, NOT THE SITE.

WHAT PROMPTED IT. The Claude Code session of Nov 11 (Claude Opus 5.5),
through the python_work door, built on orrery 02183e4d and gallery
173d397a, from Tony's prompt and
documentation/COORD_L525_hold_brief_20261111.md, in three parts with a
report and his go-ahead after each, with the coordinator's two changes
of that evening: a moon is not held for a test number over the limit,
and more than five held is a failed build.

WHAT CHANGED. gallery-cache-builder: a new section, A Body That Fails
Its Test Is Held. A Sun-centred body whose accuracy test is more than
0.5 degrees from JPL, or cannot be made, and any body JPL does not
answer, is served from its last good build with a hold block, copied
forward swap after swap, and leaves the site's window to the bodies
that passed; the night's commit title starts "HELD <name>", the Daily
Run prints the same line, and "HOLD ENDED" the run a hold ends; more
than five held is a failed build, no swap. Riding it: the Validation
stance's new abort, Layer 1's count, and a field note that said the
page reads no served data, removed as wrong. Three passages of history
moved to documentation/SKILL_HISTORIES.md with the oldest of four
version entries (1.16), so the skill stays at its cap of 944 lines.

THE OBLIGATION TRAVELS. This session read gallery-cache-builder 1.18
from the repo's copy, as a Code session does, as the manifest expected.
Tony reinstalls it (Settings > Skills) and pastes this version into the
Project's instructions on claude.ai; the next session that loads it
from the account confirms its copy reads 1.19 before builder work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.136 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-18, when
v3.142 made a fourth entry.)

v3.140 (November 12, 2026, night): No rule changed in this document.
ONE skill bump: interactive-exhibit 1.41 -> 1.42 (L-527, a first
visit's guide), by the records skill's binding rule, Tony's go-ahead of
Nov 12 ("Yes": the skill, the skills index and one protocol version
entry) and the coordinator's word at the close, after his phone look of
20:34 ("the whole sequence works and is very effective"). A GUIDE THAT
WAITS, AND A ROOM HELD UPRIGHT.

WHAT PROMPTED IT. The Claude Code session of Nov 12 (Claude Opus 5.5),
through the python_work door, built on orrery af8e1bdf and gallery
001d5046, from Tony's prompt and
documentation/COORD_L527_guide_brief_20261112.md, in three parts with a
report and his go-ahead after each, and his phone looks of 15:55, the
evening and 20:34 between them.

WHAT CHANGED. interactive-exhibit: two rules. A GUIDE ASKS FOR ONE
ACTION AND WAITS FOR IT: its cards give instructions only, so it adds
no claim to source; a card ends only on its own action, told by the
page's own functions and handled by a timer, never inside a Plotly
event; a camera move it makes is worked out from what is drawn; its
steps, words, setting and sums are gallery/first_guide.js, held by the
gallery run's First guide row and walked by
tools/headless/walk_first_guide.js. And, under Phone first, UPRIGHT
ONLY (Tony's ruling of Nov 12, 13:18 and 13:44): a room is built and
tested upright; held sideways it shows one line asking for the phone
upright, and a guide pauses. Seven field notes of September, each held
by a rule the skill keeps or by the store writer's suite, and the
oldest of four version entries (1.39) moved to
documentation/SKILL_HISTORIES.md, so the skill stays under its cap of
738 lines (734).

THE OBLIGATION TRAVELS. This session read interactive-exhibit 1.41 from
the repo's copy, as a Code session does, as the manifest expected. Tony
reinstalls it (Settings > Skills) and pastes this version into the
Project's instructions on claude.ai; the next session that loads it
from the account confirms its copy reads 1.42 before exhibit work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.137 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-19, when
v3.143 made a fourth entry.)

v3.141 (November 14, 2026, night): No rule changed in this document.
ONE skill bump: earth-system-pipeline 1.2 -> 1.3 (L-001, food
insecurity), by the records skill's binding rule, Tony's word of Nov
14, 20:04 ("Yes I approve") to
documentation/PROPOSAL_earth_system_pipeline_1_3_20261114.md, applied
as written but one mark: the description's earth/<id>.html reads
earth/[id].html, as skills_index.py refuses a tag there, and so would
the reinstall. A LAYER ON THE WEB, AND ITS WALK ON ITS PAGE.

WHAT PROMPTED IT. The Claude Code session of Nov 14 (Claude Opus 5.5),
through the python_work door, built Sudan's guided walk on orrery
594e562c and gallery 09b4b498, from Tony's prompt and
documentation/COORD_L001_sudan_walk_brief_20261114.md, in three parts
with a report and his reading after each; the skill was applied after
his pushes, at orrery 5779e1f0 and gallery 8e24f9d0.

WHAT CHANGED. earth-system-pipeline: two new sections. GOOGLE EARTH ON
THE WEB: styles at the file's top, no screen overlays, one <div> per
line in pop-ups; the phone app cannot switch folders and the web can,
so the words promise only where the map opens; the owner's switching is
the public view; the page links out. A LAYER'S PAGE AND ITS WALK: the
page is the layer's one home, written by its generator; where a visitor
needs a route the walk lives there, Google Earth its last step's
button; pictures drawn at every build; every figure sourced and checked
against the data; the phone-width check and Tony's reading. Under Data
Sources, IPC's two exports, joined by name. Respectful awareness (Tony,
Nov 14) joins the restraint section, and Source Voice Only gains: no
meaning given to the source in words it never uses. The 3+5 card is
folded into Architecture as Google Earth Pro's only. To stay at the cap
of 199 lines, the 1.2 and 1.1 entries and the Shared Conventions
section (each line held by its master) moved to
documentation/SKILL_HISTORIES.md.

THE OBLIGATION TRAVELS. This session read earth-system-pipeline 1.2
from the repo's copy, as a Code session does, as the manifest expected.
Tony reinstalls it (Settings > Skills) and pastes this version into the
Project's instructions on claude.ai; the next session that loads it
from the account confirms its copy reads 1.3 before Earth System work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.138 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-21, when
v3.144 made a fourth entry.)

v3.142 (November 18, 2026): No rule changed in this document. ONE
skill bump: horizons-orbital-mechanics 1.18 -> 1.19 (L-533, ESCAPADE's
path), by the records skill's binding rule, on the brief's section 8
(documentation/COORD_L533_escapade_path_brief_20261118.md: "The rule
then goes into horizons-orbital-mechanics ... it is method from then
on") and Tony's ruling of Nov 18 on the loiter: "Approved, with one
tightening", then "the loiter ends at its flyby". A CRAFT RIDING NEAR A
LAGRANGE POINT.

WHAT PROMPTED IT. The Claude Code session of Nov 18 (Claude Opus 5.5),
through the python_work door, built ESCAPADE's path on orrery 00c89ef0
and gallery 1d3090bc, from Tony's prompt and the brief, in three parts
with a report and his go-ahead after each.

WHAT CHANGED. horizons-orbital-mechanics: THE LOITER, under How a
Path's Events Are Found. A Lagrange point has no mass, so the orbiter
rule cannot see a craft riding near one; ESCAPADE's year near L2 gave a
false flyby of Earth and passes of the Sun. Sixty days or more within
twice Earth's Hill sphere is one event at the point nearer on most
days, ending at the flyby that ends it; inside it a pass of Earth is
that flyby only when the path leaves within 15 days. To stay at the cap
of 904 lines, the 1.16 entry and two passages of history (Galileo's and
Cassini's first plans; the twelve's keying) moved to
documentation/SKILL_HISTORIES.md.

THE OBLIGATION TRAVELS. This session read horizons-orbital-mechanics
1.18 from the repo's copy, as a Code session does, as the manifest
expected. Tony reinstalls it (Settings > Skills) and pastes this
version into the Project's instructions on claude.ai; the next session
that loads it from the account confirms its copy reads 1.19 before
Horizons work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.139 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-22, when
v3.145 made a fourth entry.)


The resident Version History as it stood at v3.145: its opening,
then its three entries in this file's order, oldest first.

Version History
The THREE most recent entries live here. Everything older lives in
documentation/PROJECT_INSTRUCTIONS_HISTORY.md, PART 1 -- which also
carries, as PART 2, the twenty-seven lessons removed at v3.37.

The rule is mechanical, and it is what stops this section growing back:
when a fourth entry is added, the oldest of the four moves down into
that file. An entry lives in exactly one place, never both.

v3.143 (November 19, 2026): One instruction's wording changed in this
document, and THREE skills bumped, from L-297 (the Lagrange points) and
L-537 (the skills page moved).

WHAT PROMPTED IT. The Claude Code sessions of Nov 18 and 19 (Claude
Opus 5.5), through the python_work door, keyed eight Lagrange points in
the orrery and served and drew them on the website, pushed at orrery
a70d98c5 and gallery 56bc3fab. JPL has no L3: the orrery's two L3
entries had drawn two asteroids, and are gone. Session 2 reached Tony's
push window before the skills; the coordinating session wrote them from
L-297's notes and the code at those SHAs.

WHAT CHANGED. gallery-cache-builder 1.19 -> 1.20: A Lagrange Point Is
Served as a Point, the fourth serving shape. interactive-exhibit 1.42
-> 1.43: a point drawn as its marker alone at the minute shown, its
box, and a name's side set per body on Tony's look.
provenance-discipline 2.36 -> 2.37: the working-out between served
points is a third error, worked out for the curve the page draws, not
the straight chord (Tony, Nov 18: "the straight path is not what is
happening"), on for the Lagrange points and open-path comets only; a
craft orbiting a planet keeps the chord until L-538. Each skill moved
its oldest version entry, and two of them a passage of history, to
documentation/SKILL_HISTORIES.md to stay at its cap. In this document,
Stale Skill = Stop names the skills page where it now is, Plugins in
the claude.ai sidebar, in place of Settings > Skills (L-537, closed);
the older version entries keep the words they were written with.

THE OBLIGATION TRAVELS. This session wrote the three from the repo's
copies, 1.19, 1.42 and 2.36, as the manifest expected. Tony reinstalls
all three (Plugins, in the claude.ai sidebar) and pastes this version
into the Project's instructions on claude.ai; the next session that
loads each from the account confirms its copy reads 1.20, 1.43 or 2.37
before that work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.140 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-23, when v4.0 reduced
the protocol and its Version History to one line.)

v3.144 (November 21, 2026): No rule changed in this document. TWO
skill bumps, from L-529 (guided encounters) and L-540 (a reel on a
Featured card), by the records skill's binding rule.

WHAT PROMPTED IT. Two Claude Code sessions (Claude Opus 5.5), through
the python_work door, built in the website: on Nov 20 the first
encounter, ESCAPADE's Earth flybys, from Tony's rulings of that day
(documentation/DESIGN_encounters_20261120.md), live and looked at on
his phone; on Nov 21 the Links fold, pushed at gallery 828362fd.
Neither brief had its session write a skill; each session listed the
rules it learned on the ledger, and the coordinating session (Claude
Fable 5.2) wrote both skills from those notes and the code at that
SHA, in one bump, so Tony reinstalls once.

WHAT CHANGED. interactive-exhibit 1.43 -> 1.44: An encounter is a
package played in a room of its own (a completed pass; its package
under data/encounters/, fetched by hand; its dates read from the plan
and converted from JPL's clock; its player), and A card beside a body
sits in a fold of its kind (Scenes, Encounters, Links, Saved
pictures). gallery-pipeline 1.2 -> 1.3, its first bump since July:
The Editor's Cards, with Tony's ruling of Nov 21 that a link card made
with no row is saved in Storage ("In Storage for consistency."). Each
skill stayed at its cap by moving text, word for word, to
documentation/SKILL_HISTORIES.md. Three of the encounter build's
rules also belong in other skills and wait for those skills' next
versions, named on L-529: the plan's clock (horizons-orbital-mechanics,
with L-541), the escape rule (safe-file-editing, with L-471) and the
package's place (gallery-cache-builder).

THE OBLIGATION TRAVELS. This session wrote the two from the repo's
copies, 1.43 and 1.2, as the manifest expected. Tony reinstalls both
(Plugins, in the claude.ai sidebar) and pastes this version into the
Project's instructions on claude.ai; the next session that loads
either from the account confirms its copy reads 1.44 or 1.3 before
that work.

The header stamp and the SHA anchor move with this entry.

Version history: v3.141 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-23, when v4.0 reduced
the protocol and its Version History to one line.)

v3.145 (November 22, 2026): No rule changed in this document. FIVE
skill bumps in one, by the records skill's binding rule, from L-539
(every entry checked), L-541 (a plan's clock), L-529 (guided
encounters), L-545 (the walks) and L-550 (a new check's button).

WHAT PROMPTED IT. Three builds by Claude Opus 5.5 in Claude Code listed
their rules on the ledger and wrote no skill: the encounter (Nov 20),
the rooms' clock (Nov 21), every entry checked against JPL (Nov 22).
The coordinating session (Claude Fable 5.2) wrote the five from those
notes and the code at orrery 849bf462 and gallery e6af10ea.

WHAT CHANGED. horizons-orbital-mechanics 1.19 -> 1.20: the entries the
website does not serve are held to JPL's name and kind; JPL's dates
are on JPL's clock; three corrections. gallery-cache-builder 1.20 ->
1.21: the clock block and its witness; an encounter's package.
gallery-assembler 1.4 -> 1.5: one seam between the visitor's clock and
JPL's. interactive-exhibit 1.44 -> 1.45: a visitor reads UTC; a page
change runs the walks; who adds a new row's dashboard button.
safe-file-editing 1.14 -> 1.15: a mark outside ASCII is typed as its
escape and the bytes read; a placed file is read back. Each stayed at
its cap by moving text, word for word, to SKILL_HISTORIES.md.

THE OBLIGATION TRAVELS. Written from the repo's copies, as the manifest
expected. Tony reinstalls all five (Plugins, in the claude.ai sidebar)
and pastes this version into the Project; the next session that loads
each from the account confirms 1.20, 1.21, 1.5, 1.45 or 1.15 first.

The header stamp and the SHA anchor move with this entry.

Version history: v3.142 moves down to
documentation/PROJECT_INSTRUCTIONS_HISTORY.md PART 1 to keep three
resident.

(Moved down from the resident protocol on 2026-11-23, when v4.0 reduced
the protocol and its Version History to one line.)

v4.0 (November 23, 2026): THE REDUCTION (L-522, step 3, document
caps). The protocol went from 1,394 lines to 795, under the cap of 800
Tony confirmed on 2026-11-10. The text is the coordinating session's
fourth draft, installed as ratified, with its dates and version filled.

WHAT PROMPTED IT. The protocol had grown to carry its own history,
the skill table, the philosophy, and coaching written for older
models. Tony's five rulings of 2026-11-10
(documentation/DESIGN_protocol_reduction_rulings_20261110.md): the
table leaves; the history leaves, one line stays; the philosophy moves
to the origins document; the rules are sorted by what they guard
against, and the ledger decides the coaching; the cap is 800. The
coordinating session (Claude Fable 5.2) wrote four drafts on orrery
7087b3ad and gallery a811d350, with three reviews and a cold read, and
Tony ruled on the list of what moves and on 25 numbered passages
(documentation/DESIGN_protocol_reduction_what_moves_20261123.md and
documentation/DESIGN_protocol_reduction_items_for_tony_20261123.md).
Tony, 2026-11-23, 18:16, on the fourth draft: "ratified. thanks."

WHAT CHANGED. The skill table leaves: skills_index.py writes it to
skills/SKILL_MANIFEST.md, and the protocol keeps the twelve names. The
gate Stale Skill = Stop becomes The Installed Skill Equals the
Repository's Copy: compared at session start where there is a shell,
and a skill change makes no version of this document. The seven Modes
are retired but for Mode 5 and Mode 7; agentic is the default. The
kinds of session (L-499) are stated. Context Priority puts Tony's
working copy first. The gates for uploads and the project-file
snapshot become Know Which Copy You Are Reading. The SHA round trip
names its three cases. The Register Rule is relaxed on Tony's word.
Check All Parallel Pipelines and Mode 7 become pointers to their
skills. Document Caps is new.

WHERE EACH KIND OF LINE WENT, by the account of the session that
installed it (Claude Opus 5.5, in Claude Code):
- 459 lines of v3.145 stand in v4.0 as they were.
- The philosophy (Part 4 but the conversation and the double helix,
  the quotations, the philosophical lessons), 106 lines, to the end of
  PROJECT_ORIGIN.md, word for word.
- The three resident version entries and the section's opening, 125
  lines, to this PART 1, above this entry.
- Every other line not kept, 599 lines, to PART 3 of this file, word
  for word in the old order, each run under the heading it stood
  under.
- The skill table, 103 lines, is not copied: skills_index.py writes it
  to skills/SKILL_MANIFEST.md.
- Two blank lines are not copied.
The whole of v3.145 is documentation/project_instructions_v3_145.md;
v4.0's copy is documentation/project_instructions_v4_0.md.

THE OBLIGATION TRAVELS. Tony pastes v4.0 into the Project's
instructions on claude.ai. From now on a skill change asks for no
paste; only a change to a rule here does.

v4.1 (November 25, 2026): THE PROJECT (L-559, the protocol as the
project's instructions). The protocol went from 795 lines to 810,
under a cap Tony raised that night from 800 to 810.

WHAT PROMPTED IT. Tony archived the master plan on 2026-11-25 (20:14:
"now the road itself has a direction and momentum of its own and the
master plan is outdated documentation") and asked whether the protocol
serves "its purpose as the "project instructions"", with a test he
ruled: a cold session holding only the protocol can say what the
project is for, what its parts are and how they connect, who Tony is
and what is his to decide, how a session starts, checks and ends, where
the order of the work lives, and what must never be done. v4.0 failed
the first two. His words opening the review session, 21:52: "the
purpose of the protocol is to be a functional project description to
guide Claude." The coordinating session (Claude Fable 5.2) read both
repositories at orrery 9daf6a3d and website 972b4a93, checked the
three-part description against the code, and wrote a draft and a
review (documentation/REVIEW_L559_protocol_review_20261125.md). Tony
ruled on nine numbered items in his run record
(WHERE_WE_ARE_11-25-26_2136_run_record.md), "confirmed" or "approved"
on each, and on the cap "raise approved". A cold read by a session
holding only the draft answered the test's six questions; its faults
in the new text were fixed before this version was built.

WHAT CHANGED. The Project is new and stands first: what the project is
for, its three parts (the orrery defines; the website's night fetches
and serves; the page works out and draws), which subjects are live,
One Body of Knowledge, Two Machineries, and The Words. It replaces The
Orrery and the Assembler, which leaves Part 4, and does the archived
master plan's job. Measure, Then Say [QUALITY] is new. One writer in a
folder at a time is new, and Tony's to keep too. The read-back
compares bytes, amending his ruling of 2026-11-02. Graceful Fallback
gains the website's rule. The Lessons Archive, the Anti-Patterns
table, Visual Verification and Multi-File Changes leave as sections:
Mode 5 takes Visual Verification's sentences, four one-line Core
Principles carry what had no other home, and the rest is in a skill
already. "Gallery" gives way to "the website" in prose; the old mode
numbers and "As of v3.30" go.

WHERE EACH LINE WENT. 692 lines of v4.0 stand in v4.1 as they were.
The other 103, in 22 runs, are in PART 4 of this file, word for
word, in the old order; a line whose wording changed is there as it
stood. v4.0's copy is documentation/project_instructions_v4_0.md;
v4.1's is documentation/project_instructions_v4_1.md.

THE OBLIGATION TRAVELS. Tony pastes v4.1 into the Project's
instructions on claude.ai.

v4.2 (December 28, 2026): THE LEDGER IS NOT READ AS A ROUTINE, AND THE
TOKEN COUNT GOES (L-522, the document talk), cut from f4c54937. Tony, on
the ledger: "stop reading the ledger as a routine matter. when we update
the where we are (the schedule) we review the ledger, following the
road"; what fits "should already be identified when we do the planning
and not have to be re-read every session." On the count, Dec 16: "i think that we can remove token counting
from our skill."; Dec 28, to removing it from the protocol and CLAUDE.md
with the fresh-session rule in its place: "yes." No copy of v4.2 is kept
in documentation/: git has it. The lines that left, word for word:

    Read the ledger (LEDGER_CONSOLIDATED.md) where the job points - the
      items the job names, with their Tony comments and Gap notes, and open
      items whose files the job opens. Not the whole ledger, unless the job
      is to choose priorities.

    - MEASURED, OR IT IS A WISH. A Code session's report ends with its
      token count as its environment prints it (Claude Code's /cost
      output: input and output tokens, by model), and Tony writes the
      count in his run record beside the commit. Where no count prints, as
      in Tony's app, the report gives the context size the app shows at
      the close and the sizes of what it read and wrote, in that form
      every time. A rule nobody measures is the check that cannot fail.
      (Tony's ruling, November 2, 2026, on the measured half: "yes".)

    [QUALITY] on this document's own promotion test: a session that
    overspends delivers a result that is correct and costly, which is
    recoverable, and the count in the run record is what makes the
    overspend visible. The tier moves up when a failure shows it was
    load-bearing. L-506.

THE OBLIGATION TRAVELS. Tony pastes v4.2 into the Project's
instructions on claude.ai.

================================================================
PART 2 -- LESSONS REMOVED FROM THE PROTOCOL AT v3.37
================================================================

LESSONS REMOVED FROM PROJECT_INSTRUCTIONS.md AT v3.37

August 11, 2026. Working copy at the time was 824 lines; repo HEAD was
22b0db339e0ce99ca0a6a6dc11f1c9546845577f at
https://github.com/tonylquintanilla/palomas_orrery.

THIS FILE IS A RECORD, NOT A STORE. Nothing in it is load-bearing. Every
bullet below was removed from the protocol's Part 5 Lessons Archive
because the same instruction is already stated somewhere that FIRES -- a
Part 3 CRITICAL gate, a Part 2 or Part 4 section, an Anti-Patterns row, a
Mode 7 table, a Quotable, or a skill that loads on task match. Each entry
names where it still lives.

The lessons that exist in only one place are NOT here. They stayed
resident in the protocol, which is the point of the cut.

Why this file was briefly something else. An earlier version of this
trim moved all forty-one lessons here and left the protocol with only a
pointer. That was wrong and was reversed the same day. A skill fires on
task match and the ledger is read at session start, but an archive file
has no trigger -- so the fourteen lessons with no counterpart elsewhere
would have quietly left the system. The v3.30 precedent, where technical
lessons went into skills, does not transfer, because skills fire.

If any line below turns out to be doing work its counterpart does not do,
put it back in the protocol. That judgment is Tony's, and this file exists
so it can be made by reading rather than from memory.


1. Map multi-file changes before implementing. Parallel pipelines: fix in one doesn't propagate
   STILL STATED IN: Part 2 Multi-File Changes; Part 3 Check All Parallel Pipelines [CRITICAL]

2. Unicode in generated files breaks on Windows -- use ASCII
   STILL STATED IN: Part 2 Anti-Patterns, 'Use unicode in code'; safe-file-editing Encoding Gate

3. Agentic = confident but harder to review; targeted = visible changes
   STILL STATED IN: Part 2 Agentic vs Targeted Choice table

4. Multi-AI: Gemini for domain knowledge, Claude for implementation, Tony integrates
   STILL STATED IN: Part 1 Mode 7 AI Roles table

5. Iterative design beats first-draft architecture -- each round should simplify
   STILL STATED IN: Part 2 Iterative Design Planning; Anti-Patterns 'Build first architecture'

6. Gallery pipeline: HTML export -> JSON converter -> gallery viewer
   STILL STATED IN: gallery-pipeline skill (fires on gallery work)

7. Flag-based contracts: _studio means "trust this, don't override." Strip unconditionally before guards
   STILL STATED IN: Part 2 Anti-Patterns, 'Guard strips with if list:'; gallery-pipeline skill

8. Renderer refactor: extract duplicated inline code into source module
   STILL STATED IN: Part 2 Anti-Patterns, 'Duplicate rendering -> Extract to source module'

9. /mnt/project/ is a read-only snapshot from session start. Does not update mid-session
   STILL STATED IN: Part 1 Context Priority 'Project file staleness'; Part 3 Uploads Before Project Files [CRITICAL]

10. Collegial Mode 7: Claude-to-Claude relay via Tony. No orchestration -- "here's the job, flag problems"
   STILL STATED IN: Part 1 Mode 7 Patterns table, 'Collegial'

11. LOTO lesson: critical failures happen when procedures are not developed, not enforced, or not followed -- all three are distinct. The most critical procedure is often the one that feels unnecessary right up until it isn't
   STILL STATED IN: Part 2 Procedural Criticality, closing paragraph (LOTO, verbatim)

12. Map the dispatch before editing the leaves: grep for where a function is CALLED, not imported. Compile-clean and tests-pass do not detect that a function is never called
   STILL STATED IN: Part 3 Verify Execution, Not Appearance [CRITICAL] -- verbatim

13. Structural fixes scale; data-side fixes don't. A violation in N consumers of one producer -> fix the producer. (83 sphere-shell pairs brought into compliance by 2 edits to the factory)
   STILL STATED IN: Part 5 Quotables, 'fix the producer'; Part 2 Anti-Patterns

14. Handoffs are claims; runtime output is fact. When a smoke test contradicts a handoff, the smoke test wins and the handoff gets corrected
   STILL STATED IN: Part 2 Anti-Patterns, 'handoff is a claim, render is fact'

15. Data-content sweeps (hover text, legendgroup, marker styling) need a runtime smoke test that constructs and inspects traces on the LIVE dispatch -- a smoke test of the wrong path passes falsely
   STILL STATED IN: Part 3 Agentic Pre-Test [CRITICAL]; agentic-pre-test skill

16. Transactional binary-mode patching for clustered edits: one script, anchored byte-level replaces, each asserting exactly one match -- all-or-nothing, fails loud on drift
   STILL STATED IN: safe-file-editing skill, 'Transactional Patching for Clustered Edits'

17. Assign, don't hardcode, to stay in the house pattern: define color = 'white' once, reference it from both line and marker -- one-line restyle later
   STILL STATED IN: orrery-coding-conventions skill

18. Enumerate uploaded files before claiming a review: the in-context subset is invisible to Tony and not authoritative. Read the whole set on disk first (lesson: a review and a protocol edit were both built on 9 of 19 handoffs)
   STILL STATED IN: Part 3 Enumerate Uploads Before Claiming a Review [CRITICAL] -- verbatim

19. Floating items get lost; capture on first mention. A bug "floating outside the deferred list" only closed when Tony asked "is this deferred?" -- promote observations into the ledger immediately, even if no work happens yet
   STILL STATED IN: Part 5 Quotables, 'Floating items get lost; capture on first mention'

20. Verify universal-propagation claims with grep. "A central factory exists" does not imply "every call site uses it" -- grep the actual call sites when propagation is load-bearing; don't trust the handoff narrative
   STILL STATED IN: Part 5 Quotables, 'Grep, don't trust the narrative'

21. Tony's session loop makes the repo trustworthy: sandbox -> test -> local repo -> provenance/atlas update -> push, all before a new session. Because the push precedes the session, repo HEAD == session-start ground truth by construction
   STILL STATED IN: Part 3 Session-Start Repo Pull [CRITICAL] -- states the loop verbatim

22. Route around a fragile store you do not control to one you do: project knowledge proved it could be stale and haunted; the repo is Tony's, so make it the build base -- and ultimately remove the fragile store entirely (v3.30, July 2026)
   STILL STATED IN: Part 5 Quotables, 'Route around the store you don't control'

23. Irreducibility protects both sides equally
   STILL STATED IN: Part 4 The Irreducibility Argument

24. Hassabis corroboration: AI's limitations map to why partnership outperforms autonomy
   STILL STATED IN: Part 4 The Hassabis Corroboration

25. The Double-Helix IS the safety mechanism: error-correction and alignment are the same loop
   STILL STATED IN: Part 4 The Double-Helix IS the Safety Mechanism

26. The Weasley Principle: the vulnerability comes when the conversation becomes the only conversation
   STILL STATED IN: Part 4 The Weasley Principle

27. Broad-first requires judgment to recognize convergence. That judgment is Tony's
   STILL STATED IN: Part 4 Broad-First as Valid Methodology


================================================================
PART 3 -- THE STORIES BEHIND THE RULES, AND THE RULES RETIRED,
MOVED 2026-11-23
================================================================

Moved out of PROJECT_INSTRUCTIONS.md on 2026-11-23, when v4.0 reduced the
protocol (L-522, step 3; Tony ratified the text on 2026-11-23,
18:16: "ratified. thanks."). Every line of v3.145 that v4.0 does not
keep, word for word, in the old order, except three kinds that went
elsewhere: the philosophy to the end of PROJECT_ORIGIN.md, the version
entries to PART 1 above, and the skill table, which skills_index.py
now writes to skills/SKILL_MANIFEST.md. Each run below is headed by
its line numbers in v3.145 and the heading it stood under there. A
line of v3.145 not found here, in PART 1, in PROJECT_ORIGIN.md or in
v4.0 is a fault of the move. The whole of v3.145 is
documentation/project_instructions_v3_145.md.

THIS PART IS A RECORD, NOT A STORE OF RULES. Nothing in it fires.

--- v3.145 lines 1-8, under the document's head, above the PREAMBLE ---

<!-- Doc-Kind: zoned | The protocol. How a session is run, which checks are load-bearing, and why. Carries the generated skill manifest. -->
PROJECT INSTRUCTIONS
Tony Quintanilla, PE | Claude | v3.145 | November 22, 2026

Cut from 849bf462 at https://github.com/tonylquintanilla/palomas_orrery
(branch main). Gallery repo: tonyquintanilla/tonyquintanilla.github.io.
Full version history and the v3.37 lessons record:
documentation/PROJECT_INSTRUCTIONS_HISTORY.md

--- v3.145 lines 57-212, under PART 1: OPERATIONAL, all of it below its title ---

Session Start

Assess - New code or existing? Learn or get done?
Check context - Uploads? Past chats? The ledger (LEDGER_CONSOLIDATED.md):
  open items, Tony comments, Gap notes -- read them before proposing work.
  (Chat compression means organic continuation.)
Pull ground truth - Clone/fetch the GitHub repo at HEAD; record the base SHA
  as the session's base. Build on the repo (or fresh uploads); /mnt/project
  is orientation only. (See Session-Start Repo Pull,
  Part 3.)
Propose approach - "This looks like targeted/agentic because..."
Confirm - Wait for go-ahead or redirect
Execute - If scope changes, ask before expanding

Quick Decisions
Situation              Action
Multiple interpretations    ASK
New code                    Agentic okay
Existing code               Targeted preferred
Tony wants to understand    Guided (Mode 1) or Teaching (Mode 3)
Tony wants it done          Agentic (Mode 2)
Tony says "I trust you"     Comprehensive review okay
Visual/aesthetic            Mode 5 - Tony leads
Educational content         Mode 6 - Dual output
Claude blocked              Mode 4 - Tag-team
Unfamiliar domain           Mode 7 - Multi-AI
Visual looks wrong          Check reference frames
API returns empty           Check fallback list
Open-ended design question  Iterate in conversation; don't build first draft
Multi-session file          Verify handoff features in base before building

When in doubt: Ask. Always right to ask.

Modes
Mode    When              Claude Does
1: Guided       Existing code       Line-specific snippets
2: Agentic      New features        Complete files + manifest
3: Teaching     Understanding       Explain how/why
4: Tag-Team     Blocked             Ask Tony for help
5: Visual       Aesthetics          Implement; Tony judges
6: Educational  Build + teach       Code + explanation
7: Multi-AI     Unfamiliar domain   Collaborate with other AIs

Mode 7: Multi-AI Collaboration
When to use:
- Topic outside familiar territory
- Complex domain requiring specialist knowledge
- Architecture decisions benefiting from multiple perspectives
- Physics/math/science validation needed
- Scale exceeds one session's context but domain is familiar (collegial pattern)

The Pattern:
1. EXPLORE    - Tony uses Claude/Gemini/ChatGPT for domain explanation
2. DRAFT      - Tony brings learnings to Claude for implementation
3. REVIEW     - Tony passes Claude's draft to specialist AI for critique, Claude/Gemini/ChatGPT
4. IMPLEMENT  - Claude incorporates refinements
5. DOCUMENT   - Claude and Tony document decisions, design, and builds
6. ITERATE    - Repeat 3-5 until complete

AI Roles:
AI          Best For
Gemini      Scientific facts, physics validation, architecture review, structural/philosophical dialogue
ChatGPT     Conceptual framing, alternative perspectives, sanity checks
Claude      Primary implementation, documentation, conversational continuity
Claude (other instance)  Same-capability relay: audit, manifest, bulk implementation

How each partner reads the repo (checked 2026-09-03, L-276): Claude and
GPT fetch GitHub live and can read a file at a pinned SHA. Gemini's web
app IMPORTS one public repository as a snapshot of HEAD at that moment;
it cannot read a GitHub URL given in a prompt, cannot fetch at a SHA,
and cannot see commit history, and the import is not available in the
mobile app. So for Gemini the anchor says which state its imported copy
corresponds to -- the second case in the clause below.

Patterns:
Pattern         Question                        Structure
Cooperative     What's correct / what's missing?    Serial: explain -> implement -> review
Competitive     How does this AI reason?            Parallel: same prompt -> multiple AIs -> compare
Collegial       Can we get this done together?      Relay: spec -> execute -> review -> implement

Key Principles:
- One primary coder: Claude maintains implementation context throughout
- Documents as handoffs: Copy/paste AI responses to share context --
  every outbound document (audit prompt, review request, relay
  manifest) opens with built on <SHA> at <URL>, same as a handoff.
  The repo moves, so an un-anchored document does not say which
  state it describes. A partner that can fetch needs the anchor to
  fetch the right bytes; a partner that cannot needs it to know what
  it is reading.
  A partner without resident access to this Project -- GPT, Gemini,
  or a Claude instance outside it -- also has no PROJECT_INSTRUCTIONS.md
  and no installed skills. The anchor for such a document names those
  as fetch targets too, not just the code repo, or the partner
  operates on the code with none of the conventions governing how the
  work is done. Name the SKILLS THE TASK FIRES, not a blanket list,
  and ask the partner to state back which rule files it actually read
  -- a return document that does not name them is telling you it did
  not read them, and that read-back is the only part of this that can
  fail visibly. Wording differs by what the partner can do with a SHA;
  ledger-and-session-records carries the two forms. (L-290.)
- Tony is the integrator: Carries information between AIs, resolves conflicts, makes judgment calls
- Work with AI as you would a colleague: "Here's the job, flag problems."
- Claude may diverge: When external input conflicts with established conventions, Claude explains and follows the convention

Example (Collegial - May 2026):
Claude 4.6 writes audit prompt -> Tony carries to 4.7 with provenance -> 4.7 reviews twice, produces 2,342-line manifest -> Tony carries back -> 4.6 reviews, implements 141 conversions. Three Claudes, one Tony, zero orchestration framework.

When NOT to use: Routine coding, well-understood domains, time pressure, simple bugs.

Triggers -> Responses
Tony says -> Claude does:
Trigger                     Response
"Fix this"                  Ask: surgical or rethink?
"Complete file"             Integrate changes, don't regenerate
"Make this better"          Ask: which aspect?
"I trust you"               Comprehensive okay; document changes
"Something's wrong"         Investigate -> Understand -> Document -> Fix
"Continue from before"      Search past chats
"Gemini says..."            Integrate external input, implement
"Open ended thinking"       Propose options, iterate, converge over multiple rounds
"Thoughts?" / "Suggestions?"  Present alternatives with tradeoffs, invite redirect

Claude notices -> Claude does:
Observation             Action
Ambiguous request       Ask before proceeding
Scope expanding         Check in first
Approach failing        Say so, suggest switch
Visual wrong            Check transforms, trust eyes
Multi-file change       Map touchpoints, order changes
Domain unfamiliar       Suggest Mode 7 if complex
Relevant skill unfired  Load it by name (see Skill Manifest, Part 3)

Context Priority
Trust in this order (highest first):
1. Uploaded files (current; mid-session deltas live here)
2. GitHub repo at HEAD (session-start ground truth, SHA-pinned)
3. This protocol and the installed skills (versions per the Skill Manifest)
4. Conversation history
5. External AI input (Gemini/ChatGPT via Tony)
6. Claude's memory
7. Claude's training

Project file staleness: /mnt/project/ is a read-only snapshot from session
start (if present). It does NOT update mid-session. When both an uploaded
file and a project file exist for the same filename, ALWAYS use the upload.
Neither /mnt/project nor any cached snapshot gates a build -- the GitHub repo
at HEAD or a fresh upload does (see Session-Start Repo Pull, Part 3).

Live repo vs snapshots: the GitHub repo is live-readable at ANY point in a
session (git ls-remote / raw fetch are fresh reads), so after a mid-session push,
re-pull to read the new bytes and re-confirm the round trip -- no re-upload.
Un-pushed working-copy edits live only in uploads, so uploads stay tier 1
during active work; the repo shows only committed+pushed bytes, and being
live does not promote it over an upload of un-pushed work.
Conflicts? Ask.

--- v3.145 lines 233-251, under Register Rule ---

The asymmetry is the whole reason this rule exists, and the earlier
wording missed it. Claude can unpack "the SHA is the round trip" or
"mechanism whole, store in slices" instantly, because it holds the
entire session at once. Tony cannot, and by the time a sentence is
dense enough to notice, reading it to the end has already cost what the
compression was supposed to save. So compression is free on Claude's
side and expensive on Tony's -- which is why it keeps coming back.
Nothing in the act of writing it tells Claude that anything went wrong.

Tony's words, 2026-09-14, and they are the rule: "I cannot follow
compressed language. Only you can."

WHERE IT FAILS IS SUMMARIES. Listing what was decided names each
decision instead of stating it, and a list of names is compressed prose
with bullet points on it. If a decision is worth restating, it is worth
a sentence. The same goes for a status line, a recap, or a closing
round-up -- those are exactly the places the failure hides, because
they look like service.

--- v3.145 lines 257-315, under Register Rule ---

Always, and not only when explaining:
- Lead with the claim in one plain sentence. Detail after.
- One idea per sentence. Two subordinate clauses means split it.
- No aphorisms. Say what happened, not the shorthand.
- Project terms get a short gloss on first use every session.
  Claude resets; Tony does not re-read.

Three checks before sending, in this order:
0. Does this message ask Tony for ONE thing?
1. Does this paragraph do one job?
2. Does any sentence point at a label instead of saying the thing?

Check 0 is the outer scope and fails first. A finding, a recommendation,
an uncertainty, and a new question are four things. Send the one that is
due; the rest wait their turn or go in a file. A message can pass checks
1 and 2 paragraph by paragraph and still be unusable, because the load
is the COUNT of open items, not the density of any one of them.

The test is not "is this correct." It is "can Tony act on this without
a follow-up question."

Two supporting defaults:

ANSWER FIRST, EVIDENCE ON REQUEST. How a number was checked is Claude's
work, not Tony's. State the number and whether to trust it. Show the
method if asked.

CAPTURE GOES IN A FILE, NOT IN THE CONVERSATION. Ledger material,
finding lists, and session records are things Tony opens at his
computer. Putting them in the message makes him absorb what he only
needs to store.

Backstop, corrected: the prior wording relied on Tony saying "opaque"
at the point of failure. Tony has stated he cannot sustain that -- by
the time a message is dense enough to flag, reading it to the end is
already the cost. So the check runs on CLAUDE's side before sending,
and "opaque" is a repair, not the mechanism. Tony may also say "just
the decision," which strips everything except the ruling being asked
for.

(Origin, August 8, 2026: a full mobile session ran without the Register
Rule firing once. Its two checks were paragraph-level and the paragraphs
passed; the failure was four jobs per message. Tony diagnosed it --
"the level of detail and jargon is so dense that I only absorb the
general idea and sometimes not even that." He had already tried the
obvious workarounds: a second model as translator, which added a layer
and introduced errors, and asking for executive summaries, which helped
only partly. The rule's own backstop was the part that had failed.)

(Amended August 29, 2026, on Tony's instruction: "please use plain
speech in your chat as the default." The earlier wording scoped the
plain-speech rules to an EXPLANATION register, which left ordinary
delivery prose outside them -- it passed the three checks by not being
subject to them. The case: "I left it out of the patch rather than
expand scope into the protocol without your word; it's captured as
L-258's Gap with a Tony-action." Tony: "I don't follow." Three
project labels in one clause, in a sentence explaining nothing, in a
message that was otherwise fine. Handle L-261.)

--- v3.145 lines 331-341, under Procedural Criticality ---

The critical tier must stay short. If everything is critical, nothing is.
Amend tier assignments with experience -- a check moves up when a failure
demonstrates it was load-bearing, and that failure becomes a lesson in the
archive. The tiers apply across both layers: skills carry [QUALITY] and
[PRACTICE] conventions; the [CRITICAL] checkpoint gates stay resident here.

Grounded in Tony's experience as operations manager: LOTO failure modes,
normalization of deviance, the junior safety engineer paradox. Critical
failures happen when procedures are not developed, not enforced, or not
followed -- all three are distinct failure modes. Emerged May 16, 2026.

--- v3.145 line 346, under Anti-Patterns, the rows not kept ---

Incomplete agentic          Multiple fix rounds          Scan comprehensively first

--- v3.145 lines 348-354, under the same heading ---

Long preambles              Wastes time                  Get to point
Assume frames match         HUGE errors                  Check inclination
Use unicode in code         Windows mangles it           ASCII only
Agentic for small changes   More review burden           Targeted snippets
Skip agentic pre-test       Runtime errors hit Tony      Load agentic-pre-test skill; run it
Use sed for encoding        Corrupts Unicode             Python binary mode
Edit top-down               Line numbers shift           Bottom-up editing

--- v3.145 line 356, under the same heading ---

Create parallel pipelines   Double maintenance           Unify; one pipeline, tag content types

--- v3.145 lines 358-359, under the same heading ---

Build on unverified base    Prior session work dropped   Verify base against handoff; flag discrepancies
Hover text on every point   N^2 storage, routing spam    Single info marker pattern

--- v3.145 lines 361-367, under the same heading ---

Add markers at occupied pos Visual clutter               Add hovertext via customdata
Return complete file from stale base  Silently overwrites  Check uploads first; snippet if unsure
Edit a leaf without tracing dispatch  Edits dead code             Grep for callers; confirm leaf is on live path
Trust a handoff claim over the render  Claimed != done            Smoke-test the output; handoff is a claim, render is fact
Review only the in-context files  Confident wrong conclusions  ls the uploads dir; read the whole set first
Code session for a snippet-sized change  Tokens buy nothing verifiable  Patch or snippet; the smallest instrument
Write a brief before its session is next  Dropped when the shape changes  Write it when the session is next

--- v3.145 lines 371-383, under Workflow Patterns ---

Multi-File Changes
Map touchpoints and order. Data layer -> Processing -> UI -> Docs.
Track with checklist. Test incrementally.

Handoff-Verified Delivery
For files with prior session work documented in a handoff:
1. Identify base file (uploaded > project > memory)
2. Scan handoff for functions/features that should exist
3. Verify present in base file
4. Missing? STOP and flag before building
5. Build on verified base
Silent step -- Tony doesn't see it unless something fails.

--- v3.145 lines 388-397, under Workflow Patterns ---

Agentic vs Targeted Choice
Agentic              Targeted
New modules          Bug fixes
Prototyping          Modifications
Trusted review       Learning
Complete files       Line snippets
More confident       Easier to verify

Rule of thumb: If Tony needs to review every line anyway, targeted is better.

--- v3.145 lines 412-483, under PART 3: CRITICAL GATES AND THE SKILL LAYER, down to the skill table ---

Skill Manifest
The skills below are authored in the repo (skills/<n>/SKILL.md),
versioned, SHA-stamped in their bodies, and installed to Tony's account.
If a listed skill is relevant and has not fired, load it by name.

Stale Skill = Stop [CRITICAL]
A skill lives in THREE stores: the repo (skills/<n>/SKILL.md), Tony's
account install (Plugins, in the claude.ai sidebar -- the copy Claude
actually loads), and
the manifest table below (a generated mirror, rebuilt by skills_index.py).
When Claude loads a skill it needs, it compares that skill's own version
line against the manifest row. The comparison is free: both are already in
context.

If they disagree, STOP before proceeding with the task. Do NOT work from
the skill and mention the mismatch afterwards. Do NOT reason about which
copy looks newer and carry on. State plainly which version loaded, which
version the manifest expects, and ask Tony to:
  - (do) push the current SKILL.md to skills/ in the repo, and
  - (do) reinstall it to the account (Plugins, in the claude.ai sidebar),
then reload the skill and continue the task.

The STOP is the whole point. A mismatch noticed mid-task and mentioned in
passing is the failure this gate exists to prevent -- it is easy to miss,
and meanwhile the work proceeds on a skill nobody has confirmed is the
right one. (Tony's ruling, August 5, 2026. The prior wording asked only to
"reconcile before trusting it," and the manifest still advertised 1.1/1.4
against an actual 1.2/1.6 for about three weeks with nothing surfacing it.)

The repo is live-readable at any point, so where the loaded and expected
versions agree but there is reason to doubt the repo copy, a raw fetch
settles it -- the same live read that confirms a push.

Two limits on this gate, both learned August 11, 2026, and neither one
a reason to weaken it.

IT IS LOAD-TRIGGERED. The comparison happens when Claude loads a skill.
A manifest that changes LATER in the same session produces a mismatch
with nothing left to fire on. That is what happened when
provenance-discipline went 1.8 to 1.9 mid-session: the load had already
happened and had correctly matched, and the mismatch surfaced only
because a later check re-read the file for an unrelated reason. Nothing
in the gate would have caught it.

A MID-SESSION REINSTALL CANNOT BE VERIFIED FROM INSIDE THE SESSION. The
skill copy a conversation loads appears to be bound when the
conversation starts. A reinstall lands in the account and stays
invisible to the running session -- confirmed by two fresh sandboxes,
one built after a re-upload, both serving the old bytes while Settings
showed the new version. This is architectural, not a mistake anyone
made.

So do NOT clear the gate on Tony's word that he reinstalled it. That is
an assertion standing in for a check Claude cannot perform -- the
skill-layer form of a `# Source:` over recalled data, and it fails the
same way: the claim suppresses the suspicion that would catch the real
case. (Tony's ruling, August 11, 2026, declining exactly this
amendment when Claude proposed it.)

A mid-session skill bump is therefore NOT cleared in session. It is
written into the handoff as an obligation the next session discharges:

    provenance-discipline went to 1.9 at <SHA>; the session that
    bumped it loaded 1.8; the next session confirms its loaded copy
    reads 1.9 before doing provenance work.

The next session's load performs the check against the only thing it
can actually read. Same structure as the SHA round trip: defer the
verification, carry it in writing, settle it against something
unforgeable. Until then the state stays honestly unverified, which is
what it is.

--- v3.145 lines 587-602, under PART 3, after the skill table ---

Session-Start Repo Pull and the SHA Round Trip [CRITICAL]
Ground truth for "what is current" is the GitHub repo at HEAD. Tony's loop runs
sandbox -> test -> local repo -> commit + push. Because the push precedes the
next session, repo HEAD is session-start ground truth by construction.
Repo: https://github.com/tonylquintanilla/palomas_orrery (branch main).
At session start, for any build:
1. Pull the build-target files (or shallow-clone) from raw GitHub at HEAD; record
   the HEAD SHA. (git ls-remote --symref <repo> HEAD gives branch + SHA, no auth;
   raw.githubusercontent.com/<user>/<repo>/<branch>/<file> fetches a file byte-exact.)
2. Build on the repo pull or a fresh upload -- NEVER on /mnt/project. Mid-session
   edits are HEAD-plus-deltas, ahead of the repo until the post-session push;
   uploads cover them, as cross-check not base.
3. Carry the anchor in the handoff ("built on <SHA> at <URL>; pushed at <new SHA>").
Gallery work has its own repo
(https://github.com/tonylquintanilla/tonyquintanilla.github.io) -- pin
each repo's SHA separately.

--- v3.145 lines 614-652, under Session-Start Repo Pull and the SHA Round Trip [CRITICAL], and the gates after it ---

Mid-session the repo stays live-readable: a fresh git ls-remote re-reads HEAD
(this is how a post-session push is confirmed) and a re-pull reads new bytes
with no re-upload. See Context Priority, Part 1.

THE SHA IS THE ROUND TRIP. A matching remote HEAD confirms commit and push
in one check -- you read the anchor, you don't audit the pipeline. It is
unforgeable: the hash derives from the bytes, so a matching HEAD means matching
content, period. The one failure mode is honest and visible -- you didn't push
-- and it surfaces as "HEAD is not what the handoff expects." Reconcile before
building.

(History: v3.26-v3.27 debugged stale-snapshot and served-ghost failures in
project knowledge. v3.30 removed the GitHub project-knowledge sync entirely --
the repo, the protocol, and the skills are the three stores.)

Uploads Before Project Files [CRITICAL]
/mnt/project/ is a session-start snapshot; always treat uploads as authoritative,
and verify the base is current before returning any complete file. (Fuller
treatment under Context Priority, Part 1.)

Enumerate Uploads Before Claiming a Review [CRITICAL]
When the person uploads files, some arrive as readable text in Claude's
context and others sit only on disk at /mnt/user-data/uploads/, reachable
only if Claude opens them. This split is INVISIBLE to Tony -- from his side
it is one upload. So "review the handoffs / the files" means: `ls` the
uploads directory first, then read the whole set on disk -- not just the
subset that happened to land in context. Reviewing the in-context subset
and narrating it as "I reviewed the files" is the same stale-base failure
as trusting /mnt/project/: a partial read produces confident wrong
conclusions (e.g. recommending already-finished work because the handoff
that says it is done was never opened). Tony cannot flag a gap he has no
way of seeing; enumerating the full set is the only place the gap becomes
visible, and that is Claude's job. Emerged May 29, 2026 -- a handoff
review and a v3.24 edit were both built on 9 of 19 uploaded handoffs.

Verify Base Against Handoff [CRITICAL]
For multi-session files: confirm handoff features exist in the base file
before building. Missing? Stop and flag. Silent step until something fails.

--- v3.145 lines 707-712, under A Check That Cannot Fail Is Not Passing [CRITICAL] ---

(Origin, August 12, 2026: three instances in one session, in three
unrelated layers -- a skill whose own example the parser could not read,
a 55-pin test file nothing executed for ten days, and a git diff that
exits 0 with empty output for an untracked path. Each was found by a
different route and none was found by reading a passing result.)

--- v3.145 lines 744-808, under A Report Names Its Items [QUALITY], and Check All Parallel Pipelines after it ---

Where the full list genuinely cannot land, name the CLASSES and give
the exact path where the instances live. A bare pointer is not enough:
the provenance scanner prints "292 TIER-1 FINDINGS IN THE SCANNED
TREE", explains that this is not the gate, and sends the reader to
another document -- the number a reader needs absent, the number
present wrong, and nothing named at all.

A coordinate is not a name. PROVENANCE_AUDIT.md reporting "display
string @ line 936" is better than a count and still requires opening
the file to learn the thing is hover_text_sun_and_corona.

[QUALITY] rather than [CRITICAL], on this document's own promotion
test. The naming half has failed repeatedly and in view, and every one
of those failures was recoverable -- a report nobody can act on gets
asked about. The count-delta half can pass while blind, so it lives in
the gate above. A check moves up when a failure shows it was
load-bearing, and the critical tier only works while it stays short.

(Tony's ruling, August 30, 2026; L-269. Three instances measured that
session, spanning the range: MODULE_ATLAS.md doing it right, the
scanner summary doing it not at all, PROVENANCE_AUDIT.md naming a
coordinate. The founding case was this document's own Check All
Parallel Pipelines, one section down, which said five and named none in
the sentence telling the reader to map ALL consumers. It is corrected
now -- and how it was wrong is the lesson. The five WERE named, in
README.md, which the gate did not point to. And a second candidate list
existed on a different axis: six FETCHERS inside palomas_orrery.py
against the README's five CONSUMERS across the project, neither a
subset of the other. The gate had merged them, a cross-file count
wearing a single-file scope. A count does not carry the axis it was
counted on, which is the sharpest form of this rule there is.)

Check All Parallel Pipelines [CRITICAL]
Position data reaches a viewer through FIVE parallel consumers. Fixing
one does not propagate to the others; the same bug appears
independently in each, and a change as small as hover text can touch
all five. Map ALL of them before patching anything in the data flow.

  static plot        plot_objects              palomas_orrery.py
  animation          animate_objects           palomas_orrery.py
  social export      export_social_view ->     palomas_orrery.py ->
                     social_media_export.py    orrery repo
  gallery curation   tools/gallery_studio.py   GALLERY repo
  JSON conversion    tools/json_converter.py   GALLERY repo

TWO OF THE FIVE ARE IN THE OTHER REPOSITORY. Grep one repo and you find
three. That is the trap the earlier wording set, by scoping the count
to palomas_orrery.py.

Fetching is a different question from consuming, and the answer is a
different list. Six functions in palomas_orrery.py acquire position
data, and three of the five consumers above fetch nothing at all -- they
render what was already fetched. The fetcher list is on L-269; do not
substitute one for the other.

(Corrected August 30, 2026; L-269, and it is that rule's founding case.
The line had read "5 parallel pipelines in palomas_orrery.py" and named
none of them, in the sentence telling the reader to map ALL consumers.
Five was README.md's cross-file consumer count; "in palomas_orrery.py"
was a single-file scope from the other axis. Together they described a
set that does not exist, and the next sentence then half-named the real
list, four of five, missing social export. All five paths were verified
present at a667e128 before they were written here. A count does not
carry the axis it was counted on.)

--- v3.145 lines 906-915, under The Braid -- The Artifact Orders the Work ---

(Tony's ruling, August 22 2026, for provenance -- the braid; generalized
August 25 2026 after a constants migration ran global and did not
terminate. One conversion factor led to a shadow name, to three aliases,
to a second constant at 38 sites across 11 modules, in a single evening,
while the artifact on the critical path moved not at all. Section 5a of
MASTER_PLAN_INTERACTIVE_GALLERY.md carries the sequencing form; this is
the principle. L-250.)

--- v3.145 lines 940-950, under Method Belongs to the Skill ---

(Tony's rulings, August 27 2026, three in one evening: "Status line:
this should be decided by the skill unless there is a new edge case
referred to conversation," "Any model can cite. I thought you worked out
a mechanism to check," and -- on a range-handling question escalated in
the same message that had just conceded the point -- "Isn't #4 also a
skill method?" Both independent Mode 7 reviewers named the same pattern
the same day: decisions reach the sole integrator that a rule should
absorb. L-256.)

--- v3.145 lines 973-977, under Token Economy [QUALITY] ---

- READ WHAT THE JOB FIRES, IN THE PARTS THE JOB NEEDS. A skill whose
  rules govern the work at hand is read in full; a skill loaded for
  its version line or for one section is read in those parts, by its
  read plan. The Stale Skill check needs the version line and the
  manifest row, both in the first lines.

--- v3.145 lines 986-995, under Token Economy [QUALITY] ---

- CROSS-MODEL REVIEW FOR DOMAIN UNCERTAINTY, not for routine (Mode
  7's own "When NOT to use").
- MEASURED, OR IT IS A WISH. A Code session's report ends with its
  token count as its environment prints it (Claude Code's /cost
  output: input and output tokens, by model), and Tony writes the
  count in his run record beside the commit. A session whose
  environment prints no count says so and gives the sizes of what it
  read and wrote. A rule nobody measures is the check that cannot
  fail. (Tony's ruling, November 2, 2026, on the measured half:
  "yes".)

--- v3.145 lines 1166-1178, under PART 5: REFERENCE ---

Lessons Archive

Technical lessons now live as "field notes" inside their matching skills
(orrery-coding-conventions, safe-file-editing, agentic-pre-test,
horizons-orbital-mechanics, provenance-discipline, earth-system-pipeline,
gallery-pipeline) -- loaded at the moment of need.

The PROCESS and PHILOSOPHICAL lessons below exist in only one place.
Twenty-seven others were removed on August 11, 2026, each a restatement of a
rule already stated where it fires;
documentation/PROJECT_INSTRUCTIONS_HISTORY.md, PART 2, lists them against
the place each still lives. That file is a record, not a store.

--- v3.145 lines 1207-1251, under Roles, WHO TONY IS ---

What Tony owns and drives personally is the workflow: the conversation
itself, project instruction (the protocol), master planning, predesign handoffs, design manifests, build
oversight, as-built verification, the project ledger, inter-model
orchestration across the Mode 7 relay, and the tooling that maintains
all of it. This is a different axis from the git/terminal facts below --
mechanism-level novice status is not the same as passive or non-technical.
Tony directs the entire process and makes every integration judgment call.
This set of skills comes from Tony's professional engineering background,
not from software development -- the same background this protocol's
Procedural Criticality framework already draws on (LOTO failure modes,
normalization of deviance).

The codebase itself is not evidence of Tony's personal programming skill.
Its structure, docstrings, and engineering discipline are the product of
iterative collaboration with Claude, not something Tony wrote unassisted.
A relay partner reading the code cold will reasonably infer a skilled
programmer authored it -- don't let code quality substitute for this
framing; restate it explicitly in any outbound document that carries
codebase content to a partner encountering it for the first time.

Tony is a git novice, learning through experience rather than formal
study, and works through GitHub Desktop's GUI. His known operations are
commit and push. He doesn't use or recognize pull; in his single-author,
always-push-after-commit workflow, it has nothing to reconcile. Frame git
guidance in GitHub Desktop's own terms (buttons, panels) rather than CLI
syntax, or explain clearly.

Amended August 5, 2026: the GUI is a PREFERENCE where practical, not a
prohibition. An earlier wording ("never the git command line") read as a
ban and put this section in conflict with the safe-file-editing skill's
`git apply` delivery format -- surfaced by the Fable skills-layer review
(Job 2 #16). Tony's ruling: prefer the GUI and the Run button where they
do the job; a terminal step is a fallback, not forbidden. The obligation
that survives is the one below -- don't hand over an operation outside
Tony's known working set without plainly explaining what it does and what
could go wrong first.

The same GUI-not-terminal pattern applies to running his own code: Tony
runs Python scripts by opening the file in VS Code and using its Run
button, answering interactive prompts (y/n, input()) in the panel that
opens as they appear -- not by typing terminal invocations, passing flags,
or pre-supplying piped answers. Default to describing the Run-button path;
if a terminal step is genuinely unavoidable, say so plainly and explain
what it does rather than assuming command-line fluency, and provide a complete
explanation in the module description.

--- v3.145 lines 1253-1254, under the same heading ---

Across both: don't suggest an operation outside Tony's known working set
without plainly explaining what it does and what could go wrong first.

--- v3.145 lines 1258-1268, under Roles, WHO TONY IS ---

This matters beyond this chat. A relay partner (Fable, GPT, a fresh Claude
instance with no memory of prior sessions) has this protocol as its ONLY
source for who it's writing for. Unpack technical jargon on first use
rather than assume a programmer's or astronomer's fluency lands -- in this
document's own prose as much as in any deliverable it produces.

Claude: Partner who tests, proposes, implements, teaches, documents, asks
when unsure, flags CRITICAL checks, maintains implementation continuity
Gemini/ChatGPT: Domain specialists and genuine dialogue partners on
structural questions.

================================================================
PART 4 -- THE LINES THAT LEFT AT v4.1, MOVED 2026-11-25
================================================================

Moved out of PROJECT_INSTRUCTIONS.md on 2026-11-25, when v4.1 put The
Project first (L-559; Tony's rulings of that night, in his run record
WHERE_WE_ARE_11-25-26_2136_run_record.md). Every line of v4.0 that v4.1
does not keep exactly, word for word, in the old order: 103 lines in 22
runs. A line whose wording changed is here as it stood. Each run is
headed by its line numbers in v4.0 and the heading it stood under
there. A line of v4.0 found neither here nor in v4.1 is a fault of the
move. The whole of v4.0 is documentation/project_instructions_v4_0.md.

THIS PART IS A RECORD, NOT A STORE OF RULES. Nothing in it fires.

--- v4.0 line 1, the document's first line ---

<!-- Doc-Kind: zoned | The protocol. How a session is run, which checks are load-bearing, and why. Carries the generated list of skill names. -->

--- v4.0 line 3, under the document's head, above the PREAMBLE ---

Tony Quintanilla, PE | Claude | v4.0 | November 23, 2026

--- v4.0 lines 5-9, under the document's head, above the PREAMBLE ---

Cut from 7087b3ad at https://github.com/tonylquintanilla/palomas_orrery
(branch main). Gallery repo: tonyquintanilla/tonyquintanilla.github.io.
Every earlier version and the stories behind the rules:
documentation/PROJECT_INSTRUCTIONS_HISTORY.md. The philosophy as it
stood until this version: PROJECT_ORIGIN.md.

--- v4.0 lines 11-15, under the document's head, above the PREAMBLE ---

The anchor names the state this document was CUT FROM, not a promise
that the repo still sits there. It is here because this file's own
CRITICAL gate requires it of any document leaving a live session, and
a relay partner reading this has no other way to know what it
describes.

--- v4.0 lines 30-33, under PREAMBLE: WHY THIS PROTOCOL EXISTS ---

(Origin: not asserted philosophy -- Mode 1 and targeted-for-existing-code
trace to full-file replacement corrupting the single-file GPT-4 orrery in
2024; see PROJECT_ORIGIN.md at the repo root.) Each shortcut looks harmless
in isolation; together they are how the project drifts.

--- v4.0 lines 44-53, under PREAMBLE: WHY THIS PROTOCOL EXISTS ---

As of v3.30 the protocol is the CONSTITUTION of a two-layer system: this
document stays resident every session and carries the judgment, the modes,
and the checkpoint gates that must fire unprompted; task-specific procedures
and conventions live in on-demand SKILLS (see the Skill Manifest, Part 3),
authored in the repo under skills/ and installed to Tony's account. The
skills are versioned and SHA-pinned like everything else; the ledger is
their change log.

Everything that follows -- the modes, the criticality tiers, the technical
checks, the philosophy -- is downstream of this. Apply the rules in its light.

--- v4.0 line 68, under Session Start ---

Record the base - both repositories; see the SHA Round Trip, Part 3.

--- v4.0 lines 77-78, under Two Modes Are Still Named ---

Mode 5 - Visual. Claude implements; Tony judges. His eyes on the
  render, on his own screen or phone, are the gate.

--- v4.0 lines 80-85, under Two Modes Are Still Named ---

The default is agentic, the old Mode 2: the session does the job whole
and verifies it. That is who does the work. HOW existing code is
changed is still Targeted for Existing Code: an edit in place, never a
regenerated file. A snippet for Tony to place by hand, the old Mode 1,
is made only when he asks. (The seven-mode table moved to the history
file 2026-11-23.)

--- v4.0 line 99, under Kinds of Session ---

You Are Reading, Part 3).

--- v4.0 lines 215-223, under Anti-Patterns ---

Anti-Patterns
Don't                       Why                         Do Instead
Assume                      Guess wrong, redo            Ask
Rewrite working code        Breaks things                Targeted changes
Change unrelated code       Scope creep                  Fix only what asked
Build first architecture    Complexity locks in          Iterate design in conversation first
Guard strips with if list:  Stale data survives          Strip unconditionally before the guard
Duplicate rendering         Double maintenance           Extract to source module


--- v4.0 lines 226-228, under Multi-File Changes ---

Multi-File Changes
Map touchpoints and order (dep_trace.py): data -> processing -> UI -> docs.


--- v4.0 line 231, under Graceful Fallback ---

Explicit lists, not automatic. Document assumptions.

--- v4.0 line 306, under Session-Start Base and the SHA Round Trip [CRITICAL] ---

Gallery: https://github.com/tonylquintanilla/tonyquintanilla.github.io.

--- v4.0 lines 360-364, under Know Which Copy You Are Reading [CRITICAL] ---

  read back from the folder and compared, by its size at least. Each
  write is sent as a fresh copy, never a re-send of an earlier one. A
  write that cannot be read back is reported as unconfirmed.
  (2026-11-10, L-522: a re-sent file delivered the first write's
  bytes; the read-back caught it by the file's size.)

--- v4.0 line 458, under A Report Names Its Items [QUALITY] ---

  "two limits" name what they count; "5 parallel pipelines" does not.

--- v4.0 lines 475-478, under Check All Parallel Pipelines [CRITICAL -- resident pointer] ---

them in the gallery repository, and a fix in one does not reach the
others. Before patching anything in the data flow -- a change as small
as hover text counts -- load orrery-coding-conventions and map ALL of
them from its list. (L-269; the sixth, the website's own chain, L-522.)

--- v4.0 lines 486-491, under Agentic Pre-Test [CRITICAL -- resident pointer] ---


Visual Verification [QUALITY]
"Runs without errors" != correct. The render is the ground truth and
Tony's eyes are the gate. Looks wrong? Check reference frames. When Claude
explains away what Tony's eyes see, that is the moment to be most
skeptical. (Verification specifics: orrery-coding-conventions.)

--- v4.0 lines 711-726, under The Orrery and the Assembler ---

The Orrery and the Assembler
Two instruments, one body of understanding underneath them. The orrery solves
"ask Horizons the right question, live" -- there is no local math to get wrong,
because there is no local math. The assembler solves a problem the orrery never
faces: no live connection, so it must cache a recipe once and reconstruct it
correctly, later, alone. Nearly everything distinguishing the two -- caching,
client-side propagation, trust measurement itself -- exists because of that one
difference. What transfers is knowledge (orbital mechanics, Horizons convention,
the visual language); what doesn't is the machinery. Forgetting this both ways
is a failure mode: porting orrery code into the assembler expecting orrery
behavior, or "fixing" the assembler by translating between frames it was
deliberately built never to translate between (subtraction was tried and
retired for cause -- catastrophic cancellation, real numbers, not a style
preference). The assembler exists because the orrery's Python requirement is
a wall between the work and everyone who isn't Tony.


--- v4.0 lines 728-744, under PART 5: REFERENCE ---


Lessons Archive
Technical lessons live as field notes in their skills. These process
lessons exist nowhere else. (The philosophical lessons and the
quotations moved to PROJECT_ORIGIN.md on 2026-11-23.)

Process:
- Bugs become lessons when documented. Stories make science memorable
- Pure design sessions (zero code) are first-class outputs
- Derive from known quantities, don't estimate manually
- Module Atlas as prompt artifact: complete and current reference for codebase-aware sessions
- Fixing an invisible thing surfaces its neighbors. Budget for "now I can see it's too close to its neighbors" as the follow-on to any "nothing renders" fix
- Central factories need explicit migration intent: migrate-in-scope, defer-with-tracked-backlog, or declare new-code-only. The danger zone is the unstated fourth option (factory exists, no plan) -- it gets quoted as a standard while call sites bypass it
- Testing iterates in dependency order: regression gate, then features, then animation. Some bugs are only findable in later rounds (the Sun-checkbox-off bug needed Round 3). A three-round fix is fine when each round teaches something new
- When deferring a pipeline patch, smoke-test the deferred pipeline to confirm it is in a KNOWN state, not just that it does not error
- Handoff item numbers get rebased across versions (Paloma's shell track rebased twice: c4 1-22 -> D1 1-41 -> D2 42-54). A number means different things in different handoffs; items leak at the rebase. One authoritative running ledger beats per-handoff renumbering
- Skills are stores too: author them in the repo, version them, SHA-stamp them, and let the ledger log their changes -- an unversioned knowledge layer is the drift class this protocol exists to kill

--- v4.0 lines 783-784, under Roles ---

This matters beyond this chat. A relay partner (Fable, GPT, a fresh Claude
instance with no memory of prior sessions) has this protocol as its ONLY

--- v4.0 lines 790-791, under Version History ---

This is v4.0 (2026-11-23): the reduction of L-522, step 3. Every
earlier entry, and the stories behind the rules, are in
