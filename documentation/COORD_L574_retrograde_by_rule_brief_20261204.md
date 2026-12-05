<!-- Doc-Kind: hand | Brief for "retrograde" said by rule (L-574), written by the coordinating session of Dec 4 2026 (Claude Fable 5.2): what the word means as read from JPL and NASA, the rule proposed, where the word is typed today by name, the plane the orrery already stores for each moon, the pole trap at Uranus, the measure that comes first, the decisions for Tony, the build, the stops. No code. -->
# Brief: "retrograde" said by rule (L-574 (retrograde by rule))

Built on orrery e5a934dc224e9b586bc75554ff300488da32507d at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 29ce0b2104510a81d37e30b825b0bf1f67e3b250 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-04, 20:22 Chicago. Every fact below was
read from those two commits unless it says otherwise.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: BRIEF for a Code session, a small build in the orrery. Written
by a coordinating session (zero code), Claude Fable 5.2. It goes
BEFORE Uranus's fold
(`documentation/COORD_L558_uranus_fold_brief_20261204.md`): Uranus's
moons are the case the rule's first wording gets wrong.

## The job

The word "retrograde" is said by one rule, from numbers JPL gives, and
typed nowhere a visitor or Tony reads it. The rule lives in one place
in the orrery; the website gets its words through the export, as it
does today.

## Tony's words this brief carries

