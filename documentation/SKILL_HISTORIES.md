<!-- Doc-Kind: hand | The older version history of the long skills, moved out of each SKILL.md so the skill opens with its rules. A record, not a store of rules. -->
# Skill histories

Moved here from the skills' own SKILL.md files on 2026-10-05 (L-418),
from palomas_orrery @ 72e3b55805c29f1f08a583864bd815a47e7434c6 at
https://github.com/tonylquintanilla/palomas_orrery (branch main).

THIS FILE IS A RECORD, NOT A STORE OF RULES. Nothing in it fires, and
no session needs to read it to work correctly. Each skill keeps its
three latest version entries; when a fourth is added, the oldest moves
to the end of that skill's section here -- the rule the protocol uses
for its own history. Every entry below is word for word as it stood in
the skill, in the skill's own order.

## provenance-discipline

v2.23 settles L-398 with one new section, A Computed Position Prints
What Its Errors Earn. A distance worked out from served elements prints
to the Report test's place for the LARGER of two errors: how far our
arithmetic may have drifted from Horizons, and how well JPL knows where
the body is at all. Tony's ruling, 2026-10-01: "use whichever is
larger". Drift alone had printed Pluto to ten figures. The section's
second half is the case the source's accuracy forced: an ACCURACY
STATED ONLY IN WORDS is stored as the place those words report to --
the place the Report test gives for every value the words can mean,
the coarser where they could mean two -- and never as a number the
source does not print. JPL's 2014 report gives three groups, so 1 km,
100 km and 10,000 km. The last is one place coarser than the session
plan of 2026-10-01 said; Tony confirmed it as recommended the same day.
v2.22 settles L-345: A VALUE IN ANOTHER UNIT IS COMPUTED, NEVER STORED,
AND ITS COUNT COMES FROM ITS SOURCE ROW ALONE. Each quantity is one row,
in the unit its best source gives it, with that source. Its value in
any other unit is worked out from the row's full digits and rounded
once, by constants_rows.conversions(), and the export serves it as
"in" (schema 6); no second row states it. The count: the source row's
uncertainty -- stated, or half a unit of its last declared place, or
half a unit of the last place of an exact row's print count -- scaled
by the exact factor, then the Report test's place. It replaces 2.21's
"for now" sentence, so a single measured value scaled by an exact row
is no longer left under fewest figures. It cuts both ways: the
chromosphere keeps 1.003 solar radii, and the bow shock's 13.5 Earth
radii is 86,000 km (two figures), not 86,200. Rule 8's checker
paragraph is widened to match. Tony's ruling, 2026-09-28, on Claude
Fable 5.1's recommendation; handle L-345.
v2.21 adds one paragraph to Rule 3: a value good to a decimal place,
scaled by an exact row, keeps its place and not its figure count. A
sum good to thousands of kilometres divided by the nominal solar
radius is good to thousandths of a solar radius; counted by fewest
figures it would keep three, and three figures of 1.003 is a factor
of seven coarser than three figures of 698,000, because the leading
digit went from 6 to 1. The reference page names the case as its
unit-conversion exception (8 inches converts to 20. cm, not 20 cm).
It reaches sums and differences only; a single measured value scaled
by an exact row stays under fewest figures for now.
Rule 1 gains the seventh form that carries it; the ceiling's
implied-uncertainty bullet says a converted place is not that; the
Report bullet cross-links; Rule 8 says how the checker finds the
place and prints it. The worked case is the top of the chromosphere,
which prints 1.003 and not 1.00: at 1.00 the export, which rounds to
the count, would have drawn it on the photosphere and erased the
2,000 km hairline promoted on 2026-08-16. Before this the two forms
of the same expression counted differently, 1.00 sum-first and 1.003
divide-first, and the unit check forced the coarser. Tony's ruling,
2026-09-28, on Claude Fable 5.1's recommendation, checked against
the reference page the same day. Handle L-322.
v2.20 writes down where a trailing ".0" comes from, in Rule 2. It is
Python, by three routes, and none of them is a statement about
significant figures: a decimal point is typed to make a number a
float, Python's division always returns a float, and a float printed
without a format always shows ".0". So a row's figure count is never
read from its literal, its printed form or its exported form, which is
why the count and an exact row's print count are both fields. Tony
asked for the claim to be checked and added on 2026-09-27, when the
Stage D print counts were settled from what each row says it was
chosen with. Checked by running Python 3 and Node. RULE 7'S EXACT ROW
is brought into line with the code that builds it, orrery patch D15:
the print count is read only directly after "exact --"; a declared
construction prints the digits of the value its rule gives, so the
outer belt's midpoint of 4 and 5 prints 4.5; the checker refuses a
count with more digits than the number has, one too small to write it
in full, and anything but 1 on a zero; and exact_rows_report.py
--check fails the maintenance run while any printed exact row is not
printed by its count. The last two are Claude Opus 5.5's additions in
building D15, approved by Tony the same day. Handle L-322.
v2.19 replaces one worked example that had gone stale. Rule 7's exact
row said Earth's obliquity "prints 23.439291 degrees". Since the Stage
D manifest's revision 3 (2026-09-23) no display prints the obliquity:
the axis hovers print the tilt of date, worked out from the pole
Horizons serves, and the obliquity row is used only as the angle that
defines the ecliptic frame. The rule itself stands; the example now is
the gallery's magnetopause hover, which prints the exact row
EARTH_MAGNETOPAUSE_CUT_ANGLE_DEG today with a width chosen at the call
site. Found carried in two handoffs; checked against the skill, the
manifest and the code on 2026-09-25, where every consumer of the
obliquity was also confirmed to use the right value for the right job.
Handle L-322.
v2.18 settles where a drawing number lives and how an exact number
prints, before L-322 Stage D builds on both. THE SCOPE BOUNDARY in One
Value, One Home becomes THREE KINDS OF DRAWING NUMBER, Tony's ruling
of 2026-09-22: a physical value (a size, an edge, a cut angle) lives
in constants_new.py, sourced or declared; an eyeballed value does not
promote and is cleaned up as the braid reaches it; a rendering setting
(point count, opacity, colour, marker, font) stays in the drawing
code. The test is whether changing the number moves WHERE something
is drawn. This removes a contradiction: A Drawing Approximation Does
Not Promote said opacity and point count stay in the store, while One
Value, One Home kept them in the drawing code. RULE 7 GAINS THE EXACT
ROW: an exact quantity is stored in the form its definition prints,
every exact row a display prints states a print count as a field, and
the page prints by that count instead of by a width chosen at each
call site. RULE 1 gains the sixth form that carries it. RULE 3 GAINS
THE CONVERSION ROW: a unit conversion inside an expression is an
exact row with a compound-unit token, never a bare 3600, because the
unit check converts units by itself. WHEN THE SOURCE GIVES A RANGE
gains its default: the midpoint, unless the row states a reason for
an end. Worked cases: Earth's obliquity, which Horizons defines as
84381.448 arcseconds, and Earth's sidereal rotation period, whose
bare-divisor draft failed the unit check while the figures check
passed it. From Claude Fable 5.1's review of the Stage D manifest and
Claude Opus 5.5's answers to it, 2026-09-23; every form was run
through both checkers on a throwaway copy at ac25d4f4. Handle L-322.
v2.17 closes the gap a display decision opened. Asked whether Earth's
dipole tilt should print 9.4 or 9.4105, a reviewer offered a
readability call; Tony asked what the basis was -- "the basis should
be in the skill not arbitrary" -- and there was none: Rule 7
permitted a shorter display and gave no method. RULE 7 IS REPLACED
WHOLE: a display prints the declared count and never chooses fewer;
a number that reads as too many figures is a finding about the ROW,
fixed under Rule 3, never by the page. RULE 2 GAINS THE DECLARED
CONSTRUCTION: a drawing value that is a stated rule over measured
rows is exact as a construction, the checker accepts exact on it
only when its status begins declared, and the export serves it
unrounded so every consumer draws the same value. RULE 3 GAINS two
rules for a derived quantity: a rate is written as the derivative,
never as a difference of two evaluations, because the difference
form takes its count from the largest inputs rather than from the
quantities the rate rests on; and an angle computed from a pure
number multiplies by the exact row DEG_PER_RAD instead of calling
degrees, because the unit check sees a bare number and refuses the
call. SHOW OR CAP gains the snapshot of a moving quantity: where the
source publishes the rate, the store holds its inputs and the page
shows the epoch and the rate. RULE 6 says a whole the source defines
from parts it prints is a derived row over rows for the parts, never
a typed result with its working in a comment. WHEN THE SOURCE GIVES A
RANGE says a pick typed as a literal with its range in prose does not
meet it. The worked cases: Earth's dipole tilt, which IGRF-13 does
not print and which the store held at 9.6, a figure in no epoch of
the cited source; its rate; and the outer belt's peak, a midpoint of
the L = 4 to 5 band typed as a literal with the band in prose. Five
documents by Claude Fable 5.1 and Claude Opus 5 on 2026-09-21, each
tested against the checkers before the next was written; GPT 6
reviewed one round. Handle L-322.
v2.16 writes down how a stated uncertainty decides a figure count,
before L-322 Stage C2 builds the check for it. Rule 3 already said the
uncertainty decides and counting is the fallback, and the procedure it
was adopted from says to propagate; neither said how, and the checker
counts only. On Tony's instruction of 2026-09-20, "See the Skill on
significant digits", the magnetopause standoff was worked by the rule:
Shue's five coefficient uncertainties propagate to +/- 0.13 Earth
radii, which the reference page's single-number rule reports to
tenths, 10.3 -- the stored 10.25 was a figure too many. RULE 3 GAINS
THE CEILING, in five parts: which uncertainty is propagated (the
inputs', not a model's scatter about its data); show or cap for an
approximate relation; when propagation sets the ceiling and when
counting does; how to propagate (central difference, root-sum-square,
from full digits, independence stated with its bound, an implied
half-unit for a primary that states none); and how to report, with
the page's words kept apart from the log-scale measure this project
adds. RULE 1 gains the field form of an uncertainty, so a checker
reads a field and never prose. RULE 8 gains the ceiling check,
specified here and built at C2. Claude Fable 5.1 reviewed the text
twice before it was cut; its second look found that an earlier form
of the ceiling rule would have failed fifteen finished C1 rows, and
the rule now fails a row only for claiming more than its uncertainty
supports. Handle L-322.
v2.15 repairs the figure rules against the source they cite, after
Claude Fable 5.1's review of L-322 Stage C1 found the walk deciding a
rule inside one constant's comment. RULE 2 GAINS THE CONDITION IT HAD
DROPPED: a trailing zero after a decimal point is significant when it
falls within the source's reporting resolution, which is what the cited
page says and what makes 1500 m two figures rather than four. Without
it the rule was simply wrong, and the walk's invented alternative --
that a padded zero never counts -- was wrong the other way. RULE 3
GAINS a sentence it never had: a row may declare FEWER figures than its
inputs support when the relation is itself approximate, with the reason
in words on the row. Earth's Hill sphere is the case; it declared seven
and told the reader to report three. THE ASTM REFERENCE IS DEMOTED TO
AN ASIDE on Tony's ruling of 2026-09-19: E29 costs $86, so a rule this
project works from could not be opened by anybody in the loop, which
fails our own Access Standard; and its scope is conformance with
specification limits, which the orrery does not have. Two stale
examples are corrected. Handle L-342.
v2.14 writes down L-322 ruling (b), the read. It has been a ruling
since 2026-09-11 and lived only in the ledger, and a convention that is
not in the skill does not travel -- the protocol has recorded that
lesson three times. The Status Line gains The Read Field: a
"# Read: <page or table>, <date>, <reader>" line on a measured row
whose value is DRAWN in a published exhibit, or that feeds one. WHO
DOES THE READING IS DECIDED BY ACCESS, on Tony's ruling of 2026-09-19,
so the builder reads what it can open and names itself, a row only Tony
can open goes to him in a FILE and never as a list in chat, and a
source neither can open fails The Access Standard. A model's read
counts and the line says so; a read reconstructed from training is
worse than no read, because it stops the next reader from looking. The
Unit Field now points at constants_tokens.py, which owns the token
table, the RETIRED_TOKENS list and the "named number" marker, and names
"# Read:" among the fields a row's single slice visit writes. Rule 8's
enumeration names BOTH routes to a derived row -- its arithmetic and
its "# Derived:" line -- because a typed number carrying a
"# Derived:" note is a literal whose arithmetic lives in prose, and the
checker must still name it. The worksheet schema gains the "Read by"
column promised on 2026-09-11 and missed by 2.13. Handle L-322.
v2.13 settles L-322 (d), significant figures, on Tony's rulings of
2026-09-16. The Figure Count Is a Declared Field [QUALITY] joins
Report to the Figures You Have: a "# Figures:" line beside every
value, counted by the standard rules (fewest figures for products
and quotients, coarsest decimal place for sums and differences,
exact and declared numbers never limit a result), computed from the
primary inputs at full precision and rounded ONCE at the reporting
step, half to even. A Derived Row Stores the Figure Its Sources
Support [CRITICAL] is WITHDRAWN on Tony's word of the same day: a
rounded literal at rest is a rounded intermediate for every row that
chains from it, which is the error the procedure exists to prevent.
The store holds the derivation; the export rounds. The Status Line
gains The Unit Field, carrying L-322 ruling 1 into the skill, where
it had not travelled. Handles L-322, L-325, L-335.
v2.12 adds five rules from the L-321 cross-check round and one
carried from L-325's Gap. Worksheet Types gains the row-job
vocabulary the round actually ran -- [CITATION] and [DISCOVERY] --
with the schema that carries it, and two rules that depend on it: A
Negative Verdict Shows Its Search [CRITICAL], because UNSOURCED is
the one token pointing at no document anybody can open, and Route
the Effort Tier by Job Type [QUALITY], Tony's ruling of 2026-09-13.
The Access Standard gains a source names what was OPENED, after a
checker returned the right URLs under the wrong author names. Step 1
of the Review-Repair Protocol gains A Link Is an Object, Not Text
[QUALITY] and the three things the prompt must require. The roster
records that Gemini's fetching is tier-dependent, so L-276's
constraint is about the interface and the tier rather than the
vendor, and that a checker inside the Project is not independent for
a rerun. A Derived Row Stores the Figure Its Sources Support
[CRITICAL] joins The Store Carries the Verified Figure, closing the
Gap L-325 parked for this bump. Handles L-321, L-325, L-314.
v2.11 adds A Drawing Approximation Does Not Promote [CRITICAL],
directly after Measured Is the Goal, Declared Is the Fallback,
whose direction of travel it bounds. That section says a declared
value is promoted to a measured one as soon as it can be; this one
says a number that was never a value -- a shape typed into a
renderer because the render looked right -- has nothing to promote
and must not be moved into the store. Founding case: Earth's
magnetosphere, where a half ellipsoid with typed axes, a conic
eccentricity typed at the call site and a sweep cap the code itself
labels a MODE-5 KNOB were all candidates for promotion into
constants_new.py, and Tony refused it -- "we are not promoting
Mode 5 approximations." Handle L-306.
v2.10 adds The Store Carries the Verified Figure [CRITICAL] under
Report to the Figures You Have, which governed REPORTING and left
the stored value uncovered. Founding case: RADIATIVE_ZONE_AU held
0.7 beside its own comment saying it rounded 0.713 -- the store
recording that it was rounding, and rounding anyway, in a value
drawn on a public page. The rule is narrowed in the same breath
against the two cases it would damage: a pick from a range stays
a declared choice, and a visibility stylization promotes when the
physical value becomes drawable rather than for want of digits.
Tony's ruling, 2026-08-29, and the reason it is a SKILL rule and
not a decision: it resolves the same way next month, for a
different constant, in a different file. Handle L-258.
v2.9 moves the gate UPSTREAM, from serving to export, on Tony's
ruling of 2026-08-28. 2.8 put it where the harm lands; 2.9 puts it
where a check can still run. `provenance_scanner.py` exists only in
the orrery repo, and `gallery_cache_builder.py` lives in the gallery
repo and scores nothing, so a gate at serving sits downstream of the
last checker in existence and across a repository boundary. The WHY
is unchanged and the WHERE is separated from it explicitly, so the
gate cannot drift back on the reasoning that publication is where a
visitor is harmed. One section rewritten, nothing else touched.
v2.8 adds nine sections and revises four passages, from Tony's
rulings of 2026-08-27 and the two independent Mode 7 reviews of the
same date. The Gate Binds at SERVING [CRITICAL] moves the binding
point from drawing to publication. The Access Standard [CRITICAL]
makes reachability a precondition of a citation -- no paywalls.
The Status Line [CRITICAL] has each value declare its own provenance
state so the scanner reads instead of inferring. Measured Is the
Goal, Declared Is the Fallback [CRITICAL] carries the range rule.
The Exhibit Requirement [CRITICAL] makes a verdict without a
quotation UNVERIFIED. A Cross-Check Retires With Its Value or Its
Citation [CRITICAL], Observations Are Sourced Facts [CRITICAL],
Uncited Goes to the Ledger [QUALITY], and Examples Go Stale Like
Values [QUALITY] complete the set. Revised: the exhibit's reader,
Gemini's book access (demoted to lead generation), the
two-annotation criterion for V_CROSS_CHECKED (retired -- it measures
concurrence), and one stale worked example. Handle L-256.
v2.7 adds three sections from Tony's rulings of 2026-08-26, each of
them a gap this skill had rather than a refinement of something it
said. One Value, One Home [CRITICAL] states positively what No Shadow
Constants only prohibited, and extends it to prose and to dead code.
Report to the Figures You Have [QUALITY] had no home in any skill.
A Breadcrumb Must Not Cite [CRITICAL] records why an honest
"pending sourcing" note cannot carry its own references (L-253).
Founding case for the first two: Earth's four interior hover strings
typed their boundary figures for months beside a radius_fraction that
disagreed with them by up to 297 km, and nothing here covered it.
v2.6 adds The Two-Dispatch Rule [CRITICAL] under Model Roles in the
Competitive Pattern -- L-217, after a Mode 7 review prompt asked two
model legs to answer Part A before reading Part B, which neither could
do and neither answer could be distinguished on.
Source: project_instructions_v3_29.md Part 3 (Provenance Audit, Fetched vs
Recalled) + food insecurity build handoff + scanner source at HEAD. v1.1
adds the report domain-classification mechanics, the Review-Repair
Protocol (promoted from documentation/provenance_audit_handoff_v4.md),
and field notes from the F1 provenance-cleanup groundwork session (July
2026): the by-file/by-file-type report breakdown, a self-referential
scanning quirk, and a stale-audit-doc near-miss. v1.2 updates the
role-driven-inclusion bullet for L-163 Phase 3: a coverage gap is
resolved by tagging the module's own docstring, since ROLE_MAP is now a
regenerated mirror rather than a hand-maintained dict. MODULE_DOMAIN_MAP
and classify_domain() are unaffected and remain hand-maintained. v1.3
adds No Shadow Constants [CRITICAL]: local copies of constants_new.py
values must be deleted and replaced with proper imports -- a frozen copy
bypasses the citation chain and drifts silently, same failure class as
citing over recalled data. v1.4 rewrites Review-Repair Protocol step 2:
cross-checking is the competitive pattern (same worksheet, independent
models, Tony compares), not one model reviewing another's output.
v1.5 adds Model Roles (tested roles for Claude, GPT, Gemini, Fable in
the competitive pattern -- emerged from the Mars and constants_new.py
cross-check sessions, August 2026), two worksheet types (value
verification vs citation verification), the Cross-checked annotation
format, and the Batch Worksheet Workflow. v1.6 adds two rounds to that
workflow (blind source lookup and the Fable consistency audit), the
model-credit convention, the retirement of the `# Verified:` stamp
format, Geometry Constants as First-Class Claims, and three field notes
-- all earned in the L-156 Phase 2 Batch 1 cross-check and the Fable
shell-consistency audit, August 3-4, 2026. v1.8 adds Worksheet First,
Annotation Second (an annotation naming a worksheet that does not exist
is cite-to-clear in the annotation's own format) and the field note that
an evidence artifact is filed as received -- both earned August 10, 2026,
when a recovered worksheet proved an annotation true that the session had
already talked itself into calling fabricated.
v1.9 narrows The Goal State to the ACTIVE BUILD PATH gate Tony
ratified 2026-08-05 (L-184), keeping global Tier-1 = 0 as the
stated destination rather than the firing rule. The skill had
carried the retired global gate for a week; caught by Fable's
document-layer claim audit, finding F1, August 11, 2026.

v2.0 (August 12, 2026) replaced the annotation grammar: checker first,
optional ` -- <source>` clause, and the retired source-first order now
REFUSED as `legacy_source_first` rather than reconstructed. The old
order was ambiguous by construction -- a source carrying its own
publication year ate the check date, so the model name landed outside
the checker identity and two annotations by two DIFFERENT models read
as one checker written twice. All 134 lines were migrated. The
store-binding check lives in skills_index.py, which asserts that every
annotation example in every SKILL.md parses as the scanner reads it --
placed there because it runs at the moment a skill changes, which is
the moment the drift is introduced.

v2.1 (August 13, 2026) extends Worksheet First, Annotation Second with
two clauses about what the worksheet has to CONTAIN, and specifies the
worksheet table schema and verdict vocabulary at the prompt so the
evidence arrives usable. Earned August 12-13: two annotations in
constants_new.py credited a worksheet for checks it explicitly did not
perform, and one cited worksheet was prose a tool cannot read. Tony's
ruling -- we do not have to accept and interpret incomplete or
malformed answers -- is the second clause, and the session that
produced the evidence can be reopened to finish the job.

v2.2 (August 13, 2026) defines DERIVED, which v2.1 listed in the
verdict vocabulary without ever saying what it meant, and separates
two things the send-back rule had run together. A row that is
INCOMPLETE goes back to its originator. A row that is COMPLETE and
disagrees with the code is a FINDING and comes to conversation,
because the disagreement may be a convention mismatch rather than an
error in either place. Earned August 13 on the Eris and Pluto Hill
sphere rows, where checkers computing at semimajor axis disagreed
with code computing at perihelion and nobody had done bad
arithmetic. Tony's rulings: PARTIAL and APPROX return
unconditionally, and an adjudication is recorded with its reason so
the next run does not re-raise it.

The resident protocol carries the two governing principles as CRITICAL
gates: Fetched-vs-Recalled (a citation is a provenance claim that must be
TRUE; source-then-cite, never cite-to-clear) and Show the Envelope of the
Unknowable. This skill carries the working procedures and the scanner's
mechanics. If this skill and the resident gates ever seem to disagree, the
gates win -- flag it.


v2.4 (August 17, 2026) carries three changes, all earned the same day.
The annotation grammar now accepts a `.jsonl` or `.json` worksheet
reference as well as `.md` (L-204). The `.md` condition did two jobs:
it required the parenthetical to name a FILE rather than free prose,
which is the anti-gaming half of L-186 and does not move, and it
pinned the only worksheet format that existed in August 2026. The JSON
return format (L-202) landed 2026-08-17, and a returned verdict could
then be built, carried, filled, checked and routed -- and refused by
that one condition when somebody wrote it back into the code. Found by
an integration test, not by a reading. The Resolved Leg section is new
(L-200): a record-only leg saying which returned verdict caused an
edit. And The Visibility Convention is new (L-203), promoting a
one-off ruling about the request builder into the general rule it was
always an instance of.

v2.5 (August 18, 2026) adds Extend a Boundary Before Adding a Path,
the rule an external review proposed on 2026-08-18 and Tony adopted
the same day. It lives here rather than in the resident protocol
because it fires while a provenance feature is being designed, which
is when this skill loads. L-207, the citation prompt, was the first
item checked against it rather than assumed to pass.

The skill's v2.24 entry, moved here word for word on 2026-10-08 when
v2.27 made a fourth entry (L-418):
v2.24 settles L-395 with one new section, A Simple Error a Check Finds
Is Fixed and Reported. Tony's ruling, 2026-10-01: "simple errors such
as the Apophis naming discrepancy should be fixed and reported." It
says what counts as simple, that the fix rides the same patch and is
named, what comes to Tony instead, how a number in a served description
is sourced or removed, and how the rule sits beside The Braid.

A section withdrawn on 2026-09-16, moved here word for word on
2026-10-08 when v2.27 split the skill (L-418). It stood under Report
to the Figures You Have, after The Store Carries the Verified Figure:

### A Derived Row Stores the Figure Its Sources Support -- WITHDRAWN

Ruled by Tony on 2026-09-12 (L-325) and WITHDRAWN by him on 2026-09-16
as counter-productive under The Figure Count Is a Declared Field. The
rule said a derived row stores a literal rounded to its declared count,
so that a test could announce when an input moved. Under Rule 4 a
rounded literal at rest is a rounded intermediate for every row that
chains from it, and under Rule 6 the objection that earned the ruling
-- sixteen digits copied into a gallery config -- is answered at the
export instead. The stub stays so a reader who finds L-325 or the two
literal rows knows what happened to the rule.

The skill's v2.25 entry, moved here word for word on 2026-10-09 when
v2.28 made a fourth entry (L-414):
Earlier: 2.25 | Cut from palomas_orrery @ 94ff6c68 (v2.25),
@ feb5e369 (v2.24),
earlier @ 7a47269c (v2.23), @ 714293a9 (v2.22), @ 95b394f8 (v2.21), @ 0e3d05fd (v2.20), @ de4eadc5 (v2.19), @ ac25d4f4 (v2.18), @ 1f6e55a9 (v2.17), @ a7014abb (v2.16), @ 21065c5d (v2.15), @ dfa779bd (v2.14),
@ ebdc55cc (v2.13), @ bfc0505e (v2.12),
earlier @ 159c5a2c (v2.11), @ 071a0a65 (v2.10), @ a263f73d (v2.9),
@ 7f4a2f9f (v2.8), @ 3faa72a0 (v2.7), @ f603be3 (v2.6),
@ 731066f (v2.5), @ 6b99ace (v2.2), @ 00219d9 (v2.1), @ eb77c83 (v2.0)
| October 1, 2026
v2.25 (L-407, 2026-10-02) changes no rule: the header's description is
put in quotes. Unquoted, the " #" in "# Source: citations" started a
YAML comment, so Settings read only the description's first 200
characters, ending "adding or reviewing", and the words after it --
citations, provenance_exceptions.json, display strings, the GitHub push
gate, user-facing factual text -- never reached the description the
skill is chosen by. Found by the header check skills_index.py gained
the same day.

The skill's v2.26 entry, moved here word for word on 2026-10-13 when
v2.29 made a fourth entry (L-437):
Earlier: 2.26 | 2026-10-05, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 72e3b558. v2.26 (L-418) changes no rule. A contents
list now opens the skill, generated from its headings, and
skills_index.py --check fails if the two disagree. Version history
older than the two entries below moved to
documentation/SKILL_HISTORIES.md. Both because a plain read of a
long file shows its start and end and leaves out its middle, where
the rules are (Tony, 2026-10-05).
The sections are also put in order of what must fire: the critical
rules first, then the quality rules, then those with no tier, then the
two long procedures, Report to the Figures You Have and the
Review-Repair Protocol for Cross-Checked Annotations, and the field
notes last. Every section's text is unchanged.

Earlier: 2.29 | 2026-10-13, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 70202e3b. v2.29 (L-437) gives a module's domain one
home and makes the whole-tree Tier-1 total travel with its split.
Report Domain Classification is rewritten: the scanner reads each
module's docstring Domain: tag through module_atlas.py's reader, the
hand list MODULE_DOMAIN_MAP is gone, and a file with no tag the report
knows is counted as unclassified and named, never defaulted into
orrery. Scanner Mechanics gains a bullet: the whole-tree total prints
as "281: orrery 116, Earth System 149, ..." on the console, in the
audit and in the run history, where tier1_by_domain is the Tier-1
split and domain_counts stays the all-tier count. Tony, 2026-10-12:
"Can we separate this into meaningful groups, like orrery, earth
science and stars in the checker report?"
(Moved down 2026-10-20, when 2.32 made a fourth entry.)

Earlier: 2.28 | 2026-10-09, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ aa46bb10. v2.28 (L-414) settles how the scanner reads
a row, under Scanner Mechanics and The Goal State. A row in
constants_new.py is read through its own comment run, not a window of
30 lines back and 15 ahead: the window missed EARTH_MEAN_RADIUS_KM's own
Source line 16 lines down (2026-10-04), and credited the stratopause
row's Source to the thermopause row when a planted-fault run removed
the thermopause's own (2026-10-09). A declared row with its reason
written down is its own kind, named and never Tier-1. The gate-path
figure is read from the two exports and printed by name, on the
console, in the audit and in the run history. The two measurements are
field notes. Riding this version: The Status Line says what the
scanner now reads, and A Breadcrumb Must Not Cite says where the window
still applies.
(Moved down 2026-10-17, when 2.30 made a fourth entry.)

Earlier: 2.27 | 2026-10-08, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ b0b3df82. v2.27 (L-418) splits the skill, and no rule is
reworded. The relay procedure, the Review-Repair Protocol, is now the
skill provenance-cross-check. Rules 1 to 8 of the figure count moved to
references/figures.md and the field notes to references/field-notes.md,
each opened when its pointer says; the withdrawn derived-row rule moved
to documentation/SKILL_HISTORIES.md. Every moved section is word for
word apart from the edits the build patch lists. The file opens with a
read plan, written by skills_index.py, because one read does not show
it whole: the design session's viewer showed 16,000 characters, from
the start and the end, and this session's reader showed lines 1 to
1,106 and said it had stopped (2026-10-08). Riding this version: the
range rule's examples name rows that exist, and a patch predicts the
scanner's change rather than its total (both L-371); Rule 1 names the
conversion marker and Rule 8 records the widening as built (L-390); and
the examples in The Status Line and Report to the Figures You Have name
rows as they now stand.
(Moved down 2026-10-17, when 2.31 made a fourth entry.)

Earlier: 2.30 | 2026-10-17, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ a73bc24a. v2.30 (L-452 with L-450, Earth's round 1)
adds What a Visitor Reads: the five principles Tony approved one by one
on 2026-10-17 for the words a visitor reads -- a citation names what was
read and where; the store's bookkeeping never goes in a Source line; a
website note says only what was chosen for the drawing; a claim a
visitor reads keeps a citation the visitor can see, and a drawn thing
with no source is settled in the build that finds it; one number in
one place, in plain words. Tony: "my decision based on principles
should be implemented in the skill so that it is uniformly applied."
(Moved down 2026-10-21, when 2.33 made a fourth entry.)

Earlier: 2.31 | 2026-10-17, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 6f4fc9b0. v2.31 (L-411, the Sun's numbers) adds one
paragraph to The Unit Field: a temperature is stored in kelvin, a
source in degrees Celsius is converted exactly and the row says so,
and the words a visitor reads give kelvin. Tony, 2026-10-17: "don't
we standardize on degrees Kelvin? the conversion is routine", and "we
should add this to the skill."
(Moved down 2026-10-22, when 2.34 made a fourth entry.)
Earlier: 2.32 | 2026-10-20, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ fcd191e9. v2.32 (L-410, the Sun's fades) adds to What
a Visitor Reads, principle 1: the open copy's address goes on the
Source line itself, as a web address a visitor can open, because the
Source line is the one a visitor reads; an address on the row's Access
line alone never reaches the i panel. Tony, 2026-10-20: "the citation
should have a live url link", and "we should add this to the skill."

Earlier: 2.33 | 2026-10-21, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 645558e2. v2.33 (L-460 with L-466, and L-411) adds two
rules. To What a Visitor Reads, principle 4: a drawing starts and
stops where a served row says; an end no row sets is held by name,
with its reason, and the gallery run's Drawn ends check holds both
rooms to it. Tony, 2026-10-21: "we should check all the drawings to
be sure they reflect sourced distances", and "after the sun please
double check the earth too and this should be added to the skill."
And to The Access Standard: an agency summary that names no source is
a lead, not a source; read one layer down (Tony's ruling of
2026-10-21, that it is method).

The 2.34 entry, moved here on 2026-11-19 (L-297), when 2.37 made a
fourth resident entry:

Earlier: 2.34 | 2026-10-22, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ b995472a. v2.34 (L-434 with L-454) adds How a range
is drawn, under When the source gives a range: an edge nobody can
place is drawn as a cloud across its range; an edge that moves keeps
its surface sharp and gets the range's two ends as whiskers; the hover
says which. Tony, 2026-10-22: "Edges are better drawn with a cloud
across the range. While a fluctuation is more like graph whiskers so
there the concentric circles would be a graphical device. In both
cases the hover should explain."
The census of `# Verified:` stamps, from Retired: `# Verified:
April 2026 via Gemini fact-check`, moved here word for word on
2026-11-19 (L-297, the skill at its cap):

Census re-measured at `7f4a2f9f` (2026-08-27): 42 remaining --
shell_configs.py 14, earth 13, jupiter 9, comet 6. Unchanged since
`1e60c783`. Disposal is not a separate deletion patch: the status
pass REPLACES each stamp with a real `# Status:` line as it passes
through, which records what the stamp was actually worth instead of
leaving a blank. Zero in the five Batch 1 modules and zero in Mars,
which were cleared as those batches landed. (Two came out of
shell_configs.py with the Mercury and Moon body headers in the geometry
follow-up, from 16.) The rest clear in Batch 2.

Earlier: 2.35 | 2026-10-27, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 8d334e7. v2.35 (L-443) adds to What a Visitor Reads,
principle 5: plain words keep the authority's word. Where JPL or the
IAU has a term for a thing, the visitor reads it, with a plain
explanation where it is not everyday English; it is never replaced by a
paraphrase. Tony, 2026-10-26: "we should always keep the correct JPL
words and explain them when needed."
(Moved down 2026-11-27, when 2.38 made a fourth entry.)

A Computed Position Prints What Its Errors Earn, as it stood at 2.37,
moved here word for word on 2026-11-27 (L-560) when 2.38 wrote Tony's
rule of that day into it:

## A Computed Position Prints What Its Errors Earn [QUALITY]

A position worked out at display time -- a planet's distance from the
Sun, propagated in the browser from served elements to the minute the
room was opened -- is not a store row and has no `# Figures:` line. Its
count comes from its errors, and these bound it:

- **Drift.** How far the worked-out position may have moved from what
  JPL Horizons itself would give: the builder's measured rate, in
  degrees per day, times the days since the elements' date, taken as a
  distance at the body's distance.
- **The source's own accuracy.** How well JPL knows where the body is
  at all. For a planet, the Moon or Pluto, a store row per group,
  served to the page on the object's entry; it is a place, and half a
  unit of it is the error. For a small body, JPL's own 3-sigma for its
  position on that date (Horizons' vector table 2xr), which is the
  error itself and is used whole (v2.36, L-399).
- **The working-out between served points** (v2.37, L-297). A body
  placed by its served positions (a spacecraft, a comet on an open
  path, a Lagrange point) sits on the parabola through the three
  points nearest the minute (`render_spacecraft.position_at`). Its error
  is the curve's, not the chord's (Tony, 2026-11-18): twice the larger
  gap between that parabola and the cubic through one more point, each
  side; never under the real miss in about 3,000 held-out points,
  undoubled under it half the time. On only where that holds
  (`CURVE_KINDS`, the "Curve error" row); orbiters wait for L-538.

**The display prints to the Report test's place (The ceiling, Report)
for the LARGEST of them**, each unit placed by its own error, never
finer than a floor the display states (whole kilometres in the Solar
System room), and never fewer than one figure. Tony's ruling,
2026-10-01: "use whichever is larger". Drift alone measures how well
the page reproduces Horizons, not how well Horizons knows the planet,
and it printed Pluto's distance to ten figures where JPL knows it to
several thousand kilometres. A body with no source-accuracy row yet
prints by its drift and SAYS so in the display, in words the display's
owner approved, and the words appear exactly when no source error is
served, so the two cannot disagree. Since 2026-10-29 the asteroids and
comets are served their own uncertainty (L-399; the website's builder,
`position_uncertainty`, and the orrery's hover from its position
query); the bodies JPL gives none for are the remaining case.

**A sentence saying why a figure is missing says the TRUE reason**
(v2.36, L-399, L-484). Two reasons look alike on the page and are not:
the figure exists and was not fetched (a question that failed, or was
never asked), and the authority states none (JPL answered, and its
uncertainty column reads "n.a."). Each has its own words -- the
orrery's "JPL's uncertainty for this position is not included here"
against "JPL states no accuracy for this position" -- and a display
prints the one that is true, decided from the answer itself, never by
default. Calling JPL's "none" "not included" claims a figure exists
that does not; calling a failed question "none" hides a figure that
does. Bennu, Halley and Ikeya-Seki on 2026-10-29 were the case: the
orrery said "not included" for all three until
`position_accuracy._side` read the answer; the website's sentence, "not
yet included", has the same slant for them and is the next gallery
session's, a documented difference on L-484.

This applies to every computed position a display prints, in the
gallery and the orrery. The Solar System room is the first built
(gallery/solar_system_figures.js, checked by
documentation/smoke_solar_system_figures.js, gallery repo). The
orrery's own position hovers are one ledger class, recorded and not
chased (The Braid).

The stories behind the rules, moved here word for word on 2026-11-27
(L-560) on Tony's word (16:39) to make room for 2.38 under the cap,
each under the heading it stood beneath:

Under The Visibility Convention [CRITICAL]:
(Tony's ruling, 2026-08-17, settling an L-196 question as a convention
rather than a one-off, because the same distinction governs every
future case of the same shape.)

Under The Gate Binds at EXPORT [CRITICAL]:
(Tony's rulings. 2026-08-27, the principle: the gate binds where a
claim reaches a reader, not where it is drawn. 2026-08-28, the
placement: "I think provenance should be settled before it leaves the
orrery to the gallery cache. There is no provenance checker in the
gallery." The second corrects the first without withdrawing it.)

Under The Gate Binds at EXPORT [CRITICAL]:
(Tony's ruling, 2026-08-27. Worked case: the Sun's served features carry
111 numeric values -- 85 declared drawing parameters, 26 measured sites
holding 19 distinct values. Each measured field carries both a `source`
string and an `orrery_constant` pointer, and nine of nine served numbers
checked matched the store constant they name. That is a closed slice.)

Under The Access Standard [CRITICAL]:
(Tony's ruling, 2026-10-21, that this is method. The case, 2026-10-20:
the chromosphere's temperature, where NASA's Sun Fact Sheet,
NASA/Marshall and Montana State gave different figures and none named
a source; the figure came from Carlsson (2007), the model they
summarise.)

Under The Access Standard [CRITICAL]:
(Tony's ruling, 2026-08-27: "If we can't access from an open paper, an
abstract or a google scholar search with context then the citation
fails. No paywalls. I don't have access to a research library.")

Under A Drawing Approximation Does Not Promote [CRITICAL]:
(Tony's ruling, 2026-09-08, on Earth's magnetosphere: "We are not
promoting Mode 5 approximations," and "not promoting approximations or
rounded numbers." Seven drawn numbers in that one renderer had no store
name and every one of them was a candidate. The rebuild on a cited
model is L-305; this rule is what stopped the shortcut. It is a SKILL
rule and not a decision because it resolves the same way next month,
for a different body, in a different file.)

Under The Unit Field:
(Tony's rulings, 2026-09-11 and 2026-09-14, recorded on L-322 and until
this version living only there. In engineering he has always used
units, not literals.)

Under The Read Field:
(Tony's rulings, 2026-09-11 and 2026-09-19, on L-322 ruling (b),
confirmed point by point on 2026-09-19 before this section was written.
The fourteen magnetosphere rows already carry a dated per-row record in
`documentation/L305_gap1_read_record_20260911.md`, a model's read of
Tony's PDFs; their lines name the model.)

Under One Value, One Home [CRITICAL]:
(Tony's ruling, 2026-08-26, stated as general and confirmed with the
boundary above in the same exchange.)

Under Observations Are Sourced Facts, and They Migrate [CRITICAL]:
(Tony's ruling, 2026-08-27. Founding case: MAPS C/2026 A1's
disintegration at 8.33 R_sun is cited to SOHO/CCOR-1 observations at
`solar_visualization_shells.py` line 1226, and the figure itself lives
only in display strings.)

Under No Shadow Constants [CRITICAL]:
Known precedent (FIXED in L-156 1f; kept as history): comet_visualization_shells.py lines 492-493 once hardcoded SUN_RADIUS_KM and KM_PER_AU despite KM_PER_AU already being imported, with line 602 deriving SUN_RADIUS_AU from the two local copies. Those lines now carry the fix comment recording the removal -- a reader sent to find shadow constants there will find the repair, not the defect. Same failure class as the close_approach_data.py stale-copy bug that originally motivated test_constants_provenance.py.

Under A Breadcrumb Must Not Cite [CRITICAL]:
(Tony's ruling, 2026-08-26. Founding case L-253: `EARTH_D660_DEPTH_KM`
carried a real, correctly transcribed reference to Ishii et al. 2019 --
true of the 660 km depth, and not the source of either figure in the
note beneath it. That paper is about the discontinuity's sharpness.)

Under Uncited Goes to the Ledger, Not the Bin [QUALITY]:
(Tony's ruling, 2026-08-27: "not eliminated -- documented for citation,
just not today." Worked case: `solar_visualization_shells.py` carries 26
Source blocks, 22 of which already name their store constant, while six
display-string findings 250 lines below them read as uncited. Tree-wide
the display-string class is 284 Tier-1 findings holding 553 claims,
which is why it is recorded by class and worked in slices.)

Under An Accuracy Stated in Words Is Stored as the Place It Reports To:
The tempting reading is the place the words NAME -- thousands for
"several thousand". It claims +/- 500 km where every value the words
allow is nearer +/- 5,000, a factor of ten finer than the source. That
was the session plan of 2026-10-01; this rule replaced it the same
day, and Tony confirmed it.

Under An Accuracy Stated in Words Is Stored as the Place It Reports To:
(Tony's ruling of the larger error, 2026-10-01; this method confirmed
by him "as recommended" the same day, L-398. Built by orrery patch
patch_L398_1_accuracy_rows_and_skills_20261001.py.)

Under Report to the Figures You Have [QUALITY]:
(Tony's ruling, 2026-08-26, after exactly that appeared in a table.)

The 2.36 entry, moved here on 2026-11-28 (L-560), when 2.39 made a
fourth resident entry:

Earlier: 2.36 | 2026-10-29, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 571b9bf4 and gallery @ b55109f2. v2.36 (L-399, L-484)
corrects A Computed Position Prints What Its Errors Earn, which still
said the asteroids wait for L-399: since 2026-10-29 each small body is
served JPL's own 3-sigma, used whole. And it adds that a sentence
saying why a figure is missing says the true reason -- not fetched, or
stated by the authority as none -- never one for the other. Read from
the code at 571b9bf4 and b55109f2 before it was written.

Under Measured Is the Goal, Declared Is the Fallback [CRITICAL],
moved here word for word on 2026-11-28 (L-560, the skill at its cap):
The worked precedent is in the file. `CHROMOSPHERE_PHYSICAL_RADII` drew
at 1.1 solar radii as a visibility stylization for years; on 2026-08-16
it was promoted to the physical 1.002875 and the stylization retired.
That is the move, and it is the default direction of travel.

Under The Access Standard [CRITICAL], moved here word for word on
2026-11-28 (L-560):
(L-321, 2026-09-13. A checker returned two correct extents and named
Usanova 2014 and Ganushkina 2011. The PDFs at those URLs are Meredith
et al. 2014 and Li, Tu et al. 2024, each citing the named paper in its
introduction. Two of three load-bearing rows; the third had opened a
paper that cites the one it was asked to check.)

Under Extend a Boundary Before Adding a Path [QUALITY], moved here word
for word on 2026-11-28 (L-560):
(Proposed by an external review, 2026-08-18, and adopted by Tony the
same day. Marked QUALITY rather than CRITICAL because no failure has
yet shown it load-bearing -- it was adopted from a prediction, and the
tiers move on evidence.)

A Computed Position Prints What Its Errors Earn, as it stood at 2.38,
moved here word for word on 2026-11-28 (L-560) when 2.39 wrote Tony's
rulings of 2026-11-27 evening and 2026-11-28 into it. Its "As built,
until the rule's build" part describes what both repositories print
until the rule's build:

## A Computed Position Prints What Its Errors Earn [QUALITY]

A position worked out at display time -- a planet's distance from the
Sun, propagated in the browser from served elements to the minute the
room was opened -- is not a store row and has no `# Figures:` line.
What its box may print is THE RULE below (v2.38, L-560, a digit is
earned). NOT BUILT YET: until the rule's build, at the one place each
repository formats a distance (`position_accuracy.py`; `distanceLine`
in `gallery/solar_system_figures.js`), both print as under As built,
and new text written before that build matches what is printed today,
so a box reads one way; the build changes every box at once (Tony,
2026-11-27, 16:28: "I agree"). The order: Where We Are's road.

**The rule**, Tony's five statements (2026-11-27, 10:26: "Approved."):
1. "At most four significant figures, in both units alike. This is an
   editorial choice for the reader, said once on the page as such, and
   not a claim about accuracy."
2. "Fewer when the evidence is coarser. Where a sourced uncertainty is
   larger than the fourth figure, the distance is rounded to the place
   that uncertainty supports, at three sigma where the source gives a
   sigma."
3. "The evidence must fit the distance printed: this body, from this
   centre, on this date. A moon's uncertainty around its planet does
   not by itself support its distance from the Sun."
4. "No source, no number. The marker and path stay, with the
   position's source named, and the box says no distance is printed
   because no source states how well it is known. No figure ever
   stands beside a disclaimer."
5. "Say what each thing is. The box names the position's source and
   what the rounding rests on. A rounding place we chose is never
   called JPL's uncertainty."
The ceiling limits what is shown; it is not a rung and never stands in
for a missing uncertainty. The evidence comes from a ladder: JPL's own
figure for the body; else its class's standard source; else the
literature; never a convention. A box names two sources, the
position's and the uncertainty's. Four significant figures are not
four decimals, so nothing prints as zero.

**The display style**, six statements (put to Tony 2026-11-27, 14:08;
approved 14:23):
(a) Both units are worked from the one underlying distance and each is
    rounded once; neither is converted from the other's rounded
    figure; both carry the same number of figures, the number the more
    demanding of the two supports.
(b) The astronomical unit is written "au", as a plain decimal, and is
    explained once on the page.
(c) Kilometres are written with the word million or billion from one
    million up, and as a whole number with commas below that;
    "billion" is explained once as a thousand million.
(d) Both units always; au leads for a distance from the Sun,
    kilometres lead for a moon or a craft measured from the body it is
    near.
(e) No miles in the box and no scientific notation.
(f) One standing sentence on the page says distances are from centre
    to centre and rounded to at most four significant figures for the
    reader, fewer where the evidence supports fewer.
Checked at their own pages: the IAU's 2012 Resolution B2 (the symbol
"au"; 149 597 870 700 m exactly); the NASA Glenn Content Guide,
"Numbers and percentages" (a numeral and a word). No planetarium's
standard was found.

**The evidence for spacecraft as a class** (Tony, 14:34: "Yes,
settled."): what deep-space tracking achieves, from Thornton and
Border, "Radiometric Tracking Techniques for Deep-Space Navigation",
JPL Publication 00-11 (2000), within three limits. It is never called
JPL's uncertainty for a craft. It covers the part of a path fitted to
tracking data, not a prediction. It does not reach a craft measured
from a body it is near, which needs evidence of its own (as L-538, the
orbiters' printed error). And it is TYPICAL PERFORMANCE, NOT A BOUND:
the monograph states no worst case, only an illustrated failure (p.
35: 5 m of range read as about 1000 km sideways at 10^8 km, about ten
times finer than a fourth figure), so a box suggests no more. Before a
spacecraft row is typed, the reading on L-560's Gap is done.

**OPEN, not ruled; write neither as settled** (the design talk):
- Whether the ceiling also caps speeds and an orbit's q, Q and a
  lines, which `position_accuracy.py` formats beside distances. A
  store value keeps its own `# Figures:` line either way.
- The box's words, with the sentence calling four figures editorial.
- Found writing v2.38, not ruled: whether the page's own errors below
  (drift, the curve) lower the count, as statement 2 does for a
  sourced uncertainty.

**As built, until the rule's build.** Three errors bound the count:

- **Drift.** How far the worked-out position may have moved from what
  JPL Horizons itself would give: the builder's measured rate, in
  degrees per day, times the days since the elements' date, taken as a
  distance at the body's distance.
- **The source's own accuracy.** How well JPL knows where the body is
  at all. For a planet, the Moon or Pluto, a store row per group,
  served to the page on the object's entry; it is a place, and half a
  unit of it is the error. For a small body, JPL's own 3-sigma for its
  position on that date (Horizons' vector table 2xr), which is the
  error itself and is used whole (v2.36, L-399).
- **The working-out between served points** (v2.37, L-297). A body
  placed by its served positions (a spacecraft, a comet on an open
  path, a Lagrange point) sits on the parabola through the three
  points nearest the minute (`render_spacecraft.position_at`). Its error
  is the curve's, not the chord's (Tony, 2026-11-18): twice the larger
  gap between that parabola and the cubic through one more point, each
  side; never under the real miss in about 3,000 held-out points,
  undoubled under it half the time. On only where that holds
  (`CURVE_KINDS`, the "Curve error" row); orbiters wait for L-538.

The display prints to the Report test's place (The ceiling, Report)
for the LARGEST of them, each unit placed by its own error, never finer
than a floor the display states (whole kilometres in the Solar System
room), and never fewer than one figure (Tony, 2026-10-01: "use
whichever is larger"). A body with no source-accuracy row yet prints
by its drift and says so, in words the display's owner approved; at
the build statement 4 replaces this. Since 2026-10-29 the asteroids
and comets are served their own uncertainty (L-399; the website's
builder, `position_uncertainty`, and the orrery's hover from its
position query).

**A sentence saying why a figure is missing says the TRUE reason**
(v2.36, L-399, L-484), and under statement 4 it is the box's reason
for no number. Two reasons look alike on the page and are not: the
figure exists and was not fetched (a question that failed, or was
never asked), and the authority states none (JPL answered, and its
uncertainty column reads "n.a."). Each has its own words -- the
orrery's "JPL's uncertainty for this position is not included here"
against "JPL states no accuracy for this position" -- and a display
prints the one that is true, decided from the answer itself, never by
default. Calling JPL's "none" "not included" claims a figure exists
that does not; calling a failed question "none" hides a figure that
does. (The case, Bennu, Halley and Ikeya-Seki: SKILL_HISTORIES.md.)

This applies to every computed position a display prints, in the
gallery and the orrery. The Solar System room is the first built
(gallery/solar_system_figures.js, checked by
documentation/smoke_solar_system_figures.js, gallery repo). The
orrery's own position hovers are one ledger class, recorded and not
chased (The Braid).


Moved here word for word on 2026-11-29 (L-560, the rule's build, Part A)
when 2.40 wrote the build's rulings into A Computed Position Prints What
Its Errors Earn and brought the skill back to its cap of 1,512 lines:

From A Computed Position Prints What Its Errors Earn, as it stood at 2.39,
its "not built yet" sentence:

NOT BUILT YET: until the
rule's build both repositories print as under As built, and new text
matches what is printed today; the build changes every box at once
(Tony, 2026-11-27, 16:28: "I agree").

its "As built" paragraph, which the website follows until Part B:

**As built, until the rule's build**: the LARGEST of drift, the
source's accuracy and the curve between served points sets the count,
each unit by the Report test, never finer than whole kilometres (Tony,
2026-10-01: "use whichever is larger"); a body with no source row
prints by its drift and says so. Whole in SKILL_HISTORIES.md (2.38).

its "What it reaches" paragraph, which ruling 3 (the speed) and ruling 7
(the orbit line) changed:

WHAT IT REACHES (Tony, 20:09): every distance worked out, in any unit
(au, kilometres, light-time, the distance to the surface, q and Q on
an orbit's markers); a speed takes its distance's count, from the same
centre, and nothing where the distance has none; an element repeated
from JPL stays as JPL gave it ("We should not change JPL orbital
elements."). The website's orbit line was left at three figures by
the session, Nov 27, not ruled. The count moves from body to body and
through the day (accepted with 13:07).

and its OPEN list, which rulings 2, 4 and 5 settled in part:

**OPEN; write none as settled**: the panel's words for each kind of
body, and its second source line; the spacecraft's panel line; the
orrery's hover, which has no panel; the floor's other cases (a close
encounter at a mission's end, possible; Apollo 11, waiting on a path
record; OSIRIS-REx and Hayabusa2 named by a session, not confirmed);
the 13 path bodies' first rung. FOUND WRITING 2.39, not ruled: a
speed's count past four (L-561 still says four at most); a fallback
body losing figures to drift (sentence 8, 6 or both); a predicted
craft's box (the prediction sentence, sentence 8, whose "Worked out
from JPL's orbit" is untrue of a path, or both).

From the 2.38 and 2.37 entries of the version header:

Earlier: 2.38 | 2026-11-27, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 714f1699 and gallery @ 78deb5d5. v2.38 (L-560, a
digit is earned) writes into A Computed Position Prints What Its
Errors Earn Tony's rule of 2026-11-27, its display style and the
evidence for spacecraft, in force from the rule's build; its two open
points as open; the old rule as built until then. The 2.35 entry moved.
Earlier: 2.37 | 2026-11-19, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ a70d98c5 and gallery @ 56bc3fab. v2.37 (L-297) adds a
third error to A Computed Position Prints What Its Errors Earn: the
working-out between served points, for the curve the page draws (Tony,
2026-11-18). The 2.34 entry and a census of 2026-08-27 moved out.

From statement 1's note on the comets:

Tony, 2026-11-28, 18:55, of the comets: "we do have evidence for 4
figures. It is not arbitrary."; their checks are rough agreement,
not sources, and may be generous for Ikeya-Seki.

From Finding a body's evidence, its worked cases:

WORKED CASES, each on L-560: the DE430 rows (below); Phobos, Deimos;
Titan (step 4); Pluto, Charon and the Lagrange points (step 1a); Bennu
(an independent agency's orbit carried forward by us, dated; ESA and
JPL 11.0 km apart on Nov 28, the place stands); the Galilean moons
(class evidence, below).

From the class evidence for spacecraft, its last sentence:

The monograph is silent on predictions; next source, the trajectory
file's comments (NAIF).

From The Goal State, its case:

(Tony's ruling 2026-08-11, on
Fable audit finding F1: this skill and the protocol's manifest row
carried the global gate for a week after the ratification narrowed
it, while Tony pushed five times in one evening against it. A gate
that is routinely and correctly ignored is worse than a wrong
number -- it teaches the reader to ignore gates.)

Also moved word for word on 2026-11-29 (L-560), to bring the skill to its
cap:

From What a Visitor Reads, principle 4, A Drawing Starts and Stops Where a Served Row Says, its cases:

The
cases, found on 2026-10-21 when Tony asked for every drawing to be
checked: the corona drawn from the Sun's surface, where the paper its
dots follow puts the base 3,000 km up (Mann et al. 2023), and the
Hills cloud's dots reaching 257 AU against its 2,000 AU inner edge;
both moved to their rows the same night.

From The Unit Field, the kelvin ruling:

(Tony, 2026-10-17, L-411: "don't we standardize on
degrees Kelvin? the conversion is routine", and "we should add this
to the skill." The Sun's words were converted that evening; Earth's
still say Celsius, on L-455.)

From Geometry Constants Are First-Class Claims, its case:

Batch 1 moved Mercury's outer
core text from 2,074 km to Hauck's 2,020 km and left `radius_fraction` at
0.85 -- so the shell kept drawing 2,074 km while the hover asserted 2,020.
Six shells across four bodies were in that state, and every offline test
passed the whole time.

From Retired: `# Verified: April 2026 via Gemini fact-check`, its case:

A `# Verified: April 2026` line sat over Eris's Hill sphere
while it read 9.4 Mkm against a correct ~14.3 Mkm -- a 34% error under a
verification stamp.

Moved here word for word on 2026-11-29, afternoon (L-560) when 2.41 wrote
Tony's three rulings before Part A's push into A Computed Position Prints
What Its Errors Earn:

The 2.39 entry:

2.39 | 2026-11-28, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ be1f9fca and gallery @ fe29932f. v2.39 (L-560) brings
A Computed Position Prints What Its Errors Earn to Tony's rulings of
2026-11-27 evening and 2026-11-28: four figures the fallback, not a
ceiling; finding a body's evidence; the class evidence; millions of
kilometres; the box's shape. Its 2.38 text, the 2.36 entry and three
background notes moved to SKILL_HISTORIES.md.

From A Computed Position Prints What Its Errors Earn, as it stood at 2.40,
its statement 4:

4. (Restated, not Tony's words.) No number only where JPL holds an
   uncertainty the page could not get (a failed question, an answer
   that did not match; it may be coarse). Every other body without a
   source is on the fallback ("B until we have A", 2026-11-27, 21:02).
   That 13:07 makes this standing is v2.39's reading; whether "No
   source, no number" stays the end state (the note of 21:30) is OPEN.

and its paragraph of the build's rulings:

**The build's rulings** (L-560's notes of 2026-11-28, 23:20, and
2026-11-29, 08:55; the brief's section 2, shortened, Tony's words
quoted): (1) the orrery's four other printers and the website's
encounters wait, on L-562 and L-563; (2) every craft in a room: "Taken
from JPL's path and shown to four figures. JPL states no uncertainty
for this distance."; (3) a speed prints four figures unless JPL states
an error for the speed itself, never finer than 1 m/s, nothing where
its distance prints nothing (Reading 1 retires); (4) one sentence, for
what set the rounding that minute: 8 on the fallback, 6 once drift
takes figures, never both; on a path 2's, and 4 if the working-out
costs figures; (5) the orrery's hover, which has no panel: one
distance sentence, the box's, else the panel's line (7 or 11 as "This
distance"; Mercury "is finer"; Pluto and Charon, the masses'
uncertainty, never "JPL's published accuracy"), and one for the speed;
(6) the Lagrange points keep their rounding and "JPL states no
accuracy for this position." (08:43); (7) the orbit line (q, Q) keeps
three figures, or fewer where the position error is coarser, au first:
the position's error does not fit an orbit's far ends (08:50). For the
orrery (Tony, 2026-11-29: "Approve as recommended"): sentence 8 only
where a check is on record (`CHECKED_NAMES`), sentence 5 elsewhere;
"Not taken from JPL; shown to four figures. No source states how
finely this position is known." for a position not from JPL; no
distance, sentence 9, where JPL holds a figure never asked for (an
animation's small bodies, a marker built with no record).

Moved here word for word on 2026-11-30, evening (L-558, Jupiter's eight
moons) when 2.42 brought Class evidence, under A Computed Position Prints
What Its Errors Earn, to the four rows of other researchers' figures
for Jupiter's moons (Tony, 2026-11-30, 15:31 and 18:35):

The 2.40 entry:

2.40 | 2026-11-29, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 32808d1d and gallery @ fe29932f. v2.40 (L-560, the
rule's build, Part A) writes in the build's seven rulings and Tony's of
2026-11-29, and marks the rule built in the orrery; the text it replaces,
two entries and five notes moved to SKILL_HISTORIES.md.

From Class evidence, its paragraph on the Galilean moons, superseded by
Fayolle's thesis (2025) for Io, Europa, Ganymede and Callisto (Tony,
2026-11-30, 14:01); its heading then read "stored as evidence, not as
a row":

- THE FOUR GALILEAN MOONS: Fayolle et al. (2024), "accurate to the
  10-15 km level", 10 km; it names no moon, ephemeris, sigma or
  direction; its "see Table 4" is the authors' simulated a priori, not
  a measurement; no published accuracy of JUP365 exists. Never called
  JPL's accuracy for Io (Tony, 2026-11-27, 23:18).


Earlier: 2.41 | 2026-11-29, afternoon, with Anthropic's Claude Opus
5.5, at palomas_orrery @ 32808d1d and gallery @ fe29932f. v2.41 (L-560)
writes in Tony's three rulings before Part A's push: a slow body's
speed, no "not shown" in the orrery, a Keplerian orbit's ends at three
figures. The 2.39 entry and the text replaced moved to SKILL_HISTORIES.md.
(Moved down 2026-12-01, when 2.43 made a third entry and replaced the
paragraph below, L-558; the skill at its cap of 1,512 lines.)

Replaced in 2.43 (2026-12-01), from Class evidence, as it stood:
- JUPITER'S MOONS (L-558; Tony, 2026-11-30, 15:31, 18:35): four rows
  marked "# Evidence: class", served as "evidence" (schema 8). Io and
  Ganymede; Europa, one place coarser (step 4); Callisto: Fayolle's
  thesis (2025), jup380 against NOE-5-2023. The inner four: Denk et al.
  (2026), at three sigma. Neither is jup365_merged; limits on the rows.

Moved 2026-12-01 (2.43, L-558), from Examples Go Stale Like Values, the
case as it stood:
This skill taught the chromosphere drawn at 1.1 solar radii as its model
of a declared visualization boundary, for eleven days after the code
promoted that exact value to the physical figure. A skill loads every
session and is normative, so a stale example there is worse than a stale
line in a plan document: it teaches the retired state as the pattern. A
session read it and reported the retired value to Tony as current.

Earlier: 2.42 | 2026-11-30, evening, with Anthropic's Claude Opus
5.5, at palomas_orrery @ 2ff71b86 and gallery @ 52311532. v2.42 (L-558)
brings Class evidence to Jupiter's eight moons: four rows marked as
other researchers' figures (Tony, 2026-11-30). Fayolle et al. (2024)'s
paragraph and the 2.40 entry moved to SKILL_HISTORIES.md.
(Moved down 2026-12-10, when 2.44 was written, L-554; the skill at its
cap of 1,512 lines.)

Earlier: 2.43 | 2026-12-01, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 664d2cb9 and gallery @ 0c707645. v2.43 (L-558, L-564):
Finding a body's evidence, step 7, the solution served; Jupiter's class
rows gone, Morgado the check. 2.41 and the old paragraph moved out.
(Moved down 2026-12-14, when 2.45 was written, L-558; the skill at its
cap of 1,512 lines.)

Moved 2026-12-14 (2.45, L-558), from the version lines, the list of the
days entries moved, as it stood:
Older entries are in documentation/SKILL_HISTORIES.md, moved there on
2026-10-05 and 2026-10-08 (L-418), 2026-10-09 (L-414), 2026-10-13 (L-437),
2026-10-17 (L-452 and L-411), 2026-10-20 (L-410), 2026-10-21 (L-460),
2026-10-22 (L-434), 2026-10-27 (L-443), 2026-10-29 (L-399), 2026-11-19
(L-297), 2026-11-27 to 29 (L-560), 2026-11-30 and 12-01 (L-558); stories too.

Replaced in 2.45 (2026-12-14), from The Access Standard, as it stood
(Tony's rule of 2026-10-21, kept in 2.45 as level 3 of "Which source,
in order of priority"):
**An agency summary that names no source is a lead, not a source.**
A page from an agency or a university that states a figure and names
no work it comes from -- a fact sheet, an outreach page, a course
page -- is not cited for that figure where a scientific work behind
it exists. Read one layer down: find the paper, model or data set the
figure comes from, open it, and cite that, under the rules above. An
agency page that names its source stays a good copy to open, and
where the agency itself made the measurement its page is the source.
When summary pages disagree and none names a source, that is the
signal to go down a layer, not to pick one. Where no work behind the
figure can be found or opened, the figure is removed and the gap
noted (Fetched vs Recalled). (Tony, 2026-10-21; a case: SKILL_HISTORIES.md.)

Moved or replaced 2026-12-21 (2.46; L-558, L-596), each passage as it
stood, the skill at its cap of 1,512 lines:

From the version lines:
Skill version: 2.45 | 2026-12-14, with Anthropic's Claude Fable 5.2, at
palomas_orrery @ 66b82d1f and gallery @ d51e480e. v2.45 (L-558): which
source, in order of priority, four levels; the rule of Oct 21 kept for
figures (Tony, 2026-12-14). 2.43 and the list of moving days moved out.
Earlier: 2.44 | 2026-12-10, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 8f83d82a and gallery @ dcda17c5. v2.44 (L-554,
BepiColombo's refit): the objects mirror, which will not delete a
person's words, removes a spacecraft's two notes the orrery took off,
and names them (Tony, 2026-12-10). The 2.42 entry moved out (cap).

From What a Visitor Reads (the case):
Applied FORWARD: to every row and string a build touches, and to the
slice being worked. An instance found outside it is recorded by class,
one ledger row (The Braid). The case that produced the five: 35 website
notes and about twenty citation lines on Earth's and the Sun's served
rows, sorted by them in Earth's round 1, with one served citation that
read "This row is the low end. This row is the high end."

From What a Visitor Reads, principle 5:
found outside the slice is recorded by class (The Braid). (Tony,
   2026-10-26: "we should always keep the correct JPL words and explain
   them when needed," recorded by Claude Fable 5.1 in
   `documentation/COORD_jpl_words_ruling_20261026.md`; and, on the
   comets' words the same day, "I don't want to drop JPL's words,
   Ellipse, Predicted, hyperbolic, perihelion, aphelion, etc."
   interactive-exhibit carries the same rule for the website's words,
   under Hover text is written for the visitor.)

## interactive-exhibit

Earlier: 1.15 | 2026-10-14, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 5cd63cce and gallery @ 4b2b660a. v1.15 (L-431 build
3) records what a room prints for a body's orbital period and where it
comes from: the orrery's period, copied by the mirror, printed at its
served figure count in one of three forms, read from the config so it
reaches a visitor on the push; and the orbit drawn around a period's
centre, which is served in the cache and needs the builder.
Earlier: 1.8 | 2026-10-01, with Anthropic's Claude Opus 5.5, from
orrery @ feb5e369 and gallery @ 43993b49. v1.8 (L-395) records that a
body's name, Horizons id, description and NASA link on the website are
copies written by tools/mirror_objects.py from the orrery's object
list, and what the Solar System room's info panel shows.
Earlier: 1.7 | 2026-10-01, with Anthropic's Claude Opus 5.5, from
orrery @ 7a47269c and gallery @ c48f9a92. v1.7 (L-398, L-363, L-392)
records what the Solar System room serves and how it prints a
distance. A room that is not one body keeps its settings in the
config's top-level "rooms" section, with the words a visitor sees for
each drawer row. A computed distance prints by the larger of the drift
and JPL's own accuracy, served on the object as "position_accuracy";
a body with none says so in Tony's sentence. And the figures logic is
the second file moved out of interactive.html under L-338.
Earlier: 1.6 | 2026-09-28, with Anthropic's Claude Opus 5.5, from
orrery @ 2a7d26b9 and gallery @ 52da593c. v1.6 (L-345) adds three rules
under Provenance is part of the build, each what the L-345 gallery patch
built and Tony approved: where cutting a served AU to three figures
would round a tie, the served digits print in full and the hover check
names the case; the mirror writes a slot measured in another unit from
its row's "in"; and a shell may serve a radius_note, a sentence under
its radius line.
Earlier: 1.5 | 2026-09-28, from orrery @ 714293a9 and gallery @
2df02f3b. v1.5 (L-345) adds one rule under Provenance is part of the
build: a hover prints a number in a unit from the served "in" and never
converts a served number itself.
Earlier: 1.4 | Cut from gallery @ d9d7a48f (interactive.html,
gallery/arrival.js, gallery/feature_renderers.js, gallery/nav_cluster.js,
tools/store_writer.py, tools/exhibit_store_editor.py,
gallery_maintenance_run.py, documentation/smoke_arrival.js) and orrery @
e1a79f67 (LEDGER_CONSOLIDATED.md L-334, L-336, L-338, L-339) |
2026-09-19, with Anthropic's Claude Opus 5
v1.4 (L-334) carries what a room OPENS on and who may write the file it
is read from. Five rules: the arrival block is served, not coded; every
trace belonging to a served shell carries that shell's key, and one that
loses it is DRAWN rather than hidden; only two tools write
data/objects_config.json, and each has an allow list rather than a
refusal list; one check must read the file the browser actually fetches;
and logic that needs no browser lives in its own file, which is Tony's
ruling of 2026-09-18. Built through three pushes on 2026-09-18/19,
Mode 5 on Tony's phone between each.
v1.3 (L-332) carries the phone chrome as six rounds on Tony's phone left
it on 2026-09-15/16 (L-316 rounds 3 and 4, L-318 rounds 3 to 6). The
arrow cross's corner is set by one CSS rule and the method that moves it
says nothing about the corner; a drawer row has a finger-sized selection
target and GO on an unticked shell ticks it, amending L-267's G2 in that
one case; a line break inside a sentence is soft and the phone rejoins
it; on a portrait phone the text box has no arrow and sits mid-view; and
a phone tap reaches a shell's marker rather than its dots, through a
second Plotly rule read from v2.35.2. Step 4 gains the hover budget
suite. One new rule: hover text is written for the visitor -- Tony's
standing rule of 2026-09-16, the Register Rule pointed at what a visitor
reads (L-331). Version 1.2 described the chrome as rounds 1 and 2 left
it, which was five rounds stale when this was cut.
Earlier: v1.2 (L-316, L-318) records what the chrome gained after Tony's phone:
the nav cluster's four arrow buttons and their portrait placement, the
drawer label, and two Plotly rules the build found by reading v2.35.2's
source rather than recalling it -- a scene relayout carries the live
camera, and a hover box keeps its pointer only when it fits to one side.
Earlier: v1.1 (L-291) corrects what Earth step 3 made untrue and adds what its
close taught about carding. The page picks a room from an `EXHIBITS`
table now, not an `EXHIBIT === "<key>"` branch, and four places still
said branch: the anatomy's switch and class rows, step 3, and step
7's picker. Step 3 gains the driver rule the build found by running
the resolver; step 7 gains the check for an existing card and the
order Studio forces; the rename paragraph points at L-309, which
deferred it; one field note.
Earlier: v1.0 cut from gallery @ fc8d9fb3 (interactive.html,
feature_renderers.js, data/objects_config.json, gallery_maintenance_run.py,
tools/gallery_studio.py) and orrery @ a57e86b8 (LEDGER_CONSOLIDATED.md
L-260, L-267, L-278, L-282, L-288, L-289) | 2026-09-06
Written with Anthropic's Claude Fable 5.1 before the Earth exhibit, on
Tony's question "do we have a skill that defines how we build
interactives?" The answer was no; the Sun's pattern lived only as code
and as ledger history. Everything below was read from those files at
the pinned SHAs, not recalled.
Earlier: 1.9 | 2026-10-02, with Anthropic's Claude Opus 5.5, from
orrery @ b3cfc780 and gallery @ cfc53490, with gallery patches
patch_L404_1_rooms_in_store_editor_20261001.py and
patch_L363_9_room_step3b_drawer_20261002.py. v1.9 (L-405) writes down
what two builds of one session taught, sorted on Tony's review of
2026-10-02 into method rather than judgement. The sentence saying every
reader of data/objects_config.json ignores "rooms" was wrong and is
corrected. The store writer may change a rooms-section room's `drawn`
and `highlight`, and the editor lists rooms from both places a room can
live (L-404). The Solar System room's drawer is recorded as shared
chrome with four additions, with Tony's framing ruling -- where a body
is now, plus 20% (L-363 step 3b). And step 4 gains the headless recipe:
a room's real driver in CPython, the real page in jsdom with a stand-in
Plotly, and the other rooms compared before and after (tools/headless/).
Earlier: 1.10 | 2026-10-02, with Anthropic's Claude Opus 5.5, from
orrery @ 5e42b00b and gallery @ 0ffa4518. v1.10 (L-406) writes down
Tony's rule for a feature's info link, which lived only on L-265: a
NASA page where one is specific to the feature, otherwise English
Wikipedia, with the corona the one named exception. Asked on
2026-10-02, while the galactic tide was being redrawn, whether the
skills covered how a feature's hover, info panel and drawing are
written; the hover and the drawing were covered and the link was not.
The same day Settings refused the first copy ("malformed YAML
frontmatter"): the new fires_when words sat on a line of their own.
They are back on the one line, and the version stays 1.10, which never
loaded anywhere (L-406, L-407).
Earlier: 1.11 | 2026-10-05, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 72e3b558. v1.11 (L-418) changes no rule. A contents
list now opens the skill, generated from its headings, and
skills_index.py --check fails if the two disagree. Version history
older than the two entries below moved to
documentation/SKILL_HISTORIES.md. Both because a plain read of a
long file shows its start and end and leaves out its middle, where
the rules are (Tony, 2026-10-05).
Earlier: 1.12 | 2026-10-06, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 51436054 and gallery @ ed48d078. v1.12 (L-421, L-349)
draws the line the provenance rule left open: a fact about one feature
is served with that feature's words, never typed in a renderer, and
code may type only sentences about the picture. Found when Claude told
Tony this skill already required the inner belt's "protons" to be
served; it required served NUMBERS, and let page text carry its source
in the page, which Claude read as allowing a typed fact. Tony: "I
thought the only source of truth is the constants py and the objects
list ... not from the code." A search the same day found 17 such facts
in the two rooms (documentation/MANIFEST_L421_typed_facts_20261006.md).
(Moved down 2026-10-14, when 1.15 made a fourth entry.)
Earlier: 1.13 | 2026-10-10, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 04d17331 and gallery @ 2aab10fd. v1.13 (L-429)
corrects the Solar System room's drawer as built: a body with a room
shows its "Enter the <name> room" button on its own row, before GO,
always, on every screen; a body with none still opens to "No room or
cards yet". Tony, 2026-10-10: "so the visitor does not need to tap the
row to see the button then tap again to enter the room." The skill
also gets its read plan, at its next version as Tony ruled on
2026-10-08 (L-418).
(Moved down 2026-10-16, when 1.16 made a fourth entry.)

Earlier: 1.14 | 2026-10-10, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ a6678b0f and gallery @ cb9038cc. v1.14 (L-429) records
Tony's rulings of the same day, after 1.13 was installed: every room's
row puts GO TO in its true middle, the Solar System room's room button
to its right, and a long name wraps rather than being cut. A second
version in one session, against One Session, One Bump, because the
ruling came after 1.13 was in use.
(Moved down 2026-10-17, when 1.17 made a fourth entry.)

Earlier: 1.16 | 2026-10-16, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 6b975155 and gallery @ 2090a8b7. v1.16 (L-421 parts 2
and 3; Tony's option A, 2026-10-16) records that a number's citation is
served like the number: the orrery's export carries each row's source,
the mirror writes it beside the number, the Config mirror check compares
it word for word, and the website's own words about a citation live in
`source_note`, which the i panel prints after it. And that the typed-
fact rule is now a gating check, Typed facts, which builds the Sun and
Earth rooms with every served word masked and fails on a sentence that
survives and is not on its allowed list.
(Moved down 2026-10-21, when 1.19 made a fourth entry.)

Earlier: 1.17 | 2026-10-17, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ a73bc24a and gallery @ f49b3e69. v1.17 (L-452 and
L-450, L-330; Earth's round 1) narrows `source_note` to a drawing choice
beside a citation: wording that bears on a citation lives in the store,
on the row, and a claim a visitor reads keeps a citation the visitor can
see (Tony, 2026-10-16 and 2026-10-17). And it records Earth's radiation
belts as the second stored drawing: dots scattered at random along
dipole field lines, placed by the orrery and drawn by the website as
given (Tony, 2026-10-17: "Yes, random").
(Moved down 2026-10-22, when 1.20 made a fourth entry.)

Earlier: 1.18 | 2026-10-20, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ e8e714da and gallery @ ca5339fd. v1.18 (L-456) records
that the i panel lists a feature's sources one to a line, each after its
label, every web address a link a visitor can tap: the renderers serve
gathered citations as a list, `source_items`, beside the joined
`source` line, and gallery/source_list.js decides what the list holds
and where an address ends (Tony from his phone, 2026-10-20: "need
hyperlinks" and "need some kind of itemization for readability").
(Moved down 2026-10-22, when 1.21 made a fourth entry.)

Earlier: 1.19 | 2026-10-21, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 645558e2 and gallery @ 90cefa57. v1.19 (L-460) records
that a room's drawer lists its shells where each begins: the nearest
part of each feature as it is drawn from its served rows, read by
gallery/drawer_order.js when the page opens, so a new shell takes its
place by itself; the Solar System room's drawer is not ordered this
way. Tony, 2026-10-20: "basically when we reach that shell's
distance, that is its place in the order"; and 2026-10-21: "this is
not a visual judgement." The order is only as right as the drawing,
so it rests on the gallery run's Drawn ends check.
(Moved down 2026-10-24, when 1.22 made a fourth entry.)

Earlier: 1.20 | 2026-10-22, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ b995472a and gallery @ d7195704. v1.20 (L-434, L-465,
L-468, L-460) records four things from one day's build. The galactic
tide and the outer Oort cloud are stored drawings now, placed once by
the orrery from a seed, and the stored drawings are named. A drawer
row opens its own feature's words, held by the gallery run's Label
words check (L-468). A drawn guide the renderers build, the Sun's
rotation axis (L-465; Tony from his phone: "The sun's pole and
rotational axis like the orrery?"), is a frame element: always drawn,
no shell key, marked `meta.frame_element`. And the drawer-order note
on Earth's magnetotail is replaced, its reading having been fixed
(L-460).
(Moved down 2026-10-24, when 1.23 made a fourth entry.)

Earlier: 1.21 | 2026-10-22, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ bfb6c474 and gallery @ 0bb34344. v1.21 (L-443, slice 1
of the objects) records three of Tony's rulings of the day. The Solar
System room's drawer has GROUP rows that fold open to list their bodies
("B. this is the right view"), each group JPL's own class for its
bodies, a room being for a body with more than its symbol. Every comet
is drawn from its elements of today, Encke and Halley too, since a
perihelion anchor is trusted only near its date. And a bare
interactive.html link opens the Solar System room; the Explorer is at
?exhibit=solar-system-explorer (stage 10). The anatomy table's
"default solar-system-explorer" is corrected.
(Moved down 2026-10-25, when 1.24 made a fourth entry.)

Earlier: 1.22 | 2026-10-24, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 82fa04cc and gallery @ 2c2057d7. v1.22 (L-477, L-478,
L-479, L-480) records Tony's four rulings of the day on his Oct 23 phone
look. The Solar System room's drawer has no See more and nothing that
ticks many bodies at once: every group is listed, folded, and a group
row only folds; the top bar's All / none reads Reset there and puts
back what the room opened on, and an open group's "Reset <group>"
unticks its bodies. Tony: "No "see more" Let that be permanent," and
""All" is very confusing with too many orbits all at once. It is better
for the visitor to develop the view." The count line moves to the lower
left (L-478). Go To fits a body's whole orbit, a trial ("Let's try
B1"), and every body's hover gives its orbit's near and far distance
(L-479). Closing the About card a room opened steps back to the room
(L-480). The descriptions L-472 carried -- the count line, the About
line -- are added.
(Moved down 2026-10-25, evening, when 1.25 made a fourth entry.)
Earlier: 1.23 | 2026-10-24, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 206f96c9 and gallery @ 96173b88. v1.23 (L-482, with
the descriptions L-481 carried) records Tony's ruling of the day: "Yes
all rooms should use the same Reset button and no 'see more'." The top
bar's button reads Reset in every room. In the Sun and Earth rooms it
puts back the room's arrival -- every shell ticked as the served arrival
block left it, the text box closed, the opening frame and angle, the
drawer closed -- and no longer ticks or unticks every shell. No room has
a See more. And three descriptions, built and approved on his look the
same day: each line of a Solar System room hover after the name is a
bullet; a source line naming JPL Horizons carries its address, which the
i panel makes a link; each room's closing paragraph is a bulleted list.
Earlier: 1.24 | 2026-10-25, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 0c27f47a and gallery @ b1a4ce6c. v1.24 (L-443 build B,
L-484) adds the spacecraft to the Solar System room: a Spacecraft group
after Earth's row (Tony, 2026-10-24: "i would suggest putting the
spacecraft drawer after earth's as the comets are after the sun's");
each path drawn from its served positions file, which the page fetches,
solid to the minute shown and dashed after (ruling 6 of the slice 2
design, "Solid to today, dashed after"); its text box in Tony's words of
2026-10-25; Go To fitting the whole path; and a row the served cache does
not hold named, not stopping the room. And L-484's rule under
Provenance: the website and the orrery agree on every object both draw,
or the difference is written down (Tony, 2026-10-24); its check is still
to be designed.
Earlier: 1.25 | 2026-10-25, evening, with Anthropic's Claude Opus
5.5, at palomas_orrery @ 967d1503 and gallery @ 82a7ab13. v1.25 (L-443,
L-487) records Tony's two asks from his phone look of the spacecraft,
approved the same evening ("Yes please on all your suggestions"). Ticking
a spacecraft ticks its companions: the planets its plan passes by and the
farthest planet whose perihelion its path goes beyond, Pluto the last
("add the farthest planet orbit that the object has reached ... This
gives perspective to a spacecraft plot," and "Maybe flyby planets too");
the one exception to nothing ticking many bodies at once. And the i panel
shows every description, note and citation one sentence to a bullet, in
every room ("put bullets on all sentences for readability including the
source paragraph"), cut where the room shows the words.

Earlier: 1.26 | 2026-10-26, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 5398439 and gallery @ 9223cd1. v1.26 (L-443, slice 2,
build B part 2) adds the fourteen comets on open paths to the Solar
System room, drawn from served positions as a spacecraft is, from a year
before perihelion to a year after today (the span ruling of 2026-10-24),
with no companions; splits every drawer group that gathered several of
JPL's classes into a row per class, the asteroids in their places among
the planets (Tony, 2026-10-26: "Split with asteroids in the correct
order among the planets"); and records his rule on JPL's words: "We
should keep these correct words and explain them when they should be
explained." The orbit line now reads "Orbit: perihelion q AU, its
closest to the Sun, to aphelion Q AU, its farthest." A name the orrery
keys with an underscore is shown with JPL's space.
Earlier: 1.27 | 2026-10-27, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 8d334e7 and gallery @ 7d422e5. v1.27 (L-443, carrying
L-493, L-494 and L-495) records the night of 2026-10-26. It corrects a
wrong sentence: no website hover ends with a pointer to the i panel any
more, and a first visit gets a note under the i button (Tony's option
C, L-494). A comet ticks a companion planet: on an open path the
farthest its path has reached so far (Tony: "so far"), on a closed
orbit the farthest its orbit reaches, by its aphelion; no asteroid or
dwarf planet ticks one (Tony: "only spacecraft and comets"). A group's
class is explained first in each member's text box and panel. And the
Find a body box, the grid chip's AU note, the whole triad opening the
frame note, the orbit line wrapped at 60, the direction arrows, and a
candidate for the headless recipe.

Earlier: 1.28 | 2026-10-28, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ b2fcc1bb and gallery @ acbf206b. v1.28 (L-443, carrying
L-497, L-496 and L-458) corrects four sentences the gallery's builds of
2026-10-27 made wrong, each one a session following it would act on:
a group IS found by a word such as "comet" (L-496); the streamer belt
is drawn on its own row, not with the corona (L-497, 6b); Plotly's own
hover box is off in every room, so a marker tap opens the page's text
box (L-497, 6a), in the Phone first sequence and The touch path; and a
tap on a marker opens the text box, not only naming its row (the
anatomy table's drawer row). And it records three things new to the
gallery: `gallery/text_box.js`, the one text box's words one sentence
to a bullet; the `find` words on the drawer's rows; and the "Report a
problem" link in every room's i panel (L-458). Riding the same bump
(L-501): a body the served cache does not hold yet turns the Solar
System figures check red as well as Cache in step. Each fact was read
from the gallery's code at acbf206b before it was written.
(Moved down 2026-11-05, when 1.31 made a fourth entry.)

Earlier: 1.29 | 2026-10-29, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 571b9bf4 and gallery @ b55109f2. v1.29 (L-503, L-502,
L-399, L-504) records the gallery's builds of 2026-10-29, six things a
session following 1.28 would get wrong or not find: a small body's own
uncertainty is served by the builder and used whole, and the room's
sentence prints when no source error is served at all; the main belt's
cloud, the first stored drawing named on a room's row, which the pull
and the builder now read; the drawing row in the Solar System room's
drawer; the frame HUD as a row across the bottom (the triad at three
quarters in its centre, the chip at its right, the row and the count
line at 48 px, the count line left of the triad); a stored drawing's
cross off the axes, held by the Label words check; and the source
line's clocks. Each fact was read from the gallery's code at b55109f2
before it was written.
(Moved down 2026-11-06, when 1.32 made a fourth entry.)

Earlier: 1.30 | 2026-11-02, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 15dc8e34 and gallery @ c77f87f6. v1.30 (L-507, carrying
L-505) records historical missions' slice 1 and corrects what the ruler
build of 2026-11-01 left wrong. An ended mission is drawn as Voyager is,
whole and solid, its marker the spacecraft's diamond-open on its path's
last served point, where it was on its last day; its text box opens with
the day it ended, as Tony ruled; the Historical missions group follows
the Spacecraft group; every spacecraft's box carries the dates sentence
(the path is the mission's dates, the planets today's). And the Frame
HUD row: its right end is a ruler keying x marks on the axis lines, not
a grid chip, and the edge numbers are off (L-505, x marks by Tony's
ruling of 2026-10-31). Each fact was read from the gallery's code at
c77f87f6, with this session's edits, before it was written.
(Moved down 2026-11-07, when 1.33 made a fourth entry.)

Earlier: 1.31 | 2026-11-05, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ fb0a8dce and gallery @ 3660993e. v1.31 (L-507, more
voyages) adds, under An Ended Mission, the day and what became of it:
the day printed is the orrery's mission_end; a craft that flew on (the
Pioneers) carries an end_note, its own bullet after the opening (Tony,
2026-11-05: "A. but indicate the craft is still flying but not
tracked."); a path cut before its mission ended (Akatsuki, on the last
day JPL's solution is fitted to tracking) opens with its own end day
and its cutoff_note, its source line "to the last day drawn". The group holds
seven. Read from interactive.html, the figures check and the walk with
this session's edits before it was written.
(Moved down 2026-11-07, when 1.34 made a fourth entry.)

Earlier: 1.32 | 2026-11-06, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ f87d3aee and gallery @ 0f99f2b5. v1.32 (L-513, the
Moon's standards) adds Tony's ruling of that evening to the period
bullet: an orbital period under a year prints in days only, "M days",
in the orrery and on the website. The orrery decides
(orbital_period.days_only) and serves the choice as the period's
days_only; the page decides nothing. And it corrects the same bullet,
which said the Moon has no period to serve: since L-513 it has, in the
Earth room's Moon box; and the words-and-link bullet, which said no
box carries the description: the Moon's does. Read from
orbital_period.py, export_objects.py,
solar_system_figures.js and both repositories' checks, with this
session's edits, before it was written.
(Moved down 2026-11-07, night, when 1.35 made a fourth entry.)

Earlier: 1.33 | 2026-11-07, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 9117505a and gallery @ 9c6093af. v1.33 (L-515, one
nested tree, step 1 and step 2a's part 2) records the website's rooms
becoming one tree. ONE DRAWER FOR EVERY CENTRE, a new rule: one builder
and one plan (rowPlan) for the root and the Sun and Earth; a fixed row
for the centre in every centre, Earth's new; the trail line "Solar
system > Earth"; "Centre on <name>" where "Enter the <name> room" stood
and "Not built yet" on a centre in the tree with none built, both read
from the config; the root's ticks kept on leaving by Centre on and put
back once; a centre's children listed after its shells; which Reset a
centre gets. And under Only two tools write the served config, the
store writer's `parent` path, which accepts only the object's own
center_slug, held by the gallery run's Tree parents check. Tony's
rulings 2, 6 and 10 of 2026-11-07; the two placement rules are method,
written as the brief asked. Read from the gallery's code with this
session's edits before it was written.
(Moved down 2026-11-08, when 1.36 made a fourth entry.)

Earlier: 1.34 | 2026-11-07, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ cba62f22 and gallery @ 49d1bae1. v1.34 (L-515, one
nested tree: Tony's phone look at part 2, and step 2a's part 3) makes
the root hold the Sun. ORDER BY DISTANCE, MOONS INCLUDED (Tony,
2026-11-07: "Order everything after the fixed centre row by distance,
moons included"; "Strict distance"): a centre's children are placed
among its shells where each one's orbit as drawn comes nearest, so
Earth's Moon sits between the magnetotail and the Hill sphere; this
replaces 1.33's "a centre's children after its shells". NO "NOT BUILT
YET" AND NO "NO ROOM OR CARDS YET": a body with no centre built shows
nothing where Centre on would be. THE EARTH ROOM'S SUN LINE reaches 10
percent past the farthest shell or orbit drawn and follows the ticks.
THE SUN'S SHELLS IN THE ROOT (ruling 7): rows in the Solar System room,
unticked on opening, placed among the bodies by distance (placeShells);
a shell there framed by its whole shape at 10 percent, a body by where
it is now at 20 (method, written as the brief asked); ?exhibit=sun opens
that room on the Sun's own opening, at the Sun room's opening frame
(EXHIBIT_ADDRESSES), and the Sun room's row in EXHIBITS is gone; the
root's Reset closes the text box. Read from the gallery's code with this
session's edits before it was written.
(Moved down 2026-11-08, night, when 1.37 made a fourth entry.)

Earlier: 1.35 | 2026-11-07, night, with Anthropic's Claude Opus
5.5, at palomas_orrery @ 4ac3903a and gallery @ 722ad57b. v1.35 (L-515,
one nested tree, part 4, with L-165, site continuity) adds THE FREEZE
PAST THE SERVED WINDOW, Tony's ruling of 2026-11-07, 12:53 Chicago:
"Yes." Past the served window a room draws at the last day its data
covers and says so plainly; it never goes blank. The page asks
gallery/scene_moment.js for the moment it hands the driver: the minute
asked, or, past the window's end, the window's last whole minute; the
resolver is unchanged and still refuses anything outside the window. A
frozen room says so under its title and at the top of its i panel, and
its two sentences that say "today" take the frozen room's words. The
Mode 5 knob ?freeze=1 shows it early. Checked by the gallery run's Scene
moment row, which asks the real resolver. And Tony's three asks of the
same night, riding this bump: a frozen comet's span sentence names the
day its data was fetched; THE TEXT BOX IS OPAQUE, and the HUD row hides
while the box covers its triad or ruler; and PARENT GROUPS -- one group
over the groups that sit together (Comets over the six comet groups,
Spacecraft over Active missions and Historical missions, Apollo and Amor
asteroids over those two), a sub-group naming its parent in "in". Read
from the gallery's code with this session's edits before it was written.
(Moved down 2026-11-09, when 1.38 made a fourth entry.)
Earlier: 1.36 | 2026-11-08, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ c275fcb7 and gallery @ e9d0c5e2. v1.36 (L-517, the lobby
for a first-time phone visitor, part 1) adds SAVED PICTURES BESIDE THEIR
ROWS, Tony's rulings 4 and 5 of 2026-11-08: the Solar System pictures go
into the live tree, "temporary drawers ... groups with the items upon
opening them", "beside its row". Every Solar System card that is not a
live room's sits in a fold under its body's row in the Solar System
room's drawer, placed by one field on its metadata entry, drawer_row
(gallery/picture_folds.js); a picture mark on the fold, an arrow where a
tick box would be, one line saying each opens on its own page, closed
when the room opens; a phone opens a card's portrait twin and a desktop
its landscape one, by the gallery's own rule; Find finds a picture's
words; Back returns to the room as it was left, and index.html shows the
way back on a card the room opened. Checked by the gallery run's Picture
folds row and the walk's section 29. Each fold leaves its row when the
encounter that replaces it is built. Read from the gallery's code with
this session's edits before it was written.
(Moved down 2026-11-09, evening, when 1.39 made a fourth entry.)

1.37 | 2026-11-08, night, with Anthropic's Claude Opus
5.5, at palomas_orrery @ 0283834d and gallery @ d96b9989. v1.37 (L-518,
the shared scene link) adds THE SHARED SCENE LINK, under What a Room
Opens On, Tony's rulings of 2026-10-29 and his go-ahead of 2026-11-08:
the address carries the rows ticked (?show=, by key) and the minute
shown (?at=, the maker's), and the page writes both itself with
replaceState, so the browser's own Share sends the scene. A room opened
from a link draws them, its title's lines as ever and a third, "Tap to
update.", bringing the visitor's now (Tony's phone look); a minute older than the data opens at
now and says so, one past it freezes, a row the room no longer has is
named; Reset keeps the room's own opening (gallery/scene_address.js;
the gallery run's Scene address row; walk_scene_address.js). And it
corrects 1.36's "The Explorer's own page keeps its chain": since
L-517 part 3 it draws none. Read from the gallery's code with this
session's edits before it was written.
(Moved down 2026-11-10, when 1.40 made a fourth entry.)
1.38 | 2026-11-09, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ c7cf3490 and gallery @ 6a153716. v1.38 (L-519,
Featured's rethink) adds SCENES, Tony's design of 2026-11-09 and his
go-ahead the same morning: a shared link kept as a card, made by the
gallery editor's New Scene window (tools/scene_card.py, checked without
the window by the gallery run's Scene cards row). A scene is a card
marked "scene": true whose live address is the link with no minute, so
it opens at the visitor's now. Every scene sits in one fold, Scenes,
with a bookmark mark, under the Sun's row in the Solar System room's
drawer, ahead of the Sun's saved pictures; a tap opens its link, and
Back returns to the room as it was left, the drawer open at Scenes. With
Featured on it is also a card on the lobby's Featured. A fold now has an
id of its own (PictureFolds.foldsAt, rowOf); Find counts a scene apart
from a picture. Checked by the Picture folds row and the walk's section
30. And the shared scene link's paragraph as the repo carried it after
Tony's phone look of 1.37 ("Tap to update."), which the account's first
copy of 1.37 did not. Read from the gallery's code with this session's
edits before it was written.
(Moved down 2026-11-11, when 1.41 made a fourth entry.)
1.39 | 2026-11-09, evening, with Anthropic's Claude Opus
5.5, at palomas_orrery @ 09fb6934 and gallery @ 66c9f698. v1.39 (L-519,
Featured's rethink, part 2) adds PLACES, Tony's design of 2026-11-09,
14:53 to 15:00 ("I should be able to put the ED138 scene next to the
ED138 body", "can we put it next to more than one body", "B so I can
decide what goes where") and his go-ahead that evening, with the Sun's
shells and the belt's cloud as places ("Yes we can add them"). A card's
drawer_row is one place or a list; a place may be any row the Solar
System room's drawer lists -- a body, a group, one of the Sun's shells by
its served shell key, or the belt's cloud by its drawing's name -- and a
planet's features will be places the same way once the root draws them
as rows. The card is one record shown in each place, counted once; Back
returns to the fold it was opened from; a scene sits in a Scenes fold
under each row it names, under the Sun when it names none. The gallery
editor's Solar System door lists the room's own drawer, in the website's
order, and a card's form has Places in the drawer, Add place... and
Remove place (tools/drawer_places.py; the gallery run's Drawer places
row). And Tony's phone look of the same afternoon: Find shows a scene
whose name holds a body's name beside the body. Read from the gallery's
code with this session's edits before it was written.
(Moved down 2026-11-12, when 1.42 made a fourth entry.)

Install and verify, as the skill carried it at 1.40, moved here
on 2026-11-11 (L-522, document caps, step 2):
1.0 was confirmed by the Earth sessions; 1.1 and 1.2 by the sessions
that followed their pushes. The first session after 1.3's push confirms
its loaded copy reads 1.3 before exhibit work. 1.9 was cut in the
session that wrote it, which loaded 1.8; the next session confirms its
loaded copy reads 1.9 before exhibit work. 1.13 was cut in a session
that loaded 1.12; the next session confirms its loaded copy reads 1.13
before exhibit work. 1.14 followed in the same session, after 1.13 was
installed; the next session confirms its loaded copy reads 1.14.
1.16 was cut in a session that loaded 1.15; the next session confirms
its loaded copy reads 1.16 before exhibit work. 1.17 was cut in a
session that loaded 1.16; the next session confirms its loaded copy
reads 1.17 before exhibit work. 1.19 was cut in a session that loaded
1.18; the next session confirms its loaded copy reads 1.19 before
exhibit work. 1.20 was cut in a session that loaded 1.19; the next
session confirms its loaded copy reads 1.20 before exhibit work. 1.21
was cut in a session that loaded 1.20; the next session confirms its
loaded copy reads 1.21 before exhibit work. 1.22 was cut in a session
that loaded 1.21; the next session confirms its loaded copy reads 1.22
before exhibit work. 1.23 was cut in a session that loaded 1.22, and
the session of 2026-10-25 confirmed its loaded copy read 1.23. 1.24 was
cut in that session; the next session confirms its loaded copy reads
1.24 before exhibit work. 1.25 and 1.26 were cut in the sessions of
2026-10-25 and 2026-10-26, each from the repo's copy. 1.27 was cut on
2026-10-27 in a Claude Code session, which reads the skills as files in
the repo, so its loaded copy of 1.26 was the repo's own; a session that
loads the account's copy confirms it reads 1.27 before exhibit work.
1.28 was cut on 2026-10-28 in a Claude Code session, from the repo's
copy of 1.27; a session that loads the account's copy confirms it reads
1.28 before exhibit work. 1.29 was cut on 2026-10-29 in a Claude Code
session, from the repo's copy of 1.28; a session that loads the
account's copy confirms it reads 1.29 before exhibit work. 1.33 was cut
on 2026-11-07 in a Claude Code session on the website, through the
python_work door, from the repo's copy of 1.32; the next session, the
same evening, loaded the account's copy and it read 1.33. 1.34 was cut
in that session; the next session, the same night, loaded the account's
copy and it read 1.34. 1.35 was cut in that session; the next session,
on 2026-11-08, on the website through the python_work door, loaded the
account's copy and it read 1.35. 1.36 was cut in that session; a
session that loads the account's copy confirms it reads 1.36 before
exhibit work. 1.37 was cut on 2026-11-08, night, in a Claude Code
session on the website through the python_work door, from the repo's
copy of 1.36; a session that loads the account's copy confirms it reads
1.37 before exhibit work. On 2026-11-09 the website session for L-519
loaded the account's copy and it read 1.37, as the manifest expected,
but it was the first cut: the repo's copy had taken Tony's phone look
("Tap to update.") under the same number. 1.38 was cut in that session
from the repo's copy and carries those words. The website session for
L-519 part 2, the same evening, loaded the account's copy and it read
1.37: that session had begun before Tony reinstalled 1.38, and the
account's copy on disk read 1.38, byte for byte the repo's. 1.39 was cut
in that session from the repo's copy; a session that loads the account's
copy confirms it reads 1.39 before exhibit work. 1.40 was cut on
2026-11-10 in the website Code session for L-515 step 2b, through the
python_work door, from the repo's copy of 1.39; a session that loads the
account's copy confirms it reads 1.40 before exhibit work.
1.41 was cut on 2026-11-11 in the Claude Code session for L-522 step 2,
through the python_work door, from the repo's copy of 1.40; a session
that loads the account's copy confirms it reads 1.41 before exhibit
work.

Field notes, as the skill carried them at 1.41, moved here on
2026-11-12 (L-527), each held by a rule the skill keeps (Never mutate a
plot from inside a Plotly event handler; Scene text is scenery; The
touch path is not the mouse path; Only two tools write the served
config) or by the store writer's own suite:
- 2026-09-17, L-334: Tony ruled the config is EDITED IN PLACE with the
  mirror's scanner, not dumped through `json.dump`. The manifest had
  proposed accepting a one-time reformat of all 929 lines; the mirror
  already edits in place, and two writers with two layouts would fight.
- 2026-09-18, L-334: not every shell is served with all six words --
  the Sun's core has no `note`. A form that shows a field it can never
  save is a trap, so the writer ADDS a missing word using the mirror's
  own insertion. 23 of the 192 shell-and-field combinations in the real
  config are additions.
- 2026-09-19, L-334: two copies of the editor lived in the gallery for
  a day -- `tools/exhibit_store_editor.py` from the patch and a stray
  at the repo root, saved from a file handed over for reading. They
  were byte-identical, which is exactly the trap. Deleted.
- 2026-09-02, L-278: `sunFocusOn` called from inside `plotly_click`
  killed the page with "Maximum call stack size exceeded" on a stack 25
  frames deep. Not recursion; a large array applied as arguments inside
  a half-finished replot. `setTimeout(0)` fixed it. Eight reads to
  attribute; three wrong readings from inferring conditions.
- 2026-09-05, L-289: tick values and axis names drawn as scatter3d text
  on all twelve box edges passed every headless check and failed the
  phone on three counts. Rebuilt as page chrome (triad, chip, note).
- 2026-09-06, L-289: four defects in the rebuild, all from the desktop
  and phone pass: `hidden` beaten by a class rule; grid colours read as
  a second key beside the triad (withdrawn); arrival dtick unset; touch
  rotation fires no camera events. None visible headless.
- 2026-09-05, L-282: the "Gallery" button was a plain link, so Safari's
  back walked into the exhibit from the lobby. history.back() when the
  gallery is behind.

The 1.40 entry, moved here on 2026-11-19 (L-297), when 1.43 made a
fourth resident entry:

Earlier: 1.40 | 2026-11-10, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ b3ce81f8 and gallery @ cea21af1. v1.40 (L-515, one nested
tree, step 2b; Tony's rulings 13 to 20 of 2026-11-09, with L-514 rulings 1
and 4) makes the Solar System room ONE PICTURE AND ONE DRAWER. Each body
something is fetched around folds open, behind an arrow at the start of
its name, to what circles it and, for a centre serving features of its own
(Earth, Jupiter, Saturn), its own shells and guides, together by distance;
a moon is drawn at its planet's place by ADDING the planet's position to
the moon's own JPL elements around it (gallery/assembler/compose_children.py);
ticking a moon ticks its planet; a moon's box is the Moon's pattern, its
distance from its planet, and past its checked span one sentence saying
so. Centre on, on every centre in the tree (the Sun too), moves the view
in the page so the body sits in the middle, on its own served opening,
the whole drawing shifted so the middle is the scene's origin in 64-bit
numbers (gallery/view_centre.js; the 32-bit error measured: Pluto's system
121 km at 35.6 AU); the axis lines cross there and the frame note says so;
Go To on a moon puts its planet at the middle; Home and Reset return to
the Sun's view; the trail is the path down the tree. The Earth room folds
into the root: ?exhibit=earth opens it centred on Earth, its row and driver
OBSOLETE and kept; a fold is drawn, and its stored drawings fetched, the
first time it is needed. The Pluto row reads "Pluto system", the
barycentre the open white square. Jupiter's and Saturn's openings (the
symbol alone) are served arrival blocks, which the store writer can now add
(add_arrival). And L-518's received note on Reset's frame. Read from the
gallery's code with this session's edits before it was written.
The 1.42 install, from Install and verify, 2026-11-19 (L-297):
1.42 was cut on 2026-11-12 in the Claude Code session for L-527, through
the python_work door, from the repo's copy of 1.41; a session that loads
the account's copy confirms it reads 1.42 before exhibit work.

The 1.41 entry, moved here on 2026-11-21 (L-529), when 1.44 made a
fourth resident entry:

Earlier: 1.41 | 2026-11-11, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 87fb472e and gallery @ e21b6746 (the session's bases;
Tony's checkpoint pushes since). v1.41 (L-522, document caps, step 2)
SPLITS THE SKILL: the rules stay here; what interactive.html does now
moved whole, in its own words, into the gallery's
INTERACTIVE_AS_BUILT.md, changed in the commit that changes the page and
held to the code by the gallery run's As-built names row
(tools/check_as_built_names.py). Each of the six long sections leaves
one rule and a pointer, the Provenance rule keeping its rules for new
work; the anatomy table, the text box, the readability asks and the
headless recipe moved with them; the install confirmations went to
documentation/SKILL_HISTORIES.md; fires_when is cut to the phrases that
make the skill fire. Every old line was accounted for by script: found
once in the skill, the reference or the history, or listed with its
reason. SEPARATELY, A CORRECTION (L-523, Tony's word of 2026-11-11):
"Touch has no hover" was wrong for a 3D scene. Plotly sends a finger's
tap 5 px off or more as plotly_hover, so a finger's hover after its tap
is that tap and opens what a click opens (gallery/tap_hover.js, the
gallery run's Tap hover row); and the widened pick is any finger's, in
either orientation (Tony: "Yes, any finger").
Four field notes, moved here on 2026-11-21 (L-529) to keep the skill
at its cap; gallery-pipeline's The Editor's Cards now carries the
editor's Reload from disk:

- 2026-09-10, L-291 step 7: the first Earth card was a COPY -- Copy
  Card to Room on the static Earth-and-Moon portrait, then a live URL
  -- made because the Studio button was not found. It kept the
  portrait's `sibling` stamp, file and size, and index.html's Featured
  rule (a 9:16 card yields to a featured sibling) dropped it from the
  DESKTOP lobby while the phone showed it. The handoff written the
  night before said step 7 had not started: its session never read the
  metadata. A replay of the viewer's rule against the served metadata
  predicted both screens before Tony looked, and was right. Fixed by
  delete, then Studio, then the editor, in that order. The editor's
  Reload from disk existed and was not found either (L-288, L-312).
- 2026-09-15, L-318 round 3: a drawer row had two targets, an 18 px box
  and a name that did what GO did, and Tony's finger kept landing on
  the name of an unticked shell -- the camera moved and nothing drew, a
  tap that read as doing nothing. Measured in the page before any
  design: every pixel around the box belonged to the name. A one-target
  row with no box was proposed and withdrawn once Tony described his
  use (tick several, then go to one). Measure before you describe.
- 2026-09-15, L-318 round 4: Tony read the orphan words as unnecessary
  line breaks. Right about the words; measuring showed they cost one or
  two lines per box, and the box's WIDTH was the real height. Line
  counts written into the patch's notes before the run disagreed with
  the run on every row and were corrected before delivery.
- 2026-09-15/16, L-318 rounds 5 and 6: Plotly sometimes drew no arrow
  to a mid-screen box, and why was not pinned down; the arrow was
  removed on the phone instead. The tap fix went the other way -- the
  cause was read from Plotly's source first and worked on the first
  phone test. Three of five rounds changed something after Tony's eyes;
  the sandbox has no WebGL and no phone, and cannot see any of it.
The 1.43 install, from Install and verify, 2026-11-21 (L-529):
1.43 was written on 2026-11-19 by the coordinating session for L-297,
from the repo's copy of 1.42; a session that loads the account's copy
confirms it reads 1.43 before exhibit work.

Earlier: 1.42 | 2026-11-12, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ af8e1bdf and gallery @ 001d5046 (the session's bases;
Tony's checkpoint pushes since, to gallery ae0d7ac0). v1.42 (L-527, a
first visit's guide) adds two rules. A GUIDE ASKS FOR ONE ACTION AND
WAITS FOR IT: its cards give instructions only, so it adds no claim to
source; a card ends only on its own action, told by the page's own
functions, never on a timer; a camera move it makes is worked out from
what is drawn; its steps, words, setting and sums are
gallery/first_guide.js, held by the gallery run's First guide row and
walked by tools/headless/walk_first_guide.js. And A ROOM IS BUILT AND
TESTED UPRIGHT (Tony's ruling of 2026-11-12, 13:18 and 13:44): held
sideways a room shows one line asking for the phone upright, and the
phone look and the walks are upright. Seven field notes of September
(L-278, L-282, L-289, L-334), each held by a rule above them or by the
writer's own suite, moved to documentation/SKILL_HISTORIES.md.
(Moved down 2026-11-22, when 1.45 made a fourth entry.)

Moved 2026-11-22 (L-541), to keep the skill at its cap, word for word.
From A shell trace carries its key:
Before 2026-09-18 a shell was found by the END of its legend group name,
which was a second reading of the label formula the renderers build. Two
readings of one formula is how they come to disagree. There is one way
of matching now; do not add a second.
The three field notes:
- 2026-09-18, L-334: a check that could not fail. The writer's suite
  asserted that refusing `value` produced a message MENTIONING "value"
  -- and "value" is in the path, so emptying the refusal list left the
  suite green. It now asserts the reason. Found by emptying the list on
  purpose, which is the only way that class of hole is ever found.
- 2026-09-18, L-334: the stamp check had a blind spot of its own. It
  built Earth's features without the Sun direction, so the magnetopause
  and the bow shock drew nothing and two of Earth's sixteen shells were
  never examined. A check that examines less than it appears to is the
  same failure as a check that cannot fail.
- 2026-09-06, L-288: Studio authors the exhibit's card; the card is a
  placard with an Interactive tag and needs no picture (the lobby
  settled that on the phone).
The 1.44 install, from Install and verify (its copy was confirmed
loaded on 2026-11-22):
1.44 was written on 2026-11-21 by the coordinating session for L-529
and L-540, from the repo's copy of 1.43; a session that loads the
account's copy confirms it reads 1.44 before exhibit work.

Earlier: 1.43 | 2026-11-19, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ a70d98c5 and gallery @ 56bc3fab. v1.43 (L-297, the
Lagrange points) adds A point is a marker, and a name has a side: a
point drawn as its marker alone at the minute shown, its box, and a
name's side set per body on Tony's look. Install and verify names the
skills page where it now is (L-537). To stay at the cap, the 1.40 entry
moved out. Read from L-297's notes and the gallery at 56bc3fab before
it was written.
(Moved down 2026-11-26, when 1.46 made a fourth entry.)
The 1.45 install, from Install and verify, moved 2026-11-26 (L-545):
1.45 was written on 2026-11-22 by the coordinating session for L-541,
L-545 and L-550, from the repo's copy of 1.44; a session that loads the
account's copy confirms it reads 1.45 before exhibit work.

Earlier: 1.44 | 2026-11-21, with Anthropic's Claude Fable 5.2, at
palomas_orrery @ bd70f584 and gallery @ 828362fd. v1.44 (L-529, guided
encounters; L-540, a reel on a Featured card) adds two rules. AN
ENCOUNTER IS A PACKAGE PLAYED IN A ROOM OF ITS OWN: a completed pass,
its package fetched by hand, its player, its dates read and never
typed. And A CARD BESIDE A BODY SITS IN A FOLD OF ITS KIND: Scenes,
Encounters, Links, Saved pictures. Written by the coordinating session
from the two builds' ledger notes and the gallery at 828362fd, not by
their Code sessions. To stay at the cap, the 1.41 entry and four field
notes of September (L-291, L-318) moved out.
(Moved down 2026-11-27, when 1.47 made a fourth entry.)

Earlier: 1.45 | 2026-11-22, with Anthropic's Claude Fable 5.2, at
palomas_orrery @ 849bf462 and gallery @ e6af10ea. v1.45 (L-541, L-545,
L-550) adds A VISITOR READS UTC; JPL'S DATES ARE ON JPL'S CLOCK and,
under Phone first, A SESSION THAT CHANGES THE PAGE RUNS THE WALKS, with
who adds a new row's dashboard button; written from the ledger and the
gallery at e6af10ea. The 1.42 entry and two passages moved out.
(Moved down 2026-12-02, when 1.48 made a fourth entry; L-558.)

Earlier: 1.46 | 2026-11-26, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 55dbdb5a and gallery @ 972b4a93. v1.46 (L-545): the
walks are rows of the gallery run, at night too, as built, and the
drawer walk gates. The 1.43 entry and the 1.45 install moved out.
(Moved down 2026-12-07, when 1.49 made a fourth entry; L-558.)

Earlier: 1.47 | 2026-11-27, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 714f1699. v1.47 (L-560, a digit is earned): Hover
text gives km and au, written by provenance-discipline's display style
from the rule's build. The 1.44 entry moved out.
(Moved down 2026-12-07, when 1.50 made a fourth entry; L-558. Two
versions in one session, on Tony's word: 1.49 was pushed before the
braid's descriptions were written, and two texts must not share a
number.)

Earlier: 1.48 | 2026-12-02, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 5e98e13f and gallery @ 4483992a. v1.48 (L-558): Hover
text is written for the visitor gains its reach, the packed clause and
the test (the rulings record of Dec 1, last section). 1.45 moved out.
(Moved down 2026-12-11, when 1.51 made a fourth entry; L-578.)

Earlier: 1.49 | 2026-12-07, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 91003d3b and gallery @ 768d1c98. v1.49 (L-558): one
framing rule for every room (Tony's "A", Dec 6). 1.46 moved out.
(Moved down 2026-12-12, when 1.52 made a fourth entry; L-578.)

Earlier: 1.50 | 2026-12-07, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 7f6e77e1 and gallery @ 768d1c98. v1.50 (L-558, the
braid): the descriptions carried on L-515, L-484, L-435, L-423 and
L-566, each read against gallery 768d1c98 (Tony: "Into 1.49 now", then,
1.49 being pushed, "make it 1.50"). 1.47 and ten passages moved out.
(Moved down 2026-12-12, when 1.53 made a fourth entry; L-578.)

Earlier: 1.51 | 2026-12-11, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ ed93aeaf and gallery @ a38fc16a. v1.51 (L-578): A room's
three views; two sentences corrected. 1.48 and a passage moved out.
(Moved down 2026-12-12, night, when 1.54 made a fourth entry; L-578.)

Earlier: 1.52 | 2026-12-12, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 040ea8bc and gallery @ 439ece6f. v1.52 (L-578): a
front-page line's scene; who places a rooms row; Featured off the front
page. 1.49 and two passages moved out.
(Moved down 2026-12-13, when 1.55 made a fourth entry; L-578.)

Earlier: 1.53 | 2026-12-12, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ c9daeec5 and gallery @ d05226a0. v1.53 (L-578, push 4):
a scene's Reset; the comets' two groups; a description first. 1.50 out.
(Moved down 2026-12-15, when 1.56 made a fourth entry; L-558.)

Moved 2026-12-12 (L-578, 1.52), to keep the skill at its cap while it
took a front-page line's scene, who places a rooms row, and Featured
off the front page. Each passage was shortened in the skill, not
dropped. From Only two tools write the served config, as they stood:
AN OBJECT'S PARENT IS ITS FETCHED CENTRE (v1.33, L-515 step 1; Tony's
ruling 6 of 2026-11-07: "What is the fetched center should rule."). The
writer's allow list holds `/objects/<i>/parent` for every object that
has one, and the one value it accepts there is that object's own
`center_slug`; the root (the Sun) keeps its null parent. The gallery
run's Tree parents check (`tools/check_tree_parents.py`, gates) holds
the whole config to it. The coverage index copies each parent, so Cache
in step is red until the builder has run. Nothing the page draws reads
`parent`: the drawer reads the tree from the config's center_slug
(`centresOf`, `childrenOf`).
A SERVED SHELL IS A MEMBER CARRYING A DISPLAY `name`. That is the rule
`tools/check_cache_in_step.py` counts by and the set the renderers
stamp, so the editor's list, that check's count and what a visitor can
tick all mean one thing. A plain walk of the config gives 22 for Earth
where the renderers draw 16; the name rule gives 18 for the Sun and 14
for Earth.

Moved 2026-12-07 (L-558, 1.50), to keep the skill at its cap while it
took the descriptions carried on L-515, L-484, L-435, L-423 and L-566,
word for word. Each passage was shortened in the skill, not dropped.
From One chrome, many rooms:
The naming carries a debt: most shared pieces are called `sun*` because
the Sun was first. The rule is to rename or parametrize them, never to
copy them under `earth*`. One drawer, one nav cluster, one HUD, one
i-panel; the body is a parameter. Earth, the second room, PARAMETRIZED
through the `EXHIBITS` table and kept the names: a rename touches about
a hundred identifiers in a working room for no change a visitor sees,
and would put the Sun back under Mode 5. It is deferred to the third
room or a free session, with the names to reach for (L-309).
From Only two tools write the served config:
WHAT THE WRITER MAY TOUCH IS AN ALLOW LIST BUILT BY READING THE CONFIG,
not a list of exceptions -- 204 paths at gallery `d9d7a48f`: a served
shell's six words, a belt's parallel words, and `drawn` and `moon`; and
since v1.9 a rooms-section room's `drawn` and `highlight` (above). The
first design was a refusal list of six field names, and Claude Fable 5.1
found on 2026-09-18 that it would happily change a room's `slug` to
"earthx" or a shell's `color` to "zzz". A refusal list has to anticipate
every way of being wrong; an allow list only has to know what is right.
Keep it that way.
AN OBJECT'S PARENT IS ITS FETCHED CENTRE (v1.33, L-515 step 1; Tony's
ruling 6 of 2026-11-07: "What is the fetched center should rule."). The
writer's allow list holds `/objects/<i>/parent` for every object that
has one, and the one value it accepts there is that object's own
`center_slug`; any other is refused, saying the fetched centre rules
the tree. The root (the Sun, served around itself) keeps its null parent
and is not offered. The gallery run's Tree parents check
(`tools/check_tree_parents.py`, gates) holds the whole config to it:
every parent its center_slug, one root, every parent an object the
config lists, four faults planted first. It found Pluto and Charon,
both served around pluto_barycenter, filed under the Sun and Pluto;
the two were written through the writer. The coverage index copies each
parent, so Cache in step is red until the builder has run (gallery-
cache-builder, A config change is not deployed until the cache is
rebuilt). Nothing the page draws reads `parent`: the drawer reads the
tree from the config's center_slug (`centresOf`, `childrenOf`).
EARTH'S TWO RADIATION BELTS ARE THE EXCEPTION AND ALWAYS WILL BE while
they are served as they are. Their names, descriptions, abouts and links
are PARALLEL LISTS under one group key rather than a member each, so
they have no per-belt key: both carry the feature key
`van_allen_belts`, they tick together as one arrival choice, and they
serve no note and no source. Earth's word list therefore holds 16 rows
against 15 tick boxes. The counts differ ON PURPOSE; a change that makes
them match has probably dropped the belts from one list.
From One check reads the file the browser fetches:
On 2026-09-17 both rooms broke on the live site -- the Sun showing 9
drawer rows instead of 18 -- while eleven checks passed. Every one of
them built its scene from the config or from a recorded fixture, and
none read the served cache, which is the file the browser fetches
(L-336).
... working copy; its list is eleven files as of `d9d7a48f`, and a new
file the page fetches by name is added to `SERVED_FILES` in the same
push that adds it (L-339).
From Logic that needs no browser lives in its own file:
It is not a call for a general reorganisation. Logic moves out WHEN A
BUILD ALREADY TOUCHES IT. `gallery/arrival.js` is the first instance:
118 lines left the page, the smoke check now requires the file, and a
visitor saw no difference. `gallery/solar_system_figures.js` is the
second (L-398, 2026-10-01): the Solar System room's distance figures,
checked by `documentation/smoke_solar_system_figures.js`, which breaks
the real file three ways before trusting a pass. A file the page loads
by a script tag joins `SERVED_FILES` in `gallery_maintenance_run.py` in
the same patch.
ONE FLOOR OVER, the same rule applies to a Tkinter tool: everything in
`tools/exhibit_store_editor.py` above the window class runs without Tk,
and its suite exercises it there. Logic that needs no WINDOW must be
reachable without one, or the only way to test it is to open it and
look.
From The touch path is not the mouse path:
**A hover box keeps its pointer only when it fits to one side.** Plotly
puts the label to the right of its point if it fits, else to the left if
it fits, else centres it OVER the point with no pointer at all and nudges
it back on screen (`fx/hover.js`). So a wide hover string on a narrow
phone loses the line tying it to its marker, and whether it does depends
on where the marker sits, not on how much room there is. Wrap narrower,
or pin a scene annotation, which always points. (L-318.) Since round 5
the portrait phone's text box is a page annotation with no arrow at all,
on Tony's word ("very useful but not indispensable"); the desktop keeps
the pinned label. Plotly's OWN hover box is off in every room since
v1.28 (L-497, 6a; below, One text box): a marker tap opens the page's
text box instead, so this rule reaches only a room that turns Plotly's
box back on.
From Hover text is written for the visitor:
**No website hover ends with a pointer to the i panel** (v1.27, L-494;
Tony's option C of 2026-10-26, from four drawn on a design canvas: "Or
remove the sentence everywhere and just add the banner"). Until then the
Sun and Earth rooms' hovers each ended with one pointer line (L-231),
and the Solar System room's did not. Now none does. A visitor's first
visit is greeted instead by a note under the i button, "More information
and the sources for everything you see are here.", with a Got it
button; Got it, or a tap on the i button, puts it away for good in that
browser. The Hover budget check fails on a hover that still ends with
the old sentence. The orrery's own hovers keep their pointer line
(orrery-coding-conventions 1.12).
From Install and verify:
version. Per Stale Skill = Stop, the session that installs a version
cannot verify the install. Earlier installs and their confirmations,
1.0 to 1.45: documentation/SKILL_HISTORIES.md, under interactive-exhibit.
1.46 was written on 2026-11-26 by L-545's Code session, from the repo's
copy of 1.45; a session that loads the account's copy confirms it reads
1.46 before exhibit work.
Moved 2026-12-11 (L-578, 1.51), to keep the skill at its cap while it
took A room's three views, word for word. The passage was shortened in
the skill, not dropped.
From A point is a marker, and a name has a side:
v1.43, L-297. A Lagrange point is drawn as its marker alone, the
orrery's open square, its name beside it, placed by `position_at` at
the minute shown (`render_spacecraft.build_point_traces`): no line, no
orbit. A point served around another body is drawn at that body's place
by ADDING, as a moon is (`compose_children.build_point_child_traces`).
The fetched centre rules the drawer (Tony, 2026-11-07, 11:26): the
Earth-Moon points are Earth's children, in its fold by distance; the
Earth-Sun points are a root group after Earth's row. The box
(`SolarSystemFigures.pointBox`): the name, the approved words, the
distance from its own centre, and "JPL states no accuracy for this
position." (JPL's 2xr answer is "n.a."); no orbit, no period.
A NAME'S SIDE is set per body (`presentation.label_side_for`, its
`_LABEL_SIDES` map), "top center" for every body not set; a side is
Mode 5, set on Tony's look (ESCAPADE-Gold below, Earth-Moon L1 left).
Bodies that share a few pixels at a room's scale keep their pile-up:
Centre on with the frame zoom is the answer (Tony, 2026-11-19).

Moved or replaced 2026-12-21 (1.57; L-558, L-596), each passage as it
stood, the skill at its cap of 738 lines:

From the version lines:
Skill version: 1.56 | 2026-12-15, with Anthropic's Claude Fable 5.2, at
palomas_orrery @ 1aedca5e and gallery @ d0831740. v1.56 (L-558): a
source's terms are kept; US spelling; "rotation period". 1.53 out.
Earlier: 1.55 | 2026-12-13, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ d82656b8 and gallery @ a10387f5. v1.55 (L-578, push 7):
a scene's words leave on a tick or an untick; the guide's Earth. 1.52 out.
Earlier: 1.54 | 2026-12-12, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 000b8855 and gallery @ 9dfb7f3f. v1.54 (L-578, push 5):
a scene's button counts what it leaves out. 1.51 out.

From What a room opens on (wrong since Dec 18 and 19):
Center on opens a centre on its symbol alone, never a shell, which is
the visitor's to tick (L-535), and its own fold; the Sun's Center on is
the Solar System view. Earth's and the Sun's rooms open on their views;
so does the guide's Center on Earth, the Moon held back (Dec 13, 13:42).

From the same section:
until Reset (Dec 13); a planet's line
its system, the moons a list chosen once and served, never worked out
at run time.

From One picture (wrong since Dec 18):
Center on Earth from the Solar System view draws no Sun
line (Tony, 2026-11-10: "leave it out"); `?exhibit=earth` does (L-578).

From A room's three views (rewritten: the planets' views, the frame and the controls):
`?exhibit=earth` and `?exhibit=sun` open on three served views, World,
Measured and Everything: what we see, measure and infer (L-578). The
body's `views` block in `data/objects_config.json` holds them, written
by `store_writer.add_views` and `restate_views`, never typed; a step
names shells by served key and guides by row key, and sits inside the
next. A view opens and Resets on the farthest thing it draws plus 20
percent; a shell ticked or Gone To in the Solar System room keeps 10
(Tony, Dec 9 and 10, 2026). A shared link keeps its rows, no view
pressed. A box's depth follows the step, save one whose numbers sit in
its sentences, whole at every depth. Center on and encounters open none.

From The Solar System room's drawer (wrong since Dec 17):
takes a body's
whole drawn orbit or path, by its reach along the widest axis, plus 20
percent; a shell whole, plus 10; no ceiling (L-558).

From Only two tools write the served config (added to):
member it may also remove; a number's own sentence (`hover_line`) is a
word a patch writes.

From Phone first (added to):
A SESSION THAT CHANGES THE PAGE READS THE WALKS

From A guide asks for one action (added to):
typed number. The steps, words, setting and sums are

From Design before code:
which of the body's features exist in the served entry today and which
must be added; what is Earth-specific (or Jupiter-specific) chrome, if
anything. Each round gets simpler. The Sun's arrival ruling (core
through outer corona, streamer belt in frame) is the shape of the
answer, not the answer.

From Phone first:
headless run here measures the mechanism; only the phone measures
legibility. Three of five things built in the week of 2026-09-05
changed after Tony's eyes saw them.

From The touch path is not the mouse path:
**A hover box keeps its pointer only when it fits to one side** (L-318).
Plotly's own box is off in every room since v1.28 (L-497); the rule is
in documentation/SKILL_HISTORIES.md, for a room that turns it back on.

From The touch path is not the mouse path:
**A 3D tap takes the nearest drawn point from EVERY trace.** gl-plot3d
picks the point nearest the finger within `pickRadius` (10 px, set in
`src/plots/gl3d/scene.js`) across all traces, and only afterwards does
scene.js drop a pick whose trace has hoverinfo `skip` -- so a shell's
text-less dots win over its one info marker. For a finger or a pen, in
either orientation (Tony's ruling of 2026-11-11, "Yes, any finger";
until then a portrait phone only), `sunTapPicking(gd)` makes text-less
traces draw nothing into the pick
buffer and widens the search to `SUN_PICK_RADIUS_PX` (22). It reaches
into `gd._fullLayout.scene._scene` (`glplot.pickRadius`, `glplot.update`,
each object's `drawPick`), is re-applied after every plot, and does
nothing if those are not where 2.35.2 keeps them. The desktop is
untouched: "the mouse pointer is fine enough to pick out the marker"
(Tony). (L-318 round 6; Tony: "always opens on first tap.")

From A shell trace carries its key:
A FRAME ELEMENT THE RENDERERS DRAW (v1.20, L-465) says so: every trace
of it carries `meta.frame_element: true` and no shell key. The Sun's
rotation axis is the first, drawn by `renderRotationAxis` in
`gallery/feature_renderers.js` from the orientation block's served
words (the period and tilt rows with their sentences, `words.axis`,
`words.not_animated`), first in the list so the drawer keeps it after
the body. Earth's guides are built by `gallery/earth_geometry.js` and
never pass through the renderers. `smoke_arrival.js` sets marked
traces aside from the stamp check and FAILS on one that carries a key,
because the arrival rule would then hide a guide that says it is
always drawn. A guide the renderers draw unmarked fails the stamp
check, as before.

From Adding an exhibit, step 4 (the Sun room has been measured since L-331):
and fails on a hover that still ends with the old sentence pointing at
   the i panel (since v1.27, L-494; until then it checked that each hover
   carried that pointer). It builds the Earth
   scene, Jupiter and Saturn; at b375cfe1 it does NOT build the Sun
   room, and four Sun hovers missed the move to the panel because of it
   (L-331). A checker passes on what it does not look at: when adding a
   room, add it to this suite before trusting its green.

From Logic that needs no browser lives in its own file:
ONE FLOOR OVER, a Tkinter tool: everything in
`tools/exhibit_store_editor.py` above the window class runs without Tk,
and its suite exercises it there.

From A feature's info link:
A redrawn feature keeps its link while the page still describes what is
drawn: the galactic tide kept Wikipedia's "Galactic tide" when it was
redrawn in the galaxy's plane (L-406). Choosing

From Logic that needs no browser lives in its own file:
Tony's ruling, 2026-09-18 (L-338). His reason first, because it is his:
to limit the growing size of `interactive.html`. The second reason is
that a check can then reach the logic as a FILE --
`documentation/smoke_arrival.js` used to test the arrival function by
cutting the text between two comment lines out of the page, which is a
check whose subject is a substring and which stops being true the moment
a comment line moves.

Moved here on 2026-12-22 (L-596), when 1.58 needed the room:
Earlier: 1.56 | 2026-12-15, with Anthropic's Claude Fable 5.2, at
palomas_orrery @ 1aedca5e and gallery @ d0831740. v1.56 (L-558): a
source's terms are kept; US spelling; "rotation period". 1.53 out.

From A feature's info link (the same day):
- A NASA page where one is SPECIFIC to the feature. A hub page about
  the Sun, the atmosphere or the solar system in general does not
  count.
- One exception, by his word: the corona shells take Wikipedia's "Solar
  corona", because NASA's only corona page is Space Place, written for
  children.
WHY A LINK AND NOT PROSE (Tony, 2026-08-30): paragraphs written for the
panel would be claims crossing to the website, where nothing scores
them again. A link moves that burden to NASA or Wikipedia, who maintain
the page. The words a room does serve -- `description`, `about`,
`note` -- follow the hover rule above, and any number in them carries
its source.

Moved here on 2026-12-22 (L-607), when 1.59 needed the room:
Earlier: 1.57 | 2026-12-21, with Anthropic's Claude Opus 5.6, at
palomas_orrery @ c2b08051 and gallery @ 80ab386f. v1.57 (L-558, L-593,
L-595, L-597): the planets' views, the controls, the short box.

Moved here on 2026-12-24 (L-588), when 1.60 needed the room:
Earlier: 1.58 | 2026-12-22, with Anthropic's Claude Opus 5.6, at
palomas_orrery @ e4591ae8 and gallery @ e59bbbc7. v1.58 (L-596): views
on a body with no surface; the list button's two ovals.

Moved here on 2026-12-24 (L-610), when 1.61 needed the room:
Earlier: 1.59 | 2026-12-22, with Anthropic's Claude Opus 5.6, at
palomas_orrery @ ae4aa96e and gallery @ 7a5247d3. v1.59 (L-607): Go To
is not a change, save to a moon or a shell.

## safe-file-editing

Source: project_instructions_v3_29.md Part 3 + Part 5 technical lessons;
v1.1 adds the delivery-format convention from a same-day incident (a
transactional patch silently never run; see Field Notes). v1.3 adds
Line Endings Are Not Content, earned when a patch aborted twice on a
CRLF working copy whose bytes were identical to the repo's. v1.4 adds
Fix In Passing, Report It, after a patch blocked itself on two Unicode
arrows that predated it by months, and Naming and Archiving a Patch
Script, an unstated convention 96 scripts deep that Tony had been
following alone. v1.5 adds Stamp What You Change (L-220), after Tony
observed that this project updates bodies more reliably than it updates
anchors, dates and module descriptions. v1.6 generalises that section to
every file type, because 1.5's only concrete example was a Python module
docstring and the rule's founding case was stale Markdown headers -- it
would not have fired on the files it was written for. v1.7 adds A Paste
Is An Unverified Transfer (L-223), which extends the delivery rule to
prose, markdown and ledger files -- every example in 1.6 was code, and
this project had been hand-editing a 579 KB ledger on that silence.
v1.8 (L-226) does two things, both from Tony's rulings of 2026-08-23.
It rescopes the Encoding Gate to say PROSE explicitly, because a
session read "delivered code" as excluding markdown and left 23
non-ASCII characters in a file it was already patching. And it adds
The Correction Does Not Travel, one scope out from Stamp What You
Change: that section governs the file the patch is editing, this one
governs the other files quoting the value it just changed.

Earlier: 1.12 | Cut from palomas_orrery @ 41c1ca7a (v1.12),
earlier @ 1fa413d9 (v1.11), ccd1ac96 (v1.10), bfa9de2f (v1.9),
earlier @ 6d12ecac (v1.8), d424c459 (v1.7), ef3bd13 (v1.6),
50438c6 (v1.5), a872205 (v1.4), 1ba20c3 (v1.3), 3398970 (v1.2),
bdaaa0c (v1.1) | October 4, 2026, with Anthropic's Claude Opus 5.5
(v1.12); August 29, 2026, with Anthropic's Claude Opus 5 (v1.11)
v1.12 (L-415) makes the skill agree with itself about line endings.
Fix In Passing listed "CRLF where the repo is LF" as a violation to
fix, while Line Endings Are Not Content and Compare Content, Not Bytes
told a patch to write each file back in the style it found. Tony asked
why a patch was leaving Windows line endings in place: "I thought the
rule was to convert to lf when found and report." The preserve rule's
reason -- that flipping the endings shows every line changed -- was
tested on 2026-10-04 and is false wherever the repo normalizes
(`* text=auto eol=lf`, both of this project's repos): a CRLF working
copy shows as modified with nothing inside it, and writing it LF clears
that mark. It holds only for a file whose COMMITTED copy is CRLF. So a
patch now writes LF and reports, except for those files.
v1.11 (L-315) adds A Guard Must Not Fence What a Generator Rewrites,
earned when three chained ledger patches all refused: each was
fingerprinted against the previous one's raw output, while every one of
them told the operator to run `ledger_index.py` next -- which rewrites
the zone they were hashing.
(Moved down 2026-11-22, when 1.15 made a fourth entry.)
Earlier: 1.13 | 2026-10-05, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 72e3b558. v1.13 (L-418) changes no rule. A contents
list now opens the skill, generated from its headings, and
skills_index.py --check fails if the two disagree. Version history
older than the two entries below moved to
documentation/SKILL_HISTORIES.md. Both because a plain read of a
long file shows its start and end and leaves out its middle, where
the rules are (Tony, 2026-10-05).
(Moved down 2026-12-09, when 1.16 made a fourth entry.)
Earlier: 1.14 | 2026-10-25, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 0c27f47a. v1.14 (L-471) adds A Delivered Patch Is
Final, three rules learned closing L-443's slice 1 on 2026-10-22: a
patch in Tony's folder is never replaced, and an addition goes in the
next numbered patch; one route per document, so a document a patch
writes is not also handed over to download; and a refusal says what to
do, while a file already holding exactly what the patch would write is
accepted, not refused.
(Moved down 2026-12-18, when 1.17 made a fourth entry.)

## orrery-coding-conventions

v1.6 (L-249) makes the angular step in Marker Separation for
Near-Equal Radii an OUTCOME rather than a fixed 20 degrees, with 20 and
10 recorded as the two worked cases. Earned when Earth's upper mantle
moved to its sourced radius and its cross vanished under the crust's.
Source: project_instructions_v3_29.md Part 3 + Part 5 technical lessons.
v1.4 adds Marker Separation for Near-Equal Radii to the Single Info
Marker Pattern, earned when the chromosphere moved to true scale and its
marker landed one pixel from the photosphere's; and Harvest the
Conventions You Find, which is how this skill grows.
v1.5 (L-227) adds Hover Line Width Is a Convention, Not an Accident,
found by Mode 5 when a tooltip ran off the viewport: a hover string had
been wrapped at 72 characters in the SOURCE with no `<br>` on the
lines, and rendered as one 378-character run. Canonical Text Format
already governed `\n` versus `<br>` and said nothing about width.

v1.2 adds the conventions earned in the L-156 Phase 2 Batch 1 cross-check
and the Fable shell-consistency audit (August 3-4, 2026): the
visualization-constant-vs-range convention, the Hill sphere documentation
standard (including the measured per-body state, which does NOT yet match
the intended convention), the canonical `\n` direction for module _info
strings, dual-pipeline detail added to the shell dispatch section, and
layer-chain gap handling. Two field notes added.

Moved here 2026-10-19 (L-385), when 1.11 made a fourth resident entry:

v1.8 (L-317) adds Two Standards for the Info Marker's Outline -- Tony's
Mode 5 ruling of May 28 and 29, 2026, which had lived only in the code
and in shell_configs.py comments -- and corrects the Single Info Marker
Pattern example, which still showed the size-6 white-border style that
create_info_marker's own docstring records as retired in May 2026.
Earned when the gallery drew every info marker red for two exhibit
rooms, because the rule a marker session loads was not in this skill.

Moved here 2026-10-26 (L-494), when 1.12 made a fourth resident entry:

Earlier: 1.9 | Cut from palomas_orrery @ d99d8db1 (v1.9),
earlier @ 1fa413d9 (v1.8), 04bba3ca (v1.7), 3faa72a0 (v1.6),
earlier @ 15741822 (v1.5), 86f529a (v1.4), 3398970 (v1.3) | 2026-09-16
v1.9 (L-331) adds Hover Text Is Written for the Visitor -- Tony's
standing rule of 2026-09-16, "In general we should avoid compressed
language in the hovertext." It was ruled over the gallery's hovers and
reaches the orrery's own next (L-321); a convention that is not in the
skill does not travel, and this is the skill a hover session loads.
Earlier: 1.10 | 2026-10-05, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 72e3b558. v1.10 (L-418) changes no rule. A contents
list now opens the skill, generated from its headings, and
skills_index.py --check fails if the two disagree. Version history
older than the two entries below moved to
documentation/SKILL_HISTORIES.md. Both because a plain read of a
long file shows its start and end and leaves out its middle, where
the rules are (Tony, 2026-10-05).

Earlier: 1.11 | 2026-10-19, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 6e0cfacd. v1.11 (L-385) adds The Opening View: every
view, still or animated, opens on the farthest thing drawn, shell or
orbit, plus 20 percent; the line toward the Sun counts only when
nothing else is drawn; the center body's rotation axis and dipole cone
end just past its farthest shell. Tony, 2026-10-18: "this should be
the rule for all rooms or system views." The ledger had said the rule
goes into this skill at its build. The file also gets its read plan,
and leaves skills_index.py's PLAN_NOT_YET list.
(Moved down 2026-11-23, when 1.14 made a fourth entry.)

From the Field Notes list of position consumers, its history line, moved
2026-11-23 at 1.14 to stay at the cap, word for word:
The old wording said "5 parallel pipelines in palomas_orrery.py",
  which put a cross-file count inside a single-file scope and hid them.

Earlier: 1.12 | 2026-10-26, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 8f4173c4. v1.12 (L-494) corrects one sentence, under
Hover Text Is Written for the Visitor: the website's hovers no longer
end with a pointer to the i panel. Tony chose option C that evening,
"remove the sentence everywhere and just add the banner"; a session
following the old sentence would have put the pointer back. The
orrery's own hovers keep theirs.
(Moved down 2026-11-27, when 1.15 made a fourth entry.)

Earlier: 1.13 | 2026-11-02, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 15dc8e34. v1.13 (L-505, L-507) corrects the Marker
Symbol Convention: the cross is for info markers alone, and a new x row
holds the coordinate ticks, the axes' scale marks and the ruler that
keys them (Tony, 2026-10-31: "X is simply a graphical marker with no
render significance"). A session following 1.12 would have drawn ticks
as crosses, which read as hover points. And it adds the ended mission's
marker: the spacecraft's open diamond, on its path's last point; the
symbol says what the thing is, the text box says when.
(Moved down 2026-11-28, when 1.16 made a fourth entry.)

Earlier: 1.14 | 2026-11-23, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 09f633c5. v1.14 (L-522, step 3): the list of position
consumers, under Field Notes, names six, the sixth the website's own
chain, since the protocol's Check All Parallel Pipelines now points
here for it. A session following 1.13 would have mapped five.
(Moved down 2026-12-02, when 1.17 made a fourth entry; L-558.)

Earlier: 1.15 | 2026-11-27, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 714f1699. v1.15 (L-560, a digit is earned): the
Hover Text au Convention writes the unit "au" and points to
provenance-discipline's display style, in force from the rule's build;
it no longer claims copies in the earth-system and gallery skills.
(Moved down 2026-12-02 with 1.14, the skill at its cap when 1.17 was written; L-558.)

Moved or replaced 2026-12-21 (1.18; L-558, L-596), each passage as it
stood, the skill at its cap of 726 lines:

From the version lines:
Skill version: 1.17 | 2026-12-02, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 5e98e13f. v1.17 (L-558): Hover Text Is Written for the
Visitor gains its reach, the packed clause and the test, as
interactive-exhibit 1.48 does. The 1.14 and 1.15 entries moved out.
Earlier: 1.16 | 2026-11-28, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ be1f9fca. v1.16 (L-560): the Hover Text au
Convention's pointer follows provenance-discipline 2.39: kilometres in
millions, the figures the rule earns, not "at most four" (Tony,
2026-11-28). The 1.13 entry moved.

From The Opening View (added to):
The center body's rotation axis and dipole cone end just past its
farthest shell (1.1 times it), never longer than their `half_len_frac`,
so their tips and hover markers sit inside the view (Tony,
2026-10-19). Other bodies keep their set length.

From The Opening View (two factors until 1.18):
Both factors are rendering settings: they

From Hover Text Is Written for the Visitor (the origin, and 1.18's paragraph in its place):
(Origin, 2026-09-16, L-331. Tony, on the Sun room's Galactic Tide hover,
which opened "DECLARED --" and closed "Not a measurement.": "declared
not measured means little to a visitor." Counted in the gallery's hovers
the same day: "served" in 14, "sourced", "drawing choice" and
"illustrative" in 5 each, capitalised labels in 4. The orrery's hovers
were not counted; they are where the rule reaches next.)

From Hover Line Width Is a Convention, Not an Accident:
(Origin, 2026-08-23, L-227. Tony hovered the streamer band during the
Mode 5 pass on L-224 and the tooltip ran off the viewport. The string
had been wrapped at 72 characters in the source with breaks only
between paragraphs; `streamer_belt_info`, forty lines up in the same
file, was correct. Nothing catches this but a person hovering it --
no checker reads rendered hover width, and the module compiles and
the trace builds either way. Tony's ruling, on adding it here: this
recurs from time to time rather than constantly, which is precisely
the kind of thing a person forgets and a written convention does not.)

From The Opening View:
(L-385. Found 2026-09-24 when Stage D's autoscale opened the Sun 62
solar radii wide on its 52-radii axis; Earth with low orbit alone
opened 200 Earth radii wide on a 100-radii fallback. Built
2026-10-19; Tony's look at the Sun and Earth: "perfect.")

From Single Info Marker Pattern:
it. (The size-6, white-border, opacity-0.9 pattern this example used to
show is the pre-May-2026 style the factory's docstring records as
retired; it was left standing here until 2026-09-11.)

## ledger-and-session-records

Sources: LEDGER_CONSOLIDATED.md header, ledger_index.py at HEAD, handoff
v28 (consolidation) and v29 (cleanup), food insecurity handoffs. v1.3
adds the Tony-action (do)/(decide) tag convention and its rollup rule,
surfaced during the L-163 build-prep session (July 24, 2026) when a
handoff's Tony-only to-do items were found scattered across its body
with no consistent tag, discovered only because a builder session
(Opus 5) had to hunt for them by reading the whole document. v1.4
rewrites the Codebase Tooling ROLE_MAP bullet for L-163 Phase 3: a new
module is classified by tagging its own docstring, not by hand-adding a
ROLE_MAP entry, because ROLE_MAP became a regenerated mirror that the
next module_atlas.py run overwrites. v1.7 adds Cluster the Tail by
Topic, Not by Age -- Tony's ruling of August 19, 2026, replacing a
by-age triage, after a measurement found 54 of 107 open items both
below RICE 3.0 and untouched for a month (L-215). v1.8 adds the
master plan to The Document Stack as a SEQUENCING authority rather
than a rung in the status ordering, with Tony's ruling that
bundling items to complete a planned step supersedes RICE order,
and extends the status rule from handoff-vs-manifest to any session
document contradicting a settled ledger decision (both L-221,
August 20, 2026). v1.9 (L-230) does two things to the Protocol and
Skills Change Log. It adds the FOURTH step to the binding rule -- a
skill bump also earns a protocol version-history entry, which is
Tony's observation of August 23, 2026 that three links of a
four-link chain were firing. And it corrects that section's own
opening claim, which still said the protocol's version history lives
in the ledger appendix five days after v3.41 replaced that appendix
with a pointer. v1.10 carries THREE changes from one session
(2026-09-06), which is itself the first of them. ONE SESSION, ONE BUMP
(L-296): a session does not ship two versions of one skill, so
everything it decides rides one version. The SECOND ANCHOR LINE for
relay partners with no resident layer (L-290), in the Anchor
Requirement section, with two forms and a read-back. And the master
plan restamps once per DESIGN BUILD (L-296) rather than at "key
junctures", which was not countable and so kept returning the judgment
to Tony. v1.11 (L-291) adds A Closing Item Re-homes Its Loose Ends:
before an item goes DONE, each thing its body records as not done gets
a home in an open item, or is struck with a reason. Three were found
riding inside closing items on 2026-09-10, one of them behind a pointer
to an item that never mentioned it. v1.12 (L-333, L-362; 2026-09-28,
with Anthropic's Claude Opus 5.5) changes The Document Stack: the master
plan is ONE document at two zooms, an executive summary and the body,
with the critical path inside the body as Section 5a, and the summary
is rewritten at every restamp. Its two companion files were retired
with the plan's v34. Tony's ruling of 2026-09-28: "i think we should
integrate these reports. the summary as an executive summary. the body
should keep its critical path section." The companions had restamped
with v19 and v20 and not with v21 through v33, because nothing tied
them to the plan's own cadence.

v1.13 (L-396; 2026-09-30, with Anthropic's Claude Opus 5.5) adds Where
We Are to The Document Stack: `documentation/WHERE_WE_ARE.md`, one page
written for Tony rather than for the work, rewritten in place inside
every session's ledger patch, with this session's changes marked and
the must-reads in italics. Tony, 2026-09-30: "i struggle to keep the
big picture. it's the old dilemma of loosing the forest for the trees."

The skill's v1.14 entry, moved here word for word on 2026-10-07 when
v1.17 made a fourth entry (L-422):
Earlier: 1.14 | Cut from palomas_orrery @ b3cfc780 (v1.14),
earlier @ 5db8bbe0 (v1.13), @ 2a7d26b9 (v1.12), @ 1ee1cc61 (v1.11), @ 50cbd2df (v1.10), @ 41c0b279 (v1.9), @ 3586970d (v1.8),
@ 434a712b (v1.7), @ 305b269 (v1.6), @ 3398970 (v1.5) | September 10,
2026, with Anthropic's Claude Opus 5
v1.14 (L-405; 2026-10-02, with Anthropic's Claude Opus 5.5) adds A Wrong
Sentence in a Skill: Bump Now, or Carry It, under the change log. A
session had to decide it for itself on 2026-10-01 (L-404); Tony's review
of 2026-10-02 sorted it as method, so the skill answers it now.

The skill's v1.15 entry, moved here word for word on 2026-10-08 when
v1.18 made a fourth entry (L-418):
Earlier: 1.15 | 2026-10-05, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 72e3b558. v1.15 (L-418) adds one paragraph under the change log, A skill
keeps three version entries, which writes down what this version does
to all six long skills. A contents list now opens the skill, generated from its headings, and
skills_index.py --check fails if the two disagree. Version history
older than the two entries below moved to
documentation/SKILL_HISTORIES.md. Both because a plain read of a
long file shows its start and end and leaves out its middle, where
the rules are (Tony, 2026-10-05).

The skill's v1.16 entry, moved here word for word on 2026-10-10 when
v1.19 made a fourth entry (L-395):
Earlier: 1.16 | 2026-10-05, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ d9f47a87. v1.16 (L-419) adds one rule under Where We
Are -- Tony's page: a patch checks a document Tony annotates (this
page, the handoffs, the ledger) only at the lines it edits, and a
rewrite of the page carries his notes into the handoff first. The
rule had lived only in one patch's code and was broken the same day.

The skill's v1.17 entry, moved here word for word on 2026-10-11 when
v1.20 made a fourth entry (L-421):
Earlier: 1.17 | 2026-10-07, with Anthropic's Claude Fable 5.1, at
palomas_orrery @ 8653ef1b. v1.17 (L-422) carries four of Tony's rulings
from one session. Under Where We Are -- Tony's page: the page's new
shape (each fact once; the box is the page; Settled; Signals), a
run-record zone at its end that no patch edits and that the close
reads from his timestamped copy, patches editing the page by section,
every ledger handle on the page carrying a short label, and the check
to build (date, and a cap of 130 lines above the marker). Under Ledger
Block Format: an item inside an ordered list needs no RICE score
(L-412). Under Where a File Goes: which repository a record goes to,
and that documentation/ stays flat.

The skill's v1.18 entry, moved here word for word on 2026-10-14 when
v1.21 made a fourth entry (L-442):
Earlier: 1.18 | 2026-10-08, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ b0b3df82. v1.18 (L-418) records two conventions the
provenance-discipline split brought in, under A skill keeps three
version entries: a file longer than one read opens with a read plan
that skills_index.py writes, and a skill's extra files live in its
references folder, each named in its SKILL.md. The Anchor Requirement
names provenance-cross-check for a review prompt carried to another
model.

The skill's v1.19 entry, moved here word for word on 2026-10-22 when
v1.22 made a fourth entry (L-469):
Earlier: 1.19 | 2026-10-10, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 32619f8d. v1.19 (L-395), on Tony's request: Tony's
Local Folders, under Where a File Goes, names the two repositories'
folders on his machine, so a session linked to it saves a patch where
he runs it. Tony, 2026-10-10: "palomas_orrery_for_github is the repo
folder."

The skill's v1.20 entry, moved here word for word on 2026-11-10 when
v1.23 made a fourth entry (L-522):
Earlier: 1.20 | 2026-10-11, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 1bbd9fe1. v1.20 (L-351, L-421), on Tony's request: every
handoff, brief and design record names his two local repository folders
in its header, beside the GitHub line, so a session linked to his
computer saves its patch where he runs it (Anchor Requirement, Handoff
Structure, Tony's Local Folders). Tony, 2026-10-10: "since we are using
cowork, the location of the local files should be included in the
handoff header along with the github info."

Earlier: 1.21 | 2026-10-14, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 9248845c. v1.21 (L-442) carries Tony's seven kinds of
document. The Document Stack is rewritten as the seven, each with when
it is read: strategy (the master plan), tactics (Where We Are and its
road), communication, logistics (the ledger), the field manual,
reference, and the work. Sequencing moves from the plan to the road on
Where We Are; the ledger keeps status. A table maps the Doc-Kind values
in use onto the seven. Riding this version: Where We Are's section and
the RICE bullet name the road as the order's home. Tony, 2026-10-13:
"master plan: strategic - where we are: tactical - handoffs: orders
and reports - ledger: logistics."
(Moved down 2026-11-23, when 1.24 made a fourth entry.)

From Protocol and Skills Change Log, moved 2026-11-23 at 1.24 (L-522),
when v4.0 ended the protocol entry for a skill bump, word for word:

**Step 3 is the one that stops firing** (Tony's observation,
2026-08-23). Steps 1, 2 and 4 are visible -- you are editing the file,
running the tool, making the commit. Step 3 is the only one with no
artifact prompting it, so it is the one that gets skipped, and the
manifest going current on its own DISGUISES the omission: the protocol
looks updated because half of it was. It is not a new rule --
`v3.35 (August 7, 2026): Updated skill safe-file-editing (v1.3).`
is a skill bump earning an entry on its own. It stopped firing, which
is harder to notice than a rule that never existed.

Detection for step 3 is designed and unbuilt (L-230): a
maintenance-suite checker that reports when a skill version changed
since the last run and the protocol version did not. It has to watch
the TRANSITION -- the naive form, asking whether each manifested
version appears somewhere in the written history, was measured on
2026-08-23 and reports 10 of 10 skills, which is a check nobody reads
twice.

This is the PREVENTION side. Detection is the resident protocol's
Stale Skill = Stop [CRITICAL] gate, which halts a session outright when a
loaded skill's version disagrees with the manifest row. Two layers because
prevention depends on remembering and detection does not: if the binding
rule is followed there is no window, and if it is missed the gate catches
it before any work is done on the wrong copy.

The reason is not tidiness. The protocol tells a session that finds a
skill-version mismatch to stop and reconcile, the same rule as a SHA
mismatch. A stale manifest therefore fires that alarm on every session
that loads the affected skill -- and an alarm that is always wrong is one
the reader learns to wave off, which is the state in which a REAL mismatch
stops registering. Bound to the commit, drift cannot exist at any pushed
SHA. (Earned: the manifest advertised 1.1/1.4 against an actual 1.2/1.6
for about three weeks, provenance-discipline having already gone stale a
version earlier -- Fable skills-layer review, Job 3 #8. `skills_index.py`
now prints what the manifest was advertising before it overwrites it, so
running the tool reports the drift instead of silently absorbing it.)

Moved here on 2026-11-25 (L-559), when 1.25 made a fourth entry. The
v1.22 entry:

Earlier: 1.22 | 2026-10-22, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ b995472a. v1.22 (L-469) gives Where We Are a DEFERRED
section, between Settled and Signals: one line per item waiting behind
the current work, its handle with its label, the date it was deferred
and what it waits behind; a line leaves when the item is picked up.
Tony, 2026-10-22, in the coordination session Claude Fable 5.1
recorded: "keep the deferred list prominent so we can come back to
it."

And the paragraph on the master plan that stood under The Document
Stack until 1.25, when the plan was archived, word for word:

**The master plan is not a rung in the round trip** (Tony's ruling,
2026-08-20, L-221). It is the STRATEGY (Tony's ruling of 2026-10-13,
L-442; until then this skill called it the ROADMAP): where the work goes
over months, not what is directly in front. It is ONE document at two
zooms (v1.12, Tony's ruling of 2026-09-28, L-333 and L-362): an
EXECUTIVE SUMMARY at the top, and the body, which keeps the shape of
the critical path as Section 5a. Its dated session history and its
lineage moved to `documentation/MASTER_PLAN_HISTORY.md` on 2026-10-14
(L-442), a dated record like the two retired companions. The summary is
REWRITTEN from the current state at every restamp, never carried
forward, so it cannot fall behind the body the way the two separate
companion files did: they restamped with v19 and v20 and then stood
still for a month while the plan reached v33. Those files,
`MASTER_PLAN_INTERACTIVE_GALLERY_SUMMARY.md` and
`MASTER_PLAN_CRITICAL_PATH_SUMMARY.md`, carry a retirement line and are
dated records. The plan restamps once per DESIGN BUILD; stepwise
updating is the ledger's job. That is Tony's ruling of 2026-09-06
(L-296), replacing "at key junctures": a juncture is not countable, so
the rule could not be applied without a judgment call every time, and
the call kept landing on Tony. A design build is countable. Versions
are REPLACED, not archived -- only the PROTOCOL keeps a versioned copy
per version -- and git holds the superseded bytes either way, which is
why the plan's own rolling stamp keeps three entries and simply drops
the fourth instead of pushing it down into a history file. That cadence
is not staleness to be corrected by restamping more often.
Earlier: 1.23 | 2026-11-10, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ ea43f2a1. v1.23 (L-522, document caps), under Where We
Are: the page's 130-line check is built, as the run's "Document caps"
row over `DOCUMENT_CAPS.md`, its date half left on L-396; and a turn's
close may add one line, "One final thought:", a concern nobody asked
for (Tony, 2026-11-10, 16:11: "Yes but at the 'where this leaves us'
part.").
(Moved down 2026-12-18, when 1.26 made a fourth entry.)

Earlier: 1.24 | 2026-11-23, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 09f633c5. v1.24 (L-522, step 3, the protocol's v4.0):
a skill bump makes no protocol entry, so the binding rule's four steps
are the version line, skills_index.py, the ledger note and one
commit; the gate it names is The Installed Skill Equals the
Repository's Copy. The run-record zone is not emptied by a close (Tony,
2026-10-28). The Anchor Requirement gains Gemini 4 Neon's folder of
copies and the commit lines below a request's divider.
(Moved down 2026-12-27, when 1.27 made a fourth entry.)

And the page's shape and its marks, as they stood under Where We Are
from 1.17 and 1.22 until 1.27 (L-396), word for word:

- A FIXED SHAPE that does not grow (v1.17 shape, L-422; Tony:
  "Confirmed"). EACH FACT APPEARS ONCE. In order: the header (the date,
  and the SHAs it was written at); the READ THIS FIRST box, which IS
  the page -- changed since you last read this, do next, needs you now;
  one line on the marks; THE ROAD, one numbered line per stage, the
  done stages folded into one line, marked [done], [NOW], [next],
  [later] or [goal]; SETTLED, one dated line per standing ruling from
  the last few sessions so a session does not re-raise it, each line
  leaving after a few weeks once it is habit; DEFERRED (v1.22, L-469;
  Tony, 2026-10-22: "keep the deferred list prominent so we can come
  back to it"), one line per item designed or recorded and waiting
  behind the current work, its handle with its label, the date it was
  deferred and what it waits behind, a line leaving when its item is
  picked up, the length cap unchanged; SIGNALS, three numbers
  READ FROM FILES when the page is written, never typed from memory --
  the last cache build and whether a rename needed a retry (gallery
  `data/cache_swap_log.jsonl`), the Tier-1 count on the files the push
  gate watches (`PROVENANCE_AUDIT.md`; until a tool prints the
  gate-path figure the line says so), and the page's own date against
  the ledger's newest note; WAITING ON YOU, split into at the next
  design talk, decisions one at a time, and not urgent in his order --
  the "now" half lives in the box; WHERE THE DETAILS ARE, last and
  short; then the marker and the run-record zone. The sections this
  replaced -- the goal, right now, the next three steps, six lines on
  the marks -- each repeated something the box or the road already
  said. About 110 lines above the marker; the check below holds it.
- ATTENTION MARKS, cleared and reset at every update so that they
  always mean "new since you last read this": **>> UPDATED THIS
  SESSION** beside a changed section's heading; "<< new this session"
  or "<< moved this session" beside a road stage; and *italics* on the
  must-reads -- the one next step, anything that needs Tony now, and
  the [NOW] stage. Tony: "attention is a human limitation."

Earlier: 1.25 | 2026-11-25, with Anthropic's Claude Fable 5.2, at
palomas_orrery @ de65fb87. v1.25 (L-559, the protocol's v4.1): the
master plan is archived, and STRATEGY, the first of the seven kinds of
document, is The Project, the protocol's first section (Tony,
2026-11-25, to that proposal: "approved"). The paragraph on the plan's
restamps moved to documentation/SKILL_HISTORIES.md.
(Moved down 2026-12-28, when 1.28 made a fourth entry.)

And what 1.28 replaced under Ledger Block Format (L-522), word for word:

- Body: context, decisions, constraints. Bullets are fine here.
**Tony:** async comments from Tony to the next session -- address before
building.
**Note:** or **Claude:** -- Claude's own annotations (proposed RICE
scores, verification results, corrections, open questions for Tony).
**Gap:** what remains to close the item.

- Capture on first mention: promote observations into the ledger
  immediately, even if no work happens yet. Floating items get lost.

A NOTE'S FIRST LINE IS ITS STAMP -- date,
  hour, kind of session, model, the commits read -- and the ledger
  takes no stamp at its top (Tony, Dec 18, 15:32: "A").

Cluster the Tail by Topic, Not by Age [QUALITY]

RICE Effort is not a property of an item. It is a property of an item
GIVEN what else is open. Scoring each one alone is what produces a
tail: by August 2026 this ledger held 107 open items, 54 of them both
below RICE 3.0 and untouched for over 30 days, and a score-ordered
board cannot distinguish "correctly deprioritized" from "dropped."

The move is not a scheduled cleanup event. It is a STEP inside every
job: when work is scheduled, sweep the open ledger for items whose
FILES the job already opens, and clear them in the same patch. Sitting
inside a file the job has already fingerprinted lowers Effort, raises
Confidence, and lets one patch carry reach neither item had alone.

**Cluster by FILES TOUCHED, not by keyword.** A keyword sweep for the
worksheet-builder topic returned 36 items including a comet-tail
animation, a food-insecurity track and a ring-colour audit -- shared
vocabulary, unrelated work. The file list a job already holds is the
version that survives being run twice.

Two findings from the first run, and both are the reason it is worth
doing:
- An item 69 days old at RICE 1.0 was ALREADY DONE. The work had been
  finished and nobody closed the entry, so it sat in the tail counted
  as debt. A tail nobody looks at cannot say which of its items are
  dead.
- A ruled ASCII violation sat in a file the session had already
  fingerprinted, opened and edited. The safe-file-editing sweep
  conditions all held. The count was printed by the patch's own
  encoding report and read past, because the item that gave it meaning
  was seventy rows down a list sorted by score.

(Tony's proposal, 2026-08-19, replacing a by-age triage Claude had
recommended. His reasoning is the rule: coordination raises Reach,
Impact and Confidence at the same time as it lowers Effort.)

Earlier: 1.26 | 2026-12-18, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ e5a81345. v1.26 (L-522, step 4, the ledger reduced;
Tony's rulings of Dec 18): closed items, the oldest notes of an item
over 300 lines and the ledger's old top stamps live in LEDGER_HISTORY.md
under the same handles; both files are searched together; a note's
first line is its stamp, and the ledger takes none at its top.
(Moved down 2026-12-28, when 1.29 made a fourth entry.)

And the origin of A Closing Item Re-homes Its Loose Ends, moved here the
same day to keep the skill under its cap, word for word:

(Origin, 2026-09-10, closing L-291 and L-303; Tony confirmed it as
method rather than a ruling. Three loose ends: Earth's rotation
period, recorded in L-291's body and pointed by its Gap and its
handoff at L-292, which never mentioned it; a planetocentric
`as_of_today` test inside L-168, closed the day before; and the
gallery editor's Copy carrying a card's pairing tag, inside L-303 --
which had already fired on the first Earth card, hiding it from the
desktop lobby, before anyone looked. L-311, L-237 and L-312 received
them.)

## gallery-cache-builder

v1.4 adds Recovery from a failed swap: discard and re-run -- Tony's
operational rule of 2026-08-19, after a nightly run wiped the served tree
and the ~30 quarantine directories turned out to be the same mechanism
printing harmlessly every night since July 21 (L-216).
v1.5 adds the rule the project did not have written down anywhere until
a config change reached the live site ahead of the cache and broke both
exhibit rooms: A CONFIG CHANGE IS NOT DEPLOYED UNTIL THE CACHE IS
REBUILT (L-336). It also corrects this skill's own claim that the failed
`staging -> live` rename was "one data point" -- there have been three,
the third on 2026-09-17 -- and writes down the hand routine Tony
actually uses now.
Earlier: 1.6 | Cut from tonyquintanilla.github.io @ a1a516cf (tools/gallery_cache_builder.py, tools/test_gallery_cache_builder_offline.py, documentation/check_cache_siblings.py, gallery_maintenance_run.py, .gitignore) and palomas_orrery @ ba94e80e (LEDGER_CONSOLIDATED.md L-216) | 2026-09-20, with Anthropic's Claude Opus 5
v1.6 records the build that stops a failed swap depending on a person
noticing (L-216): each rename is retried, a swap that still cannot finish
puts the previous generation back, and every run that reaches the swap
writes one line to `data/cache_swap_log.jsonl`, a tracked file outside the
generation. The count goes to FIVE occurrences, and pausing OneDrive did
not prevent the last two. It adds what Tony does before and after a hand
build, and it writes down two things that had lived only in code or only
in a ledger block: never `shutil.rmtree` anything in this tree, and judge
a conflict copy by what is inside it.
(Moved down 2026-10-14, when 1.9 made a fourth entry.)
Earlier: 1.8 | 2026-10-10, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ a6678b0f and gallery @ cb9038cc. v1.8 (L-216) retires
the hand routine's OneDrive pause, on Tony's word of 2026-10-10: "you
can remove the pause check from the daily run. the retry is
sufficient." A session following the old step would have told him to
pause. The skill also gets its read plan, at its next version as Tony
ruled on 2026-10-08 (L-418).
(Moved down 2026-10-15, when 1.10 made a fourth entry.)

Earlier: 1.9 | 2026-10-14, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 5cd63cce and gallery @ 4b2b660a. v1.9 (L-431 build 3,
with L-395's move) records two things the build changed. The builder
reads each object's period from the config and, where the period is
taken around the solar system's barycentre, also serves the elements
around it as "drawn_orbit", checked before the swap as #D (The Builder
Reads the Period's Centre). And the Daily Run is three steps: the
Horizons check left it for the orrery's maintenance run (The Daily
Run's Steps). A config change's exceptions now name the period too.
(Moved down 2026-10-17, when 1.11 made a fourth entry.)

Earlier: 1.7 | 2026-10-05, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 72e3b558. v1.7 (L-418) changes no rule. A contents
list now opens the skill, generated from its headings, and
skills_index.py --check fails if the two disagree. Version history
older than the two entries below moved to
documentation/SKILL_HISTORIES.md. Both because a plain read of a
long file shows its start and end and leaves out its middle, where
the rules are (Tony, 2026-10-05).
(Moved down 2026-10-25, when 1.12 made a fourth entry.)
Earlier: 1.10 | 2026-10-15, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 54c27d7f and gallery @ 95713f49. v1.10 (L-446, with
L-380 and L-388) records the Daily Run's new order. It is four steps:
the pulls from the orrery now run BEFORE the builder, so one Daily Run
carries today's export into the build. A pull that cannot reach the
orrery fails by name, its mirror does not run, and the Daily Run stops
before the builder: Tony's option A of 2026-10-15 (The Daily Run's
Steps).

Earlier: 1.11 | 2026-10-17, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ a73bc24a and gallery @ f49b3e69. v1.11 (L-449) records
the run records rule and its check. Every record is kept until the
cause of the losses of 2026-10-15 and 10-16 is found; then a deliberate
limit, its number set then, with each removal named (Tony, 2026-10-16).
The builder prints what its copy carried, and the Daily Run compares
the new cache's records with the replaced cache's after the builder and
stops on a loss, naming each record and its copy (Tony, 2026-10-17:
stop and name). See The Daily Run's Steps.
(Moved down 2026-10-29, when 1.14 made a fourth entry.)

Earlier: 1.12 | 2026-10-25, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 0c27f47a and gallery @ b1a4ce6c. v1.12 (L-443 build B,
L-461) adds A Spacecraft Is Fetched by Its Plan: the builder fetches each
spacecraft by the path plan the orrery makes, which the objects mirror
copies onto its entry -- JPL's whole span, the predicted part included,
each event's window at its own step and thinned at its own scale --
whole again when the plan is a new one; its as_of_today is today's
point; a re-fetch by a new plan is held out of the shrink gate by name.
And under The Daily Run's Steps, Tony's ruling of 2026-10-25 on L-461,
"stop. confirmed.": a pull that does not match the push is a failed
pull, and the Daily Run stops before the builder.
(Moved down 2026-10-31, when 1.15 made a fourth entry.)

Earlier: 1.13 | 2026-10-26, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 5398439 and gallery @ 9223cd1. v1.13 (L-443, slice 2,
build B part 2) adds to A Spacecraft Is Fetched by Its Plan that a
comet the orrery marks open_path is a path body too (is_path_body):
fetched by its plan, served positions and no elements, open_path
carried to the served entry, its trust measured from its positions, and
named and not fetched when it has no plan yet. Its plan's span is a year
before its perihelion to a year after today, not JPL's whole data.
(Moved down 2026-11-01, when 1.16 made a fourth entry.)
Earlier: 1.14 | 2026-10-29, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 571b9bf4 and gallery @ b55109f2. v1.14 (L-399, L-503)
records the builder's changes of 2026-10-29: each small body is served
`position_uncertainty`, JPL's own 3-sigma from the 2xr table, by a match
rule held to the body's own 3-sigma, floored at 1e-7 AU and capped at
1e-3 AU by the closest comet pieces, a refusal naming its numbers;
every JPL question is asked fresh (`HORIZONS_CACHE`) and why; and
`serve_drawings` serves a drawing named on a room's own row. Each fact
was read from the builder at b55109f2 before it was written.

Earlier: 1.15 | 2026-10-31, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ f4994ffc and gallery @ c1c578f5. v1.15 (L-485, with
L-461 and L-443) records that the builder runs unattended: every night
at 08:17 UTC on GitHub's computer, through `daily_run.py --night`, whose
gate carries the deletions-only guard this skill called designed and
not built. Operating mode, the routines that said "by hand", Layer 3,
the Validation stance and The Daily Run's Steps say so; a pull that
does not match the push has a second honest cause, not yet pulled.
Riding the bump, from L-443's and L-501's closes: a comet is drawn from
its elements of today; a new body the room draws from its elements
onboards on a Daily Run; a config change turns the Solar System figures
check red too; the orrery's orbit cache is written in text mode. And
from this session: the orrery's export marks a held body (L-485, the
hold), which the builder does not honour yet. Each fact was read from
the code at f4994ffc and c1c578f5 before it was written.
(Moved down 2026-11-05, when 1.18 made a fourth entry.)

Earlier: 1.16 | 2026-11-01, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 6a434ed8 and gallery @ b6574a0f. v1.16 (L-484, with
L-485) adds A Served Number That Changes on Purpose, the lesson of the
website's red nights of 2026-11-01: a number the orrery's export
changes on purpose is looked for in the website's CHECKS before the
push -- its acceptance lines and its hover fixture consume the export
as much as its renderers do -- and the brief for such a change names
the pins that move. And under The Daily Run's Steps, the night form:
GitHub's schedule is best-effort, so the morning pulls first and does
not wait for the run (Tony's ruling of 2026-11-01, 12:04 Chicago); the
orrery's night gains a second scheduled line at 11:17 UTC, the
website's waits for its next gallery session. Each fact was read from
the code at 6a434ed8 and b6574a0f before it was written.
(Moved down 2026-11-11, when 1.19 made a fourth entry.)

Operating mode's history paragraph, moved here word for word on
2026-11-11 (L-525, the skill at its cap of 944 lines):

The history, kept because it explains the gate. The Windows scheduled
task was disabled on 2026-08-10 (Tony: "It can't run without my machine
being on anyway and it's consistent with me being the only commit
authority"), after a scheduled run's failed swap was committed on
2026-07-24 by someone who did not know a build was running. The night on
GitHub's computer answers both reasons: it needs no machine of Tony's,
and its gate refuses exactly that commit.

The Cause, and What Is Still Open: its account of the first and the
last two occurrences, moved here word for word on 2026-11-11 (L-525,
the skill at its cap):

THE FIRST ONE WAS NOT CAUGHT. On 2026-07-24 a SCHEDULED run's swap failed
with nobody aware a build was in flight; the mass deletion was read as
routine cleanup and was committed and pushed, then reverted after the
fact. So the human check has not merely risked failing -- it failed once,
and retiring the schedule on 2026-08-10 is what made Tony present for the
four since. (The account is in the gallery repo, in the Origin paragraph
of `documentation/AS_BUILT_L173_numbering_fix.md` and the
`verify_promoted_data` docstring.)

THE LAST TWO HAPPENED WITH SYNCING PAUSED. Both 2026-09-20 failures came
with OneDrive paused, so pausing is not a reliable cure. Unconfirmed and
worth carrying: the two staging directories are 1 hour 57 minutes apart
and a pause lasts 2 hours, so the pause may have expired about when the
second run reached its swap. That is why step 1 of the routine above said
to note the time, until the pause was retired on 2026-10-10.

The section Recovery ordering, moved here word for word on 2026-11-11
(L-525, the skill at its cap):

## Recovery ordering (why L-114 mattered twice)

recover_incomplete_swap runs at build start. load_config reads the sibling
data/objects_config.json, so it no longer depends on the swap-managed directory
existing -- which is what used to deadlock: config-inside-the-swap-dir meant a
crash mid-swap left load_config unable to read the config before recovery could
restore the directory. Moving the config out (L-114) closed that; a crash
mid-swap now self-heals on the next run.

The 1.17 entry, moved here on 2026-11-19 (L-297), when 1.20 made a
fourth resident entry:

Earlier: 1.17 | 2026-11-02, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 15dc8e34 and gallery @ c77f87f6. v1.17 (L-507) adds, to
A Spacecraft Is Fetched by Its Plan, an ended mission's last day asked
for itself (fetch_path_last_day): the room puts an ended mission's
marker on the path's last served point, and the 7-day backbone can stop
up to six days short of the day the mission ended. And the plan's span
now ends on an ended mission's mission_end. Read from the gallery's
builder, with this session's edit, before it was written.
The size note from A Spacecraft Is Fetched by Its Plan and the
section Fetch facts proven live, moved here word for word on
2026-11-19 (L-297, the skill at its cap):

- SIZE: the first simulated build of 2026-10-25, on fake straight paths,
  served 68 KB of positions for the twelve; before the windows were
  thinned at their own scale it was about 1.7 MB. The real paths curve,
  so the first real build measures it.

## Fetch facts proven live (2026-07-11 gate)

- Periodic comets pin to a specific 900000XX record (Encke 90000091; Halley
  90000030 pattern). The short-designation trap and full rule live in
  horizons-orbital-mechanics.
- Spacecraft arcs: a coarse glide (fetch_step, ~7d) + daily densify inside
  curated event_windows (flybys) + douglas_peucker thinning of the GLIDE ONLY
  (windows are pinned, exempt). Voyager 1 verified: both windows fully daily,
  zero gaps; 49-year glide 2549 -> 29 points with a genuine 12-year straight
  segment. Refresh is overwrite-by-date on the forward window; the past is
  frozen.

Earlier: 1.18 | 2026-11-05, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ fb0a8dce and gallery @ 3660993e. v1.18 (L-507, more
voyages, with L-510's carried sentences). A Comet on an Open Path Is a
Path Body gains the mirror's side change across e = 1 and the offline
suite's comparison with the export by name, with a stand-in orbit for a
body newly drawn as one (gallery 3660993); the onboarding section says
a comet that changes side needs none. The mirror's INSERTED list gains
an ended mission's `mission_end`, `end_note` and `cutoff_note`, and An
Ended Mission's Last Day gains the case where the path stops before the
mission ended (Akatsuki, cut on the last day fitted to tracking). Read from the gallery's mirror, its suites and builder at
3660993e and this session's edits before it was written.
(Moved down 2026-11-22, when 1.21 made a fourth entry.)

Moved 2026-11-22 (L-541), to keep the skill at its cap, word for word:
- From A Spacecraft Is Fetched by Its Plan, the end of A COMET ON AN
  OPEN PATH IS A PATH BODY:
  Piece C of C/2025 K1 went to an
  orbit this way on 2026-11-05 (by hand that day, gallery e5352a86; the
  mirror does it since).
- From THE MORNING DOES NOT WAIT FOR THE NIGHT. Its last clause had
  gone out of date: the website's workflow carries the 12:17 line,
  read at gallery e6af10ea.
  On 2026-11-01 the website's 08:17 run
  started at 15:15 UTC, 6 h 58 min late, and the orrery's 07:17 run at
  14:17, 7 h 0 min late (6 h 22 min on 2026-10-31). A dropped night is
  caught the same day by a second scheduled line: the orrery's at 11:17
  UTC since 2026-11-01 (its `.github/workflows/nightly.yml`); the
  website's at 12:17 comes with its next gallery session, and until
  then its workflow carries the 08:17 line alone.
- From the end of The Daily Run's Steps:
The Horizons
check was its step 2 from 2026-10-10 to 2026-10-14 and moved into the
orrery's maintenance run beside the objects export (L-395; Tony,
2026-10-12: "the orrery stores and serves the data not the other way
around").
- The opening of A Served Number That Changes on Purpose:
Learned 2026-11-01 (v1.16, L-484, with L-485). The orrery's export
changed one served number on purpose -- Earth's inner Van Allen belt,
9,600 km to 10,000 km, by the export's rounding fix of 2026-10-31 --
and the website's night refused every cache built on it until a
gallery session moved two pins: the website's run 2 (by hand, 14:24
UTC) and run 3 (scheduled, 15:15 UTC) were red, "1 of 36 gating
checkers FAILED: Display figures", and committed nothing, as designed.
The renderers were right. Two of the website's CHECKS still held the
old number.
- The skill's last lines:
Origin: created for L-098 (Phase 1b) from Fable 5's 2026-07-12 Mode 7 review;
every code fact verified against gallery HEAD 8e060677 / orrery HEAD e83fe9ce
with Anthropic's Claude Opus 4.8.

Earlier: 1.19 | 2026-11-11, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 02183e4d and gallery @ 173d397a; built in gallery
db28733e. v1.19 (L-525, hold the bad data) adds A Body That Fails Its
Test Is Held. Riding it: the night's title, a new abort, Layer 1's
count, a wrong field note removed (interactive.html does read the served
cache), and three passages of history moved out to stay at the cap. Read
from the gallery's code with this session's edits before it was written.
(Moved down 2026-11-24, when 1.22 made a fourth entry; L-522.)

Earlier: 1.20 | 2026-11-19, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ a70d98c5 and gallery @ 56bc3fab. v1.20 (L-297, the
Lagrange points) adds A Lagrange Point Is Served as a Point, the fourth
serving shape. To stay at the cap, the 1.17 entry, Fetch facts proven
live and a size note of 2026-10-25 moved out. Read from L-297's notes
and the gallery's builder at 56bc3fab before it was written.
(Moved down 2026-11-24, when 1.23 made a fourth entry; L-553.)

Five passages moved here word for word on 2026-11-24 (L-553, the
skill at its cap of 728), each under the section it left:

Operating mode, the deletions-only guard's earlier state:

  machine. (Until 2026-10-31 this was a `pre-commit` hook "deliberately
  NOT built", relevant "if the builder ever runs unattended in any
  other form". It now does.)

The swap retries, its opening account:

Built 2026-09-20 (L-216), at gallery `a1a516cf`. Before it, a refused
`staging -> live` rename left the working copy with no served cache, a
change list that looked like total loss, and the run's own record stranded
inside a directory `.gitignore` hides. Whether anything bad happened next
depended on Tony reading that change list correctly.

The Cause, its count of occurrences:

FIVE OCCURRENCES: 2026-07-24, 2026-08-19, 2026-09-17, and TWICE on
2026-09-20. The exposure is established, not bad luck. The first was
not caught and was committed; the last two came with OneDrive paused,
so pausing is no cure. The account is in documentation/SKILL_HISTORIES.md.

The sibling report, the conflict copy's story (the rule kept in three lines):

JUDGE A CONFLICT COPY BY WHAT IS INSIDE IT, not by its name. One of those
four had been committed and published by accident and was described as 42
published files that serve nothing -- a count, from someone who had not
opened them. They turned out to be the ONLY copy of the run history for
2026-07-29 to 2026-09-04, 38 days the live cache's own records skip,
including the 2026-08-19 failure. Those 42 records now live at
`documentation/cache_run_history/` in the gallery repo, with a README
saying where they came from.

Never shutil.rmtree, the case of 2026-09-20 (the rule kept in three lines):

THIS APPLIES TO ANY CODE TOUCHING THE TREE, not only the builder. On
2026-09-20 a patch script moving 42 run records out of a conflict copy
called plain `shutil.rmtree` and failed exactly this way, after the
records had been copied and verified. Nothing was lost and the commit was
unaffected -- rmtree unlinks files before it removes directories, and it
failed at the rmdir of a folder it had just emptied -- but a second patch
was needed to finish. The fix already existed in `_rmtree_force` with the
reason in its docstring, and the session that wrote the patch had read
that function an hour earlier. Knowledge that lives only inside a function
does not fire; that is why it is in the skill now.

Earlier: 1.23 | 2026-11-24, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 2730048b and gallery @ d976d3db. v1.23 (L-553, one
body JPL does not answer no longer stops the night) adds five rules to
A Body That Fails Its Test Is Held and one to A Capture Craft's Box,
word for word from the coordinating session's go-ahead, one corrected
on its word ("and no loop's reach"). Riding it: Layer 1's count. Five
passages of history moved out to stay at the cap.
(Moved down 2026-11-25, when 1.24 made a fourth entry; L-533.)

Earlier: 1.21 | 2026-11-22, with Anthropic's Claude Fable 5.2, at
palomas_orrery @ 849bf462 and gallery @ e6af10ea. v1.21 (L-541, a
plan's clock; L-529, guided encounters) adds The Clock Block and Its
Witness and, under Sibling directory semantics, an encounter's package.
Riding it: the website's second night run exists. Written by the
coordinating session from the ledger and the builder at e6af10ea. The
1.18 entry and five passages of history moved out to stay at the cap.
(Moved down 2026-12-01, when 1.25 made a fourth entry; L-558.)

Earlier: 1.22 | 2026-11-24, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ eb90dff7 and gallery @ 727ebf79. v1.22 (L-522, the
skill's split; L-538, the orbiters' printed error): what the builder
and the Daily Run do moved whole to the gallery's
`CACHE_BUILDER_AS_BUILT.md`; eight sections keep their headings here,
with their rules. Adds A Capture Craft's Box Never Claims Less Than Its
Miss. Riding it, three sentences gone stale (`--commit`, Layer 1's
count, a field note's line numbers). The 1.19 entry moved out.
(Moved down 2026-12-02, when 1.26 made a fourth entry; L-567.)

Earlier: 1.24 | 2026-11-25, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 7b128d8f and gallery @ b2d9eaa6. v1.24 (L-533, every
path to its span's last day) widens one rule under A Spacecraft Is
Fetched by Its Plan from an ended mission to every path, word for word
from the coordinating session: "Every path's last served point is on
its span's last day, JPL's clock." The 1.23 entry moved out to stay at
the cap. Built in the gallery's builder the same day, not yet pushed.
(Moved down 2026-12-02 with 1.22, the skill at its cap when 1.26 was written; L-567.)

Earlier: 1.25 | 2026-12-01, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 00e6a459 and gallery @ 0c707645. v1.25 (L-558) adds
A BODY THE WEBSITE DOES NOT HOLD YET IS NAMED, NOT RED under The Daily
Run's Steps, Tony's ruling of Dec 1. The 1.21 entry moved out (cap).
(Moved down 2026-12-10, the skill at its cap when 1.27 was written; L-581.)

Earlier: 1.26 | 2026-12-02, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 5e98e13f and gallery @ 4483992a. v1.26 (L-557, L-567)
adds The Page's Own Miss, and Several Orbits a Day. The 1.22 and 1.24
entries moved out (cap).
(Moved down 2026-12-10, the skill at its cap when 1.28 was written; L-554.)

Earlier: 1.27 | 2026-12-10, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ ae57e8e and gallery @ f7b4ec2d. v1.27 (L-581) adds the
third hold trigger, positions not numbers. 1.25 moved out (cap).
(Moved down 2026-12-12, the skill at its cap when 1.29 was written; L-525.)

Earlier: 1.28 | 2026-12-10, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 8f83d82a and gallery @ dcda17c5. v1.28 (L-554): the
mirror removes and names a spacecraft's notes the export dropped.
1.26 moved out (cap).
(Moved down 2026-12-12, the skill at its cap when 1.29 was written; L-525.)

## horizons-orbital-mechanics

Earlier: 1.2 | 2026-10-10, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 32619f8d and gallery @ a7d1a542. v1.2 (L-395) adds
Checking an Entry Against JPL, what the Horizons check's build learned:
JPL's Lookup cannot see record numbers; a bare number also finds
asteroids and spacecraft, so an entry is found in three steps; JPL
re-solves a record in place; and a recent comet's record number can be
given to another comet. It corrects two lines under Small-Body Record
Pinning: Encke's pin now lives in the orrery's list, and what a pin
does not follow is a NEWER record, not a new solution.
(Moved down 2026-10-13, when 1.5 made a fourth entry.)

Earlier: 1.1 | Cut from palomas_orrery @ e83fe9ce | 2026-07-12
Source: project_instructions_v3_29.md Part 3 + Part 5 technical lessons.

Earlier: 1.3 | 2026-10-12, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 47815de2. v1.3 (L-401, L-431) adds what two builds
learned, in one version as both items asked: A Small Body's
Uncertainty Comes With Its Position (VEC_TABLE='2xr', which astroquery
0.4.11 cannot ask for or read, so a direct call read by column name);
A Period Depends on Its Centre (the two-centre test and its saved
choice); and the Small-Body Database's lookup of a pinned record by
the name Horizons gives it, under Small-Body Record Pinning.
(Moved down 2026-10-14, when 1.6 made a fourth entry.)

Earlier: 1.4 | 2026-10-12, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ c9722520. v1.4 (L-431, with L-401) adds The Drawn Orbit
Follows the Period's Centre, what L-431's second build learned: the
period record keeps Horizons' elements around its own centre, a
barycentre ellipse in a Sun-centred plot is moved to where the
barycentre is, found from the body's two element sets at one date, a
marker's date comes from the period of the drawn elements, and a date
stepped from a period carries that period's error.
(Moved down 2026-10-15, when 1.7 made a fourth entry.)

Earlier: 1.5 | 2026-10-13, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 400a9615. v1.5 (L-431) corrects one bullet of 1.4, by
Tony's ruling of 2026-10-13: an orbit drawn around the solar system's
barycentre gets no comparison with the stored mean elements. 1.4 said
the comparison stays Sun-centred; for a body as far out as Sedna that
mostly measures the Sun's own wobble. A second version in one session, as interactive-exhibit 1.14
was, because the ruling came after 1.4 was installed.
(Moved down 2026-10-15, when 1.8 made a fourth entry.)

Earlier: 1.6 | 2026-10-14, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 5cd63cce and gallery @ 4b2b660a. v1.6 (L-431 build 3,
with L-395's move) records where the Horizons check lives now and what
it compares, under Where the Check Lives, and What It Compares: it runs
in the orrery's maintenance run beside the objects export, asks JPL
only what is due, compares each fetched period with JPL's PR within the
period's own error, and re-reads each spacecraft's data sheet on the
same 30-day cycle. It corrects the line under Small-Body Record Pinning
that put the check in the website's Daily Run. It is the first version long enough
for more than one read, so it opens with its read plan (L-418).
(Moved down 2026-10-22, when 1.9 made a fourth entry.)

Earlier: 1.7 | 2026-10-15, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ ffd6c36a. v1.7 (L-444) adds one bullet under Where the
Check Lives, and What It Compares: period_fetch.py runs just before the
check and fetches, with plotting's own call and save, the period of
each served object that has none fetched, so the check compares it with
JPL the same day.
(Moved down 2026-10-24, when 1.10 made a fourth entry.)

Earlier: 1.8 | 2026-10-15, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 77245ea8. v1.8 (L-445) adds one bullet under A Period
Depends on Its Centre: a body's period may be asked of another target
than the body. Earth's, around the Sun, is asked of the Earth-Moon
barycentre, target 3; the record carries the target, and every reader
takes it from the record.
(Moved down 2026-10-25, when 1.11 made a fourth entry.)
Earlier: 1.9 | 2026-10-22, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ bfb6c474. v1.9 (L-443, with L-470) adds Which Record
Serves a Body: around the Sun a body with a helio_id is asked by it, in
every reader; a TNO's small-body record is JPL's "integrated barycenter";
a pinned comet is re-pinned to its newest record on Tony's word; JPL's
exact name is read for each entry before it is served; an orbit JPL
classes as open is not drawn as an ellipse; and a name on a skip list
says which record failed around which centre, and is tested before it
comes off (Tony, 2026-10-22: "some idiosyncrasies in Horizons are
addressed with specific record numbers, which can change").
Earlier: 1.10 | 2026-10-24, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 206f96c9. v1.10 (L-443, slice 2) adds How a Path's
Events Are Found, the method path_plan.py was built on: an event is a
nearest approach inside the body's Hill sphere, from JPL's own GM, that
needs finer steps than the weekly backbone by the orrery's curvature
rule; found from daily positions around the Sun, then to the minute in
two passes; its window and step by spacecraft_encounters' own rule; made
again on a 30-day cycle with the past carried. The Hill sphere was not
in the design record: without it the first offline run took nearest
approaches tens of millions of km from Mercury and the Moon for events.
Earlier: 1.11 | 2026-10-25, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 0c27f47a. v1.11 (L-443 build B, with L-470) adds the
orbiter rule to How a Path's Events Are Found, by Tony's ruling of
2026-10-24 ("yes that would work well"): the days a path spends inside
one body's Hill sphere form a stretch; one nearest approach in it is a
flyby, more than one a capture, whose first and last nearest approaches
are the events, and a capture running to the end of JPL's data is an
arrival with no departure; passes of the Sun stay events; the rule is
among a plan's inputs. Also: a long JPL run prints as it goes, saves as
it goes and keeps under the maintenance run's 15 minutes; the twelve
are keyed, so KEYING loses its preview. And two rules from C/2025 K1 to
Which Record Serves a Body: a comet whose designation also matches its
own pieces is asked by JPL's permanent number for it; a path cache keyed
by name does not notice a new record.
Earlier: 1.12 | 2026-10-26, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 5398439. v1.12 (L-443, slice 2, build B part 2) adds A
Comet on an Open Path to How a Path's Events Are Found: a comet marked
open_path is planned by Tony's span ruling of 2026-10-24, from a year
before its perihelion to a year after today, inside JPL's data; its
record's TP, read from its data sheet in either of JPL's two forms, only
places the first ask; the perihelion is found in JPL's daily positions
and refined to the minute, and is the plan's one event. Comets are not
among the bodies the spacecraft plans search, so keying them did not
remake those. And to Where the Check Lives: an entry asked by a
designation that is JPL's number is looked for in the small-body index
by that number, and a path serves no period to confirm.
Earlier: 1.13 | 2026-10-29, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 571b9bf4 and gallery @ b55109f2. v1.13 (L-504, L-399,
L-484) adds The Clock Is Read as UTC: one reading in utc_clock.py,
plain UTC datetimes, stamps that say their zone and a reader for both
forms. Under Query Mechanics, astroquery's week of saved answers and
what each instrument does about them: both ask fresh, by one switch
each. Under A Small Body's Uncertainty, the website's 2xr is a second
question held to the served point within the body's own uncertainty,
and an answer whose column reads "n.a." is JPL stating none. Under A
Period Depends on Its Centre, Pluto's period is asked of the
Pluto-Charon barycentre (Tony, 2026-10-29: "Centre of mass"). Each
fact was read from the code at 571b9bf4 and b55109f2, and JPL's
answers fetched, before it was written.
Earlier: 1.14 | 2026-11-02, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 15dc8e34. v1.14 (L-507) adds An Ended Mission Ends on
Its mission_end to How a Path's Events Are Found: JPL's last day is not
always the mission's (Galileo's runs nine days past its impact, on a
path leaving Jupiter as if it never hit), so an ended mission's entry
carries the day NASA's page says it ended, the path plan asks the path
to that day and no further, and the field is among a plan's inputs only
where it is set. Tony's ruling of 2026-11-02, "Yes stop at impact".
Read from path_plan.py and JPL's answers of 2026-11-02 before it was
written.

Earlier: 1.15 | 2026-11-03, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 81fa7b8a and gallery @ 3a211a8c. v1.15 (L-476) adds A
Plan Draws a Path Only Around the Sun to How a Path's Events Are Found:
the orrery's plot now draws a planned path by its plan
(path_drawing.py), the website's method point for point, solid to today
and dashed after, and around any other centre both instruments draw it
as before (Tony, 2026-11-03: "yes and the orrery and the website should
both follow this"). A plan's inputs carry the day its path is asked
from and no typed end, since planned entries no longer carry one. Read
from path_plan.py, path_drawing.py and the website's builder at
3a211a8c, and Galileo drawn from JPL on 2026-11-03, before it was
written.
(Moved down 2026-11-05, when 1.18 made a fourth entry.)

Earlier: 1.16 | 2026-11-04, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ eab623f5 and gallery @ 5abca2c6. v1.16 (L-510, part 1)
adds A Small Body Is Drawn by Its Database e: a small body is drawn as a
path when its orbit solution's e in JPL's Small-Body Database is at or
above 1, and as an orbit below it (path_or_orbit.py), the e refreshed by
the period fetch every 30 days; the typed object_type and the retired
open_path no longer decide it (Tony, 2026-11-04: "Use the e that JPL
classes by"). A Comet on an Open Path is chosen so, and piece C of
C/2025 K1 is an orbit since. And the sentence carried on L-485: the
orrery's drawing of a plan keeps the website's daily tail and leaves out
only its last-day pair. Read from the code built that day and JPL's
answers of 2026-11-04 before it was written.
(Moved down 2026-11-18, when 1.19 made a fourth entry.)

Moved 2026-11-18 (L-533) from How a Path's Events Are Found, to keep
the skill at its cap, word for word:
- From AN ENDED MISSION ENDS ON ITS mission_end: "Galileo and Cassini
  (2017-09-15, JPL's last day the same) were the first, planned
  2026-11-03: Galileo flies past Venus (1990-02-10) and Earth twice
  (1990-12-08, 1992-12-08) and arrives at Jupiter (1995-12-07), staying;
  Cassini flies past Venus twice, Earth (1999-08-18) and Jupiter
  (2000-12-30, 9.8 million km) and arrives at Saturn (2004-07-01),
  staying."
- From KEYING: "The twelve were keyed on 2026-10-25 (orrery
  patch_L443_13), and the temporary --preview flag that planned them
  by name before then went with it; that patch carried each preview
  plan made by the orbiter rule into data/path_plans.json under its
  new key, so no second half-hour run was needed."

Earlier: 1.17 | 2026-11-04, evening, with Anthropic's Claude Opus
5.5, at palomas_orrery @ 79018c0c and gallery @ 5abca2c6. v1.17 (L-512,
part 1 and slice a's part A1). The orrery's plot decides path or orbit
from the e of a body's typed elements when JPL's database has no record,
and says so (A Named Failure, below). data/orbit_paths.json is retired
(Tony's ruling 0 of 2026-11-04: "a heavy file that is wrong and nobody
reads is a bad breadcrumb leading nowhere"), so the L-470 paragraph no
longer sends a session to compare saved paths there, and the skip lists
are five. Under Query Mechanics: every astroquery call in the repository
now asks fresh, checked on Python's parser (test_orbit_cache.
TestFreshCalls), where nine had not. Read from the code at 79018c0c and
the session's own edits before it was written.
(Moved down 2026-11-22, when 1.20 made a fourth entry.)

Moved 2026-11-22 (L-539), to keep the skill at its cap, word for word:
- From Which Record Serves a Body, AN OPEN ORBIT IS NOT AN ELLIPSE:
  Piece C of C/2025 K1, e 0.999994 and class COM,
  is served as an orbit by the orrery since 2026-11-04, and drawn as one
  by the website since 2026-11-05 (gallery e5352a86, L-510, its entry
  made Hale-Bopp's: availability analytic, frame heliocentric); since
  gallery 3660993 the objects mirror makes such a change by itself. The
  open difference L-484 (the two agree) carried for it is closed by that
  (v1.18; it had said "an open difference on L-484").
- From A SKIP NAMES WHAT FAILED, two passages:
  A sixth, SKIP_HORIZONS_TRAJECTORY, guarded
  only the saved-path file's writer and went with it (L-512, 2026-11-04).
  Gonggong (id 920225088, its body-centre
  record; helio_id 2007 OR10) was on all six from 2026-02-04 (commit
  c60572d) with no such comment, and came off every list on 2026-10-23
  (L-470): no failure on record. The lists' own comment speaks only for
  the moons.
- From A STORE KEYED BY NAME DOES NOT NOTICE A NEW RECORD:
  The orrery's path cache, data/orbit_paths.json on Tony's machine, was
  keyed by name and centre, so when an entry's id changed, a path saved
  under the old id was still served under the name (the C/2025 K1 patch
  compared it and found it was the comet, within 0.024 AU of piece B on
  320 dates). That file is retired since 2026-11-04 (L-512, ruling 0):
  nothing in the app reads or writes it, and it filed JPL's points under
  evenly spread dates, up to a month from JPL's own. So after an id
  change there is no saved path to compare.
- The opening of Where the Check Lives, and What It Compares:
Moved 2026-10-14 from the website's Daily Run into the orrery (Tony,
2026-10-12: "the orrery stores and serves the data not the other way
around"). The move's brief is
documentation/HANDOFF_L395_horizons_check_move_brief_20261012.md; the
build's record, documentation/HANDOFF_L431_build3_website_20261014.md.
- Its last bullet:
- The thirteen identity confirmations of 2026-10-10 were carried over
  with their dates, so the move asked JPL nothing. The offline tests run
  on JPL's recorded answers,
  `documentation/worksheets/horizons_answers_L395.json`. Its identity
  answers are JPL's own; its elements and data-sheet answers were
  written in JPL's format by the build, which could not reach JPL, and
  the file says so for each, so the first live run is the real test of
  the parsing. The same file freezes the inputs the test runs on (the
  three cache entries, the carried confirmations, the seeded sheets):
  a test that read the live records would fail on the day the check
  first worked.
- Corrected in 1.20, as it stood, from A TNO'S SMALL-BODY RECORD IS THE
  PAIR'S CENTRE:
  The system-barycentre numbers for
  Orcus (20090482) and Patroclus (20000617) are found in BOTH of JPL's
  indexes, which the Horizons check reads as a wrong id_type (Checking
  an Entry Against JPL, below); the small-body records 2004 DW and
  A906 UL are found in one. Whether the drawing says "shared centre" is
  the barycenter rule's, in orrery-coding-conventions.

Earlier: 1.18 | 2026-11-05, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ fb0a8dce and gallery @ 3660993e. v1.18 (L-507, more
voyages, with L-510's carried sentence). An Ended Mission Ends on Its
mission_end takes the AGENCY'S own page (NASA, ESA, JAXA), and gains
Tony's rulings of 2026-11-05: a craft that flew on stops on the day
its mission ended and carries an end_note saying it still flies; a
mission that ended after JPL's data stops prints the agency's day; a
page with several dates takes the last day anyone heard from the craft;
and JPL's last weeks are read before its last day is trusted, a path
cut on the last day JPL's solution is fitted to tracking (path_cutoff,
Akatsuki 2024-04-26). A Capture's Passes of
the Sun Are Its Loops, new under How a Path's Events Are Found
(riding_passes): Akatsuki's 289 passes made by its loops around Venus
are not events. And AN OPEN ORBIT IS NOT AN ELLIPSE says piece C's
website drawing follows the orrery's since 2026-11-05, closing what it
called an open difference on L-484. Read from path_plan.py, the
export and the plans made on 2026-11-05 before it was written.
(Moved down 2026-11-25, when 1.21 made a fourth entry, L-554; the
skill at its cap of 904 lines.)

Earlier: 1.20 | 2026-11-22, with Anthropic's Claude Fable 5.2, at
palomas_orrery @ 849bf462 and gallery @ e6af10ea. v1.20 (L-539, every
entry checked; L-541, a plan's clock). Where the Check Lives gains the
entries the website does not serve (horizons_unserved.py); The Clock Is
Read as UTC gains JPL's dates on JPL's clock. Three corrections: two
barycentre numbers, a sixth skip list, astroquery's fall-through. From
the ledger and the code at 849bf462; the 1.17 entry and five passages
moved out.
(Moved down 2026-12-01, when 1.22 made a fourth entry, L-536; the
skill at its cap of 904 lines.)

Earlier: 1.19 | 2026-11-18, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 00c89ef0 and gallery @ 1d3090bc. v1.19 (L-533,
ESCAPADE's path) adds THE LOITER under How a Path's Events Are Found,
Tony's ruling of 2026-11-18 with his tightening: months within twice
Earth's Hill sphere are one event at a Lagrange point, ending at the
flyby that ends them; inside, a pass of Earth is that flyby only when
the path leaves within 15 days. Read from path_plan.py and ESCAPADE's
plans made that day before it was written.
(Moved down 2026-12-01, when 1.22 made a fourth entry, L-536; the
skill at its cap of 904 lines.)

Earlier: 1.21 | 2026-11-25, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 65945090 and gallery @ 972b4a93. v1.21 (L-554, a cut
path): An Ended Mission Ends on Its mission_end gains one line, Tony's
ruling of 2026-11-25 as accepted by the go-ahead: a cut on a craft still
flying is at JPL's fit date, with its path file (cutoff_file), and the
night says when either changes. The 1.18 entry moved out. Read from
horizons_check.py and the entry as built that day.
(Moved down 2026-12-01, afternoon, when 1.22 gained Tony's fixes of
15:20, L-536; the skill at its cap of 904 lines.)

Earlier: 1.22 | 2026-12-01, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 664d2cb9 and gallery @ 0c707645. v1.22 (L-536): A
Moon's Period Is the Time Once Around, new, Tony's rulings of Dec 1,
09:33 and 15:20 (its plane, its digits, one formatter), as built that
day; the 1.19, 1.20 and 1.21 entries moved out.
(Moved down 2026-12-04, when 1.23 was written, L-536.)

Earlier: 1.23 | 2026-12-04, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 03bed0c1. v1.23 (L-536, L-558, Saturn's fold Part 4):
a moon's once-around period prints at most three figures, for the
visitor (Tony, Dec 4, "Yes"), under A Moon's Period Is the Time Once
Around, THE DIGITS, as built that day; the 1.22 entry moved out.
(Moved down 2026-12-07, when 1.24 was written, L-558, Pluto's fold;
the skill at its cap of 904 lines. 1.24 also shortened the skill's
list of the dates entries were moved here to a span, since each entry
here carries its own.)

Earlier: 1.24 | 2026-12-07, with Anthropic's Claude Opus 5.5, at
palomas_orrery @ 041cce50. v1.24 (L-558 Pluto's fold, L-536, L-564):
three figures is a moon's fallback, not a ceiling; Pluto's period and
moons are taken around its barycentre (period_centre '@9'); a planet
and its barycentre are asked as a pair from one file; 1.23 moved out.
(Moved down 2026-12-10, when 1.25 was written, L-554; the skill at its
cap of 904 lines.)

## earth-system-pipeline

Moved here 2026-11-14, when 1.3 (L-001) was applied on Tony's word
(Nov 14, 20:04, "Yes I approve"), to keep the skill at its cap of 199
lines. Word for word as they stood in the skill at palomas_orrery @
5779e1f0; only "Skill version:" reads "Earlier:", and the section's
heading sits one level down.

Earlier: 1.2 | 2026-10-02, with Anthropic's Claude Opus 5.5, from
palomas_orrery @ 94ff6c68. v1.2 (L-407) changes no rule: the header's
description is put in quotes, because it holds ": " ("displacement):
the restraint discipline"), which YAML refuses unquoted, so a reinstall
in Settings would have been refused. Found by the header check
skills_index.py gained the same day.
Earlier: 1.1 | Cut from palomas_orrery @ e83fe9ce | 2026-07-12
Sources: earth_system_generator.py, earth_system_common.py,
food_insecurity_generator.py, scenarios_* at HEAD; western heatwave handoff
v9; food insecurity design + build handoffs v2.

The section below was in the skill until 1.3. Each line is still held
by the master it names.

### Shared Conventions (duplicated here deliberately; masters elsewhere)

- Credit line on substantive edits: "Module updated: [Month Year] with
  Anthropic's Claude [model]" (master: orrery-coding-conventions).
- ASCII-only / LF for all Python deliverables (master: safe-file-editing).
- Distance hover text includes AU alongside km where distances appear
  (master: orrery-coding-conventions).
- Provenance: Tier-1 = 0 before push; composed text sourced at the
  construction site (master: provenance-discipline).

Moved here 2026-12-30, when 1.4 (L-070, L-001) was written, to keep the
skill at its cap of 199 lines. Word for word as they stood in the skill at
palomas_orrery @ f520aec6; the section's heading sits one level down. THESE
RULES STILL HOLD: they are for a heat layer of an event still going on, and
for the briefing and encyclopedia cards, and are read when one is built.

From Data Sources and Fetch Discipline:

- Three-tier fetch for developing scenarios, each tier for a different
  failure: CSV cache -> CDS API -> synthetic fallback (always works).
- Climatology (30 years x 24 h x grid) is the one-time cost, cached per day.
- Grid expansion requires CACHE INVALIDATION: delete the affected cached
  CSV / raw NC / climatology NC before re-run, or the three-tier fetch
  serves stale small-grid data. Earlier snapshots keep their own grids.

### Developing (Ongoing) Scenarios

Historical scenarios are static; developing ones accumulate:
date-parameterized SNAPSHOT_CONFIGS drive extent, grid and CSI per frozen
snapshot; RECORD_STATIONS' first_date gating adds stations as the event
progresses. Mark them provisional (the Western Heatwave convention); fetch
peak values at build time, never recall them; start the grid focused and
expand as the event reveals itself.

From Layer Semantics:

- Overlapping pins tell the story -- a station breaking its own record
  three times in a week IS the narrative. spike_stride is grid-density
  dependent; confirmed-observation scenarios use station pins instead.
- HTML briefing text feeds the Plotly teaser (HTML) and the matplotlib
  intel card (plain text): strip tags AT THE ENGINE, <br> to double
  newlines first; never dual text per scenario. Mobile briefing: title +
  first paragraph, with a mobile_briefing override key.
- Briefing (the annotation: short, visual) and encyclopedia (the "i"
  card: deep, scrollable) are separate builders and keys. Organize by
  planetary boundaries, accumulating across snapshots. The encyclopedia
  owns the narrative: attribution science ("data preservation is climate
  action"), mechanism right (blocking is natural; magnitude is
  anthropogenic -- climate change raises the floor, not the pattern).

Moved here 2026-12-31, when 1.5 (L-001, L-070) was written, to keep the
skill at its cap of 199 lines. Word for word as they stood in the skill at
palomas_orrery @ f592d3b0. THESE RULES STILL HOLD: they are for a heat layer.

From Layer Semantics:

- Anomaly vs absolute: contour shows anomaly (the event's spatial
  pattern); station pins show absolute temperature (what people
  experienced). Both are needed; they answer different questions.
- Anomaly vs records are complementary: the field says "abnormally hot
  everywhere"; the pins say "these places exceeded anything measured."

From Field Notes:

- simplekml newpoint() makes pins (polystyle ignored); use newpolygon()
  for 3D extrusions.
- The contour colormap and the legend bands come from the same ramp.
- clampToGround for station pins; pin labels show absolute temperature.

From Data Sources and Fetch Discipline:

- Open-Meteo ERA5 archive serves the heatwave scenarios' fetch
  (fetch_era5_heatwave, persistent JSON cache in data/).

## gallery-pipeline

Moved here on 2026-12-28 (L-615, L-312), when 1.4 added the front page's
cards and the skill stood at its cap. The version lines as 1.3 had them:

Skill version: 1.3 | 2026-11-21, with Anthropic's Claude Fable 5.2, at
tonyquintanilla.github.io @ 828362fd and palomas_orrery @ bd70f584.
v1.3 (L-540; L-529) adds The Editor's Cards. To stay at the cap, Shared
Conventions and seven field notes moved out (SKILL_HISTORIES.md).
Earlier: 1.2 | Cut from tonyquintanilla.github.io @ 89c8bf30 (code)
and palomas_orrery @ b29ad3f8 (context) | July 12, 2026

Two rendering facts:

- 2D zoom = axis range relayout; 3D zoom = synthetic WheelEvent to the
  WebGL canvas (gl-plot3d's camera object is read-only; relayout of
  scene.camera.eye clips in orthographic projection). 3D zoom RESET is
  not possible (projection matrix below API level) -- orientation and pan
  reset work.
- iOS home-screen bookmarks cache separately from Safari; delete and
  re-add for persistent staleness.

Its last field note:

- DEFAULT_CONFIG changes have wide blast radius: every path seeded from
  it (startup, Reset Defaults, presets, raw load) -- Studio exports are
  unaffected because saved _studio_config states override defaults.

Moved here on 2026-11-21 (L-540, L-529), when 1.3 added The Editor's
Cards and the skill stood at its cap. Shared Conventions, each line
held by its master:

## Shared Conventions (duplicated deliberately; masters elsewhere)

- Credit line on substantive edits (master: orrery-coding-conventions).
- ASCII/LF for Python deliverables (master: safe-file-editing).
- Distance hover text includes AU alongside km (master:
  orrery-coding-conventions); Studio's km-suffix title gate keeps
  exact-km / M-km tiers inside the gate with a range-auto fallback.

Seven field notes:

- JS: JSON.stringify(undefined).substring() crashes; guard with || ''.
- position: fixed escapes CSS containment; position: absolute stays
  inside the parent.
- Plotly.js native touch works on mobile without custom code.
- D-pad pan arrows: 2D uses Plotly.relayout on axis ranges; 3D shifts
  camera eye/center.
- Presets must preserve scenario-specific settings (KMZ link, custom
  title) -- presets set general layout only.
- Animated plots: strip_hidden_traces requires frame trace-index
  remapping, or stripped portrait exports animate the wrong traces.
- social_media_export.py is mostly superseded by Studio; its
  _parse_hover_html() survives as a shared utility.

## gallery-assembler

Moved here on 2026-11-22 (L-541), when 1.5 added One seam between the
visitor's clock and JPL's and the skill stood at its cap. The v1.2
entry:

v1.2 (L-279) adds Mode 5 as Measurement and the Plotly event-handler
field note, both earned by the 2026-09-02 Sun exhibit hang: eight reads
to attribute a two-line bug, and three wrong readings on the way, every
one of them from inferring the test conditions instead of stating them.
(Moved down 2026-11-22, when 1.5 made a fourth entry.)

Five passages, word for word. The first three had gone out of date:
Encke is in celestial_objects.py since 2026-10-10 (L-395), the two
docstrings were corrected, and moons are drawn in the root since
2026-11-10 (L-515).
- From The boundary this skill exists to protect, after the Rule:
(Encke is the known exception -- in objects_config.json for
M1/M2 testing ahead of the orrery; confirmed absent from
celestial_objects.py as of July 20, 2026. Closing that gap doubles as a
live test of the porting pipeline.)
- From The three core modules, cache_reader.py:
(Known stale docs: cache_reader.py AND resolver.py both still say
served_window is "currently null at HEAD... tracked with F1" -- pre-M2,
no longer true; fix next time you're in that file.)
- From Layered gate, distinct from gallery-cache-builder's:
Pluto/Charon and Moon/Io/Titan are both, as of July 20 2026, in the state of
"data plumbing partially tested, render never attempted."
- From Field note: never mutate a plot from inside a Plotly event
  handler:
Two hypotheses died before this one was found, and both are worth
keeping because neither was unreasonable. Hover hit-testing was blamed
first -- `Plotly.Fx.unhover` was tested directly and changed nothing.
Trace size was blamed second, on the ~65,000 argument limit -- the
largest trace in that scene is 4,332 points and the one that hung is 400.
- The last line of Field note: a plotly_click bubbles as a DOM click,
  folded into the line above it:
Live example: gallery `700b426d`, `index.html`.

Moved here on 2026-11-25 (L-559), when 1.6 made a fourth entry. The
v1.3 entry:

v1.3 (L-304) adds four field notes from the 2026-09-07/08 gallery
session. Three are Plotly 2.35.2 behaviours READ OUT OF THE SHIPPED
BUNDLE rather than inferred, and each one cost a real defect Tony
found on the served Earth-and-Moon card. The fourth is not Plotly's
at all. They sit beside the event-handler note because they are the
same class: the library does something reasonable that is not what
the calling code meant.

And from The boundary this skill exists to protect, as it stood until
1.6, word for word (its "no local math" was not true: L-524):

a problem the orrery never has. The orrery asks Horizons the right
question, live, every time; there's no local math to get wrong because
there's no local math. The assembler has no live connection (Pyodide can't
reach Horizons), so it must cache a recipe once and reconstruct it
correctly later, alone. Nearly everything distinguishing the two --
staging/atomic-swap, client-side propagation, trust measurement itself --
exists because of that one constraint. Full treatment: master plan sec. 3,
protocol Part 4 ("The Orrery and the Assembler").

v1.4 (L-515, one nested tree, step 2b; Tony's rulings 13 and 14 of
2026-11-09) amends "No composition between frames" to say which
composition is retired and which is the method: SUBTRACTING two JPL
answers stays retired; ADDING a parent's worked-out position to a child's
own JPL elements around it is how the root draws a moon at its planet's
place, in a new module, gallery/assembler/compose_children.py, called by
the root's driver, the resolver's frame rule unchanged. It adds the
64-bit shift the page makes before a centred view (moving our own
drawing, not a subtraction of answers) and its measured reason. Read
from the gallery's code with that session's edits before it was written.
(Moved down 2026-12-02, when 1.7 made a fourth entry; L-567.)

## agentic-pre-test

Moved here from the skill on 2026-11-23 (L-522, step 3), when its 1.4
needed room under its cap of 126 lines: its oldest version entry, the
founding case of The pre-test never edits the deliverable, and the
paragraph after it, each word for word as it stood in the skill.

Earlier: 1.2 | Cut from palomas_orrery @ 3398970 | 2026-08-05
Source: project_instructions_v3_29.md Part 3 (Agentic Pre-Test Protocol).
(Moved down 2026-11-23, when 1.4 needed the room.)

The founding case, as the file history shows it (corrected
2026-10-06, L-027). Tony's commit dff2d03 of 2026-01-09,
"cross-platform refactor", replaced every SystemButtonFace in
palomas_orrery.py with gray90, and he tested the orrery on Linux and
macOS while it held. The pre-test swapped SystemButtonFace to gray90
on a copy so the file would run headless, and swapping back
afterwards, in place, was the known risk: on 2026-06-09 L-003
recorded the rule against it. On 2026-06-12 commit ec333df, "animation
refactor phase 4", changed all 26 gray90 in the file to
SystemButtonFace: exactly that restore, on the real file. From then on
the damaged file was read as the original. L-027 opened on 2026-06-18
calling SystemButtonFace the starting state, and this skill at 1.1
(L-115, 2026-07-12) rewrote this paragraph to fit the damaged file.
The orrery could not open its window on Linux for four
months.

Since L-027 the colour is one name, PANEL_BG = 'gray90', defined just
after the root window, so no swap is needed and a future one would
have a single line to change.
(Both moved 2026-11-23, at 1.4; the skill keeps a four-line summary.)
