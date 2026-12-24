"""
position_accuracy.py - How well a plotted position is known, and the hover's
distances and speeds printed with the figures that knowledge earns.

The orrery's body hover once printed every distance to ten decimal places of
an AU, whatever JPL knows (L-401). This module works out, for one body seen
from one centre on one date, what the figures rest on, and prints every
distance and speed by the rule "a digit is earned" (L-560;
provenance-discipline, A Computed Position Prints What Its Errors Earn; the
build brief documentation/COORD_L560_digit_is_earned_build_brief_20261128.md,
section 2, and the words documentation/WORDS_L560_box_words_20261127.md).

WHAT THE FIGURES REST ON (one place; the hover reads only this)
    a source            the figures it earns, fewer than four or more,
                        never finer than a whole kilometre:
                        a planet or Pluto, JPL's published accuracy for its
                        orbit, the three DE430 rows (Folkner et al. 2014),
                        used as half a unit of each row's place; the Moon,
                        its own DE430 row; Phobos and Deimos, their MAR099
                        row, and from the Sun the larger of it and Mars's;
                        a moon with a class row (other researchers'
                        figures, never JPL's), the same way, with
                        sentence F -- none since Dec 1, 2026 (L-558);
                        Pluto and Charon from their barycentre, the PLU060
                        row, an error worked out from the published
                        uncertainty in their masses; a small body, JPL's
                        own uncertainty for that date, from the same
                        Horizons vector query that returns the position
                        (VEC_TABLE='2xr'), times three
    no source           four figures, the fallback, and the sentence for
                        why: a spacecraft's; sentence 8 where our checks
                        are on record (CHECKED_NAMES); sentence 5 where
                        none is; and its own words for a position not
                        taken from JPL
    a Lagrange point    the whole kilometre, and "JPL states no accuracy
                        for this position." (ruling 6)
    JPL holds an error the orrery did not get (a failed question, or none
                        asked: an animation's small bodies, a small body
                        from another centre by its system's record, a
                        marker built with no record): four figures, the
                        fallback, with words saying JPL's own uncertainty
                        is not yet included, for the distance and the speed
                        (Tony, 2026-11-29, 12:12 and 13:18; the website's
                        rule for a missing figure does not change)
    The plot's centre joins: the larger of two sourced errors governs
    (Tony, 2026-10-01); a centre with no source, or whose figure was not
    fetched, puts the pair on the fallback. A
    moon with no row seen from afar keeps its planet's row as a lower
    bound, which governs only where it is coarser than four figures. The
    Sun adds nothing.

HOW THE FIGURES ARE PRINTED (the display style, (a) to (f))
    Every distance in millions of kilometres with au beside it as a plain
    decimal; au first from the Sun, kilometres first from any other
    centre. A sourced distance: each unit's place by the Report test of
    the error (the power of ten whose half-unit is nearest it on a log
    scale, a tie to the coarser), and both units then carry the larger
    of the two counts. The light-time line carries the same count. The
    floor is the whole kilometre in every unit. A speed prints four
    figures unless JPL states an error for the speed itself (a small
    body's three velocity sigmas combined, times three), never finer
    than one metre per second (ruling 3); under 1 km/s that floor, not
    four figures, sets them, and its sentence says so (Tony, 2026-11-29,
    12:12). One sentence for the distance, the one for what set its
    rounding (ruling 4), and one for the speed (ruling 5). No scientific
    notation, no miles.
    A KEPLERIAN ORBIT'S NEAR AND FAR DISTANCE (every Keplerian q and Q,
    Tony's of 2026-11-29, 15:14: the markers', the Keplerian distance on
    an actual apsis marker, a mean or osculating orbit's): three figures, or fewer where the position's error earns fewer,
    as the website's orbit line (the brief's ruling 7; Tony, 2026-11-29,
    14:12).

Key functions:
    resolve_accuracy() - what the figures rest on, for one body, centre
        and date
    distance_speed_lines() - the hover's distance and speed lines, with
        their sentences
    distance_text(), au_text(), km_text(), surface_text(), speed_text(),
        accuracy_lines(), as_given() - the same rule for the orbits' and
        markers' hovers (L-401's second slice)
    orbit_distance_text(), orbit_au_text(), orbit_km_text(),
        orbit_surface_text(),
        orbit_accuracy_lines() - a Keplerian orbit's near and far
        distance, three figures (ruling 7)
    fetch_small_body_state() - a small body's position with its 2xr
        uncertainties, by a direct call to the Horizons API

Consumed by: visualization_utils.format_detailed_hover_text (the static
plot, the animation and the social export), palomas_orrery.fetch_position,
idealized_orbits.py and apsidal_markers.py (the orbits and markers);
checked by test_position_digits.py and test_orbit_markers.py.

Role: computation
Domain: orrery

Module created: October 12, 2026 with Anthropic's Claude Opus 5.5 (L-401,
build 1, the body hover).
Module updated: October 12, 2026 with Anthropic's Claude Opus 5.5 (L-401,
Tony's look: the surface line is back for every centre with a radius,
the Sun and the giant planets included, measured from one radius).
Module updated: October 12, 2026 with Anthropic's Claude Opus 5.5 (L-401's
second slice, with L-431 build 2: as_given, accuracy_for, distance_text,
surface_text and accuracy_lines, so the orbits' and markers' hovers print
by the same rule and the same formatter as the body hover).
Module updated: October 29, 2026 with Anthropic's Claude Opus 5.5 (L-399,
L-484: a small body whose 2xr answer came back with no figure, "n.a." in
JPL's uncertainty column, now reads "JPL states no accuracy for this
position"; only a question that failed, or was never asked, still reads
"not included here". The digits are unchanged: both print to the whole
kilometre.)
Module updated: November 4, 2026, evening, with Anthropic's Claude Opus
5.5 (L-512, slice a, part A2): fetch_small_body_state raises
jpl_outcome.JplTargetError when JPL answers that the target is unknown or
ambiguous, so its caller can tell that from a failure to reach JPL.)
Module updated: November 15, 2026 with Anthropic's Claude Opus 5.5 (L-514:
Phobos and Deimos read their MAR099 row, SATELLITE_ROW_NAMES, seen from
Mars and, by the larger of two, from the Sun; they had printed "JPL states
no accuracy" and, from the Sun, Mars's row as a floor.)
Module updated: November 29, 2026 with Anthropic's Claude Opus 5.5 (L-560,
the rule's build, Part A: four figures the fallback, not the whole
kilometre; millions of kilometres with au beside; one sentence for the
distance and one for the speed; no distance where JPL's figure was not
fetched; Pluto and Charon from their barycentre by the PLU060 row; the
Voyagers' sky angle no longer sets their figures; "Reading 1" for speeds
retired. Tony's ruling of the same day settles the bodies the rulings did
not name: CHECKED_NAMES, sentence 5, and the words for a position not from
JPL.)
Module updated: November 29, 2026, afternoon, with Anthropic's Claude Opus
5.5 (L-560, Tony's three rulings before the push: a speed under 1 km/s
says it is shown to the metre per second; no hover prints "not shown",
a figure JPL holds and the orrery did not get prints four figures and
says so, for the distance and the speed; a Keplerian orbit's near and
far distance prints three figures; at 15:14, every Keplerian q and Q,
orbit_km_text added.)
Module updated: November 30, 2026, evening, with Anthropic's Claude Opus
5.5 (L-558, Jupiter's fold: CLASS_ROW_NAMES, the four class-evidence rows
in constants_new.py for Jupiter's eight moons, used as a satellite's own
row, with sentence F, WORDS_CLASS, "Taken from JPL and rounded to [place]:
other researchers' figures, not JPL's, ..." (Tony, 19:43, "Yes"). Metis,
Adrastea, Amalthea and Thebe no longer print sentence 5, nor the four
large moons sentence 8.)
Module updated: December 1, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Part 2 of the brief of that day: Jupiter's eight back on four figures.
CLASS_ROW_NAMES empty and the four rows' imports gone, the rows removed
from constants_new.py; Io, Europa and Ganymede print sentence 8 on
Morgado et al. (2022), their check re-founded on jup365; Callisto leaves
CHECKED_AROUND_PARENT and prints sentence 5 with the four inner moons.
Sentence F prints for no body.)
Module updated: December 2, 2026 with Anthropic's Claude Opus 5.5 (L-558,
the website build's Part 1, item 6: sentence 8, WORDS_CHECKED, in its
plain rewrite, its first three sentences (Tony, 12:32); Morgado's nights
stored as data, CHECK_MORGADO_2022, with check_block(name), which the
objects export serves with Io, Europa and Ganymede.)
Module updated: December 3, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Saturn's fold, Part 3: Pan, Prometheus and Pandora, served by JPL from a
solution whose data end with Cassini, print the ruled prediction sentence
in place of sentence 5's second half, WORDS_PREDICTED, by
PREDICTED_PAST_SPAN; the year Cassini's observations ended is read from
the one store that holds it, Cassini's 'mission_end' in
celestial_objects.py. Saturn's nine main moons print by their own rows,
SAT441_<MOON>_POSITION_PLACE_KM, from Jacobson (2022), Table 13 (Tony,
"Yes, store all nine"); Titan leaves CHECKED_AROUND_PARENT.)
Module updated: December 4, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Saturn's fold, Part 4, Tony's "Yes" of Dec 3 and his word "Send only the
sentence I approved, without the four-figures half": WORDS_PREDICTED is
now its four-figures half and WORDS_PREDICTION, the prediction sentence,
which prediction_words(name) fills; prediction_block(name) is what the
objects export serves for Pan, Prometheus and Pandora, the sentence and
its sources (JPL's SAT415 page, Pan's Horizons header, NASA's Cassini
page, whose address is read from Cassini's entry). cassini_entry() is the
one read of that entry. What the orrery's hover prints is unchanged.)
Module updated: December 5, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Uranus's fold, Part 3: Uranus's five large moons print by their own rows,
URA182_<MOON>_POSITION_PLACE_KM, from Jacobson and Park (2025), Table 7;
Portia and Mab stay on four figures.)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-600: the five
sentences that say meter and kilometer say them in US spelling.)
"""

