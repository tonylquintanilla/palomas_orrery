"""
celestial_objects.py - Celestial object definitions for Paloma's Orrery.

Master catalog of 192 objects queried from JPL Horizons. Each entry is a
dict carrying the Horizons ID, object type, display symbol, hover text, and
URL. An entry the website serves also carries 'key', the website's name
for it (export_objects.py writes only keyed entries), and 'horizons_name',
JPL's exact name for the object, which nothing in the orrery reads: the
gallery's Horizons check compares it with JPL's answer (L-395). 'name'
stays the orrery's own choice. Separated from the GUI so palomas_orrery.py
stays clean. Covers planets,
moons, dwarf planets, Lagrange points, Kuiper Belt / TNOs, comets (periodic,
long-period, interstellar, sungrazers), spacecraft, and asteroids. Also
provides shell checkbox builders for the visualization GUI.

Key functions:
    build_objects_list() - Assembles runtime object list from definitions
    get_all_var_names()  - Returns all checkbox variable names
    get_shell_var_names() - Returns shell-specific variable names
    build_shell_checkboxes() - Builds Tkinter checkbox widgets for shells

Consumed by: palomas_orrery.py (object selection, GUI checkboxes)

Role: data
Domain: orrery

Module updated: April 2026 with Anthropic's Claude Sonnet 4.6 with Gemini 3.5 Pro review
Module updated: October 10, 2026 with Anthropic's Claude Opus 5.5 (L-395,
the Horizons check: 'horizons_name' on the thirteen keyed entries; Halley
keyed, with Tony's words of 2026-10-08 and NASA's 1P/Halley page; Encke's
own entry, record 90000091, which until now only the website defined).
Module updated: October 22, 2026 with Anthropic's Claude Opus 5.5 (L-443,
slice 1 of the objects to the website: 50 entries keyed, each with JPL's
name; their descriptions sourced or trimmed and their links one per body,
by the words list Tony approved; Schaumasse, Howell and
Churyumov-Gerasimenko re-pinned to JPL's newest records; a wrong Deep
Space 1 comment on Tempel 2 corrected).
Module updated: October 24, 2026 with Anthropic's Claude Opus 5.5 (L-470:
C/2025 K1 is asked by JPL's permanent number for the comet, 1004075, as
DES=1004075; -- record 90004912, which it asked before, now holds another
comet, PANSTARRS (C/2025 B1), and its designation returns the comet and
its three pieces. The pieces' record comments corrected; four claims no
page supports taken out of the four descriptions; "hyperbolic" kept with
plain words for what it means, by Tony's rulings of this day.)
Module updated: October 25, 2026 with Anthropic's Claude Opus 5.5 (L-443,
build B of slice 2: the twelve spacecraft still flying among the planets
keyed for the website -- Voyager 1 and 2, New Horizons, Juno, Lucy, JUICE,
Psyche, Europa Clipper, BepiColombo, Solar Orbiter, Parker Solar Probe and
OSIRIS-APEX -- each with JPL's name and the description and link Tony
approved, BepiColombo's with no date, Juno's with nothing about when it
ends. Their dates are unchanged here; L-476 reads them from the path plan.)
Module updated: October 26, 2026 with Anthropic's Claude Opus 5.5 (L-443,
build B part 2: the fourteen comets on open paths keyed for the website,
each with JPL's exact name, the description Tony approved (JPL's terms
kept and explained: hyperbolic, near-parabolic, retrograde, perihelion)
and its link, and marked 'open_path', which the path plan and the export
read. West is asked as C/1975 V1-A, JPL's one record for it; McNaught's,
PANSTARRS's, Borisov (C/2025 V1)'s and Wierzchos's links replaced.)
Module updated: October 28, 2026 with Anthropic's Claude Opus 5.5 (L-501:
2026 ED138, the first dwarf-planet candidate from the Rubin Observatory,
added and keyed for the website, with JPL's exact name, the words Tony
approved with their orbit figures left out, and its Wikipedia link.)
Module updated: November 2, 2026 with Anthropic's Claude Opus 5.5 (L-507,
historical missions, slice 1: Galileo and Cassini keyed for the website,
each with JPL's exact name, NASA's mission page as its link, and
'mission_end', the day NASA's page says the mission ended, which the path
plan stops at. Cassini's description now says what its page supports.)
Module updated: November 3, 2026 with Anthropic's Claude Opus 5.5 (L-476:
the 20 planned entries that carried a typed 'end_date' lose it -- the 14
keyed spacecraft and West, McNaught, Tsuchinshan, 1I/Oumuamua,
2I/Borisov and 3I/ATLAS. A planned entry's span is read from its path
plan (path_drawing.entry_span), so it cannot go stale against JPL; its
'start_date' stays, the day path_plan.py asks the path from.
test_path_plan.py check 19 fails if a planned entry carries one again.)
Module updated: November 4, 2026 with Anthropic's Claude Opus 5.5 (L-510,
part 1: the typed 'open_path' leaves the 14 comets that carried it. Whether
a small body is drawn as a path or an orbit is its orbit solution's e in
JPL's Small-Body Database, at or above 1 a path (path_or_orbit.py), and no
field here decides it; test_path_or_orbit.py fails, naming the entry, if
'open_path' comes back. Wierzchos's recalled "outbound period ~200,000
years" replaced by JPL's database e and class.)
Module updated: November 5, 2026 with Anthropic's Claude Opus 5.5 (L-507,
more voyages: Pioneer 10, Pioneer 11, Rosetta, DART and Akatsuki keyed for
the website, each with JPL's exact name and 'mission_end', the day the
AGENCY'S OWN PAGE says the mission ended (NASA, ESA, JAXA), quoted on the
entry; their typed 'end_date' goes, as for every planned entry (L-476).
New field 'end_note': one sentence the website's text box prints after an
ended mission's opening, on what became of the craft -- the Pioneers still
fly; Akatsuki was orbiting Venus when contact was lost -- cited on the
entry like mission_info, and exported beside it (export_objects.py). The
Pioneers' dead NASA Ames link and DART's redirect replaced by their
mission pages; Rosetta's link is Wikipedia's, NASA having no Rosetta page.)
Module updated: November 6, 2026 with Anthropic's Claude Opus 5.5 (L-513,
the Moon's standards: the Moon keyed for the website's Earth room, 'moon',
with JPL's exact name read live; its quotation, which NASA's pages do not
carry, replaced by NASA's own words from its Moon facts page, whole, in
the NASA: "..." form, with that page as its link, by Tony's choices.)
Module updated: November 19, 2026 with Anthropic's Claude Opus 5.5 (L-432: COLOR_KEY_BY_NAME,
the name map L-297 added, removed; the colour table, now
orrery_colors.py, holds the Lagrange points under the names shown.)
Module updated: November 25, 2026 with Anthropic's Claude Opus 5.5 (L-533:
BepiColombo's horizons_name is JPL's name for record -121 as read that
day, "MPO-BepiColombo (Spacecraft)", on Tony's word; the name shown stays
BepiColombo.)
Module updated: November 25, 2026, evening, with Anthropic's Claude Opus
5.5 (L-554: BepiColombo's path is cut at JPL's fit date, 17 November
2026, 'path_cutoff', until JPL fits it again, by Tony's ruling of that
day; new field 'cutoff_file', the path file in JPL's sheet the cut was
made on, which the night holds JPL's to (horizons_check.cut_state); the
box's words in its 'cutoff_note' and 'end_note', Tony's approved
sentences, each under its source. A craft still flying may now carry
those two fields.)
Module updated: December 4, 2026 with Anthropic's Claude Opus 5.5 (L-574,
"retrograde" said by rule: the typed sentences came out of eighteen
entries' mission_info -- the ten "Retrograde: it moves around the Sun in
the opposite direction to the planets.", Halley's "Its orbit runs
backward compared with the planets", the four "It goes around the Sun in
the opposite direction to the planets.", and Triton's, Despina's and
Galatea's "Retrograde (left-handed) orbit." (Despina and Galatea go
around Neptune the same way Neptune spins). build_objects_list adds
retrograde.py's sentence where the rule says so.)
Module updated: December 5, 2026, night, with Anthropic's Claude Opus 5.5
(L-558: the note above says "the same way Neptune spins" where it said
"the usual way", the hover's words by Tony's ruling of Dec 5; Despina's
and Galatea's orbit axes are 0.55 and 0.51 degrees from Neptune's spin
axis. A comment only.)
Module updated: December 6, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Neptune's fold, Part 3: Neptune's six keyed, nearest first -- Despina,
Galatea, Larissa, Proteus, Triton, Nereid; Proteus, Larissa and Nereid new
to the orrery -- each with key, horizons_name and NASA's sentence in place
of the typed period.)
Module updated: December 7, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Pluto's fold, Part 3: Pluto and its five moons keyed -- pluto, charon,
styx, nix, kerberos, hydra -- each with horizons_name and NASA's sentence
in place of the typed period (read Dec 7 from each body's page at
science.nasa.gov, its own summary). Pluto's and Charon's boxes carry the
center-of-mass words of ruling 5, Pluto's also why that point lies outside
it; the barycentre's carries ruling 9's tipped-over sentence and is drawn
an open white square (ruling 3). Pluto names its period centre, '@9'
(period_centre, read by export_objects): its period is the one it takes
around the centre of mass with Charon, 6.39 days, not its 248 years
around the Sun, which stay on the barycentre's row.)

Module updated: December 10, 2026 with Anthropic's Claude Opus 5.5 (L-554,
BepiColombo's refit: path_cutoff, cutoff_file, cutoff_note and end_note
taken off together, with their comments, on Tony's go-ahead of Dec 10.
JPL's sheet for -121 (Revised: Dec 08, 2026), read by the orrery's night
on 2026-12-10, reads "Data fit through 2026-Dec-07, prediction thereafter."
on path file bc_mpo_fcp_00250_20181020_20270411_v01 (data/
spacecraft_sheets.json; the night said JPL REFIT). The path is drawn to
JPL's end again, and the box is a flying craft's.)
Module updated: December 12, 2026 with Anthropic's Claude Opus 5.5 (L-578,
R7 of the push-4 brief: each dwarf planet's words open by saying which
kind, the IAU's five as the IAU's own page names them, Gonggong, Quaoar, Orcus
and Sedna by Mike Brown's ranked list (Tony's "A"), 2026 ED138 by
Rubin's release; Leleakuhonua's copied sentence replaced by JPL's class.)
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
the surfaces: the four giants' cloud_layer checkbox reads "1 bar level",
the row name Tony ruled on Dec 15; the key stays cloud_layer.)
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    Half 1b: the giants' surface key is one_bar_level, Tony's word of
    Dec 16; each giant's var_suffix carries it, so the
    checkbox variable and the tooltip string found by that name are
    <giant>_one_bar_level_var and <giant>_one_bar_level_info.)
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    Tony's look of Dec 16: the giants' checkbox label reads "1 Bar Level",
    capitalized like the other feature titles; the box's words unchanged.)
Module updated: December 21, 2026 with Anthropic's Claude Opus 5.6 (L-596: the
    Pluto system's box in three parts. New optional fields 'measured_note'
    and 'inferred_note', beside mission_info; body_box() lays the three out
    for every hover that prints mission_info. No other entry has them.)
Module updated: December 22, 2026 with Anthropic's Claude Opus 5.6 (L-596, Tony's
    look of Dec 22, "the hover is cut off": that box has no blank lines and
    lines up to 96 characters, so it fits his screen; the entry carries its
    width, 'mission_info_width', which the hover's own wrapping reads.)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-600:
    US spelling, "traveling", in New Horizons' description.)
Module updated: December 25, 2026 with Anthropic's Claude Opus 5.6 (L-529,
    L-177: Mercury's checkbox "-- Hill Sphere, largest size".)
Module updated: January 1, 2027 with Anthropic's Claude Opus 5.6 (L-603, step 1: five
    asteroids missions visit -- Didymos, Torifune, 1998 KY26, Gaspra and
    Ida -- added and keyed for the website, with JPL's exact names and
    Tony's words, two of them his approved replacements of that evening.)
Module updated: January 1, 2027 with Anthropic's Claude Opus 5.6 (L-603, L-547: those
    five reworded in clear text and first in their hover, by the new field
    'words_first'; which bodies JPL can center on, by the new fields
    'center_refused' and 'center_dates', with Didymos and Steins added.)
"""

import re
from datetime import datetime
import retrograde   # L-574: the word "retrograde", by rule


# WHICH BODIES JPL CAN CENTER ON (L-547). Every center offered was asked of
# JPL on January 1, 2027: the Sun's position seen from it, for January 2, 2027.
# Two optional fields on an entry carry the answer; neither changes its id or
# its center_id, which other questions use.
#   'center_refused'  JPL cannot center on it, and the orrery does not offer
#                     it: the reason, and the day JPL was asked. It outranks a
#                     center_id. The body is drawn around every other center.
#   'center_dates'    (first, last) moment JPL can center on it, in JPL's own
#                     figures and on its clock (TDB), read from its answer "No
#                     ephemeris for center ... prior to / after". It is offered,
#                     and a plot outside them is refused in words.
NO_SUCH_CENTER = {'reason': 'JPL has no such center, on any date',
                  'asked': '2027-01-01'}
JPL_CENTER_FAULT = {'reason': 'JPL answers "getbody() cannot find station '
                              'file", a fault of its own that it may mend',
                    'asked': '2027-01-01'}
PSYCHE_CENTER = {'reason': "20000016 is not a center; JPL's, 2000016, covers "
                           'only October 11 to 13, 2023',
                 'asked': '2027-01-01'}


