<!-- Doc-Kind: hand | Review of Part 4 of Neptune's fold as pushed (L-558), the website's two builds, by the coordinating session of Dec 5 night 2026 at its end (Claude Fable 5.2): what was checked and how, what was not, one look not marked, a correction to this session's own table, and what Part 5 owes. No code. -->
# Review: Neptune's Part 4 as pushed, the six moons and the one framing rule (L-558 (the folds after Mars))

Built on orrery 65901fdce2477a18a9303d1eb7494e5e419f884c at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 768d1c9892709dba50b4bb65a32970caf80b0f6a at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-07, 12:24 Chicago.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Reviewed, each from GitHub: Build A, the website from ce125ddd to
ebb67e38; Build B, from ebb67e38 to 768d1c98; the served index and the
list at 768d1c98; the orrery's ledger and Where We Are at 65901fdc.
Against the brief `documentation/COORD_L558_neptune_website_half_brief_20261207.md`.
Tony's run record copy, as he uploaded it at 12:23 (1,332 lines), was
read whole. Written by a coordinating session (zero code), Claude Fable
5.2. No file under `skills/` has changed since the gate of Dec 5.

## Verdict

BOTH BUILDS HOLD AS PUSHED. One thing is open: Build A's four phone
looks are not marked in Tony's run record (below). No scheduled night
has run on either push yet.

## Checked, and how

- BUILD A ADDED ONLY THE SIX. The list compared before and after, as
  data: 139 to 145 objects; added, Despina, Galatea, Larissa, Nereid,
  Proteus and Triton; removed, none; changed, Neptune alone, in its
  'arrival' alone, which now equals Uranus's (nothing drawn, no moon).
  Every other section of the file is unchanged.
- THE SIX AS SERVED, from the index at 768d1c98: each under Neptune,
  none held. Despina and Galatea have seven orbits 12 hours apart,
  neither at the ceiling; on one orbit they would slip 5.11 and 2.93
  degrees in two days. Larissa's worst is 1.61 degrees, Proteus's
  0.32, Triton's 0.004, Nereid's 0.002, each on one orbit a night.
- BUILD B LEFT NO READER OF THE OLD RULE in the page, the page's
  scripts (`gallery/`), the walks (`tools/headless/`) or the drawer's
  check. `frameOnPosition` and `sunPositionRadius` stand only in dated
  comments and in the check that now forbids them
  (`documentation/smoke_solar_system_drawer.js`, line 988).
  `sunGroupRadius` measures every group whole.
- THE WALK'S STALE WORDS on the zoom limit are rewritten, and it gained
  a check that C/2025 K1-C ticked frames past 5,000 AU with nothing
  outside the view (its lines 1218 to 1240).
- BUILD B CHANGED NO DATA: the list is the same file after B as after A.
- THE RECORDS the website session wrote in the orrery: the ledger's
  index check is clean (570 blocks); Where We Are stands at 129 lines.
- TONY'S OWN CHECKS, from his run record: the live check after Build A,
  78 files served as pushed; after Build B, first "not yet deployed"
  for the page, then 78 of 78 on the second run; his phone look of
  Build B's five views, "all correct".

## Not checked, and why

- The builder's offline suite, the website's maintenance run and the
  two walks were not run here. "740 of 740", "55 of 55", "400 of 400"
  and "19 of 400 red with the old rule planted" are the build
  session's figures.
- The live site was not fetched by this session.
- The whole website was not searched for the old rule: four places
  were (the page, `gallery/`, `tools/headless/`, the drawer's check).
- `tools/headless/draw_room_still.py`, the card picture tool, and the
  as-built pages were not read.

## One look not marked

Build A's stop asked for four looks on Tony's phone: what Centre on
Neptune opens on, Triton's box with its retrograde sentence, Nereid's
box, and Despina's or Galatea's. His run record repeats the list with
no mark against it, and Build B started. Build B's look covered
"Neptune with Nereid ticked" and was "all correct"; it did not cover
the three boxes or the opening. Asked of him at this review; his
answer goes on L-558.

## A correction to this session's table

The reach table in the Part 3 review, carried into the brief, gave each
frame as the orbit's far end from the Sun times 1.2. The page measures
how far the drawn orbit reaches along its widest axis, then times 1.2,
which is smaller for an orbit lying across the axes. As built, by the
build session's measure: C/2025 K1-C 12,875 AU where the table said
15,305; Sedna 1,104 where it said 1,200; Centred on Neptune with
Nereid ticked, 0.075. Tony's "yes" of Dec 7 was to "about 15,300 AU"
and no ceiling; the built frame is inside what he approved. The review
had said it had not read what the page draws.

## For Part 5

1. THE SKILL'S SENTENCE. interactive-exhibit, version 1.48, lines 202
   to 204 in the orrery's repository, still says the room frames on
   where each body is now and that Go To fits the whole orbit. The
   build session's proposed sentence is in L-558's note of Dec 7. Its
   words "by its far end" do not match the measure (the correction
   above); "by its whole drawn orbit or path" alone would be true. The
   skill's version, its manifest (`skills_index.py`), and Tony's
   reinstall follow; the session after Part 5 compares the two copies.
2. WHERE WE ARE says Build B is "not yet pushed". It is pushed
   (768d1c98), live, and looked at.
3. THE FIRST SCHEDULED NIGHTS on Part 4's pushes: the website's should
   be green on 145 objects with no "NOT YET ON THE WEBSITE"; the
   orrery's green.
4. THIS SESSION'S LEDGER NOTES, not written because a Code session was
   open in the folder at each review: they are listed in its handoff,
   `documentation/HANDOFF_coord_20261207_neptune_reviews_close.md`.
5. The zoom buttons: after zooming in from a frame wider than 5,000 AU,
   zoom-out stops at 5,000 and Home restores the frame. Only C/2025
   K1-C frames that wide today. Recorded by the build session; not
   ruled on.

Review written December 7, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
