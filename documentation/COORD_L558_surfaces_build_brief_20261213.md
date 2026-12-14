<!-- Doc-Kind: hand | Brief for the build that serves eight planets' surfaces (L-558, the second pass's first build), second version, written by the coordinating session of Dec 13 2026, late night (Claude Fable 5.2): each surface is a row the visitor ticks, nothing a visitor sees on opening changes; the research report is in; the orrery's half first, then the website's; what is Tony's to decide; the stops and the checks. Replaces this file's first version of the same night. -->
# Brief: eight planets' surfaces, served as rows to tick (L-558 (the folds after Mars))

Built on orrery 66b82d1fd974dfb9d40e0b8e49e737417abe24bc at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website d51e480e2123e66bb662aeb30c92c666cf33e0c4 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-13, 23:10 Chicago, and read from GitHub.
Every line number below is that of these commits.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: a coordinating session (zero code), Claude Fable 5.2.
Type: BRIEF for a BUILD in two halves, the orrery's first.

AMENDED Dec 14, 01:10, for Tony's answers of 00:01 and 00:40: the
decisions section and the buttons' stop.

THIS REPLACES THE FIRST VERSION of this file, committed at orrery
66b82d1f. That version had each surface join its planet's Centre on
and its front-page scene, and Mercury's and Venus's scenes open on the
globe. Tony took both back the same night (below). Nothing was built
from it.

Read with it: the research report,
`documentation/REPORT_L558_surfaces_research_20261213.md` (Claude Opus
5.5, a research session, no code), written from
`documentation/COORD_L558_surfaces_research_brief_20261213.md`.

## Tony's rulings this build stands on

- Dec 12, 11:54, "B", to "Every planet's surface shell at once, as one
  small build ahead of the second pass" (L-558's note of that date).
  The sentence that follows it in that note, that each surface joins
  Centre on and the front-page scene, is the session's, not in his
  quoted words. It is withdrawn here.
- Dec 12, 10:32 (R3 of `BRIEF_L578_push4_scenes_and_comets_20261212.md`):
  "The center on button focuses on the planet ... that's correct for
  the purposes of using the tree. But what we're trying to do here is
  the front page ... what is compelling the people, by and large, is
  the system." Centre on keeps the symbol alone (also Nov 15, L-535:
  "the crust view is a legacy default. we should remove it").
- Dec 13, 22:43, to this session's note that the first version
  reversed Nov 15: "i take that back. you are right. we settled on the
  satellite view in the front page."
- Dec 13, about 23:00, in his run record
  `WHERE_WE_ARE_12-13-26_2222_run_record.md`: "what i meant, was we
  keep this organization. if the visitor wants to see other objects,
  they can add them in the tree. if they start from the front page,
  they start from one center object. if they start from explore the
  solar system or everything in the orrery, the start from a sun
  center and the four inner planets. two starting points. this scheme
  is okay as we decided. the reason i was thinking of starting with
  the globe was because i was thinking of how the tour stars with the
  earth globe." This withdraws his answer of 22:22 the same night
  ("they should open on the globe as does the Earth and the Sun").

## The job, in one sentence

Serve each of eight planets' surfaces as one sourced shell that a
visitor ticks in that planet's part of the list, with nothing changed
in what any front-page scene or Centre on opens on.

ONE FACT FOR THE RECORD, not a decision here. Earth's World view draws
its crust (website `data/objects_config.json`, `earth.views`, the step
`world`: shells `crust`, the Moon drawn), so the "earth object" a
visitor sees there is the crust's ball. A planet's scene draws the
planet's symbol. After this build a planet's surface exists and is not
ticked on opening. By Tony's cut of Dec 9 (World is what we see), it
would join a planet's World view when that planet gets its three
views, the third pass.

## What is held today, and what the report found

- THE EIGHT. Mercury, Venus, Mars, Pluto: the shell `crust`, named
  "Crust", in the orrery's `shell_configs.py`. Jupiter, Saturn, Uranus,
  Neptune: `cloud_layer`, named "Cloud Layer". Earth's crust is served
  already and is not in this build.