OBJECT_DEFINITIONS = [
    # Existing Celestial Objects
    {'name': 'Sun', 'key': 'sun', 'id': '10', 'horizons_name': 'Sun', 'var_name': 'sun_var', 'color_key': 'Sun', 'symbol': 'circle', 'object_type': 'fixed', 
    'id_type': None, 
    'mission_info': 'Horizons: 10. NASA: "The Sun\'s gravity holds the solar system together, keeping everything in its orbit."', 
    'mission_url': 'https://science.nasa.gov/sun/'},

    {'name': 'Mercury', 'key': 'mercury', 'id': '199', 'horizons_name': 'Mercury', 'var_name': 'mercury_var', 'color_key': 'Mercury', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': None, 
    'mission_info': 'Horizons: 199. NASA: "Mercury is the smallest planet in our solar system and the nearest to the Sun."', 
    'mission_url': 'https://science.nasa.gov/mercury/'},

    {'name': 'Venus', 'key': 'venus', 'id': '299', 'horizons_name': 'Venus', 'var_name': 'venus_var', 'color_key': 'Venus', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': None, 
    'mission_info': 'Horizons: 299. NASA: "Venus is the second planet from the Sun, and the sixth largest planet. It\'s the hottest planet in our solar system."', 
    'mission_url': 'https://science.nasa.gov/venus/'},

    {'name': 'Earth', 'key': 'earth', 'id': '399', 'horizons_name': 'Earth', 'var_name': 'earth_var', 'color_key': 'Earth', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': None, 
    'mission_info': 'Horizons: 399. Our home planet.', 
     'mission_url': 'https://science.nasa.gov/earth/'},

    # L-513: keyed 2026-11-06 for the website's Earth room (slug 'moon').
    # horizons_name read live that day from JPL's Lookup: 301 in the
    # major-body index is "Moon", natural satellite, SPKID 301; the
    # small-body index answers only 301 Bavaria (SPKID 20000301).
    # The sentence, Tony's choices of 2026-11-06 (L-513): NASA's own words
    # from its Moon facts page, in the NASA: "..." form every other body
    # uses, with that page as the link. NASA's whole sentence is quoted,
    # so nothing is cut (Tony left whole or "..." to the session). The
    # sentence it replaces, NASA: "The Moon rotates exactly once each time
    # it orbits our planet.", is on neither NASA's Moon page nor its facts
    # page (read 2026-11-06), so it came out.
    # Source: NASA, "Moon Facts - NASA Science",
    # https://science.nasa.gov/moon/facts/ (read 2026-11-06): "The Moon
    # makes a complete orbit around Earth in 27 Earth days and rotates or
    # spins at that same rate, or in that same amount of time."
    {'name': 'Moon', 'key': 'moon', 'id': '301', 'horizons_name': 'Moon', 'var_name': 'moon_var', 'color_key': 'Moon', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 301. NASA: "The Moon makes a complete orbit around Earth in 27 Earth days and rotates or spins at that same rate, or in that same amount of time."',
     'mission_url': 'https://science.nasa.gov/moon/facts/'},

    # Earth-Moon Barycenter - highest mass ratio of any PLANET-moon system (1.23%)
    # Barycenter is INSIDE Earth (~4,670 km from center, ~1,700 km below surface)
    # JPL Horizons ID: 3 (Earth-Moon system barycenter)
    {'name': 'Earth-Moon Barycenter', 'id': '3', 'var_name': 'earth_moon_barycenter_var',
     'color_key': 'Earth', 'symbol': 'square-open', 'object_type': 'barycenter',
     'mission_info': 'Center of mass for the Earth-Moon system. Period: 27.32 days. Highest mass ratio (1.23%) of any planet-moon system!'},

    {'name': 'Mars', 'key': 'mars', 'id': '499', 'horizons_name': 'Mars', 'var_name': 'mars_var', 'color_key': 'Mars', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': None, 
    'mission_info': 'Horizons: 499. NASA: "Mars is one of the easiest planets to spot in the night sky -- it looks like a bright red point of light."', 
    'mission_url': 'https://science.nasa.gov/mars/'},

    {'name': 'Jupiter', 'key': 'jupiter', 'id': '599', 'horizons_name': 'Jupiter', 'var_name': 'jupiter_var', 'color_key': 'Jupiter', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': None, 
    'mission_info': 'Horizons: 599. NASA: "Jupiter is the largest and oldest planet in our solar system."', 
    'mission_url': 'https://science.nasa.gov/jupiter/'},

    # Trojan Asteroids
    # Lucy L4 Trojan Targets (Leading Jupiter Trojans)
    # All have center_id to enable asteroid-centered flyby visualization
    
    {'name': 'Eurybates', 'key': 'eurybates', 'id': '1973 SO', 'horizons_name': '3548 Eurybates', 'var_name': 'eurybates_var', 'color_key': 'Eurybates', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody',
    'center_id': '920003548',  # Numeric ID for use as Horizons center (3548 Eurybates)
    'mission_info': 'Lucy flies past it on August 11, 2027. A C-type (carbon-rich) asteroid with a small moon, Queta.', 
    'mission_url': 'https://en.wikipedia.org/wiki/3548_Eurybates'},

    # Patroclus-Menoetius Binary System (Lucy Mission target - flyby March 2, 2033)
    # Source: JPL Horizons satellite solution (JPL#82), Brozovic et al. 2024 (AJ 167:104)
    # Binary parameters: a=692.5 km, P=4.283 days, mass ratio ~78%/22%, density 0.88 g/cm3
    
    {'name': 'Patroclus-Menoetius Barycenter', 'id': '20000617', 'var_name': 'patroclus_barycenter_var',
     'color_key': 'Patroclus', 'symbol': 'square-open', 'object_type': 'barycenter',
     'id_type': 'majorbody',
     'start_date': datetime(2000, 1, 1, 12, 0), 'end_date': datetime(2050, 12, 1, 0, 0),
     'mission_info': 'Center of mass for Patroclus-Menoetius binary Trojan system. Lucy flyby: March 3, 2033.',
     'mission_url': 'https://lucy.swri.edu/targets/Patroclus-Menoetius.html'},

    {'name': 'Patroclus', 'key': 'patroclus', 'id': '920000617', 'horizons_name': '617 Patroclus', 'var_name': 'patroclus_var', 'color_key': 'Patroclus', 
     'symbol': 'circle-open', 'object_type': 'orbital',  # Changed to satellite - orbits barycenter
     'id_type': 'majorbody',
     'helio_id': 'A906 UL',           # For Sun-centered plots (smallbody solution)
     'helio_id_type': 'smallbody',
     'center_id': '920000617',  # Patroclus body center (for Lucy trajectory)
     'start_date': datetime(2000, 1, 1, 12, 0), 'end_date': datetime(2050, 12, 1, 0, 0),
     'mission_info': 'Two Jupiter Trojans of nearly the same size, Patroclus and Menoetius, orbiting each other. Lucy flies past them in March 2033.',
     'mission_url': 'https://en.wikipedia.org/wiki/617_Patroclus'},

    {'name': 'Menoetius', 'id': '120000617', 'var_name': 'menoetius_var', 'color_key': 'Menoetius', 
     'symbol': 'circle-open', 'object_type': 'orbital',
     'id_type': 'majorbody',
     'center_id': '120000617',  # Menoetius body center (for Lucy trajectory)
     'start_date': datetime(2000, 1, 1, 12, 0), 'end_date': datetime(2050, 12, 1, 0, 0),
     'mission_info': 'Secondary body of binary Trojan. D=104 km. Binary period: 4.28 days. Named for Patroclus\'s father.',
     'mission_url': 'https://lucy.swri.edu/targets/Patroclus-Menoetius.html'},   

    {'name': 'Polymele', 'key': 'polymele', 'id': '1999 WB2', 'horizons_name': '15094 Polymele', 'var_name': 'polymele_var', 'color_key': 'Polymele', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody',
    'center_id': '920015094',  # Numeric ID for use as Horizons center (15094 Polymele)
    'mission_info': 'Lucy flies past it in September 2027. A P-type (primitive) asteroid with a small moon, Shaun, found in 2022 when Polymele passed in front of a star.', 
    'mission_url': 'https://en.wikipedia.org/wiki/15094_Polymele'},

    {'name': 'Leucus', 'key': 'leucus', 'id': '1997 TS25', 'horizons_name': '11351 Leucus', 'var_name': 'leucus_var', 'color_key': 'Leucus', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody',
    'center_id': '20011351',  # Numeric ID for use as Horizons center (11351 Leucus)
    'mission_info': 'Lucy flies past it on April 18, 2028. A D-type asteroid with a dark, primitive surface, which rotates very slowly.', 
    'mission_url': 'https://en.wikipedia.org/wiki/11351_Leucus'},

    {'name': 'Orus', 'key': 'orus', 'id': '1999 VQ10', 'horizons_name': '21900 Orus', 'var_name': 'orus_var', 'color_key': 'Orus', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody',
    'center_id': '20021900',  # Numeric ID for use as Horizons center (21900 Orus)
    'mission_info': 'Lucy flies past it on November 11, 2028, its last stop among the Trojans that lead Jupiter. A D-type asteroid.', 
    'mission_url': 'https://en.wikipedia.org/wiki/21900_Orus'},

    {'name': 'Saturn', 'key': 'saturn', 'id': '699', 'horizons_name': 'Saturn', 'var_name': 'saturn_var', 'color_key': 'Saturn', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': None, 
    'mission_info': 'Horizons: 699. NASA: "Saturn is the sixth planet from the Sun and the second largest planet in our solar system."', 
    'mission_url': 'https://science.nasa.gov/saturn/'},

    {'name': 'Uranus', 'key': 'uranus', 'id': '799', 'horizons_name': 'Uranus', 'var_name': 'uranus_var', 'color_key': 'Uranus', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': None, 
    'mission_info': 'Horizons: 799. NASA: "Uranus is the seventh planet from the Sun, and the third largest planet in our solar system -- about four times wider than Earth."', 
    'mission_url': 'https://science.nasa.gov/uranus/'},

    {'name': 'Neptune', 'key': 'neptune', 'id': '899', 'horizons_name': 'Neptune', 'var_name': 'neptune_var', 'color_key': 'Neptune', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': None, 
    'mission_info': 'Horizons: 899. NASA: "Dark, cold and whipped by supersonic winds, giant Neptune is the eighth and most distant major planet orbiting our Sun."', 
    'mission_url': 'https://science.nasa.gov/neptune/'},

    {'name': 'Planet 9', 'id': 'planet9_placeholder', 'var_name': 'planet9_var', 'color_key': 'orbital', 
    'symbol': 'circle', 'object_type': 'hypothetical', 
    'id_type': None, 
    'mission_info': 'Hypothetical planet with estimated mass of 5-10 Earths at ~400-800 AU. Not yet directly observed. Visualization is our estimate and not from JPL Horizons.',
    'mission_url': 'https://en.wikipedia.org/wiki/Planet_Nine'},

# Centaurs asteroids

    {'name': 'Chariklo', 'key': 'chariklo', 'id': '1997 CU26', 'horizons_name': '10199 Chariklo', 'var_name': 'chariklo_var', 'color_key': 'Chariklo', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody', 
    'mission_info': 'Horizons: 1997 CU26. Large Centaur.', 
    'mission_url': 'https://science.nasa.gov/solar-system/asteroids/10199-chariklo/'},

# Dwarf planets

# Which kind of dwarf planet each body is (L-578, R7 of the brief
# documentation/BRIEF_L578_push4_scenes_and_comets_20261212.md; Tony's
# rulings of Dec 12, 2026, 10:17 and 10:22, "we should use the IAU
# designations"). The sentence comes first in each body's words.
# THE IAU'S FIVE, Ceres, Pluto, Haumea, Makemake and Eris, and the Pluto
# system's mark, open with "One of the five dwarf planets the
# International Astronomical Union (IAU) recognizes."
# Source: International Astronomical Union, "Pluto and the Developing
# Landscape of Our Solar System", Astronomy FAQs,
# https://www.iau.org/IAU/IAU/Astronomy-FAQs/Pluto.aspx?hkey=c12789d9-1fd1-45db-9ca5-b7ad2bbdc2cd
# (read 2026-12-12), under "Dwarf planets in our Solar System": "Aside
# from Pluto, there are four currently recognised dwarf planets in our
# Solar System: Ceres, Haumea, Makemake and Eris."
# Also: NASA Science, "Dwarf Planets",
# https://science.nasa.gov/dwarf-planets/ (read 2026-12-12): "So far, the
# IAU has only recognized five dwarf planets." and "In order of distance
# from the Sun they are: Ceres, Pluto, Haumea, Makemake, and Eris."
# Note: the IAU's site was rebuilt; its old address for this page,
# https://www.iau.org/public/themes/pluto/, answers 404 (2026-12-12).
# GONGGONG, QUAOAR, ORCUS AND SEDNA open with "Not one of the five dwarf
# planets the International Astronomical Union (IAU) recognizes. Mike
# Brown of Caltech, in his ranked list, counts it a dwarf planet with
# "near certainty"." (Tony's "A", Dec 12, 2026: the list never says
# "candidate", so the words do not either.)
# Source: Mike Brown, "How many dwarf planets are there in the outer
# solar system?", https://web.gps.caltech.edu/~mbrown/dps.html (read
# 2026-12-12, the page "As of Mon Dec 07 2026"): Gonggong (2007OR10),
# Quaoar (2002LM60), Sedna (2003VB12) and Orcus (2004DW) each ranked
# "near certainty", which the page defines: "We are confident enough in
# the size estimate to know that each one of these must be a dwarf
# planet even if predominantly rocky."
# Each of the four's next sentence lost its own "dwarf planet" the same
# day, so the IAU is never credited with it; nothing else in it changed.

# Pluto (L-558, Pluto's fold, Dec 7, 2026). Its period is the one it takes
# around the centre of mass it circles with Charon ('period_centre': '@9');
# its 248 years around the Sun are the barycentre's, below. "Outside
# Pluto": the centre of mass is 2,131 km from Pluto's centre
# (constants_new.PLU060_PLUTO_CHARON_POSITION_PLACE_KM, its Note), and
# Pluto's equatorial diameter is about 2,377 km (NASA, Pluto Facts,
# https://science.nasa.gov/dwarf-planets/pluto/facts/, read 2026-12-07),
# a radius near 1,188 km. "About one eighth": the mass ratio 0.1220 (the
# same row's Source line).
    {'name': 'Pluto', 'key': 'pluto', 'id': '999', 'horizons_name': 'Pluto', 'var_name': 'pluto_var',
     'color_key': 'Pluto', 'symbol': 'circle', 'object_type': 'orbital',
     'id_type': None,
     'period_centre': '@9',
     'mission_info': 'Horizons: 999. One of the five dwarf planets the International Astronomical Union (IAU) recognizes. NASA: "Pluto was once our solar system\'s ninth planet, but has been reclassified as a dwarf planet." Pluto and Charon are a double system. They circle each other around a point between them, their center of mass (barycenter), shown as a white square. That point lies outside Pluto, because Charon has about one eighth of Pluto\'s mass.',
     'mission_url': 'https://science.nasa.gov/dwarf-planets/pluto/'},

    # The Pluto system's centre of mass, the website's Pluto system row. An
    # open white square (L-558, ruling 3). Its sentence is ruling 9's; "the
    # same faces": NASA's Charon page, "The same surfaces of Charon and
    # Pluto always face each other, a phenomenon called mutual tidal
    # locking." (https://science.nasa.gov/dwarf-planets/pluto/moons/charon/,
    # read 2026-12-07). "Tipped over" and "backward": measured, the system's
    # pole 119.6 degrees from the barycentre's orbit around the Sun (the
    # design record, documentation/DESIGN_L558_pluto_fold_20261207.md, 1.5).
    {'name': 'Pluto-Charon Barycenter', 'key': 'pluto_barycenter', 'id': '9', 'horizons_name': 'Pluto Barycenter', 'var_name': 'pluto_barycenter_var',
     'color_key': 'Pluto-Charon Barycenter', 'symbol': 'square-open', 'object_type': 'barycenter',
     'mission_info': 'Horizons: 9. Pluto is one of the five dwarf planets the International Astronomical Union (IAU) recognizes. The center of mass of Pluto and Charon (barycenter). The Pluto system is tipped over: Pluto and Charon circle their center of mass backward compared with their path around the Sun. Each spins in step with that circling, so the two always keep the same faces turned toward each other.',
     # The box's other two parts (L-596), Tony's words of Dec 21, 2026,
     # 16:57 ("Approved as worded."). The days are measured from JPL's
     # positions (once_around.py) and filled where the marker stands, from
     # Pluto's and Charon's records. "Outside" and "one eighth": Pluto's
     # own comment, above.
     'measured_note': 'Pluto and Charon each take {once_around: Pluto@9, Charon} days to go once around their center of mass.',
     'inferred_note': 'Their center of mass lies outside Pluto, because Charon has about one eighth of Pluto\'s mass.',
     'mission_url': 'https://science.nasa.gov/dwarf-planets/pluto/'},

    {'name': 'Ceres', 'key': 'ceres', 'id': 'A801 AA', 'horizons_name': '1 Ceres', 'var_name': 'ceres_var', 'color_key': 'Ceres', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': 'smallbody', 
    'center_id': '2000001',  # Numeric ID for use as Horizons center    
    'mission_info': 'Horizons: A801 AA. One of the five dwarf planets the International Astronomical Union (IAU) recognizes. NASA: "Ceres was the first object discovered in the main asteroid belt and is named for the Roman goddess of agriculture." NASA\'s Dawn spacecraft went into orbit around it in 2015.', 
    'mission_url': 'https://science.nasa.gov/dwarf-planets/ceres/'},

#    {'name': 'Haumea', 'id': '2003 EL61', 'var_name': 'haumea_var', 'color_key': 'Haumea', 'symbol': 'circle', 'object_type': 'orbital', 
#    'id_type': 'smallbody', 
#    'mission_info': 'Horizons: 2003 EL61. Haumea is an oval-shaped dwarf planet that is one of the fastest rotating large objects in our solar system.', 
#    'mission_url': 'https://science.nasa.gov/dwarf-planets/haumea/'},

    # Haumea System (136108 Haumea) - has 2 moons
    # Pattern: Barycenter 20XXXXXX, Primary 920XXXXXX, First moon 120XXXXXX, Second moon 220XXXXXX
#    {'name': 'Haumea System Barycenter', 'id': '20136108', 'var_name': 'haumea_barycenter_var',
#     'color_key': 'Haumea', 'symbol': 'square-open', 'object_type': 'barycenter',
#     'id_type': 'majorbody',
#     'mission_info': 'Center of mass for Haumea triple system. Moon periods: Hi\'iaka 49 days, Namaka 18 days.'},

    {'name': 'Haumea', 'key': 'haumea', 'id': '920136108', 'horizons_name': '136108 Haumea', 'var_name': 'haumea_var', 
    'color_key': 'Haumea', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': 'majorbody',
    'helio_id': '2003 EL61',  # For Sun-centered plots (smallbody solution)
    'helio_id_type': 'smallbody',
    'center_id': '920136108',  # Haumea body center (for centered views)
    'center_refused': NO_SUCH_CENTER,
    'mission_info': 'Horizons: 136108 Haumea. One of the five dwarf planets the International Astronomical Union (IAU) recognizes. It has rings, and spins about once every 4 hours, fast enough to stretch it into an oval like a football.', 
    'mission_url': 'https://science.nasa.gov/dwarf-planets/haumea/'},    

    # Eris-Dysnomia Binary System (136199 Eris)
    # Pattern: Barycenter 20XXXXXX, Primary 920XXXXXX, Secondary 120XXXXXX
#    {'name': 'Eris-Dysnomia Barycenter', 'id': '20136199', 'var_name': 'eris_barycenter_var',
#     'color_key': 'Eris', 'symbol': 'square-open', 'object_type': 'barycenter',
#     'id_type': 'majorbody',
#     'mission_info': 'Center of mass for Eris-Dysnomia system. Binary period: 15.79 days.'},

    {'name': 'Eris', 'key': 'eris', 'id': '920136199', 'horizons_name': '136199 Eris', 'var_name': 'eris_var', 'color_key': 'Eris', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': 'majorbody',
    'helio_id': '2003 UB313',  # For Sun-centered plots (smallbody solution)
    'helio_id_type': 'smallbody',
    'center_id': '920136199',  # Eris body center (for centered views)
    'mission_info': 'Horizons: 136199 Eris. One of the five dwarf planets the International Astronomical Union (IAU) recognizes. The most massive known dwarf planet, about the same size as Pluto.', 
    'mission_url': 'https://science.nasa.gov/dwarf-planets/eris/'},

#    {'name': 'Eris/Dysnomia', 'id': '20136199', 'var_name': 'eris2_var', 'color_key': 'Eris', 'symbol': 'circle', 'object_type': 'satellite', 
    # 20136199 satellite solution (required for Eris centered plots) 
#    'id_type': 'smallbody', 
#    'mission_info': 'Eris is a dwarf planet about the same size as Pluto, but it\'s three times farther from the Sun.', 
#    'mission_url': 'https://science.nasa.gov/dwarf-planets/eris/'},

    # Gonggong-Xiangliu Binary System (225088 Gonggong)
    # Pattern: Barycenter 20XXXXXX, Primary 920XXXXXX, Secondary 120XXXXXX
    # NOTE: Gonggong-Xiangliu Barycenter removed - mass ratio ~0.013 means barycenter is
    # only ~312 km from Gonggong's center (inside the ~615 km body). Not visually meaningful.
    # Use Gonggong-centered mode instead (Xiangliu orbiting Gonggong).
    # {'name': 'Gonggong-Xiangliu Barycenter', 'id': '20225088', 'var_name': 'gonggong_barycenter_var',
    #  'color_key': 'Gonggong', 'symbol': 'square-open', 'object_type': 'barycenter',
    #  'id_type': 'majorbody',
    #  'mission_info': 'Center of mass for Gonggong-Xiangliu system. Binary period: 25.22 days.'},

    {'name': 'Gonggong', 'key': 'gonggong', 'id': '920225088', 'horizons_name': '225088 Gonggong', 'var_name': 'gonggong_var', 'color_key': 'Gonggong', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': 'majorbody',
    'helio_id': '2007 OR10',  # For Sun-centered plots (smallbody solution)
    'helio_id_type': 'smallbody',
    'center_id': '920225088',  # Gonggong body center (for centered views)
    'center_refused': NO_SUCH_CENTER,
    'mission_info': 'Horizons: 225088 Gonggong. Not one of the five dwarf planets the International Astronomical Union (IAU) recognizes. Mike Brown of Caltech, in his ranked list, counts it a dwarf planet with "near certainty". Its orbit is highly inclined.', 
    'mission_url': 'https://en.wikipedia.org/wiki/Gonggong_(dwarf_planet)'},

    {'name': 'Makemake', 'key': 'makemake', 'id': '20136472', 'horizons_name': '136472 Makemake', 'var_name': 'makemake_var', 'color_key': 'Makemake', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': 'majorbody',
    'helio_id': '2005 FY9',  # For Sun-centered plots; 
    'center_refused': NO_SUCH_CENTER,
    'mission_info': 'Horizons: 2005 FY9. One of the five dwarf planets the International Astronomical Union (IAU) recognizes. It is slightly smaller than Pluto, and is the second-brightest object in the Kuiper Belt.', 
    'mission_url': 'https://science.nasa.gov/dwarf-planets/makemake/'},

#    Note: JPL has no satellite ephemeris for Makemake yet (MK2 discovered 2015)
#    {'name': 'Makemake', 'id': '20136472', 'var_name': 'makemake_var', 'color_key': 'Makemake', 'symbol': 'circle', 'object_type': 'orbital', 
#    'id_type': 'majorbody',
#    'helio_id': '2005 FY9',  # For Sun-centered plots
#    'mission_info': 'Horizons: 136472 Makemake. Second-brightest Kuiper Belt object. Has one known moon (MK2).', 
#    'mission_url': 'https://science.nasa.gov/dwarf-planets/makemake/'},    

    {'name': 'Mani', 'key': 'mani', 'id': '2002 MS4', 'horizons_name': '307261 Mani', 'var_name': 'ms4_var', 'color_key': 'MS4', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': 'smallbody', 
    'mission_info': 'Horizons: 2002 MS4. One of the largest Kuiper Belt objects with no known moons.', 
    'mission_url': 'https://en.wikipedia.org/wiki/307261_Mani'},

    {'name': 'Orcus', 'key': 'orcus', 'id': '920090482', 'horizons_name': '90482 Orcus', 'var_name': 'orcus_var', 'color_key': 'Orcus', 'symbol': 'circle', 'object_type': 'orbital', 
    'center_id': '920090482', # PRIMARY body ID for use as Horizons center (not small body designation)
    'helio_id': '2004 DW',
    'helio_id_type': 'smallbody',
#    {'name': 'Orcus', 'id': '2004 DW', 'var_name': 'orcus_var', 'color_key': 'Orcus', 'symbol': 'circle', 'object_type': 'orbital', 
#    'id_type': 'smallbody', 
#    'center_id': '2090482', # Numeric ID for use as Horizons center; Orcus's moon Vanth
    'mission_info': 'Horizons: 90482 Orcus. Not one of the five dwarf planets the International Astronomical Union (IAU) recognizes. Mike Brown of Caltech, in his ranked list, counts it a dwarf planet with "near certainty". It has a large moon, Vanth, about 16% of its mass: the highest share of any known planet or dwarf planet and its moon.', 
    'mission_url': 'https://en.wikipedia.org/wiki/Orcus_(dwarf_planet)'},

    # NEW: Orcus-Vanth Barycenter - HIGHEST mass ratio binary system in the solar system!
    {
#    'name': 'Orcus-Vanth Barycenter', 'id': '2090482', 'var_name': 'orcus_barycenter_var', 
    'name': 'Orcus-Vanth Barycenter', 'id': '20090482', 'var_name': 'orcus_barycenter_var',
     'color_key': 'Orcus', 'symbol': 'square-open', 'object_type': 'barycenter',
     'mission_info': 'Center of mass for Orcus-Vanth binary system. Binary period: 9.54 days. Highest mass ratio (16%)!'},

    # Quaoar (50000 Quaoar)
    # NOTE: Quaoar-Weywot Barycenter removed - mass ratio ~0.004 means barycenter is
    # only ~7 km from Quaoar's center (inside the 1,090 km body). Not visually meaningful.
    # Use Quaoar-centered mode instead (Weywot orbiting Quaoar).

    {'name': 'Quaoar', 'key': 'quaoar', 'id': '920050000', 'horizons_name': '50000 Quaoar', 'var_name': 'quaoar_var', 'color_key': 'Quaoar', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': 'majorbody',
    'helio_id': '2002 LM60',  # For Sun-centered plots (smallbody solution)
    'helio_id_type': 'smallbody',
    'center_id': '920050000',  # Quaoar body center (for centered views)
    'mission_info': 'Horizons: 50000 Quaoar. Not one of the five dwarf planets the International Astronomical Union (IAU) recognizes. Mike Brown of Caltech, in his ranked list, counts it a dwarf planet with "near certainty". A Kuiper Belt object with a ring system, announced in 2023.', 
    'mission_url': 'https://en.wikipedia.org/wiki/50000_Quaoar'},

    {'name': 'Sedna', 'key': 'sedna', 'id': '2003 VB12', 'horizons_name': '90377 Sedna', 'var_name': 'sedna_var', 'color_key': 'Sedna', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': 'smallbody', 
    'mission_info': 'Horizons: 2003 VB12. Not one of the five dwarf planets the International Astronomical Union (IAU) recognizes. Mike Brown of Caltech, in his ranked list, counts it a dwarf planet with "near certainty". A distant trans-Neptunian object with an extremely long orbit.', 
    'mission_url': 'https://en.wikipedia.org/wiki/Sedna_(dwarf_planet)'},

    # Leleakuhonua's words were Sedna's sentence, copied, calling it a dwarf
    # planet; no source supported it (L-578, R7, Dec 12, 2026). Mike
    # Brown's list (above) ranks it only "possibly", so its words say
    # nothing of dwarf planets. A sentence stays, since the website's
    # objects mirror will not take a description away.
    # Source: JPL Small-Body Database,
    # https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2015%20TG387 (read
    # 2026-12-12; solution of 2026-10-19): "541132 Leleakuhonua (2015
    # TG387)", orbit class "TransNeptunian Object" (TNO).
    {'name': 'Leleakuhonua', 'key': 'leleakuhonua', 'id': '2015 TG387', 'horizons_name': '541132 Leleakuhonua', 'var_name': 'leleakuhonua_var', 'color_key': 'Leleakuhonua', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': 'smallbody', 
    'mission_info': 'Horizons: 2015 TG387. A trans-Neptunian object, a body orbiting beyond Neptune.', 
    'mission_url': 'https://en.wikipedia.org/wiki/541132_Lele%C4%81k%C5%ABhonua'},

    {'name': '2017 OF201', 'key': 'tno_2017_of201', 'id': '2017 OF201', 'horizons_name': '(2017 OF201)', 'var_name': 'of201_var', 'color_key': '2017 OF201', 'symbol': 'circle', 'object_type': 'orbital', 
    'id_type': 'smallbody', 
    'mission_info': 'Horizons: 2017 OF201. An extreme trans-Neptunian object with an extremely long orbit.', 
    'mission_url': 'https://en.wikipedia.org/wiki/2017_OF201'},

    # 2026 ED138, added 2026-10-28 (L-501), by documentation/
    # COORD_2026_ED138_words_20261028.md and Tony's ruling of that day
    # ("B, words only"): the words carry no orbit figure, because the
    # hover's own lines print its period, distance and orbit from JPL's
    # record. JPL's Lookup, read 2026-10-28: "(2026 ED138)", asteroid
    # (integrated barycenter), primary SPKID 54667839; the mb index finds
    # nothing. SBDB, read 2026-10-28: orbit class TNO, solution of
    # 2026-10-27, 74 observations 2016-02-25 to 2026-07-11.
    # Source: NSF-DOE Vera C. Rubin Observatory news release, 2026-10-27,
    # "NSF-DOE Vera C. Rubin Observatory Reveals Its First Dwarf Planet
    # Candidate in Our Solar System",
    # https://rubinobservatory.org/news/rubin-first-dwarf-planet-candidate
    # (read 2026-10-28): the first three sentences, the class and the
    # tilt's cause, and the size sentence.
    # Source: Minor Planet Center, MPEC 2026-U85, issued 2026 October 27,
    # https://www.minorplanetcenter.net/mpec/K26/K26U85.html (read
    # 2026-10-28): the announcement date.
    # Source: JPL Small-Body Database, solution of 2026-10-27 (read
    # 2026-10-28): its perihelion passage (tp) in 1925, so it is past
    # perihelion and moving outward. The Pluto sentence compares this
    # record with Pluto's cached orbit and PLUTO_RADIUS_KM (L-501).
    # Its words open with "A candidate dwarf planet" (L-578, R7, Dec 12,
    # 2026): the Rubin release's own title, above, calls it the
    # Observatory's "First Dwarf Planet Candidate".
    # Left out by Tony's ruling: the perihelion year and the 600 to 1,500
    # km size range, which the Typed numbers check does not allow in the
    # Solar System room's words (it reads only the Sun and Earth rooms).
    {'name': '2026 ED138', 'key': 'tno_2026_ed138', 'id': '2026 ED138', 'horizons_name': '(2026 ED138)', 'var_name': 'ed138_var', 'color_key': '2026 ED138', 'symbol': 'circle', 'object_type': 'orbital',
    'id_type': 'smallbody',
    'mission_info': ('Horizons: 2026 ED138. A candidate dwarf planet: the first found in data '
        'from the Vera C. Rubin Observatory. 2026 ED138 is a trans-Neptunian '
        'object, a body orbiting beyond Neptune. Announced October 27, 2026. '
        'Matthew Holman of the Center for Astrophysics found it on October 13, '
        "2026, with search code he wrote with Kevin Napier, in Rubin's "
        'observations of March 4 to July 11, 2026; older images from the Dark '
        'Energy Camera then showed it as far back as 2016. '
        "Its orbit is tilted steeply to the plane of Earth's orbit; the Rubin "
        "Observatory calls it a hot classical TNO, 'hot' for the tilt, which "
        "Neptune's pull is thought to have given it. "
        'It has passed its perihelion, its closest point to the Sun, and is now '
        'moving outward. '
        'Its size is not known: the Rubin Observatory estimates it from its '
        'brightness and a guessed reflectivity, and finds it large enough that '
        'an icy body would be expected to be round, which is what makes it a '
        'dwarf-planet candidate; infrared observations are needed to settle it. '
        "Its whole orbit lies inside Pluto's range of distances from the Sun; "
        "its year is longer than Pluto's, its orbit is tilted more steeply, and "
        'it is smaller than Pluto, whatever its size turns out to be.'),
    'mission_url': 'https://en.wikipedia.org/wiki/2026_ED138'},

    # Lagrange Points
    # L-297 (the Lagrange points), keyed 2026-11-18. JPL's names, read
    # that day from the Lookup by id (group=mb), and its data sheets
    # from the main service: EM-L1 3011, EM-L2 3012, EM-L4 3014, EM-L5
    # 3015 (revised Jul 11, 2019); SEMB-L1 31, SEMB-L2 32, SEMB-L4 34,
    # SEMB-L5 35 (revised Mar 23, 2026); they are horizons_name. JPL has
    # no L3 record: asked by number, 3013 is the asteroid 3013
    # Dobrovoleva and 33 the asteroid 33 Polyhymnia, which the orrery's
    # EM-L3 and L3 drew until this day; both entries were taken out.
    # The names shown are Tony's ruling of 2026-11-18, "Earth-Sun"
    # being NASA's word on the page quoted ("The L1 point of the
    # Earth-Sun system"). The span is JPL's, from each data sheet; it
    # bounds the fetch and the animation (path_drawing.entry_span). The
    # words are Tony's "Approved" of 2026-11-18, with his three changes
    # (documentation/WORDS_L297_lagrange_points_20261118.md). Colours:
    # the colour table (orrery_colors.py, color_map) holds a line for
    # each point under the name shown (L-432, 2026-11-19).
    # Earth-Moon Lagrange Points
    # Source: NASA, "What is a Lagrange Point?", https://science.nasa.gov/resource/what-is-a-lagrange-point/ (read
    # 2026-11-18); span: JPL's data sheet for 3011, revised Jul 11, 2019, read
    # 2026-11-18 ("Time-span available: 1900-Jan-01 to 2151-Jan-01").
    {'name': 'Earth-Moon L1', 'key': 'em_l1', 'id': '3011', 'horizons_name': 'EM-L1', 'var_name': 'eml1_var', 'color_key': 'Earth-Moon L1', 'symbol': 'square-open', 'object_type': 'lagrange_point',
    'id_type': 'id', 'start_date': datetime(1900, 1, 1), 'end_date': datetime(2151, 1, 1),
    'mission_info': 'Horizons: 3011. JPL names it EM-L1, the Earth-Moon Lagrange-1 point. NASA: "Lagrange points are positions in space where objects sent there tend to stay put." "The unstable Lagrange points - labeled L1, L2 and L3 - lie along the line connecting the two large masses."',
    'mission_url': 'https://science.nasa.gov/resource/what-is-a-lagrange-point/'},

    # Source: NASA, "What is a Lagrange Point?", https://science.nasa.gov/resource/what-is-a-lagrange-point/ (read
    # 2026-11-18); span: JPL's data sheet for 3012, revised Jul 11, 2019, read
    # 2026-11-18 ("Time-span available: 1900-Jan-01 to 2151-Jan-01").
    {'name': 'Earth-Moon L2', 'key': 'em_l2', 'id': '3012', 'horizons_name': 'EM-L2', 'var_name': 'eml2_var', 'color_key': 'Earth-Moon L2', 'symbol': 'square-open', 'object_type': 'lagrange_point',
    'id_type': 'id', 'start_date': datetime(1900, 1, 1), 'end_date': datetime(2151, 1, 1),
    'mission_info': 'Horizons: 3012. JPL names it EM-L2, the Earth-Moon Lagrange-2 point. NASA: "Lagrange points are positions in space where objects sent there tend to stay put." "The unstable Lagrange points - labeled L1, L2 and L3 - lie along the line connecting the two large masses."',
    'mission_url': 'https://science.nasa.gov/resource/what-is-a-lagrange-point/'},

    # Source: NASA, "What is a Lagrange Point?", https://science.nasa.gov/resource/what-is-a-lagrange-point/ (read
    # 2026-11-18); span: JPL's data sheet for 3014, revised Jul 11, 2019, read
    # 2026-11-18 ("Time-span available: 1900-Jan-01 to 2151-Jan-01").
    {'name': 'Earth-Moon L4', 'key': 'em_l4', 'id': '3014', 'horizons_name': 'EM-L4', 'var_name': 'eml4_var', 'color_key': 'Earth-Moon L4', 'symbol': 'square-open', 'object_type': 'lagrange_point',
    'id_type': 'id', 'start_date': datetime(1900, 1, 1), 'end_date': datetime(2151, 1, 1),
    'mission_info': 'Horizons: 3014. JPL names it EM-L4, the Earth-Moon Lagrange-4 point. NASA: "Lagrange points are positions in space where objects sent there tend to stay put." "The stable Lagrange points - labeled L4 and L5 - form the apex of two equilateral triangles that have the large masses at their vertices." "In 1956 the Polish astronomer Kordylewski discovered large concentrations of dust at the Trojan points of the Earth-Moon system."',
    'mission_url': 'https://science.nasa.gov/resource/what-is-a-lagrange-point/'},

    # Source: NASA, "What is a Lagrange Point?", https://science.nasa.gov/resource/what-is-a-lagrange-point/ (read
    # 2026-11-18); span: JPL's data sheet for 3015, revised Jul 11, 2019, read
    # 2026-11-18 ("Time-span available: 1900-Jan-01 to 2151-Jan-01").
    {'name': 'Earth-Moon L5', 'key': 'em_l5', 'id': '3015', 'horizons_name': 'EM-L5', 'var_name': 'eml5_var', 'color_key': 'Earth-Moon L5', 'symbol': 'square-open', 'object_type': 'lagrange_point',
    'id_type': 'id', 'start_date': datetime(1900, 1, 1), 'end_date': datetime(2151, 1, 1),
    'mission_info': 'Horizons: 3015. JPL names it EM-L5, the Earth-Moon Lagrange-5 point. NASA: "Lagrange points are positions in space where objects sent there tend to stay put." "The stable Lagrange points - labeled L4 and L5 - form the apex of two equilateral triangles that have the large masses at their vertices." "In 1956 the Polish astronomer Kordylewski discovered large concentrations of dust at the Trojan points of the Earth-Moon system."',
    'mission_url': 'https://science.nasa.gov/resource/what-is-a-lagrange-point/'},

    # Earth-Sun Lagrange Points (JPL's Sun & Earth-Moon Barycenter points)
    # Source: NASA, "What is a Lagrange Point?", https://science.nasa.gov/resource/what-is-a-lagrange-point/ (read
    # 2026-11-18); span: JPL's data sheet for 31, revised Mar 23, 2026, read
    # 2026-11-18 ("Time-span available: 1900-Jan-02 to 2150-Dec-31").
    {'name': 'Earth-Sun L1', 'key': 'semb_l1', 'id': '31', 'horizons_name': 'SEMB-L1', 'var_name': 'l1_var', 'color_key': 'Earth-Sun L1', 'symbol': 'square-open', 'object_type': 'lagrange_point',
    'id_type': 'id', 'start_date': datetime(1900, 1, 2), 'end_date': datetime(2150, 12, 31),
    'mission_info': 'Horizons: 31. JPL names it SEMB-L1, the Sun & Earth-Moon Barycenter Lagrange-1 point. The Earth-Moon barycenter is the center of mass of Earth and the Moon. NASA: "Lagrange points are positions in space where objects sent there tend to stay put." "The unstable Lagrange points - labeled L1, L2 and L3 - lie along the line connecting the two large masses."',
    'mission_url': 'https://science.nasa.gov/resource/what-is-a-lagrange-point/'},

    # Source: NASA, "What is a Lagrange Point?", https://science.nasa.gov/resource/what-is-a-lagrange-point/ (read
    # 2026-11-18); span: JPL's data sheet for 32, revised Mar 23, 2026, read
    # 2026-11-18 ("Time-span available: 1900-Jan-02 to 2150-Dec-31").
    {'name': 'Earth-Sun L2', 'key': 'semb_l2', 'id': '32', 'horizons_name': 'SEMB-L2', 'var_name': 'l2_var', 'color_key': 'Earth-Sun L2', 'symbol': 'square-open', 'object_type': 'lagrange_point',
    'id_type': 'id', 'start_date': datetime(1900, 1, 2), 'end_date': datetime(2150, 12, 31),
    'mission_info': 'Horizons: 32. JPL names it SEMB-L2, the Sun & Earth-Moon Barycenter Lagrange-2 point. The Earth-Moon barycenter is the center of mass of Earth and the Moon. NASA: "Lagrange points are positions in space where objects sent there tend to stay put." "The unstable Lagrange points - labeled L1, L2 and L3 - lie along the line connecting the two large masses." "L2 is ideal for astronomy because a spacecraft is close enough to readily communicate with Earth, can keep Sun, Earth and Moon behind the spacecraft for solar power and (with appropriate shielding) provides a clear view of deep space for our telescopes."',
    'mission_url': 'https://science.nasa.gov/resource/what-is-a-lagrange-point/'},

    # Source: NASA, "What is a Lagrange Point?", https://science.nasa.gov/resource/what-is-a-lagrange-point/ (read
    # 2026-11-18); span: JPL's data sheet for 34, revised Mar 23, 2026, read
    # 2026-11-18 ("Time-span available: 1900-Jan-02 to 2150-Dec-31").
    {'name': 'Earth-Sun L4', 'key': 'semb_l4', 'id': '34', 'horizons_name': 'SEMB-L4', 'var_name': 'l4_var', 'color_key': 'Earth-Sun L4', 'symbol': 'square-open', 'object_type': 'lagrange_point',
    'id_type': 'id', 'start_date': datetime(1900, 1, 2), 'end_date': datetime(2150, 12, 31),
    'mission_info': 'Horizons: 34. JPL names it SEMB-L4, the Sun & Earth-Moon Barycenter Lagrange-4 point. The Earth-Moon barycenter is the center of mass of Earth and the Moon. NASA: "Lagrange points are positions in space where objects sent there tend to stay put." "The stable Lagrange points - labeled L4 and L5 - form the apex of two equilateral triangles that have the large masses at their vertices. L4 leads the orbit of earth and L5 follows." "In 2010 NASA\'s WISE telescope finally confirmed the first Trojan asteroid (2010 TK7) around Earth\'s leading Lagrange point."',
    'mission_url': 'https://science.nasa.gov/resource/what-is-a-lagrange-point/'},

    # Source: NASA, "What is a Lagrange Point?", https://science.nasa.gov/resource/what-is-a-lagrange-point/ (read
    # 2026-11-18); span: JPL's data sheet for 35, revised Mar 23, 2026, read
    # 2026-11-18 ("Time-span available: 1900-Jan-02 to 2150-Dec-31").
    {'name': 'Earth-Sun L5', 'key': 'semb_l5', 'id': '35', 'horizons_name': 'SEMB-L5', 'var_name': 'l5_var', 'color_key': 'Earth-Sun L5', 'symbol': 'square-open', 'object_type': 'lagrange_point',
    'id_type': 'id', 'start_date': datetime(1900, 1, 2), 'end_date': datetime(2150, 12, 31),
    'mission_info': 'Horizons: 35. JPL names it SEMB-L5, the Sun & Earth-Moon Barycenter Lagrange-5 point. The Earth-Moon barycenter is the center of mass of Earth and the Moon. NASA: "Lagrange points are positions in space where objects sent there tend to stay put." "The stable Lagrange points - labeled L4 and L5 - form the apex of two equilateral triangles that have the large masses at their vertices. L4 leads the orbit of earth and L5 follows."',
    'mission_url': 'https://science.nasa.gov/resource/what-is-a-lagrange-point/'},

    # Near-Earth Asteroids

    {'name': '2025 PN7', 'key': 'asteroid_2025_pn7', 'id': '2025 PN7', 'horizons_name': '(2025 PN7)', 'var_name': 'pn7_var', 'color_key': '2025 PN7', 'symbol': 'circle-open', 'object_type': 'orbital',
    'id_type': 'smallbody', 
    # 'start_date': datetime(2024, 8, 2), 'end_date': datetime(2032, 12, 31),   # full date range
    'mission_info': '2025 PN7 is a small near-Earth asteroid and the most recently discovered quasi-satellite of Earth.',
    'mission_url': 'https://en.wikipedia.org/wiki/2025_PN7'},

    {'name': '2024 PT5', 'key': 'asteroid_2024_pt5', 'id': '2024 PT5', 'horizons_name': '(2024 PT5)', 'var_name': 'pt5_var', 'color_key': '2024 PT5', 'symbol': 'circle-open', 'object_type': 'orbital',
    'id_type': 'smallbody', 'start_date': datetime(2024, 8, 2), 'end_date': datetime(2032, 12, 31), 
    'mission_info': 'Horizons: 2024 PT5. Passed closest to Earth on August 8, 2024.',
    'mission_url': 'https://science.nasa.gov/blogs/planetary-defense/2024/10/02/nasa-to-track-asteroid-2024-pt5-on-next-close-pass-january-2025/'},

    {'name': '2025 PY1', 'key': 'asteroid_2025_py1', 'id': '2025 PY1', 'horizons_name': '(2025 PY1)', 'var_name': 'py1_var', 'color_key': '2025 PY1', 'symbol': 'circle-open', 'object_type': 'orbital',
    'id_type': 'smallbody', 
#    'start_date': datetime(2024, 8, 2), 'end_date': datetime(2032, 12, 31), 
    'mission_info': 'Horizons: 2025 PY1. Near-Earth asteroid.',
    'mission_url': 'https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=2025%20PY1'},    

    {'name': '2023 JF', 'key': 'asteroid_2023_jf', 'id': '2023 JF', 'horizons_name': '(2023 JF)', 'var_name': 'asteroid2023jf_var', 'color_key': '2023 JF', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody', 'start_date': datetime(1962, 1, 20), 'end_date': datetime(2025, 10, 4),
    # EOP coverage    : DATA-BASED 1962-JAN-20 TO 2025-JUL-09. PREDICTS-> 2025-OCT-04
    'mission_info': 'Horizons: 2023 JF. Asteroid 2023 JF flew past Earth on May 9, 2023.', 
    'mission_url': 'https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=2023%20JF'},

    {'name': '2024 DW', 'key': 'asteroid_2024_dw', 'id': '2024 DW', 'horizons_name': '(2024 DW)', 'var_name': 'asteroid_dw_var', 'color_key': '2024 DW', 'symbol': 'circle-open', 'object_type': 'orbital',
    'id_type': 'smallbody', 'start_date': datetime(2024, 2, 19), 'end_date': datetime(2032, 12, 31), 
    'mission_info': 'Horizons: 2024 DW. Passed closest to Earth on February 22, 2024.',
    'mission_url': 'https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=2024%20DW'},

    {'name': '2024 YR4', 'key': 'asteroid_2024_yr4', 'id': '2024 YR4', 'horizons_name': '(2024 YR4)', 'var_name': 'yr4_var', 'color_key': '2024 YR4', 'symbol': 'circle-open', 'object_type': 'orbital',
    'id_type': 'smallbody', 'start_date': datetime(2024, 12, 24), 'end_date': datetime(2032, 12, 31), 
    'mission_info': 'Passed close to Earth on December 25, 2024, two days before it was discovered.',
    'mission_url': 'https://science.nasa.gov/solar-system/asteroids/2024-yr4/'},

    {'name': 'Kamo oalewa', 'key': 'kamo_oalewa', 'id': '2016 HO3', 'horizons_name': '469219 Kamo`oalewa', 'var_name': 'kamooalewa_var', 'color_key': 'Kamo oalewa', 'symbol': 'circle-open', 'object_type': 'orbital',
    'id_type': 'smallbody', 'start_date': datetime(1962, 1, 21), 'end_date': datetime(2032, 12, 31), 
    # EOP coverage    : DATA-BASED 1962-JAN-20 TO 2025-JUL-04. PREDICTS-> 2025-SEP-29
    'mission_info': 'Horizons: 2016 HO3. Kamo\'oalewa is a very small, elongated asteroid belonging to the Apollo group of near-Earth objects.', 
    'mission_url': 'https://www.jpl.nasa.gov/news/small-asteroid-is-earths-constant-companion/'},

    # Main Belt Asteroids

    {'name': '16 Psyche', 'key': 'psyche', 'id': 'A852 FA', 'horizons_name': '16 Psyche', 'var_name': 'psyche16_var', 'color_key': '16 Psyche', 'symbol': 'circle-open', 'object_type': 'orbital',
    'id_type': 'smallbody', 
    'center_id': '20000016',  # Numeric ID for use as Horizons center
    'center_refused': PSYCHE_CENTER,
    'mission_info': "Horizons: A852 FA. A metal-rich asteroid in the main asteroid belt. NASA's Psyche spacecraft begins its main mission there in August 2029.", 
    'mission_url': 'https://science.nasa.gov/solar-system/asteroids/16-psyche/'},

    {'name': 'Apophis', 'key': 'apophis', 'id': '2004 MN4', 'horizons_name': '99942 Apophis', 'var_name': 'apophis_var', 'color_key': 'Apophis', 'symbol': 'circle-open', 'object_type': 'orbital',
    'id_type': 'smallbody', 
    'center_id': '2099942',  # Numeric ID for use as Horizons center
    'center_dates': (datetime(2029, 1, 2), datetime(2030, 12, 31)),
    'mission_info': 'Horizons: 2004 MN4. A near-Earth asteroid that will make a close approach in 2029. Future OSIRIS-APEX target.', 
    'mission_url': 'https://cneos.jpl.nasa.gov/apophis/'},

    {'name': 'Bennu', 'key': 'bennu', 'id': '1999 RQ36', 'horizons_name': '101955 Bennu', 'var_name': 'bennu_var', 'color_key': 'Bennu', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody', 
    'center_id': '2101955',  # Numeric ID for use as Horizons center
    'mission_info': 'Horizons: 1999 RQ36. Studied by NASA\'s OSIRIS-REx mission.', 
    'mission_url': 'https://science.nasa.gov/solar-system/asteroids/101955-bennu/'},

#    {'name': 'Bennu/OSIRIS', 'id': '2101955', 'var_name': 'bennu2_var', 'color_key': 'Bennu', 'symbol': 'circle-open', 'object_type': 'orbital', 
#    'id_type': 'smallbody', # Bennu as a center object
#    'mission_info': 'Studied by NASA\'s OSIRIS-REx mission.', 
#    'mission_url': 'https://science.nasa.gov/solar-system/asteroids/101955-bennu/'},

    {'name': 'Eros', 'key': 'eros', 'id': 'A898 PA', 'horizons_name': '433 Eros', 'var_name': 'eros_var', 'color_key': 'Eros', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody',
    'center_id': '2000433',  # Numeric ID for use as Horizons center 
    'center_dates': (datetime(1996, 1, 2), datetime(2009, 12, 31)),
    'mission_info': 'Horizons: A898 PA. First asteroid to be orbited and landed on by NASA\'s NEAR Shoemaker spacecraft in 2000-2001.', 
    'mission_url': 'https://science.nasa.gov/solar-system/asteroids/433-eros/'},

    {'name': 'Dinkinesh', 'key': 'dinkinesh', 'id': '1999 VD57', 'horizons_name': '152830 Dinkinesh', 'var_name': 'dinkinesh_var', 'color_key': 'Dinkinesh', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody',
    'center_id': '20152830',  # Numeric ID for use as Horizons center
    'mission_info': 'Horizons: 1999 VD57. Dinkinesh was visited by the mission Lucy.', 
    'mission_url': 'https://science.nasa.gov/solar-system/asteroids/dinkinesh/'},

    {'name': 'Itokawa', 'key': 'itokawa', 'id': '1998 SF36', 'horizons_name': '25143 Itokawa', 'var_name': 'itokawa_var', 'color_key': 'Itokawa', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody',
    'center_id': '2025143',  # Numeric ID for use as Horizons center 
    'center_refused': NO_SUCH_CENTER,
    'mission_info': 'Horizons: 1998 SF36. First asteroid from which samples were returned to Earth by JAXA\'s Hayabusa mission in 2010.', 
    'mission_url': 'https://science.nasa.gov/solar-system/asteroids/25143-itokawa/'},

    {'name': 'Lutetia', 'key': 'lutetia', 'id': 'A852 VA', 'horizons_name': '21 Lutetia', 'var_name': 'lutetia_var', 'color_key': 'Lutetia', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody', 
    'mission_info': 'Horizons: A852 VA. Studied by European Space Agency\'s Rosetta mission.', 
    'mission_url': 'https://www.nasa.gov/image-article/asteroid-lutetia/'},

    {'name': 'Ryugu', 'key': 'ryugu', 'id': '1999 JU3', 'horizons_name': '162173 Ryugu', 'var_name': 'ryugu_var', 'color_key': 'Ryugu', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody',
    'center_id': '2162173',  # Numeric ID for use as Horizons center  
    'center_refused': NO_SUCH_CENTER,
    'mission_info': 'Horizons: 1999 JU3. Target of JAXA\'s Hayabusa2 mission which returned samples to Earth in 2020.', 
    'mission_url': 'https://en.wikipedia.org/wiki/162173_Ryugu'},

    {'name': 'Steins', 'key': 'steins', 'id': '1969 VC', 'horizons_name': '2867 Steins', 'var_name': 'steins_var', 'color_key': 'Steins', 'symbol': 'circle-open', 'object_type': 'orbital', 
     'id_type': 'smallbody',
     'center_id': '2002867',  # Numeric ID for use as Horizons center (2867 Steins; L-547)
     'center_dates': (datetime(2000, 1, 2), datetime(2019, 12, 31)),
     'mission_info': 'Horizons: 1969 VC. Visited by European Space Agency\'s Rosetta spacecraft.', 
     'mission_url': 'https://en.wikipedia.org/wiki/2867_%C5%A0teins'},

    {'name': 'Donaldjohanson', 'key': 'donaldjohanson', 'id': '1981 EQ5', 'horizons_name': '52246 Donaldjohanson', 'var_name': 'donaldjohanson_var', 'color_key': 'Donaldjohanson', 'symbol': 'circle-open', 'object_type': 'orbital', 
     'id_type': 'smallbody',
     'center_id': '20052246',  # Numeric ID for use as Horizons center (52246 Donaldjohanson)
     'mission_info': 'Lucy flew past it on April 20, 2025. It is about 8 km long and 3.5 km wide, a C-type (carbon-rich) asteroid, named for the paleoanthropologist who discovered the "Lucy" fossil.', 
     'mission_url': 'https://science.nasa.gov/solar-system/asteroids/donaldjohanson/'},

    {'name': 'Vesta', 'key': 'vesta', 'id': 'A807 FA', 'horizons_name': '4 Vesta', 'var_name': 'vesta_var', 'color_key': 'Vesta', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody',
    'center_id': '2000004',  # Numeric ID for use as Horizons center 
    'mission_info': 'Horizons: A807 FA. One of the largest objects in the asteroid belt, visited by NASA\'s Dawn mission.', 
    'mission_url': 'https://science.nasa.gov/solar-system/asteroids/4-vesta/'},

    # Five asteroids the missions visit, added 2027-01-01 (L-603, step 1), by
    # documentation/COORD_L603_five_asteroids_brief_20270101.md; the words are
    # Tony's, approved that day. Each name below is JPL's Lookup's, read
    # 2027-01-01: found once in the small-body index by its designation, and
    # not at all in the major-body index. Their orbits and periods are
    # fetched, none typed.
    # Reworded in clear text the same night, no fact new and none dropped
    # (Tony, 21:13, "Yes approved."). 'words_first' puts the words at the top
    # of the hover, one sentence to a bullet (Tony, 21:18); here they stay one
    # paragraph, which the export carries and the website prints.

    # Didymos: SPKID 20065803, asteroid (integrated barycenter), so its record
    # follows the pair's center of mass. Small-Body Database class: Apollo.
    # Source: NASA Science, "Didymos & Dimorphos",
    # https://science.nasa.gov/solar-system/asteroids/didymos (read
    # 2027-01-01): a binary asteroid, its moon Dimorphos, and DART's impact on
    # Dimorphos on September 26, 2022.
    # Source: ESA, "Hera's first close-up view of Didymos asteroids", 5
    # November 2026,
    # https://www.esa.int/articles/about-us/directorates/operations/space-safety/hera/hera-s-first-close-up-view-of-didymos-asteroids
    # (read 2027-01-01): Dimorphos is the first Solar System object whose
    # orbit was measurably changed by human action.
    # Source: ESA, "Hera spacecraft in 'rectangular orbit' around target
    # asteroids", 11 November 2026,
    # https://www.esa.int/articles/about-us/directorates/operations/space-safety/hera/hera-spacecraft-in-rectangular-orbit-around-target-asteroids
    # (read 2027-01-01): Hera "has arrived at its target asteroids". The
    # article of November 5 says only that it is about to begin.
    # No size: NASA prints 805 m and ESA 730 m.
    {'name': 'Didymos', 'key': 'didymos', 'id': '1996 GT', 'horizons_name': '65803 Didymos', 'var_name': 'didymos_var', 'color_key': 'Didymos', 'symbol': 'circle-open', 'object_type': 'orbital',
    'id_type': 'smallbody',
    'words_first': True,
    'center_id': '920065803',  # JPL's "Didymos (primary body)"; the id above is the pair's (L-547)
    'center_dates': (datetime(2000, 1, 2, 0, 14, 14), datetime(2027, 6, 30, 0, 2, 18)),
    'mission_info': ('Horizons: 1996 GT. Didymos has a small moon, Dimorphos. '
        'Astronomers call such a pair a binary asteroid. '
        "On September 26, 2022, NASA's DART spacecraft struck Dimorphos and "
        'changed its orbit. '
        'It was the first time people had measurably changed the orbit of '
        'anything in the solar system. '
        "ESA's Hera spacecraft reached the pair in November 2026."),
    'mission_url': 'https://science.nasa.gov/solar-system/asteroids/didymos/'},

    # Torifune: SPKID 20098943. Small-Body Database class: Apollo.
    # Source: JAXA, Hayabusa2 Extended Mission Team, the topic page on the
    # successful flyby of asteroid Torifune (in Japanese), 2026.8.7,
    # https://www.hayabusa2.jaxa.jp/topics/20260705_flyby/ (read 2027-01-01):
    # the flyby of July 5, 2026; its shape, like two bodies stuck together,
    # which the page calls a contact binary.
    # Source: MIT Lincoln Laboratory, '"Torifune" is the new name for asteroid
    # 2001 CC21', October 1, 2024,
    # https://www.ll.mit.edu/news/torifune-new-name-asteroid-2001-cc21 (read
    # 2027-01-01): Ame-no-torifune, a god in Japanese mythology and also the
    # name of the god's ship.
    # The shape sentence's sense is Tony's, approved 2027-01-01, evening. It took the
    # place of one saying gravity holds the two together, which no page of
    # JAXA's or its team's read that day says.
    # No size: about 400, 450 and 465 m are in print, and JAXA's page gives a
    # mean of about 540 m and says it may be revised.
    {'name': 'Torifune', 'key': 'torifune', 'id': '2001 CC21', 'horizons_name': '98943 Torifune', 'var_name': 'torifune_var', 'color_key': 'Torifune', 'symbol': 'circle-open', 'object_type': 'orbital',
    'id_type': 'smallbody',
    'words_first': True,
    'mission_info': ('Horizons: 2001 CC21. Torifune is shaped like two bodies stuck together. '
        'Astronomers call that a contact binary. '
        "Japan's Hayabusa2 spacecraft flew past it on July 5, 2026. "
        'In Japanese mythology, Ame-no-torifune is the name of a god and also '
        'of his ship. '
        'The asteroid is named for them.'),
    'mission_url': 'https://en.wikipedia.org/wiki/98943_Torifune'},

    # 1998 KY26: SPKID 50012415. Small-Body Database class: Apollo.
    # Source: T. Santana-Ros et al., "Hayabusa2 extended mission target
    # asteroid 1998 KY26 is smaller and rotating faster than previously
    # known", Nature Communications (2025), abstract,
    # https://doi.org/10.1038/s41467-025-63697-4, open copy
    # https://www.eso.org/public/archives/releases/sciencepapers/eso2515/eso2515a.pdf
    # (read 2027-01-01): a diameter of (11 +/- 2) m and a spin period of
    # (5.3516 +/- 0.0001) minutes. It replaces the 30 m and 10.7 minutes of
    # 1999, which NASA's picture of the day of 2002 still gives.
    # Source: JAXA, Hayabusa2 Extended Mission Team, the topic page on the ion
    # engines' orbit control for 2015 BM510 (in Japanese), 2026.12.29,
    # https://www.hayabusa2.jaxa.jp/topics/20261215_IES/ (read 2027-01-01):
    # the last healthy ion engine stopped in August 2026, the plan to meet
    # 1998 KY26 in 2031 was given up, and the craft flies past 2015 BM510 in
    # April 2028. The sentence's sense is Tony's, approved 2027-01-01, evening.
    {'name': '1998 KY26', 'key': 'asteroid_1998_ky26', 'id': '1998 KY26', 'horizons_name': '(1998 KY26)', 'var_name': 'ky26_var', 'color_key': '1998 KY26', 'symbol': 'circle-open', 'object_type': 'orbital',
    'id_type': 'smallbody',
    'words_first': True,
    'mission_info': ('Horizons: 1998 KY26. This asteroid is tiny, only about 11 meters across. '
        'It spins once in about five minutes. '
        "Japan's space agency, JAXA, planned for its Hayabusa2 spacecraft to "
        'arrive in 2031, but gave up the visit in 2026 after engine trouble.'),
    'mission_url': 'https://en.wikipedia.org/wiki/1998_KY26'},

    # Gaspra: SPKID 20000951. Small-Body Database class: Main-belt Asteroid.
    # Source: NASA Science, "Galileo Science",
    # https://science.nasa.gov/mission/galileo/galileo-science/ (read
    # 2027-01-01): the first spacecraft to fly past an asteroid, Gaspra, on
    # October 29, 1991.
    # Source: ESO press release eso9110, "A Ground-based Image of Minor Planet
    # (951) Gaspra", 29 October 1991, https://www.eso.org/public/news/eso9110/
    # (read 2027-01-01): Galileo passes it on its way to Jupiter; and the
    # dedication by its discoverer, G. N. Neujmin, to the resort on the
    # southern coast of Crimea.
    {'name': 'Gaspra', 'key': 'gaspra', 'id': 'A916 OJ', 'horizons_name': '951 Gaspra', 'var_name': 'gaspra_var', 'color_key': 'Gaspra', 'symbol': 'circle-open', 'object_type': 'orbital',
    'id_type': 'smallbody',
    'words_first': True,
    'mission_info': ('Horizons: A916 OJ. Gaspra was the first asteroid any spacecraft flew past. '
        "NASA's Galileo did it on October 29, 1991, on its way to Jupiter. "
        "The asteroid's discoverer named it for a resort on the coast of Crimea."),
    'mission_url': 'https://en.wikipedia.org/wiki/951_Gaspra'},

    # Ida: SPKID 20000243. Small-Body Database class: Main-belt Asteroid. JPL
    # has no record of Dactyl.
    # Source: NASA Science, "243 Ida",
    # https://science.nasa.gov/solar-system/asteroids/243-ida/ (read
    # 2027-01-01): Galileo's flyby of August 28, 1993, and the first asteroid
    # found to have a moon, seen in the images it sent back.
    # Source: NASA Science, "Galileo Science",
    # https://science.nasa.gov/mission/galileo/galileo-science/ (read
    # 2027-01-01): the first to discover a moon of an asteroid, Dactyl.
    {'name': 'Ida', 'key': 'ida', 'id': 'A884 SB', 'horizons_name': '243 Ida', 'var_name': 'ida_var', 'color_key': 'Ida', 'symbol': 'circle-open', 'object_type': 'orbital',
    'id_type': 'smallbody',
    'words_first': True,
    'mission_info': ('Horizons: A884 SB. Ida was the first asteroid found to have a moon. '
        "NASA's Galileo spacecraft flew past on August 28, 1993, and its "
        'pictures showed the moon, now called Dactyl.'),
    'mission_url': 'https://science.nasa.gov/solar-system/asteroids/243-ida/'},

    # Kuiper Belt Objects or Trans-Neptunian Objects (TNOs)

    {'name': 'Arrokoth', 'key': 'arrokoth', 'id': '2014 MU69', 'horizons_name': '486958 Arrokoth', 'var_name': 'arrokoth_var', 'color_key': 'Arrokoth', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody',
    'center_id': '2486958', 
    'mission_info': 'Horizons: 2014 MU69. Arrokoth flyby from New Horizons on January 1, 2019.', 
    'mission_url': 'https://en.wikipedia.org/wiki/486958_Arrokoth'},

    {'name': 'Ixion', 'key': 'ixion', 'id': '2001 KX76', 'horizons_name': '28978 Ixion', 'var_name': 'ixion_var', 'color_key': 'Ixion', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody', 
    'mission_info': 'Horizons: 2001 KX76. A large Kuiper Belt object without a known moon.', 
    'mission_url': 'https://en.wikipedia.org/wiki/28978_Ixion'},

    {'name': 'GV9', 'key': 'goibniu', 'id': '2004 GV9', 'horizons_name': '90568 Goibniu', 'var_name': 'gv9_var', 'color_key': 'GV9', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody', 
    'mission_info': 'Horizons: 2004 GV9. A binary Kuiper Belt Object providing precise mass measurements through its moon.', 
    'mission_url': 'https://en.wikipedia.org/wiki/90568_Goibniu'},

    {'name': 'Varuna', 'key': 'varuna', 'id': '2000 WR106', 'horizons_name': '20000 Varuna', 'var_name': 'varuna_var', 'color_key': 'Varuna', 'symbol': 'circle-open', 'object_type': 'orbital', 
    'id_type': 'smallbody', 
    'mission_info': 'Horizons: 2000 WR106. A significant Kuiper Belt Object with a rapid rotation period.', 
    'mission_url': 'https://en.wikipedia.org/wiki/20000_Varuna'},

    {'name': 'Ammonite', 'key': 'ammonite', 'id': '2023 KQ14', 'horizons_name': '(2023 KQ14)', 'var_name': 'ammonite_var', 'color_key': 'Ammonite', 'symbol': 'circle-open', 'object_type': 'orbital', 
    # 136199 primary (required for Sun centered plots)
    'id_type': 'smallbody', 
    'mission_info': 'Horizons: 2023 KQ14. Ammonite is classified as a sednoid, after Sedna.', 
    'mission_url': 'https://en.wikipedia.org/wiki/2023_KQ14'},     

    # Comets

    {'name': 'Tempel 2', 'key': 'tempel_2', 'id': '90000214', 'horizons_name': '10P/Tempel 2', 'var_name': 'comet_tempel2_var', 'color_key': 'Tempel 2', 'symbol': 'diamond',
    'object_type': 'orbital', 'id_type': 'smallbody',
    # Jupiter-family periodic comet, period 5.37 years. Nucleus ~16x9 km (well-studied).
    # Perihelion: Aug 2, 2026 at 1.42 AU. Discovered 1873 by Wilhelm Tempel.
    # Corrected 2026-10-22 (L-443): no Deep Space 1 flyby. Deep Space 1 flew
    # past 19P/Borrelly in 2001 (NASA's Borrelly page), not 10P.
    # ID: Record 90000214, epoch-year 2017, the newest of JPL's 22 records for
    # 10P, read 2026-10-22 (L-443). '10P' alone is ambiguous.
    'center_refused': NO_SUCH_CENTER,
    'mission_info': 'Horizons: 10P. A Jupiter-family comet, discovered in 1873 by Wilhelm Tempel.',
    'mission_url': 'https://en.wikipedia.org/wiki/10P/Tempel'},

    {'name': 'Schaumasse', 'key': 'schaumasse', 'id': '90000356', 'horizons_name': '24P/Schaumasse', 'var_name': 'comet_schaumasse_var', 'color_key': 'Schaumasse', 'symbol': 'diamond',
    'object_type': 'orbital', 'id_type': 'smallbody',
    # Jupiter-family periodic comet, period 8.252 years. Nucleus ~2.6 km.
    # Perihelion: Jan 8, 2026 at 1.18 AU. Discovered 1911 by Alexandre Schaumasse.
    # ID: Record 90000356, epoch-year 2024, the newest of JPL's 12 records for
    # 24P, read 2026-10-22 (L-443; 90000355, epoch-year 2015, until then).
    # '24P' alone is ambiguous.
    'center_refused': NO_SUCH_CENTER,
    'mission_info': 'Horizons: 24P. A Jupiter-family comet, discovered in 1911.',
    'mission_url': 'https://en.wikipedia.org/wiki/24P/Schaumasse'},

    {'name': 'Howell', 'key': 'howell', 'id': '90000901', 'horizons_name': '88P/Howell', 'var_name': 'comet_howell_var', 'color_key': 'Howell', 'symbol': 'diamond',
    'object_type': 'orbital', 'id_type': 'smallbody',
    # Jupiter-family periodic comet, period ~5.5 years.
    # Perihelion: Mar 18, 2026 at ~1.41 AU. Discovered 1981 by Ellen Howell.
    # ID: Record 90000901, epoch-year 2021, the newest of JPL's 9 records for
    # 88P, read 2026-10-22 (L-443; 90000897, epoch-year 1997, until then).
    # '88P' alone is ambiguous.
    'center_refused': NO_SUCH_CENTER,
    'mission_info': 'Horizons: 88P. A Jupiter-family comet, discovered in 1981 by Ellen Howell.',
    'mission_url': 'https://en.wikipedia.org/wiki/88P/Howell'},

    {'name': 'Churyumov', 'key': 'churyumov', 'id': '90000703', 'horizons_name': '67P/Churyumov-Gerasimenko', 'var_name': 'comet_Churyumov_Gerasimenko_var', 'color_key': 'Churyumov', # 67P/Churyumov-Gerasimenko
    'symbol': 'diamond', 'object_type': 'orbital', 'id_type': 'smallbody', 
    #'start_date': datetime(2008, 6, 2), 'end_date': datetime(2023, 4, 25), 
    # data arc: 2008-06-01 to 2023-04-26; Epoch: 2015-Oct-10; 67P; previously rec 90000704; record number needed to fetch Horizons data.
    # ID: Record 90000703, epoch-year 2015 (the Rosetta visit), the newest of
    # JPL's 9 records for 67P, read 2026-10-22 (L-443; 90000699, epoch-year
    # 1995, with no covariance, until then).
    'center_refused': NO_SUCH_CENTER,
    'mission_info': 'Horizons: 67P. 67P/Churyumov-Gerasimenko is the comet visited by the Rosetta spacecraft, August 2014 through September 2016.', 
    'mission_url': 'https://science.nasa.gov/solar-system/comets/67p-churyumov-gerasimenko/'},

    {'name': 'Hale-Bopp', 'key': 'hale_bopp', 'id': 'C/1995 O1', 'horizons_name': 'Hale-Bopp (C/1995 O1)', 'var_name': 'comet_hale_bopp_var', 'color_key': 'Hale-Bopp', 'symbol': 'diamond', 
    'object_type': 'orbital', 'id_type': 'smallbody', 'start_date': datetime(1993, 4, 28), 'end_date': datetime(2022, 7, 9),
    # data arc: 1993-04-27 to 2022-07-09 
    'mission_info': 'Horizons: C/1995 O1. Visible to the naked eye for a record 18 months.', 
    'mission_url': 'https://science.nasa.gov/solar-system/comets/c-1995-o1-hale-bopp/'},

    {'name': 'Halley', 'key': 'halley', 'id': '90000030', 'horizons_name': '1P/Halley', 'var_name': 'comet_halley_var', 'color_key': 'Halley', 'symbol': 'diamond',
    'object_type': 'orbital', 'id_type': 'smallbody', 
    #'start_date': datetime(1900, 1, 1), 'end_date': datetime(1994, 1, 11), 
    # data arc: 1835-08-21 to 1994-01-11; 1P/Halley requires the record number to fetch position data for the 1986 apparition.
    # Pinned record: the newest of 30 Horizons records for 1P (L-395; documentation/HORIZONS_ANSWERS_L395_20261007.md, G1 and G2).
    # The gallery's Horizons check reports a newer record for a person to decide; it never re-pins.
    # Words and link, Tony 2026-10-08: no numbers unless they come from the store; NASA's page (L-395).
    'center_refused': NO_SUCH_CENTER,
    'mission_info': 'Horizons: 1P/Halley. The most famous periodic comet. Its dust gives two meteor showers each year, the Eta Aquarids and the Orionids.', 
    'mission_url': 'https://science.nasa.gov/solar-system/comets/1p-halley/'},

    {'name': 'Encke', 'key': 'encke', 'id': '90000091', 'horizons_name': '2P/Encke', 'var_name': 'comet_encke_var', 'color_key': 'Encke', 'symbol': 'diamond',
    'object_type': 'orbital', 'id_type': 'smallbody',
    # Pinned record: 90000091, the 2023 apparition, the newest of 61 Horizons records for 2P; '2P' alone is
    # ambiguous (L-395; documentation/HORIZONS_ANSWERS_L395_20261007.md, G3 and G4). JPL re-solves the record
    # in place; the gallery's Horizons check reports a newer record for a person to decide; it never re-pins.
    # Added 2026-10-10 (L-395): the website served Encke before this list held it. Words and link, Tony 2026-10-08.
    'center_refused': NO_SUCH_CENTER,
    'mission_info': 'Horizons: 2P/Encke. A short-period comet whose dust trail is the source of the Taurid meteor showers.',
    'mission_url': 'https://science.nasa.gov/solar-system/comets/2p-encke/'},

    {'name': 'Hyakutake', 'key': 'hyakutake', 'id': 'C/1996 B2', 'horizons_name': 'Hyakutake (C/1996 B2)', 'var_name': 'comet_hyakutake_var', 'color_key': 'Hyakutake', 'symbol': 'diamond', 
    'object_type': 'orbital', 'id_type': 'smallbody', 
    #'start_date': datetime(1996, 1, 2), 'end_date': datetime(1996, 11, 1),
    # data arc: 1996-01-01 to 1996-11-02 
    'mission_info': 'Horizons: C/1996 B2. Passed very close to Earth in 1996.', 
    'mission_url': 'https://nssdc.gsfc.nasa.gov/planetary/hyakutake.html'},

    {'name': 'Lemmon', 'key': 'lemmon', 'id': 'C/2025 A6', 'horizons_name': 'Lemmon (C/2025 A6)', 'var_name': 'comet_lemmon_var', 'color_key': 'Lemmon', 'symbol': 'diamond', 
    'object_type': 'orbital', 'id_type': 'smallbody', 
    # 'start_date': datetime(2024, 11, 12), 'end_date': datetime(2029, 12, 31), # all dates are valid in Horizons
    #  data arc: 2024-11-12 to 2025-10-03
    # PREDICTS-> 2025-DEC-29    Rec #:90004893 (+COV) Soln.date: 2025-Oct-03_14:42:16    # obs: 758 (2024-2025)
    'mission_info': 'Horizons: C/2025 A6. In fall 2025 it brightened in the morning northern sky.', 
    'mission_url': 'https://apod.nasa.gov/apod/ap250930.html'},      

    {'name': 'Ikeya-Seki', 'key': 'ikeya_seki', 'id': 'C/1965 S1-A', 'horizons_name': 'Ikeya-Seki (C/1965 S1-A)', 'var_name': 'comet_ikeya_seki_var', 'color_key': 'Ikeya-Seki', 'symbol': 'diamond', 
    'object_type': 'orbital', 'id_type': 'smallbody', 
    #'start_date': datetime(1965, 9, 22), 'end_date': datetime(1966, 1, 14), 
    'mission_info': 'Horizons: C/1965 S1-A. One of the brightest comets seen in the last thousand years.', 
    'mission_url': 'https://en.wikipedia.org/wiki/Comet_Ikeya%E2%80%93Seki'},

    {'name': 'NEOWISE', 'key': 'neowise', 'id': 'C/2020 F3', 'horizons_name': 'NEOWISE (C/2020 F3)', 'var_name': 'comet_neowise_var', 'color_key': 'NEOWISE', 'symbol': 'diamond', # C/2020 F3
    'object_type': 'orbital', 'id_type': 'smallbody', 
    #'start_date': datetime(2020, 3, 28), 'end_date': datetime(2021, 6, 1), 
    'mission_info': 'Horizons: C/2020 F3. The brightest comet seen from the Northern Hemisphere since Hale-Bopp in 1997.', 
    'mission_url': 'https://www.nasa.gov/centers-and-facilities/jpl/comet-neowise-sizzles-as-it-slides-by-the-sun-providing-a-treat-for-observers/'},

    {'name': 'Wierzchos', 'key': 'wierzchos', 'horizons_name': 'Wierzchos (C/2024 E1)', 'id': 'C/2024 E1', 'var_name': 'comet_wierzchos_var', 'color_key': 'Wierzchos', 'symbol': 'diamond',
    'object_type': 'orbital', 'id_type': 'smallbody',
    # data arc: 2024-02-15 to 2026+
    # JPL's Small-Body Database, read 2026-11-04: e = 1.00005833991638, class
    # HYP (hyperbolic), solution epoch JD 2460818.5 (L-510).
    # Perihelion: Jan 20, 2026 at 0.562 AU. Closest to Earth: Feb 17, 2026 at ~1.0 AU.
    # CO2-driven activity (JWST confirmed). Reached mag ~6.8 post-perihelion.
    'mission_info': ('Horizons: C/2024 E1. A comet from the Oort cloud, the far-off cloud '
        'of icy bodies thought to surround the solar system, discovered in '
        'March 2024 by Kacper Wierzchos. Its activity has been driven by '
        'carbon dioxide. After its perihelion, its closest pass by the Sun, '
        'it showed three dust tails. Hyperbolic: its orbit is an open curve, '
        "not an ellipse like a planet's, so on its present path it does not "
        'loop back around the Sun.'),
    'mission_url': 'https://en.wikipedia.org/wiki/C/2024_E1_(Wierzchos)'},

    {'name': 'SWAN', 'key': 'swan', 'id': 'C/2025 R2', 'horizons_name': 'SWAN (C/2025 R2)', 'var_name': 'comet_c2025r2_var', 'color_key': 'SWAN', 'symbol': 'diamond', 
    'object_type': 'orbital', 'id_type': 'smallbody', 
    #'start_date': datetime(2025, 8, 14), 'end_date': datetime(2025, 9, 14),
    # data arc: data arc: 2025-08-13 to 2025-09-14;  EOP coverage    : DATA-BASED 1962-JAN-20 TO 2025-SEP-19. PREDICTS-> 2025-DEC-15
    'mission_info': 'Horizons: C/2025 R2 (SWAN). A long-period comet, discovered on September 11, 2025.', 
    'mission_url': 'https://en.wikipedia.org/wiki/C/2025_R2_(SWAN)'},     

    {'name': '6AC4721', 'id': 'none', 'var_name': 'comet_6ac4721_var', 'color_key': '6AC4721', 'symbol': 'diamond',    # C/2026 A1 in Horizons
    'object_type': 'orbital', 'id_type': 'smallbody', 
    #'start_date': datetime(2026, 1, 13), 'end_date': datetime(2026, 1, 19),
    'mission_info': 'Kreutz sungrazer found at an unusually large distance from the Sun. Discovered by the 6AC4721 survey.',  
    'mission_url': 'https://en.wikipedia.org/wiki/C/2026_A1_(MAPS)'},      

    {'name': 'MAPS', 'key': 'maps', 'id': 'C/2026 A1', 'horizons_name': 'MAPS (C/2026 A1)', 'var_name': 'comet_c2026a1_var', 'color_key': 'MAPS', 'symbol': 'diamond',    # C/2026 A1 in Horizons
    'object_type': 'orbital', 'id_type': 'smallbody', 
    'mission_info': 'Kreutz sungrazer comet discovered on 13 January 2026 from the AMACS1 Observatory in the Atacama Desert, Chile.', 
    'mission_url': 'https://en.wikipedia.org/wiki/C/2026_A1_(MAPS)'},      


# Interstellar and hyperbolic objects

# Hyperbolic solar

    {'name': 'West', 'key': 'west', 'horizons_name': 'West (C/1975 V1-A)', 'id': 'C/1975 V1-A', 'var_name': 'comet_west_var', 'color_key': 'Comet West', 'symbol': 'diamond', 
    'object_type': 'trajectory', 'id_type': 'smallbody', 'start_date': datetime(1975, 11, 6), 
    'mission_info': ('Horizons: C/1975 V1-A. One of the brightest objects to pass through '
        'the inner solar system in 1976. As it passed close to the Sun its '
        "nucleus split into four pieces; the path drawn is piece A's, the one "
        'JPL tracks. Hyperbolic: its orbit is an open curve, not an ellipse '
        "like a planet's, so on its present path it does not loop back around "
        'the Sun.'),
    'mission_url': 'https://en.wikipedia.org/wiki/Comet_West'},

    {'name': 'McNaught', 'key': 'mcnaught', 'horizons_name': 'McNaught (C/2006 P1)', 'id': 'C/2006 P1', 'var_name': 'comet_mcnaught_var', 'color_key': 'McNaught', 'symbol': 'diamond', 
    'object_type': 'trajectory', 'id_type': 'smallbody', 'start_date': datetime(2006, 8, 8), 
    # data arc: 2006-08-07 to 2007-07-11
    'mission_info': ('Horizons: C/2006 P1. Discovered in August 2006 by Robert McNaught '
        'and called the Great Comet of 2007, it was the brightest comet in '
        'over 40 years, easily seen with the naked eye from the Southern '
        'Hemisphere in January and February 2007. Hyperbolic: its orbit is an '
        "open curve, not an ellipse like a planet's, so on its present path "
        'it does not loop back around the Sun.'),
    'mission_url': 'https://en.wikipedia.org/wiki/C/2006_P1_(McNaught)'},  

     {'name': 'Tsuchinshan', 'key': 'tsuchinshan_atlas', 'horizons_name': 'Tsuchinshan-ATLAS (C/2023 A3)', 'id': 'C/2023 A3', 'var_name': 'comet_tsuchinshan_atlas_var', 'color_key': 'Tsuchinsh', 
    'symbol': 'diamond', 'object_type': 'orbital', 'id_type': 'smallbody', # L-510: drawn as a path by its database e, not by object_type
    'start_date': datetime(2023, 1, 10), 
    'mission_info': ('Horizons: C/2023 A3. Discovered in January 2023, it became known as '
        'the Great Comet of 2024, visible to the naked eye around its '
        'perihelion, its closest pass by the Sun, in late September 2024. '
        'Hyperbolic: its orbit is an open curve, not an ellipse like a '
        "planet's, so on its present path it does not loop back around the "
        'Sun.'),
    'mission_url': 'https://en.wikipedia.org/wiki/C/2023_A3_(Tsuchinshan-ATLAS)'},      

    {'name': 'ATLAS', 'key': 'atlas_2024_g3', 'horizons_name': 'ATLAS (C/2024 G3)', 'id': 'C/2024 G3', 'var_name': 'comet_atlas_var', 'color_key': 'ATLAS', 'symbol': 'diamond', 
    'object_type': 'orbital', 'id_type': 'smallbody', # L-510: drawn as a path by its database e, not by object_type
    # 'start_date': datetime(2024, 6, 18), 'end_date': datetime(2029, 12, 31), # all dates are valid in Horizons
    # EOP coverage    : DATA-BASED 1962-JAN-20 TO 2025-OCT-03. PREDICTS-> 2025-DEC-29
    # data arc: 2024-04-05 to 2025-01-01
    'mission_info': ('Horizons: C/2024 G3. Discovered in April 2024 and called the Great '
        'Comet of 2025, the brightest comet of that year. After its '
        'perihelion, its closest pass by the Sun, it was clearly visible to '
        'the naked eye from the Southern Hemisphere. Hyperbolic: its orbit is '
        "an open curve, not an ellipse like a planet's, so on its present "
        'path it does not loop back around the Sun.'),
    'mission_url': 'https://en.wikipedia.org/wiki/C/2024_G3_(ATLAS)'},

    # Asked by JPL's permanent number for the comet, 1004075, sent as
    # DES=1004075; (id_type 'designation'). Its designation, C/2025 K1,
    # returns four records (the comet and its pieces B, C, D), and a
    # record number goes to another comet when JPL renumbers: 90004912,
    # asked until 2026-10-24, now holds PANSTARRS (C/2025 B1). On
    # 2026-10-24, DES=1004075; returned one record, 90004925, ATLAS
    # (C/2025 K1), data arc 2025-04-08 to 2026-01-11, with a
    # non-gravitational model (L-470; Tony's ruling of 2026-10-24).
    {'name': 'C/2025_K1', 'key': 'c2025_k1', 'horizons_name': 'ATLAS (C/2025 K1)', 'id': '1004075', 'var_name': 'comet_2025k1_var', 'color_key': 'C/2025_K1', 'symbol': 'diamond',
    'object_type': 'trajectory', 'id_type': 'designation',
    # 'start_date': datetime(2025, 4, 8), 'end_date': datetime(2025, 7, 10),
    'mission_info': ('Horizons: C/2025 K1. A comet that broke apart about a month after its '
        "perihelion, its closest pass by the Sun: in November 2025 NASA's "
        'Hubble Space Telescope caught it splitting into at least four '
        "pieces. This path is the comet's own, worked out from sightings "
        'before and after the break-up. Hyperbolic: its orbit is an open '
        "curve, not an ellipse like a planet's, so on its present path it "
        'does not loop back around the Sun.'),
    'mission_url': 'https://science.nasa.gov/asset/hubble/fragmenting-comet-c-2025-k1/'},

    # C/2025 K1's PIECES. Hubble caught the comet breaking into at least four
    # pieces about a month after perihelion, in images of Nov 8 to 10, 2025
    # (NASA's page above; STScI's release of 2026-03-18 gives no break-up
    # date). Pieces B, C, D have their own orbit solutions from Nov 2025 on.
    # Each is asked by its own designation, which returns one record, the
    # right one: do not switch them to record numbers, which JPL reassigns
    # (2026-10-24: 90004913 now holds Borisov, C/2025 B2).
    # JPL's eccentricities, 2026-10-24: B 1.00203 and D 1.00246, hyperbolic;
    # C 0.999994 with SBDB's sigma 3.1e-05, near-parabolic: JPL's numbers
    # cannot yet tell a closed path from an open one.
    # Convergence minimum ~Nov 24 (~70,000 km), then slow divergence outbound

    {'name': 'C/2025_K1-B', 'key': 'c2025_k1_b', 'horizons_name': 'ATLAS (C/2025 K1-B)', 'id': 'C/2025 K1-B', 'var_name': 'comet_2025k1b_var', 'color_key': 'C/2025_K1-B', 'symbol': 'diamond',
    # Rec #90004926 on 2026-10-24 (was 90004913), JPL#13, data arc: 2025-11-05 to 2026-01-06, 278 obs
    'object_type': 'trajectory', 'id_type': 'smallbody', 'show_tails': False,
    'mission_info': ('Horizons: C/2025 K1-B. Piece B of comet C/2025 K1 (ATLAS), one of at '
        'least four pieces Hubble saw in November 2025. Its path is worked '
        'out from sightings after the break-up, so the part drawn before then '
        'is traced backwards. Hyperbolic: its orbit is an open curve, not an '
        "ellipse like a planet's, so on its present path it does not loop "
        'back around the Sun.'),
    'mission_url': 'https://science.nasa.gov/asset/hubble/fragmenting-comet-c-2025-k1/'},

    {'name': 'C/2025_K1-C', 'key': 'c2025_k1_c', 'horizons_name': 'ATLAS (C/2025 K1-C)', 'id': 'C/2025 K1-C', 'var_name': 'comet_2025k1c_var', 'color_key': 'C/2025_K1-C', 'symbol': 'diamond',
    # Rec #90004927 on 2026-10-24 (was 90004914), JPL#14, data arc: 2025-11-25 to 2026-01-10, 158 obs
    'object_type': 'trajectory', 'id_type': 'smallbody', 'show_tails': False,
    'mission_info': ('Horizons: C/2025 K1-C. Piece C of comet C/2025 K1 (ATLAS), one of at '
        'least four pieces Hubble saw in November 2025. Its path is worked '
        'out from sightings after the break-up, so the part drawn before then '
        'is traced backwards. Near-parabolic: its orbit is so close to the '
        "line between an ellipse and an open curve that JPL's numbers cannot "
        'yet tell which it is.'),
    'mission_url': 'https://science.nasa.gov/asset/hubble/fragmenting-comet-c-2025-k1/'},

    {'name': 'C/2025_K1-D', 'key': 'c2025_k1_d', 'horizons_name': 'ATLAS (C/2025 K1-D)', 'id': 'C/2025 K1-D', 'var_name': 'comet_2025k1d_var', 'color_key': 'C/2025_K1-D', 'symbol': 'diamond',
    # Rec #90004928 on 2026-10-24 (was 90004915), JPL#5, data arc: 2025-11-26 to 2025-12-29, 107 obs (shortest arc, 33 days)
    'object_type': 'trajectory', 'id_type': 'smallbody', 'show_tails': False,
    'mission_info': ('Horizons: C/2025 K1-D. Piece D of comet C/2025 K1 (ATLAS), one of at '
        'least four pieces Hubble saw in November 2025. It was followed for '
        'only 33 days, the shortest of the four, so the part drawn before the '
        'break-up is traced backwards. Hyperbolic: its orbit is an open '
        "curve, not an ellipse like a planet's, so on its present path it "
        'does not loop back around the Sun.'),
    'mission_url': 'https://science.nasa.gov/asset/hubble/fragmenting-comet-c-2025-k1/'},

    {'name': 'PANSTARRS', 'key': 'panstarrs_2025_r3', 'horizons_name': 'PANSTARRS (C/2025 R3)', 'id': 'C/2025 R3', 'var_name': 'comet_c2025r3_var', 'color_key': 'PANSTARRS', 'symbol': 'diamond',     # PANSTARRS (C/2025 R3)
    'object_type': 'trajectory', 'id_type': 'smallbody',
    'mission_info': ('Horizons: C/2025 R3. A comet from the Oort cloud, the far-off cloud '
        'of icy bodies thought to surround the solar system, discovered in '
        'September 2025. On April 11, 2026 it was seen with the naked eye. '
        'Hyperbolic: its orbit is an open curve, not an ellipse like a '
        "planet's, so on its present path it does not loop back around the "
        'Sun.'),
    'mission_url': 'https://en.wikipedia.org/wiki/C/2025_R3_(PanSTARRS)'},

    {'name': 'Borisov', 'key': 'borisov_2025_v1', 'horizons_name': 'Borisov (C/2025 V1)', 'id': 'C/2025 V1', 'var_name': 'comet_2025v1_var', 'color_key': 'Borisov', 'symbol': 'diamond', 
    # Borisov (C/2025 V1) 2025-Nov-11 16:37:03; data arc: 2025-10-29 to 2025-11-05
    'object_type': 'trajectory', 'id_type': 'smallbody', 
    # 'start_date': datetime(2025, 4, 8), 'end_date': datetime(2025, 7, 10), 
    'mission_info': ('Horizons: C/2025 V1. A comet discovered in 2025. Hyperbolic: its '
        "orbit is an open curve, not an ellipse like a planet's, so on its "
        'present path it does not loop back around the Sun.'),
    'mission_url': 'https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=C%2F2025%20V1'},

# Hyperbolic and interstellar

    {'name': '1I/Oumuamua', 'key': 'oumuamua', 'horizons_name': "'Oumuamua", 'id': 'A/2017 U1', 'var_name': 'oumuamua_var', 'color_key': '1I/Oumuamua', 'symbol': 'diamond', 
    'object_type': 'trajectory', 'id_type': 'smallbody', 'start_date': datetime(2017, 10, 15), 
    # data arc from 2017 October 14 to 2018 January 2 
    'mission_info': ('Horizons: A/2017 U1. The first known interstellar object, one that '
        'came from another star system, seen passing through ours; discovered '
        "in October 2017 by the University of Hawaii's Pan-STARRS1 telescope. "
        'JPL lists it as an asteroid. Hyperbolic: its orbit is an open curve, '
        "not an ellipse like a planet's, so on its present path it does not "
        'loop back around the Sun.'),
    'mission_url': 'https://www.jpl.nasa.gov/news/solar-systems-first-interstellar-visitor-dazzles-scientists/'},

    {'name': '2I/Borisov', 'key': 'borisov_2i', 'horizons_name': 'Borisov (C/2019 Q4)', 'id': 'C/2019 Q4', 'var_name': 'comet_borisov_var', 'color_key': '2I/Borisov', 'symbol': 'diamond', 
    'object_type': 'trajectory', 'id_type': 'smallbody', 'start_date': datetime(2019, 2, 25), 
    # data arc: 2019-02-24 to 2020-09-30
    'mission_info': ('Horizons: C/2019 Q4. The first confirmed interstellar comet, one '
        'that came from another star system, and only the second interstellar '
        "visitor of any kind, after 'Oumuamua. Discovered by Gennady Borisov "
        'in August 2019. Hyperbolic: its orbit is an open curve, not an '
        "ellipse like a planet's, so on its present path it does not loop "
        'back around the Sun.'),
    'mission_url': 'https://science.nasa.gov/solar-system/comets/2i-borisov/'},

    {'name': '3I/ATLAS', 'key': 'atlas_3i', 'horizons_name': 'ATLAS (C/2025 N1)', 'id': 'C/2025 N1', 'var_name': 'atlas3i_var', 'color_key': '3I/ATLAS', 'symbol': 'diamond', 
    # JPL/HORIZONS                  ATLAS (C/2025 N1)            2025-Oct-28 14:32:30
    'object_type': 'trajectory', 'id_type': 'smallbody', 
    'start_date': datetime(2025, 5, 15), 
    # data arc: 2025-05-15 to 2025-09-21
    'mission_info': ('Horizons: C/2025 N1. The third known interstellar object, one from '
        'outside our solar system, first reported on July 1, 2025 by the '
        'NASA-funded ATLAS survey telescope in Chile. Hyperbolic: its orbit '
        "is an open curve, not an ellipse like a planet's, so on its present "
        'path it does not loop back around the Sun.'),
    'mission_url': 'https://science.nasa.gov/blogs/planetary-defense/2025/07/02/nasa-discovers-interstellar-comet-moving-through-solar-system/'},

    # NASA Missions -- start date moved up by one day to avoid fetching errors, and default end date is 2025-01-01

    # Apollo 11 S-IVB (Spacecraft) -399110 Time Specification: Start=1969-07-16:40 UT , Stop=1969-07-28 00:06, Step=1 (hours) Revised: Mar 22, 2016  
    {'name': 'Apollo 11 S-IVB', 'id': '-399110', 'var_name': 'apollo11sivb_var', 'color_key': 'Apollo 11 S-IVB', 'symbol': 'diamond-open', 
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(1969, 7, 16), 'end_date': datetime(1969, 7, 28), # splashdown 07-24 16:50
    'mission_url': 'https://www.nasa.gov/mission/apollo-11/', 
    'mission_info': 'Horizons: -399110. This is the last and most powerful stage of the Saturn V rocket that propelled the Apollo 11 mission towards the Moon.'},

    {'name': 'Pioneer 10', 'key': 'pioneer_10', 'id': '-23', 'horizons_name': 'Pioneer 10 (spacecraft)', 'var_name': 'pioneer10_var', 'color_key': 'Pioneer 10', 'symbol': 'diamond-open',
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(1972, 3, 4),
    # No ephemeris for target "Pioneer 10 (spacecraft)" prior to A.D. 1972-MAR-03 02:04:42.1854 TDB
    # No ephemeris for target "Pioneer 10 (spacecraft)" after A.D. 2050-JAN-01 00:10:00.0000 TDB
    # JPL's Lookup, read 2026-11-05: "Pioneer 10 (spacecraft)", spkid -23.
    # The craft flew on after its mission ended, and JPL's positions run
    # on to 2050, so the path plan stops at mission_end and the room says
    # it still flies (end_note; L-507, Tony, 2026-11-05, 15:17 Chicago:
    # "A. but indicate the craft is still flying but not tracked."). The
    # page gives three dates and calls none the end; the last signal is
    # taken, the last day anyone heard from it (the session's proposal of
    # 2026-11-05, the page's "lasted more than 30 years").
    # Source: NASA, Pioneer 10 mission page,
    # https://science.nasa.gov/mission/pioneer-10/ (read 2026-11-05):
    # "March 31, 1997: Routine contact with spacecraft terminated", "The
    # spacecraft returned its last telemetry data April 27, 2002, and less
    # than a year later, on Jan. 23, 2003, it sent its last signal",
    # "Pioneer 10 lasted more than 30 years", "Pioneer 10 is heading out of
    # the solar system", "Pioneer 10 was NASA's first mission to the outer
    # planets", and among its firsts "First spacecraft to fly through the
    # main asteroid belt" and "First spacecraft to fly past Jupiter".
    'mission_end': datetime(2003, 1, 23),
    'end_note': 'It is still flying, heading out of the solar system, but no one has heard from it since.',
    'mission_url': 'https://science.nasa.gov/mission/pioneer-10/',
    'mission_info': 'Horizons: -23. Pioneer 10 was NASA\'s first mission to the outer planets, the first spacecraft to fly through the main asteroid belt and the first to fly past Jupiter.'},

    {'name': 'Pioneer 11', 'key': 'pioneer_11', 'id': '-24', 'horizons_name': 'Pioneer 11 (spacecraft)', 'var_name': 'pioneer11_var', 'color_key': 'Pioneer 11', 'symbol': 'diamond-open',
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(1973, 4, 7),
    # No ephemeris for target "Pioneer 11 (spacecraft)" prior to A.D. 1973-APR-06 02:25:44.1857 TDB
    # No ephemeris for target "Pioneer 11 (spacecraft)" after A.D. 2050-JAN-01 00:10:00.0000 TDB
    # JPL's Lookup, read 2026-11-05: "Pioneer 11 (spacecraft)", spkid -24.
    # Flew on, as Pioneer 10 did (see its entry). The page says "The
    # mission ended in 1995" and gives two days; the later is taken, the
    # last day anyone heard from it, as for Pioneer 10.
    # Source: NASA, Pioneer 11 mission page,
    # https://science.nasa.gov/mission/pioneer-11/ (read 2026-11-05): "The
    # mission ended in 1995 and Pioneer 11 is on a trajectory to take it
    # out of the solar system", "NASA Ames Research Center made last
    # contact with the spacecraft on Sept. 30, 1995", "Scientists later
    # received a few minutes of good engineering data on Nov. 24, 1995",
    # and "NASA's Pioneer 11, a sister spacecraft to Pioneer 10, was the
    # first spacecraft to study Saturn up close."
    'mission_end': datetime(1995, 11, 24),
    'end_note': 'It is still flying, heading out of the solar system, but no one has heard from it since.',
    'mission_url': 'https://science.nasa.gov/mission/pioneer-11/',
    'mission_info': 'Horizons: -24. Pioneer 11, the sister spacecraft of Pioneer 10, was the first spacecraft to study Saturn up close.'},

    {'name': 'Voyager 1', 'key': 'voyager_1', 'id': '-31', 'horizons_name': 'Voyager 1 (spacecraft)', 'var_name': 'voyager1_var', 'color_key': 'Voyager 1', 'symbol': 'diamond-open', 
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(1977, 9, 6), 
    'mission_url': 'https://voyager.jpl.nasa.gov/mission/', 
    'mission_info': 'Horizons: -31. Launched in 1977, Voyager 1 is the farthest spacecraft from Earth. In 2012 it became the first spacecraft to reach interstellar space.'},

    {'name': 'Voyager 2', 'key': 'voyager_2', 'id': '-32', 'horizons_name': 'Voyager 2 (spacecraft)', 'var_name': 'voyager2_var', 'color_key': 'Voyager 2', 'symbol': 'diamond-open', 
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(1977, 8, 21), 
    'mission_url': 'https://voyager.jpl.nasa.gov/mission/', 
    'mission_info': 'Horizons: -32. Launched in 1977, Voyager 2 is the only spacecraft to have visited all four giant planets, and the only one to visit Uranus and Neptune.'},

    {'name': 'Galileo', 'key': 'galileo', 'id': '-77', 'horizons_name': 'Galileo (spacecraft)', 'var_name': 'galileo_var', 'color_key': 'Galileo', 'symbol': 'diamond-open', 'object_type': 'trajectory',
    'id_type': 'id', 'is_mission': True, 'start_date': datetime(1989, 10, 20), 
    # No ephemeris for target "Galileo (spacecraft)" prior to A.D. 1989-OCT-19 01:28:37.0780 UT
    # No ephemeris for target "Galileo (spacecraft)" after A.D. 2003-SEP-30 11:58:55.8177 UT
    # JPL's Lookup, read 2026-11-02: "Galileo (spacecraft)", spkid -77.
    # JPL's positions run on past the impact, on a path leaving Jupiter
    # (6.2 million km from its centre on 2003-09-30), so the path plan
    # stops at mission_end (L-507; Tony, 2026-11-02, "Yes stop at impact").
    # Source: NASA, Galileo mission page,
    # https://science.nasa.gov/mission/galileo/ (read 2026-11-02): "It
    # started orbiting Jupiter in December 1995" and "The mission ended
    # when the spacecraft deliberately impacted Jupiter on Sept. 21, 2003."
    'mission_end': datetime(2003, 9, 21),
    'mission_url': 'https://science.nasa.gov/mission/galileo/',
    'mission_info': 'Horizons: -77. Galileo studied Jupiter and its moons from 1995 to 2003.'},

    {'name': 'SOHO', 'id': '-21', 'var_name': 'soho_var', 'color_key': 'SOHO', 
    'symbol': 'diamond-open', 'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(1995, 12, 3), 'end_date': datetime(2025, 9, 28), 
    # No ephemeris for target "SOHO (spacecraft)" after A.D. 2025-SEP-29 23:50:00.0000 UT
    'mission_info': 'Horizons: -21. The Solar and Heliospheric Observatory observes the Sun and heliosphere from the L1 Lagrange point.', 
    'mission_url': 'https://sohowww.nascom.nasa.gov/'},    

    {'name': 'Cassini', 'key': 'cassini', 'id': '-82', 'horizons_name': 'Cassini (spacecraft)', 'var_name': 'cassini_var', 'color_key': 'Cassini', 'symbol': 'diamond-open',
     'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(1997, 10, 16), 
     # No ephemeris for target "Cassini (spacecraft)" after A.D. 2017-SEP-15 11:56:50.8176 UT
     # JPL's Lookup, read 2026-11-02: "Cassini (spacecraft)", spkid -82.
     # Source: NASA, Cassini mission page,
     # https://science.nasa.gov/mission/cassini/ (read 2026-11-02): the
     # mission's end, "Sept. 15, 2017", and "The Saturn system was
     # Cassini's home for 13 years." JPL's positions end the same day.
     'mission_end': datetime(2017, 9, 15),
     'mission_url': 'https://science.nasa.gov/mission/cassini/',
     'mission_info': 'Horizons: -82. Cassini-Huygens studied Saturn and its moons. The Saturn system was its home for 13 years.'},

    {'name': 'Rosetta', 'key': 'rosetta', 'id': '-226', 'horizons_name': 'Rosetta (spacecraft)', 'var_name': 'rosetta_var', 'color_key': 'Rosetta', 'symbol': 'diamond-open', 'object_type': 'trajectory',
    'id_type': 'id', 'is_mission': True, 'start_date': datetime(2004, 3, 3),
    # No ephemeris for target "Rosetta (spacecraft)" prior to A.D. 2004-MAR-02 09:27:00.0000 TDB
    # No ephemeris for target "Rosetta (spacecraft)" after A.D. 2016-OCT-05 00:01:08.1820 TDB
    # JPL's Lookup, read 2026-11-05: "Rosetta (spacecraft)", spkid -226.
    # JPL's positions run five days past the mission's end, so the path
    # plan stops at mission_end (L-507; Tony, 2026-11-02, "Yes stop at
    # impact").
    # Source: ESA, Rosetta mission page,
    # https://www.esa.int/Science_Exploration/Space_Science/Rosetta (read
    # 2026-11-05): "Mission end: 30 September 2016" and "ESA's Rosetta
    # mission was the first to rendezvous with a comet, the first to follow
    # a comet on its orbit around the Sun, and the first to deploy a lander
    # to a comet's surface."
    # The link is Wikipedia's: NASA has no Rosetta mission page (the
    # info-link rule, interactive-exhibit; science.nasa.gov/mission/rosetta/
    # answered 404 on 2026-11-05).
    'mission_end': datetime(2016, 9, 30),
    'mission_url': 'https://en.wikipedia.org/wiki/Rosetta_(spacecraft)',
    'mission_info': 'Horizons: -226. ESA\'s Rosetta was the first mission to travel with a comet, Comet 67P/Churyumov-Gerasimenko, and the first to set a lander down on one.'},

    {'name': 'New Horizons', 'key': 'new_horizons', 'id': '-98', 'horizons_name': 'New Horizons (spacecraft)', 'var_name': 'new_horizons_var', 'color_key': 'New Horizons', 'symbol': 'diamond-open', 
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2006, 1, 20), 
    # No ephemeris for target "New Horizons (spacecraft)" prior to A.D. 2006-JAN-19 19:50:13.1460 UT
    # No ephemeris for target "New Horizons (spacecraft)" after A.D. 2030-JAN-01 11:58:50.8161 UT
    'mission_url': 'https://science.nasa.gov/mission/new-horizons/', 
    'mission_info': 'Horizons: -98. New Horizons flew past Pluto in July 2015 and past Arrokoth on January 1, 2019. It is still traveling outward through the Kuiper Belt.'},

    {'name': 'Akatsuki', 'key': 'akatsuki', 'id': '-5', 'horizons_name': 'Planet-C (spacecraft)', 'var_name': 'akatsuki_var', 'color_key': 'Akatsuki', 'symbol': 'diamond-open',
    # Akatsuki / VCO / Planet-C (spacecraft)           -5
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2010, 5, 22),
    # No ephemeris for target "Planet-C (spacecraft)" prior to A.D. 2010-MAY-21 00:52:06.1851 TDB
    # No ephemeris for target "Planet-C (spacecraft)" after A.D. 2025-AUG-24 00:00:00.0000 TDB
    # JPL's Lookup, read 2026-11-05: "Planet-C (spacecraft)", spkid -5,
    # alias "VCO Akatsuki".
    # JAXA's end is AFTER JPL's last day, and JPL's last weeks do not
    # follow Venus, so the path stops at path_cutoff (below) and the marker
    # sits there; the room's box takes the end date from mission_end (L-507;
    # Tony, 2026-11-05: "Akatsuki stays in. mission_end = 2025-09-18", and
    # that evening, "mission_end stays 2025-09-18 (JAXA)").
    # Source: JAXA press release, Sept. 18, 2025,
    # https://www.jaxa.jp/press/2025/09/20250918-2_j.html (read
    # 2026-11-05; Japanese, translated here): JAXA "carried out the
    # transmission shutdown of Akatsuki from 9 a.m. on September 18, 2025,
    # and ended its operations"; Akatsuki "succeeded in entering orbit
    # around Venus in December 2015" and observed the atmosphere of Venus
    # for more than 8 years; "in operations at the end of April 2024 ...
    # communication could no longer be established".
    'mission_end': datetime(2025, 9, 18),
    # The cutoff (L-507, more voyages; Tony, 2026-11-05, evening: "cut the
    # path at 2024-04-26, the last day JPL's solution is fitted to
    # tracking"). JPL's data sheet for -5, read 2026-11-05:
    #   "Final reconstruction fit to tracking data up to 2024-Apr-26."
    # and after it: "Preliminary solution 2024-Apr-26 to 2025-Jul-23,
    # prediction thereafter." (trajectory *-ISAS.OEM, 2024-Apr-26 to
    # 2025-Aug-24). The prediction stops following Venus on 2025-07-31
    # (around the Sun 108,222,413 km on 07-30, 537,674,979 km on 07-31;
    # 0 km from Venus from 08-07; asked 2026-11-05, reproduced by a second
    # query), the evidence kept in
    # documentation/WORDS_L507_more_voyages_20261105.md, section 6. The
    # path is drawn to the last day fitted to tracking and no further
    # (path_plan.path_stop).
    'path_cutoff': datetime(2024, 4, 26),
    # Tony's words for the box, after "This mission ended on 18 September
    # 2025." The day in it must be the path's last day as the room prints
    # it; the figures check holds the two together.
    'cutoff_note': 'Contact was lost at the end of April 2024. The path is drawn to 26 April 2024, the last day JPL\'s solution is fitted to tracking, and the marker is where it was that day.',
    # Tony, 2026-11-05, evening: the opening keeps 'Contact was lost at the
    # end of April 2024', so this says only where it was (JAXA's release:
    # in Venus orbit since December 2015).
    'end_note': 'It was orbiting Venus at the time.',
    'mission_info': 'Horizons: -5. JAXA\'s Venus Climate Orbiter Akatsuki studied the atmosphere of Venus from orbit, from December 2015.',
    'mission_url': 'https://en.wikipedia.org/wiki/Akatsuki_(spacecraft)'},

    {'name': 'Juno', 'key': 'juno', 'id': '-61', 'horizons_name': 'Juno (spacecraft)', 'var_name': 'juno_var', 'color_key': 'Juno', 'symbol': 'diamond-open', 'object_type': 'trajectory', 
    'id_type': 'id', 'is_mission': True, 'start_date': datetime(2011, 8, 6), 
    # No ephemeris for target "Juno (spacecraft)" prior to A.D. 2011-AUG-05 17:18:06.0000 UT
    # No ephemeris for target "Juno (spacecraft)" after A.D. 2028-SEP-30 23:58:50.8177 UT
    'mission_url': 'https://science.nasa.gov/mission/juno/', 
    'mission_info': 'Horizons: -61. NASA\'s Juno has orbited Jupiter since July 2016, studying its interior, its atmosphere and the region its magnetic field controls, the magnetosphere.'},

    {'name': 'Gaia', 'id': '-139479', 'var_name': 'gaia_var', 'color_key': 'Gaia', 'symbol': 'diamond-open', 'object_type': 'trajectory', 
    'id_type': 'id', 'is_mission': True, 'start_date': datetime(2013, 12, 20), 'end_date': datetime(2025, 3, 28),    # end of mission 2025-3-28
    # No ephemeris for target "Gaia (spacecraft)" prior to A.D. 2013-DEC-19 09:54:19.5774 UT
    #   ORB1_20250414_000001                            2013-Dec-19   2125-Mar-28 
    'mission_info': 'Horizons: -139479. European Space Agency mission at L2 mapping the Milky Way.', 
    'mission_url': 'https://www.cosmos.esa.int/web/gaia'},

    {'name': 'Hayabusa2', 'id': '-37', 'var_name': 'hayabusa2_var', 'color_key': 'Hayabusa2', 'symbol': 'diamond-open', 
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2014, 12, 4), 'end_date': datetime(2025, 10, 29), 
    # No ephemeris for target "Hayabusa 2 (spacecraft)" prior to A.D. 2014-DEC-03 06:13:46.0000 UT
    # No ephemeris for target "Hayabusa 2 (spacecraft)" after A.D. 2025-OCT-30 23:58:50.8175 UT
    'mission_info': 'Horizons: -37. JAXA mission that returned samples from Ryugu.', 
    'mission_url': 'https://hayabusa2.jaxa.jp/en/'},

    {'name': 'OSIRISREx', 'id': '-64', 'var_name': 'osiris_rex_var', 'color_key': 'OSIRIS', 'symbol': 'diamond-open', 
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2016, 9, 9), 'end_date': datetime(2023, 9, 24), 
    'mission_url': 'https://science.nasa.gov/mission/osiris-rex/', 
    'mission_info': 'Horizons: -64. OSIRIS-REx is NASA\'s mission to collect samples from asteroid Bennu.'},

    {'name': 'OSIRISAPE', 'key': 'osiris_apex', 'id': '-64', 'horizons_name': 'OSIRIS-REx (spacecraft)', 'var_name': 'osiris_apex_var', 'color_key': 'OSIRIS', 'symbol': 'diamond-open', 
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2023, 9, 24), 
    # No ephemeris for target "OSIRIS-REx (spacecraft)" after A.D. 2030-MAR-01 19:58:50.8146 UT 
    'mission_url': 'https://science.nasa.gov/mission/osiris-apex/', 
    'mission_info': 'Horizons: -64. OSIRIS-APEX, formerly OSIRIS-REx, is on its way to asteroid Apophis. It reaches Apophis in June 2029, soon after the asteroid passes close to Earth in April 2029.'},

    {'name': 'Parker', 'key': 'parker_solar_probe', 'id': '-96', 'horizons_name': 'Parker Solar Probe (spacecraft)', 'var_name': 'parker_solar_probe_var', 'color_key': 'Parker Solar Probe', 
    'symbol': 'diamond-open', 'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2018, 8, 13), 
    # No ephemeris for target "Parker Solar Probe (spacecraft)" after A.D. 2029-FEB-01 00:00:00.0000 UT
    'mission_url': 'https://science.nasa.gov/mission/parker-solar-probe/', 
    'mission_info': 'Horizons: -96. NASA\'s Parker Solar Probe, launched in August 2018, became the first spacecraft to fly through the corona, the Sun\'s upper atmosphere, in 2021. It studies how the corona is heated and what speeds up the solar wind.'},

    {'name': 'MarsRover', 'id': '-168', 'var_name': 'perse_var', 'color_key': 'MarsRover', 'symbol': 'diamond-open', # Perseverance
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2020, 7, 31), 'end_date': datetime(2026, 2, 19),    # end ephemeris
    # No ephemeris for target "Mars2020 (spacecraft)" after A.D. 2026-FEB-18 23:58:50.8148 UT
    'mission_info': 'Horizons: -168. The Perseverance Rover is NASA\'s Mars rover and Ingenuity helicopter.<br><br>'
    '<b>HISTORIC MILESTONE - December 8, 2025:</b> First AI-planned drive on another planet! Engineers at NASA JPL used Claude <br>'
    'to plot a 400-meter route across the Martian surface. This was planned through conversation, not code.<br><br>'
    'Note: The elevation values shown (-4200m) differ from published scientific values for Jezero Crater (-2600m) due to different <br>'
    'Mars reference systems. JPL Horizons uses one elevation datum, while scientific publications often use the MOLA reference areoid.',
    'mission_url': 'https://tonylquintanilla.github.io/palomas_orrery/mars_milestone.html'},  # Local HTML milestone graphic (contains link to NASA)

    {'name': 'Lucy', 'key': 'lucy', 'id': '-49', 'horizons_name': 'Lucy (spacecraft)', 'var_name': 'lucy_var', 'color_key': 'Lucy', 'symbol': 'diamond-open', 'object_type': 'trajectory', 
    'id_type': 'id', 'is_mission': True, 'start_date': datetime(2021, 10, 17), 
    # 2021-10-16 10:33:08.283 (min. for current target body)
    # 2033-04-02 17:27:41.343 (max. for current target body)
    'mission_info': 'Horizons: -49. NASA\'s Lucy, launched in October 2021, is on its way to the Trojan asteroids, which share an orbit around the Sun with Jupiter.', 
    'mission_url': 'https://science.nasa.gov/mission/lucy/'},

    {'name': 'DART', 'key': 'dart', 'id': '-135', 'horizons_name': 'DART (spacecraft)', 'var_name': 'dart_var', 'color_key': 'DART', 'symbol': 'diamond-open', 'object_type': 'trajectory',
    'id_type': 'id', 'is_mission': True, 'start_date': datetime(2021, 11, 25),
    # No ephemeris for target "DART (spacecraft)" prior to A.D. 2021-NOV-24 07:17:53.0000 TDB
    # Impact: 26-Sep-2022 23:14:24.183  UTC (actual)
    # JPL's Lookup, read 2026-11-05: "DART (spacecraft)", spkid -135.
    # JPL's positions run on past the impact (asked 2026-11-05, they
    # continue through 2022-09-28 and on), so the path plan stops at
    # mission_end (L-507; Tony, 2026-11-02, "Yes stop at impact").
    # Source: NASA, DART mission page,
    # https://science.nasa.gov/mission/dart/ (read 2026-11-05): "On Sept.
    # 26, 2022, DART impacted the asteroid moonlet Dimorphos" and "DART was
    # the first-ever mission dedicated to investigating and demonstrating
    # one method of asteroid deflection".
    'mission_end': datetime(2022, 9, 26),
    'mission_info': 'Horizons: -135. NASA\'s DART was the first mission to test a way of turning an asteroid aside. It struck Dimorphos, a small moon of the asteroid Didymos.',
    'mission_url': 'https://science.nasa.gov/mission/dart/'},

    {'name': 'JamesWebb', 'id': '-170', 'var_name': 'jwst_var', 'color_key': 'JamesWebb', 
    'symbol': 'diamond-open', 'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2021, 12, 26), 'end_date': datetime(2030, 8, 18), 
    # 2021-12-25 13:01:09.184 (min. for current target body)
    # 2030-08-18 00:01:09.183 (max. for current target body)
    'mission_url': 'https://science.nasa.gov/mission/webb/', 
    'mission_info': 'Horizons: -170. The James Webb Space Telescope is NASA\'s flagship infrared space telescope.'},

    {'name': 'JUICE', 'key': 'juice', 'id': '-28', 'horizons_name': 'JUICE (spacecraft)', 'var_name': 'juice_var', 'color_key': 'JUICE', 'symbol': 'diamond-open', 
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2023, 4, 15), 
    # 2023-04-14 12:43:26.843 (min. for current target body)
    # 2031-07-21 06:31:30.022 (max. for current target body)
    'mission_url': 'https://www.esa.int/Science_Exploration/Space_Science/Juice', 
    'mission_info': 'Horizons: -28. ESA\'s Juice (Jupiter Icy Moons Explorer), launched in April 2023, reaches Jupiter in July 2031. It will study the planet and its three large moons that hold oceans: Ganymede, Callisto and Europa.'},

    {'name': 'Psyche', 'key': 'psyche_spacecraft', 'id': '-255', 'horizons_name': 'Psyche (spacecraft)', 'var_name': 'psyche_var', 'color_key': 'Psyche', 'symbol': 'diamond-open', 
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2023, 10, 14), 
    # 2023-10-13 15:22:57.139 (min. for current target body)
    # 2029-06-26 14:29:49.496 (max. for current target body)
    'mission_url': 'https://science.nasa.gov/mission/psyche/', 
    'mission_info': 'Horizons: -255. NASA\'s Psyche spacecraft, launched in October 2023, is on its way to the metal-rich asteroid 16 Psyche in the main asteroid belt. It begins exploring the asteroid by August 2029.'},

    {'name': 'Clipper', 'key': 'europa_clipper', 'id': '-159', 'horizons_name': 'Europa Clipper (spacecraft)', 'var_name': 'europa_clipper_var', 'color_key': 'Clipper', 'symbol': 'diamond-open', 
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2024, 10, 15), 
    # 2024-10-14 16:15:03.712 (min. for current target body)
    # 2031-02-07 18:17:27.695 (max. for current target body)
    # No ephemeris for target "Europa Clipper (spacecraft)" after A.D. 2031-FEB-07 18:16:18.5105 UT
    'mission_url': 'https://science.nasa.gov/mission/europa-clipper/', 
    'mission_info': 'Horizons: -159. NASA\'s Europa Clipper, launched in October 2024, reaches Jupiter in April 2030. It will fly past Jupiter\'s moon Europa 49 times, to learn whether the ocean thought to lie under its ice could support life.'},

    # L-533 (ESCAPADE's path), keyed 2026-11-18. JPL's names, read that
    # day from the Lookup by id (sstr=-9 and sstr=-10, group=mb):
    # "ESCAPADE-Blue (spacecraft)", 2025-260A; "ESCAPADE-Gold
    # (spacecraft)", 2025-260B. "EscaPADE STAGE" (-9901495) is the rocket
    # stage, not drawn. mission_info is a placeholder until Tony's
    # "Approved" (documentation/WORDS_L533_escapade_20261118.md).
    {'name': 'ESCAPADE-Blue', 'key': 'escapade_blue', 'id': '-9', 'horizons_name': 'ESCAPADE-Blue (spacecraft)', 'var_name': 'escapade_blue_var', 'color_key': 'ESCAPADE-Blue', 'symbol': 'diamond-open',
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2025, 11, 14),
    # 2025-Nov-13 21:31 to 2027-Sep-12 00:28 (JPL's data sheet, revised Nov 10, 2026)
    # "Tracking data through November 10, 2026. Prediction thereafter."
    'mission_url': 'https://science.nasa.gov/mission/escapade/',   # NASA's mission page, read 2026-11-18
    # Words: NASA's mission page and its article of 2026-11-09, read
    # 2026-11-18 (documentation/WORDS_L533_escapade_20261118.md).
    'mission_info': 'Horizons: -9. ESCAPADE-Blue is one of NASA\'s two identical ESCAPADE spacecraft, launched on November 13, 2025. At Mars the twins will fly in formation to study how the solar wind interacts with the planet\'s magnetic environment and contributes to the loss of its atmosphere.'},

    {'name': 'ESCAPADE-Gold', 'key': 'escapade_gold', 'id': '-10', 'horizons_name': 'ESCAPADE-Gold (spacecraft)', 'var_name': 'escapade_gold_var', 'color_key': 'ESCAPADE-Gold', 'symbol': 'diamond-open',
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2025, 11, 14),
    # 2025-Nov-13 21:32 to 2027-Sep-10 00:28 (JPL's data sheet, revised Nov 10, 2026)
    # "Tracking data through November 9, 2026. Prediction thereafter."
    'mission_url': 'https://science.nasa.gov/mission/escapade/',   # NASA's mission page, read 2026-11-18
    # Words: NASA's mission page and its article of 2026-11-09, read
    # 2026-11-18 (documentation/WORDS_L533_escapade_20261118.md).
    'mission_info': 'Horizons: -10. ESCAPADE-Gold is one of NASA\'s two identical ESCAPADE spacecraft, launched on November 13, 2025. At Mars the twins will fly in formation to study how the solar wind interacts with the planet\'s magnetic environment and contributes to the loss of its atmosphere.'},

    {'name': 'BepiColombo', 'key': 'bepicolombo', 'id': '-121', 'horizons_name': 'MPO-BepiColombo (Spacecraft)', 'var_name': 'bepicolombo_var', 'color_key': 'BepiColombo', 'symbol': 'diamond-open', 
    # 'id': '-121', 2018-080A
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True,
    'start_date': datetime(2018, 10, 21), 
    # 2018-10-20 02:13:28.719 (min. for current target body)
    # 2027-04-07 00:01:09.186 (max. for current target body)
    # No ephemeris for target "BepiColombo (Spacecraft)" after A.D. 2027-APR-06 23:59:59.9998 UT
    'mission_url': 'https://www.esa.int/Science_Exploration/Space_Science/BepiColombo',
    'mission_info': 'Horizons: -121. BepiColombo, led by ESA with Japan\'s space agency JAXA, launched in October 2018 to study Mercury from orbit.'},

    {'name': 'SolO', 'key': 'solar_orbiter', 'id': '-144', 'horizons_name': 'Solar Orbiter (spacecraft)', 'var_name': 'solarorbiter_var', 'color_key': 'SolO', 'symbol': 'diamond-open', 
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2020, 2, 11), 
    # 2020-02-10 04:56:58.855 (min. for current target body)
    # 2030-11-20 04:03:15.162 (max. for current target body)
    # No ephemeris for target "Solar Orbiter (spacecraft)" after A.D. 2030-NOV-20 04:02:05.9789 UT 
    'mission_url': 'https://www.esa.int/Science_Exploration/Space_Science/Solar_Orbiter', 
    'mission_info': 'Horizons: -144. Solar Orbiter, an ESA mission with a NASA contribution, launched in February 2020 to study the Sun up close. It has taken the first close-up pictures of the Sun\'s poles.'},
        
    # Artemis II / Orion "Integrity" (Spacecraft) -1024
    # Trajectory starts post-ICPS separation (3h24m after launch)
    # Launched April 1, 2026 22:35:12 UTC from LC-39B, Kennedy Space Center
    # Orion_OEM_20260401_0335.V0.1              2026-Apr-02 01:59  2026-Apr-10 23:59
    {'name': 'Artemis II', 'id': '-1024', 'var_name': 'artemis2_var', 'color_key': 'Artemis II', 'symbol': 'diamond-open',
    'object_type': 'trajectory', 'id_type': 'id', 'is_mission': True, 'start_date': datetime(2026, 4, 2, 2, 5), 'end_date': datetime(2026, 4, 10, 23, 50),  # bounds per OEM: 01:59-23:59 TD; 5min buffer each end 
    'mission_url': 'https://www.nasa.gov/mission/artemis-ii/',
    'mission_info': 'Horizons: -1024. First crewed Artemis mission.<br>' 
    'Crew: Wiseman, Glover, Koch, Hansen (CSA).<br>Lunar free-return trajectory' 
    'aboard Orion "Integrity". Trajectory begins post-ICPS separation.'},

    # --- Adding New Moons ---

    # Mars' Moons
    # L-514: keyed 2026-11-14 for the website's Mars room (slugs 'phobos'
    # and 'deimos'), to the Moon's standard (L-513).
    # horizons_name read live that day from JPL's Lookup: 401 in the
    # major-body index is "Phobos", natural satellite, SPKID 401; the
    # small-body index answers only 401 Ottilia (SPKID 20000401). 402 in
    # the major-body index is "Deimos", natural satellite, SPKID 402; the
    # small-body index answers only 402 Chloe (SPKID 20000402).
    # The sentences, Tony's rulings of 2026-11-14 (22:43 and 22:54): NASA's
    # own words in the NASA: "..." form, each with its NASA page as the
    # link. The typed periods ("0.32" and "1.26 Earth days") came out: the
    # periods are JPL's, fetched around Mars (period_fetch.py, '@499').
    # Deimos's "Retrogade" came out: no source supports it, and Deimos's
    # NASA page says nothing of the orbit's direction (read 2026-11-14).
    # Phobos's link was NASA's image page,
    # https://science.nasa.gov/resource/martian-moon-phobos/, replaced by
    # the moon's own page.
    # Source: NASA, "Phobos - NASA Science",
    # https://science.nasa.gov/mars/moons/phobos/ (last updated Nov 03,
    # 2024; read 2026-11-14): "Phobos is on a collision course with Mars."
    # Source: NASA, "Deimos - NASA Science",
    # https://science.nasa.gov/mars/moons/deimos/ (last updated Nov 03,
    # 2024; read 2026-11-14), its Quick Facts: "Deimos is the smaller of
    # the two Martian moons and is less irregular in shape."
    {'name': 'Phobos', 'key': 'phobos', 'id': '401', 'horizons_name': 'Phobos', 'var_name': 'phobos_var', 'color_key': 'Phobos', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 401. NASA: "Phobos is on a collision course with Mars."',
     'mission_url': 'https://science.nasa.gov/mars/moons/phobos/'},

    {'name': 'Deimos', 'key': 'deimos', 'id': '402', 'horizons_name': 'Deimos', 'var_name': 'deimos_var', 'color_key': 'Deimos', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 402. NASA: "Deimos is the smaller of the two Martian moons and is less irregular in shape."',
     'mission_url': 'https://science.nasa.gov/mars/moons/deimos/'},

    # Jupiter's Moons
    # L-558: keyed 2026-11-30 for the website's Jupiter fold (slugs 'metis',
    # 'adrastea', 'amalthea', 'thebe', 'io', 'europa', 'ganymede',
    # 'callisto'), to the standard Phobos and Deimos set (L-514). Tony's
    # rulings: "The 8 major moons." (2026-11-30, 10:10); the inner four
    # keyed after their drift was measured (18:16: "Okay leave as is but
    # explain the known drift."). The measure:
    # documentation/worksheets/measure_L558_jupiter_moons_drift_20261130.md.
    # horizons_name read live that day from JPL's Lookup: in the major-body
    # index 516, 515, 505, 514, 501, 502, 503 and 504 are "Metis",
    # "Adrastea", "Amalthea", "Thebe", "Io", "Europa", "Ganymede" and
    # "Callisto", each one natural satellite with that SPKID; the
    # small-body index answers only the asteroids 516 Amherstia, 515
    # Athalia, 505 Cava, 514 Armida, 501 Urhixidur, 502 Sigune, 503 Evelyn
    # and 504 Cora (SPKIDs 20000516 and so on). Horizons serves all eight
    # from "jup365_merged" (its "source:", read the same day).
    # The sentences, Tony's rulings of 2026-11-30 (11:25 to 13:53,
    # documentation/DESIGN_L558_jupiter_fold_20261130.md, section 2):
    # NASA's own words in the NASA: "..." form, each with the moon's own
    # NASA page as the link, re-read word for word at each page
    # 2026-11-30 evening; curly apostrophes made plain. The typed "Jupiter
    # orbital period" lines came out: the periods are JPL's, fetched around
    # Jupiter (period_fetch.py, '@599'). The four inner moons' link was the
    # shared page https://science.nasa.gov/jupiter/jupiter-moons/.
    # REMOVED 2026-11-30 (Tony, 18:35; L-509, obsolete code): four comments
    # on Io, Europa, Ganymede and Callisto, "instead of 501 use 59901?" and
    # its like for 502 to 504. JPL's Lookup, asked that day, knows no body
    # 59901 to 59904, so they asked about nothing.
    # Source: NASA, "Metis - NASA Science",
    # https://science.nasa.gov/jupiter/jupiter-moons/metis/ (last updated
    # Nov 04, 2024; read 2026-11-30): "Metis and Adrastea also orbit inside
    # Jupiter's main ring and are undoubtedly the source of the material
    # for this ring."
    # Source: NASA, "Adrastea - NASA Science",
    # https://science.nasa.gov/jupiter/jupiter-moons/adrastea/ (last
    # updated Nov 04, 2024; read 2026-11-30): "Adrastea was discovered in
    # July 1979 by the Voyager science team."
    # Source: NASA, "Amalthea - NASA Science",
    # https://science.nasa.gov/jupiter/jupiter-moons/amalthea/ (last
    # updated Nov 04, 2024; read 2026-11-30): "Amalthea and the moon Thebe
    # provide the material for the Gossamer ring."
    # Source: NASA, "Thebe - NASA Science",
    # https://science.nasa.gov/jupiter/jupiter-moons/thebe/ (last updated
    # Jan 25, 2024; read 2026-11-30): "Thebe was discovered in 1980 by the
    # Voyager science team from images taken by Voyager 1."
    # Source: NASA, "Io - NASA Science",
    # https://science.nasa.gov/jupiter/jupiter-moons/io/ (last updated
    # Jun 25, 2025; read 2026-11-30): "Only slightly larger than Earth's
    # Moon, Io is about one-quarter the diameter of Earth itself."
    # Source: NASA, "Europa - NASA Science",
    # https://science.nasa.gov/jupiter/jupiter-moons/europa/ (last updated
    # Nov 25, 2026; read 2026-11-30): "NASA's Juno spacecraft is orbiting
    # Jupiter, and has made close flybys of Europa." (It dates when Juno's
    # mission ends; said to Tony before he picked it.)
    # Source: NASA, "Ganymede - NASA Science",
    # https://science.nasa.gov/jupiter/jupiter-moons/ganymede/ (last
    # updated Apr 25, 2025; read 2026-11-30): "There is evidence Ganymede
    # has a tenuous oxygen atmosphere."
    # Source: NASA, "Callisto - NASA Science",
    # https://science.nasa.gov/jupiter/jupiter-moons/callisto/ (last
    # updated Sep 28, 2026; read 2026-11-30): "Callisto is Jupiter's second
    # largest moon and the third largest moon in our solar system."

