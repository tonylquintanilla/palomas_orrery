<!-- Doc-Kind: hand | Brief for the build that serves eight planets' surfaces (L-558, the second pass's first build), written by the coordinating session of Dec 13 2026, night (Claude Fable 5.2): Tony's rulings, what both repositories hold today, how a surface is served, drawn and framed, what is his to decide, the build's parts and checks, and its starter prompt. Its companion is the research brief of the same night. -->
# Brief: eight planets' surfaces, served (L-558 (the folds after Mars))

Built on orrery 986913ca3b02a469da8519a766bf1e80f3f19cf1 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website d51e480e2123e66bb662aeb30c92c666cf33e0c4 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-13, 22:35 Chicago, and read from GitHub.
The website's night 117 on that commit was clean, nothing held. Every
line number below is that of these commits.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: a coordinating session (zero code), Claude Fable 5.2.
Type: BRIEF for a BUILD in the website repository. No orrery code.
Companion: `documentation/COORD_L558_surfaces_research_brief_20261213.md`,
whose research session (Opus, in Claude Code) began Dec 13, 22:28, and
writes `documentation/REPORT_L558_surfaces_research_<date>.md`.

## Tony's rulings this build stands on

- Dec 12, 11:54, "B", to "Every planet's surface shell at once, as one
  small build ahead of the second pass" (L-558's note of that date):
  each surface joins its planet's Centre on opening and its front-page
  scene in the same build.
- Dec 13, in his run record `WHERE_WE_ARE_12-13-26_2222_run_record.md`,
  to "Do Mercury's and Venus's scenes open on the globe (A) or on the
  orbit as today (B)?": "they should open on the globe as does the
  Earth and the Sun."
- Dec 13, 21:53: "Opus can conduct the research work while you do the
  schemas." The research reads the sources for each surface's words;
  this brief is the schema.
- WHAT "B" REPLACES. Nov 15 (L-535): "the crust view is a legacy
  default. we should remove it", built as "Every centre opens on its
  symbol alone, never a shell" (website `INTERACTIVE_AS_BUILT.md`, line
  1017; interactive-exhibit 1.55, What a room opens on is SERVED). For
  a planet's surface, and for it alone, "B" replaces that: Centre on
  now ticks the surface. Every other shell is still the visitor's to
  tick.

## The job, in one sentence

Serve each of eight planets' surfaces as one shell drawn at the
planet's stored radius, ticked when its front-page scene or Centre on
opens, with Mercury's and Venus's scenes framed on the globe.

## What both repositories hold today (measured Dec 13)

- THE EIGHT. Mercury, Venus, Mars and Pluto: the shell `crust`, named
  "Crust", in the orrery's `shell_configs.py`. Jupiter, Saturn, Uranus
  and Neptune: `cloud_layer`, named "Cloud Layer". Each is drawn at
  radius fraction 1.0. Earth's crust is served already and is not in
  this build.
- THE RADII ARE IN THE EXPORT. `MERCURY_RADIUS_KM`, `VENUS_RADIUS_KM`,
  `MARS_RADIUS_KM`, `JUPITER_EQUATORIAL_RADIUS_KM`, `SATURN_RADIUS_KM`,
  `URANUS_RADIUS_KM`, `NEPTUNE_RADIUS_KM` and `PLUTO_RADIUS_KM` are all
  named in the orrery's `data/constants_export.json`. So nothing in the
  orrery's code or export has to change for a surface to be drawn.
- WHAT THE WEBSITE SERVES. In `data/objects_config.json` four objects
  have features: the Sun, Earth, Jupiter (`ring_system`,
  `radiation_belts`, `orientation`) and Saturn (`ring_system`,
  `orientation`). Mercury, Venus, Mars, Uranus, Neptune and Pluto have
  none.
