<!-- Doc-Kind: hand | Brief for Saturn's moons (L-558), written by the coordinating session of Dec 3 2026 (Claude Fable 5.2): what is defined and served today, the measure that comes first, the decisions for Tony, the whiskers idea sized in pixels, the Tier-1 text built rooms left in the orrery, the build order across the two repositories, the stops. No code. -->
# Brief: Saturn's moons, with Titan (L-558 (the folds after Mars))

Built on orrery 9108975cb4fe4a4c4a1255dbbaf1f075c4603648 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website df82e1aeddfd7c048cd33b7b1472851ff22fa80a at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-03, 08:40 Chicago. Every fact below was
read from those two commits unless it says otherwise.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: a coordinating session (zero code), Claude Fable 5.2.
Tony's asks of Dec 3, 09:13, which this brief carries, in his words:
"1) review of tier 1 text for removal for work already done by the
braid 2) consider the idea of adding "whiskers" along the orbit path
to show the slip to the visitor 3) the brief is for an opus designer
session and for a Code session to build. Or should I consider a Code
design/build?"

## The job

Saturn's moons come to the website as Jupiter's did: defined in the
orrery, carried by the export, served by the website's night, drawn by
the page, each box printing what its errors earn. Titan is brought to
the same standard. Before any decision is asked of Tony, the slip of
every candidate moon is MEASURED against JPL (Part 1). On Nov 30
Jupiter's talk was held before that measure; on Dec 2 it showed Metis
16 degrees of its orbit a day and changed the plan in the middle of a
build.

## Who takes this brief (Tony's question 3; his choice)

This session's recommendation: ONE CODE SESSION DESIGNS AND BUILDS, in
parts with stops, and the coordinating session reviews twice (the
design record before any build; the pushed build after). Why:
- The decisions below need two things only a session on Tony's
  computer can make: the measured slip table, and a trial drawing of
  the whiskers for his eyes. This session could not reach JPL.
- On Dec 2 the designer's build brief took two reviews and ten points.
  Several came from designing away from the code and the data (a cache
  never rebuilt before the push; sentence 8 promising a list the page
  lacks; a sampling rule that could not be met; Phobos called
  unmeasured when it was).
- Saturn repeats a pattern already ruled; the new design is small.
What it costs: no second mind on the design before it is built, which
is why the design record is reviewed here first; and a longer Code
session, which is why the talk comes first, while that session is
still small.
The brief also works the other way: a designer session takes Parts 1
and 2 and writes the build brief; a Code session takes Parts 3 to 5.
A designer session that cannot reach JPL stops at Part 1 and says so.

## Read first

- `documentation/WHERE_WE_ARE.md`, and the handoff
  `documentation/HANDOFF_coord_20261202_jupiter_website_close.md`.
- The pattern being repeated: `documentation/DESIGN_L558_jupiter_fold_20261130.md`,
  `documentation/COORD_L558_jupiter_website_build_brief_20261202.md`,
  `documentation/REPORT_L567_slip_table_20261202.md`.
- In the ledger: L-558 (the folds after Mars), L-567 (several orbits a
  day), L-557 (the error away from today), L-570 (left over in the
  orrery), and the three rows the handoff of Dec 2 names for Saturn:
  L-431's class row (Saturn's typed periods), L-564's class row (the
  solution Titan's accuracy row rests on, sat441l) and L-566 (the five
  checks sentence 8 does not yet list). This brief did not read those
  three rows; it passes the handoff's pointers on.

## What stands today

- THE ORRERY DEFINES 13 MOONS OF SATURN (`celestial_objects.py`, lines
  1499 to 1562), nearest first, with JPL's id: Pan 618, Daphnis 635,
  Prometheus 616, Pandora 617, Mimas 601, Enceladus 602, Tethys 603,
  Dione 604, Rhea 605, Titan 606, Hyperion 607, Iapetus 608, Phoebe
  609. None has a 'key', so none is in `data/objects_export.json`
  (118 objects; the only Saturn entry is `saturn`).
- THE WEBSITE SERVES ONE, Titan, from its own config and not from the
  export; so Titan has no words and no i-panel link (Where We Are,
  Deferred). Its measured miss last night: 29 km, 0.0006 degrees.