# Jupiter's Inner Ring Moons (Amalthea Group)
    {'name': 'Metis', 'key': 'metis', 'id': '516', 'horizons_name': 'Metis', 'var_name': 'metis_var', 'color_key': 'Metis', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 516. NASA: "Metis and Adrastea also orbit inside Jupiter\'s main ring and are undoubtedly the source of the material for this ring."',
     'mission_url': 'https://science.nasa.gov/jupiter/jupiter-moons/metis/'},

    {'name': 'Adrastea', 'key': 'adrastea', 'id': '515', 'horizons_name': 'Adrastea', 'var_name': 'adrastea_var', 'color_key': 'Adrastea', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 515. NASA: "Adrastea was discovered in July 1979 by the Voyager science team."',
     'mission_url': 'https://science.nasa.gov/jupiter/jupiter-moons/adrastea/'},

    {'name': 'Amalthea', 'key': 'amalthea', 'id': '505', 'horizons_name': 'Amalthea', 'var_name': 'amalthea_var', 'color_key': 'Amalthea', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 505. NASA: "Amalthea and the moon Thebe provide the material for the Gossamer ring."',
     'mission_url': 'https://science.nasa.gov/jupiter/jupiter-moons/amalthea/'},

    {'name': 'Thebe', 'key': 'thebe', 'id': '514', 'horizons_name': 'Thebe', 'var_name': 'thebe_var', 'color_key': 'Thebe', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 514. NASA: "Thebe was discovered in 1980 by the Voyager science team from images taken by Voyager 1."',
     'mission_url': 'https://science.nasa.gov/jupiter/jupiter-moons/thebe/'},

    # Jupiter's Galilean Moons
    {'name': 'Io', 'key': 'io', 'id': '501', 'horizons_name': 'Io', 'var_name': 'io_var', 'color_key': 'Io', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 501. NASA: "Only slightly larger than Earth\'s Moon, Io is about one-quarter the diameter of Earth itself."',
     'mission_url': 'https://science.nasa.gov/jupiter/jupiter-moons/io/'},

    {'name': 'Europa', 'key': 'europa', 'id': '502', 'horizons_name': 'Europa', 'var_name': 'europa_var', 'color_key': 'Europa', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 502. NASA: "NASA\'s Juno spacecraft is orbiting Jupiter, and has made close flybys of Europa."',
     'mission_url': 'https://science.nasa.gov/jupiter/jupiter-moons/europa/'},

    {'name': 'Ganymede', 'key': 'ganymede', 'id': '503', 'horizons_name': 'Ganymede', 'var_name': 'ganymede_var', 'color_key': 'Ganymede', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 503. NASA: "There is evidence Ganymede has a tenuous oxygen atmosphere."',
     'mission_url': 'https://science.nasa.gov/jupiter/jupiter-moons/ganymede/'},

    {'name': 'Callisto', 'key': 'callisto', 'id': '504', 'horizons_name': 'Callisto', 'var_name': 'callisto_var', 'color_key': 'Callisto', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 504. NASA: "Callisto is Jupiter\'s second largest moon and the third largest moon in our solar system."',
     'mission_url': 'https://science.nasa.gov/jupiter/jupiter-moons/callisto/'},

    # L-558: Saturn's twelve keyed 2026-12-03 for the website's Saturn fold
    # (slugs 'pan', 'prometheus', 'pandora', 'mimas', 'enceladus',
    # 'tethys', 'dione', 'rhea', 'titan', 'hyperion', 'iapetus', 'phoebe'),
    # as Jupiter's eight were. Tony's rulings: all twelve ("A", Dec 3);
    # documentation/DESIGN_L558_saturn_fold_20261203.md, sections 2 to 4.
    # The measure: documentation/worksheets/
    # measure_L558_saturn_moons_slip_20261203.json. Daphnis is not keyed
    # (JPL's answer for it ends in 2018; L-549) and is left as it was.
    # horizons_name read live 2026-12-03 from JPL's Lookup: in the
    # major-body index 618, 616, 617 and 601 to 609 are "Pan",
    # "Prometheus", "Pandora", "Mimas", "Enceladus", "Tethys", "Dione",
    # "Rhea", "Titan", "Hyperion", "Iapetus" and "Phoebe", each one natural
    # satellite with that SPKID; the same Lookup also answers the asteroids
    # 4450 Pan, 1809 Prometheus, 55 Pandora, 106 Dione and 577 Rhea
    # (SPKIDs 20004450 and so on). Horizons serves Mimas to Phoebe from
    # "sat441l" and Pan, Prometheus and Pandora from "sat415_merged_DE437"
    # (each answer's "source:", read the same day).
    # The sentences, Tony's rulings of 2026-12-03 (the design record,
    # section 2, item 6, and section 4): NASA's own words in the
    # NASA: "..." form, each with the moon's own NASA page as the link,
    # re-read word for word at each page 2026-12-03; curly apostrophes and
    # quotation marks made plain, the em dash written " -- ". The typed
    # "Saturn orbital period" lines came out: the periods are JPL's,
    # fetched around Saturn (period_fetch.py, '@699'). Phoebe's line also
    # lost "Retrograde." and "Retrograde (left-handed) orbit.", typed with
    # no source; its period, measured once around, is the evidence.
    # Source: NASA, "Pan - NASA Science",
    # https://science.nasa.gov/saturn/moons/pan/ (last updated Nov 03, 2024;
    # read 2026-12-03): "Pan creates stripes, called "wakes," in the ring
    # material on either side of it."
    # Source: NASA, "Prometheus - NASA Science",
    # https://science.nasa.gov/saturn/moons/prometheus/ (last updated Nov
    # 03, 2024; read 2026-12-03): "Prometheus acts as a shepherding moon,
    # constraining the extent of the inner edge of Saturn's F Ring."
    # Source: NASA, "Pandora - NASA Science",
    # https://science.nasa.gov/saturn/moons/pandora/ (last updated Nov 03,
    # 2024; read 2026-12-03): "Pandora is interesting because it tends to
    # disrupt the F ring, while Prometheus helps to keep the primary ring in
    # place."
    # Source: NASA, "Mimas - NASA Science",
    # https://science.nasa.gov/saturn/moons/mimas/ (last updated May 07,
    # 2025; read 2026-12-03): "Crater-covered Mimas is the smallest and
    # innermost of Saturn's major moons."
    # Source: NASA, "Enceladus - NASA Science",
    # https://science.nasa.gov/saturn/moons/enceladus/ (last updated Nov 04,
    # 2024; read 2026-12-03): "Saturn's moon Enceladus is a small, icy world
    # that has geyser-like jets spewing water vapor and ice particles into
    # space."
    # Source: NASA, "Tethys - NASA Science",
    # https://science.nasa.gov/saturn/moons/tethys/ (last updated Nov 03,
    # 2024; read 2026-12-03): "Tethys has gravitationally locked two smaller
    # moons into its own subsystem -- Telesto and Calypso."
    # Source: NASA, "Dione - NASA Science",
    # https://science.nasa.gov/saturn/moons/dione/ (last updated Nov 03,
    # 2024; read 2026-12-03): "Very fine ice powder (equivalent to smoke)
    # from Saturn's E-ring constantly bombards Dione."
    # Source: NASA, "Rhea - NASA Science",
    # https://science.nasa.gov/saturn/moons/rhea/ (last updated Nov 03,
    # 2024; read 2026-12-03): "Rhea appeared as a tiny dot to astronomers
    # until the Voyager (1 and 2) encounters in 1980 and 1981."
    # Source: NASA, "Titan" (the page's title),
    # https://science.nasa.gov/saturn/moons/titan/ (last updated Apr 28,
    # 2025; read 2026-12-03): "Titan is the only place besides Earth known
    # to have liquids on its surface."
    # Source: NASA, "Hyperion - NASA Science",
    # https://science.nasa.gov/saturn/moons/hyperion/ (last updated Nov 03,
    # 2024; read 2026-12-03): "Hyperion rotates chaotically, tumbling
    # unpredictably through space as it orbits Saturn."
    # Source: NASA, "Iapetus - NASA Science",
    # https://science.nasa.gov/saturn/moons/iapetus/ (last updated Nov 03,
    # 2024; read 2026-12-03): "Iapetus may be sweeping up particles from the
    # more-distant dark moon, Phoebe."
    # Source: NASA, "Phoebe - NASA Science",
    # https://science.nasa.gov/saturn/moons/phoebe/ (last updated Nov 03,
    # 2024; read 2026-12-03): "Some scientists think Phoebe could be a
    # captured Centaur." And the gloss for "Centaur", the page's next
    # sentence, read there the same day (Tony's ruling of 2026-12-03,
    # "Yes"; the design record's item 6 asked for one, sourced):
    # "Centaurs are believed to be Kuiper Belt bodies that migrated into
    # the inner solar system."

    # Saturn's Major Moons

    {'name': 'Pan', 'key': 'pan', 'id': '618', 'horizons_name': 'Pan', 'var_name': 'pan_var', 'color_key': 'Pan', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 618. NASA: "Pan creates stripes, called "wakes," in the ring material on either side of it."',
     'mission_url': 'https://science.nasa.gov/saturn/moons/pan/'},

    {'name': 'Daphnis', 'id': '635', 'var_name': 'daphnis_var', 'color_key': 'Daphnis', 'symbol': 'circle', 'object_type': 'satellite', 
     'id_type': 'majorbody', 
     'center_dates': (datetime(1990, 6, 15), datetime(2018, 1, 17)),
     'mission_info': 'Horizons: 635. Saturn orbital period: 0.58 Earth days. No Horizons ephemeris after 1-16-2018.', 
     'mission_url': 'https://science.nasa.gov/saturn/moons/daphnis/'},

    {'name': 'Prometheus', 'key': 'prometheus', 'id': '616', 'horizons_name': 'Prometheus', 'var_name': 'prometheus_var', 'color_key': 'Prometheus', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 616. NASA: "Prometheus acts as a shepherding moon, constraining the extent of the inner edge of Saturn\'s F Ring."',
     'mission_url': 'https://science.nasa.gov/saturn/moons/prometheus/'},

    {'name': 'Pandora', 'key': 'pandora', 'id': '617', 'horizons_name': 'Pandora', 'var_name': 'pandora_var', 'color_key': 'Pandora', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 617. NASA: "Pandora is interesting because it tends to disrupt the F ring, while Prometheus helps to keep the primary ring in place."',
     'mission_url': 'https://science.nasa.gov/saturn/moons/pandora/'},

    {'name': 'Mimas', 'key': 'mimas', 'id': '601', 'horizons_name': 'Mimas', 'var_name': 'mimas_var', 'color_key': 'Mimas', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 601. NASA: "Crater-covered Mimas is the smallest and innermost of Saturn\'s major moons."',
     'mission_url': 'https://science.nasa.gov/saturn/moons/mimas/'},

    {'name': 'Enceladus', 'key': 'enceladus', 'id': '602', 'horizons_name': 'Enceladus', 'var_name': 'enceladus_var', 'color_key': 'Enceladus', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 602. NASA: "Saturn\'s moon Enceladus is a small, icy world that has geyser-like jets spewing water vapor and ice particles into space."',
     'mission_url': 'https://science.nasa.gov/saturn/moons/enceladus/'},

    {'name': 'Tethys', 'key': 'tethys', 'id': '603', 'horizons_name': 'Tethys', 'var_name': 'tethys_var', 'color_key': 'Tethys', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 603. NASA: "Tethys has gravitationally locked two smaller moons into its own subsystem -- Telesto and Calypso."',
     'mission_url': 'https://science.nasa.gov/saturn/moons/tethys/'},

    {'name': 'Dione', 'key': 'dione', 'id': '604', 'horizons_name': 'Dione', 'var_name': 'dione_var', 'color_key': 'Dione', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 604. NASA: "Very fine ice powder (equivalent to smoke) from Saturn\'s E-ring constantly bombards Dione."',
     'mission_url': 'https://science.nasa.gov/saturn/moons/dione/'},

    {'name': 'Rhea', 'key': 'rhea', 'id': '605', 'horizons_name': 'Rhea', 'var_name': 'rhea_var', 'color_key': 'Rhea', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 605. NASA: "Rhea appeared as a tiny dot to astronomers until the Voyager (1 and 2) encounters in 1980 and 1981."',
     'mission_url': 'https://science.nasa.gov/saturn/moons/rhea/'},

    {'name': 'Titan', 'key': 'titan', 'id': '606', 'horizons_name': 'Titan', 'var_name': 'titan_var', 'color_key': 'Titan', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 606. NASA: "Titan is the only place besides Earth known to have liquids on its surface."',
     'mission_url': 'https://science.nasa.gov/saturn/moons/titan/'},

    {'name': 'Hyperion', 'key': 'hyperion', 'id': '607', 'horizons_name': 'Hyperion', 'var_name': 'hyperion_var', 'color_key': 'Hyperion', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 607. NASA: "Hyperion rotates chaotically, tumbling unpredictably through space as it orbits Saturn."',
     'mission_url': 'https://science.nasa.gov/saturn/moons/hyperion/'},

    {'name': 'Iapetus', 'key': 'iapetus', 'id': '608', 'horizons_name': 'Iapetus', 'var_name': 'iapetus_var', 'color_key': 'Iapetus', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 608. NASA: "Iapetus may be sweeping up particles from the more-distant dark moon, Phoebe."',
     'mission_url': 'https://science.nasa.gov/saturn/moons/iapetus/'},

    {'name': 'Phoebe', 'key': 'phoebe', 'id': '609', 'horizons_name': 'Phoebe', 'var_name': 'phoebe_var', 'color_key': 'Phoebe', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 609. NASA: "Some scientists think Phoebe could be a captured Centaur. Centaurs are believed to be Kuiper Belt bodies that migrated into the inner solar system."',
     'mission_url': 'https://science.nasa.gov/saturn/moons/phoebe/'},

    # L-558: Uranus's seven keyed 2026-12-05 for the website's Uranus fold
    # (slugs 'portia', 'mab', 'miranda', 'ariel', 'umbriel', 'titania',
    # 'oberon'), as Saturn's twelve were, and set nearest Uranus first.
    # Tony's rulings: all seven (Dec 5);
    # documentation/DESIGN_L558_uranus_fold_20261205.md, sections 2 to 4.
    # The measure: documentation/worksheets/
    # measure_L558_uranus_moons_slip_20261205.json.
    # horizons_name read live 2026-12-05 from JPL's Lookup: in the
    # major-body index 712, 726 and 701 to 705 are "Portia", "Mab",
    # "Miranda", "Ariel", "Umbriel", "Titania" and "Oberon", each one
    # natural satellite with that SPKID; the same Lookup also answers the
    # asteroid 593 Titania (SPKID 20000593). Horizons serves all seven
    # from "ura184_merged" (each answer's "source:", read the same day).
    # The sentences: NASA's own words in the NASA: "..." form, as Saturn's
    # (Tony's rulings of 2026-12-03), each with the moon's own NASA page as
    # the link, re-read word for word at each page 2026-12-05; curly
    # apostrophes made plain. The pick, this fold's, for Tony's look: the
    # first sentence of the page's "Overview"; Ariel's opens with a
    # sentence about all the larger moons together, so its first sentence
    # about Ariel alone is taken. Miranda's and Portia's are Tony's own
    # picks from the sentences on their pages, put to him after his look
    # (Dec 5: "Sentences C and B"; the fold's design record, section 5).
    # The typed "Uranus orbital period" lines
    # came out: the periods are JPL's, fetched around Uranus
    # (period_fetch.py, '@799'). Each page's date is its metadata's
    # "dateModified"; the pages print none.
    # Source: NASA, "Portia - NASA Science",
    # https://science.nasa.gov/uranus/moons/portia/ (modified 2024-11-03;
    # read 2026-12-05): "It is known that Portia has a diameter of 140 km,
    # making it one of the largest of Uranus' lesser satellites."
    # Source: NASA, "Mab - NASA Science",
    # https://science.nasa.gov/uranus/moons/mab/ (modified 2024-11-03;
    # read 2026-12-05): "Mab is a small, inner moon of Uranus."
    # Source: NASA, "Miranda - NASA Science",
    # https://science.nasa.gov/uranus/moons/miranda/ (modified 2026-09-21;
    # read 2026-12-05): "Miranda's giant fault canyons are as much as 12
    # times as deep as the Grand Canyon."
    # Source: NASA, "Ariel - NASA Science",
    # https://science.nasa.gov/uranus/moons/ariel/ (modified 2024-11-03;
    # read 2026-12-05): "Ariel's surface appears to be the youngest of all
    # the moons of Uranus."
    # Source: NASA, "Umbriel - NASA Science",
    # https://science.nasa.gov/uranus/moons/umbriel/ (modified 2024-11-03;
    # read 2026-12-05): "Umbriel is the darkest of Uranus' largest moons."
    # Source: NASA, "Titania - NASA Science",
    # https://science.nasa.gov/uranus/moons/titania/ (modified 2026-09-21;
    # read 2026-12-05): "Titania is Uranus' largest moon."
    # Source: NASA, "Oberon - NASA Science",
    # https://science.nasa.gov/uranus/moons/oberon/ (modified 2026-09-21;
    # read 2026-12-05): "Oberon is the second largest moon of Uranus."

    # Uranus's Major Moons

    {'name': 'Portia', 'key': 'portia', 'id': '712', 'horizons_name': 'Portia', 'var_name': 'portia_var', 'color_key': 'Portia', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 712. NASA: "It is known that Portia has a diameter of 140 km, making it one of the largest of Uranus\' lesser satellites."',
     'mission_url': 'https://science.nasa.gov/uranus/moons/portia/'},

    {'name': 'Mab', 'key': 'mab', 'id': '726', 'horizons_name': 'Mab', 'var_name': 'mab_var', 'color_key': 'Mab', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'center_refused': JPL_CENTER_FAULT,
     'mission_info': 'Horizons: 726. NASA: "Mab is a small, inner moon of Uranus."',
     'mission_url': 'https://science.nasa.gov/uranus/moons/mab/'},

    {'name': 'Miranda', 'key': 'miranda', 'id': '705', 'horizons_name': 'Miranda', 'var_name': 'miranda_var', 'color_key': 'Miranda', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 705. NASA: "Miranda\'s giant fault canyons are as much as 12 times as deep as the Grand Canyon."',
     'mission_url': 'https://science.nasa.gov/uranus/moons/miranda/'},

    {'name': 'Ariel', 'key': 'ariel', 'id': '701', 'horizons_name': 'Ariel', 'var_name': 'ariel_var', 'color_key': 'Ariel', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 701. NASA: "Ariel\'s surface appears to be the youngest of all the moons of Uranus."',
     'mission_url': 'https://science.nasa.gov/uranus/moons/ariel/'},

    {'name': 'Umbriel', 'key': 'umbriel', 'id': '702', 'horizons_name': 'Umbriel', 'var_name': 'umbriel_var', 'color_key': 'Umbriel', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 702. NASA: "Umbriel is the darkest of Uranus\' largest moons."',
     'mission_url': 'https://science.nasa.gov/uranus/moons/umbriel/'},

    {'name': 'Titania', 'key': 'titania', 'id': '703', 'horizons_name': 'Titania', 'var_name': 'titania_var', 'color_key': 'Titania', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 703. NASA: "Titania is Uranus\' largest moon."',
     'mission_url': 'https://science.nasa.gov/uranus/moons/titania/'},

    {'name': 'Oberon', 'key': 'oberon', 'id': '704', 'horizons_name': 'Oberon', 'var_name': 'oberon_var', 'color_key': 'Oberon', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 704. NASA: "Oberon is the second largest moon of Uranus."',
     'mission_url': 'https://science.nasa.gov/uranus/moons/oberon/'},

    # L-558: Neptune's six keyed 2026-12-06 for the website's Neptune fold
    # (slugs 'despina', 'galatea', 'larissa', 'proteus', 'triton',
    # 'nereid'), as Uranus's seven were, and set nearest Neptune first.
    # Proteus, Larissa and Nereid are new to the orrery. Tony's ruling: all
    # six (Dec 6, 10:14); documentation/DESIGN_L558_neptune_fold_20261206.md.
    # The measure: documentation/worksheets/
    # measure_L558_neptune_moons_slip_20261206.json.
    # horizons_name read live 2026-12-06 from JPL's Lookup: in the
    # major-body index 805, 806, 807, 808, 801 and 802 are "Despina",
    # "Galatea", "Larissa", "Proteus", "Triton" and "Nereid", each with
    # that SPKID. Horizons serves all six from "nep098_merged" (each
    # answer's "source:", read the same day; documentation/worksheets/
    # measure_L558_moon_solutions_survey_neptune_20261206.json).
    # The sentences: NASA's own words in the NASA: "..." form, as Uranus's,
    # each with the moon's own NASA page as the link, read word for word at
    # each page 2026-12-06. The pick, this fold's, for Tony's look: the
    # first sentence of the page's second "Overview" (its text; the first
    # is the page's menu), with three exceptions. Triton's first sentence
    # says "Triton is the largest of Neptune's 13 moons."; NASA's Neptune
    # moons page, modified 2026-09-21, says "All but two of Neptune's 16
    # moons have been named.", and its second sentence is about the
    # retrograde orbit, which retrograde.py's sentence says; so its next
    # paragraph's first sentence is taken. Despina's and Larissa's first
    # sentences name Neptune's ring system, and no moon's box mentions
    # rings in this fold (Tony's ruling of Dec 6, 10:18, "B": the rings
    # are a fold of their own); Larissa's second sentence is taken, and
    # Despina's third (its second gives a typed period and the direction
    # the rule already says). The typed "Neptune orbital period" lines
    # came out: the periods are JPL's, fetched around Neptune
    # (period_fetch.py, '@899'). Each page's date is its metadata's
    # "dateModified"; the pages print none.
    # Source: NASA, "Despina - NASA Science",
    # https://science.nasa.gov/neptune/moons/despina/ (modified 2024-11-03;
    # read 2026-12-06): "Despina remains close to Neptune's equatorial
    # plane."
    # Source: NASA, "Galatea - NASA Science",
    # https://science.nasa.gov/neptune/moons/galatea/ (modified 2024-11-03;
    # read 2026-12-06): "Galatea is another of Neptune's tiny moons."
    # Source: NASA, "Larissa - NASA Science",
    # https://science.nasa.gov/neptune/moons/larissa/ (modified 2024-11-03;
    # read 2026-12-06): "Like Despina and Galatea, Larissa is irregularly
    # shaped and heavily cratered."
    # Source: NASA, "Proteus - NASA Science",
    # https://science.nasa.gov/neptune/moons/proteus/ (modified 2024-11-03;
    # read 2026-12-06): "Proteus is one of the largest of Neptune's known
    # moons, although it is not as big as Triton."
    # Source: NASA, "Triton - NASA Science",
    # https://science.nasa.gov/neptune/moons/triton/ (modified 2024-11-03;
    # read 2026-12-06): "Scientists think Triton is a Kuiper Belt Object
    # captured by Neptune's gravity millions of years ago."
    # Source: NASA, "Nereid - NASA Science",
    # https://science.nasa.gov/neptune/moons/nereid/ (modified 2024-11-03;
    # read 2026-12-06): "Nereid is one of the outermost of Neptune's known
    # moons and is among the largest."
    # Ref: https://science.nasa.gov/neptune/moons/ (modified 2026-09-21;
    # read 2026-12-06): "All but two of Neptune's 16 moons have been named."

    # Neptune's Major Moons

    {'name': 'Despina', 'key': 'despina', 'id': '805', 'horizons_name': 'Despina', 'var_name': 'despina_var', 'color_key': 'Despina', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 805. NASA: "Despina remains close to Neptune\'s equatorial plane."',
     'mission_url': 'https://science.nasa.gov/neptune/moons/despina/'},

    {'name': 'Galatea', 'key': 'galatea', 'id': '806', 'horizons_name': 'Galatea', 'var_name': 'galatea_var', 'color_key': 'Galatea', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 806. NASA: "Galatea is another of Neptune\'s tiny moons."',
     'mission_url': 'https://science.nasa.gov/neptune/moons/galatea/'},

    {'name': 'Larissa', 'key': 'larissa', 'id': '807', 'horizons_name': 'Larissa', 'var_name': 'larissa_var', 'color_key': 'Larissa', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 807. NASA: "Like Despina and Galatea, Larissa is irregularly shaped and heavily cratered."',
     'mission_url': 'https://science.nasa.gov/neptune/moons/larissa/'},

    {'name': 'Proteus', 'key': 'proteus', 'id': '808', 'horizons_name': 'Proteus', 'var_name': 'proteus_var', 'color_key': 'Proteus', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 808. NASA: "Proteus is one of the largest of Neptune\'s known moons, although it is not as big as Triton."',
     'mission_url': 'https://science.nasa.gov/neptune/moons/proteus/'},

    {'name': 'Triton', 'key': 'triton', 'id': '801', 'horizons_name': 'Triton', 'var_name': 'triton_var', 'color_key': 'Triton', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 801. NASA: "Scientists think Triton is a Kuiper Belt Object captured by Neptune\'s gravity millions of years ago."',
     'mission_url': 'https://science.nasa.gov/neptune/moons/triton/'},

    {'name': 'Nereid', 'key': 'nereid', 'id': '802', 'horizons_name': 'Nereid', 'var_name': 'nereid_var', 'color_key': 'Nereid', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'mission_info': 'Horizons: 802. NASA: "Nereid is one of the outermost of Neptune\'s known moons and is among the largest."',
     'mission_url': 'https://science.nasa.gov/neptune/moons/nereid/'},

    # Pluto's moons (L-558, Pluto's fold, Dec 7, 2026): keyed, each with
    # NASA's sentence from its page's own summary, read 2026-12-07, in place
    # of the typed period; their periods are fetched and measured around
    # the centre of mass of Pluto and Charon. Charon carries ruling 5's
    # center-of-mass words, as Pluto does.
    {'name': 'Charon', 'key': 'charon', 'id': '901', 'horizons_name': 'Charon', 'var_name': 'charon_var', 'color_key': 'Charon', 'symbol': 'circle', 'object_type': 'satellite', 
     'id_type': 'majorbody', 
     'mission_info': 'Horizons: 901. NASA: "Charon is the largest of Pluto\'s five moons." Pluto and Charon are a double system. They circle each other around a point between them, their center of mass (barycenter), shown as a white square.',
     'mission_url': 'https://science.nasa.gov/dwarf-planets/pluto/moons/charon/'},

    {'name': 'Styx', 'key': 'styx', 'id': '905', 'horizons_name': 'Styx', 'var_name': 'styx_var', 'color_key': 'Styx', 'symbol': 'circle', 'object_type': 'satellite', 
     'id_type': 'majorbody', 
     'center_refused': JPL_CENTER_FAULT,
     'mission_info': 'Horizons: 905. NASA: "Styx was discovered on June 26, 2012 by a large team led by Mark Showalter using the Hubble Space Telescope."',
     'mission_url': 'https://science.nasa.gov/dwarf-planets/pluto/moons/styx/'},     

    {'name': 'Nix', 'key': 'nix', 'id': '902', 'horizons_name': 'Nix', 'var_name': 'nix_var', 'color_key': 'Nix', 'symbol': 'circle', 'object_type': 'satellite', 
     'id_type': 'majorbody', 
     'mission_info': 'Horizons: 902. NASA: "Nix is the inner of the two moons discovered orbiting Pluto in 2005."',
     'mission_url': 'https://science.nasa.gov/dwarf-planets/pluto/moons/nix/'},

    {'name': 'Kerberos', 'key': 'kerberos', 'id': '904', 'horizons_name': 'Kerberos', 'var_name': 'kerberos_var', 'color_key': 'Kerberos', 'symbol': 'circle', 'object_type': 'satellite', 
     'id_type': 'majorbody', 
     'mission_info': 'Horizons: 904. NASA: "Kerberos was discovered on June 28, 2011 by a large team led by Mark Showalter using the Hubble Space Telescope."',
     'mission_url': 'https://science.nasa.gov/dwarf-planets/pluto/moons/kerberos/'},

    {'name': 'Hydra', 'key': 'hydra', 'id': '903', 'horizons_name': 'Hydra', 'var_name': 'hydra_var', 'color_key': 'Hydra', 'symbol': 'circle', 'object_type': 'satellite', 
     'id_type': 'majorbody', 
     'mission_info': 'Horizons: 903. NASA: "Hydra is the outer of the two moons discovered orbiting Pluto in 2005."',
     'mission_url': 'https://science.nasa.gov/dwarf-planets/pluto/moons/hydra/'},

    # Eris's Moon