import math
import re
import textwrap

from constants_new import (
    KM_PER_AU,
    SPEED_OF_LIGHT_KM_S,
    S_PER_HOUR,
    S_PER_DAY,
    DE430_TERRESTRIAL_POSITION_PLACE_KM,
    DE430_JUPITER_SATURN_POSITION_PLACE_KM,
    DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM,
    DE430_MOON_POSITION_PLACE_KM,
    MAR099_PHOBOS_DEIMOS_POSITION_PLACE_KM,
    PLU060_PLUTO_CHARON_POSITION_PLACE_KM,
    SAT441_MIMAS_POSITION_PLACE_KM,
    SAT441_ENCELADUS_POSITION_PLACE_KM,
    SAT441_TETHYS_POSITION_PLACE_KM,
    SAT441_DIONE_POSITION_PLACE_KM,
    SAT441_RHEA_POSITION_PLACE_KM,
    SAT441_TITAN_POSITION_PLACE_KM,
    SAT441_HYPERION_POSITION_PLACE_KM,
    SAT441_IAPETUS_POSITION_PLACE_KM,
    SAT441_PHOEBE_POSITION_PLACE_KM,
    URA182_MIRANDA_POSITION_PLACE_KM,
    URA182_ARIEL_POSITION_PLACE_KM,
    URA182_UMBRIEL_POSITION_PLACE_KM,
    URA182_TITANIA_POSITION_PLACE_KM,
    URA182_OBERON_POSITION_PLACE_KM,
)
from orbital_period import report_exponent, _is_small_body

# ============================================================================
# THE ROWS, THE LEVEL AND THE FLOORS
# ============================================================================

# Which published row each body points at. Names, not values: the values
# live in constants_new.py with their sources.
PUBLISHED_ROW_NAMES = {
    'Mercury': 'DE430_TERRESTRIAL_POSITION_PLACE_KM',
    'Venus': 'DE430_TERRESTRIAL_POSITION_PLACE_KM',
    'Earth': 'DE430_TERRESTRIAL_POSITION_PLACE_KM',
    'Mars': 'DE430_TERRESTRIAL_POSITION_PLACE_KM',
    'Jupiter': 'DE430_JUPITER_SATURN_POSITION_PLACE_KM',
    'Saturn': 'DE430_JUPITER_SATURN_POSITION_PLACE_KM',
    'Uranus': 'DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM',
    'Neptune': 'DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM',
    'Pluto': 'DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM',
}
MOON_ROW_NAME = 'DE430_MOON_POSITION_PLACE_KM'

# Moons whose orbit about their planet JPL states an accuracy for, and the
# row (L-514): Phobos and Deimos, from the paper on MAR099, the ephemeris
# Horizons serves them from; and (L-558, Saturn's fold, Dec 3, 2026; Tony,
# "Yes, store all nine") Saturn's nine main moons, each by its own row
# from Jacobson (2022), the paper on SAT441, which Horizons serves them
# from (sat441l). Pan, Prometheus and Pandora have none: PREDICTED_PAST_SPAN.
# And (L-558, Uranus's fold, Dec 5, 2026; Tony, 17:30, "as recommended")
# Uranus's five large moons, each by its own row from Jacobson and Park
# (2025), the paper on URA182, which Horizons serves them from unchanged
# (ura184_merged; NAIF's notes). Portia and Mab have none: no source states
# their accuracy, so they print four figures with the unread sentence.
SATELLITE_ROW_NAMES = {
    'Phobos': 'MAR099_PHOBOS_DEIMOS_POSITION_PLACE_KM',
    'Deimos': 'MAR099_PHOBOS_DEIMOS_POSITION_PLACE_KM',
    'Mimas': 'SAT441_MIMAS_POSITION_PLACE_KM',
    'Enceladus': 'SAT441_ENCELADUS_POSITION_PLACE_KM',
    'Tethys': 'SAT441_TETHYS_POSITION_PLACE_KM',
    'Dione': 'SAT441_DIONE_POSITION_PLACE_KM',
    'Rhea': 'SAT441_RHEA_POSITION_PLACE_KM',
    'Titan': 'SAT441_TITAN_POSITION_PLACE_KM',
    'Hyperion': 'SAT441_HYPERION_POSITION_PLACE_KM',
    'Iapetus': 'SAT441_IAPETUS_POSITION_PLACE_KM',
    'Phoebe': 'SAT441_PHOEBE_POSITION_PLACE_KM',
    'Miranda': 'URA182_MIRANDA_POSITION_PLACE_KM',
    'Ariel': 'URA182_ARIEL_POSITION_PLACE_KM',
    'Umbriel': 'URA182_UMBRIEL_POSITION_PLACE_KM',
    'Titania': 'URA182_TITANIA_POSITION_PLACE_KM',
    'Oberon': 'URA182_OBERON_POSITION_PLACE_KM',
}

# Moons whose position other researchers' figures bound, never JPL's: class
# evidence, a row marked "# Evidence: class" in constants_new.py, used
# exactly as a satellite's own row with its sentence, WORDS_CLASS, which
# never says JPL's. EMPTY since Dec 1, 2026 (L-558, Part 2 of the brief of
# that day): Jupiter's eight left it, and their four rows (Fayolle's
# thesis, 2025; Denk et al., 2026) were removed from the store (Tony,
# 12:23, "Yes"), because those papers describe other solutions than the
# one Horizons serves, jup365 (his rule of 10:29: a source must describe
# the solution Horizons serves). The machinery stays for a class row a
# later ruling admits; sentence F prints for no body.
CLASS_ROW_NAMES = {}

# A pair whose distance has a row of its own (L-560, the brief's step 4):
# Pluto and Charon, each from the Pluto system barycentre only, by an error
# worked out from the published uncertainty in their masses. Pluto from the
# Sun keeps its DE430 row; Charon from the Sun has no source.
PAIR_ROW_NAMES = {
    ('Pluto', 'Pluto-Charon Barycenter'): 'PLU060_PLUTO_CHARON_POSITION_PLACE_KM',
    ('Charon', 'Pluto-Charon Barycenter'): 'PLU060_PLUTO_CHARON_POSITION_PLACE_KM',
}

ROW_VALUES = {
    'DE430_TERRESTRIAL_POSITION_PLACE_KM': DE430_TERRESTRIAL_POSITION_PLACE_KM,
    'DE430_JUPITER_SATURN_POSITION_PLACE_KM': DE430_JUPITER_SATURN_POSITION_PLACE_KM,
    'DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM': DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM,
    'DE430_MOON_POSITION_PLACE_KM': DE430_MOON_POSITION_PLACE_KM,
    'MAR099_PHOBOS_DEIMOS_POSITION_PLACE_KM': MAR099_PHOBOS_DEIMOS_POSITION_PLACE_KM,
    'PLU060_PLUTO_CHARON_POSITION_PLACE_KM': PLU060_PLUTO_CHARON_POSITION_PLACE_KM,
    'SAT441_MIMAS_POSITION_PLACE_KM': SAT441_MIMAS_POSITION_PLACE_KM,
    'SAT441_ENCELADUS_POSITION_PLACE_KM': SAT441_ENCELADUS_POSITION_PLACE_KM,
    'SAT441_TETHYS_POSITION_PLACE_KM': SAT441_TETHYS_POSITION_PLACE_KM,
    'SAT441_DIONE_POSITION_PLACE_KM': SAT441_DIONE_POSITION_PLACE_KM,
    'SAT441_RHEA_POSITION_PLACE_KM': SAT441_RHEA_POSITION_PLACE_KM,
    'SAT441_TITAN_POSITION_PLACE_KM': SAT441_TITAN_POSITION_PLACE_KM,
    'SAT441_HYPERION_POSITION_PLACE_KM': SAT441_HYPERION_POSITION_PLACE_KM,
    'SAT441_IAPETUS_POSITION_PLACE_KM': SAT441_IAPETUS_POSITION_PLACE_KM,
    'SAT441_PHOEBE_POSITION_PLACE_KM': SAT441_PHOEBE_POSITION_PLACE_KM,
    'URA182_MIRANDA_POSITION_PLACE_KM': URA182_MIRANDA_POSITION_PLACE_KM,
    'URA182_ARIEL_POSITION_PLACE_KM': URA182_ARIEL_POSITION_PLACE_KM,
    'URA182_UMBRIEL_POSITION_PLACE_KM': URA182_UMBRIEL_POSITION_PLACE_KM,
    'URA182_TITANIA_POSITION_PLACE_KM': URA182_TITANIA_POSITION_PLACE_KM,
    'URA182_OBERON_POSITION_PLACE_KM': URA182_OBERON_POSITION_PLACE_KM,
}
# The Voyagers' predicted sky angles (VOYAGER_*_POINTING_*_2030_ARCSEC in
# constants_new.py) no longer set their figures: the angle is across the
# line of sight and does not fit the distance (L-560, the ruling of
# 2026-11-28, 19:16). The rows stay in the store as the evidence held.

