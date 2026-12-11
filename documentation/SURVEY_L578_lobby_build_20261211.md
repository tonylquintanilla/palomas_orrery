<!-- Doc-Kind: hand | The read-only survey for the lobby build (L-578), point 1 of BRIEF_L578_lobby_build_20261209.md with both Dec 10 amendments: every door's address, where the words live, Featured, the analytics tag, the list-opening word, the comets read live at JPL, the Spacecraft move, Earth's three views, and the three pushes in order. -->
# Survey: the lobby build (L-578), December 11, 2026

Built on orrery 97f0facfcee773d1925232084a94db8d52e88ec8 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website f37e393d82973a37db8f4434a722b095f630db3c at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), each read in Tony's folder with git rev-parse and git ls-remote
on Dec 11, both equal to GitHub, git status clean in both.

Type: BUILD session, survey only (read only). Nothing in either
repository was changed. Written by Claude Opus 5.5 in Claude Code.

Skills read (the repository's copies): gallery-pipeline 1.3 (2026-11-21),
in full; interactive-exhibit 1.50 (2026-12-07), lines 1 to 366 (the
rules on rooms, openings, the drawer and the served config).
provenance-discipline 2.44, safe-file-editing 1.16 and
ledger-and-session-records 1.25: version lines read; they govern the
build and the close, not a read-only survey, and are read in full
before the build.

## The answer in one paragraph

Every world in the lineup has a working address today, so every door
can open something real; but two things need fixing in the build, not
just links: a planet link today would also start the first-visit tour,
and the Sun's door opens the same Solar System view as the main button.
All 27 comets, read live at JPL today, sit in the group JPL's class
says, so the two-group merge changes no comet's side. The comet groups
are the website's alone; the orrery's own window does not use them, so
nothing in the orrery changes. The Spacecraft move needs a small change
to how the list's groups work, and the night's drawer check must change
with it in the same push, or the night turns red. I propose three pushes:
Earth's three views with the `?me` switch first, then the lobby with the
Spacecraft move, then the comets.

## 1. The base

- Both repositories clean and equal to GitHub (above).
- The Pluto Part 4 work is in: website 2875a026 "L558 part 4 build",
  merged with the night in fda2f365. Night 8bd68ff6 ("NOT YET ON THE
  WEBSITE (4): styx, nix, kerberos, hydra") is in the history and is
  settled: the nights since carry no such title (the latest four are
  "HELD Parker" only, Parker's held positions, L-581), and the served
  cache (data/solar-system/coverage_index.json) holds all four small
  moons with their orbits.
- index.html has not been touched since the Dec 9 brief (the commits
  named "front page", f7b4ec2d and bd583ec1, changed the room and the
  night, not the lobby).

## 2. Each world's door, read in the code

A planet's view opens through the room's shared-link word `centre=`
(gallery/scene_address.js; interactive.html, ssFoldsAtOpening, then
ssCentreOn): the room opens centred on that body, on its served opening.
Read, not run in a browser: the build's checks open each one.

| World | Address today | What it opens on |
| --- | --- | --- |
| The Sun | interactive.html?exhibit=sun | The Solar System view (see finding B) |
| Mercury | interactive.html?centre=mercury | Mercury in the middle; no opening of its own, so the room's default half-width, 1.2 AU (SOLAR_SYSTEM_HALF_RANGE_AU) |
| Venus | interactive.html?centre=venus | The same as Mercury, at 1.2 AU |
| Earth | interactive.html?exhibit=earth | Earth's room (after push 1, its World view) |
| Mars | interactive.html?centre=mars | Mars with Phobos and Deimos |
| Jupiter | interactive.html?centre=jupiter | Jupiter's symbol, framed on its 8 moons' orbits |
| Saturn | interactive.html?centre=saturn | Saturn, framed on its 12 moons |
| Uranus | interactive.html?centre=uranus | Uranus with its 7 moons |
| Neptune | interactive.html?centre=neptune | Neptune with its 6 moons |
| The Pluto system | interactive.html?centre=pluto_barycenter | Pluto and Charon ticked, framed on Charon's orbit; the four small moons in the list |

No world is without an address. Whether Mercury's and Venus's orbits sit
well inside the 1.2 AU frame is for the phone check: I have not measured
it.

Moons shown, read from the served config (objects with that centre and
category "moon"), all served in the cache today: Earth 1, Mars 2,
Jupiter 8, Saturn 12, Uranus 7, Neptune 6, the Pluto system 5 (Charon and
four small moons; Pluto itself is served as a dwarf planet). These match
the design record's first-draft labels. The lobby does not load the
config today (530 KB); the plan below fetches it for the counts.

### Finding A: a planet link would start the first-visit tour

The guide runs on the room's "plain" opening (gallery/first_guide.js,
`plain`): no `exhibit` other than solar-system, no `show`, no `at`. A
link with only `centre=mars` counts as plain, so a first visitor tapping
Mars would get the tour's first card over Mars. The fix: a link that
names a centre, or the new list word, is not plain. One line in
first_guide.js, held by the guide walk.

### Finding B: the Sun's door and the main button open the same view

Since L-535 (the Sun's own opening, retired Nov 15) `?exhibit=sun` is
the Solar System view, the Sun in the middle and the planets around it:
the same picture "Show me around" and "Explore the solar system" open,
less the tour. The Sun's layers are ticked from its own fold. So the
Sun's row opens something real, but not a Sun close-up. A Sun close-up
is its three views' work, which the Dec 10 amendment keeps out of this
build. I list it; I do not propose a change.

## 3. Where the lobby's words live, and where the new ones go

Today:
- gallery/gallery_config.json (written by Tony's gallery editor):
  "sentence" and "sentence_more" (the two served lines), "name_note"
  (the line about Paloma), each door's and room's "label" and "sentence".
  Every Solar System room's "sentence" is empty, and the Solar System
  door has no page since Nov 8 (L-517), so nothing shows them now.
- index.html: LOBBY_DEFAULT_SENTENCE and LOBBY_DEFAULT_MORE, the two
  lines again, used only when the config cannot be read (Tony, Nov 12);
  LOBBY_MORE, the two strips' sentences and picture descriptions.
- gallery/first_guide.js, FRONT: "Show me around", "Explore on my own",
  "Explore the solar system", "Tutorial" and the switch's two lines.
- gallery/gallery_metadata.json: the start card's own title and sentence.

Proposed, one home for each sentence:
- Each world's one line: its Solar System room's empty "sentence" in
  gallery_config.json (sun, mercury, ... pluto), with a "source" beside
  it. Tony can then edit them in the gallery editor, and the same words
  would show over that world's saved pictures, the only other place a
  room's sentence prints (index.html, the category header). A moon count
  is not typed: the line holds a marker the page fills from the served
  config, and the words say "shown".
- The lobby's own new words ("Also here: ...", the tour's note under the
  button, "Everything in the orrery" and its line, the "What to expect
  inside" card, "The solar system today", "Order true, not to scale",
  "You are here", the Oort cloud's "much farther", the belts' and
  travellers' lines): one new "lobby" block in gallery_config.json.
- Button words stay in first_guide.js FRONT, beside the setting they
  control; the tour's note under "Show me around" goes there too.
- The strips' sentences stay in LOBBY_MORE, unchanged.
- The load time in the "What to expect" card: no number unless measured
  on Tony's phone in the build session (the brief's rule).

One word to watch: the lineup's "Kuiper belt" band would open the list's
"Trans-Neptunian objects" group, whose own sentence is "a body whose
orbit lies beyond Neptune's", and which holds Sedna and Eris as well as
Kuiper belt bodies. The band's words and the group's should agree; that
is Tony's on the plan.

## 4. Featured

Six cards are flagged featured (gallery_metadata.json), and each already
sits in its own hall, so nothing has to move: the build stops drawing
the Featured section on the lobby, and the flag keeps its other job,
putting a card first on its door's page.

| Card | Hall | Where a visitor finds it today |
| --- | --- | --- |
| New Candidate Dwarf Planet 2026 ED138 (a scene) | Solar System | Scenes fold under 2026 ED138 in the room's list |
| ESCAPADE's Earth flybys (an encounter) | Solar System | Encounters fold under Earth |
| ESCAPADE: the twins' story (Instagram reel) | Solar System | Links fold under Earth |
| Planetary Boundaries 2025 | Earth System | the Earth System page |
| Sudan: Acute Food Insecurity | Earth System (Food Insecurity) | the Earth System page |
| El Nino, 2026-27 | Earth System | the Earth System page |

## 5. The analytics tag

The same Google tag, G-X7HYWBWNG8, inline in the head of index.html
(line 271) and interactive.html (line 620); no other page in the
repository carries it. Plan, as the brief: one small shared file both
pages load in its place (gallery/analytics.js, say); `?me` turns the
switch on in that browser, `?me=off` turns it off, kept in the browser's
own storage, all inside try and catch; when on, Google's script is never
added to the page. The page then takes `me` out of the address, so a
link Tony shares never carries it. Check: with the switch on, no request
to Google.

## 6. Part C: a line that opens the list at a group

- The word: `open=<group key>`, the served group's own key, so there is
  no second table: `open=comets_all`, `open=spacecraft_all`,
  `open=belt` (Main asteroid belt), `open=tno` (Trans-Neptunian objects).
  The room opens with the list showing, that group and the groups above
  it unfolded and scrolled into view, nothing ticked or drawn; the same
  steps the list's search already takes when a group is chosen (ssFold,
  `ancestors`). Like `guide=`, the word leaves the address once read.
- The Oort cloud: no group in the list, so it stays a label.
- The lobby's travellers become two lines, Comets and Spacecraft; the
  two belt bands open their groups. These groups' keys do not change in
  any push, so the lobby's links stay right through the comets' merge.
- The sign for "opens the list": I propose a small list mark (three
  short lines) where a room's row has its chevron; Tony sees it on his
  phone. The chevron keeps one meaning.
- Spacecraft's sub-groups, for Tony, nothing changing: Active missions
  (14): Voyager 2, Voyager 1, New Horizons, Juno, OSIRIS-APEX, Parker
  Solar Probe, BepiColombo, Solar Orbiter, Lucy, JUICE, the Psyche
  spacecraft, Europa Clipper, ESCAPADE Blue, ESCAPADE Gold. Historical
  missions (7): Pioneer 10, Pioneer 11, Galileo, Cassini, Rosetta,
  Akatsuki, DART.

## 7. Part D: the comets, read live at JPL

Read from JPL's Small-Body Database (ssd-api.jpl.nasa.gov/sbdb.api), its
`object.orbit_class`, Dec 11, 2026, 15:21 UTC; C/2025 K1 by its record
number 1004075, since its name alone also matches its pieces.

Closed (14):
- Encke-type (ETc): 2P/Encke.
- Jupiter-family (JFc): 10P/Tempel 2, 24P/Schaumasse,
  67P/Churyumov-Gerasimenko, 88P/Howell.
- Halley-type (HTC): 1P/Halley.
- Comet (COM): Ikeya-Seki (C/1965 S1-A), Hale-Bopp (C/1995 O1),
  Hyakutake (C/1996 B2), NEOWISE (C/2020 F3), Lemmon (C/2025 A6),
  SWAN (C/2025 R2), MAPS (C/2026 A1), C/2025 K1-C.

Open (13):
- Hyperbolic comet (HYP): West (C/1975 V1-A), McNaught (C/2006 P1),
  Tsuchinshan-ATLAS (C/2023 A3), Wierzchos (C/2024 E1), ATLAS
  (C/2024 G3), C/2025 K1, C/2025 K1-B, C/2025 K1-D, PANSTARRS
  (C/2025 R3), Borisov (C/2025 V1).
- The interstellar three: 1I/'Oumuamua (HYA, Hyperbolic Asteroid),
  2I/Borisov (HYP), 3I/ATLAS (HYP).

Every comet sits today in the group its class names; the merge moves no
comet across the line. C/2025 K1 is split as the brief says: piece C is
COM (closed); K1, K1-B and K1-D are HYP (open).

Where the groups are set: the website alone, in data/objects_config.json
(rooms, solar-system, drawer rows). The website's night copies the
orrery's facts but never moves a drawer row (tools/mirror_objects.py:
"the drawer groups by JPL's class, which the export does not carry").
The orrery's own window lists comets in its "Select Comets" frame in
order of first appearance, not by these groups. So the merge changes
nothing in the orrery and its window does not change.

Each comet keeps its class in its box. The six class sentences are the
approved words of Oct 26 (the orrery's WORDS_L443_glosses_20261026.md),
sourced there to JPL's SBDB filter page and the IAU's announcement of
the I numbering. The served rows carry no source line today. Proposed:
the six sentences stay served as they are, each comet's row names its
class, and its box's first bullet reads its own class sentence, with
the source from the glosses record.

Drafts for Tony, nothing built until approved:
- 'Oumuamua's class sentence: "Hyperbolic asteroid: JPL's class for an
  object that is not a comet, on an open path around the Sun, not a
  closed loop." Source: JPL's SBDB filter page, read Dec 11, 2026:
  HYA, "Asteroids (objects other than comets) on hyperbolic orbits
  (e > 1.0)".
- 2I/Borisov and 3I/ATLAS: the Hyperbolic sentence, then the interstellar
  sentence, both unchanged.
- The two groups' names and opening lines: the visitor words are Tony's
  (the brief). A starting point, reusing approved words only:
  "Closed orbits" and "Open paths", the second's line the approved
  Hyperbolic sentence. Plain "Comets on open paths" would be wrong for
  'Oumuamua, which JPL does not call a comet.

## 8. Part F: Spacecraft under Earth

What the code does today: a group row's `in` may name only another
group (gallery/solar_system_drawer.js, `rowsFromServed`, PARENT GROUPS);
a body's saved-picture folds (Scenes, Encounters, Links) are added right
after its row (interactive.html, drawerBuildRows, ssPictureFold); Earth's
own children (the Moon, the Earth-Moon points) and shells come from the
config's centre, under Earth's row.

What the move needs:
- A group may name a body in its `in`. Spacecraft (`spacecraft_all`)
  then takes `in: "earth"`, indented one step under Earth, and the
  Earth-Sun Lagrange group stays a top-level group after Earth.
- Earth's picture folds are drawn after that group, so the order reads
  Earth, Spacecraft (Active, Historical), Encounters, then the
  Lagrange points, as ruled.
- Open for the plan, and Tony's to see: whether Spacecraft shows only
  while Earth's own fold is open, or always, as every group is today
  ("every group is always listed", Tony's permanent ruling). I propose
  always, so it is never hidden behind Earth's arrow; and where Earth's
  own rows (the Moon, its layers) go when its fold is open: I propose
  after Encounters and Links, as today.
- Find: if Spacecraft is always shown, Find needs nothing new.
- The lobby's Spacecraft line: `open=spacecraft_all` opens it under
  Earth.
- The tour: it opens the menu at the Moon's row after Centre on Earth;
  the guide walk (tools/headless/walk_first_guide.js) must run on the
  moved list.
- The walks: the night's drawer walk (walk_solar_system_drawer.js)
  holds the Lagrange and Spacecraft places today (its check 20 and the
  group order check); they change in the same push, or the night is red.
- The group's opening line, the draft of Dec 10: "Spacecraft launched
  from Earth, wherever they are now." Tony's to approve before it is
  built.

## 9. Part B: Earth's three views for every visitor

- The switch: the pilot runs only on `?exhibit=earth&views=pilot`
  (`ROOM_VIEWS_PILOT`, interactive.html; `RoomViews.asked`). It becomes
  every `?exhibit=earth`; `views=pilot` is still accepted and does
  nothing more, so the pilot's own links keep working.
- An older `?exhibit=earth` link, and ESCAPADE's "Back to Earth" link
  (interactive.html, encBackMount), open on World with the control.
- A shared Earth scene (`?exhibit=earth&show=...`) should keep its rows:
  the pilot today opens World even then, which would undo a shared
  scene. Proposed: a link with `show=` opens on Everything, its rows
  ticked.
- Centre on Earth from inside the Solar System view does not get the
  control in this push (only the Earth address does).
- The Sun line comes with the views, for every Earth visitor. That
  changes interactive-exhibit's sentence "Earth's fold draws no Sun
  direction line" (owed since Dec 10): the skill edit rides in the
  same push.

## 10. Part E: three pushes, in order

1. `?me` and Earth's three views. Smallest and independent; the pilot
   passed Tony's look. With `?me` first, his phone looks at the next two
   pushes are left out of the count. Between pushes, a visitor sees the
   old front page; anyone reaching Earth's room sees World first, with
   the control, and the Sun line.
2. The lobby: A3, the `open=` word, the Spacecraft move with its line,
   Featured off the lobby, findings A fixed. A visitor sees the new
   front page; the Comets line opens Comets with its six groups, as
   today.
3. The comets: two groups, each comet's class in its box, the walks
   with them. The Comets line now opens two groups.

The brief's order (the lobby first) also works; this order gives the
lobby's Earth row its finished room from its first day.

## What waits on Tony (for the plan, not for this survey)

- (decide) Go ahead with the three pushes in this order.
- (decide) The Spacecraft group's opening line (part F).
- (decide) The two comet groups' names and lines, and 'Oumuamua's
  sentence (part D).
- (decide) The Kuiper belt band's words against the group it opens.
- (look) The list mark for "opens the list", on his phone.
- (do) If a load time is wanted in the "What to expect" card, measure
  the first room's load on his phone in the build session.

Written December 11, 2026 with Anthropic's Claude Opus 5.5.