#    {'name': 'Dysnomia', 'id': '120136199', 'var_name': 'dysnomia_var', 'color_key': 'Dysnomia', 'symbol': 'circle', 'object_type': 'satellite', 
#     'id_type': 'majorbody', 
#     'mission_info': 'Eris orbital period: 15.79 Earth days.', 
#     'mission_url': 'https://science.nasa.gov/resource/hubble-view-of-eris-and-dysnomia/'},

    # Eris's Moon
    {'name': 'Dysnomia', 'id': '120136199', 'var_name': 'dysnomia_var', 'color_key': 'Dysnomia', 'symbol': 'circle', 'object_type': 'satellite', 
     'id_type': 'majorbody',
     'center_id': '120136199',  # Dysnomia body center (following 120XXXXXX pattern)
     'mission_info': 'Eris\'s moon. Period: 15.79 days. Both tidally locked. Diameter ~700 km.', 
     'mission_url': 'https://science.nasa.gov/resource/hubble-view-of-eris-and-dysnomia/'},

    # Gonggong's Moon
    {'name': 'Xiangliu', 'id': '120225088', 'var_name': 'xiangliu_var', 'color_key': 'Xiangliu', 'symbol': 'circle', 'object_type': 'satellite',
     'id_type': 'majorbody',
     'center_id': '120225088',  # Xiangliu body center (following 120XXXXXX pattern)
     'center_refused': NO_SUCH_CENTER,
     'mission_info': 'Gonggong\'s moon. Period: 25.22 days. Diameter ~100 km.', 
     'mission_url': 'https://en.wikipedia.org/wiki/Xiangliu_(moon)'},

    # Orcus's Moon
    {'name': 'Vanth', 'id': '120090482', 'var_name': 'vanth_var', 'color_key': 'Van', 'symbol': 'circle', 'object_type': 'satellite', 
     'id_type': 'majorbody',
     'center_id': '120090482',  # Vanth body center (following 120XXXXXX pattern)
     'mission_info': 'Orcus\'s moon. Period: 9.54 days. Diameter ~440 km. Highest mass ratio (~16%) of any known binary system.', 
     'mission_url': 'https://en.wikipedia.org/wiki/Vanth_(moon)'},

    # Quaoar's Moon
    {'name': 'Weywot', 'id': '120050000', 'var_name': 'weywot_var', 'color_key': 'Weywot', 'symbol': 'circle', 'object_type': 'satellite', 
     'id_type': 'majorbody',
     'center_id': '120050000',  # Weywot body center (following 120XXXXXX pattern)
     'mission_info': 'Quaoar\'s moon. Period: 12.44 days. Diameter ~170 km.', 
     'mission_url': 'https://en.wikipedia.org/wiki/Weywot'},    

    # Haumea's Moons
    {'name': "Hi'iaka", 'id': '120136108', 'var_name': 'hiiaka_var', 'color_key': "Hi'iaka", 'symbol': 'circle', 'object_type': 'satellite', 
     'id_type': 'majorbody',
     'center_id': '120136108',  # Hi'iaka body center (following 120XXXXXX pattern)
     'center_refused': NO_SUCH_CENTER,
     'mission_info': 'Haumea\'s outer moon. Period: 49 days. Diameter ~310 km. Named for Hawaiian goddess of childbirth.', 
     'mission_url': 'https://science.nasa.gov/dwarf-planets/haumea/'},

    {'name': 'Namaka', 'id': '220136108', 'var_name': 'namaka_var', 'color_key': 'Namaka', 'symbol': 'circle', 'object_type': 'satellite', 
     'id_type': 'majorbody',
     'center_id': '220136108',  # Namaka body center (220XXXXXX pattern for second moon)
     'center_refused': NO_SUCH_CENTER,
     'mission_info': 'Haumea\'s inner moon. Period: 18 days. Diameter ~170 km. Eccentric orbit perturbed by Hi\'iaka.', 
     'mission_url': 'https://science.nasa.gov/dwarf-planets/haumea/'},

    # Makemake's Moon
    {'name': 'MK2', 'id': '120136472', 'var_name': 'mk2_var', 'color_key': 'MK2', 'symbol': 'circle', 'object_type': 'satellite', 
     'id_type': 'majorbody', 
     'center_refused': NO_SUCH_CENTER,
     'mission_info': 'Makemake\'s moon (S/2015 (136472) 1). Discovered 2015 by Hubble. Period: 18.023 days. Distance: ~22,250 km. Orbit edge-on to Earth.<br>' 
     'Very dark surface (~4% reflectivity), diameter ~175 km. No JPL ephemeris available - orbit from 2025 Hubble analysis.', 
     'mission_url': 'https://science.nasa.gov/dwarf-planets/makemake/'},