# The bodies on the fallback whose four figures rest on a check on record
# (Tony's ruling of 2026-11-29, "Approve as recommended"; the checks are
# on L-560's notes, and the sources not yet stored are owed on L-564):
# they print sentence 8. Every other body on the fallback prints sentence
# 5. A moon checked around its planet is checked from any centre; Charon's
# check is from the Sun, so Charon seen from Pluto is not.
# IO, EUROPA AND GANYMEDE (L-558, Tony, Dec 1, 13:44: "Yes"): their check
# is re-founded on one that describes jup365, the solution Horizons
# serves, in place of L-560's class evidence (the thesis family he ruled
# out at 10:26). Morgado et al. (2022), "Milliarcsecond Astrometry for the
# Galilean Moons Using Stellar Occultations", AJ 163:240, arXiv 2203.11711
# (papers/Morgado_2022_AJ_163_240.pdf), Table 5, column O - C1, "C1 is
# using ephemeris de440 and jup365"; events from its Tables 3 and 4. Each
# offset (RA, Dec in mas; a mas is a thousandth of an arcsecond) worked
# into km by this session from JPL's Earth-to-Jupiter distance at the
# event (Horizons, target 599 from the geocentre, asked 2026-12-01):
#   a Io       2021-04-02  +5.5, -2.9  6.2 mas  5.659 au  25.5 km
#   b Ganymede 2020-12-21  -4.2, -0.1  4.2 mas  5.920 au  18.0 km
#   c Europa   2019-06-04  -4.1, -3.1  5.1 mas  4.294 au  16.0 km
#   d Europa   2017-03-31  -0.2, -0.3  0.4 mas  4.466 au   1.2 km
#   e Ganymede 2016-04-13  -2.3, +7.5  7.8 mas  4.624 au  26.3 km
# Four figures of each moon's distance from Jupiter reach the 100 km
# place (Io, Europa) or the 1,000 km place (Ganymede), half a unit 50 or
# 500 km. The check's limits: three moons; one or two nights each, 2016 to
# 2021, not today; across the sky only; Jupiter's own position error is
# in it. Sentence 8's plain rewrite (Tony, Dec 2, 12:32, "yes"), below
# as WORDS_CHECKED: Io's 25.5 km sits within its 50 km half-step by a
# factor of about two, not "well" within, so "well" came out. CALLISTO LEFT (13:44): no check describes jup365 for it, so it
# prints sentence 5, with Metis, Adrastea, Amalthea and Thebe. The
# website's list (CHECKED_NAMES in gallery/solar_system_figures.js) still
# names Callisto until Jupiter's website session.
# TITAN LEFT (L-558, Saturn's fold, Dec 3, 2026): its row is stored,
# SAT441_TITAN_POSITION_PLACE_KM, as ruled Nov 28 ("Titan leaves the
# interim", L-560's notes); it prints by that row, not sentence 8.
CHECKED_AROUND_PARENT = frozenset({'Io', 'Europa', 'Ganymede'})
CHECKED_NAMES = CHECKED_AROUND_PARENT | frozenset({'Halley', 'Ikeya-Seki', 'Bennu', 'Charon'})

# THE MOONS JPL SERVES AS A PREDICTION PAST THEIR SOLUTION'S DATA (L-558,
# Saturn's fold, Dec 3, 2026; the design record's items 4 and 7), each with
# the observations its solution was fit to, in JPL's own words. They have no
# accuracy row; they print WORDS_PREDICTED, from any centre, where sentence 5
# would print.
# Read: JPL Horizons, asked 2026-12-03 by the Saturn fold's session for
# Read+: each of the three (COMMAND 618, 616, 617; OBJ_DATA YES; CENTER
# Read+: 500@699): every answer names "{source: sat415_merged_DE437}" and
# Read+: "Revised: Oct 03, 2018"; Pan's header reads "Solution fit to
# Read+: Voyager and Cassini data."; Prometheus's and Pandora's name no data.
# Source: JPL Solar System Dynamics, "Planetary Satellite Ephemerides",
# Source+: https://ssd.jpl.nasa.gov/sats/ephem/ and its files.html, read
# Source+: 2026-12-03: SAT415 (file 180927AP_RE_90165_18018.bsp,
# Source+: 1990-06-14 to 2018-01-18) for Pan, Prometheus and Pandora; its
# Source+: reference 17: R. A. Jacobson (2018), "Rock ephemeris file from
# Source+: fit to all Cassini data -- SAT415". So Pan's data are its
# Source+: header's, Voyager and Cassini; Prometheus's and Pandora's are
# Source+: the reference's, Cassini (Tony, Dec 3, "A": "Voyager" is sourced
# Source+: only in Pan's header).
# The year the observations ended is not typed here: it is Cassini's
# 'mission_end' in celestial_objects.py, NASA's "Sept. 15, 2017" with its
# source there (one store; the coordinating review of Dec 3, point 3).
PREDICTED_PAST_SPAN = {
    'Pan': 'Voyager and Cassini',
    'Prometheus': 'Cassini',
    'Pandora': 'Cassini',
}


def cassini_entry():
    """Cassini's entry in celestial_objects.py, the one store of its
    mission_end and of the NASA page that dates it."""
    from celestial_objects import OBJECT_DEFINITIONS
    for obj in OBJECT_DEFINITIONS:
        if obj.get('key') == 'cassini' and obj.get('mission_end'):
            return obj
    raise LookupError("Cassini's mission_end is not in celestial_objects.py")


def cassini_end_year():
    """The year Cassini's mission ended, from its one store."""
    return cassini_entry()['mission_end'].year


def predicted_words(name):
    """The ring moons' sentence for one moon of PREDICTED_PAST_SPAN."""
    return WORDS_PREDICTED % (name, PREDICTED_PAST_SPAN[name], cassini_end_year())


def prediction_words(name):
    """The prediction sentence alone, without its four-figures half: what
    the objects export serves for a moon of PREDICTED_PAST_SPAN."""
    return WORDS_PREDICTION % (name, PREDICTED_PAST_SPAN[name], cassini_end_year())


# The sources a visitor reads beside the prediction sentence (the website's
# i panel), one per thing the sentence says: whose data the solution was
# fit to, and when those observations ended. Each text names what was read
# by the Saturn fold's session of Dec 3, 2026 (the Read: and Source: lines
# above PREDICTED_PAST_SPAN); Cassini's page and its address are read from
# Cassini's entry, never typed here.
PREDICTION_SOURCE_SAT415 = {
    'label': "JPL's ephemeris for the moon",
    'text': ('JPL Solar System Dynamics, "Planetary Satellite Ephemerides": '
             'SAT415, from R. A. Jacobson (2018), "Rock ephemeris file from '
             'fit to all Cassini data -- SAT415"'),
    'address': 'https://ssd.jpl.nasa.gov/sats/ephem/',
}
# Source: JPL Solar System Dynamics, "Planetary Satellite Ephemerides",
# Source+: https://ssd.jpl.nasa.gov/sats/ephem/ and its files.html, read
# Source+: 2026-12-03 (the Source: lines above PREDICTED_PAST_SPAN).
PREDICTION_SOURCE_HEADER = {
    'Pan': {
        'label': "JPL Horizons' record for Pan",
        'text': 'JPL Horizons, the record for Pan: "Solution fit to Voyager and Cassini data."',
        'address': 'https://ssd.jpl.nasa.gov/horizons/',
    },
}
# Source: JPL Horizons, asked 2026-12-03 for COMMAND 618 (the Read: lines
# Source+: above PREDICTED_PAST_SPAN); Prometheus's and Pandora's headers
# Source+: name no data, so theirs cite the ephemeris page alone.


def prediction_block(name):
    """The prediction as the objects export serves it, or None: the
    sentence without its four-figures half, and its sources, each a
    label, the words a visitor reads, and an address."""
    if name not in PREDICTED_PAST_SPAN:
        return None
    cassini = cassini_entry()
    sources = []
    if name in PREDICTION_SOURCE_HEADER:
        sources.append(dict(PREDICTION_SOURCE_HEADER[name]))
    sources.append(dict(PREDICTION_SOURCE_SAT415))
    sources.append({'label': "When Cassini's observations ended",
                    'text': "NASA, the Cassini mission page: the mission's end",
                    'address': cassini['mission_url']})
    return {'sentence': prediction_words(name), 'sources': sources}

