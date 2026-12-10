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
     used the same everywhere, the halls included.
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
- (do) Commit and push, each repository.

Written December 2026 with Anthropic's Claude Opus 5.5.