# ============== EXOPLANET SYSTEMS ==============
    
    # TRAPPIST-1 System (40.5 light-years)
    {'name': 'TRAPPIST-1', 'id': 'trappist1_star', 'var_name': 'trappist1_star_var',
     'color': 'rgba(0,0,0,0)', 'symbol': 'circle', 'object_type': 'exo_host_star',
     'id_type': 'host_star', 'system_id': 'trappist1',
     'mission_info': 'M8V red dwarf at 40.5 light-years hosting 7 Earth-sized planets, 3 in habitable zone.',
     'mission_url': 'https://exoplanets.nasa.gov/trappist1/'},
    
    {'name': 'TRAPPIST-1 b', 'id': 'trappist1b', 'var_name': 'trappist1b_var',
     'color': 'lightblue', 'symbol': 'circle', 'object_type': 'exoplanet',
     'id_type': 'exoplanet', 'system_id': 'trappist1',
     'semi_major_axis_au': 0.01154, 'period_days': 1.51087,
     'in_habitable_zone': False,
     'mission_info': 'Innermost planet, 1.5 day period. Too hot for liquid water (400 K).',
     'mission_url': 'https://exoplanets.nasa.gov/exoplanet-catalog/7913/trappist-1-b/'},
    
    {'name': 'TRAPPIST-1 c', 'id': 'trappist1c', 'var_name': 'trappist1c_var',
     'color': 'lightblue', 'symbol': 'circle', 'object_type': 'exoplanet',
     'id_type': 'exoplanet', 'system_id': 'trappist1',
     'semi_major_axis_au': 0.01580, 'period_days': 2.42182,
     'in_habitable_zone': False,
     'mission_info': '2.4 day period. JWST observations show no significant atmosphere.',
     'mission_url': 'https://exoplanets.nasa.gov/exoplanet-catalog/7914/trappist-1-c/'},
    
    {'name': 'TRAPPIST-1 d', 'id': 'trappist1d', 'var_name': 'trappist1d_var',
     'color': 'green', 'symbol': 'circle', 'object_type': 'exoplanet',
     'id_type': 'exoplanet', 'system_id': 'trappist1',
     'semi_major_axis_au': 0.02227, 'period_days': 4.04961,
     'in_habitable_zone': True,
     'mission_info': '* IN HABITABLE ZONE * Inner edge, 4.0 day period. May have water.',
     'mission_url': 'https://exoplanets.nasa.gov/exoplanet-catalog/7915/trappist-1-d/'},
    
    {'name': 'TRAPPIST-1 e', 'id': 'trappist1e', 'var_name': 'trappist1e_var',
     'color': 'green', 'symbol': 'circle', 'object_type': 'exoplanet',
     'id_type': 'exoplanet', 'system_id': 'trappist1',
     'semi_major_axis_au': 0.02925, 'period_days': 6.09965,
     'in_habitable_zone': True,
     'mission_info': '* IN HABITABLE ZONE * PRIME CANDIDATE! Most likely to have liquid water. 6.1 day period.',
     'mission_url': 'https://exoplanets.nasa.gov/exoplanet-catalog/7916/trappist-1-e/'},
    
    {'name': 'TRAPPIST-1 f', 'id': 'trappist1f', 'var_name': 'trappist1f_var',
     'color': 'green', 'symbol': 'circle', 'object_type': 'exoplanet',
     'id_type': 'exoplanet', 'system_id': 'trappist1',
     'semi_major_axis_au': 0.03849, 'period_days': 9.20669,
     'in_habitable_zone': True,
     'mission_info': '* IN HABITABLE ZONE * 9.2 day period. May have significant water content.',
     'mission_url': 'https://exoplanets.nasa.gov/exoplanet-catalog/7917/trappist-1-f/'},
    
    {'name': 'TRAPPIST-1 g', 'id': 'trappist1g', 'var_name': 'trappist1g_var',
     'color': 'green', 'symbol': 'circle', 'object_type': 'exoplanet',
     'id_type': 'exoplanet', 'system_id': 'trappist1',
     'semi_major_axis_au': 0.04683, 'period_days': 12.35294,
     'in_habitable_zone': True,
     'mission_info': '* IN HABITABLE ZONE * Outer edge, 12.4 day period. May have subsurface ocean.',
     'mission_url': 'https://exoplanets.nasa.gov/exoplanet-catalog/7918/trappist-1-g/'},
    
    {'name': 'TRAPPIST-1 h', 'id': 'trappist1h', 'var_name': 'trappist1h_var',
     'color': 'lightblue', 'symbol': 'circle', 'object_type': 'exoplanet',
     'id_type': 'exoplanet', 'system_id': 'trappist1',
     'semi_major_axis_au': 0.06189, 'period_days': 18.76712,
     'in_habitable_zone': False,
     'mission_info': 'Outermost planet, 18.8 day period. Too cold for liquid water (173 K).',
     'mission_url': 'https://exoplanets.nasa.gov/exoplanet-catalog/7919/trappist-1-h/'},
    
    # TOI-1338 System (1,292 light-years, Binary + Circumbinary)
    {'name': 'TOI-1338 A/B', 'id': 'toi1338_barycenter', 'var_name': 'toi1338_barycenter_var',
     'color': 'white', 'symbol': 'square-open', 'object_type': 'exo_barycenter',
     'id_type': 'barycenter', 'system_id': 'toi1338',
     'mission_info': 'Binary system barycenter (center of mass). Both stars orbit this point.',
     'mission_url': 'https://exoplanets.nasa.gov/news/1644/discovery-alert-first-planet-found-by-tess/'},
    
    {'name': 'TOI-1338 A (G-type)', 'id': 'toi1338_starA', 'var_name': 'toi1338_starA_var',
     'color': 'yellow', 'symbol': 'circle', 'object_type': 'exo_binary_star',
     'id_type': 'binary_star_a', 'system_id': 'toi1338',
     'mission_info': 'Primary star in binary system. G-type, 1.1 solar masses, like our Sun.',
     'mission_url': 'https://exoplanets.nasa.gov/news/1644/discovery-alert-first-planet-found-by-tess/'},
    
    {'name': 'TOI-1338 B (M-type)', 'id': 'toi1338_starB', 'var_name': 'toi1338_starB_var',
     'color': 'orange', 'symbol': 'circle', 'object_type': 'exo_binary_star',
     'id_type': 'binary_star_b', 'system_id': 'toi1338',
     'mission_info': 'Secondary star in binary. M-type red dwarf, 0.3 solar masses. Binary period: 14.6 days.',
     'mission_url': 'https://exoplanets.nasa.gov/news/1644/discovery-alert-first-planet-found-by-tess/'},
    
    {'name': 'TOI-1338 b', 'id': 'toi1338b', 'var_name': 'toi1338b_var',
     'color': 'lightblue', 'symbol': 'circle', 'object_type': 'exoplanet',
     'id_type': 'exoplanet', 'system_id': 'toi1338',
     'semi_major_axis_au': 0.4607, 'period_days': 95.196,
     'in_habitable_zone': False,
     'mission_info': 'Neptune-sized circumbinary planet. Discovered by Wolf Cukier (17-year-old TESS intern)!',
     'mission_url': 'https://exoplanets.nasa.gov/exoplanet-catalog/8452/toi-1338-b/'},
    
    {'name': 'TOI-1338 c', 'id': 'toi1338c', 'var_name': 'toi1338c_var',
     'color': 'lightblue', 'symbol': 'circle', 'object_type': 'exoplanet',
     'id_type': 'exoplanet', 'system_id': 'toi1338',
     'semi_major_axis_au': 0.76, 'period_days': 215.5,
     'in_habitable_zone': False,
     'mission_info': 'Jupiter-mass circumbinary planet. Confirmed 2023. Only second known multi-planet circumbinary system.',
     'mission_url': 'https://arxiv.org/abs/2305.16894'},
    
    # Proxima Centauri System (4.24 light-years - NEAREST!)
    {'name': 'Proxima Centauri', 'id': 'proxima_star', 'var_name': 'proxima_star_var',
     'color': 'rgba(0,0,0,0)', 'symbol': 'circle', 'object_type': 'exo_host_star',
     'id_type': 'host_star', 'system_id': 'proxima',
     'mission_info': 'NEAREST star to the Sun! M5.5V red dwarf at 4.24 light-years. Part of Alpha Centauri system.',
     'mission_url': 'https://exoplanets.nasa.gov/proxima-b/'},
    
    {'name': 'Proxima Centauri b', 'id': 'proximab', 'var_name': 'proximab_var',
     'color': 'green', 'symbol': 'circle', 'object_type': 'exoplanet',
     'id_type': 'exoplanet', 'system_id': 'proxima',
     'semi_major_axis_au': 0.04856, 'period_days': 11.18427,
     'in_habitable_zone': True,
     'mission_info': '* IN HABITABLE ZONE * NEAREST EXOPLANET! 11.2 day period. Stellar flares may challenge habitability.',
     'mission_url': 'https://exoplanets.nasa.gov/exoplanet-catalog/7167/proxima-centauri-b/'},
    
    {'name': 'Proxima Centauri d', 'id': 'proximad', 'var_name': 'proximad_var',
     'color': 'lightblue', 'symbol': 'circle', 'object_type': 'exoplanet',
     'id_type': 'exoplanet', 'system_id': 'proxima',
     'semi_major_axis_au': 0.029, 'period_days': 5.122,
     'in_habitable_zone': False,
     'mission_info': 'Sub-Earth mass planet (0.26 Mearth). Lightest planet detected by radial velocity method.',
     'mission_url': 'https://www.eso.org/public/news/eso2202/'},

]