# MORGADO'S CHECK, the one home of its figures (L-558, Dec 2, 2026: the
# website build brief's Part 1, item 6a, documentation/
# COORD_L558_jupiter_website_build_brief_20261202.md). Each moon's nights
# of the table above, each its year and the offset in km worked out there
# (the paper's offset in mas at JPL's Earth-to-Jupiter distance that
# night). export_objects.py serves them with the moon, as its "check"
# block, and the website's panel prints them (Tony, Dec 2, 12:28, "yes on
# Morgado"); never typed anywhere else. Not a constants row: that would
# need a new evidence kind, which nobody has ruled.
# Source: Morgado, B. E. et al. (2022), "Milliarcsecond Astrometry for
# Source+: the Galilean Moons Using Stellar Occultations", AJ 163:240,
# Source+: arXiv 2203.11711 (papers/Morgado_2022_AJ_163_240.pdf), Table 5,
# Source+: column O - C1, "C1 is using ephemeris de440 and jup365"; the
# Source+: km worked by the session of Dec 1 from JPL's Earth-to-Jupiter
# Source+: distance at each event (Horizons, 599 from the geocentre).
CHECK_MORGADO_2022 = {
    'paper': ('Morgado, B. E. et al. (2022), "Milliarcsecond Astrometry for '
              'the Galilean Moons Using Stellar Occultations", The '
              'Astronomical Journal 163:240'),
    'address': 'https://arxiv.org/abs/2203.11711',
    'nights': {
        'Io': ((2021, 25.5),),
        'Europa': ((2017, 1.2), (2019, 16.0)),
        'Ganymede': ((2016, 26.3), (2020, 18.0)),
    },
}


def check_block(name):
    """The check on record for a body, as the objects export serves it,
    or None: the paper, its full address, and each night's year and km
    (L-558, Dec 2, 2026). Only Morgado's check is stored so far."""
    nights = CHECK_MORGADO_2022['nights'].get(name)
    if not nights:
        return None
    return {'paper': CHECK_MORGADO_2022['paper'],
            'address': CHECK_MORGADO_2022['address'],
            'nights': [{'year': y, 'km': km} for y, km in nights]}

# These are display rules, not measurements. Each is cited to the ruling it
# comes from.

HALF_UNIT = 0.5
# Source: provenance-discipline 2.28, An Accuracy Stated in Words Is
# Source+: Stored as the Place It Reports To -- a row stores the place its
# Source+: words report to, and "the display uses half a unit of the
# Source+: place" as the source's error.

SIGMA_MULTIPLE = 3
# Source: documentation/DESIGN_L401_distance_digits_rulings_20261011.md,
# Source+: section 4, item 5 -- "The level is 3-sigma". Horizons' 2xr
# Source+: columns are 1-sigma (the vector table's own column notes, read
# Source+: 2026-10-12), so every figure kept is three times that, and
# Source+: every field name says so.

DISTANCE_FLOOR_EXPONENT_KM = 0
# Source: provenance-discipline 2.40, A Computed Position Prints What Its
# Source+: Errors Earn, statement 1 -- "nothing finer than a whole
# Source+: kilometre" (the floor's exception, a lander or a sample taker
# Source+: whose own source earns finer, has no such source here yet). The
# Source+: exponent of ten in kilometres.

SPEED_FLOOR_EXPONENT_KM_S = -3
# Source: documentation/COORD_L560_digit_is_earned_build_brief_20261128.md,
# Source+: section 2, ruling 3 -- a speed is "never finer than 1 m/s",
# Source+: printed as 0.001 km/s. The exponent of ten in km/s.

FALLBACK_FIGURES = 4
# Source: provenance-discipline 2.40, statement 1 -- "FOUR FIGURES IS THE
# Source+: FALLBACK, NOT A CEILING": with no source for how finely a
# Source+: position is known, four figures; and ruling 3 of the brief, a
# Source+: speed prints four unless JPL states an error for the speed.

ORBIT_FIGURES = 3
# Source: documentation/COORD_L560_digit_is_earned_build_brief_20261128.md,
# Source+: section 2, ruling 7 -- the orbit line's q and Q "stays at three
# Source+: figures, or fewer where the body's position error is coarser";
# Source+: Tony, 2026-11-29, 14:12, "Yes", for the orrery's Keplerian
# Source+: markers. A count we chose, not a measured accuracy.

KM_PER_MILLION_KM = 1.0e6
# Source: the display style's (c), provenance-discipline 2.40 -- "EVERY
# Source+: DISTANCE IN MILLIONS OF KILOMETRES"; a definition, not a
# Source+: measurement.

# The surface line: every centre with a radius in CENTER_BODY_RADII gets
# one, as the orrery always did. "Surface" is the solid surface, or for a
# body without one, one radius: the 1-bar level of a giant planet, the
# photosphere of the Sun. Tony's ruling, made more than a year before the
# ledger began and restated at build 1's look, 2026-10-12 (L-401). Build 1
# had left the line out for the Sun and the giant planets on the
# reviewers' word; the look put it back.

# A local pair JPL states an accuracy for: the Moon's orbit about Earth
# (and so about the Earth-Moon barycentre).
EARTH_MOON_SYSTEM = {'Moon', 'Earth', 'Earth-Moon Barycenter'}

# THE SENTENCES. Each is the ruled wording (the brief's section 2, rulings
# 2, 4, 5 and 6; the words file's sentences 5, 8, 9 and 11; Tony's ruling
# of 2026-11-29 for a position not from JPL, and his three of that
# afternoon: a slow body's speed, a figure not fetched, a Keplerian
# orbit's ends). The orrery's hover has no information panel, so where
# the box would carry no sentence the panel's line is said as one sentence
# (ruling 5). The speed's "finer" sentence follows Mercury's distance case,
# where the floor, not JPL, sets it.
WORDS_CRAFT = ("Taken from JPL's path and shown to four figures. JPL states no "
               "uncertainty for this distance.")
WORDS_CHECKED = ("Worked out from JPL's orbit and shown to four figures. JPL does not "
                 "say how precisely it knows this position. Measurements by other "
                 "astronomers agree with JPL's place closely enough for four figures.")
# Sentence 8's plain rewrite, its first three sentences (Tony, Dec 2,
# 12:32, "yes"; 13:49 and 13:54: the clause about the i button prints
# only where the i button shows the check, which the orrery's cards do not
# yet, so the orrery ends at "four figures.").
WORDS_UNREAD = ("Worked out from JPL's orbit and shown to four figures. We have not yet "
                "read a source for how finely this position is known.")
# The ring moons' sentence (L-558, Saturn's fold; Tony, Dec 3, "Yes", the
# design record's item 7; and section 4, point 2, "A": it replaces sentence
# 5's second half, and the first, "Worked out from JPL's orbit and shown to
# four figures.", stays where four figures print). Filled by
# predicted_words(name): the moon, the data PREDICTED_PAST_SPAN names, and
# the year those observations ended.
# Its second half, the prediction sentence, is its own string: the objects
# export serves it alone (Tony, Dec 3, 2026, Saturn's fold Part 4: "Send
# only the sentence I approved, without the four-figures half"), and the
# website's box prints it after its drawn-within line.
WORDS_PREDICTION = ("JPL's place for %s today is a prediction based on %s observations "
                    "that ended in %d; JPL does not say how far off that prediction may be.")
WORDS_PREDICTED = "Worked out from JPL's orbit and shown to four figures. " + WORDS_PREDICTION
WORDS_NOT_FROM_JPL = ("Not taken from JPL; shown to four figures. No source states how "
                      "finely this position is known.")
WORDS_NOT_INCLUDED = ("Shown to four figures: JPL's own uncertainty for this position is "
                      "not yet included.")
WORDS_ORBIT = ("Worked out from the orbit's elements and shown to three figures. How well "
               "the body's own position is known does not carry over to the ends of its "
               "orbit.")
WORDS_LAGRANGE = "JPL states no accuracy for this position."
WORDS_ROW = "This distance is rounded to match JPL's published accuracy for %s."
WORDS_ROW_FINER = ("This distance is shown to the whole kilometer; JPL's published "
                   "accuracy for %s is finer.")
WORDS_SIGMA = ("This distance is rounded to JPL's uncertainty for %s's position on this "
               "date, at three standard deviations.")
WORDS_SIGMA_FINER = ("This distance is shown to the whole kilometer; JPL's uncertainty "
                     "for %s's position on this date is finer.")
WORDS_MASSES = ("This distance is rounded to match the published uncertainty in the "
                "masses of Pluto and Charon, from which its error is worked out.")
WORDS_CENTER = "This body is the center of the plot."
# Sentence F (Tony, 2026-11-30, 19:43): a moon printed by its class row.
# The place is the row's own, in kilometres (place_words).
WORDS_CLASS = ("Taken from JPL and rounded to %s: other researchers' figures, not "
               "JPL's, for how finely this position is known.")
FALLBACK_WORDS = {'craft': WORDS_CRAFT, 'checked': WORDS_CHECKED, 'unread': WORDS_UNREAD,
                  'not_from_jpl': WORDS_NOT_FROM_JPL, 'not_included': WORDS_NOT_INCLUDED}
SPEED_FOUR = "The speed is shown to four figures; JPL states no uncertainty for it."
SPEED_SIGMA = "The speed is rounded to JPL's uncertainty in its velocity."
SPEED_SIGMA_FINER = ("The speed is shown to the meter per second; JPL's uncertainty in "
                     "its velocity is finer.")