- THE RADII are in the orrery's `data/constants_export.json`, all
  eight by name. The report read each (its item 1). The kind of
  radius: Mercury mean, Venus mean, Mars equatorial, Jupiter, Saturn,
  Uranus and Neptune equatorial at the 1 bar level, Pluto mean. The
  report gives an uncertainty for each from a source read Dec 13
  (Jupiter's row is a nominal value; a measured one carries +/- 4
  km). One disagreement: Mercury's mean radius, 2439.7 km
  in the row (NASA's fact sheet, which names no source) against 2439.4
  +/- 0.1 km (JPL's Planetary Physical Parameters, which cites Archinal
  et al. 2018).
- THE GIANTS HAVE NO SURFACE, AND THE RADIUS IS NOT A CLOUD LAYER'S.
  Every source read names the giants' radius by a pressure level ("1
  bar level"), and none by a cloud; NASA's pages say each "doesn't
  have a true surface" (Neptune: "does not have a solid surface").
  Where the clouds sit relative to 1 bar was found only in leads.
- THE WORDS. Of 70 claims in the eight surfaces' words: 33 supported,
  15 changed, 22 to remove, 9 of those on leads only. 13 figures are
  proposed as rows; four figures are held where two sources disagree
  (Mercury's mean radius, Mars's crust thickness, Saturn's wind,
  Neptune's wind). A draft for a visitor is written for each surface,
  marked as a draft. One link is named for each.
- FOUR SOURCES COULD NOT BE READ, Archinal et al. 2018 among them,
  which four radius rows cite; its radii were read through JPL's page.
- TWO STORES FOR ONE TEXT. Mercury's crust words also sit in
  `mercury_visualization_shells.py` (line 75) and Pluto's in
  `pluto_visualization_shells.py` (line 261).
- THE WEBSITE. Four objects have features today: the Sun, Earth,
  Jupiter and Saturn. Mercury, Venus, Mars, Uranus, Neptune and Pluto
  have none. `gallery/feature_renderers.js` sends a feature to
  `renderShellSet` when its key is in `SHELL_SET_KEYS` (line 359).
  Earth's crust is the model of a served surface: `name`,
  `description`, `about`, `radius`, its own figures each with `source`
  and `orrery_constant`, `info_url`, `color`, `opacity`, `n_points` 40,
  `marker_size` 3.0.
- PLUTO'S CENTRE is `pluto_barycenter`. Every object that has features
  today is the Sun or goes around the Sun; Pluto would be the first
  with a shell that goes around something else.

## Tony's decisions: answered and open (amended Dec 14, 01:10)

ANSWERED.
- WHICH SOURCE WINS. Tony, Dec 14, 00:40, "yes" to four levels with
  his rule of Oct 21 kept for figures; it is provenance-discipline
  2.45, The Access Standard, "Which source, in order of priority". By
  it a figure that rests only on an agency page naming no source is a
  lead, and a description that rests on one is sourced. The research
  report counted both as sourced and marked each "(NASA page, names no
  source)"; its verdicts are re-sorted by 2.45 before any words reach
  Tony.
- MERCURY'S RADIUS. Tony, Dec 14, 00:01: "On mercury, we should use
  sourced values." The row goes to JPL's 2439.4 +/- 0.1 km (level 2)
  from the fact sheet's 2439.7 (level 3), in Half 1.
- THE GIANTS. Tony, the same message: "this was an early legacy
  demarcation based on some information not ours. We should research
  the consensus on the structures of the gas giants. Even earth's
  atmosphere has a range." The research is briefed in
  `documentation/COORD_L558_giants_structure_research_brief_20261214.md`.
  The four giants' surfaces, their name and their sentence wait for
  its report.

OPEN, in this order.
1. THE RADIUS SENTENCE, the one sentence every surface's box carries.
2. THE DRAFTS for Mercury, Venus, Mars and Pluto, each read to him
   from the report, re-sorted by 2.45.
3. WHETHER THE FOUR ROCKY SURFACES ARE BUILT FIRST or all eight
   together, once the giants' report says how much it changes.
4. THE GIANTS' NAME, SENTENCE AND DRAFTS, after their report.

## Half 1: the orrery (a build session there, first)

- THE EIGHT RADIUS ROWS brought to standard from the report's item 1:
  a `# Read:` line for each (the page, the place, the day, the
  reader), the kind of radius in the source's words, the uncertainty,
  the figure count it earns (L-560 (a digit is earned)), and an address
  a visitor can open beside a paper they cannot. No value changes but
  on Tony's word; Mercury's is given (above).
- THE WORDS. Each surface's hover text in the orrery replaced by the
  words Tony approved; every removed claim gone; each
  figure in the words a row in `constants_new.py` with its source,
  from the report's item 4, the four held figures left out until
  settled. The two double stores made one, the build saying which one
  draws (Verify Execution, Not Appearance).
- THE GIANTS' NAME, when Tony has ruled it after their research, in
  the orrery first.
- ITS CHECKS: the provenance scanner, Tier-1 at 0 on the gate path;
  the agentic pre-test; the export carrying the changed rows, by name.
- WHAT THE WEBSITE'S NIGHT DOES WITH HALF 1 ALONE. It mirrors numbers
  and citations for the pointers it already serves. One of the eight
  rows is served today: `JUPITER_EQUATORIAL_RADIUS_KM`, in Jupiter's
  `radiation_belts.planet_radius`. Before pushing, the session says
  what Jupiter's belts' box prints before and after, read, not
  predicted. The other seven rows are not pointed at yet.

## Half 2: the website (after half 1's push and a clean night on both)

THE SCHEMA, set here so the build does not choose it.
1. One group key for every planet: `interior`, on the planet's own
   object, added once to `SHELL_SET_KEYS`. Its members: the surface,
   under the orrery's key (`crust` or `cloud_layer`), and
   `planet_radius`. The layers beneath join it in later folds. Earth
   keeps `earth_interior` (L-309).
2. The surface's members: `name`; `radius` in km, its `orrery_constant`
   the planet's radius row, its number, citation and print count
   written by `tools/mirror_constants.py`; `planet_radius` the same
   row; `color` and `opacity` the orrery's, a declared drawing choice;
   `n_points` and `marker_size` as Earth's crust; `info_url`, the
   report's; the radius sentence; and the approved `description` and
   `about`, written by `tools/store_writer.py`.
3. Its key in a shared link: `<planet>.<member>`, as a ring's is.
4. UNTICKED EVERYWHERE. No scene's `drawn` changes. No `arrival`
   block changes, and none is added. The surface is a row in its
   planet's part of the list, placed by `gallery/drawer_order.js`.
   Ticked, it is drawn and framed by the rule a shell has today, the
   shell whole plus 10 percent; unticked, the view stays (Dec 13).
5. No views bar for a planet. Earth's and the Sun's rooms untouched.
6. The served cache rebuilt before the push.

PART 1, A SURVEY, REPORTED BEFORE ANY EDIT, on a scratch copy, by
running the page's own code:
- Does `renderShellSet` draw a one-member group served in km, and what
  does its box print?
- Where does the surface's row show for Mercury and Venus, which have
  nothing fetched around them, and does serving a feature change
  anything else the list offers for them?
- PLUTO. Can its shell be drawn at Pluto's place, in the Pluto
  system's view and from the Sun's? If it needs new drawing code,
  STOP: the build serves seven, names Pluto in its report, and it goes
  to Tony.
- THE BUTTONS. The as-built page says a scene's count is of bodies,
  and "a ring, a belt, a shell or the belt's cloud is not a body", so
  an unticked surface should change no button. Confirm it by running:
  each of the eight scenes' buttons, its words and where a tap lands,
  the same before and after, by name (Saturn's reads "3 not drawn"
  and lands on Hyperion today). If one differs, STOP.
- The points drawn in each scene before and after a surface is ticked.

PART 2, THE CHECKS, each shown able to fail.
- The Scene walk: every scene's drawn list UNCHANGED, by name; planted
  fault, a surface added to a scene, caught by name.
- The drawer walk: each surface's row is there, unticked on a scene's
  opening and after Centre on; ticked, it draws and the frame holds
  the shell plus 10 percent, as a number; planted fault caught.
- Cache in step, Config mirror, Pointer join: the new shells and
  pointers by name. Typed facts, Typed numbers, Hover budget with a
  planet's surface added to what it builds.
- The full gallery run's last line, quoted; after Tony's push, Live.

PART 3, THE RECORDS. Both as-built pages in the commit that changes
the code. One note on L-558 with Tony's words as quoted above; Where
We Are by section. No skill's rule changes by this build as written;
if the survey shows one does, say which before changing it.

## Not in this build, by name

- A planet's World view with its surface, and any change to a scene:
  the third pass, or Tony's word.
- The layers under each surface, the atmospheres, the magnetospheres,
  the Hill spheres: each planet's own fold.
- A day and night line and the Sun's direction for a planet.
- The giants' flattening: each is drawn as a ball at its equatorial
  radius, as the orrery draws it.
- BepiColombo's arrival and Mercury's other features: their design
  talk (L-529 (guided encounters), L-555 (orbiters in general)).
- The report's not-chased list: citations a visitor cannot open (the
  class of L-456); Jupiter's polar radius citing a nominal value; the
  drawn crust thickness against the words on Mercury and Venus.