- SATURN'S SHELLS: the orrery lists 10 (core, metallic hydrogen layer,
  molecular hydrogen layer, cloud layer, upper atmosphere, ring system,
  radiation belts, Enceladus plasma torus, magnetosphere, Hill sphere;
  `celestial_objects.py`, line 1920). The website serves 2 for Saturn:
  `ring_system` and `orientation` (`data/solar-system/feature_configs.json`).
  For Jupiter it serves 3: `ring_system`, `radiation_belts`,
  `orientation`.
- DAPHNIS: its entry says "No Horizons ephemeris after 1-16-2018"
  (line 1506). Typed, not checked here. If true it is the class of
  L-549 (four moons JPL cannot place).
- TYPED PERIODS: all 13 entries carry a period typed into
  `mission_info` ("Saturn orbital period: 0.58 Earth days." and so
  on). By the rule of Dec 1 a moon's period is the time once around,
  measured from JPL's positions (`once_around.py`).
- TIER-1 TEXT INSIDE THIS FOLD (PROVENANCE_AUDIT.md, generated Dec 2;
  each line read): `idealized_orbits.py` line 1529 (Daphnis: "Keeler
  Gap moon - ~8 km diameter", 4 claims), line 1588 (Phoebe:
  "Irregular retrograde satellite"), line 1599 (every Saturn moon's
  orbit note: "pole RA=40.58 deg"); `saturn_visualization_shells.py`
  line 217 (the molecular hydrogen layer). By the Braid the first
  three are this fold's; the fourth is, only if that shell comes to
  the website.

## Part 1: measure first (no file of either repository changes)

For each of the 13 moons, against JPL, by the method the website's
night already uses (the index's `miss`, method `page_place_vs_jpl_v1`:
the page's place from one orbit against JPL's positions one and two
days on, the worse taken): the slip in degrees of its own orbit and in
km; whether it is over 2.4 degrees; and for each one over, the spacing
the night would pick, the slip left at that spacing, and whether it
reaches the one-hour ceiling. Say what JPL answers for Daphnis.
STOP with the table. A Report Names Its Items: every moon by name.

WHAT TO EXPECT, AN ESTIMATE AND NOT A MEASURE, NOT FOR A RULING. The
slip comes from the gap between the fitted period and the time once
around. For the 11 moons already measured, that gap alone reproduces
the night's slip over two days (export against index, both at these
commits): Metis 33.9 against 34.7 measured, Adrastea 33.1 against
33.5, Amalthea 9.9 against 10.0, Thebe 4.82 against 4.85, Io 0.53
against 0.48, Phobos 1.94 against 1.46. Applied to Saturn with the
planet's flattening and the moons' distances TAKEN FROM MEMORY, not
from a source: Pan, Daphnis, Prometheus and Pandora about 5 to 6
degrees a day; Mimas about 2 a day, 4 over two days; Enceladus about
0.8 a day, 1.6 over two days; Tethys, Dione and Rhea under 1 over two
days. So five would be over the limit, each near Amalthea's or
Thebe's case (orbits every 12 hours), and none near the ceiling. The
estimate does not hold for Titan and beyond, where the Sun's pull
matters more (the same method misses the Moon: 0.32 against 0.04).
Part 1 replaces all of it.

## Part 2: the decisions, one at a time, with the table on the page

Standing rulings carry over and are not asked again (Where We Are,
Settled): a source must describe the solution JPL's Horizons serves;
four figures where no source is read, and the box says so; a body over
2.4 degrees gets several orbits a day, the night picking the spacing;
the period is the time once around; a visitor's words are plain and a
session tests a draft before Tony sees it.

1. WHICH MOONS. All 13, or fewer. For Jupiter his ruling was "The 8
   major moons." Pan, Daphnis, Prometheus and Pandora are the ring
   moons; Daphnis may have no JPL answer today.
2. WHICH SHELLS COME WITH THE FOLD. Jupiter's fold shows its rings and
   radiation belts among its moons. Saturn's radiation belts and the
   Enceladus plasma torus are not served yet. Each one brought is
   researched by the Braid in this fold.
3. THE WHISKERS (next section).
4. TITAN TO STANDARD: keyed in the orrery, NASA's sentence and link,
   the once-around period, its accuracy row read against the solution
   JPL serves, and the same for the other moons ruled in (which of
   them a source covers, which print four figures with sentence 5).
5. THE LEFTOVER TEXT (the section after next): removal, and its scope.
Write the design record, in `documentation/`. STOP. The coordinating
session reviews it before Part 3.