SPEED_FLOOR = "The speed is shown to the meter per second; JPL states no uncertainty for it."
SPEED_NOT_INCLUDED = ("The speed is shown to four figures; JPL's own uncertainty for it is "
                      "not yet included.")
# Both ruled sentences at once, for a speed under 1 km/s whose figure was
# not fetched (the build's joining, said to Tony at his look).
SPEED_NOT_INCLUDED_FLOOR = ("The speed is shown to the meter per second; JPL's own "
                            "uncertainty for it is not yet included.")
SPEED_WORDS = {'four': SPEED_FOUR, 'sigma': SPEED_SIGMA, 'sigma_finer': SPEED_SIGMA_FINER,
               'floor': SPEED_FLOOR, 'not_included': SPEED_NOT_INCLUDED,
               'not_included_floor': SPEED_NOT_INCLUDED_FLOOR}
HOVER_WIDTH = 78   # a sentence's hover lines (orrery-coding-conventions, under 98)


def _floor_err_km():
    return HALF_UNIT * 10.0 ** DISTANCE_FLOOR_EXPONENT_KM


def _speed_floor_err_km_s():
    return HALF_UNIT * 10.0 ** SPEED_FLOOR_EXPONENT_KM_S


def _row_err_km(row_name):
    return HALF_UNIT * ROW_VALUES[row_name]


# ============================================================================
# WHO IS WHAT
# ============================================================================

def _entry(name, objects):
    for o in objects or ():
        if o.get('name') == name:
            return o
    return None


def parent_of(name, parent_planets):
    """The body a satellite orbits, from parent_planets; a barycentre key is
    used only when no body key lists it."""
    found = None
    for key, members in (parent_planets or {}).items():
        if name in members:
            if 'Barycenter' not in key:
                return key
            found = found or key
    return found


def is_local_pair(a, b, parent_planets):
    pp = parent_planets or {}
    return a in pp.get(b, ()) or b in pp.get(a, ())


def is_small_body_fetch(object_id, id_type):
    """Is this a Horizons small-body target, which states its own
    uncertainty? orbital_period's test by id_type, plus a small-body
    record number (9 followed by seven digits), whatever its id_type: a
    comet pinned by record can be listed with id_type 'id'."""
    if object_id is None:
        return False
    if _is_small_body(object_id, id_type):
        return True
    return bool(re.match(r'^9\d{7}$', str(object_id).strip()))


def _finite_positive(x):
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return x if (math.isfinite(x) and x > 0) else None


def body_kind(name, center_name, objects, parent_planets, obj_data=None):
    """
    One of: 'sun', 'planet', 'moon' (Earth's), 'satellite', 'small_body',
    'small_body_other_record', 'craft', 'lagrange', 'not_from_jpl',
    'unstated' (a barycentre, or a body no other kind fits).
    """
    if obj_data is not None and (obj_data.get('analytical_position')
                                 or obj_data.get('not_fetched_for_date')):
        return 'not_from_jpl'
    if name == 'Sun':
        return 'sun'
    if name in PUBLISHED_ROW_NAMES:
        return 'planet'
    if name == 'Moon':
        return 'moon'
    entry = _entry(name, objects) or {}
    otype = entry.get('object_type')
    if otype in ('hypothetical', 'exoplanet', 'exo_host_star', 'exo_binary_star',
                 'exo_barycenter'):
        return 'not_from_jpl'
    if otype == 'satellite':
        return 'satellite'
    if otype == 'lagrange_point':
        return 'lagrange'
    fetch_id, fetch_type = entry.get('id'), entry.get('id_type')
    if 'helio_id' in entry:
        if center_name == 'Sun':
            # palomas_orrery.py fetches these by their small-body solution
            # in a Sun-centred plot.
            fetch_id, fetch_type = entry['helio_id'], 'smallbody'
        elif is_small_body_fetch(entry['helio_id'], 'smallbody'):
            # From any other centre the system's record is fetched, which
            # carries no uncertainty; JPL states one for the small body.
            return 'small_body_other_record'
    if is_small_body_fetch(fetch_id, fetch_type):
        return 'small_body'
    if otype == 'trajectory':
        return 'craft'
    return 'unstated'


# The sides of a pair. Each is one body's own share of what the distance's
# figures rest on:
#   reference  the Sun, which adds nothing
#   sourced    an error from a source: err_km, and words saying whose
#              ('row', 'sigma', 'masses' or 'class')
#   whole      a Lagrange point: the whole kilometre (ruling 6)
#   fallback   no source: why ('craft', 'checked', 'unread', 'predicted',
#              'not_from_jpl', or 'not_included' where JPL holds a figure
#              the orrery did not get), and for a moon seen from afar its
#              planet's row as a lower bound

def _sourced_side(name, err_km, who, words, orbit_words=None, speed_err_km_s=None):
    return {'kind': 'sourced', 'name': name, 'err_km': err_km, 'who': who,
            'words': words, 'orbit_words': orbit_words or "%s's orbit" % who,
            'speed_err_km_s': speed_err_km_s}


def _row_side(name, row, who, orbit_words=None):
    side = _sourced_side(name, _row_err_km(row), who, 'row', orbit_words)
    side['row'] = row
    return side


def _class_side(name):
    """A moon's side by its class row (L-558): other researchers' figures."""
    row = CLASS_ROW_NAMES[name]
    side = _sourced_side(name, _row_err_km(row), name, 'class')
    side['row'] = row
    return side


def _own_satellite_side(name, parent):
    """A moon's side by its own row: JPL's (SATELLITE_ROW_NAMES) or other
    researchers' (CLASS_ROW_NAMES)."""
    if name in CLASS_ROW_NAMES:
        return _class_side(name)
    return _row_side(name, SATELLITE_ROW_NAMES[name], name,
                     "%s's orbit around %s" % (name, parent))


def place_words(row_name):
    """A row's place in words for sentence F: "the nearest 10 km"."""
    return 'the nearest {:,} km'.format(int(round(ROW_VALUES[row_name])))


def _whole_side(name):
    return {'kind': 'whole', 'name': name, 'err_km': _floor_err_km()}


def _fallback_side(name, why, lower=None):
    return {'kind': 'fallback', 'name': name, 'why': why, 'lower': lower}


def _checked(name):
    if name in CHECKED_NAMES:
        return 'checked'
    return 'predicted' if name in PREDICTED_PAST_SPAN else 'unread'


def _side(name, role, center_name, obj_data, objects, parent_planets):
    """One side of the pair: what that body's own position rests on."""
    kind = body_kind(name, center_name, objects, parent_planets,
                     obj_data if role == 'body' else None)
    if kind == 'sun':
        # The Sun adds nothing on either side: a planet's published
        # accuracy is the accuracy of its orbit about the Sun.
        return {'kind': 'reference', 'name': name}
    if kind == 'planet':
        return _row_side(name, PUBLISHED_ROW_NAMES[name], name)
    if kind == 'moon':
        # About the Sun the Moon is Earth's orbit plus the Moon's about
        # Earth; both are published, and the larger governs.
        earth_row = PUBLISHED_ROW_NAMES['Earth']
        if _row_err_km(earth_row) >= _row_err_km(MOON_ROW_NAME):
            return _row_side(name, earth_row, 'Earth')
        return _row_side(name, MOON_ROW_NAME, 'the Moon')
    if kind == 'satellite':
        parent = parent_of(name, parent_planets)
        own = SATELLITE_ROW_NAMES.get(name) or CLASS_ROW_NAMES.get(name)
        if own and parent in PUBLISHED_ROW_NAMES:
            # L-514: about the Sun a moon with its own row is its planet's
            # orbit plus its own about the planet; the larger governs. L-558:
            # a class row the same way.
            planet_row = PUBLISHED_ROW_NAMES[parent]
            if _row_err_km(planet_row) >= _row_err_km(own):
                return _row_side(name, planet_row, parent)
            return _own_satellite_side(name, parent)
        # A moon with no row: four figures. Its planet's row stays a lower
        # bound (statement 3: the moon's own error is not known from afar).
        lower = (_row_side(name, PUBLISHED_ROW_NAMES[parent], parent)
                 if parent in PUBLISHED_ROW_NAMES else None)
        return _fallback_side(name, _checked(name), lower)
    if kind == 'small_body':
        sig = (obj_data or {}).get('position_uncertainty') if role == 'body' else None
        err = _finite_positive(sig.get('range_3sigma_km')) if sig else None
        if err is not None:
            return _sourced_side(name, err, name, 'sigma',
                                 speed_err_km_s=_finite_positive(sig.get('speed_3sigma_km_s')))
        # L-399, L-484: JPL answered the 2xr question and its uncertainty
        # column read "n.a." (or zero), so JPL states none: the fallback.
        # A failed question leaves a record carrying 'missing' and no figure
        # field; that one, or no record at all, is a figure JPL holds and
        # the orrery did not get: four figures, and words that say so
        # (Tony, 2026-11-29, 12:12 and 13:18).
        if (isinstance(sig, dict) and 'range_3sigma_km' in sig
                and 'missing' not in sig):
            return _fallback_side(name, _checked(name))
        return _fallback_side(name, 'not_included')
    if kind == 'small_body_other_record':
        return _fallback_side(name, 'not_included')
    if kind == 'craft':
        return _fallback_side(name, 'craft')
    if kind == 'lagrange':
        return _whole_side(name)
    if kind == 'not_from_jpl':
        return _fallback_side(name, 'not_from_jpl')
    return _fallback_side(name, 'unread')


