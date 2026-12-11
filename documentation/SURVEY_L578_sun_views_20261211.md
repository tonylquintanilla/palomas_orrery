<!-- Doc-Kind: hand | Survey and plan for the Sun's three views (L-578, visitors may stop at the opening view), push 2 of the lobby build, with Tony's three additions of Dec 11 (the Sun link naming a guide, the guide walk's library, the guide walk run). Written by a Code session, Claude Opus 5.5. No code changed yet. -->
# Survey and plan: the Sun's three views (L-578), push 2

Built on website a38fc16af3067fbded9713a3f34d5c1e905f0c4b at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main) and orrery ed93aeaf978d2cda07e4f72aa1dd0bda9e46e702 at
https://github.com/tonylquintanilla/palomas_orrery (branch main), both
read 2026-12-11 in Tony's folders, each equal to GitHub. The website's
folder is clean. The orrery's has one edit waiting, in Tony's own run
record copy (`WHERE_WE_ARE_12-10-26_1627_run_record.md`), which does not
stop a session.

Brief: `documentation/BRIEF_L578_sun_views_20261211.md` (orrery).
Skills read (repository copies): interactive-exhibit 1.50,
gallery-cache-builder 1.28, safe-file-editing 1.16, agentic-pre-test
1.4, ledger-and-session-records 1.25.

## 1. The brief's precondition holds

Push 1 is on GitHub as 0619f979 (Dec 11, 19:04 UTC). The website's next
night ran after it, at a38fc16a (19:43 UTC). Its record,
`data/nightly_run_record.json`, is written only on a clean night: 62 of
62 rows PASS, the swap ok, one hold (Parker, held since Dec 10, as
before).

## 2. The cut against the real Sun scene

I built the Sun's traces with the real renderers and today's
`data/objects_config.json`, as the Arrival check does. Each key in the
approved cut is drawn, with these notes:

| The cut says | Served key | Reach (AU) | Box cut today |
| --- | --- | --- | --- |
| photosphere | `photosphere` | 0.00465 | yes |
| chromosphere | `chromosphere` | 0.00466 | yes |
| corona | `corona` | 0.0897 | cut at the name (see 5) |
| alfven_surface | `alfven_surface` | 0.0916 | yes |
| alfven_surface_range | `alfven_surface_range` | 0.0930 | none |
| streamer_belt | `streamer_belt` | 0.0923 | none |
| termination_shock | `termination_shock` | 98.3 | yes |
| heliopause | `heliopause` | 121 | yes |
| core | `core` | 0.0012 | yes |
| radiative | `radiative` | 0.0033 | yes |
| roche_limit | `roche_limit` | 0.0160 | yes |
| zodiacal_dust | `zodiacal_dust` | 5.19 | cut at the name (see 5) |
| the Oort cloud's shells | `hills_cloud_torus`, `outer_oort_clumpy`, `galactic_tide` | 16,800 to 99,700 | none |
| the Hill sphere | `gravitational` ("Gravitational Influence", the `hill_sphere` group's only member) | 140,000 | yes |

NOT IN THE CUT: `galactic_plane` ("Galactic Plane"), served in the Oort
cloud's group and stamped as a shell. It is a ring at about 102,000 AU
with the galaxy's two poles and the direction of its centre. By the
brief's stop, it is not placed by judgment: decision B.

THE GUIDES the Sun's scene builds: one row, "Sun: Rotation Axis" (the
key a shared link gives it: `sun-rotation-axis`). It draws the pole
line, the curved arrows showing which way the Sun turns, and a marker
whose box gives the rotation period and the differential rotation (the
equator turning faster than the poles). It reaches 0.0072 AU, about 1.5
solar radii. No other guide is built for the Sun. Earth's Sun line and
day-night line are Earth's and stay so. Which views draw the axis:
decision A.

## 3. How `?exhibit=sun` opens today, and every way in

Today `?exhibit=sun` opens the Solar System view, the same as the main
button. This is L-535's session of Nov 15: your "Yes, like Home"
(recorded on L-514 (the Mars room)). The Sun's shells are rows among
the bodies, by distance (L-515), and are not a fold under the Sun's
row.