## The whiskers (Tony, Dec 3: "consider the idea")

The idea: a short mark along the orbit on both sides of a moon's dot,
as long as the slip the night measured, so a visitor sees how far
along its path the real moon may be. The figure is already served
(`miss.served.position_deg` and `position_km`); no new question to
JPL.

Sized against the page (the distances in pixels are the Code
session's of Dec 2, worked out for a 390-pixel phone with Callisto's
orbit fitting the screen, not tried on a page):
- Each side of the dot: Metis 0.33 pixel, Adrastea 0.32, Amalthea
  0.35, Io 0.30, Thebe 0.15. At the opening view no whisker is seen.
- At the limit of 2.4 degrees a whisker is 4.2 percent of its ring's
  radius on each side: 7.5 pixels when one ring fills a phone (radius
  180 pixels). Metis's would be 5.5 pixels there. So it shows only
  when a visitor zooms until one inner moon's orbit fills the screen.
  That is the limit doing its job: 2.4 degrees was set as what a
  visitor may not notice.

Three ways, with what each costs:
- A. NO WHISKER. The box's second number ("drawn within about N km")
  carries it, as today.
- B. A TRUE-SIZE ARC, drawn only when it is a few pixels long at the
  zoom shown. Honest at every zoom, unseen at most of them; one more
  small trace per body, redrawn on zoom.
- C. A WHISKER OF A FIXED SMALLEST SIZE, so it always shows. Advised
  against: it draws the error larger than it is, the same fault as a
  digit not earned, turned around.
Points the talk should settle if B is tried:
- It is a bound, not the error at the minute shown: the worst over the
  two days one night's data is used (Show the Envelope of the
  Unknowable). The box or panel says so in plain words.
- It shows the slip along the orbit only. The miss toward or away from
  the planet (Metis: 1,689 km in distance, beside 4,255 km in
  position) stays in the box's numbers.
- Its look must not be read as a hover marker (a cross), a scale tick
  (an X) or a body (a dot).
- One rule for every room: any body with a served miss, drawn by its
  size in pixels. The planets' never reach a pixel.
Recommendation: B as a trial on a throwaway copy, for Tony's look on
his phone before he rules (Mode 5). It rides with the website half.

## The leftover text (Tony's ask 1; L-570 (left over in the orrery))

L-570's Gap asks for the full discovery. Done here for the orrery's
111 Tier-1 findings (PROVENANCE_AUDIT.md, run 20261202T232132Z): the
source lines of 60 were read; `shell_configs.py`'s 34 and the Sgr A*
tour's 17 were taken by file, as L-570 has them.

LEFT OVER BY BUILT WORK, FOR REMOVAL (five texts; the last two are new
to L-570):
1. The Sun's marker hover, `hover_text_sun`
   (`solar_visualization_shells.py`, line 814), 12 claims.
2. `perturbation_notes` (`idealized_orbits.py`, line 182; scored at
   lines 184 Mercury, 199 Earth, 227 Uranus, 241 Pluto). The dict's
   other entries carry the same kind of unsourced prose with no
   number, so the scanner does not score them: treat the dict as one
   class, not four lines.
3. The Pluto-Charon barycentre's hover (`idealized_orbits.py`, line
   2651), 4 claims.
4. NEW: the note on the orbits of Jupiter's eight moons
   (`idealized_orbits.py`, line 3956: "Analytical orbit uses mean
   elements in Jupiter equatorial frame ..."). Jupiter's fold closed
   Dec 2 and left it.
5. NEW: the Moon's osculating-orbit note (`idealized_orbits.py`, line
   4433). It gives Earth's equatorial bulge as the cause of the Moon's
   node turning "~19.3 deg/yr". From general knowledge, not read from
   a source here, the Sun's pull is the main cause; one more reason to
   remove and not to cite.

