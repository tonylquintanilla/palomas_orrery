<!-- Doc-Kind: hand | Review of Saturn's design record (L-558) before Part 3 builds, by the coordinating session of Dec 3 2026 (Claude Fable 5.2): what was checked and how, what could not be, the points to settle before the orrery half is built, the points for Part 4, and what the close owes the ledger. No code. -->
# Review: Saturn's design record, before Part 3 (L-558 (the folds after Mars))

Built on orrery 00ced0341986a74f7ee353d46ca240e808e53274 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website d5742a0014f85a097ec8853b3a1e0fd55b80ff92 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-03, 16:19 Chicago.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Reviewed: `documentation/DESIGN_L558_saturn_fold_20261203.md`, read
whole from Tony's folder (18,637 bytes, written 16:13; not on GitHub),
against `documentation/COORD_L558_saturn_fold_brief_20261203.md`
(unchanged since it was placed). Written by a coordinating session
(zero code), Claude Fable 5.2.

THE SKILLS: all 12 installed copies equal the repository's at HEAD,
compared at 08:40 and again at 16:19. The four reinstalled on Dec 2
are cleared (gallery-cache-builder 1.26, gallery-assembler 1.7,
interactive-exhibit 1.48, orrery-coding-conventions 1.17); the
record's line that they still wait is out of date.

## Verdict

The record is sound and Part 3 can build once points 1 to 7 below are
settled; three of them need Tony's word. Every decision the brief
listed has a ruling.

## Not checked, and why

TONY'S WORDS. The talk happened in the Code session. His run record
copy (`WHERE_WE_ARE_12-3-26_1034_run_record.md`, last saved 10:41)
ends before it. So the quotes "A" (five times), "B", "A and (1) as
recommended", "Yes" and the Daphnis sentence could not be compared
with what he typed. Only "we should do this" (the scanner's first
words) was found in his record. He checks the eight rulings himself;
the chat lists them.
Also not checked: any figure against JPL (not reachable from this
session); NASA's pages; Jacobson (2022); the website commit c5c9ea09.

## Checked, and how

- THE CONTROL: Titan's four values in the record equal the served
  index's, read here this morning (28.838806434374693 km, 0.000589
  degrees, distance 26.03480484852605 km).
- THE TABLE AGAINST AN INDEPENDENT ESTIMATE: the brief's estimate,
  made from the period gap alone, gave over two days Pan 12.4,
  Prometheus 10.8, Pandora 10.1, Mimas 4.0, Enceladus 1.6, Tethys
  0.8; the record measures 12.4, 10.3, 9.78, 3.88, 1.61, 0.735. Two
  methods, the same shape, the same four over the limit.
- THE WHISKERS' PIXELS: worked again from the table at a ring radius
  of 180 pixels (Enceladus 5.1, Pan 4.2, Prometheus 3.4, Pandora 3.1,
  Tethys 2.3, Dione 1.3, Mimas 0.7). They agree.
- THE LINES CITED, read at HEAD: `idealized_orbits.py` 1525 (Daphnis's
  typed axis), 1588 to 1590 (Phoebe, "Discovered: 1899"), 1603 ("pole
  RA=40.58 deg"), 2651 on ("~2,035 km"). Each is as quoted.

## To settle before Part 3

1. THE RING MOONS' SECOND NUMBER (Tony's word). Item 4 gives the three
   no whisker, "since a whisker would show only the page's part of the
   error and could be read as the whole." The box's second number,
   "drawn within about 3,400 km", has the same fault: it is the page's
   miss from JPL's place, and item 7's sentence says JPL does not say
   how far that place may be off. From general knowledge, not checked:
   Prometheus's and Pandora's paths are known to wander in ways hard
   to predict over years. One reasoning should govern both: the three
   show the distance and item 7's sentence, and no second number; or
   the record says why the number may stay where the whisker may not.
2. DOES ITEM 7'S SENTENCE REPLACE SENTENCE 5 OR JOIN IT (Tony's word).
   The three have no accuracy row, which today prints sentence 5 (no
   source is read). The record does not say whether both print, in the
   website's box and in the orrery's hover.
