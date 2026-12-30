<!-- Doc-Kind: hand | Build brief for Claude Code, two sessions: first the corrections to Sudan's live page and map (L-001), pushed on their own; then South Sudan's page and map, the generator holding two countries (L-070). -->
# BUILD BRIEF: Sudan's corrections, then South Sudan

Built on orrery cc808bc4c4194fc75d4fa2636eb3b23dbba9627e at
https://github.com/tonylquintanilla/palomas_orrery and website
79af2c8b237d93b3524d30d90991e4b888bb649b at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch main).
Read both again at the start; a night's commit since is expected.
Local folders, under `C:\Users\tonyq\OneDrive\Desktop\python_work\`:
`palomas_orrery_for_github\` and `tonyquintanilla.github.io\`.
Type: BUILD, two Code sessions, a push between them. This job edits both
folders, the orrery first.
Skills: earth-system-pipeline (its Human-Cost section in full),
provenance-discipline, gallery-pipeline (The Editor's Cards), agentic-pre-test,
safe-file-editing.
The words: `documentation/WORDS_L070_L001_approved_20261229.md`, "the words file".

## 0. Why, and the rule over everything here

Tony, December 29, 2026, 21:56: "we have to be extremely careful and respectful
and fully accept that we are not the authority. our purpose is respectful
awareness and point to the actual authority in ipc."

- The words file is built to the letter. A sentence that turns out wrong, or that
  a picture makes untrue, is shown to Tony, never mended.
- Any word a visitor would read that is not in the words file (an alt text, a
  pop-up line, a folder's name) is listed for him in the report, whole.
- All six parts of the words file are approved (D, E and F on December 30), but for one
  line in part F, marked there.

# SESSION 1: SUDAN'S CORRECTIONS. DONE, pushed December 29; its record follows

1. In `food_insecurity_generator.py`: the words file's part B and part C's number
   1 (`RELATION_IPC_OWN`), in `walk_steps()`, `build_short_page_html()`, `CAUSAL_RESTRAINT` and `period_description_html()`.
   Each new quotation keeps a # Source line with its page.
   `WORST_CASE_WORDS` stands beside June - September now: IPC wrote it of that
   period, and the page had it on October - January. That is the fault.
   THE GOOGLE EARTH BUTTON OPENS ON A VIEW OF OUR CHOOSING. Tony, December 29,
   22:20: "currently the map is not centered or at the right zoom level". Looked at
   signed out: the file carries no view, so Google Earth centers on the file's
   middle, and its list covers the left third. Darfur, with seven of the 13 areas at
   Risk of Famine, is hidden or cut off; on a phone the screen shows mostly empty
   desert. THE ADDRESS CAN CARRY THE VIEW, tested the same night:
   https://earth.google.com/web/@LAT,LON,446a,DISTANCEd,30y,0h,0t,0r/data=...
   - a computer: 15.6, 26.6, 4300000. All of Sudan stands clear of the list.
   - a phone: 10.5, 29.4, 6600000. All of Sudan stands above the lower panel.
   - data= CgRCAggBMikKJwolCiExdHZDZHdWWWhJd05ldEYtcGh1VDRlVE16dGZPT0l1YUcgAUICCABKCAjX4-OvBhAB
     (it holds the project's id, the same as in `GE_PROJECT_URL`).
   The page carries both buttons, one shown by the screen's width (CSS only, no
   script). `GE_PROJECT_URL` stays as the plain share link. The phone view was seen
   at phone size in a computer's browser, not loaded from its address there; Tony's
   phone decides, and the Google Earth app may ignore it.
2. Checks: every sentence of part B and of C 1 found on the built page to the letter, and the
   ones it replaces not found; one planted changed word caught. Each quotation
   found in the PDF's own text at its page (`data/IPC_Sudan_...Special_Report.pdf`,
   `data/IPC_Alert_Sudan_Oct2026.pdf`); the alert's footnote mark after "analysis"
   is not printed. The seven pictures byte-identical. In the KMZ only the changed
   words differ; print the differing lines.
3. Copy `data/earth/` to the website's `earth/`. Only the page should differ.
4. The runs, both, each report at the bottom of its output given to Tony whole.
5. Records: L-001 only. Rewrite Now, add findings, delete nothing. A short handoff.
6. Tony's order: push the orrery, push the website, then import
   `data/food_insecurity_sdn_blockbuster.kmz` into his "Sudan" Google Earth
   project (the link stays), leave the view as it opens, and open the link signed
   out. Then the page on his phone: the top, steps 2, 4 and 6, the last lines, and
   the Google Earth button. The button once on his computer too.

# SESSION 2: SOUTH SUDAN (a fresh session)

Amended December 30, 2026, at orrery 6af227e and website 79e6b7d: section 2.1a,
and what it changes in 2.5, 2.6 and 2.8. Session 1's handoff,
`HANDOFF_build_20261229_sudan_corrections.md`, says what this session should know.

## 2.1 The generator holds two countries

`food_insecurity_generator.py` writes one country: its periods, Risk of Famine
list, counts, totals, drivers, addresses, close-up, "i" pin's place, titles and
every sentence of the walk are Sudan's. `run(scenario_id=...)` would file South
Sudan's data under Sudan's words.

- Tony's rule holds: "The engine should be centralized and the scenarios connect
  to it." The generator keeps the reading, the join, the map file, the pictures,
  the page's frame and the checks. Each country's facts and words, with their
  # Source lines, go into a module of its own, tagged Role: scenario, Domain:
  earth_science, so the scanner reads them. No global is set at run time.
- PROVE IT BEFORE ADDING A COUNTRY: move Sudan first and change nothing. Its page,
  its seven pictures and the KMZ's `doc.kml` come out byte-identical to the pushed
  ones. Only then 2.1a, and only then South Sudan.

## 2.1a Sudan's four changes, after the move is proved

1. THE PARAGRAPH ON EL FASHER AND KADUGLI: the words file's part D, in step 6 after
   its third paragraph, with a # Source line at the report's page 3.
2. THE RISK OF FAMINE SYMBOL, both countries. Tony, December 30: "yes". In the
   phone's Google Earth app our dark red dot covers most of the white X on IPC's
   symbol, at both zooms he showed; in a browser the symbol stands above the dot. OUR
   ADDITION HIDES IPC'S MARK. Measured on his screenshot of Al Fasher (1320 px
   wide): dot and symbol share one point in the file, yet the dot's center is
   about 40 px left of the symbol's and lower, their bottoms level. So the app does
   not follow the symbol's `<hotSpot>` (`web_styles_xml()`) as a browser does. How
   it does read it is not known.
   To try: no `<hotSpot>`, so that symbol and dot are placed by the same rule, and
   the lift drawn into the picture: a square, transparent canvas with the triangle
   in its upper part, centered, its base above the largest dot's top (`p5dot_8`);
   the canvas and `FAMINE_ICON_SCALE` grown together, so the triangle keeps its
   size. The drawing is `famine_risk_icon_png()`.
   WATCH: the empty part of the canvas lies over the dot and may take its tap. Both
   pop-ups must still open.
   THIS IS A TRIAL, not a known cure. Tony's phone decides, on South Sudan's map
   (2.5), before Sudan's is imported again. If it fails, tell him what was seen.
   The page's pictures draw their own symbol and do not change.
3. THE "i" PIN'S LABEL, both countries: "Tap for the color key", the words file's
   part E, in `build_web_kml()`. Google Earth on the web cannot hold a legend, and on
   a phone the old label ran off the screen before "tap for details". The pop-up
   already holds the key. `earth_system_common.py` has a pin of its own for the
   other layers; it does not change.
4. IPC'S LICENSE, both countries: the words file's part F, in the page's footer
   (`build_short_page_html()`) and at the foot of the "i" pop-up
   (`info_popup_html()`), each with a # Source line. IPC licenses its results to all
   under CC BY-NC-SA 3.0 IGO and asks for this credit. Read December 30:
   https://www.ipcinfo.org/ipcinfo-website/privacy-policy/ (section C) and
   https://www.ipcinfo.org/fileadmin/user_upload/ipcinfo/docs/communication_tools/DataLicensing-CC.pdf
   `NOTICE.md` gains IPC under its data attributions: the IPC files in `data/`, and
   the maps, pages and pictures made from them, are under that license and not under
   the repository's MIT license. That entry is not a visitor's; show it to Tony.

## 2.2 What today's code would get wrong, silently

- FAMINE WOULD BE DRAWN WHITE. `_phase_code_value()` reads "P5 - Famine (with
  reasonable evidence)" as None (run on December 29), and so "Inadequate
  evidence": the three areas would be white, "Not analyzed", with Sudan's "56 of
  the 195" sentence. Read both as what they are. A phase the reader does not know
  STOPS the build, naming the area. Plant one.
- Phase 5 dots are drawn only where a phase is mapped (`if pv and p5 > 0`). In
  April - July the three gray areas keep IPC's numbers of people, and IPC counts
  them in its 162,000: they keep their dots and their breakdown.
- `PROJ_AREAS` and the coverage sentences are Sudan's alone. South Sudan is
  covered whole in all three periods: 100 areas in each.
- The map opens on Projected 1 here, and the folder order follows.

## 2.3 The data

- `data/IPC_SS_A_87143468_2026-12-30.geojson` (outlines, September-November
  figures) and `data/IPC_SS_Acute_Food_Insecurity_Analysis___SS_December_2026__2026-12-30.xlsx`
  (every period). Read December 29: 100 names in each, the same; 80 outlines; 20
  groups of displaced people as points, three of them repeated at the same place,
  which the reader already counts once; every Current figure equal.
- Phases by period: Current 6 / 62 / 32 areas in Phases 2 / 3 / 4; Projected 1
  8 / 48 / 39, and 5 Famine with reasonable evidence; Projected 2 35 / 60 in
  Phases 3 / 4, and 5 inadequate evidence. The five are Nyirol, Nyirol IDPs, Uror,
  Uror IDPs and Akobo West. The build checks these against the report's own counts
  (its pages 8 and 10).
- Risk of Famine is false on every feature, so the list is the report's (pages 8,
  10, 21, 23): Projected 1, Akobo East and Akobo IDPs; Projected 2, those and
  Luakpiny/Nasir IDPs and Ulang IDPs.
- National figures are transcribed from the report, never summed.

## 2.4 How IPC draws it, and how we do

- FAMINE WITH REASONABLE EVIDENCE: dark red with light stripes (report, page 7; the
  same in the snapshot). In the pictures, a hatch. GOOGLE EARTH HAS NO STRIPED
  FILL: draw the stripes as thin lines cut to each area's outline, in the same
  folder. Tony judges them in Google Earth on the web. If they cannot be made to
  hold, stop and tell him; the page says "They are striped on the map."
- INADEQUATE EVIDENCE: gray, the key's own (`INADEQUATE_EVIDENCE_RGB` is there
  from November; check it against page 9).
- The key picture gains both.
- Pictures: the key; one map for each period; the close-up in step 4; the close-up
  with dots in step 5; the close-up with IPC's symbols in step 7, for April - July,
  where all four stand. One frame for the three close-ups, worked out from the
  data: every area with people in Phase 5 in December - March, padded, so that
  Rubkona, which step 5 names, is inside. The dashed box in step 3 is that frame.
  Names written on the close-ups: the areas the steps name.

## 2.5 The page, the map and the card

- `earth/food_insecurity_ssd.html`, by part A of the words file; the KMZ is
  `data/food_insecurity_ssd_blockbuster.kmz`. No Plotly teaser for this country.
- THE GOOGLE EARTH LINK DOES NOT EXIST YET. Order: build the KMZ; Tony imports it
  as a new project, "South Sudan", shares it with anyone who has the link, and
  gives the link; it goes into the country's module; the page is built again; then
  the push. The build refuses to write the page with no link.
- IN THE SAME STEP Tony opens the new project on his phone and looks at the Risk of
  Famine symbols: the whole X clear of the dot, a tap on each opening its own
  pop-up. Only when that is right does he import Sudan's new map into his "Sudan"
  project (the old folder deleted first, from its three-dot menu; the project and
  its link stay). Both are done in a browser, on the web version.
- THE BUTTON'S VIEW, as Sudan's in session 1, two addresses. To start from, by
  Sudan's proportions: a computer 7.9, 27.5, 3000000; a phone 4.1, 29.4, 4650000.
  The data= part is copied from the address Google Earth shows once the new
  project is open. Tony's look sets the last numbers. The phone's app does honor
  the view: Sudan's opened right on his phone on December 30.
- IPC's note on borders stands in the map's "i" pop-up too, whole.
- The drivers in the "i" pop-up are the report's own headings (page 3): Climatic
  shocks; Low agricultural production; Economic crisis; Displacement and returnee
  influx; Conflict and insecurity.
- The card, `food_insecurity_ssd`, made as Sudan's is and in the same hall:
  "featured" and "front_page" true, "front_until" 2027-03-31, "front_line" the words
  file's. The page puts the newest card first, so it will stand first of four. Tell
  Tony so.

## 2.6 Checks

- Sudan byte-identical at the move. At the end it differs in 2.1a's four things and
  nothing else, and the differing lines are printed: one paragraph and two footer
  lines on the page; in
  the KMZ, the symbol's picture, its style line, the pin's label and
  the two lines at the foot of its pop-up. The seven pictures stay
  byte-identical.
- Every sentence of parts A, C, D, E and F on the page or the map to the letter; each quotation in the PDF at
  its page; one planted changed word caught.
- Planted faults, each caught by name: an unknown phase; a Famine area drawn white;
  a gray area drawn as Phase 4; a Risk of Famine name missing; a wrong period date.
- No sideways scroll at 360 and 375 px. Tier-1 stays 0 on the active build path.
- "Front page" and "Front page editor" pass with four cards. Both maintenance runs;
  each report at the bottom of its output given to Tony whole.

## 2.7 Records

- L-001, L-070 and L-615 (the front page's cards): Now, rulings and findings; delete
  nothing. A handoff naming each item written in. Not Where We Are.
- earth-system-pipeline goes to 1.4, in this session's one bump (its cap is 199
  lines: move old lines to their home first). It gains:
  1. WE ARE NOT THE AUTHORITY, in Tony's words above. A page about people's
     suffering names its authority near the top, with a link.
  2. THE BACK-CHECK, sentence by sentence, before Tony reads: use the source's own
     words where it has them; a quotation stays with the period and the place it
     was written of; nothing cut that narrows or widens it; no word softer or
     harder than the source's; a comparison the source does not make comes out.
     (The case: IPC's June - September scenario stood under October - January on
     Sudan's page from November 14, and three readings had passed it.)
  3. A second country: its own module, and an unknown phase stops the build.
  4. THE VIEW: Google Earth on the web frames a file by its extent and covers the
     left third with its list (a phone, the lower part). The page's button carries
     its own view in the address, one for a computer and one for a phone.
  5. THE SYMBOL IN THE PHONE'S APP: what the trial of 2.1a found, whichever way.
- NOT THIS JOB: the rest of the credits page (L-086);
  the old Sudan map in Storage (L-616, the hall's cleanup); an update tool; a
  combined view; Chad, the Central African Republic and Ethiopia, not ruled.

## 2.8 Tony's look

Google Earth on his computer: the stripes, the gray, the three periods. Google
Earth on his phone: the symbols clear of the dots and the pin's label whole, on both maps. Sudan's page, step
6, the new paragraph. South Sudan's page on his phone, all eight steps and both source links in the footer. The front page
with four cards.

Planning search: December 29, 2026, at orrery cc808bc4; searched "South Sudan",
"food_insecurity", "food insecurity", "IPC", "earth_system", "gallery_metadata",
"scenarios_food", "earth/food", "Earth Science"; named L-001, L-070, L-615, L-086,
L-616; left out L-504 (the orrery's clock: no reading of the clock is left in these
files), L-530 (the other layers on the web) and L-531 (the Earth Science room),
which touch other pages, L-522 (The Project's sentence on the generators stays
true), and L-060 (El Nino).

Written December 29 and amended December 30, 2026 with Anthropic's Claude Opus 5.6,
coordinating.