A CORRECTION TO L-570'S FALSE ALARMS. It lists 12 lines of
`idealized_orbits.py` as figures the orrery fills from JPL. Three were
read here and each holds a typed figure: line 1599 ("pole RA=40.58
deg"), line 1712 ("extreme axial tilt (97.77 deg)"), line 2583
("Period: 6.387 days (tidally locked)", "e~0.0002"). The other nine
(1588, 1832, 2515, 2538, 2561, 2598, 3071, 4714, 4736) were not read
past their first two lines. Each line is read before any exception is
written to `data/provenance_exceptions.json`; an exception over a
typed figure hides it for good.

NOT LEFT OVER, AND WHY (they wait for their own rooms, as L-570 says):
- Mars's and the Moon's shells (`mars_visualization_shells.py` lines
  341, 362, 505, 525; `moon_visualization_shells.py` lines 318, 340,
  517). The website serves no shell for Mars or the Moon, so no
  finished work reaches them, though both rooms are closed. Named
  here because "closed" could be read otherwise.
- Pluto and Charon (lines 2515 to 2598), Triton (1832), Uranus's
  moons (1712), Orcus and Quaoar (2949, 3071), the Earth-Moon
  barycentre (4714 to 4834), the shells of Venus, Mercury, Eris,
  Uranus and the comets.
- Not about a served body: two docstrings in `orrery_rendering.py`,
  the deprecated Pluto-centred view (line 2616, L-509 (obsolete
  code)), `coordinate_system_guide.py` (2), `object_type_analyzer.py`
  (3), `planet_visualization_utilities.py` (4), `orbital_elements.py`
  `planet_tilts`, `constants_new.py` `CENTER_BODY_RADII`,
  `info_dictionary.py` (2; L-571 (the orrery's i button)).

WHAT REMOVAL MEANS, FOR TONY'S WORD IN PART 2. His default: an
unsourceable claim is removed and the gap noted, not cited loosely.
Where the website already has sourced words for the body, the
orrery's hover takes those words from the export or goes without; it
is not rewritten from memory. L-570's check (the same text, or the
same store) is its own build and is not this fold's.

WHAT TELLS US IT WORKED: the scanner's next run no longer names these
lines, by file and line, and names no new one. Not a lower count.

## Parts 3 to 5: the build, across two repositories

- Part 3, THE ORRERY HALF: the moons ruled in are keyed, with their
  words, links, once-around periods, accuracy rows and the watch on
  the solution JPL serves; this fold's Tier-1 lines and the leftover
  texts are removed as ruled. The scanner, the maintenance run, the
  report with its token count. STOP. Tony commits and pushes.
- WHAT THE WEBSITE'S NIGHT DOES WITH THE FIRST HALF ALONE: once the
  orrery's night has written the export, the website's night names
  the new moons in its title, "NOT YET ON THE WEBSITE (n): ...", and
  goes on, not red (Tony's ruling of Dec 1, 20:26). Titan is already
  served; say in Part 3's report what the mirror does with a body
  that was served before it was keyed.
- Part 4, THE WEBSITE HALF, after a night carries the export: the
  mirror, the fold in the drawer, the boxes, the whiskers' trial if
  ruled. The served cache is rebuilt against JPL BEFORE the push (the
  first review of Dec 2).
- Part 5: Tony's look on his phone; then the close here.

## Not verified by this brief

- No moon of Saturn but Titan was measured: this session could not
  reach JPL from its computer and had no shell on Tony's.
- The Saturn estimate uses figures from memory. It is there to show
  the likely shape and nothing rests on it.
- The pixel sizes rest on the Code session's distances of Dec 2,
  which were worked out and not tried on a page.
- The three ledger rows the handoff names (L-431, L-564, L-566) were
  not read.
- Nothing was looked at on a page.

## Starter prompt, as recommended (one Code session designs and builds)

    This is a Code session in the orrery repository,
    palomas_orrery_for_github: Saturn's moons (L-558), a design talk
    first, then the orrery's half of the build.

    Read documentation/COORD_L558_saturn_fold_brief_20261203.md whole,
    and what it lists under "Read first".

    First the session-start gates: both HEADs, git status in both
    folders, and the skills you read.

    Then do Part 1, the measure, and STOP with its table. Change no
    file of either repository in Part 1.

    Part 2 is a talk: put the decisions to me one at a time, in plain
    words, and write the design record. STOP there. Do not start
    Part 3 until I say so.

## Starter prompt, the other way (a designer session, then Code)

    This is a design talk, no code: Saturn's moons (L-558). The work
    is in the orrery repository, palomas_orrery_for_github.

    Read documentation/COORD_L558_saturn_fold_brief_20261203.md whole,
    and what it lists under "Read first". First the session-start
    gates: both HEADs, and the skills compared.

    Do Part 1 if you can reach JPL; if you cannot, say so and stop.
    Then Part 2, one decision at a time, in plain words. Write the
    design record and the build brief for a Code session.

Brief written December 3, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