| Way in | Today | After this push |
| --- | --- | --- |
| The gallery card "Solar Structures" (`gallery_metadata.json`, live `interactive.html?exhibit=sun`) | the Solar System view | the Sun's World view |
| Studio's scene list (`json_converter.py` reads `EXHIBIT_ADDRESSES`) and the card tool (`scene_card.py`: "Solar System, on the Sun") | offers the address | the same address, now the Sun's close-up |
| The front page's Sun row | none yet (push 3) | none yet |
| The first visit's guide | never runs on `?exhibit=sun` (`first_guide.js`, `plain()`) | unchanged |
| Center on the Sun, and the trail's "Solar system" | Home, the Solar System view | unchanged, no views (as Center on Earth from the Solar System view) |
| A shared link `?exhibit=sun&show=...` | the root with the link's rows | the link's rows kept, the view control with none pressed, as Earth's since push 1 |
| A saved picture's Back to `?exhibit=sun` | the fold kept, the root's kept ticks put back | the fold kept, World again; the root's kept ticks are not taken (as `?exhibit=earth`) |
| The guest book's counts (`smoke_guestbook.js`, `test_guestbook_updater.py`) | count the address | unchanged |

WHAT L-535 RETIRED, AND WHAT COMES BACK. On Nov 15 the Sun's arrival
block went from ["photosphere"] to [] by your ruling "the shells or
the symbols ... i would say symbols" and "the crust view is a legacy
default ... that view should be the visitor's to chose". Then
`?exhibit=sun`'s close-up was dropped for Home. This push brings back a
close-up on `?exhibit=sun`, with the photosphere and chromosphere
drawn, by your ruling of Dec 11. Earth went the same way on Dec 10 to
11. Nothing else comes back: the arrival block stays [], Center on the
Sun stays Home, and the old code that `openingOfSunObsolete` marks
stays obsolete. The skill's sentence "the Sun's Center on and
`?exhibit=sun` are the Solar System view" becomes half wrong; see
decision F.

## 4. What the page needs (a plan, no code yet)

Earth's views are written for Earth by name in about ten places in
`interactive.html` (the rows a step decides, the frame's centre, Reset,
the box's cut, the warnings). The plan is one variable,
`ROOM_VIEWS_BODY` ("earth", "sun" or none), read from the address by
`RoomViews` (a new `bodyOf(search)`; `shown` stays true for both rooms).
Each Earth-only place reads it. What is Earth's alone stays Earth's:
the Sun line, Earth's shared-link keys, Center on Earth.

- THE SUN'S ROWS A STEP DECIDES: the Sun's own shell rows and its
  rotation axis (the shell rows with no `under`), never a body. A body
  the visitor ticks is the visitor's.
- THE OPENING: no body ticked (as `?exhibit=earth`). The first step's
  rows are ticked, the view is centred on the Sun, and it is framed on
  them. The trail reads "Solar system". Home is unchanged.
- THE FRAME: the room's own measure, a shell by its whole drawn shape
  at 10 percent (L-558 Part 4; `SHELL_FRAME_MARGIN`), as every Go To on
  a Sun shell frames today. The brief says "plus 20 percent", but in
  this room 20 percent is for a body's orbit. Earth's World reaches 20
  percent only through the Moon's orbit; its shells are framed at 10.
  Measured with the real traces: World's opening is 0.0079 AU (1.7
  solar radii) if World draws the axis, 0.0051 AU if not. Measured's
  opening, which only Reset reaches (a step
  change keeps the camera), frames the heliopause at 133 AU, where the
  inner shells are too small to see; Everything's frames the
  gravitational sphere at 154,000 AU. Decision D.
- RESET: back to the pressed view's opening (or World after a shared
  link), as Earth's since push 1, no longer the Solar System view.
- THE BOX: cut for the Sun's own shells (no `child_of`), as Earth's
  are for Earth's fold.

THE SERVED STEPS, written by `store_writer.add_views` (it already
accepts every key above for the Sun):

| Step | drawn | guides | moon | grid | box |
| --- | --- | --- | --- | --- | --- |
| World | photosphere, chromosphere | per A | false | false | description |
| Measured | World's + corona, alfven_surface, alfven_surface_range, streamer_belt, termination_shock, heliopause | per A | false | true | figures |
| Everything | Measured's + core, radiative, roche_limit, zodiacal_dust, hills_cloud_torus, outer_oort_clumpy, galactic_tide, gravitational (+ galactic_plane per B) | sun-rotation-axis | false | true | whole |