- The owed small items of the Dec 13 handoff: their own short session.

## Tony's phone look, when half 2 is pushed

- Front page, Mercury's line: it opens as it does today. Open the
  list: a row for Mercury's surface. Tick it: the globe is drawn and
  framed. Untick it: the view stays. Reset: the scene as it opened.
- Jupiter's line: the same, the frame on the moons as before.
- Tap a globe: its name, the radius sentence, its words, one link.

## Starter prompts

Half 1 (Claude Code, in the orrery):

    This is a build session in the orrery repository,
    palomas_orrery_for_github: the orrery's half of eight planets'
    surfaces (L-558). Start from documentation/WHERE_WE_ARE.md, then
    read documentation/COORD_L558_surfaces_build_brief_20261213.md
    whole and the research report it names. First the session-start
    gates. Then tell me which of the brief's decisions are still
    open, and stop if any that Half 1 needs is. Tell me in a sentence
    what you are doing as you go. Close with the checks as read, the
    files changed, my run order, and the token count.

Half 2 (Claude Code, in the website), after Half 1's push and a clean
night on both:

    This is a build session in the website repository,
    tonyquintanilla.github.io: the website's half of eight planets'
    surfaces (L-558), a survey first. Start from the orrery's
    documentation/WHERE_WE_ARE.md, then read
    documentation/COORD_L558_surfaces_build_brief_20261213.md whole.
    First the session-start gates. Then Part 1, the survey, on a
    scratch copy; report its answers before any edit, and stop at the
    brief's stops. Close with the checks as read, the files changed,
    my run order and phone look, and the token count.

Session written December 2026 with Anthropic's Claude Fable 5.2.