def _combine(sides, center_name):
    """What a pair's figures rest on, from its two sides."""
    sides = [s for s in sides if s['kind'] != 'reference']
    acc = {'center': center_name, 'src': None, 'speed_err_km_s': None}
    fallbacks = [s for s in sides if s['kind'] == 'fallback']
    numeric = [s for s in sides if s['kind'] in ('sourced', 'whole')]
    numeric += [s['lower'] for s in fallbacks if s.get('lower')]
    if numeric:
        # The larger error governs; at a tie a Lagrange point's own words win.
        acc['src'] = max(numeric, key=lambda s: (s['err_km'], s['kind'] == 'whole'))
    if fallbacks:
        # A figure JPL holds and the orrery did not get is said first,
        # whichever side it is on.
        whys = [f['why'] for f in fallbacks]
        why = 'not_included' if 'not_included' in whys else whys[0]
        acc.update(state='fallback', why=why,
                   why_name=fallbacks[whys.index(why)]['name'])
    elif acc['src'] is None:
        acc.update(state='fallback', why='unread')
    else:
        acc['state'] = 'sourced'
        # JPL's error for the speed itself, where the body's own figure
        # sets the distance (ruling 3).
        acc['speed_err_km_s'] = acc['src'].get('speed_err_km_s')
    return acc


def resolve_accuracy(obj_name, center_name, obj_data, objects, parent_planets):
    """
    What the figures rest on, for one body seen from one centre, with the
    position record it was fetched in (so keyed by body, centre and date).

    Returns a dict:
        state   'sourced', 'fallback' or 'center'
        center  the plot's centre (au leads from the Sun)
        src     for 'sourced', and for 'fallback' where a source is a
                lower bound: the side whose error governs, with err_km,
                who, words ('row', 'sigma', 'masses', 'class'), orbit_words, or
                kind 'whole' for a Lagrange point; else None
        why     for 'fallback': 'craft', 'checked', 'unread', 'predicted',
                'not_from_jpl' or 'not_included', which sentence it says
        why_name  for 'fallback': the body whose reason that is (the ring
                moons' sentence names it)
        speed_err_km_s  JPL's 3-sigma error for the speed itself, or None
    """
    if obj_name == center_name:
        return {'state': 'center', 'center': center_name, 'src': None,
                'speed_err_km_s': None}
    if is_local_pair(obj_name, center_name, parent_planets):
        pair = {obj_name, center_name}
        if len(pair) == 2 and pair <= EARTH_MOON_SYSTEM:
            # Inside the Earth-Moon system every distance is the Moon's
            # orbit about Earth, or a fixed share of it.
            side = _row_side('Moon', MOON_ROW_NAME, 'the Moon',
                             "the Moon's orbit around Earth")
            return _combine([side], center_name)
        moon = obj_name if obj_name in (parent_planets or {}).get(center_name, ()) else center_name
        host = center_name if moon == obj_name else obj_name
        if (moon, host) in PAIR_ROW_NAMES:
            row = PAIR_ROW_NAMES[(moon, host)]
            side = _sourced_side(moon, _row_err_km(row), moon, 'masses')
            side['row'] = row
        elif moon in SATELLITE_ROW_NAMES or moon in CLASS_ROW_NAMES:
            # L-514: a moon whose orbit about its planet JPL states an
            # accuracy for (Phobos and Deimos, MAR099), seen from its planet;
            # L-558: a moon by its class row (Jupiter's eight).
            side = _own_satellite_side(moon, host)
        else:
            side = _fallback_side(moon, 'checked' if moon in CHECKED_AROUND_PARENT
                                  else 'predicted' if moon in PREDICTED_PAST_SPAN
                                  else 'unread')
        return _combine([side], center_name)
    b = _side(obj_name, 'body', center_name, obj_data, objects, parent_planets)
    c = _side(center_name, 'centre', center_name, None, objects, parent_planets)
    return _combine([b, c], center_name)


# ============================================================================
# THE FIGURES AND THE LINES
# ============================================================================

def _finite(x):
    if isinstance(x, bool):
        return False
    try:
        return math.isfinite(float(x))
    except (TypeError, ValueError):
        return False


def _top(value):
    """The power of ten of a value's leading digit."""
    return int(math.floor(math.log10(abs(value))))


def _shared_count(counts):
    """Both units carry the count the more demanding of the two supports
    (the display style's (a))."""
    return max(counts)


def _au_leads(center_name):
    """au leads from the Sun; kilometres lead from any other centre (the
    display style's (d))."""
    return center_name == 'Sun'


def _own_count(value, err, floor_err):
    """The figures one unit earns alone: the Report test's place for its
    error, never finer than its floor, never fewer than one figure."""
    if not value:
        return 1
    p = max(report_exponent(max(err, floor_err)), report_exponent(floor_err))
    return _top(value) - min(p, _top(value)) + 1


def _source_count(value_km, err_km):
    """The count a sourced distance prints, in both units alike."""
    floor = _floor_err_km()
    return _shared_count([_own_count(value_km, err_km, floor),
                          _own_count(value_km / KM_PER_AU, err_km / KM_PER_AU,
                                     floor / KM_PER_AU)])


def figures_for(acc, value_km):
    """(figures, what set them) for one distance: 'source' or 'fallback'.
    On the fallback a source that is coarser than four figures (a lower
    bound, or the centre's row) sets them instead, and its words say so."""
    value_km = abs(value_km)
    src = (acc or {}).get('src')
    n_src = _source_count(value_km, src['err_km']) if (src and value_km) else None
    if (acc or {}).get('state') == 'sourced' and n_src is not None:
        return n_src, 'source'
    if n_src is not None and n_src < FALLBACK_FIGURES:
        return n_src, 'source'
    return FALLBACK_FIGURES, 'fallback'


def _place_at(value, n, floor_err):
    """The place n figures of value reach, never finer than the floor."""
    floor_place = report_exponent(floor_err)
    if not value:
        return max(0, floor_place)
    return max(_top(value) - n + 1, floor_place)


def _plain(value, place):
    """value at the power-of-ten place, a plain decimal with thousands
    separators; no scientific notation."""
    if place >= 0:
        unit = 10 ** place
        return '{:,}'.format(int(round(value / unit)) * unit)
    s = '%.*f' % (-place, value)
    neg = s.startswith('-')
    whole, _, frac = s.lstrip('-').partition('.')
    return ('-' if neg else '') + '{:,}'.format(int(whole)) + '.' + frac


def _million_km_text(value_km, place):
    """A distance in millions of kilometres, at a place counted in km
    (six decimals are the whole kilometre)."""
    unit = 10.0 ** place
    rounded = round(value_km / unit) * unit
    return '%s million km' % _plain(rounded / KM_PER_MILLION_KM,
                                    -max(0, int(round(math.log10(KM_PER_MILLION_KM))) - place))


def _au_text(value_au, place):
    return '%s au' % _plain(value_au, place)


def _pair_text(value_km, n, center_name, ref_km=None):
    """One distance in both units, n figures each (of ref_km where the
    value is a difference), au first from the Sun."""
    ref = abs(value_km if ref_km is None else ref_km)
    floor = _floor_err_km()
    if not ref:
        texts = ('0 au', '0 million km')
    else:
        texts = (_au_text(value_km / KM_PER_AU, _place_at(ref / KM_PER_AU, n, floor / KM_PER_AU)),
                 _million_km_text(value_km, _place_at(ref, n, floor)))
    if _au_leads(center_name):
        return '%s (%s)' % texts
    return '%s (%s)' % (texts[1], texts[0])


def speed_error_km_s(acc, distance_km, speed_km_s):
    """
    The speed's error and what sets its figures: (err, 'sigma') or
    (err, 'sigma_finer') where JPL states an error for the speed itself,
    else (None, 'four') -- four figures (ruling 3); 'floor' where the
    metre a second, not four figures, sets them, a speed under 1 km/s
    (Tony, 2026-11-29, 12:12); 'not_included' and 'not_included_floor'
    where JPL's figure was not fetched (13:18).
    """
    acc = acc or {}
    sig = acc.get('speed_err_km_s') if acc.get('state') == 'sourced' else None
    floor = _speed_floor_err_km_s()
    if sig:
        return max(sig, floor), ('sigma_finer' if sig <= floor else 'sigma')
    slow = (_finite(speed_km_s) and bool(float(speed_km_s))
            and _top(float(speed_km_s)) - (FALLBACK_FIGURES - 1) < report_exponent(floor))
    if acc.get('state') == 'fallback' and acc.get('why') == 'not_included':
        return None, ('not_included_floor' if slow else 'not_included')
    return None, ('floor' if slow else 'four')