- EARTH'S IS THE MODEL. `earth.features.earth_interior` holds `crust`
  and `planet_radius` among its members. The crust: `name`,
  `description`, `about`, `radius` (a value, a unit, its figures),
  figures of its own each with `source` and `orrery_constant`,
  `info_url`, `color`, `opacity`, `n_points` 40, `marker_size` 3.0,
  `note` and `radius_note`. Jupiter's `radiation_belts.planet_radius`
  shows the pointer a radius takes: value 71492.0, unit km, `source`,
  `orrery_constant` "constants_new.py::JUPITER_EQUATORIAL_RADIUS_KM".
- HOW THE PAGE DRAWS IT. `gallery/feature_renderers.js` sends a feature
  to `renderShellSet` when its key is in the list `SHELL_SET_KEYS`
  (line 359: the Sun's four groups, `hill_sphere`, Earth's five). A key
  not in the list is reported, not drawn.
- THE SCENES. `rooms["solar-system"].scenes`: `mercury` is `{"centre":
  "mercury", "drawn": ["mercury"]}` and `venus` the same shape; Mars
  has Phobos and Deimos; Jupiter its eight moons, four rings and belts;
  Saturn nine moons and seven rings; Uranus seven moons; Neptune five;
  `pluto` is centred on `pluto_barycenter` with Pluto and Charon. A
  planet's ring is named `<planet>.<key>` there. The scenes' note says
  a feature served later "joins a scene only by its own build, with
  Tony": this is that build.
- CENTRE ON. Mars and Jupiter carry an `arrival` block with `drawn` [];
  Mercury, Venus and Pluto carry none. Nothing in the config is fetched
  around Mercury or Venus. Pluto's own centre is `pluto_barycenter`,
  whose block ticks its children Pluto and Charon.
- NO CHILD BODY HAS A SHELL TODAY. Every served shell sits on the body
  at the view's middle. Pluto's surface would be the first shell on a
  body that is not the middle (see Part 1).
- THE FRONT PAGE SAYS (`gallery/gallery_config.json`, the lobby's
  `expect`): "Each room opens on the world you chose. Zoom out to see
  how far away everything is." Mercury's and Venus's scenes open today
  on the planet's orbit, the globe absent.

## The schema: how a surface is served, drawn and framed

These are method, set here so the build does not choose them. A
session that finds one cannot work as written stops and says so.

1. ONE GROUP KEY FOR EVERY PLANET: `interior`, on the planet's own
   object, added once to `SHELL_SET_KEYS`. Its members in this build:
   the surface, under the orrery's own key (`crust` or `cloud_layer`),
   and `planet_radius`. The layers beneath join the same group in each
   planet's later fold, with nothing renamed. Earth keeps
   `earth_interior`; renaming it is not this build's (L-309).
2. THE SURFACE'S MEMBERS, first serving: `name`, the orrery's ("Crust",
   "Cloud Layer"); `radius`, in km, its `orrery_constant` the planet's
   radius row above, its number and `source` written by
   `tools/mirror_constants.py`, never typed; `planet_radius` the same
   row; `color` and `opacity` the orrery's for that shell, declared as
   a drawing choice; `n_points` and `marker_size` as Earth's crust, so
   no scene draws more dots than Earth's room does; `info_url`, from
   the research report's item 5; and one sentence saying what radius
   the ball is drawn at (Decision 1).
3. NO OTHER WORDS YET. A `description` and an `about` are served only
   from claims the research report supports and words Tony has
   approved. What is approved when the build starts goes in; the rest
   joins in a later, smaller build. A surface with a name, a radius
   sentence and a link is complete for this build. Nothing is copied
   from the orrery's present hover text.
4. ITS KEY IN A SCENE AND A LINK: `<planet>.<member>`, as a ring's is:
   `mercury.crust`, `jupiter.cloud_layer`.
5. THE SCENES. Each of the eight planets' scenes gains its surface in
   `drawn`. The moons' lists do not change (Tony's "one-time rule").
   The Kuiper belt's scene does not change.
