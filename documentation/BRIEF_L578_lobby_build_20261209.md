<!-- Doc-Kind: hand | Brief for the build session that puts the approved front page (design A3, L-578) on the website: the lineup of worlds as the lobby, the way in at the top, More to explore with the halls' pictures, Featured moved into the halls, and leaving Tony's own visits out of the analytics. Also records, for the ledger, what the reviews sent to the second pass and the third pass. Written in a talk-only session in the claude.ai app. -->
# Brief: the lobby build, front page A3 (L-578), December 9, 2026

Type: BUILD (website). Talk-only session wrote this; no code written.

Built on orrery f2fa322a3fedf1a239b0cf52a2d79c734f39713e at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website fda2f3657ff3fbcf1f1c732c50535532d947d59c at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (both HEADs
read 2026-12-09). Read both again at session start: a night or a push may
have moved them.

Tony's local folders: orrery
C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
gallery
C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Companion documents, all in the orrery's documentation/:
- DESIGN_L578_rooms_in_the_tree_20261208.md, the design record. Its
  "The front page (ruled Dec 9)" section is this build's specification.
- The design canvas "Paloma's Orrery front page ideas"
  (https://claude.ai/artifact/V15CELWXufQDr3d55kjZ5X), artboard A3. Tony
  can show it; a session cannot read it from the repository.
- The three newcomer reviews: the Claude review of Dec 8 (in the record's
  "Why"), REVIEW_L578_newcomer_gemini_return_20261209.md and
  REVIEW_L578_rooms_gemini_return_20261209.md.

Skills this work fires: gallery-pipeline (index.html, the lobby, the
cards, gallery_config.json), interactive-exhibit (what a door opens, the
rooms' addresses), provenance-discipline (every factual sentence and
count on the new page), safe-file-editing, and ledger-and-session-records
for the close.

## Settled before building

The lineup is built as plain page rows, as design A3 draws it: a dot, a
name, one line and a chevron per world, each row a link (Tony, Dec 9). It
appears at once, reads well on a phone, and needs no chart library. The
record's earlier "2D Plotly chart" stands for the other halls' floor plans
only.

## What this build does

1. **Survey first (read only), then report and wait for Tony's word.**
   - Base check per the protocol. The Pluto Part 4 work and night
     8bd68ff6 were open on Dec 8: confirm both are settled and the
     website folder is clean before anything is edited.
   - For each world in the lineup (the Sun, Mercury, Venus, Earth, Mars,
     Jupiter, Saturn, Uranus, Neptune, the Pluto system), find the address
     that opens it today: the Sun and Earth rooms as they are, each other
     planet in its first-pass planet-and-moons view. Name any world with
     no working address. Every door must open something real.
   - Find where the lobby's words live (gallery_config.json's "sentence"
     and "name_note", the guide's words) and propose where the new words
     go, so each sentence has one home and none is typed twice.
   - Find what Featured holds and which hall (door) page each card belongs
     to.
   - Find the analytics tag on index.html and interactive.html (the Dec 8
     survey found it on those two pages only).

2. **The lobby (index.html), as design A3,** top to bottom:
   - The name with About; the two served lines, unchanged; "Also here:
     Earth's changing climate, measured, and our nearest stars."; the line
     about Paloma, moved up from near the bottom.
   - "Show me around" as the main button, with "Opens the Solar System with
     a short guided tour." under it. The Tutorial switch shows only to a
     returning visitor, who sees "Explore the solar system" in the tour's
     place, as today.
   - "Everything in the orrery", described as the full list of every body,
     once.
   - The "What to expect inside" card: each world has its own room; a room
     is a live 3D chart, so drag to turn it, use the + and - buttons to
     zoom (Plotly takes no finger zoom on the site; Tony, Dec 9), and tap
     anything for its name and story; each room opens on the world you
     chose, and zooming out shows how far away everything is; the first
     room takes a moment to load. Give the load time as a number only if
     it is measured in this session on Tony's phone; otherwise no number.
   - The lineup: "The solar system today", "Order true, not to scale", the
     worlds in order from the Sun with the asteroid belt and the Kuiper
     belt as bands (no chevron: they are not rooms), Earth marked "You are
     here", the Oort cloud as "much farther", and Travellers (comets and
     spacecraft) as a row of its own. One chevron sign for "opens a room",
     used the same everywhere, the halls included. AMENDED DEC 10 (below):
     the belts' bands and the Travellers row each open the list at their
     group; Earth's row opens its three views.
   - More to explore: the Earth System and the Stars, with their pictures
     and sentences, as today's strips.
   - The guest book, the footer, the menu, Share, the About panel and the
     moon-and-doves wall, as today, with the soft shadow on small captions
     where they cross the doves.