SPEED_UNITS = {'km/s': 1.0, 'km/hr': S_PER_HOUR, 'au/day': S_PER_DAY / KM_PER_AU}
# Source: derived, not measured -- the factors from km/s are the store's
# Source+: own rows S_PER_HOUR, S_PER_DAY and KM_PER_AU (constants_new.py,
# Source+: imported above); no number is typed here but the 1 of km/s.


def _speed_texts(speed_km_s, err):
    """The speed in km/s, km/hr and au/day, all to one count: four, or what
    JPL's error for the speed earns; never finer than a metre a second."""
    floor = _speed_floor_err_km_s()
    if err is None:
        n = FALLBACK_FIGURES
    else:
        n = _shared_count([_own_count(speed_km_s * k, err * k, floor * k)
                           for k in SPEED_UNITS.values()])
    return dict((u, _plain(speed_km_s * k, _place_at(speed_km_s * k, n, floor * k)))
                for u, k in SPEED_UNITS.items())


def _wrap(sentence):
    return textwrap.wrap(sentence, HOVER_WIDTH)


def _distance_sentence(acc, governs='fallback'):
    """The one distance sentence: the one for what set the rounding
    (ruling 4), as hover lines."""
    state = acc['state']
    if state == 'center':
        return [WORDS_CENTER]
    src = acc.get('src')
    if (state == 'fallback' and governs != 'source') or src is None:
        if acc.get('why') == 'predicted':
            return _wrap(predicted_words(acc['why_name']))
        return _wrap(FALLBACK_WORDS[acc.get('why', 'unread')])
    if src['kind'] == 'whole':
        return _wrap(WORDS_LAGRANGE)
    finer = src['err_km'] <= _floor_err_km()
    if src['words'] == 'masses':
        return _wrap(WORDS_MASSES)
    if src['words'] == 'class':
        return _wrap(WORDS_CLASS % place_words(src['row']))
    if src['words'] == 'sigma':
        return _wrap((WORDS_SIGMA_FINER if finer else WORDS_SIGMA) % src['who'])
    return _wrap((WORDS_ROW_FINER if finer else WORDS_ROW) % src['orbit_words'])


def distance_speed_lines(acc, distance_au, speed_au_per_day, center_name,
                         center_radius_km):
    """
    The hover's distance and speed lines, in order, each without <br>:
    the distance in both units, the light time, the distance to the
    centre's surface, the speed, then one sentence for the distance and
    one for the speed.
    """
    state = acc['state']
    lines = []
    is_center = state == 'center'
    governs = 'fallback'
    if _finite(distance_au):
        dist_km = float(distance_au) * KM_PER_AU
        n, governs = (1, 'center') if (is_center or not dist_km) else figures_for(acc, dist_km)
        lines.append('Distance from Center: %s' % _pair_text(dist_km, n, center_name))
        # One light-time line: light-minutes under an hour, light-hours
        # above, to the same count.
        floor = _floor_err_km()
        lh_per_km = 1.0 / SPEED_OF_LIGHT_KM_S / S_PER_HOUR
        if dist_km * lh_per_km < 1:
            per_km, unit = lh_per_km * 60.0, 'light-minutes'
        else:
            per_km, unit = lh_per_km, 'light-hours'
        lines.append('Distance: %s %s' % (
            _plain(dist_km * per_km, _place_at(dist_km * per_km, n, floor * per_km)), unit))
        if not is_center and center_radius_km:
            surf = dist_km - center_radius_km
            n_s = figures_for(acc, surf)[0] if surf else 1
            s = _pair_text(surf, n_s, center_name)
            if surf < 0:
                s += ' (below mean datum)'
            lines.append('Distance to Center Surface: %s' % s)
    else:
        lines.append('Distance from Center: N/A')
        lines.append('Distance: N/A light-minutes')

    speed_from = None
    if _finite(speed_au_per_day):
        km_s = float(speed_au_per_day) * KM_PER_AU / S_PER_DAY
        err, speed_from = speed_error_km_s(acc, None, km_s)
        t = _speed_texts(km_s, err)
        lines.append('Velocity: %s au/day' % t['au/day'])
        lines.append('Velocity: %s km/hr (%s km/sec)' % (t['km/hr'], t['km/s']))
    else:
        lines.append('Velocity: N/A au/day')
        lines.append('Velocity: N/A km/hr (N/A km/sec)')
    lines += _distance_sentence(acc, governs)
    if speed_from is not None and not is_center:
        lines += _wrap(SPEED_WORDS[speed_from])
    return lines


# ============================================================================
# ORBITS AND MARKERS (L-401's second slice, with L-431 build 2)
# ============================================================================
#
# A marker on an orbit prints its distances to the same digits as the body
# it belongs to, by the same formatter as the body hover, so the two never
# disagree. An element the orbit merely repeats from Horizons (a, e, i,
# omega, Omega, Tp) is printed as Horizons gave it: never re-rounded, never
# widened (the L-431 build 2 brief, section 2a).

def as_given(x):
    """An element repeated from Horizons, printed as given: the shortest
    plain decimal that reads back to the stored number, so no digit is
    dropped and none is added. A value that is not a finite number is
    printed as it is."""
    try:
        v = float(x)
    except (TypeError, ValueError):
        return str(x)
    if not math.isfinite(v):
        return str(x)
    import numpy as np
    return np.format_float_positional(v, unique=True, trim='-')


def accuracy_for(obj_name, center_name, obj_data=None, objects=None,
                 parent_planets=None):
    """resolve_accuracy for a hover built where the object list and the
    parent map are not passed in: they default to the orrery's own
    (celestial_objects.OBJECT_DEFINITIONS, orbital_elements.parent_planets).
    obj_data is the body's position record, which carries a small body's
    uncertainty for its date; without it a small body's figure is "not
    included here", as in the animation's body hover."""
    if objects is None:
        from celestial_objects import OBJECT_DEFINITIONS as objects
    if parent_planets is None:
        from orbital_elements import parent_planets
    return resolve_accuracy(obj_name, center_name, obj_data, objects, parent_planets)


def accuracy_not_from_jpl(center_name=None):
    """What the figures rest on for a position not taken from JPL at all
    (the Moon's analytical orbit): four figures, with its own words."""
    return {'state': 'fallback', 'why': 'not_from_jpl', 'center': center_name,
            'src': None, 'speed_err_km_s': None}


def _acc(acc):
    return acc if acc is not None else {'state': 'fallback', 'why': 'unread',
                                        'center': None, 'src': None}


def au_text(acc, distance_au, of_au=None):
    """A computed distance in au, with the figures the rule earns; 'N/A au'
    for a value that is not a finite number. of_au: the distance whose
    figures set the place, for a difference between two distances."""
    if not _finite(distance_au):
        return 'N/A au'
    v = float(distance_au)
    ref = abs(float(of_au)) if _finite(of_au) else abs(v)
    if not ref:
        return '0 au'
    n, _gov = figures_for(_acc(acc), ref * KM_PER_AU)
    return _au_text(v, _place_at(ref, n, _floor_err_km() / KM_PER_AU))


def km_text(acc, distance_km, of_km=None):
    """A computed distance in millions of kilometres, with the figures the
    rule earns, never finer than a whole kilometre; 'N/A km' for a value
    that is not a finite number. of_km as of_au above."""
    if not _finite(distance_km):
        return 'N/A km'
    v = float(distance_km)
    ref = abs(float(of_km)) if _finite(of_km) else abs(v)
    if not ref:
        return '0 million km'
    n, _gov = figures_for(_acc(acc), ref)
    return _million_km_text(v, _place_at(ref, n, _floor_err_km()))


def distance_text(acc, distance_au):
    """One computed distance in both units, as the body hover prints it:
    au first from the Sun, millions of kilometres first from any other
    centre."""
    if not _finite(distance_au):
        return 'N/A'
    km = float(distance_au) * KM_PER_AU
    n = figures_for(_acc(acc), km)[0] if km else 1
    return _pair_text(km, n, _acc(acc).get('center'))


def surface_text(acc, distance_au, center_name):
    """The distance from the centre's surface, one radius out, as the body
    hover measures it (Tony's ruling, restated 2026-10-12); None when the
    centre has no radius in CENTER_BODY_RADII."""
    from constants_new import CENTER_BODY_RADII
    radius_km = CENTER_BODY_RADII.get(center_name)
    if not radius_km or not _finite(distance_au):
        return None
    surf_km = float(distance_au) * KM_PER_AU - radius_km
    n = figures_for(_acc(acc), surf_km)[0] if surf_km else 1
    s = _pair_text(surf_km, n, center_name)
    if surf_km < 0:
        s += ' (below mean datum)'
    return s


def speed_text(acc, speed_km_s, distance_km):
    """'X km/s (Y au/day)': a computed speed, by the body hover's speed rule
    (ruling 3: four figures unless JPL states an error for the speed
    itself)."""
    if not _finite(speed_km_s):
        return 'N/A km/s (N/A au/day)'
    err, _why = speed_error_km_s(acc, distance_km, float(speed_km_s))
    t = _speed_texts(float(speed_km_s), err)
    return '%s km/s (%s au/day)' % (t['km/s'], t['au/day'])


