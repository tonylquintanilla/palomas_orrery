<!-- Doc-Kind: hand | Review of Uranus's fold, Part 3 as pushed (L-558), by the coordinating session of Dec 4 2026, still open (Claude Fable 5.2): what was checked on the pushed code and how, what could not be, how the design review's seven points were met, what is open, and the starter prompt for Part 4, the website's half. No code. -->
# Review: Uranus's fold, Part 3 as pushed (L-558 (the folds after Mars))

Built on orrery 5cf5c9e4f3c04b0c5431d021ec0055b88ffcb29a at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 68aa8f6b3260f3b8f1b376db438d223aa4f7ec45 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-05, 19:00 Chicago. Tony's orrery folder
points at the same orrery commit.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Reviewed: Tony's two pushes, 1a4c8d41 (Part 3) and 5cf5c9e4 (the two
sentences), as the code and data stand at 5cf5c9e4, with sections 4 and
5 of `documentation/DESIGN_L558_uranus_fold_20261205.md`. Companion:
`documentation/REVIEW_L558_uranus_design_record_20261205.md`, this
session's review before the build. Written by a coordinating session
(zero code), Claude Fable 5.2. All 12 installed skills equal the
repository's at 5cf5c9e4; Part 3 changed no skill.

## Verdict

Part 3 holds. The seven points of the design review are each met in
the pushed code. Part 4, the website's half, can start once a website
night has named the seven. Two things are open and neither blocks it:
Tony's question about "the usual way", and what a visitor can open as
the source for Uranus's own row.

## Checked on the pushed code, and how

- BOTH PUSHES are in the history, and the folder equals GitHub.
- RUN HERE, on the pushed code: `test_retrograde.py`, 17 of 17, with
  the new planted fault ("the five's plane turned over, each named")
  caught, and each of the five's pole printed 0.003 degrees from IAU
  south; `test_solution_watch.py`, 6 of 6.
- THE RULE'S ANSWER, asked of the pushed `retrograde.py`: Titania and
  Portia each "Not retrograde: ... is 0.1 deg [2.7 deg] in JPL's table,
  under 90 deg, so it goes around Uranus the usual way."
- THE STORE, read in the diff from 364dda5a: `planet_poles['Uranus']`
  is 257.311, -15.175, its end unchanged, with a note naming the moons'
  plane and the 0.003-degree gap; the five rows
  URA182_<MOON>_POSITION_PLACE_KM are 100.0 km, each with the paper's
  title and authors as printed, Table 7's own words, "no place
  coarser" and why; the planes and tilts of the seven are in
  `once_around.py`; the three notes are on the two DE430 rows; the
  header's "Still to be read" is Mars, Neptune and Pluto.
- THE EXPORTS, compared with 364dda5a: `data/constants_export.json`
  gains the five rows, and no other row changed or left (the design
  review's point 6); `data/objects_export.json` holds 137 objects, 30
  of them moons, the seven each with NASA's sentence and a period at
  three figures (0.513, 0.923, 1.41, 2.52, 4.14, 8.71, 13.5 days).
- THE WORD "INFERRED": gone from `retrograde.py`, `test_retrograde.py`
  and `once_around.py` but for one line that records the change.
- THE MEASURES FILED (the design review's points 6 and 7):
  `documentation/worksheets/measure_L564_barycenter_first_leg_20261205.py`
  and its output, which holds the 1,232 km; Jupiter's output beside
  Saturn's and Uranus's.
- THE REMOVALS: the hover's line and the two Uranus test functions are
  out of `idealized_orbits.py`, each with a REMOVED note.
- THE AUDIT at 5cf5c9e4: 0 Tier-1 on the gate path; 262 in the whole
  tree, one fewer than before.
- TONY'S MARKS, in his run record as it stands in his folder: the rings
  "yes"; the spin arrow "yes, clockwise"; both pushes' SHAs.

## Not checked, and why

- `test_position_digits.py` and `test_once_around.py` did not run
  here: this session's computer has no tkinter. The record's 38 of 38
  and its once-around figures are the build session's.
- NO NIGHT HAS RUN ON THE PUSH. The orrery's last night is 6ef3da78 (Dec
  5, 13:23) and the website's 68aa8f6b (14:43), both before 18:04. So
  three things are still to be seen: the orrery's night green on
  5cf5c9e4, with its Constants change check clear (it was red in the
  build's run, before the commit, by the record's account); the
  website's night titled "NOT YET ON THE WEBSITE (7)" and not red; and
  no "JPL NEW SOLUTION" for the seven.
- Nothing was asked of JPL, NASA's pages were not opened, and nothing
  was looked at in the orrery or on a page.

## The design review's seven points, as met

1. The five rows are at 100 km, by Tony's ruling of 17:30 ("as
   recommended"), after the build session searched the paper whole for
   a comparison like Saturn's and found none. Each row says so.
2. Corrected in the record. The live uses of typed elements, by line at
   5cf5c9e4, for the ledger: by design, `plot_tno_satellite_orbit`
   (line 2005: MK2, Xiangliu, Vanth); as fallbacks, Jupiter's moons
   (1090), the Pluto barycentre (1815), the far moons (2061), the Orcus
   barycentre (2520) and the Earth-Moon barycentre (4399). The record
   names Jupiter's and the Pluto barycentre's, the design review the
   far moons'; the last two are this review's.
3. One wording everywhere: checked above.
4. Each of the two rows names the other and the 0.003 degrees.
5. Uranus's note carries the paper, DE442 as "an update of that in
   ephemeris DE440", and Figure 4 "read by eye". STILL OPEN, Tony's:
   whether the 2025 paper also joins what a visitor can open for
   Uranus. Not asked in the build; the visitor's citation is unchanged.
6. and 7. Filed: checked above.

Of the record's "Said to Tony and corrected", four were to be said to
him with this review's answer. They are: the end of Uranus's axis is
given by JPL's paper, not inferred; NAIF's notes do say what the
merged file holds for the five moons; Uranus's own pole is nearer
JPL's table for two of the five moons, not four; and three moons (MK2,
Xiangliu, Vanth) do draw typed orbits today.

