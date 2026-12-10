<!-- Doc-Kind: hand | Brief for the build session that pilots a room's three views (World, Measured, Everything, L-578) in the real Earth room on the website, behind a pilot-only link: the view lists served, the view control, the text box at three depths from words already served, checks, then Tony's phone and a silent friends' test. Comes before the lobby build. Written in a talk-only session in the claude.ai app. -->
# Brief: a pilot of the three views in the Earth room (L-578), December 9, 2026

Type: BUILD (website). Talk-only session wrote this; no code written.

Built on orrery f9f1422b3b9ce78187ba1e38894b3b1834b18991 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website fda2f3657ff3fbcf1f1c732c50535532d947d59c at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (both HEADs
read 2026-12-09). Read both again at session start: a night or a push may
have moved them.

Tony's local folders: orrery
C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
gallery
C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Companion documents, in the orrery's documentation/:
- DESIGN_L578_rooms_in_the_tree_20261208.md, the design record. Its
  section "A room's three views" is this pilot's specification, with the
  Earth room's cut approved Dec 9.
- The design canvas "Paloma's Orrery front page ideas"
  (https://claude.ai/artifact/V15CELWXufQDr3d55kjZ5X), artboards R2 (the
  World view) and R3 (the Measured view). Tony can show them.
- BRIEF_L578_lobby_build_20261209.md waits behind this pilot.

Skills this work fires: interactive-exhibit (the room, what it opens on,
the shell keys, the touch path, the phone sequence, the walks),
provenance-discipline (no fact typed in the page), safe-file-editing,
and ledger-and-session-records for the close.

## Why a pilot

Tony, Dec 9: "Before we do the build let's do a pilot of the 3 views
using the earth room. Then I can test it at full scale." The three views
were designed on paper and reviewed only by language models. The pilot
puts them in the real room, with the real renderer and real data, where a
person holding a phone can judge them. Nothing changes for a visitor who
comes in the usual way.

## What the pilot shows

One control on the Earth room, three steps: World, Measured, Everything
(draft words). Each step changes what is drawn and how deep the text box
goes. From the record, approved Dec 9:

| View | Drawn | The text box a tap opens |
| --- | --- | --- |
| World | The globe (the crust's surface, as drawn today), the Moon and its orbit, the Sun's direction and the day-night line. No axes, no grid. | The feature's name and its served `description` |
| Measured | World, plus Lower and Upper Atmosphere, Exosphere / Geocorona, Low Earth Orbit (both edges), the Geostationary Belt, the magnetosphere (Magnetopause, Bow Shock, Magnetotail) and the Van Allen belts. The grid and its spacing chip as today. | The name, `description` and `about` |
| Everything | Everything the room has today: the interior shells, the Crust as a layer, the Hill Sphere, every axis and mark. | The box exactly as today |

Names are the served ones (data/solar-system/feature_configs.json, Earth).
On a phone there is no hover: a finger's tap opens the marker's text box
(L-523, tapping on the phone), so the three depths are three depths of
that one box. The words already exist and are already approved; the pilot
writes none.

The World view opens framed on the globe, as the room does today. The
Moon is then a zoom out away. Whether that reads better than a frame
holding the Moon is one thing the pilot is for.

## What this build does

1. **Survey first (read only), then report and wait for Tony's word.**
   - Base check per the protocol; the website folder clean.
   - Earth's arrival block today (data/objects_config.json: `"drawn": []`,
     `"moon": false` at fda2f365) and the code comment in interactive.html
     that still speaks of "eight arrival shells". Say which the page obeys.
   - Where the three view lists should be served. They are drawing choices,
     so by the skill's rule they are served, not coded: propose a place
     beside Earth's arrival block, written by `tools/store_writer.py`, and
     what its allow list and `documentation/smoke_arrival.js` need to know.
   - How the box is built from `description`, `about` and the rest
     (gallery/feature_renderers.js, its `descLine` and the shell builders),
     and the smallest change that lets a view cut the box after
     `description` or after `about`. Earth's guides (axis, Sun line,
     terminator, Moon arc) are built in gallery/earth_geometry.js: say how
     their boxes cut.
   - The pilot link's parameter (proposed `?exhibit=earth&views=pilot`),
     and how gallery/scene_address.js carries it in a shared link.
   - Which pieces of the shared chrome the control touches (the drawer,
     the + and - buttons, Reset, the HUD), and what each does in each view.
   - Size it: name the files the pilot edits and any new file.

2. **The view lists, served.** Written by the store writer, never typed in
   the page. A view list names shell keys, as `drawn` does, plus the
   frame elements and the Moon.

3. **The control, behind the pilot link only.** Without the parameter the
   room is unchanged, byte for byte in what it draws. With it, the room
   opens on World. Changing view keeps the camera (a scene relayout
   carries the live camera, interactive-exhibit). The drawer follows the
   view: a shell outside the view is unticked, never removed from the
   drawer. Reset returns to the view's own opening.

4. **The box at three depths,** cut from the served words as in the table.
   Nothing is rewritten.

5. **Checks.** Both walks (Drawer walk, Clock walk) and their counts in
   the closing report; `smoke_arrival.js` and `smoke_hover_budget.js`
   green; a check that the room without the pilot parameter is unchanged;
   the headless recipe at phone width, upright, for each view, with
   screenshots for Tony.

6. **Tony's phone, then a silent friends' test.** Tony looks at each view
   on his own phone, upright, by the skill's phone sequence. Then he hands
   the phone to friends, opens the pilot link on the World view, and says
   nothing. That test, not another model's reading, decides whether the
   World view is ready for the other rooms (the record's Sequencing).

## Not in this pilot

- The room's label and big idea, and the header naming the room. The
  draft label invites "Tap a layer to look inside" while the interior
  sits in Everything; the pilot is meant to show where the interior
  belongs before a label is written.
- A scale bar, a key, or any new instrument in Measured.
- Any other room, the lobby, the Sun-direction indicator of the second
  pass, the program file names fix and its check (the Earth Sun line's
  source line still names render_orbits.py in Everything; record it).
- Any change to how Earth is drawn (the dots).

## Open for the pilot to answer

- Whether the room's big idea, rather than each feature's tag (seen,
  measured, inferred), should choose what each view draws (Fable's review
  of Dec 9, in the record).
- The World view's frame: the globe close up, or the globe with the Moon.
- The three steps' words.

## Tony's actions

- (do) Commit and push the design record and this brief in the orrery,
  with the lobby brief and REVIEW_L578_rooms_gemini_return_20261209.md
  if still uncommitted.
- (do) Run the build session from this brief, in the website folder.
- (decide) Approve the survey's plan before anything is edited.
- (do) The phone look of each view, then the silent friends' test.
- (do) Commit and push the website's changes.

Brief written December 2026 with Anthropic's Claude Opus 5.5.