- Dec 3, to Saturn's Code session, as its design record quotes him
  (`documentation/DESIGN_L558_saturn_fold_20261203.md`, "RETROGRADE BY
  RULE"): "I would prefer the general rule"; and "yes" to building it
  as its own piece after Saturn's push.
- Dec 4, 20:36, to this session, asked which plane decides for a moon:
  "as defined astronomically not my choice. my understanding is that
  this is based on the ecliptic frame. please confirm."
- Dec 4, 20:42, "yes", to writing this brief on the basis reported to
  him: by the ecliptic for a body around the Sun; for a moon, by the
  plane JPL's own table uses for that moon.
- Dec 4, 21:24, on the typed words found wrong or uneven (below):
  "that's the reason for this fix". And on Uranus's stored pole: "we
  should fix the pole."; ruled at 21:47 as the pole section says.

## What the word means, as read on Dec 4

His understanding holds for bodies around the Sun and for far-out
captured moons. It does not hold for moons close to their planet.
- JPL's glossary (ssd.jpl.nasa.gov/glossary/inclination.html):
  inclination is the "Angle between the orbit plane and the ecliptic
  plane."
- NASA's Triton page (solarsystem.nasa.gov, Triton, In Depth): Triton
  "orbits in the opposite direction of its planet's rotation", and
  that is what the page names a retrograde orbit.
- Britannica, Uranus, Moons: the 18 moons it lists first are regular,
  with "prograde, low-inclination, and low-eccentricity orbits with
  respect to the planet".
- JPL's table, "Planetary Satellite Mean Elements"
  (https://ssd.jpl.nasa.gov/sats/elem/sep.html), uses three planes,
  by moon: the planet's equator, the moon's "local Laplace plane", or
  the ecliptic. Its figures, beside the orrery's stored ones, which
  its hovers label "J2000 ecliptic" (`data/osculating_cache.json`):

      moon             orrery, ecliptic   JPL's table   JPL's plane
      Titania          97.76              0.1           Uranus's equator
      Oberon           97.91              0.1           Uranus's equator
      Umbriel          97.71              0.1           Uranus's equator
      Ariel            97.72              0.0           Uranus's equator
      Miranda          98.54              4.4           Uranus's equator
      Portia           95.09              2.7           Laplace plane
      Mab              96.27              1.8           Laplace plane
      Charon, Nix      112.89, 112.88     0.0           Pluto's equator
      Triton           129.13             157.3         Neptune's equator
      Phoebe           172.87             175.2         Laplace plane
      Sycorax          (not defined)      157.0         ecliptic

  The Laplace plane, in JPL's glossary's words, is "the plane in which
  the satellite's nodal precession is contained (on average)", lying
  between the planet's orbital plane and its equator.
- HOW THESE WERE READ: JPL's table through a page reader that covered
  100,000 of the page's 111,581 characters and not its legend; the
  other three as search excerpts. Part 1 reads JPL's page itself.

## The rule proposed

1. A BODY AROUND THE SUN is retrograde when its inclination from the
   ecliptic, in JPL's orbit solution, is over 90 degrees.
2. A MOON is retrograde when its orbit is tilted over 90 degrees from
   the plane JPL's table of mean elements refers that moon to.
3. NO PLANE ON RECORD, NO WORD. A moon whose plane the orrery has not
   stored from a source says nothing, and the run names it.
4. ONE HOME. One function decides; every hover, description and
   export asks it. No text types the word or the same fact in other
   words.

## What stands today

THE ORRERY ALREADY STORES THE PLANE for every moon the export carries:
`once_around.py`, `REFERENCE_PLANES`, 23 entries by Horizons id, each
the pole of the plane JPL's table uses (the ecliptic for the Moon),
with its source lines, read from JPL's page on Dec 1 and Dec 3. The
same module already works out each moon's orbit axis from JPL's
positions. So for those 23 the rule needs no new source.

A CHECK MADE HERE, from the stored orbits and those stored poles (the
ecliptic's tilt, 23.4392911 degrees, taken from memory; a check only):

    Phoebe    175.09 degrees from its plane    JPL's table: 175.2
    Titan       0.35
    Iapetus     7.54
    Io          0.03
    Moon        5.03 (ecliptic)

THE POLE TRAP, MEASURED HERE. Against the poles stored in
`constants_new.py` (`planet_poles`, cited to the IAU's 2018 report):

    moon      from the stored pole   from the opposite pole   JPL's table
    Titania   179.88                 0.12                     0.1
    Miranda   175.48                 4.52                     4.4
    Portia    177.26                 2.74                     2.7
    Triton    156.82                 23.18                    157.3
    Charon    0.09                   179.91                   0.0

Uranus's stored pole and JPL's table measure from opposite ends of
one axis. The stored end is the one the IAU calls north, and Uranus
spins backward about it: a convention, not a fault. Used for the
moons as it stands, it calls all seven of Uranus's moons retrograde.
Neptune's and Pluto's agree with the table as stored.
`planet_visualization_utilities.py` (lines 568 to 608) types a spin
'sense' of 'retrograde' for Venus, Uranus and Pluto; flipping the pole
by that field would mend Uranus and break Pluto. So neither store is
the rule's input until it is read against JPL's table, moon by moon.
`planet_poles` also carries a note that its Uranus and Neptune rows
disagree with the IAU's table (L-322).

RULED (Tony, Dec 4, 21:47, "Yes"): the stored direction stays; the
stored figures, which by the manifest of Sep 22 are the IAU's for
Uranus's moons and not for Uranus itself, are corrected in Uranus's
fold; a moon's plane is stored from JPL's table, with JPL's
direction. None of that is this build's work. This build's part is
the rule's third point and the agreement check.

WHERE THE WORD IS TYPED TODAY, by file and line.
- Orbit hovers, `idealized_orbits.py`: line 1529 (Phoebe, "(retrograde,
  J2000 ecliptic)"), lines 1779 and 1782 (Triton, the same and
  "Retrograde orbit - likely captured Kuiper Belt object"; line 1780
  is a Tier-1 finding in the audit of Dec 4). Twelve lines print `i=`
  in a hover: 1383, 1529, 1543, 1659, 1779, 1791, 1802, 2819, 3886,
  3919, 4183, 5908. The design record said "about 20"; that count was
  not reproduced here.
- `celestial_objects.py`, descriptions that say "Retrograde: it moves
  around the Sun in the opposite direction to the planets." (ten
  comets on open paths, the wording Tony approved, by the module's
  note of Oct 26): lines 840,
  854, 875, 899, 911, 923, 934, 944, 958, 982.
- `celestial_objects.py`, THE SAME FACT IN OTHER WORDS: line 733
  (Halley, "Its orbit runs backward compared with the planets"), and
  lines 749, 757, 763, 769 (Hyakutake, Lemmon, Ikeya-Seki, NEOWISE:
  "goes around the Sun in the opposite direction to the planets").
- `celestial_objects.py`, `mission_info`: line 1685 (Triton,
  "Retrograde." and "Retrograde (left-handed) orbit."), lines 1690 and
  1695 (Despina, Galatea: "Retrograde (left-handed) orbit.").
- `info_dictionary.py`, 14 lines: 894 (Phoebe), 921 (Triton), 1859 and
  1862 (Ikeya-Seki), 1900 and 1908 (Halley), 1950 (Hyakutake), 1960
  (NEOWISE), 1965 (C/2025 K1), 2022 (Borisov), 2078 ('Oumuamua), 2081
  (3I/ATLAS), 2112 (ATLAS, C/2024 G3), 2222 (Lemmon). These feed the
  orrery's i button, a legacy feature left as it is (L-571 (the
  orrery's i button)).
- A rule already in code: `orbital_param_viz.py`, line 1007, says
  "Retrograde (i > 90 deg)" from whatever i it is handed, and line
  2265 explains it. `coordinate_system_guide.py`, lines 343, 355, 358
  and 430, teach "inclination i > 90" with no plane named.
- Comments only, not shown to anyone: `orbital_elements.py` (16
  lines), `comet_visualization_shells.py` line 204, `palomas_orrery.py`
  line 1166, `idealized_orbits.py` (docstrings and comments).
- A DIFFERENT THING, a planet's own spin: the typed 'sense' above, and
  11 lines of `shell_configs.py` ("spin direction
  (prograde/retrograde)"). Not this build.

WHAT IS WRONG OR UNEVEN TODAY.
- Despina and Galatea are typed retrograde. Their stored orbits are
  28.57 and 28.53 degrees from the ecliptic, and 0.55 and 0.51 from
  Neptune's stored pole. JPL's table was not read for them.
- Of the stored orbits around the Sun, 16 are over 90 degrees. Ten
  exported descriptions say "Retrograde:" (Tsuchinshan, ATLAS C/2024
  G3, C/2025 K1 and its fragments B, C and D, PANSTARRS, Borisov,
  'Oumuamua, 3I/ATLAS). Five say it in other words (the five named
  above). One says nothing: MAPS, at 144.52.
- Phoebe is retrograde by JPL's table and its exported description no
  longer says so (removed, unsourced, in Saturn's Part 3).

WHICH INCLINATION FOR A BODY AROUND THE SUN. The precedent is
`path_or_orbit.py` (L-510 (path or orbit by e)): Tony ruled the e JPL
classes by, the orbit solution's in JPL's Small-Body Database,
refreshed on the 30-day cycle, "Not today's heliocentric osculating
e." Its store, `data/small_body_solutions.json` (68 records), keeps
search, e, class, epoch_jd, fullname and fetched; it keeps no i. Its
fetch reads the solution's whole list of elements and keeps only e.

THE WEBSITE types the word in no code. It shows the ten descriptions,
mirrored from the export (`data/objects_config.json`). Fifteen saved
pictures under `gallery/` carry old words; those are L-520 (old
pictures carry old words), not this build.

## Part 1: measure first (no file of either repository changes)

1. Read JPL's page itself, whole, with its legend. For every moon the
   orrery defines (the 23 exported; Daphnis; Uranus's 7; Neptune's 3;
   Pluto's 5; the small-body systems' moons): JPL's plane, JPL's i,
   the table's ephemeris name, and the pole if the table gives one.
   Say what the legend says the equatorial tables measure from.
2. For each of those moons, from JPL's positions: the angle between
   its orbit axis and that plane. It must reproduce JPL's i, moon by
   moon. This is the check that can fail; the Uranus rows above are
   how it fails.
3. For every body around the Sun the orrery defines: the solution's i
   from JPL's database, and today's osculating i beside it. Name any
   body within 5 degrees of 90, where the two could disagree.
4. Every place the word, or the same fact in other words ("backward",
   "opposite direction", "left-handed"), reaches a hover, a panel, the
   export or a page: file and line, and whether the rule agrees.
STOP with the tables. A Report Names Its Items: every body by name.

## Part 2: the decisions, one at a time

1. THE SENTENCE A VISITOR READS for a body around the Sun. The
   approved one stands for ten comets. Whether the same sentence
   replaces the five in other words and is added for MAPS.
2. THE SENTENCE FOR A MOON. Drafted by the session, tested on a reader
   before Tony sees it (L-566 (the panel's words)). It must be true of
   the plane the rule used: "against its planet's spin" is true where
   JPL's plane is the equator or near it, and has to be checked where
   it is not (Phoebe).
3. THE ORRERY'S HOVER. It prints the ecliptic figure, a true number
   that the word is not decided on. Whether the hover adds the figure
   the word is decided on, with its plane named.
4. THE MOONS WITH NO PLANE STORED YET. By point 3 of the rule they say
   nothing until their fold stores their plane. That takes "retrograde"
   off Triton's hover until Neptune's fold, unless Triton's plane is
   stored now. Despina's and Galatea's typed words go either way.
5. THE LEGACY i BUTTON'S 14 LINES: left, by L-571, or the typed word
   removed there too.
6. THE TWO TEACHING TEXTS (`orbital_param_viz.py`,
   `coordinate_system_guide.py`): whether they name the plane.
Standing rulings are not asked again (Where We Are, Settled): a source
must describe what JPL serves; an unsourceable claim is removed and
the gap noted; a visitor's words are plain and tested first.

## Part 3: the build, in the orrery

- The rule in one module, with its tests: the bodies of Part 1 by
  name, each expected word; a planted moon just over and just under 90
  degrees; a moon with no plane stored, named and silent; and the
  agreement with JPL's table, which fails if a pole is turned over.
- The solution's i kept in `data/small_body_solutions.json`, if Part 1
  finds it is the right figure.
- Every typed instance ruled out is removed; the hovers and the export
  ask the rule.
- The sentence travels in words the page already prints, so the
  website needs no code. If the session finds it cannot, it says so
  before building: a new export field is carried by the website's
  mirror and printed by nothing until the page is taught to (the ring
  moons' sentence travels in a field of its own, `prediction`, which
  Saturn's Part 4 taught the page to print).
- The scanner, the maintenance run whole, the report with its token
  count or sizes. STOP. Tony looks at a comet's, Phoebe's and Triton's
  hover in the orrery, then commits and pushes.

## What the website's night does with this build alone

Expected, not run here: the orrery's night writes the export; the
website's night mirrors the changed descriptions into
`data/objects_config.json` and goes on, not red. The build says what
it saw: the mirror, run on a throwaway copy of the website with the
new export. On Dec 4 the pushed mirror passed with a new field added
to three moons (the handoff of that date).

## Out of scope

- Uranus's, Neptune's and Pluto's moons' words: each fold stores its
  moons' planes, and the word follows by the rule.
- A planet's own spin. The saved pictures (L-520). The legacy i button
  beyond decision 5. Any new moon.

## What tells us it works

- The agreement check prints each moon, its angle and JPL's figure,
  and how many it compared.
- The scanner no longer names `idealized_orbits.py` line 1780, by its
  first words, and names no new line.
- A search for the word and its other wordings in the files a visitor
  or Tony reads finds the rule's module and its tests only, and
  prints what it searched.

## Not verified by this brief

- JPL's table was read through a page reader, in part, without its
  legend. NASA's and Britannica's lines are search excerpts.
- Nothing was asked of JPL; every orbit figure is the orrery's stored
  one, some fetched as long ago as January 2026.
- The ecliptic's tilt in this session's check is from memory.
- Whether `orbital_param_viz.py` can be opened on a moon.
- Whether the typed figures in `orbital_elements.py` are drawn.
- Nothing was run on Tony's computer, and nothing looked at on a page.

## Records at the close

A note on L-574 with the tables, Tony's words on each decision, and
what was removed by name; Where We Are by section, within 130 lines;
the report in the form `CLAUDE.md` sets. If a skill's words change,
one version of that skill, with its ledger note.

## Starter prompt

    This is a Code session in the orrery repository,
    palomas_orrery_for_github: "retrograde" said by rule (L-574), a
    small build.

    Read documentation/COORD_L574_retrograde_by_rule_brief_20261204.md
    whole, and L-574 in the ledger.

    First the session-start gates: both HEADs, git status in both
    folders, and the skills you read.

    Then do Part 1, the measure, and STOP with its tables. Change no
    file of either repository in Part 1.

    Part 2 is a talk: put the decisions to me one at a time, in plain
    words. Do not start Part 3 until I say so.

Brief written December 4, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