3. EACH MOON'S OWN HEADER. The record quotes Pan's ("Solution fit to
   Voyager and Cassini data."). The approved sentence will carry
   Prometheus's and Pandora's names, so each one's header is read
   first; if either names other data, the sentence goes back to Tony.
   And "ended in 2017" needs no new reading: the orrery already holds
   NASA's "Sept. 15, 2017" for Cassini's end, with its source
   (`celestial_objects.py`, line 1079). One store.
4. THE EIGHT ROWS' COLUMN. Item 5 takes Table 13's later column for
   every moon, and notes that Mimas's, Hyperion's and Phoebe's radial
   figures "vary more". Where a figure varies, the later column is not
   surely the larger. Take the larger of the columns, and show Tony
   every column for those three when the figures come to him.
5. THE MEASURE HAS NO HOME. Its script and `saturn_slip.json` sit in a
   temporary folder outside both repositories. Filed as they are in
   `documentation/worksheets/` (script, output, date), or the table
   cannot be run again. On Dec 2 the Metis worksheet was checked by
   running its script again.
6. THE SCANNER BEFORE THE REMOVALS. "No longer names these lines, and
   names no new one" compares two runs by name. If the scanner's
   first-words change and the removals land in one run, every name
   changes at once and the comparison cannot fail. Order: the
   scanner's change alone, and a run showing the same Tier-1
   findings as the run before, at the same lines; then the removals,
   and the run that names what left. (Exceptions are matched by file
   and first 40 characters, `data/provenance_exceptions.json`, so the
   change does not disturb them.) Whether this change belongs in a
   moons build at all is Tony's: his words were "we should do this",
   with no "now".
7. TONY'S LOOK IN THE ORRERY BEFORE HE PUSHES. Part 3 changes hovers
   he can see: the Sun's marker, every planet's orbit note, the Moon's
   and Jupiter's moons' orbit notes, the Pluto-Charon barycentre's,
   twelve Saturn moons. The STOP has no look (Mode 5). Name what he
   opens and what each should read.

Smaller, for Part 3's report:
- With `perturbation_notes` gone, every planet's orbit hover falls to
  `default_note` (line 250), a general sentence with no figure. Say so.
- Phoebe goes round backwards. Say that `once_around.py` measured it
  right, against the typed 550.56 days the build removes.
- The report carries its token count (the brief), not only its file
  list.
- L-566 (the five checks sentence 8 does not yet list) is not taken
  up; say it waits, or take it.
- "Four of the twelve ... pass the limit, each passing at the widest
  spacing" uses "pass" both ways. Say "are over" and "come inside".

## Two NASA sentences to check before typing (from memory, not checked)

- Mimas: "... until Voyagers I and II imaged it in 1980." Rhea's pick
  says "in 1980 and 1981", and Voyager 2 reached Saturn in 1981. Two
  of twelve boxes would disagree, and both say nearly the same thing.
- Dione: "in resonance with two nearby moons, Mimas and Enceladus."
  The pairs usually given are Enceladus with Dione and Mimas with
  Tethys. The record set Rhea's ring sentence aside on the same kind
  of doubt.
If either doubt holds on reading, Tony picks again.

## For Part 4, not in the way of Part 3

- THE TRIAL'S REACH: the brief asked one rule for every body with a
  served miss. The record does not say whether the trial draws
  Jupiter's moons and Phobos, or Saturn's only. With the ring moons
  left out, Saturn alone shows Tony two whiskers of more than two
  pixels (Enceladus, Tethys).
- THE LOOK: the record says "at phone size"; the brief said on his
  phone. Say which, and how a scratch copy reaches it.
- The drawer's expected order, moons among rings, written out for the
  look, as it was for Jupiter.

## For the ledger, at the coordinating session's close

- Saturn itself is served from `sat441l` while its accuracy row cites
  DE430. By the ruling of Dec 1 its row needs the reading Jupiter's
  own position had on Dec 2 (L-564 (the ruled sources not yet
  stored)), before the website half.
- Daphnis, with L-549 (four moons JPL cannot place): JPL's answer
  ends 2018-JAN-17; the orrery's text says 1-16-2018.
- The class the record names: moons served from a merged prediction
  past their solution's span.
- L-570 (left over in the orrery): line 1588 makes four of its twelve
  false alarms holding a typed figure.

Review written December 3, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
