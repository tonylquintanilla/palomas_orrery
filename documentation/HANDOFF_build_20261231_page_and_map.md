<!-- Doc-Kind: hand | The close of part I: each country's page and its Google Earth map point to each other, pop-ups name the state, and each state has a star (L-001, L-070). -->
# HANDOFF: the page and the map point to each other, Sudan and South Sudan

Built on orrery f592d3b03edb762b1d4b4642d33c681a5a2abd7f at
https://github.com/tonylquintanilla/palomas_orrery and website
976b5db3a86670a4a453595393ef92b4935bd403 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch main).
Local folders, under `C:\Users\tonyq\OneDrive\Desktop\python_work\`:
`palomas_orrery_for_github\` and `tonyquintanilla.github.io\`.
Type: BUILD. December 31, 2026, by part I of
`documentation/WORDS_L070_L001_approved_20261229.md`, the brief Tony's prompt, and by part
J, which he asked for while the build was open.

## Where it stands

Built and checked. THE LINK TEST, on South Sudan's map: a link in a Google Earth pop-up
"Opens on both", his phone and his computer's browser. So wording 2A is on both maps.

PART J, his own additions after importing Sudan's map: a star in each state, a line on
Abyei, and IPC's reason for the white areas. He saw the stars on a trial of Sudan's map:
"yes, this works." The wording of the white areas' reason (part J, number 4) was written
after that look and shown to him in chat: "Yes".

STILL OWED, in order: Tony imports both maps, Sudan's for the white areas' reason and South
Sudan's for the stars; his push of both repositories; his look, the phone above all; the
reinstall of earth-system-pipeline 1.5 in his account.

## Measured

- The words, read out of the words file and not retyped, are on both pages and both maps
  to the letter, each where part I puts it.
- Against the live pages, ONE line is new on each, number 1's. Nothing else differs.
- Against the live maps, the changes are parts I and J and nothing else. New on both: the
  page's line and the star's line in the color key, a folder "States", and a state line in
  655 pop-ups on Sudan's map and 343 on South Sudan's. New on Sudan's alone: the line in
  Abyei's six pop-ups and the white areas' reason in the key. One old line changed: in
  Sudan's 280 pop-ups of areas outside the projection, IPC's sentence was added at its end.
- STARS: one in each state, 18 and 10, each inside its own state. At least 0.45 degrees from
  every dot, circle, symbol and striped outline, and 0.9 from the "i" pin.
- THE STATES: a second reading of IPC's Excel, cell by cell, agrees with every pop-up, 196
  areas and 100. Each state row's three populations equal the sum of the areas listed
  under it, 22 rows and 10, so no area stands under the wrong row. Abyei and Abyei PCA
  have no state line. The list is in Tony's report; `joined["areas"][name]["state"]` has it.
- All fifteen pictures are byte-identical, in both repositories.
- No sideways scroll at 360 or 375 px, both pages, every picture loaded; a planted 420 px
  strip was seen each time.
- PLANTED FAULTS, 26 of 26 caught, the same kinds for each country: a star moved out of
  its state; a star missing; a changed word in the page's
  paragraph; one in the map's line; a changed link address; one pop-up's state changed,
  caught by the check here and by the build's own; a state row with no name in a copy of
  IPC's file, which stops the build naming each area; and an exception naming no area.
  With Abyei and Abyei PCA given no state, the build goes on.

## What the coordinating session should know

- THE PAGE'S PARAGRAPH CHANGED after the build, on Tony's word: "The map gives" became "The
  Google Earth map you can access below gives", so no one takes it for the page's own
  pictures. Part I of the words file holds the new wording and his reason.
- The shared words live once, in `food_insecurity_generator.py`: `PAGE_AND_MAP`,
  `OUR_PAGE_LINE`, `STATE_LABEL`, `STATE_LINES`, `STATE_KEY_LINE`. A country's module holds
  only `NO_STATE_LINE`, its areas that name no state and what each says instead; `load_country()` asks every country for it.
- The reader used to carry the last state's name past a row with none. It no longer does:
  those areas have no state, and the build stops.
- The label "State:" is bold in the pop-ups, as every other label there is.
- IPC'S TOTALS FOR A STATE ARE NOT SHOWN, though Tony's "other state-wide information" could
  have meant them: they would mislead. The reasons are in part J and on L-001.
- After his look at the trial, Khartoum's star moved about 50 km, off the "i" pin.
- NOT TESTED BY THIS SESSION: whether pointing at a star shows its name in a browser, and
  how the stars sit at a phone's opening view. Both are for Tony's look.
- earth-system-pipeline is 1.5. To keep its cap of 199 lines, eleven lines on heat layers
  moved word for word to `SKILL_HISTORIES.md`.

## The runs

- The orrery's run: 46 of 46 gating checkers pass. No file's Tier-1 count rose.
- The website's whole offline run: 65 of 66 pass, 1 RED: the Box fit walk, at 03:25 UTC on
  January 1. The Moon's box in the live rooms is 20 lines where 19 is the limit, 40 checks,
  the same red as the last build's. Not this build's: it reads `interactive.html` and the
  served data, and this build changed neither. Recorded under L-612 (short boxes); not
  fixed here.
- The code, the maps and the pages were final before both runs. After the orrery's run only
  the words file (Tony's "Yes" to part J, number 4) and this handoff changed; the document
  caps were checked again after the words file, and pass.
- TO DISCARD, all under `data/`, since each repository's night writes them itself; in the
  orrery's four only dates and the fingerprint made from them changed. Orrery:
  `horizons_confirmations.json`, `horizons_solutions.json`,
  `horizons_unserved_confirmations.json`, `objects_export.json`. Website:
  `constants_export.sha`, `objects_export.sha`, `drawings/pulled_at.sha`.
- To commit: `data/provenance_history.json`, the scanner's own record.
- No data was rebuilt. No night had committed when the runs ended: both HEADs on GitHub
  were still the ones named at the top.

## For the coordinating session

- Written in, nothing deleted: L-001 (food insecurity) and L-070 (other countries). Now
  rewritten in each; rulings and findings added. To be trimmed and closed after the push.
- Where We Are was not edited, by the brief. Its "Do next" still names this job.

## After the push: part K, the color key

Parts I and J were pushed by Tony (orrery 5fe77fb2fe1f093f9bf19975ed589a1fbc15c91d, website
92f757c2074dc1cd06916de8eeb43271feb9a490) and are live. Part K was built on those two.
- On his phone he found the color key a word wall, mostly a repeat of the page. It is
  rewritten in the style he chose, point first in bold and one idea to a line: 368 words for
  Sudan, from 733, and 381 for South Sudan, from 674. Part K of the words file has it.
- Each period's description left the key and stays in that period's folder and on the page.
- Outside the color key both maps are byte for byte as pushed. The pages and the fifteen
  pictures did not change, so the website has nothing to commit and its run was not repeated.
- Both keys match part K of the words file line by line, and the words, states and stars of
  parts I and J still pass. Planted faults: 34 of 34 caught.
- HIS LOOK, both maps imported: "the color key reads well on my phone". So an empty line, a
  <div> holding one &nbsp;, before each heading works in a pop-up.
- The skill was not changed again: 1.5 is pushed. Its next version takes the style rule,
  which waits on L-070 (other countries).
- STILL OWED: Tony's push of the orrery; then the reinstall of 1.5.
- The orrery's run on part K: 46 of 46 gating checkers pass. No file's Tier-1 count rose. After
  it only his look was recorded: here, in the words file and in the ledger.
- TO DISCARD again, in the orrery, under `data/`: `horizons_confirmations.json`,
  `horizons_solutions.json`, `horizons_unserved_confirmations.json`, `objects_export.json`.

Written December 31, 2026 with Anthropic's Claude Opus 5.6.