## 5. The box at three depths: what cannot be cut so

markBox (in `feature_renderers.js`) marks where a box may be cut. A
renderer change marks only; no word changes. Named by kind:

- CUT NOW, AS WANTED: core, radiative, photosphere, chromosphere,
  roche_limit, alfven_surface, termination_shock, heliopause,
  gravitational.
- NO MARKS, BUT THE TEXT SPLITS CLEANLY (name, a paragraph of
  description, then the figures, then notes). I add marks:
  hills_cloud_torus, outer_oort_clumpy, galactic_tide; galactic_plane
  if B draws it. streamer_belt splits after its description, but its
  figure lines and notes interleave. So its figures cut is the whole
  box.
- CANNOT BE CUT SO: corona, zodiacal_dust, alfven_surface_range. Their
  numbers sit inside the description's own sentences ("at the Alfven
  surface, about 19.7 solar radii (13,700,000 km, 0.092 AU) ... it
  becomes the solar wind"). Today the corona's and the dust's cut falls
  right after the name, so in World a visitor who ticks one would read
  its name alone. Decision E.

## 6. Words, records and tools

- NO NEW WORDS FOR A VISITOR. The control's labels are the served
  World, Measured and Everything. The streamer belt's own description
  already says it is "seen at a total eclipse", so I propose no new
  line. The `_declared` texts below are the file's record, not read by
  a visitor; drafts are in section 9.
- EARTH'S `_declared`. The writer refuses every `_declared` by design
  ("the file's own record of why a block exists"). Correcting Earth's
  needs one narrow new function, `restate_views(text, slug, declared)`.
  It writes a views block's `_declared` and nothing else, reads the
  file back, refuses a room with no views block, and refuses non-ASCII.
  It gets a test and its refusals.
- THE SKILL (brief item 5). interactive-exhibit has no section on a
  room's three views: push 1 wrote them into the as-built
  (`INTERACTIVE_AS_BUILT.md`, "A room's three views"), not the skill.
  The website's door says a gallery session reads the orrery and edits
  only its ledger and Where We Are. Decision F.
- THE SUN'S SECOND PASS. The road's item 16 lists the planets only; the
  Sun is not on it. The second pass is held on L-558 (the folds after
  Mars). I record your two moves out (the Oort cloud, and the zodiacal
  dust "arguably"), with your words, there and on L-578. Whether the
  Sun joins item 16 is the road: decision G.

## 7. Your three additions

1. A SUN LINK THAT NAMES A GUIDE. The scene-address walk gains a link
   `?exhibit=sun&show=photosphere,sun-rotation-axis`. It must open with
   both rows ticked, the views control with none pressed, and no "This
   link asks for ..., which this room no longer shows" note. The walk
   also reads the address back after a tap, and a planted page that
   drops the axis must fail it.
2. THE GUIDE WALK'S LIBRARY. After your word: in
   `C:\Users\tonyq\palomas_orrery_guide_walk` (its own folder, never
   `palomas_orrery_walks`), `npm init -y`, then
   `npm install playwright@1.48.2 plotly.js-dist-min@2.35.2`. I set
   `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1` for the install, so Playwright
   does not fetch its own Chromium (about 150 MB). The walk runs in your
   Chrome (`WALK_CHANNEL=chrome`; your Chrome is 159.0.8154.58).
   The pinned list: `tools/headless/guide_walk_library/` beside
   `walks_library/`, holding the install's `package.json` (with a
   description line saying what it is for and where it is installed) and
   `package-lock.json`, checked against the install with `npm ls`. It is
   recorded in the as-built's walks list, where `walks_library` and
   `walk_first_guide.js` are named (it says "the scratch folder" today),
   and in the walk's own header.
3. THE GUIDE WALK ON THIS BUILD. Run after the build on today's Solar
   System payload, its whole: two sizes upright, two sideways, and the
   front page. Its result is reported by step, or "not run" with the
   reason (for example, if Chrome 159 will not start under Playwright
   1.48).

## 8. The checks