## Open, and whose

- "THE USUAL WAY" (Tony's, asked at his look: "do you mean
  counter-clockwise which is the usual way in the solar system or
  clockwise with the spin of Uranus?"). The rule means the way the
  planet spins. The words are L-574's, approved Dec 4 for every moon,
  and print on 30 hovers. This session's lean: "so it goes around
  Uranus the same way Uranus spins", which matches the retrograde
  sentence ("in the opposite direction to the way Saturn spins") and
  is already held by the rule's spin check. A small orrery build of
  its own, or with Neptune's fold, which opens the same file.
- THE VISITOR'S CITATION FOR URANUS'S OWN ROW (point 5 above).
- SMALL, for the next session in each file: the planes' source line
  cites the worksheet of Dec 5 for "each moon's tilt from it", and
  that worksheet measured from the IAU's pole turned over, 0.003
  degrees away (the test's own output is the measure from the stored
  pole); Uranus's note does not say whether Figure 4's axis is linear
  or logarithmic, or that it was read at one date.

## Part 4, the website's half: what it starts from

- THE EXPORT CARRIES EVERYTHING. Seven moons, nearest first (Portia,
  Mab, Miranda, Ariel, Umbriel, Titania, Oberon), each with its key,
  JPL's name, NASA's sentence and link, and its period. Five accuracy
  rows in the constants export; Portia and Mab on four figures with
  the sentence that no source is read. Part 4 changes nothing in the
  orrery.
- THE BUILDER DOES NOT KNOW URANUS AS A CENTRE:
  `tools/gallery_cache_builder.py`, `CENTER_SLUG_MAP` (line 324 at
  68aa8f6b), has no '@799', and `resolve_center_slug` raises on it.
  Three of the six consumers of position data are in the website (the
  protocol's Check All Parallel Pipelines): map all of them first.
- PORTIA NEEDS SEVERAL ORBITS A DAY: 2.58 degrees at two days on Dec 5
  (the record's section 1.1; 0.90 at 12-hour spacing). The night picks
  the spacing. The other six are under the limit.
- NO NEW SHELL (Tony, Dec 5, 15:35). The website serves no feature for
  Uranus.
- THE LOOK: Uranus's moons' orbits stand nearly on edge to the plane
  the planets share. What a view centred on Uranus opens on is Tony's
  to judge on his phone.

## Starter prompt for Part 4

    This is a Code session in the website repository,
    tonyquintanilla.github.io: the website's half of Uranus's fold
    (L-558), Part 4.

    Read, in the orrery repository's documentation folder:
    WHERE_WE_ARE.md; COORD_L558_uranus_fold_brief_20261204.md;
    DESIGN_L558_uranus_fold_20261205.md, sections 2 to 5; and
    REVIEW_L558_uranus_part3_build_20261205.md, its part on Part 4.

    First the session-start gates: both HEADs, git status in both
    folders, and the skills you read. Then say whether a website
    night has run since the orrery's push of Dec 5, 18:43, and what
    its title says. If none has named the seven as "NOT YET ON THE
    WEBSITE", stop and tell me.

    Then give me your plan in plain words and STOP: which files
    change, every place Uranus must be known as a centre, and what
    tells us it works. Do not change the orrery repository.

    After my go-ahead, build. Rebuild the served cache against JPL
    before I push, and tell me what to look at on my phone.

Review written December 5, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