# The width the three parts are wrapped at. Tony's screen shows about 33
# lines of a hover; 96 is the least width that brings the Pluto system's to
# 31 (L-596, Dec 22, 2026), and it stays under the 98 characters of
# orrery-coding-conventions, Hover Line Width. An entry laid out here carries
# it as 'mission_info_width', so format_detailed_hover_text, which wraps
# every other body's words at 80, does not wrap these again.
BODY_BOX_WIDTH = 96


# The width of the words an entry with 'words_first' prints at the top of its
# hover: a drawing setting, the one that breaks Gaspra's lines as Tony approved
# them (L-603, Jan 1, 2027).
WORDS_FIRST_WIDTH = 72


def split_opening(words):
    """('Horizons: <id>.', the rest) of an entry's words; the first is ''
    where they have no such opening."""
    words = words or ''
    opening = re.match(r'Horizons:[^.]*\.\s*', words)
    if not opening:
        return '', words
    return opening.group(0).strip(), words[opening.end():]


def sentences_of(text):
    """The sentences of a paragraph, in order."""
    return [one for one in re.split(r'(?<=[.!?])\s+(?=[A-Z])',
                                    (text or '').strip()) if one]


def words_first_box(words):
    """(bullets, last line) for the hover of an entry with 'words_first'
    (L-603): its paragraph, one sentence to a bullet, for the top, and its
    "Horizons: <id>" for the end. The bullets are surface_box()'s own."""
    from planet_visualization_utilities import bullet_lines
    opening, rest = split_opening(words)
    return ('\n'.join(bullet_lines(sentences_of(rest), WORDS_FIRST_WIDTH)),
            opening.rstrip('.'))