- `smoke_arrival.js`'s views section, for both rooms. For the Sun: every
  name against the real Sun scene, the nesting, the cuts, the views
  read on every `?exhibit=sun` and no other room, and a planted break (a
  misspelt Sun key) caught by name.
- `smoke_hover_budget.js` (the box goes through `roomViewBoxText`).
- `test_store_writer.py`: `add_views` on the Sun; a refusal (a Sun step
  naming Earth's `crust`); `restate_views` and its refusals.
- The walks. Scene address: addition 1; a plain `?exhibit=sun` opening
  World; Reset after a link. The drawer walk's section 27 (today it
  holds that `?exhibit=sun` is the Solar System view): `?exhibit=sun`
  opens World, no body ticked, framed on its shells. Also the shell
  Reset walk (its "sun" case), the drawer order walk, and the guide walk
  (addition 3).
- `gallery_maintenance_run.py` whole, every row not PASS named.
- YOUR PHONE LOOK, upright: the Sun's World view on arrival; Measured
  and Everything by the control; one box at each depth; Reset.

## 9. Decisions for you (my recommendation first)

A. THE ROTATION AXIS (the Sun's one guide). Recommended: Measured and
   Everything. The Sun's rotation and its differential rotation are
   measured by tracking sunspots, as Earth's axis waits for Everything.
   Or: all three views.
B. THE GALACTIC PLANE (not in your cut). Recommended: Everything,
   beside the Oort shells it explains (the galactic tide is drawn
   against it). It leaves the Sun's fold with the Oort cloud on the
   second pass.
C. NO NEW SENTENCE for a visitor. Recommended: none (section 6).
D. THE FRAME at 10 percent for the Sun's shells, the room's own measure,
   not 20. I correct the as-built's Earth sentence that says "plus 20
   percent" of its shells. Or: 20 percent for a view's opening only.
E. CORONA, ZODIACAL DUST AND THE ALFVEN RANGE. Recommended: each shows
   its box whole at every depth, since its numbers live in its
   description; today World would show the corona's name alone. Or:
   their description only, numbers and all, in World too (the same thing
   in practice).
F. THE SKILL. Recommended: this session adds the section "A room's
   three views" to interactive-exhibit (Earth and the Sun). It also
   corrects the sentence on `?exhibit=sun` and Earth's opening, and
   moves version entry 1.48 to `SKILL_HISTORIES.md` to stay within its
   cap of 738. That is an orrery edit, an exception to the website's
   door, made only on your yes; the reinstall to your account is then
   owed. Or: an orrery session does it after this push.
G. THE ROAD. Recommended: add "the Sun (its fold: the Oort cloud and
   the zodiacal dust move out)" to item 16, in place, within Where We
   Are's cap. Or: leave the road and keep it on L-558 only.

Drafts of the two `_declared` texts (the file's record):
- Earth: "Drawing choices for a room's three views (L-578), read by the
  page on every ?exhibit=earth since Dec 11, 2026 (a pilot behind
  ?views=pilot from Dec 9), not measurements, so there is no
  orrery_constant link." The rest as it is.
- The Sun: the same frame, "read by the page on every ?exhibit=sun",
  citing your rulings of Dec 11 (10:10, 10:22, 10:29) and
  BRIEF_L578_sun_views_20261211.md.

## 10. The files the build would touch

Website: `interactive.html`, `gallery/room_views.js`,
`gallery/feature_renderers.js` (marks only), `tools/store_writer.py`,
`tools/test_store_writer.py`, `data/objects_config.json` (by the writer
only), `documentation/smoke_arrival.js`,
`documentation/smoke_hover_budget.js`, `tools/headless/walk_scene_address.js`,
`tools/headless/walk_solar_system_drawer.js`,
`tools/headless/walk_first_guide.js` (header),
`tools/headless/guide_walk_library/` (new), `INTERACTIVE_AS_BUILT.md`;
possibly `walk_shell_reset.js`, if its "sun" case is stale.
Orrery: `LEDGER_CONSOLIDATED.md` (L-578, L-558), `WHERE_WE_ARE.md`, this
survey filed in `documentation/`. The skill and `SKILL_HISTORIES.md` are
edited only on F.

Nothing changes the Solar System room's own opening, the main button's
view, or the orrery's code.

Written December 11, 2026 with Anthropic's Claude Opus 5.5.