3. **The lineup's one-line labels are factual claims.** Each sentence gets
   its source under provenance-discipline, or comes out; nothing is typed
   from memory. A moon count is the number of moons the site draws for
   that world, read from the served data when the page is built, never
   typed, and the line says "shown" so it is not read as the planet's
   total. The design record's "First-draft labels" are the starting words.

4. **Featured leaves the lobby.** Each card moves to its own hall's page.
   Nothing is deleted.

5. **Leave Tony's own visits out of the analytics,** and nothing more: the
   `?me` flag from the Dec 8 survey's plan (one small shared file both
   tagged pages load; `?me` on, `?me=off` off; inside try and catch; when
   on, Google's script never loads). The `scene_ready` and `tree_open`
   events are dropped for now (Tony, Dec 9): at about 27 visitors a month
   they cannot say anything for months.

6. **Checks.** Every door opens what the survey found; the page at phone
   width (about 390 px) and on desktop; no console errors; with `?me`
   set, no request to Google. Then Tony's look on his own phone (Mode 5).

## Amended December 10, 2026 (Tony's rulings in a coordinating session)

Amended on orrery 8f83d82a4f19050e22a24b4e021a191a1fef15d4 and website
dcda17c53ab6911bdd4dd165af804b13b0f46c96, both read live 2026-12-10.
Where this section and the points above disagree, this section holds.