def accuracy_lines(acc, distance_au=None):
    """The body hover's one distance sentence, each line without <br>. A
    marker carries it under its distances. distance_au, where given,
    decides whether a coarser source sets the figures on the fallback."""
    if acc is None:
        return []
    governs = 'fallback'
    if _finite(distance_au) and float(distance_au):
        governs = figures_for(acc, float(distance_au) * KM_PER_AU)[1]
    return _distance_sentence(acc, governs)


# A Keplerian orbit's near and far distance: three figures, or fewer where
# the position's error earns fewer (the brief's ruling 7; Tony, 2026-11-29,
# 14:12). The body's own error does not fit an orbit's far ends
# (statement 3), so it can only take figures away.

def orbit_figures_for(acc, value_km):
    """(figures, what set them) for a Keplerian near or far distance:
    'source' where the source earns fewer than three, else 'orbit'."""
    value_km = abs(value_km)
    src = (acc or {}).get('src')
    if src and value_km:
        n_src = _source_count(value_km, src['err_km'])
        if n_src < ORBIT_FIGURES:
            return n_src, 'source'
    return ORBIT_FIGURES, 'orbit'


def orbit_au_text(acc, distance_au):
    """A Keplerian near or far distance in au, three figures (ruling 7)."""
    if not _finite(distance_au):
        return 'N/A au'
    v = float(distance_au)
    if not v:
        return '0 au'
    n, _gov = orbit_figures_for(acc, v * KM_PER_AU)
    return _au_text(v, _place_at(abs(v), n, _floor_err_km() / KM_PER_AU))


def orbit_km_text(acc, distance_km):
    """A Keplerian near or far distance in millions of kilometres, three
    figures (ruling 7)."""
    if not _finite(distance_km):
        return 'N/A km'
    v = float(distance_km)
    if not v:
        return '0 million km'
    n, _gov = orbit_figures_for(acc, v)
    return _million_km_text(v, _place_at(abs(v), n, _floor_err_km()))


def orbit_distance_text(acc, distance_au):
    """A Keplerian near or far distance in both units, three figures, au
    first from the Sun (ruling 7)."""
    if not _finite(distance_au):
        return 'N/A'
    km = float(distance_au) * KM_PER_AU
    n = orbit_figures_for(acc, km)[0] if km else 1
    return _pair_text(km, n, _acc(acc).get('center'))


def orbit_surface_text(acc, distance_au, center_name):
    """The surface distance under a Keplerian near or far distance, to the
    same three figures (the build's reading: it is that distance less one
    radius); None when the centre has no radius."""
    from constants_new import CENTER_BODY_RADII
    radius_km = CENTER_BODY_RADII.get(center_name)
    if not radius_km or not _finite(distance_au):
        return None
    surf_km = float(distance_au) * KM_PER_AU - radius_km
    n = orbit_figures_for(acc, surf_km)[0] if surf_km else 1
    s = _pair_text(surf_km, n, center_name)
    if surf_km < 0:
        s += ' (below mean datum)'
    return s


def orbit_accuracy_lines(acc, distance_au=None):
    """The one sentence under a Keplerian near or far distance: the
    orbit's, unless the source earns fewer than three figures, when the
    source's own sentence says what set them."""
    if acc is None:
        return []
    if _finite(distance_au) and float(distance_au):
        if orbit_figures_for(acc, float(distance_au) * KM_PER_AU)[1] == 'source':
            return _distance_sentence(acc, 'source')
    return _wrap(WORDS_ORBIT)


# ============================================================================
# FETCHING A SMALL BODY'S UNCERTAINTY WITH ITS POSITION (Horizons, 2xr)
# ============================================================================

# Horizons' column names for the 2xr table, read by name and never by
# position (read live 2026-10-12 for 2P/Encke and 90377 Sedna through the
# chat's web-fetch tool). With OUT_UNITS='AU-D' the position columns are
# in AU and the velocity columns in AU/day, uncertainties included.
STATE_COLUMNS = ('X', 'Y', 'Z', 'VX', 'VY', 'VZ')
SIGMA_COLUMNS = ('R_s', 'VR_s', 'VT_s', 'VN_s')


def _num(tok):
    tok = tok.strip()
    if not tok or tok.lower().strip('.') in ('n.a', 'na'):
        return None
    try:
        return float(tok)
    except ValueError:
        return None


def parse_vectors_2xr(text):
    """
    The rows of a Horizons vector table, as dicts keyed by column name.
    Raises ValueError, quoting Horizons, when there is no data block.
    """
    lines = text.split('\n')
    try:
        soe = next(i for i, ln in enumerate(lines) if '$$SOE' in ln)
        eoe = next(i for i, ln in enumerate(lines) if '$$EOE' in ln)
    except StopIteration:
        snippet = ' | '.join(ln.strip() for ln in lines if ln.strip())[:400]
        raise ValueError('Horizons returned no vector table: %s' % snippet)
    header = None
    for ln in reversed(lines[:soe]):
        if 'JDTDB' in ln and ',' in ln:
            header = ln
            break
    if header is None:
        raise ValueError('Horizons vector table has no column header')
    names = [h.strip() for h in header.split(',')]
    if names and 'JDTDB' in names[0] and 'Calendar' in names[0]:
        names = ['JDTDB', 'Calendar Date (TDB)'] + names[1:]
    rows = []
    for ln in lines[soe + 1:eoe]:
        if not ln.strip() or 'Cut-off' in ln:
            continue
        toks = ln.split(',')
        row = {}
        for name, tok in zip(names, toks):
            if name:
                row[name] = tok.strip() if name.startswith('Calendar') else _num(tok)
        rows.append(row)
    missing = [c for c in STATE_COLUMNS if c not in names]
    if missing:
        raise ValueError('Horizons vector table lacks columns %s' % ', '.join(missing))
    return rows


def uncertainty_record(row, body_id, location, jd):
    """The hover's error record from one 2xr row, keyed by body, centre and
    date. Fields carry the sigma level in their names."""
    # A sigma of zero, or one that is not a number, is no figure.
    r_s = _finite_positive(row.get('R_s'))
    v = [row.get(c) for c in ('VR_s', 'VT_s', 'VN_s')]
    v = [x if (x is not None and math.isfinite(x) and x >= 0) else None for x in v]
    rec = {
        'source': "JPL Horizons vector table 2xr, 1-sigma columns times %d" % SIGMA_MULTIPLE,
        'key': {'body': str(body_id), 'center': str(location), 'jd': jd},
        'range_1sigma_au': r_s,
        'velocity_1sigma_rtn_au_per_day': v,
        'range_3sigma_km': (SIGMA_MULTIPLE * r_s * KM_PER_AU) if r_s is not None else None,
        'speed_3sigma_km_s': None,
    }
    if all(x is not None for x in v) and any(x > 0 for x in v):
        combined = math.sqrt(sum(x * x for x in v))
        rec['speed_3sigma_km_s'] = (SIGMA_MULTIPLE * combined * KM_PER_AU
                                    / (S_PER_DAY))
    return rec


def fetch_small_body_state(object_id, id_type, location, jd, timeout=60):
    """
    One Horizons vector query for a small body at one date, asking for the
    2xr table: the position and velocity, and their 1-sigma uncertainties,
    in the same answer. astroquery 0.4.11 sets no VEC_TABLE and cannot
    parse the extra columns, so the request is the payload astroquery
    builds, with VEC_TABLE added, sent directly. No extra query.

    Returns (state, uncertainty_record): state has x, y, z (AU), vx, vy,
    vz (AU/day), range (AU) and range_rate (AU/day). Raises on failure:
    jpl_outcome.JplTargetError when JPL answers that the target is unknown
    or ambiguous (L-512, ruling 1), requests' own errors when JPL cannot be
    reached, ValueError for an answer with no usable table.
    """
    import requests
    from astroquery.jplhorizons import Horizons, conf
    h = Horizons(id=object_id, id_type=id_type, location=location, epochs=[jd])
    payload = h.vectors(get_query_payload=True)
    payload['VEC_TABLE'] = "'2xr'"
    payload['OBJ_DATA'] = 'NO'
    resp = requests.get(conf.horizons_server, params=payload, timeout=timeout)
    resp.raise_for_status()
    if '$$SOE' not in resp.text:
        # L-512 A2: JPL's definite answer about the target, read as
        # astroquery reads it, so both routes sort the same words alike.
        from jpl_outcome import outcome_of_text, JplTargetError
        said = outcome_of_text(resp.text)
        if said is not None:
            snippet = ' | '.join(ln.strip() for ln in resp.text.split('\n')
                                 if ln.strip())[:400]
            raise JplTargetError(said, 'Horizons: %s' % snippet)
    rows = parse_vectors_2xr(resp.text)
    if not rows:
        raise ValueError('Horizons returned an empty vector table')
    row = rows[0]
    x, y, z = row['X'], row['Y'], row['Z']
    vx, vy, vz = row['VX'], row['VY'], row['VZ']
    if None in (x, y, z, vx, vy, vz):
        raise ValueError('Horizons vector table has an empty state column')
    rng = math.sqrt(x * x + y * y + z * z)
    state = {'x': x, 'y': y, 'z': z, 'vx': vx, 'vy': vy, 'vz': vz,
             'range': rng,
             'range_rate': (x * vx + y * vy + z * vz) / rng if rng else 0.0}
    return state, uncertainty_record(row, object_id, location, jd)