6. CENTRE ON. Each planet's `arrival.drawn` names its surface; where a
   planet has no block, `store_writer.add_arrival` writes one.
7. THE FRAME IS THE ONE RULE, UNCHANGED: a body's whole drawn orbit
   plus 20 percent, a shell whole plus 10 (interactive-exhibit, The
   Solar System room's drawer). For Mercury and Venus the only thing
   drawn around the centre is the surface, so the scene and Centre on
   open on the globe, the surface whole plus 10 percent. The planet's
   own orbit around the Sun, and the Sun, do not set that frame; they
   show when the visitor zooms out. Reset in the scene returns to the
   globe. For the six with moons the frame stays where it is, on the
   moons, the globe at the middle. If the page's rule today cannot give
   Mercury's frame without a new branch, say what the branch is before
   building it.
8. NO VIEWS BAR. A planet's three views are the third pass's (L-558's
   note of Dec 9). Earth's and the Sun's rooms are untouched.
9. ONE REPOSITORY. Every edit is in the website. The served cache is
   rebuilt before the push, since a shell's served entry waits for
   the cache to be rebuilt (interactive-exhibit, What a room opens on
   is SERVED; the Cache in step check reads both cache files).

## Tony's to decide

- DECISION 1, the radius sentence, before any words ship. Proposed
  pattern, one for all eight, a drawing statement and a sourced number
  and nothing else: "Drawn at Mercury's mean radius, 2,440 km." The
  word before "radius" is the store row's own (mean or equatorial);
  the digits are the ones the mirror serves (L-560 (a digit is
  earned)); au beside km as the room's boxes write it. The research
  report's item 1 confirms each row's kind of radius first; Pluto's row
  does not say which.
- DECISION 2, Earth. Its Centre on from the Solar System view opens on
  the symbol and its guides, `drawn` [] (L-535, Nov 15; Where We Are
  of Dec 13 on push 7: "Outside the guide, Center on Earth is
  unchanged", the session's line, not Tony's words). After this build eight
  planets' Centre on ticks the surface and Earth's does not. Whether
  Earth's ticks its crust too, so nine behave alike. Put to Tony Dec
  13, night; not built until he answers.
- A STOP, not a decision yet: Pluto (Part 1).

## The build

PART 1, A SURVEY, REPORTED BEFORE ANY EDIT. Read the as-built page's
sections for what this touches (What a room opens on is SERVED; A
centre gets its opening; A room's drawer lists its shells where each
begins; Provenance is part of the build). Then answer, by running the
page's own code on a scratch copy, not by reading alone:
- Does `renderShellSet` draw a one-member group served in km with no
  `description`, and what does its box print?
- What sets Mercury's scene's frame today, by function name, and what
  does it give with `mercury.crust` ticked?
- Does `add_arrival` accept Mercury and Venus, which have nothing
  fetched around them?
- PLUTO. Its surface belongs to `pluto`, a child of the scene's centre.
  Can a child's shell be drawn at the child's place with what the page
  has? If it can, how. If it cannot without new drawing code, STOP:
  Pluto's surface is left out, named in the report, and put to Tony.
  Seven is an acceptable build; a forced eighth is not.
- What the list button reads when Mercury's scene opens on the globe.
  If it shows a count ("1 outside"), report it; do not hide a true
  count.
- The size of each scene's drawing before and after, in points drawn,
  for the six with moons too. Tony watches render size.
If every answer fits the schema, go on. If one does not, stop there
and report.

PART 2, THE EDITS. The eight `interior` groups in
`data/objects_config.json`, in place, by the two tools that may write
it and a targeted edit for what neither covers (interactive-exhibit,
Only two tools write the served config); the one new key in
`SHELL_SET_KEYS`; the scenes' `drawn`; the arrival blocks; the cache
rebuilt against JPL.

PART 3, THE CHECKS, each shown able to fail.
- The Scene walk (`tools/headless/walk_line_scenes.js`): each planet's
  scene draws its surface, by name; Mercury's and Venus's frames, as
  numbers, hold the surface whole plus 10 percent; Reset returns to
  them. Planted fault: the old frame on the orbit, caught by name.
- Cache in step: the count of objects with shells and of named shells
  rises by what was added, by name. Config mirror and Pointer join:
  the eight new pointers, by name.
- Typed facts and Typed numbers: no fact and no number typed in a
  renderer or the page for these shells. Hover budget, with a planet's
  scene added to what it builds, since a checker passes on what it
  does not look at.
- The drawer walk and the guide walk, counts and any red row by name.
  The full gallery run's last line, quoted.
- After Tony's push: the Live check.

PART 4, THE RECORDS. `INTERACTIVE_AS_BUILT.md` and
`CACHE_BUILDER_AS_BUILT.md` in the commit that changes the code.
interactive-exhibit to its next version: "Center on opens a centre on
its symbol alone, never a shell" gains the surface; and the two lines
it already owes ride along, since the skill is open: an untick keeps
the view (Dec 13, 18:37), and Earth's fold draws its Sun line in the
Earth room. The skill is at its cap of 738 lines: move out first. One
note on L-558 with Tony's words as quoted above; Where We Are by
section. Tony reinstalls the skill; the next session's comparison
clears it.

WHAT THE OTHER REPOSITORY'S NIGHT DOES. The orrery is not edited, so
its night is as it was. The website's night after the push builds the
cache from the new config and runs the checks above; a planet's
surface is a shell, not a body, so no hold can name it.

WHEN IT STARTS. After the research session has closed and its report
is in the orrery's `documentation/`, so the links are in hand and one
session at a time writes the ledger. After Tony's word on Decision 1.

## Not in this build, by name

- The layers under each surface, the atmospheres, the magnetospheres
  and the Hill spheres: each planet's own fold in the second pass.
- A day and night line and the Sun's direction for a planet. A globe
  that fills the view will be an evenly lit ball of dots in the
  orrery's colour, with nothing to say where the Sun is (Tony's wish of
  Dec 9 for a Sun-direction marker in every planet room; L-558's note).
- The giants' flattening: each is drawn as a ball at its equatorial
  radius, as the orrery draws it. The store has Jupiter's polar radius,
  66,854 km against 71,492 km at the equator.
- BepiColombo's arrival and Mercury's other features: their design
  talk follows this build (L-529 (guided encounters), L-555 (orbiters
  in general)).
- Uranus's and Neptune's rings.
- The owed small items of the Dec 13 handoff (the Scene walk's
  dashboard button; push 8's two drawer-walk checks): their own short
  session, ahead of this build if Tony keeps the order of Dec 13.

## Tony's phone look, when it is pushed

- Front page, Mercury's line: the globe fills the view; zoom out and
  the orbit and the Sun appear; Reset returns to the globe. Venus the
  same.
- Jupiter's and Saturn's lines: the globe at the middle of the moons
  and rings, the frame as before.
- From the plain opening, Centre on Mars: Mars's globe is ticked.
- Tap a globe: its box says its name, the radius sentence, and one
  link.

## Starter prompt (a build session in Claude Code, in the website)

    This is a build session in the website repository,
    tonyquintanilla.github.io: eight planets' surfaces served
    (L-558), a survey first, then the build.

    Start from the orrery's documentation/WHERE_WE_ARE.md. Then read
    documentation/COORD_L558_surfaces_build_brief_20261213.md whole,
    and the research report it names if it is there.

    First the session-start gates: both HEADs, git status in both
    folders, and the skills you read with each one's version line.

    Then Part 1 of the brief, the survey, on a scratch copy. Report
    its answers to me before any edit. Stop at the brief's stops.

    Tell me in a sentence what you are doing as you go. Close with
    the checks' results as read, the files changed, my run order and
    phone look, and the token count.

Session written December 2026 with Anthropic's Claude Fable 5.2.