A. **The order changes.** The lobby goes up before the friends' test, not
   after it (Tony, Dec 10, 11:40: "before that i would like to move ahead
   with the front page redesign"). The friends then test the whole
   entrance.

B. **Earth's row opens its three views.** The pilot of Dec 9 and 10
   (website f7b4ec2d and 88d5da95, behind `?exhibit=earth&views=pilot`;
   Tony's phone look, "looks right") becomes Earth's room as the lobby
   opens it: World first, then Measured and Everything (Tony, Dec 10:
   "connect the three views to the earth room"). The plan says what the
   pilot switch becomes, and what a visitor sees who arrives by an older
   `?exhibit=earth` link. The Sun's three views are NOT in this build:
   its features have not been sorted into seen, measured and inferred,
   which is a design step for Tony first. Every other planet's row opens
   its first-pass view, as point 2 says.

C. **A line can open the list at a group.** The reason, Tony's, Dec 10:
   a row that drew the whole group (every comet, every spacecraft) would
   duplicate the tree; the row should bring the visitor "to that part of
   the tree, and then the visitor can choose what they want to see."
   - Read on Dec 10 (website dcda17c5, not run): the address already
     carries the scene (`show=`, `at=`, `centre=`; gallery/scene_address.js,
     `sceneAddressWrite` in interactive.html), so a link can open what is
     drawn. No address word opens the list at a group. The list's groups
     fold open, a group row only folds and draws nothing
     (gallery/solar_system_drawer.js, "PARENT GROUPS"), and the list's
     search already unfolds a chosen group (`searchOpen`).
   - The build: one address word (for example `open=comets`) that opens
     the room with the list showing and that group unfolded, nothing
     added to the drawing. The Travellers line becomes two lines, Comets
     and Spacecraft; the asteroid belt and the Kuiper belt bands open
     their groups the same way. The Oort cloud stays a label unless the
     list has a group for it.
   - Front-page links carry no `at=`, so they open on today.
   - The sign for a line that opens the list, not a room, is the plan's
     to propose and Tony's to see on his phone: Tony's Dec 9 rule, one
     chevron for "opens a room", stands.
   - Shown on a phone: what the room looks like with the list open over
     it, for each such line.

D. **The comets fold into two groups, closed and open** (Tony, Dec 10,
   15:41: "Closed and open with JPL classification in the information
   field."). Corrected 16:40 on the coordinating session's three points,
   each read in CHECK_L443_drawer_classes_20261026.md.
   - The groups already follow JPL's Small-Body Database class, read as
     `object.orbit_class` (L-443). Today Comets opens onto six sub-groups
     (served data/objects_config.json, read Dec 10): Encke-type (1),
     Jupiter-family (4), Halley-type (1), Other comets (8), Hyperbolic
     (10), Interstellar objects (3). Tony found that even he had to open
     each to find a comet. Two groups is a MERGE of these; no dividing
     line changes:
     closed = Encke-type, Jupiter-family, Halley-type and Other comets (14);
     open = Hyperbolic and the three interstellar objects (13).
     The groups' visitor words are Tony's to approve, with their sources.
   - Membership is read from `object.orbit_class` at JPL, live, in the
     plan; the plan prints each comet with the class read and the day.
     The orrery's osculating cache is another date and is not the test.
   - C/2025 K1 stays split: piece C is COM (closed); K1, K1-B and K1-D
     are HYP (open). The plan shows Tony that split, by name, before
     anything is built.
   - Each comet's box keeps its JPL class: today the class sentence is
     the group's "about" (for example "Halley-type: a comet that returns
     after decades to centuries; JPL names the class for Halley's
     Comet."), and a body's first bullet is its group's class. When the
     class stops being a group, that sentence moves into each comet's own
     box, unchanged, with its source.
   - 'Oumuamua is HYA, "Hyperbolic Asteroid", not a comet class. The plan
     PROPOSES, for Tony's approval, 'Oumuamua's class sentence, and what
     the boxes of 2I/Borisov and 3I/ATLAS carry (both HYP) beside the
     interstellar sentence ("The I in 1I, 2I and 3I stands for
     interstellar...").
   - For the plan to read, not decide: where the groups are set (the
     orrery's entries and the export, or the website alone), and whether
     the orrery's own window shares them. A change in the orrery is
     defined there first and reaches the website by the export. If the
     orrery's window would change too, say so and stop: that is Tony's.
   - Spacecraft has sub-groups too. The plan lists them with their
     counts for Tony; nothing changes there in this build.

E. **Separate pushes.** The survey proposes the build as three pushes,
   each checked and looked at on its own: the lobby page with the new
   address word (C); Earth's three views (B); the comets (D). It gives
   their order and what a visitor sees between them.

## Amended December 10, 2026, night (Tony's rulings, a coordinating session)

Amended on orrery 16d853170fa192cf101c4d9de35cecaa20db05cb and website
1dc2b01c90040c59fda8cb04220d915dc2b7067b, both read live 2026-12-10,
about 23:45 Chicago, by Claude Opus 5.5. Where this section and the
text above disagree, this section holds.

A2. **Part A is withdrawn: the friends' test is not tied to the lobby.**
   Part A read Tony's 11:40 words as putting the lobby ahead of the
   friends' test; they named the BepiColombo refit. Asked to decide,
   Tony answered in his run record: "as the opportunity presents". The
   test runs when he can arrange it, on whatever the site then shows.
   The order of builds, Tony, Dec 10, 21:29: "After El Nino we should
   work on the front page and the three views."

F. **The Spacecraft group moves into Earth's part of the list.**
   - Tony's words: at his BepiColombo phone look, Dec 10 evening, in his
     run record, "move the Spacecraft row to be directly under Earth
     above Encounters"; Dec 10, 21:29, "the spacecraft row should be
     associated with Earth and not with the L points"; shown the two
     lists below, Dec 10, 21:54: "yes".
   - Today, with Earth's row open (website 5f1d714e,
     `data/objects_config.json`, rooms > solar-system > drawer > rows 39
     to 45): Earth; its folds (Encounters); the group
     `lagrange_earth_sun`, "Earth-Sun Lagrange Points"; the group
     `spacecraft_all`, "Spacecraft", with Active and Historical missions.
   - Ruled:

         Earth
            Spacecraft
               Active missions
               Historical missions
            Encounters
         Earth-Sun Lagrange Points

   - Read, not run: a body's folds (Scenes, Encounters, Links, saved
     pictures) are appended right after its row by `ssPictureFold` in
     `interactive.html`; a drawer group's `in` names another group, not
     a body. So this is a change to the drawer's code, not only to the
     order of rows. The survey reads how, and says what Find, the
     lobby's Spacecraft line (part C), the tutorial and the walks need
     with it.
   - L-534 (missions by destination) is unchanged: its row under each
     destination waits behind the encounters, as ruled Nov 20.
   - The group's opening line, a DRAFT for Tony to approve on the plan,
     proposed by this session because a craft under Earth can read as
     one that orbits Earth: "Spacecraft launched from Earth, wherever
     they are now." Not built until Tony approves its words.
   - Tony's phone look takes this with part C's Spacecraft line, in the
     same push.

## Amended December 11, 2026 (Tony's rulings, a coordinating session)

Amended on orrery 552563739fec89d9387dc43078094aac2f292cfd and website
ecbb2c6a405e90fba9fecc15da0c2cec57c1f650, both read live 2026-12-11,
about 17:45 Chicago, by Claude Opus 5.5. Where this section and the text
above disagree, this section holds. The survey of this build is
`documentation/SURVEY_L578_lobby_build_20261211.md`; read it, and survey
again only what pushes 1 and 2 moved (the views, Reset, the Sun's
opening).

G. **The order of pushes.** Push 1 (`?me`, Earth's three views) is live
   at website 0619f979; push 2 (the Sun's three views, Reset in both
   rooms, the 20 percent openings) at ecbb2c6a. THIS BUILD IS PUSH 3,
   the front page; push 4 is the comets (part D). Push 3 starts only
   after the website's night that follows push 2 is green.

H. **First, the hand-run walks become gated rows** (Tony, Dec 11, 16:14:
   "Agree."). The shell Reset walk (`walk_shell_reset.js`, both rooms),
   the held-body walk and the encounter walk become rows of
   `gallery_maintenance_run.py`, so the night runs them and a failure
   is red, as the drawer and clock walks are (L-545 (checks that wait to
   be remembered)). Why: on Dec 11 push 1 broke Earth's Reset under a
   green night; only a hand run of the shell Reset walk caught it. The
   plan says what each new row costs the night in time, and how each
   proves it can fail.

I. **The guide walk's Playwright, current.** Proposed by the coordinating
   session, not objected to: pin Playwright at a current release (1.55.1
   or later; npm flags every version before it, CVE-2025-59288, for how
   Playwright downloads browsers) in
   `tools/headless/guide_walk_library/`, install it in
   `C:\Users\tonyq\palomas_orrery_guide_walk` with the browser download
   still off, and re-run `walk_first_guide.js` in Tony's Chrome: it must
   still pass (177 at 1.48.2) and its planted page still fail.

J. **The framing stays; the visitor is told how to see more.** Tony,
   Dec 11, 17:38: "on the framing i think it is right. keep the frame
   still between views. what we should add is something to tell the
   visitor that they can zoom out to the full view. maybe a toggle that
   opens the row with its go to button?" The way is the one Tony chose
   on Dec 11, named in the session's starter prompt. This brings the
   count line ("ticked bodies are outside this view", L-472) forward
   from "Not in this build" where the chosen way touches it.

K. **Conditions found since the survey:**
   - The front page fetches `data/objects_config.json` (530 KB) for the
     moon counts only after its first screen is drawn, never before.
   - The Sun's row opens the Sun's World view (finding B is answered by
     push 2).
   - A link that asks the Solar System room for Earth's guides by their
     bare names (`earth-rotation-axis-and-equator`) says "which this
     room no longer shows" (Tony's phone, Dec 11). The `open=` work
     reads links; the plan says whether this is fixed here or recorded.
   - Every walk that opens a room this build touches is run by hand
     before the push, by name, until part H makes them gated.

L. **Decisions on the plan:** the Spacecraft group's opening line
   (part F's draft); the Kuiper belt band's words against the
   "Trans-Neptunian objects" group it opens (Sedna and Eris are in it);
   the list mark for "opens the list", on Tony's phone.

## Not in this build

- **Into the second pass,** the road's completion of each body's full
  view. The reviews found these, and they are faults in the full view
  itself:
  - names drawn on top of each other (the Nov 19 talk item);
  - a room's header saying "The Solar System" twice, with no room name;
  - the "ticked bodies are outside this view" note, unexplained;
  - program file names in visitor text, ruled out entirely (Tony, Dec 9):
    two known, the frame note in interactive.html ("feature_renderers.js,
    poleBasis") and Earth's Sun-direction marker in
    gallery/earth_geometry.js ("render_orbits.py"), plus a check that fails
    on any program file name in visitor text;
  - a Sun-direction indicator every planet room keeps at every zoom: when
    the Sun is out of view, a clear marker at the edge says the Sun is
    this way (Tony, Dec 9: the orrery has one, the site's is small).
- **Into the third pass,** once a body's full view is complete: its World
  and Measured views, the three-depth hover text written once in nested
  parts, the room's label, and its opening angle. Each room's World view
  keeps the one reference its big idea needs, the Sun's direction for a
  planet. The full view is the standard the other two are written from
  (Tony, Dec 9).

The session's close records both lists on the ledger: as lines in the
items whose files they open, or as new items, one per class.

## Tony's actions

- (do) Show the session design A3 on the canvas if it asks.
- (do) The phone check of the built page.
- (decide) The Spacecraft group's opening line (part F), on the plan.
- (decide) The words of parts J and L, on the plan.
- (do) Commit and push, each repository.

Written December 2026 with Anthropic's Claude Opus 5.5.