def _day(moment):
    return f"{moment:%B} {moment.day}, {moment.year}"


def center_dates_words(defn):
    """The dates JPL can center on this body, as a sentence, or ''."""
    if not defn.get('center_dates'):
        return ''
    first, last = defn['center_dates']
    return (f"JPL can center on {defn['name']} only from {_day(first)} to the "
            f"start of {_day(last)}.")


def center_problem(defn, start, end, what='plot'):
    """Why JPL cannot center on this body from start to end (UTC), in words
    for the person at the screen, or None when it can (L-547)."""
    if defn.get('center_refused'):
        return (f"JPL cannot center on {defn['name']}, so your {what} was not "
                "drawn.\nChoose another center.")
    if not defn.get('center_dates'):
        return None
    from orbit_data_manager import utc_to_tdb
    first, last = defn['center_dates']
    if first <= utc_to_tdb(start) and utc_to_tdb(end) <= last:
        return None
    return (f"{center_dates_words(defn)}\nYour {what} runs from {_day(start)} "
            f"to {_day(end)}, so it was not drawn.\nChoose dates inside JPL's, "
            "or another center.")


def body_box(words, defn):
    """A body's words laid out in three parts, for every hover that prints
    mission_info (L-596): `words` (the entry's own, what we see), then its
    'measured_note' and 'inferred_note'. The headings and the bullets are
    surface_box()'s, their one home; the "Horizons: ..." opening keeps a
    line of its own above them. No blank lines, so the hover fits the
    screen; a planet's surface keeps its own. A sentence whose figure cannot
    be filled is left out and named in the console.

    The imports are here and not at the top: the nights read this module,
    and the layout's home loads the drawing library."""
    from orbital_period import fill_once_around, FigureRefused
    from planet_visualization_utilities import surface_box

    def sentences(text):
        out = []
        for one in sentences_of(text):
            try:
                out.append(fill_once_around(one))
            except FigureRefused as exc:
                print('[WORDS] %s: left out of its box, "%s": %s'
                      % (defn.get('name'), one, exc), flush=True)
        return out

    first, words = split_opening(words)
    box = surface_box(sentences(words),
                      sentences(defn.get('measured_note')),
                      sentences(defn.get('inferred_note')),
                      width=BODY_BOX_WIDTH, between='\n')
    return '\n'.join(part for part in (first, box) if part)


def build_objects_list(definitions, vars_dict, color_map_func):
    """
    Build the runtime objects list from definitions.
    
    Args:
        definitions: OBJECT_DEFINITIONS list
        vars_dict: Dictionary mapping var_name strings to tk.IntVar instances
        color_map_func: The color_map function (orrery_colors.py, re-exported by constants_new)
    
    Returns:
        List of object dictionaries with 'var' and 'color' resolved
    """
    objects = []
    for defn in definitions:
        obj = defn.copy()
        
        # Resolve var reference
        var_name = obj.pop('var_name', None)
        if var_name and var_name in vars_dict:
            obj['var'] = vars_dict[var_name]
        
        # Resolve color
        color_key = obj.pop('color_key', obj.get('name', 'default'))
        obj['color'] = color_map_func(color_key)

        # L-574: "retrograde" is said by rule, never typed here. Where
        # retrograde.py says the body is retrograde, its sentence follows
        # the entry's own words in every hover that prints mission_info; a
        # body it cannot decide is printed by name and gets no word.
        said = retrograde.sentence_or_none(defn)
        if said:
            obj['mission_info'] = retrograde.with_sentence(
                obj.get('mission_info'), defn)

        # L-596: an entry with the two optional parts prints its words in
        # three, under the surfaces' headings; every other is untouched.
        if defn.get('measured_note') or defn.get('inferred_note'):
            obj['mission_info'] = body_box(obj.get('mission_info'), defn)
            obj['mission_info_width'] = BODY_BOX_WIDTH

        objects.append(obj)
    
    return objects


def get_all_var_names():
    """Return list of all var_name strings needed for IntVar creation."""
    return [d.get('var_name') for d in OBJECT_DEFINITIONS if d.get('var_name')]


# =============================================================================
# SHELL DEFINITIONS FOR PLANETARY CHECKBOXES (Phase 2)
# =============================================================================
# Each body maps to a list of shells. Each shell has:
#   - var_suffix: the part after {body}_ in the var name (e.g., 'inner_core' for 'mercury_inner_core_var')
#   - label: the checkbox text (e.g., '-- Inner Core')
#   - tooltip_var: the variable name for the tooltip info (defaults to {body}_{var_suffix}_info)
#
# NOTE: Sun is excluded - it has a complex multi-section structure that's better left as-is.
# NOTE: Earth is excluded - it has a special "Earth System Visualization" checkbox with 
#       custom formatting, color, and callback that requires manual handling.

SHELL_DEFINITIONS = {
    'Mercury': [
        {'var_suffix': 'inner_core', 'label': '-- Inner Core'},
        {'var_suffix': 'outer_core', 'label': '-- Outer Core'},
        {'var_suffix': 'mantle', 'label': '-- Mantle'},
        {'var_suffix': 'crust', 'label': '-- Crust'},
        {'var_suffix': 'atmosphere', 'label': '-- Exosphere'},
        {'var_suffix': 'sodium_tail', 'label': '-- Sodium Tail'},
        {'var_suffix': 'magnetosphere', 'label': '-- Magnetosphere'},
        {'var_suffix': 'hill_sphere', 'label': '-- Hill Sphere'},
        {'var_suffix': 'hill_sphere_largest', 'label': '-- Hill Sphere, largest size'},  # L-454
    ],
    'Venus': [
        {'var_suffix': 'core', 'label': '-- Core'},
        {'var_suffix': 'mantle', 'label': '-- Mantle'},
        {'var_suffix': 'crust', 'label': '-- Crust'},
        {'var_suffix': 'atmosphere', 'label': '-- Atmosphere'},
        {'var_suffix': 'upper_atmosphere', 'label': '-- Upper Atmosphere'},
        {'var_suffix': 'magnetosphere', 'label': '-- Magnetosphere'},
        {'var_suffix': 'hill_sphere', 'label': '-- Hill Sphere'},
    ],
    # Earth excluded - has special "Earth System Visualization" checkbox
    'Moon': [
        {'var_suffix': 'inner_core', 'label': '-- Inner Core'},
        {'var_suffix': 'outer_core', 'label': '-- Outer Core'},
        {'var_suffix': 'mantle', 'label': '-- Mantle'},
        {'var_suffix': 'crust', 'label': '-- Crust'},
        {'var_suffix': 'exosphere', 'label': '-- Exosphere'},
        {'var_suffix': 'hill_sphere', 'label': '-- Hill Sphere'},
    ],
    'Mars': [
        {'var_suffix': 'inner_core', 'label': '-- Inner Core'},
        {'var_suffix': 'outer_core', 'label': '-- Outer Core'},
        {'var_suffix': 'mantle', 'label': '-- Mantle'},
        {'var_suffix': 'crust', 'label': '-- Crust'},
        {'var_suffix': 'atmosphere', 'label': '-- Atmosphere'},
        {'var_suffix': 'upper_atmosphere', 'label': '-- Upper Atmosphere'},
        {'var_suffix': 'magnetosphere', 'label': '-- Magnetosphere'},
        {'var_suffix': 'hill_sphere', 'label': '-- Hill Sphere'},
    ],
    'Jupiter': [
        {'var_suffix': 'core', 'label': '-- Core'},
        {'var_suffix': 'metallic_hydrogen', 'label': '-- Metallic Hydrogen Layer'},
        {'var_suffix': 'molecular_hydrogen', 'label': '-- Molecular Hydrogen Layer'},
        {'var_suffix': 'one_bar_level', 'label': '-- 1 Bar Level'},  # L-558
        {'var_suffix': 'upper_atmosphere', 'label': '-- Upper Atmosphere'},
        {'var_suffix': 'ring_system', 'label': '-- Ring System'},
        {'var_suffix': 'radiation_belts', 'label': '-- Radiation Belts'},
        {'var_suffix': 'io_plasma_torus', 'label': '-- Io Plasma Torus'},
        {'var_suffix': 'magnetosphere', 'label': '-- Magnetosphere'},
        {'var_suffix': 'hill_sphere', 'label': '-- Hill Sphere'},
    ],
    'Saturn': [
        {'var_suffix': 'core', 'label': '-- Core'},
        {'var_suffix': 'metallic_hydrogen', 'label': '-- Metallic Hydrogen Layer'},
        {'var_suffix': 'molecular_hydrogen', 'label': '-- Molecular Hydrogen Layer'},
        {'var_suffix': 'one_bar_level', 'label': '-- 1 Bar Level'},  # L-558
        {'var_suffix': 'upper_atmosphere', 'label': '-- Upper Atmosphere'},
        {'var_suffix': 'ring_system', 'label': '-- Ring System'},
        {'var_suffix': 'radiation_belts', 'label': '-- Radiation Belts'},
        {'var_suffix': 'enceladus_plasma_torus', 'label': '-- Enceladus Plasma Torus'},
        {'var_suffix': 'magnetosphere', 'label': '-- Magnetosphere'},
        {'var_suffix': 'hill_sphere', 'label': '-- Hill Sphere'},
    ],
    'Uranus': [
        {'var_suffix': 'core', 'label': '-- Core'},
        {'var_suffix': 'mantle', 'label': '-- Mantle'},
        {'var_suffix': 'one_bar_level', 'label': '-- 1 Bar Level'},  # L-558
        {'var_suffix': 'upper_atmosphere', 'label': '-- Upper Atmosphere'},
        {'var_suffix': 'ring_system', 'label': '-- Ring System'},
        {'var_suffix': 'radiation_belts', 'label': '-- Radiation Belts'},
        {'var_suffix': 'magnetosphere', 'label': '-- Magnetosphere'},
        {'var_suffix': 'hill_sphere', 'label': '-- Hill Sphere'},
    ],
    'Neptune': [
        {'var_suffix': 'core', 'label': '-- Core'},
        {'var_suffix': 'mantle', 'label': '-- Mantle'},
        {'var_suffix': 'one_bar_level', 'label': '-- 1 Bar Level'},  # L-558
        {'var_suffix': 'upper_atmosphere', 'label': '-- Upper Atmosphere'},
        {'var_suffix': 'ring_system', 'label': '-- Ring System'},
        {'var_suffix': 'radiation_belts', 'label': '-- Radiation Belts'},
        {'var_suffix': 'magnetosphere', 'label': '-- Magnetosphere'},
        {'var_suffix': 'hill_sphere', 'label': '-- Hill Sphere'},
    ],
    'Pluto': [
        {'var_suffix': 'core', 'label': '-- Core'},
        {'var_suffix': 'mantle', 'label': '-- Mantle'},
        {'var_suffix': 'crust', 'label': '-- Crust'},
        {'var_suffix': 'haze_layer', 'label': '-- Haze Layer'},
        {'var_suffix': 'atmosphere', 'label': '-- Atmosphere'},
        {'var_suffix': 'hill_sphere', 'label': '-- Hill Sphere'},
    ],
    'Eris': [
        {'var_suffix': 'core', 'label': '-- Core'},
        {'var_suffix': 'mantle', 'label': '-- Mantle'},
        {'var_suffix': 'crust', 'label': '-- Crust'},
        {'var_suffix': 'atmosphere', 'label': '-- Atmosphere'},
        {'var_suffix': 'hill_sphere', 'label': '-- Hill Sphere'},
    ],
    'Planet 9': [
        {'var_suffix': 'surface', 'label': '-- Surface'},
        {'var_suffix': 'hill_sphere', 'label': '-- Hill Sphere'},
    ],
}


def get_shell_var_names():
    """Return list of all shell var_name strings needed for IntVar creation."""
    var_names = []
    for body, shells in SHELL_DEFINITIONS.items():
        body_prefix = body.lower().replace(' ', '')  # 'Planet 9' -> 'planet9'
        for shell in shells:
            var_names.append(f"{body_prefix}_{shell['var_suffix']}_var")
    return var_names


def get_shell_tooltip_names():
    """Return list of all shell tooltip info variable names."""
    tooltip_names = []
    for body, shells in SHELL_DEFINITIONS.items():
        body_prefix = body.lower().replace(' ', '')
        for shell in shells:
            tooltip_names.append(f"{body_prefix}_{shell['var_suffix']}_info")
    return tooltip_names


def build_shell_checkboxes(body_name, parent_frame, vars_dict, tooltips_dict, tk_module, CreateToolTip):
    """
    Build shell checkboxes for a single body.
    
    Args:
        body_name: Name of the body (e.g., 'Mercury', 'Venus')
        parent_frame: The parent tk.Frame (usually celestial_frame)
        vars_dict: Dictionary mapping var_name strings to tk.IntVar instances
        tooltips_dict: Dictionary mapping tooltip_name strings to info text
        tk_module: The tkinter module (pass tk)
        CreateToolTip: The CreateToolTip class
    
    Returns:
        The shell_options_frame created, or None if body has no shells
    """
    if body_name not in SHELL_DEFINITIONS:
        return None
    
    shells = SHELL_DEFINITIONS[body_name]
    body_prefix = body_name.lower().replace(' ', '')
    
    # Create indented frame for shell options
    shell_frame = tk_module.Frame(parent_frame)
    shell_frame.pack(padx=(20, 0), anchor='w')
    
    # Create checkboxes for each shell
    for shell in shells:
        var_name = f"{body_prefix}_{shell['var_suffix']}_var"
        tooltip_name = f"{body_prefix}_{shell['var_suffix']}_info"
        
        var = vars_dict.get(var_name)
        tooltip_text = tooltips_dict.get(tooltip_name, "No information available")
        
        if var is not None:
            cb = tk_module.Checkbutton(shell_frame, text=shell['label'], variable=var)
            cb.pack(anchor='w')
            CreateToolTip(cb, tooltip_text)
    
    return shell_frame
