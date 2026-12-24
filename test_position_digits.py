"""
test_position_digits.py - the orrery's body hover prints each distance and
speed with the figures its errors earn, by the rule "a digit is earned"
(L-560), and proof that this check can fail.

The body hover (visualization_utils.format_detailed_hover_text, which the
static plot, the animation and the social export all use) prints by what
position_accuracy.py works out. This file builds the hover for a fixed set
of bodies and centres, offline, and judges every distance and speed line,
and the one sentence under each, against what it works out ITSELF: from
the rows in constants_new.py read by name, from the fixture's own 3-sigma
figures, from the stated floors, and from the rule's words typed here. It
shares no arithmetic and no sentence with position_accuracy.py, so a fault
there shows here.

THE RULE IT HOLDS (provenance-discipline, A Computed Position Prints What
Its Errors Earn, and the build brief
documentation/COORD_L560_digit_is_earned_build_brief_20261128.md, section
2; Tony's ruling of 2026-11-29 on the bodies the rulings did not name):
    a body with a source   the figures that source earns, more than four
                           or fewer, never finer than a whole kilometre;
                           the au and the kilometres carry the same count,
                           the larger of the two each earns alone
    no source              four figures (the fallback), and one sentence
                           for why: a spacecraft's, sentence 8 where a
                           check is on record, sentence 5 where none is,
                           and new words for a position not from JPL
    a Lagrange point       the whole kilometre and "JPL states no accuracy
                           for this position."
    JPL holds an error the orrery did not get (a failed or never-asked
                           question): no distance, sentence 9, no speed
    a speed                four figures unless JPL states an error for the
                           speed itself; never finer than one metre per
                           second
    the display            every distance in millions of kilometres with
                           au beside it as a plain decimal; au first from
                           the Sun, kilometres first from any other centre

It first plants a fault for each thing it must catch, and requires the
right finding, by name:

    planted                                      must be caught as
    Jupiter's row read ten times finer           PLANET FINER THAN ITS ROW
    a missing sigma turned into a tiny one       NUMBER WHERE NONE IS EARNED
    the kilometre floor moved to metres          FINER THAN THE FLOOR
    the light-time line left out                 LINE DROPPED
    a typed sky value put back                   TYPED SKY VALUE
    the speed's floor moved to a millimetre/s    SPEED FINER THAN ITS ERROR
    fetch_position's 2xr call removed            DISPATCH
    the 2xr columns read by position             2XR READ BY POSITION
    the plot's centre ignored                    CENTRE IGNORED
    a zero sigma taken as a figure               ZERO SIGMA TAKEN AS A FIGURE
    a Voyager's sky angle setting its distance   SPACECRAFT NOT ON THE FALLBACK
    the surface line dropped for a giant planet  SURFACE LINE DROPPED
    the small-body database named for a planet   DATABASE MENTIONED FOR A PLANET OR MOON
    another body's period printed as the body's  TARGET WORDS DROPPED
    JPL's "n.a." said as not included            JPL'S NONE SAID AS NOT INCLUDED
    a failed question given a number             A FAILED QUESTION GIVEN A NUMBER
    a British spelling put back in a hover       RETIRED WORDS
    the period's old year sentence put back      PERIOD REASON NOT THE RULED WORDS
    the export's reason worded apart             EXPORT REASON NOT THE HOVER'S
    kilometres printed whole, not in millions    NOT IN MILLIONS OF KM
    each unit keeping only its own count         FEWER FIGURES THAN EARNED
    au put first near a body                     UNITS IN THE WRONG ORDER
    the fallback printed to the whole kilometre  FALLBACK NOT FOUR FIGURES
    Pluto's and Charon's row not used            PLUTO AND CHARON NOT BY THEIR ROW
    sentence 8 given to a moon nobody checked    CHECKS CLAIMED WHERE NONE WAS MADE
    a Lagrange point put on the fallback         LAGRANGE POINT NOT TO THE WHOLE KILOMETRE
    a removed class row still read               A REMOVED ROW STILL READ
    a class figure printed for a Jupiter moon    CLASS FIGURE PRINTED
    Callisto given sentence 8                    CHECKS CLAIMED WHERE NONE WAS MADE
    Titan's row dropped, sentence 8 back         CHECKS CLAIMED WHERE NONE WAS MADE
    a ring moon given sentence 5                 PREDICTION NOT SAID
    the prediction's year not Cassini's end      PREDICTION NOT SAID
    Triton given the ring moons' sentence        PREDICTION CLAIMED
    the four-figures half served to the website  FOUR FIGURES SERVED
    the export written without Pan's prediction  PREDICTION NOT SERVED
    the prediction's sources left off            PREDICTION SOURCE MISSING

Then it judges the real code: the fixtures, a pair from either end, every
listed object from the Sun, Earth and Neptune, odd inputs, the recorded
2xr answer, the period sentences and the dispatch. The last line starts
"POSITION DIGITS:", which the maintenance run quotes, and says what was
compared and how many hovers were examined.

Run (VS Code Run button, or):
    python test_position_digits.py

Never contacts Horizons. Live behaviour is the maintenance run's and
Tony's look.

Role: devtool
Domain: dev_tools

Module created: October 12, 2026 with Anthropic's Claude Opus 5.5 (L-401,
build 1).
Module updated: October 12 to November 15, 2026 with Anthropic's Claude
Opus 5.5 (L-401's look, L-445, L-399 and L-484, L-513, L-535: the surface
line, the period's words, JPL's "n.a." against a failed question, the
period under a year, the period's reason; each with its planted fault).
Module updated: November 29, 2026 with Anthropic's Claude Opus 5.5 (L-560,
the rule's build, Part A: the check rewritten to the rule before the code,
and shown failing on the code of 32808d1d; the Voyagers' data-sheet case
and "Reading 1" for speeds retired with the rule they checked; Pluto and
Charon from their barycentre by their new row; seven planted faults
added.)
Module updated: November 30, 2026, evening, with Anthropic's Claude Opus
5.5 (L-558: Jupiter's eight by their class rows, sentence F typed from
Tony's ruling of 19:43; nine fixtures, Sedna seen from Io now by its own
sigma and from Triton on the fallback; two planted faults added.)
Module updated: December 1, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Part 2: the eight on four figures, Io, Europa and Ganymede with sentence 8
and Callisto, Metis, Adrastea, Amalthea and Thebe with sentence 5; Sedna
seen from Io back on Io's check; the four removed rows held absent; the
two class plants replaced by three: a removed row still read, a class
figure printed, Callisto given sentence 8.)
Module updated: December 2, 2026 with Anthropic's Claude Opus 5.5 (L-558,
the website build's Part 1, item 6b: sentence 8 typed in its plain
rewrite, Tony's ruling of 12:32.)
Module updated: December 4, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Saturn's fold, Part 4: what the objects export serves the website for
the ring moons -- the prediction sentence without its four-figures half
(Tony: "Send only the sentence I approved, without the four-figures
half"), and its sources -- held to the sentence typed here, in
position_accuracy.prediction_block and in data/objects_export.json, and
for no other body; three planted faults added.)
Module updated: December 5, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Uranus's fold, Part 3: fixtures for Uranus's moons -- Miranda and Oberon
by their own rows, URA182_<MOON>_POSITION_PLACE_KM, Portia on four
figures with the unread sentence, Ariel from the Sun by Uranus's row.)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-600: those
sentences in US spelling; the retired words name the old lines whole, and a
British spelling in a hover is a fault, planted.)
"""
import math
import os
import re
import sys
from contextlib import contextmanager

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import constants_new as cn
import celestial_coordinates
import position_accuracy as pa
from celestial_objects import OBJECT_DEFINITIONS
from orbital_elements import parent_planets
from visualization_utils import format_detailed_hover_text
import orbital_period

# ============================================================================
# THE CHECKER'S OWN ARITHMETIC AND WORDS (shares nothing with
# position_accuracy.py)
# ============================================================================

# The checker's own copies of the stated floors, as half-units, and of the
# fallback count, kept apart from position_accuracy.py on purpose so a
# fault there shows here.
FLOOR_KM = 0.5
# Source: provenance-discipline, A Computed Position Prints What Its
# Source+: Errors Earn, statement 1 -- "nothing finer than a whole
# Source+: kilometre"; half of one is the error.
SPEED_FLOOR_KM_S = 0.0005
# Source: the build brief of L-560, section 2, ruling 3 -- "never finer
# Source+: than 1 m/s"; half of it is the error.
FOUR = 4
# Source: provenance-discipline, statement 1 -- "FOUR FIGURES IS THE
# Source+: FALLBACK, NOT A CEILING".
DAY_S = cn.S_PER_DAY
AU = cn.KM_PER_AU
LM_KM = cn.SPEED_OF_LIGHT_KM_S * 60.0
LH_KM = cn.SPEED_OF_LIGHT_KM_S * 3600.0
MILLION = 1.0e6

# The bodies whose four figures rest on a check on record (Tony's ruling of
# 2026-11-29, "Approve as recommended"): Charon from any centre but Pluto.
# Titan left it on Dec 3, 2026 (L-558): it prints by its own row.
CHECKED = {'Io', 'Europa', 'Ganymede', 'Halley',
           'Ikeya-Seki', 'Bennu', 'Charon'}

# The sentences, typed from the rulings (the brief's section 2, the words
# file's sentences 5, 8 and 9, and Tony's ruling of 2026-11-29), never read
# from position_accuracy.py.
WORDS_CRAFT = ("Taken from JPL's path and shown to four figures. JPL states no "
               "uncertainty for this distance.")
WORDS_CHECKED = ("Worked out from JPL's orbit and shown to four figures. JPL does not "
                 "say how precisely it knows this position. Measurements by other "
                 "astronomers agree with JPL's place closely enough for four figures.")
# Sentence 8's plain rewrite, its first three sentences (Tony, Dec 2, 2026,
# 12:32, "yes"); the orrery prints no clause about the i button.
WORDS_UNREAD = ("Worked out from JPL's orbit and shown to four figures. We have not yet "
                "read a source for how finely this position is known.")
WORDS_NOT_JPL = ("Not taken from JPL; shown to four figures. No source states how "
                 "finely this position is known.")
# A small body whose figure JPL holds and the orrery did not get (a failed
# question, or none asked) prints four figures with these words (Tony,
# 2026-11-29, 12:12 and 13:18: "Yes as recommended").
WORDS_NOT_INCLUDED = ("Shown to four figures: JPL's own uncertainty for this position is "
                      "not yet included.")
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
# Sentence F, a moon by its class row, other researchers' figures (Tony,
# 2026-11-30, 19:43, "Yes"; L-558). The place is typed in each fixture.
WORDS_CLASS = ("Taken from JPL and rounded to %s: other researchers' figures, not "
               "JPL's, for how finely this position is known.")
SPEED_FOUR = "The speed is shown to four figures; JPL states no uncertainty for it."
SPEED_SIGMA = "The speed is rounded to JPL's uncertainty in its velocity."
SPEED_SIGMA_FINER = ("The speed is shown to the meter per second; JPL's uncertainty in "
                     "its velocity is finer.")
# Where the 1 m/s floor, not four figures, sets a speed's figures (any body
# under 1 km/s from its centre): Tony, 2026-11-29, 12:12, "I agree".
SPEED_FLOOR = "The speed is shown to the meter per second; JPL states no uncertainty for it."
# A speed whose JPL figure was not fetched (Tony, 2026-11-29, 13:18); the
# second, for such a speed under 1 km/s, joins the two ruled sentences.
SPEED_NOT_INCLUDED = ("The speed is shown to four figures; JPL's own uncertainty for it is "
                      "not yet included.")
SPEED_NOT_INCLUDED_FLOOR = ("The speed is shown to the meter per second; JPL's own "
                            "uncertainty for it is not yet included.")
# The ring moons' sentence (L-558, Saturn's fold; Tony, Dec 3, 2026, "Yes",
# and "A": it replaces sentence 5's second half). Typed whole, one per moon,
# never read from position_accuracy.py: Pan's data are Voyager and Cassini
# (its JPL header), Prometheus's and Pandora's Cassini (JPL's reference
# 17); the year is Cassini's end, NASA's "Sept. 15, 2017".
WORDS_PREDICTED = {
    'Pan': ("Worked out from JPL's orbit and shown to four figures. JPL's place for Pan "
            "today is a prediction based on Voyager and Cassini observations that ended "
            "in 2017; JPL does not say how far off that prediction may be."),
    'Prometheus': ("Worked out from JPL's orbit and shown to four figures. JPL's place for "
                   "Prometheus today is a prediction based on Cassini observations that "
                   "ended in 2017; JPL does not say how far off that prediction may be."),
    'Pandora': ("Worked out from JPL's orbit and shown to four figures. JPL's place for "
                "Pandora today is a prediction based on Cassini observations that ended "
                "in 2017; JPL does not say how far off that prediction may be."),
}
# What the website is sent for the three (Tony, Dec 3, 2026, Saturn's fold
# Part 4: "Send only the sentence I approved, without the four-figures
# half"): each sentence above without this opening.
FOUR_FIGURES_HALF = "Worked out from JPL's orbit and shown to four figures. "
# The addresses each moon's sources must carry, typed from what was read:
# JPL's ephemeris page (SAT415 and its reference 17, read Dec 3), Pan's
# Horizons header (Pan alone names its data there), and NASA's Cassini
# page, which dates the end of the observations.
PREDICTION_ADDRESSES = {
    'Pan': ['https://ssd.jpl.nasa.gov/horizons/', 'https://ssd.jpl.nasa.gov/sats/ephem/',
            'https://science.nasa.gov/mission/cassini/'],
    'Prometheus': ['https://ssd.jpl.nasa.gov/sats/ephem/',
                   'https://science.nasa.gov/mission/cassini/'],
    'Pandora': ['https://ssd.jpl.nasa.gov/sats/ephem/',
                'https://science.nasa.gov/mission/cassini/'],
}
EXPORT = os.path.join(HERE, 'data', 'objects_export.json')
FALLBACK_WORDS = {'craft': WORDS_CRAFT, 'checked': WORDS_CHECKED, 'unread': WORDS_UNREAD,
                  'not_from_jpl': WORDS_NOT_JPL, 'not_included': WORDS_NOT_INCLUDED,
                  'predicted_pan': WORDS_PREDICTED['Pan'],
                  'predicted_prometheus': WORDS_PREDICTED['Prometheus'],
                  'predicted_pandora': WORDS_PREDICTED['Pandora']}
# Each distance sentence opens one of these ways; a hover carries one.
SENTENCE_STARTS = ("Taken from JPL's path", "Taken from JPL and rounded",
                   "Worked out from JPL's orbit",
                   "Not taken from JPL;", "No distance is shown", "Shown to four figures:",
                   "JPL states no accuracy for this position", "This distance is")
# A hover says km, never the word in the plural; the one sentence that names
# a kilometer or a meter per second does it in US spelling (L-600).
RETIRED_WORDS = ('These distances', 'kilometers', 'may be larger', 'relative precision',
                 'sky-position uncertainty', 'so it is shown to the meter per second',
                 'Part of this speed', 'No distance is shown', 'kilometre', 'metre per second')
# No orrery hover prints "not shown" for a distance or a speed any more
# (Tony, 2026-11-29, 12:12).
NOT_SHOWN = r'(Distance|Velocity)[^:]*: not shown'


def place_for(err):
    """The Report test, written out: the power of ten whose half-unit is
    nearest err on a log scale, a tie going to the coarser."""
    best = None
    for p in range(-20, 21):
        d = abs(math.log10(0.5 * 10.0 ** p) - math.log10(err))
        if best is None or d < best[0] - 1e-12 or (abs(d - best[0]) <= 1e-12 and p > best[1]):
            best = (d, p)
    return best[1]


def top(v):
    return int(math.floor(math.log10(abs(v))))


def own_count(value, err, floor_err):
    """How many figures one unit earns alone: its error's place, never finer
    than its floor, never fewer than one figure."""
    p = min(max(place_for(max(err, floor_err)), place_for(floor_err)), top(value))
    return top(value) - p + 1


def source_count(value_km, err_km):
    """The count a sourced distance prints in both units: the larger of the
    two each earns alone (the display style's (a))."""
    return max(own_count(value_km, err_km, FLOOR_KM),
               own_count(value_km / AU, err_km / AU, FLOOR_KM / AU))


def place_at(value, n, floor_err):
    return max(top(value) - n + 1, place_for(floor_err))


def matches(s, value, p):
    """Does the printed string s carry value at place p, no finer, no coarser?"""
    t = s.replace(',', '')
    try:
        got = float(t)
    except ValueError:
        return False
    if 'e' in t.lower():
        return False
    if p < 0:
        if '.' not in t or len(t.split('.')[1]) != -p:
            return False
        return abs(got - round(value, -p)) <= 0.5 * 10.0 ** p + 1e-9 * abs(value)
    if '.' in t:
        return False
    want = round(value / 10.0 ** p) * 10.0 ** p
    return abs(got - want) <= 1e-6 * max(1.0, abs(want))


def matches_million(s, value_km, p):
    """A distance written in millions of kilometres, at the place p in km."""
    t = s.replace(',', '')
    decimals = max(0, 6 - p)
    if 'e' in t.lower():
        return False
    if decimals == 0:
        if '.' in t:
            return False
    elif '.' not in t or len(t.split('.')[1]) != decimals:
        return False
    try:
        got = float(t) * MILLION
    except ValueError:
        return False
    want = round(value_km / 10.0 ** p) * 10.0 ** p
    return abs(got - want) <= 1e-3 * 10.0 ** p + 1e-9 * abs(value_km)


def printed_place(s, scale=1.0):
    """The place a string shows, in the unit its value is judged in (scale
    1e6 for millions of km): from its decimals; a whole number's trailing
    zeros say nothing, so it reads as its last digit."""
    t = s.replace(',', '').lstrip('+-')
    shift = int(round(math.log10(scale)))
    if '.' in t:
        return -len(t.split('.')[1]) + shift
    return shift


def row(name):
    value = getattr(cn, name, None)
    return None if value is None else 0.5 * value


# ============================================================================
# THE FIXTURES: bodies, centres, positions, and what each must print by
# ============================================================================

def _od(r_au, v_km_s, sigma=None, missing=False, earth_au=None, na=False, ra_sigma=None):
    v = v_km_s * DAY_S / AU
    d = {'x': r_au, 'y': 0.0, 'z': 0.0, 'vx': 0.0, 'vy': v, 'vz': 0.0,
         'velocity': v, 'ra': 123.4567, 'dec': -12.3456,
         'ra_3sigma': ra_sigma, 'dec_3sigma': ra_sigma}
    if sigma:
        d['position_uncertainty'] = {'range_3sigma_km': sigma[0],
                                     'speed_3sigma_km_s': sigma[1],
                                     'key': {'body': 'fixture'}}
    if missing:
        d['position_uncertainty'] = {'missing': 'fixture: no 2xr columns',
                                     'key': {'body': 'fixture'}}
    if na:
        # JPL answered; its uncertainty column read "n.a." (L-399, L-484):
        # uncertainty_record() writes the figure fields as None.
        d['position_uncertainty'] = {'range_3sigma_km': None,
                                     'speed_3sigma_km_s': None,
                                     'key': {'body': 'fixture'}}
    if earth_au is not None:
        d['earth_distance_au'] = earth_au
    return d


TERR = 'DE430_TERRESTRIAL_POSITION_PLACE_KM'
JS = 'DE430_JUPITER_SATURN_POSITION_PLACE_KM'
UNP = 'DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM'
MOON = 'DE430_MOON_POSITION_PLACE_KM'
MAR = 'MAR099_PHOBOS_DEIMOS_POSITION_PLACE_KM'
# Saturn's main moons' rows (L-558, Dec 3, 2026), by name, never by value.
SAT = dict((m, 'SAT441_%s_POSITION_PLACE_KM' % m.upper()) for m in
           ('Mimas', 'Enceladus', 'Titan', 'Iapetus', 'Phoebe'))
# Uranus's five large moons' rows (L-558, Dec 5, 2026), by name.
URA = dict((m, 'URA182_%s_POSITION_PLACE_KM' % m.upper()) for m in
           ('Miranda', 'Oberon'))
PLU = 'PLU060_PLUTO_CHARON_POSITION_PLACE_KM'
# Jupiter's eight, class evidence (L-558): their rows' names, typed here.
# The four class rows for Jupiter's moons, removed from the store Dec 1,
# 2026 (L-558; Tony, 12:23): none may be read again.
REMOVED_ROWS = ('FAYOLLE2025_IO_GANYMEDE_POSITION_PLACE_KM',
                'FAYOLLE2025_EUROPA_POSITION_PLACE_KM',
                'FAYOLLE2025_CALLISTO_POSITION_PLACE_KM',
                'DENK2026_INNER_JOVIAN_MOONS_POSITION_PLACE_KM')

# (name, centre, obj_data, basis, words, speed)
#   basis: ('row', ROW, whose) | ('centre_row', ROW, whose) | ('sigma', km, name)
#          | ('whole',) | ('four', why) | ('four_or_row', ROW, whose, why)
#          | ('four_or_sigma', km, name, why) | ('masses',)
#          | ('class', ROW, place in words)
#   speed: 'four' | 'not_included' | ('sigma', km/s); under 1 km/s the
#          floor sets the figures and its sentence says so
FIXTURES = [
    ('Mercury', 'Sun', _od(0.3871, 47.36), ('row', TERR, "Mercury's orbit"), 'four'),
    ('Jupiter', 'Sun', _od(5.2034, 13.07), ('row', JS, "Jupiter's orbit"), 'four'),
    ('Neptune', 'Sun', _od(29.91, 5.43), ('row', UNP, "Neptune's orbit"), 'four'),
    ('Mars', 'Earth', _od(0.5214, 15.2), ('row', TERR, "Mars's orbit"), 'four'),
    ('Moon', 'Earth', _od(0.002570, 1.022), ('row', MOON, "the Moon's orbit around Earth"),
     'four'),
    ('Sun', 'Jupiter', _od(5.2034, 13.07), ('centre_row', JS, "Jupiter's orbit"), 'four'),
    ('Earth', 'Earth-Moon Barycenter', _od(3.1e-5, 0.012),
     ('row', MOON, "the Moon's orbit around Earth"), 'four'),
    ('Phobos', 'Mars', _od(6.2716e-5, 2.138), ('row', MAR, "Phobos's orbit around Mars"),
     'four'),
    ('Deimos', 'Mars', _od(1.5684e-4, 1.351), ('row', MAR, "Deimos's orbit around Mars"),
     'four'),
    ('Phobos', 'Sun', _od(1.5237, 24.07), ('row', MAR, "Phobos's orbit around Mars"), 'four'),
    # Small bodies with JPL's own 3-sigma figures (the 2xr answer).
    ('Sedna', 'Sun', _od(85.13, 4.30, sigma=(257820.0, 2.5476e-4), ra_sigma=0.41),
     ('sigma', 257820.0, 'Sedna'), ('sigma', 2.5476e-4)),
    ('Encke', 'Sun', _od(2.0108, 33.17, sigma=(1012.3, 1.3e-5), ra_sigma=0.9),
     ('sigma', 1012.3, 'Encke'), ('sigma', 1.3e-5)),
    ('Apophis', 'Sun', _od(0.98, 30.2, sigma=(30.0, 0.002)), ('sigma', 30.0, 'Apophis'),
     ('sigma', 0.002)),
    # A failed question, or none asked: JPL holds a figure the orrery did
    # not get, so four figures and the words that say so (Tony,
    # 2026-11-29, 12:12 and 13:18); from a planet, its row a lower bound.
    ('Sedna', 'Sun', _od(85.13, 4.30, missing=True), ('four', 'not_included'),
     'not_included'),
    ('C/2025_K1', 'Sun', _od(3.2, 22.0, missing=True), ('four', 'not_included'),
     'not_included'),
    ('Makemake', 'Earth', _od(52.6, 30.1),
     ('four_or_row', TERR, "Earth's orbit", 'not_included'), 'not_included'),
    ('Bennu', 'Sun', _od(1.13, 28.0), ('four', 'not_included'), 'not_included'),
    ('Sedna', 'Neptune', _od(55.2, 6.1, missing=True),
     ('four_or_row', UNP, "Neptune's orbit", 'not_included'), 'not_included'),
    # The same under 1 km/s: the floor sets the speed's figures.
    ('Bennu', 'Earth', _od(0.95, 0.62), ('four_or_row', TERR, "Earth's orbit", 'not_included'),
     'not_included'),
    # JPL answered with no figure: the fallback, with sentence 8 where a
    # check is on record and sentence 5 where none is.
    ('Bennu', 'Sun', _od(1.13, 28.0, na=True), ('four', 'checked'), 'four'),
    ('Halley', 'Sun', _od(35.1, 0.9, na=True), ('four', 'checked'), 'four'),
    ('Encke', 'Sun', _od(2.0108, 33.17, sigma=(0.0, 0.0)), ('four', 'unread'), 'four'),
    # Jupiter's eight on four figures (L-558, Part 2 of Dec 1; Tony, 12:23
    # and 13:44): Io, Europa and Ganymede with sentence 8, on Morgado et al.
    # (2022), a check of jup365; Callisto and the four inner moons with
    # sentence 5. From the Sun Jupiter's row is a lower bound, finer than
    # four figures there, so four figures and the moon's own sentence.
    ('Io', 'Jupiter', _od(0.0028189, 17.33), ('four', 'checked'), 'four'),
    ('Europa', 'Jupiter', _od(0.0044861, 13.74), ('four', 'checked'), 'four'),
    ('Ganymede', 'Jupiter', _od(0.0071552, 10.88), ('four', 'checked'), 'four'),
    ('Callisto', 'Jupiter', _od(0.012585, 8.20), ('four', 'unread'), 'four'),
    ('Metis', 'Jupiter', _od(0.00085563, 31.5), ('four', 'unread'), 'four'),
    ('Adrastea', 'Jupiter', _od(0.00086205, 31.4), ('four', 'unread'), 'four'),
    ('Amalthea', 'Jupiter', _od(0.0012126, 26.5), ('four', 'unread'), 'four'),
    ('Thebe', 'Jupiter', _od(0.0014833, 23.9), ('four', 'unread'), 'four'),
    ('Io', 'Sun', _od(5.2001, 12.9), ('four_or_row', JS, "Jupiter's orbit", 'checked'), 'four'),
    ('Callisto', 'Sun', _od(5.2001, 12.9), ('four_or_row', JS, "Jupiter's orbit", 'unread'),
     'four'),
    ('Amalthea', 'Sun', _od(5.2001, 12.9), ('four_or_row', JS, "Jupiter's orbit", 'unread'),
     'four'),
    # Moons with no row of their own.
    ('Triton', 'Neptune', _od(0.002371, 4.39), ('four', 'unread'), 'four'),
    # Saturn's ring moons (L-558, Dec 3): JPL's prediction past its data,
    # said from any centre; a distance near JPL's table's a.
    ('Pan', 'Saturn', _od(0.000893, 16.8), ('four', 'predicted_pan'), 'four'),
    ('Prometheus', 'Saturn', _od(0.000932, 16.5), ('four', 'predicted_prometheus'), 'four'),
    ('Pandora', 'Sun', _od(9.55, 9.6),
     ('four_or_row', JS, "Saturn's orbit", 'predicted_pandora'), 'four'),
    ('Mimas', 'Saturn', _od(0.001243, 14.3), ('row', SAT['Mimas'], "Mimas's orbit around Saturn"),
     'four'),
    ('Enceladus', 'Saturn', _od(0.0015936, 12.6),
     ('row', SAT['Enceladus'], "Enceladus's orbit around Saturn"), 'four'),
    ('Titan', 'Saturn', _od(0.0081679, 5.57), ('row', SAT['Titan'], "Titan's orbit around Saturn"),
     'four'),
    ('Iapetus', 'Saturn', _od(0.023808, 3.26),
     ('row', SAT['Iapetus'], "Iapetus's orbit around Saturn"), 'four'),
    ('Phoebe', 'Saturn', _od(0.086428, 1.71), ('row', SAT['Phoebe'], "Phoebe's orbit around Saturn"),
     'four'),
    ('Titan', 'Sun', _od(9.55, 9.6), ('row', JS, "Saturn's orbit"), 'four'),
    # Uranus's moons (L-558, Dec 5): the five large by their own rows, near
    # JPL's table's a; Portia with no row; a moon from the Sun by Uranus's.
    ('Miranda', 'Uranus', _od(0.000868, 6.68),
     ('row', URA['Miranda'], "Miranda's orbit around Uranus"), 'four'),
    ('Oberon', 'Uranus', _od(0.0039004, 3.15),
     ('row', URA['Oberon'], "Oberon's orbit around Uranus"), 'four'),
    ('Portia', 'Uranus', _od(0.000442, 9.37), ('four', 'unread'), 'four'),
    ('Ariel', 'Sun', _od(19.6, 6.6), ('row', UNP, "Uranus's orbit"), 'four'),
    ('Charon', 'Pluto', _od(1.31e-4, 0.21), ('four', 'unread'), 'four'),
    ('Charon', 'Sun', _od(34.5, 4.7), ('four_or_row', UNP, "Pluto's orbit", 'checked'), 'four'),
    # Pluto and Charon from their barycentre: the new row (brief, step 4).
    ('Pluto', 'Pluto-Charon Barycenter', _od(1.4242e-5, 0.0225), ('masses',), 'four'),
    ('Charon', 'Pluto-Charon Barycenter', _od(1.16727e-4, 0.184), ('masses',), 'four'),
    # Spacecraft: four figures, the craft's sentence; the Voyagers' sky
    # angle no longer sets their figures (the ruling of 2026-11-28, 19:16).
    ('Voyager 1', 'Sun', _od(170.22, 16.9, earth_au=170.9), ('four', 'craft'), 'four'),
    ('Voyager 1', 'Sun', _od(170.22, 16.9), ('four', 'craft'), 'four'),
    ('Voyager 2', 'Neptune', _od(114.3, 15.3, earth_au=144.6),
     ('four_or_row', UNP, "Neptune's orbit", 'craft'), 'four'),
    ('Juno', 'Jupiter', _od(0.0030, 30.0), ('four_or_row', JS, "Jupiter's orbit", 'craft'),
     'four'),
    # The Lagrange points keep the whole kilometre and their sentence
    # (ruling 6); from Neptune, Neptune's row governs.
    ('Earth-Moon L1', 'Earth', _od(0.002186, 0.85), ('whole',), 'four'),
    ('Earth-Moon L1', 'Neptune', _od(29.9, 5.4), ('centre_row', UNP, "Neptune's orbit"),
     'four'),
    # A sourced body seen from a body with no source falls to four: from
    # Io, its check (sentence 8); from Triton, none (sentence 5).
    ('Sedna', 'Io', _od(80.4, 12.0, sigma=(257820.0, 2.5476e-4)),
     ('four_or_sigma', 257820.0, 'Sedna', 'checked'), 'four'),
    ('Sedna', 'Triton', _od(80.4, 12.0, sigma=(257820.0, 2.5476e-4)),
     ('four_or_sigma', 257820.0, 'Sedna', 'unread'), 'four'),
    # Positions with no source of either kind.
    ('Planet 9', 'Sun', _od(500.0, 0.1), ('four', 'not_from_jpl'), 'four'),
    ('Earth-Moon Barycenter', 'Sun', _od(1.0, 29.8), ('four', 'unread'), 'four'),
]


def expected(name, centre, value_km, basis):
    """(figures, sentence) the checker expects for one distance."""
    kind = basis[0]
    if kind in ('row', 'centre_row'):
        err = row(basis[1])
        n = source_count(value_km, err)
        words = (WORDS_ROW_FINER if err <= FLOOR_KM else WORDS_ROW) % basis[2]
        return n, words
    if kind == 'masses':
        return source_count(value_km, row(PLU)), WORDS_MASSES
    if kind == 'class':
        return source_count(value_km, row(basis[1])), WORDS_CLASS % basis[2]
    if kind == 'sigma':
        n = source_count(value_km, basis[1])
        return n, (WORDS_SIGMA_FINER if basis[1] <= FLOOR_KM else WORDS_SIGMA) % basis[2]
    if kind == 'whole':
        return source_count(value_km, FLOOR_KM), WORDS_LAGRANGE
    if kind == 'four':
        return FOUR, FALLBACK_WORDS[basis[1]]
    if kind in ('four_or_row', 'four_or_sigma'):
        err = row(basis[1]) if kind == 'four_or_row' else basis[1]
        n_src = source_count(value_km, err)
        if n_src < FOUR:
            if kind == 'four_or_row':
                return n_src, (WORDS_ROW_FINER if err <= FLOOR_KM else WORDS_ROW) % basis[2]
            return n_src, WORDS_SIGMA % basis[2]
        return FOUR, FALLBACK_WORDS[basis[3]]
    raise ValueError('a fixture basis the checker does not know: %r' % (basis,))


def _hover(name, centre, obj_data):
    full, _mini, _note = format_detailed_hover_text(
        dict(obj_data), name, centre, OBJECT_DEFINITIONS, {}, parent_planets,
        cn.CENTER_BODY_RADII, cn.KM_PER_AU, cn.LIGHT_MINUTES_PER_AU,
        cn.KNOWN_ORBITAL_PERIODS)
    return full.split('<br>')


def _find(lines, pattern):
    for ln in lines:
        m = re.match(pattern, ln)
        if m:
            return m
    return None


NUM = r'([-\d,.]+)'
SUN_FIRST = r' %s au \(%s million km\)' % (NUM, NUM)
KM_FIRST = r' %s million km \(%s au\)' % (NUM, NUM)


def _pair(lines, label, centre):
    """The (au, million km) strings of one distance line, or a finding."""
    lead, other = (SUN_FIRST, KM_FIRST) if centre == 'Sun' else (KM_FIRST, SUN_FIRST)
    m = _find(lines, r'%s:%s(?: \(below mean datum\))?$' % (label, lead))
    if m:
        return (m.group(1), m.group(2)) if centre == 'Sun' else (m.group(2), m.group(1)), None
    if _find(lines, r'%s:%s' % (label, other)):
        return None, 'UNITS IN THE WRONG ORDER'
    if _find(lines, r'%s: .*(kilomet|\bkm\b|AU)' % label):
        return None, 'NOT IN MILLIONS OF KM'
    return None, 'LINE DROPPED'


def _finer_class(name, basis, od, governs_floor):
    kind = basis[0]
    pu = od.get('position_uncertainty') or {}
    if pu.get('range_3sigma_km') == 0.0:
        return 'ZERO SIGMA TAKEN AS A FIGURE'
    if kind == 'masses':
        return 'PLUTO AND CHARON NOT BY THEIR ROW'
    if kind == 'class':
        return 'CLASS EVIDENCE NOT USED'
    if kind.startswith('four') and basis[-1] == 'craft':
        return 'SPACECRAFT NOT ON THE FALLBACK'
    if kind.startswith('four') and basis[-1] == 'not_included':
        return 'NUMBER WHERE NONE IS EARNED'
    if kind.startswith('four'):
        return 'FALLBACK NOT FOUR FIGURES'
    if kind == 'centre_row':
        return 'CENTRE IGNORED'
    if governs_floor:
        return 'FINER THAN THE FLOOR'
    if kind == 'row':
        return 'PLANET FINER THAN ITS ROW'
    return 'FINER THAN ITS SIGMA'


def _coarser_class(basis):
    if basis[0] == 'masses':
        return 'PLUTO AND CHARON NOT BY THEIR ROW'
    if basis[0] == 'whole':
        return 'LAGRANGE POINT NOT TO THE WHOLE KILOMETRE'
    return 'FEWER FIGURES THAN EARNED'


def judge_distance(tag, name, centre, od, basis, label, value_km, lines, findings, counts):
    """One distance line in both units, and its light-time line beside it."""
    n, words = expected(name, centre, value_km, basis)
    got, problem = _pair(lines, label, centre)
    if problem:
        findings.append((problem, '%s: no "%s: ..." line in %s, %s order'
                         % (tag, label, 'au' if centre == 'Sun' else 'million km',
                            'au first' if centre == 'Sun' else 'km first')))
        return n, words
    counts['lines'] += 2
    au_s, km_s = got
    value_au = value_km / AU
    p_km = place_at(value_km, n, FLOOR_KM)
    p_au = place_at(value_au, n, FLOOR_KM / AU)
    governs_floor = basis[0] in ('row', 'centre_row', 'class', 'sigma', 'whole') and (
        (row(basis[1]) if basis[0] in ('row', 'centre_row', 'class') else
         basis[1] if basis[0] == 'sigma' else FLOOR_KM) <= FLOOR_KM)
    for unit, s, ok, p, scale in (('million km', km_s, matches_million(km_s, value_km, p_km),
                                   p_km, MILLION),
                                  ('au', au_s, matches(au_s, value_au, p_au), p_au, 1.0)):
        if ok:
            continue
        if 'kilomet' in s:
            cls = 'NOT IN MILLIONS OF KM'
        else:
            gp = printed_place(s, scale)
            cls = (_finer_class(name, basis, od, governs_floor) if gp < p
                   else _coarser_class(basis))
        findings.append((cls, '%s, %s in %s: printed %s, expected %d figures (the 10^%d place)'
                         % (tag, label, unit, s, n, p)))
    return n, words


def judge_fixture(fx, findings, counts):
    name, centre, od, basis, speed = fx
    tag = '%s from %s' % (name, centre)
    if basis[0] in ('row', 'centre_row', 'four_or_row', 'class') and row(basis[1]) is None:
        findings.append(('PLUTO AND CHARON NOT BY THEIR ROW' if basis[1] == PLU
                         else 'ROW MISSING', '%s: no row %s in constants_new.py'
                         % (tag, basis[1])))
        return
    if basis[0] == 'masses' and row(PLU) is None:
        findings.append(('PLUTO AND CHARON NOT BY THEIR ROW',
                         '%s: no row %s in constants_new.py' % (tag, PLU)))
        return
    lines = _hover(name, centre, od)
    counts['hovers'] += 1
    flat = ' '.join(' '.join(lines).split())
    pu = od.get('position_uncertainty') or {}
    dist_au = math.sqrt(od['x'] ** 2 + od['y'] ** 2 + od['z'] ** 2)
    dist_km = dist_au * AU

    if _find(lines, NOT_SHOWN):
        if basis[-1] == 'not_included':
            cls = 'NOT SHOWN WHERE FOUR FIGURES STAND'
        elif 'range_3sigma_km' in pu and 'missing' not in pu:
            cls = "JPL'S NONE SAID AS NOT INCLUDED"
        else:
            cls = 'NUMBER MISSING'
        findings.append((cls, '%s: no distance shown, though four figures or more are '
                         'earned' % tag))
        return
    n, words = judge_distance(tag, name, centre, od, basis, 'Distance from Center',
                              dist_km, lines, findings, counts)
    # The light-time line carries the same count (the rule reaches it).
    lm = dist_km / LM_KM
    if lm < 60:
        pat, value, floor = r'Distance: ([-\d,.]+) light-minutes$', lm, FLOOR_KM / LM_KM
    else:
        pat, value, floor = r'Distance: ([-\d,.]+) light-hours$', dist_km / LH_KM, \
            FLOOR_KM / LH_KM
    m = _find(lines, pat)
    if not m:
        findings.append(('LINE DROPPED', '%s: no light-time line' % tag))
    else:
        counts['lines'] += 1
        p = place_at(value, n, floor)
        if not matches(m.group(1), value, p):
            findings.append((_finer_class(name, basis, od, False)
                             if printed_place(m.group(1)) < p else _coarser_class(basis),
                             '%s, light-time: printed %s, expected the 10^%d place'
                             % (tag, m.group(1), p)))
    # Every centre with a radius gets the surface line, measured from
    # one radius (Tony's ruling, restated 2026-10-12, L-401).
    radius = cn.CENTER_BODY_RADII.get(centre)
    if radius:
        if not _find(lines, r'Distance to Center Surface:'):
            findings.append(('SURFACE LINE DROPPED', '%s: no surface line, though %s '
                             'has a radius' % (tag, centre)))
        else:
            judge_distance(tag, name, centre, od, basis, 'Distance to Center Surface',
                           abs(dist_km - radius), lines, findings, counts)
    elif _find(lines, r'Distance to Center Surface'):
        findings.append(('SURFACE LINE WITHOUT A RADIUS', '%s: %s has no radius'
                         % (tag, centre)))

    # The one distance sentence.
    if words not in flat:
        if "other researchers' figures" in flat:
            cls = 'CLASS FIGURE PRINTED'
        elif basis[-1].startswith('predicted'):
            cls = 'PREDICTION NOT SAID'
        elif 'is a prediction based on' in flat:
            cls = 'PREDICTION CLAIMED'
        elif words != WORDS_CHECKED and WORDS_CHECKED in flat:
            cls = 'CHECKS CLAIMED WHERE NONE WAS MADE'
        elif basis[0] == 'masses':
            cls = 'PLUTO AND CHARON NOT BY THEIR ROW'
        elif basis[0] == 'class':
            cls = 'CLASS EVIDENCE NOT USED'
        elif basis[0] == 'whole':
            cls = 'LAGRANGE POINT NOT TO THE WHOLE KILOMETRE'
        elif basis[0] == 'centre_row':
            cls = 'CENTRE IGNORED'
        elif basis[-1] == 'craft':
            cls = 'SPACECRAFT NOT ON THE FALLBACK'
        elif words == WORDS_NOT_INCLUDED:
            cls = 'NOT-INCLUDED WORDS MISSING'
        elif WORDS_NOT_INCLUDED in flat and 'range_3sigma_km' in pu and 'missing' not in pu:
            cls = "JPL'S NONE SAID AS NOT INCLUDED"
        else:
            cls = 'WRONG SENTENCE'
        findings.append((cls, '%s: lacks "%s"' % (tag, words)))
    starts = sum(flat.count(s) for s in SENTENCE_STARTS)
    if starts != 1:
        findings.append(('WRONG SENTENCE', '%s: %d distance sentences, expected one'
                         % (tag, starts)))
    for w in RETIRED_WORDS:
        if w in flat:
            findings.append(('RETIRED WORDS', '%s: says "%s"' % (tag, w)))

    # The speed, by ruling 3 and Tony's rulings of 2026-11-29.
    judge_speed(tag, od, speed, lines, flat, findings, counts)
    judge_sky(tag, od, lines, findings, counts)


def judge_speed(tag, od, speed, lines, flat, findings, counts):
    speed_km_s = od['velocity'] * AU / DAY_S
    units = [('au/day', r'Velocity: ([-\d,.]+) au/day$', od['velocity'], DAY_S / AU),
             ('km/hr', r'Velocity: ([-\d,.]+) km/hr', speed_km_s * 3600, 3600.0),
             ('km/sec', r'Velocity: .* km/hr \(([-\d,.]+) km/sec\)$', speed_km_s, 1.0)]
    # Under 1 km/s four figures would be finer than the metre a second, so
    # the floor sets the figures (Tony, 2026-11-29, 12:12).
    slow = bool(speed_km_s) and top(speed_km_s) - (FOUR - 1) < place_for(SPEED_FLOOR_KM_S)
    if speed == 'four':
        n, want = FOUR, (SPEED_FLOOR if slow else SPEED_FOUR)
    elif speed == 'not_included':
        n, want = FOUR, (SPEED_NOT_INCLUDED_FLOOR if slow else SPEED_NOT_INCLUDED)
    else:
        sig = speed[1]
        n = max(own_count(v, sig * k, SPEED_FLOOR_KM_S * k) for _u, _p, v, k in units)
        want = SPEED_SIGMA_FINER if sig <= SPEED_FLOOR_KM_S else SPEED_SIGMA
    for unit, pat, value, k in units:
        m = _find(lines, pat)
        if not m:
            findings.append(('LINE DROPPED', '%s: no speed line in %s' % (tag, unit)))
            continue
        counts['lines'] += 1
        p = place_at(value, n, SPEED_FLOOR_KM_S * k)
        if not matches(m.group(1), value, p):
            cls = ('SPEED FINER THAN ITS ERROR' if printed_place(m.group(1)) < p
                   else 'WRONG SPEED DIGITS')
            findings.append((cls, '%s, speed in %s: printed %s, expected %d figures (the '
                             '10^%d place)' % (tag, unit, m.group(1), n, p)))
    if want not in flat:
        if speed == 'not_included' and SPEED_FOUR in flat:
            cls = 'NOT-INCLUDED SPEED SAID AS NONE STATED'
        elif slow and speed in ('four', 'not_included'):
            cls = 'SLOW SPEED NOT SAID TO THE METRE'
        else:
            cls = 'WRONG SPEED SENTENCE'
        findings.append((cls, '%s: lacks "%s"' % (tag, want)))


def judge_sky(tag, od, lines, findings, counts):
    # The sky position (Tony's look, 2026-10-12, option B): one heading, the
    # two coordinates, one uncertainty line -- JPL's fetched figure, or
    # plain words; never a typed value.
    if 'Sky position seen from Earth:' not in lines:
        findings.append(('WRONG SKY NOTE', '%s: no "Sky position seen from Earth:" heading'
                         % tag))
    note = [ln for ln in lines if ln.strip().startswith('Uncertainty:')]
    if len(note) != 1:
        findings.append(('LINE DROPPED', '%s: %d sky-position uncertainty lines, expected 1'
                         % (tag, len(note))))
    else:
        counts['lines'] += 1
        if od.get('ra_3sigma') is None:
            if '+/-' in note[0] or note[0].strip() != 'Uncertainty: none given by JPL with this position':
                findings.append(('TYPED SKY VALUE', '%s: %s' % (tag, note[0].strip())))
        elif not note[0].strip().endswith('(JPL, 3-sigma)'):
            findings.append(('WRONG SKY NOTE', '%s: %s' % (tag, note[0].strip())))
    if any('(apparent' in ln for ln in lines):
        findings.append(('WRONG SKY NOTE', '%s: the old note in parentheses is back' % tag))
    # The distance block's lines, from its first line to the blank line
    # after it, stay under the hover's width (orrery-coding-conventions).
    start = next((i for i, ln in enumerate(lines) if ln.startswith('Distance from Center')),
                 None)
    for ln in (lines[start:] if start is not None else []):
        if not ln.strip():
            break
        if len(ln) >= 98:
            findings.append(('HOVER LINE TOO WIDE', '%s, %d characters: %s'
                             % (tag, len(ln), ln)))


def scan_sources(findings, sky_source=None, orrery_source=None):
    """The typed table must not be back in the code, and fetch_position must
    still make the 2xr call for small bodies and the hover callers stay three."""
    if sky_source is None:
        with open(os.path.join(HERE, 'celestial_coordinates.py'), encoding='utf-8') as f:
            sky_source = f.read()
    code = '\n'.join(ln for ln in sky_source.split('\n') if not ln.lstrip().startswith('#'))
    if re.search(r'MAJOR_BODY_UNCERTAINTIES\s*(=|\[)', code) or ', typical"' in code:
        findings.append(('TYPED SKY VALUE', 'celestial_coordinates.py holds a typed '
                         'uncertainty table or a "typical" fallback'))
    if orrery_source is None:
        with open(os.path.join(HERE, 'palomas_orrery.py'), encoding='utf-8') as f:
            orrery_source = f.read()
    m = re.search(r'\ndef fetch_position\(.*?\n(?=def )', orrery_source, re.S)
    body = m.group(0) if m else ''
    if 'fetch_small_body_state(' not in body:
        findings.append(('DISPATCH', 'fetch_position no longer fetches a small body '
                         'with its 2xr uncertainty'))
    calls = len(re.findall(r'=\s*format_detailed_hover_text\(', orrery_source))
    if calls != 3:
        findings.append(('DISPATCH', 'palomas_orrery.py calls format_detailed_hover_text '
                         '%d times, expected 3 (static plot, animation start, frames)' % calls))


# Horizons' answer for 2P/Encke (record 90000091) from the Sun at JD
# 2461325.5 with VEC_TABLE='2xr' and OUT_UNITS='AU-D', the header and the
# data line as read 2026-10-12 through the chat's web-fetch tool.
RECORDED_2XR_HEADER = (
    '            JDTDB,            Calendar Date (TDB),                      X,'
    '                      Y,                      Z,                     VX,'
    '                     VY,                     VZ,             X_s,'
    '             Y_s,             Z_s,            VX_s,            VY_s,'
    '            VZ_s,             R_s,             T_s,             N_s,'
    '            VR_s,            VT_s,            VN_s,')
RECORDED_2XR_DATA = (
    '2461325.500000000, A.D. 2026-Oct-12 00:00:00.0000,  1.942725296484269E+00,'
    '  5.522246602639908E-01,  2.704195947645857E-01, -1.203972263020625E-02,'
    '  3.443839821663160E-03, -4.371888997361478E-04,  2.12131568E-06,'
    '  7.25420125E-07,  4.93573275E-07,  1.24183900E-08,  2.35613571E-09,'
    '  2.08273117E-09,  2.25639403E-06,  3.14493101E-07,  2.82151047E-07,'
    '  1.18004525E-08,  4.59717385E-09,  1.92895507E-09,')
RECORDED_R_S_AU = 2.25639403E-06
RECORDED_V_S_AU_D = (1.18004525E-08, 4.59717385E-09, 1.92895507E-09)


def _answer(header, data):
    return ('Target body name: 2P/Encke\n' + header + '\n$$SOE\n' + data
            + '\n$$EOE\n')


def _swap_columns(header, data, a, b):
    hs, ds = header.split(','), data.split(',')
    names = [h.strip() for h in hs]
    i, j = names.index(a), names.index(b)
    hs[i], hs[j] = hs[j], hs[i]
    ds[i], ds[j] = ds[j], ds[i]
    return ','.join(hs), ','.join(ds)


def check_2xr_reading(findings, counts):
    """The 2xr answer is read by column name: the recorded answer, the same
    answer with R_s and X_s swapped, and one whose R_s is "n.a."."""
    want_km = 3 * RECORDED_R_S_AU * cn.KM_PER_AU
    want_v = 3 * math.sqrt(sum(x * x for x in RECORDED_V_S_AU_D)) * cn.KM_PER_AU / DAY_S
    cases = [('as recorded', RECORDED_2XR_HEADER, RECORDED_2XR_DATA),
             ('R_s and X_s swapped',) + _swap_columns(RECORDED_2XR_HEADER,
                                                       RECORDED_2XR_DATA, 'R_s', 'X_s')]
    for label, h, d in cases:
        counts['answers'] += 1
        try:
            row = pa.parse_vectors_2xr(_answer(h, d))[0]
            rec = pa.uncertainty_record(row, '90000091', '@10', 2461325.5)
        except Exception as ex:
            findings.append(('2XR READ BY POSITION', '%s: %s' % (label, ex)))
            continue
        if (rec['range_3sigma_km'] is None or abs(rec['range_3sigma_km'] - want_km) > 1e-6 * want_km
                or rec['speed_3sigma_km_s'] is None
                or abs(rec['speed_3sigma_km_s'] - want_v) > 1e-6 * want_v):
            findings.append(('2XR READ BY POSITION', '%s: 3-sigma range %s km, speed %s km/s; '
                             'expected %.1f km, %.3g km/s' % (label, rec['range_3sigma_km'],
                                                              rec['speed_3sigma_km_s'],
                                                              want_km, want_v)))
    counts['answers'] += 1
    names = [x.strip() for x in RECORDED_2XR_HEADER.split(',')]
    toks = RECORDED_2XR_DATA.split(',')
    toks[names.index('R_s')] = '  n.a.'
    try:
        row = pa.parse_vectors_2xr(_answer(RECORDED_2XR_HEADER, ','.join(toks)))[0]
        rec = pa.uncertainty_record(row, '90000091', '@10', 2461325.5)
        od = _od(2.0108, 33.17)
        od['position_uncertainty'] = rec
        acc = pa.resolve_accuracy('Encke', 'Sun', od, OBJECT_DEFINITIONS, parent_planets)
        # JPL answered with no figure: the fallback, never a figure.
        if acc['state'] != 'fallback':
            findings.append(("JPL'S NONE SAID AS NOT INCLUDED",
                             'Encke with R_s "n.a.": state %r, expected the fallback'
                             % acc['state']))
    except Exception as ex:
        findings.append(('2XR READ BY POSITION', 'R_s "n.a.": %s' % ex))


SYMMETRIC_PAIRS = [('Jupiter', 'Mars'), ('Sun', 'Jupiter'), ('Neptune', 'Earth-Moon L1'),
                   ('Io', 'Earth'), ('Earth-Moon L1', 'Uranus')]


def check_symmetry(findings, counts):
    """A from B and B from A are one distance with one error, so they must
    print the same figures (neither side a small body, whose figure is
    fetched for the body only); only the order of the units may differ."""
    for a, b in SYMMETRIC_PAIRS:
        got = []
        for name, centre in ((a, b), (b, a)):
            lines = _hover(name, centre, _od(4.321, 10.0))
            m = _find(lines, r'Distance from Center: (.*)$')
            got.append(tuple(sorted(re.findall(r'[\d,]*\.?\d+', m.group(1)))) if m else None)
        counts['pairs'] += 1
        if got[0] != got[1]:
            findings.append(('NOT SYMMETRIC', '%s from %s prints %s, %s from %s prints %s'
                             % (a, b, got[0], b, a, got[1])))


def _checker_small(entry, centre):
    """The checker's own reading of which entries are JPL small bodies."""
    if centre == 'Sun' and 'helio_id' in entry:
        return True
    oid, t = str(entry.get('id', '')), entry.get('id_type')
    if t in ('smallbody', 'designation', 'asteroid_name', 'comet_name') and not oid.startswith('-'):
        return True
    return bool(re.match(r'^9\d{7}$', oid))


# The bodies with a row of their own in DE430's three groups (the words of
# Folkner et al. 2014, read into constants_new.py by name).
ROW_BODIES = {'Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus',
              'Neptune', 'Pluto', 'Moon'}


def check_every_object(findings, counts):
    """Every entry in the object list, from the Sun, Earth and Neptune,
    with no fetched figure: a JPL small body prints four figures and says
    JPL's own uncertainty is not yet included; a
    spacecraft carries the craft's sentence; a Lagrange point its own;
    sentence 8 only where a check is on record; and nothing prints finer
    than a whole kilometre, or outside millions of kilometres."""
    for o in OBJECT_DEFINITIONS:
        if o.get('object_type') in ('exoplanet', 'exo_host_star', 'exo_binary_star',
                                    'exo_barycenter', 'fixed'):
            continue
        name = o['name']
        for centre in ('Sun', 'Earth', 'Neptune'):
            if name == centre:
                continue
            small = (_checker_small(o, centre) or 'helio_id' in o) and \
                o.get('object_type') != 'satellite' and name not in ROW_BODIES
            lines = _hover(name, centre, _od(7.0, 9.0))
            counts['sweep'] += 1
            flat = ' '.join(' '.join(lines).split())
            tag = '%s from %s' % (name, centre)
            if _find(lines, NOT_SHOWN):
                findings.append(('NOT SHOWN WHERE FOUR FIGURES STAND', '%s: %s'
                                 % (tag, _find(lines, NOT_SHOWN).group(0))))
                continue
            if small and WORDS_NOT_INCLUDED not in flat:
                findings.append(('NOT-INCLUDED WORDS MISSING', '%s: a small body with no figure '
                                 'fetched lacks "%s"' % (tag, WORDS_NOT_INCLUDED)))
            if o.get('object_type') == 'trajectory' and not small and WORDS_CRAFT not in flat:
                findings.append(('SPACECRAFT NOT ON THE FALLBACK', '%s: lacks the craft\'s '
                                 'sentence' % tag))
            if o.get('object_type') == 'lagrange_point' and centre != 'Neptune' \
                    and WORDS_LAGRANGE not in flat:
                findings.append(('LAGRANGE POINT NOT TO THE WHOLE KILOMETRE',
                                 '%s: lacks "%s"' % (tag, WORDS_LAGRANGE)))
            if WORDS_CHECKED in flat and name not in CHECKED:
                findings.append(('CHECKS CLAIMED WHERE NONE WAS MADE', '%s: sentence 8, and '
                                 'no check is on record for it' % tag))
            m = _find(lines, r'Distance from Center: (.*)$')
            if not m or 'million km' not in m.group(1) or re.search(r'kilomet|AU', m.group(1)):
                findings.append(('NOT IN MILLIONS OF KM', '%s: %s'
                                 % (tag, m.group(0) if m else 'no distance line')))
                continue
            mk = re.search(r'([\d,]+(?:\.(\d+))?) million km', m.group(1))
            if mk and mk.group(2) and len(mk.group(2)) > 6:
                findings.append(('FINER THAN THE FLOOR', '%s: %s' % (tag, m.group(1))))


def check_odd_inputs(findings, counts):
    """A speed of 'N/A' or not-a-number prints N/A with no speed sentence,
    and a distance of zero does not divide by it."""
    cases = [('Mercury', 'Sun', dict(_od(0.39, 47.0), velocity='N/A')),
             ('Mercury', 'Sun', dict(_od(0.39, 47.0), velocity=float('nan'))),
             ('Encke', 'Sun', dict(_od(0.0, 33.0), position_uncertainty={
                 'range_3sigma_km': 1012.0, 'speed_3sigma_km_s': None}))]
    for name, centre, od in cases:
        counts['odd'] += 1
        try:
            lines = _hover(name, centre, od)
        except Exception as ex:
            findings.append(('CRASH', '%s from %s, velocity %r: %s'
                             % (name, centre, od['velocity'], ex)))
            continue
        if not isinstance(od['velocity'], (int, float)) or od['velocity'] != od['velocity']:
            if not any(ln.startswith('Velocity: N/A') for ln in lines):
                findings.append(('WRONG SPEED DIGITS', '%s: speed not N/A' % name))
            if 'The speed is' in ' '.join(lines):
                findings.append(('FALSE OR MISSING WORDS', '%s: a speed sentence with no speed'
                                 % name))


def scan_retired(findings, source=None):
    """The Voyagers' data-sheet branch is gone from the formatter (the
    brief, step 3): their angle does not fit their distance."""
    if source is None:
        with open(os.path.join(HERE, 'position_accuracy.py'), encoding='utf-8') as f:
            source = f.read()
    code = '\n'.join(ln for ln in source.split('\n') if not ln.lstrip().startswith('#'))
    for word in ('SPACECRAFT_SHEET_ROWS', 'POINTING_RA_2030', 'POINTING_DEC_2030'):
        if word in code:
            findings.append(('SPACECRAFT NOT ON THE FALLBACK', 'position_accuracy.py still '
                             'uses %s' % word))


# The period sentence's database clause (Tony's look, 2026-10-12): a
# planet or a moon is not in JPL's small-body database and the hover does
# not mention it; an asteroid or comet whose lookup gave no uncertainty
# says why. (status saved by build_period_record, expect the clause)
PERIOD_CASES = [
    ('not a small body; SBDB not asked', False),
    ('open orbit; SBDB not asked', False),
    (None, False),
    ('SBDB not reached (ConnectionError)', True),
    ('SBDB gives no sigma for the period', True),
    ("SBDB has no entry for '2026 XY1'", True),
]


def check_period_sentence(findings, counts):
    for status, want in PERIOD_CASES:
        rec = {'days': 87.9691, 'error_days': 0.001, 'error_from': 'year_change',
               'sbdb_sigma_days': None, 'sbdb_status': status, 'fetched': '2026-10-12'}
        text = orbital_period.period_hover_lines(
            {'kind': 'fetched', 'days': 87.9691, 'record': rec, 'label': 'the Sun'})
        has = 'small-body database' in text
        counts['period'] = counts.get('period', 0) + 1
        if has and not want:
            findings.append(('DATABASE MENTIONED FOR A PLANET OR MOON',
                             'status %r: %s' % (status, text.replace('<br>', ' / '))))
        elif want and not has:
            findings.append(('DATABASE REASON DROPPED',
                             'status %r: %s' % (status, text.replace('<br>', ' / '))))
    # L-445: a period asked of another body says whose it is, in the hover
    # and in the parameters window; a body's own period does not.
    for label in ('the Earth-Moon center of mass', None):
        rec = {'days': 365.2514, 'error_days': 0.0039, 'error_from': 'year_change',
               'sbdb_sigma_days': None, 'sbdb_status': 'not a small body; SBDB not asked',
               'fetched': '2026-10-15', 'target': '3' if label else '399',
               'target_label': label}
        resolved = {'kind': 'fetched', 'days': 365.2514, 'record': rec, 'label': 'the Sun'}
        hover = orbital_period.period_hover_lines(resolved)
        panel = orbital_period.period_panel_text(resolved)
        counts['period'] = counts.get('period', 0) + 2
        if label:
            if ('<br>For %s, around the Sun, from JPL Horizons' % label) not in hover \
                    or ('for %s, around the Sun' % label) not in panel:
                findings.append(('TARGET WORDS DROPPED',
                                 'a period asked of %s: %s | %s'
                                 % (label, hover.replace('<br>', ' / '), panel)))
        elif 'For ' in hover or ' for ' in panel:
            findings.append(('TARGET WORDS FOR THE BODY ITSELF',
                             "a body's own period: %s | %s"
                             % (hover.replace('<br>', ' / '), panel)))
        for line in hover.split('<br>'):
            if len(line) >= 98:
                findings.append(('PERIOD LINE TOO WIDE', '%d characters: %s'
                                 % (len(line), line)))
        # L-513: Earth's period is just over a Julian year, so it keeps
        # its years figure.
        if 'yr)' not in panel or ' years (' not in hover:
            findings.append(('YEARS DROPPED FROM A PERIOD OVER A YEAR',
                             '%s | %s' % (hover.replace('<br>', ' / '), panel)))
    # L-513 (Tony's ruling of 2026-11-06): a period under a year prints in
    # days only, with no years figure, fetched (the Moon around Earth) or
    # typed (Mercury).
    moon = {'days': 27.4335, 'error_days': 0.6, 'error_from': 'year_change',
            'sbdb_sigma_days': None, 'sbdb_status': 'not a small body; SBDB not asked',
            'fetched': '2026-11-06', 'target': '301', 'target_label': None}
    for resolved, want in (
            ({'kind': 'fetched', 'days': 27.4335, 'record': moon, 'label': 'Earth'},
             'Orbital period: 27 days<br>'),
            ({'kind': 'typed', 'days': 87.969, 'record': None, 'label': None},
             'Orbital period: 87.969 days<br>')):
        hover = orbital_period.period_hover_lines(resolved)
        panel = orbital_period.period_panel_text(resolved)
        counts['period'] = counts.get('period', 0) + 2
        if (not hover.startswith(want) or 'year' in hover.split('<br>')[0]
                or 'yr' in panel):
            findings.append(('A PERIOD UNDER A YEAR NOT IN DAYS ONLY',
                             'want %r: %s | %s'
                             % (want, hover.replace('<br>', ' / '), panel)))


# THE PERIOD'S REASON (L-535, Tony's rulings of 2026-11-15). The words
# are typed here from the rulings, not read from orbital_period, so a
# changed sentence shows. The hover's last lines and the export's
# "reason" must both be these words: one source, two readers.
YEAR_DIGITS = 'so only the digits that stay the same over a year are shown.'
REASON_CASES = [
    ('a planet or a moon', {'error_from': 'year_change', 'sbdb_sigma_days': None,
                            'sbdb_status': 'not a small body; SBDB not asked'},
     'JPL gives no uncertainty for this period, ' + YEAR_DIGITS),
    ("a small body rounded to JPL's uncertainty",
     {'error_from': 'sigma', 'sbdb_sigma_days': 0.002,
      'sbdb_status': 'SBDB sigma for the period'},
     "Rounded to JPL's stated uncertainty in the orbit."),
    ("a small body whose uncertainty is under its year's change",
     {'error_from': 'year_change', 'sbdb_sigma_days': 0.0002,
      'sbdb_status': 'SBDB sigma for the period'},
     "JPL's uncertainty for this period is smaller than its change over a year, "
     + YEAR_DIGITS),
    ('a small body the database gives no uncertainty for',
     {'error_from': 'year_change', 'sbdb_sigma_days': None,
      'sbdb_status': 'SBDB gives no sigma for the period'},
     "JPL's small-body database gives no uncertainty for this period, " + YEAR_DIGITS),
]


def check_period_reason(findings, counts):
    import export_objects
    for label, fields, want in REASON_CASES:
        rec = {'days': 1680.1, 'error_days': 0.004, 'center': '@sun', 'target': '1',
               'fetched': '2026-11-15'}
        rec.update(fields)
        hover = orbital_period.period_hover_lines(
            {'kind': 'fetched', 'days': rec['days'], 'record': rec, 'label': 'the Sun'})
        said = ' '.join(hover.split('<br>')[2:])
        counts['period'] = counts.get('period', 0) + 2
        if said != want:
            findings.append(('PERIOD REASON NOT THE RULED WORDS',
                             '%s: %r, want %r' % (label, said, want)))
        for line in hover.split('<br>'):
            if len(line) >= 98:
                findings.append(('PERIOD LINE TOO WIDE', '%s, %d characters: %s'
                                 % (label, len(line), line)))
        cache = {'Ceres': {'period': rec, 'metadata': {'horizons_id': '1',
                                                       'center_body': '@sun'}}}
        block, _ = export_objects.period_block('Ceres', 'asteroid', cache, {})
        got = (block or {}).get('reason')
        if got != said or not isinstance(got, str) or '<br>' in got:
            findings.append(("EXPORT REASON NOT THE HOVER'S",
                             '%s: export %r, hover %r' % (label, got, said)))


def _held_export():
    """The objects export as written, data/objects_export.json."""
    import json
    with open(EXPORT, encoding='utf-8') as fh:
        return json.load(fh)


def check_prediction_export(findings, counts):
    """The ring moons' prediction as the website is sent it: the sentence
    without its four-figures half, with its sources, from
    position_accuracy.prediction_block and in the export as written, and
    for no other body."""
    held = (_held_export().get('objects') or {})
    for obj in OBJECT_DEFINITIONS:
        name = obj.get('name')
        block = pa.prediction_block(name)
        served = (held.get(obj.get('key')) or {}).get('prediction')
        counts['prediction'] = counts.get('prediction', 0) + 1
        if name not in WORDS_PREDICTED:
            if block is not None or served is not None:
                findings.append(('PREDICTION CLAIMED', '%s is sent a prediction' % name))
            continue
        want = WORDS_PREDICTED[name][len(FOUR_FIGURES_HALF):]
        for where, got in (('prediction_block', block), ('the export', served)):
            sentence = (got or {}).get('sentence')
            if sentence is not None and 'four figures' in sentence:
                findings.append(('FOUR FIGURES SERVED', '%s: %s sends "%s"'
                                 % (name, where, sentence)))
            elif sentence != want:
                findings.append(('PREDICTION NOT SERVED', '%s: %s sends %r, not "%s"'
                                 % (name, where, sentence, want)))
            sources = (got or {}).get('sources') or []
            addresses = [s.get('address') for s in sources]
            if addresses != PREDICTION_ADDRESSES[name] or not all(
                    s.get('text') and s.get('label') for s in sources):
                findings.append(('PREDICTION SOURCE MISSING', '%s: %s cites %r'
                                 % (name, where, addresses)))


def run_checks(sky_source=None, orrery_source=None):
    findings = []
    counts = {'hovers': 0, 'lines': 0, 'answers': 0, 'pairs': 0, 'sweep': 0, 'odd': 0,
              'period': 0}
    for fx in FIXTURES:
        judge_fixture(fx, findings, counts)
    check_period_sentence(findings, counts)
    check_period_reason(findings, counts)
    check_odd_inputs(findings, counts)
    check_symmetry(findings, counts)
    check_every_object(findings, counts)
    check_2xr_reading(findings, counts)
    scan_sources(findings, sky_source, orrery_source)
    scan_retired(findings)
    check_removed_rows(findings, counts)
    check_prediction_export(findings, counts)
    return findings, counts


# ============================================================================
# THE PLANTED FAULTS
# ============================================================================

@contextmanager
def _patched(module, attr, value):
    if not hasattr(module, attr):
        raise AttributeError('%s has no %s to plant a fault in' % (module.__name__, attr))
    old = getattr(module, attr)
    setattr(module, attr, value)
    try:
        yield
    finally:
        setattr(module, attr, old)


def _side_wrapped(change):
    """A planted _side: the real one, then change(side, name, role, obj_data)."""
    real = pa._side

    def side(name, role, center_name, obj_data, objects, pp):
        s = real(name, role, center_name, obj_data, objects, pp)
        return change(s, name, role, obj_data)
    return _patched(pa, '_side', side)


@contextmanager
def _row_finer():
    rv = dict(pa.ROW_VALUES)
    rv[JS] = rv[JS] / 10
    with _patched(pa, 'ROW_VALUES', rv):
        yield


@contextmanager
def _sigma_invented():
    def change(s, name, role, od):
        if role == 'body' and (s.get('kind') == 'none' or s.get('why') == 'not_included'):
            return pa._sourced_side(name, 1e-6, name, 'sigma', speed_err_km_s=1e-9)
        return s
    with _side_wrapped(change):
        yield


@contextmanager
def _floor_meters():
    with _patched(pa, 'DISTANCE_FLOOR_EXPONENT_KM', -3):
        yield


@contextmanager
def _line_dropped():
    real = pa.distance_speed_lines

    def lines(*a, **k):
        return [ln for ln in real(*a, **k) if 'light-' not in ln]
    with _patched(pa, 'distance_speed_lines', lines):
        yield


@contextmanager
def _typed_sky():
    real = celestial_coordinates.get_precision_note

    def note(obj_data, obj_name=None):
        got = real(obj_data, obj_name)
        return got if got else '+/-0.005 arcsec'
    with _patched(celestial_coordinates, 'get_precision_note', note):
        yield


@contextmanager
def _speed_finer():
    with _patched(pa, 'SPEED_FLOOR_EXPONENT_KM_S', -6):
        yield


@contextmanager
def _read_by_position():
    """A parser that reads the 2xr columns at their recorded positions."""
    names = [x.strip() for x in RECORDED_2XR_HEADER.split(',')]
    at = {n: i for i, n in enumerate(names)}

    def parse(text):
        lines = text.split('\n')
        i = next(k for k, ln in enumerate(lines) if '$$SOE' in ln)
        toks = lines[i + 1].split(',')
        return [{n: pa._num(toks[at[n]]) for n in ('X', 'Y', 'Z', 'VX', 'VY', 'VZ',
                                                   'R_s', 'VR_s', 'VT_s', 'VN_s')}]
    with _patched(pa, 'parse_vectors_2xr', parse):
        yield


@contextmanager
def _centre_ignored():
    def change(s, name, role, od):
        return {'kind': 'reference', 'name': name} if role == 'centre' else s
    with _side_wrapped(change):
        yield


@contextmanager
def _zero_sigma_kept():
    def finite(x):
        try:
            return float(x)
        except (TypeError, ValueError):
            return None
    with _patched(pa, '_finite_positive', finite):
        yield


@contextmanager
def _voyager_angle():
    """The data-sheet branch put back: Voyager 1's sky angle at its distance
    from Earth, about 2 x 10^5 km, as its distance's error."""
    def change(s, name, role, od):
        if role == 'body' and name.startswith('Voyager'):
            return pa._sourced_side(name, 2.0e5, name, 'row',
                                    orbit_words="%s's path" % name)
        return s
    with _side_wrapped(change):
        yield


@contextmanager
def _surface_dropped_for_giants():
    """Build 1's first form: no surface line for the Sun or a giant planet."""
    real = pa.distance_speed_lines
    giants = {'Sun', 'Jupiter', 'Saturn', 'Uranus', 'Neptune', 'Planet 9'}

    def lines(acc, distance_au, speed_au_per_day, center_name, center_radius_km):
        out = real(acc, distance_au, speed_au_per_day, center_name, center_radius_km)
        if center_name in giants:
            out = [ln for ln in out if not ln.startswith('Distance to Center Surface')]
        return out
    with _patched(pa, 'distance_speed_lines', lines):
        yield


@contextmanager
def _database_for_planets():
    """Build 1's first form: every body told about the small-body database."""
    with _patched(orbital_period, '_sbdb_asked', lambda status: True):
        yield


@contextmanager
def _target_words_dropped():
    """L-445: Earth's period printed with no word of whose it is."""
    with _patched(orbital_period, 'target_words', lambda rec: ''):
        yield


@contextmanager
def _jpl_none_called_not_fetched():
    # The code before 2026-10-29: JPL's "n.a." said as not included here.
    def change(s, name, role, od):
        if s.get('kind') == 'fallback' and role == 'body' and isinstance(
                (od or {}).get('position_uncertainty'), dict):
            return pa._fallback_side(name, 'not_included')
        return s
    with _side_wrapped(change):
        yield


@contextmanager
def _failed_given_a_number():
    # A failed question said as no source read, not as JPL's figure not
    # yet included.
    def change(s, name, role, od):
        pu = (od or {}).get('position_uncertainty') if role == 'body' else None
        if isinstance(pu, dict) and pu.get('missing') and (
                s.get('kind') == 'none' or s.get('why') == 'not_included'):
            return pa._fallback_side(name, 'unread')
        return s
    with _side_wrapped(change):
        yield


@contextmanager
def _not_shown_back():
    """The build of the morning of 2026-11-29: no distance where JPL's
    figure was not fetched."""
    real = pa.distance_speed_lines

    def lines(acc, *a, **k):
        if acc.get('why') == 'not_included':
            return ['Distance from Center: not shown', 'Velocity: not shown',
                    "No distance is shown: JPL's own uncertainty for this position is",
                    'not yet included.']
        return real(acc, *a, **k)
    with _patched(pa, 'distance_speed_lines', lines):
        yield


@contextmanager
def _slow_speed_four():
    words = dict(pa.SPEED_WORDS)
    words['floor'] = SPEED_FOUR
    with _patched(pa, 'SPEED_WORDS', words):
        yield


@contextmanager
def _british_speed():
    words = dict(pa.SPEED_WORDS)
    words['floor'] = SPEED_FLOOR + ' (To the metre per second.)'
    with _patched(pa, 'SPEED_WORDS', words):
        yield


@contextmanager
def _not_included_speed_as_none():
    words = dict(pa.SPEED_WORDS)
    words['not_included'] = SPEED_FOUR
    with _patched(pa, 'SPEED_WORDS', words):
        yield


@contextmanager
def _old_year_sentence():
    """The sentence before L-535: the year's change named, JPL's
    uncertainty not."""
    real = orbital_period.period_reason_lines

    def lines(rec):
        out = real(rec)
        if (rec or {}).get('error_from') == 'year_change':
            return ['Rounded to how much the period changes in a year.']
        return out
    with _patched(orbital_period, 'period_reason_lines', lines):
        yield


@contextmanager
def _export_reason_apart():
    """The export's sentence typed apart from the hover's."""
    with _patched(orbital_period, 'period_reason',
                  lambda rec: 'Rounded to how much the period changes in a year.'):
        yield


@contextmanager
def _km_whole():
    with _patched(pa, '_million_km_text',
                  lambda value_km, place: '{:,} kilometers'.format(int(round(value_km)))):
        yield


@contextmanager
def _counts_apart():
    with _patched(pa, '_shared_count', min):
        yield


@contextmanager
def _au_always_first():
    with _patched(pa, '_au_leads', lambda center_name: True):
        yield


@contextmanager
def _fallback_whole():
    with _patched(pa, 'FALLBACK_FIGURES', 30):
        yield


@contextmanager
def _pair_row_dropped():
    with _patched(pa, 'PAIR_ROW_NAMES', {}):
        yield


@contextmanager
def _checks_claimed():
    with _patched(pa, 'CHECKED_AROUND_PARENT', frozenset(pa.CHECKED_AROUND_PARENT) | {'Triton'}):
        yield


def check_removed_rows(findings, counts):
    """The four class rows removed Dec 1 (L-558) are in neither the store
    nor the accuracy module's maps."""
    for name in REMOVED_ROWS:
        counts['removed'] = counts.get('removed', 0) + 1
        if hasattr(cn, name) or name in pa.ROW_VALUES \
                or name in pa.CLASS_ROW_NAMES.values():
            findings.append(('A REMOVED ROW STILL READ', '%s is back in the store or '
                             'the accuracy maps' % name))


@contextmanager
def _removed_row_read():
    name = REMOVED_ROWS[0]
    setattr(cn, name, 10.0)
    try:
        with _patched(pa, 'ROW_VALUES', dict(pa.ROW_VALUES, **{name: 10.0})):
            with _patched(pa, 'CLASS_ROW_NAMES', {'Io': name}):
                yield
    finally:
        delattr(cn, name)


@contextmanager
def _class_figure_printed():
    row_name = 'PLU060_PLUTO_CHARON_POSITION_PLACE_KM'
    with _patched(pa, 'CLASS_ROW_NAMES', {'Metis': row_name}):
        yield


@contextmanager
def _callisto_checked():
    with _patched(pa, 'CHECKED_AROUND_PARENT',
                  frozenset(pa.CHECKED_AROUND_PARENT) | {'Callisto'}):
        yield


@contextmanager
def _titan_checked():
    with _patched(pa, 'SATELLITE_ROW_NAMES',
                  dict((k, v) for k, v in pa.SATELLITE_ROW_NAMES.items() if k != 'Titan')):
        with _patched(pa, 'CHECKED_AROUND_PARENT',
                      frozenset(pa.CHECKED_AROUND_PARENT) | {'Titan'}):
            yield


@contextmanager
def _ring_moon_unread():
    with _patched(pa, 'PREDICTED_PAST_SPAN', {}):
        yield


@contextmanager
def _prediction_year_typed():
    with _patched(pa, 'cassini_end_year', lambda: 2018):
        yield


@contextmanager
def _triton_predicted():
    with _patched(pa, 'PREDICTED_PAST_SPAN',
                  dict(pa.PREDICTED_PAST_SPAN, Triton='Voyager')):
        yield


@contextmanager
def _four_figures_served():
    with _patched(pa, 'prediction_words', pa.predicted_words):
        yield


@contextmanager
def _export_without_pan():
    real = _held_export

    def held():
        export = real()
        export['objects']['pan'].pop('prediction', None)
        return export
    g = globals()
    g['_held_export'] = held
    try:
        yield
    finally:
        g['_held_export'] = real


@contextmanager
def _sources_left_off():
    real = pa.prediction_block

    def bare(name):
        block = real(name)
        return None if block is None else dict(block, sources=[])
    with _patched(pa, 'prediction_block', bare):
        yield


@contextmanager
def _lagrange_on_fallback():
    def change(s, name, role, od):
        return pa._fallback_side(name, 'unread') if s.get('kind') == 'whole' else s
    with _side_wrapped(change):
        yield


def _sky_source_with_table():
    with open(os.path.join(HERE, 'celestial_coordinates.py'), encoding='utf-8') as f:
        src = f.read()
    return src + "\nMAJOR_BODY_UNCERTAINTIES = {'Mercury': 0.005}\n"


def _orrery_source_without_2xr():
    with open(os.path.join(HERE, 'palomas_orrery.py'), encoding='utf-8') as f:
        src = f.read()
    return src.replace('fetch_small_body_state(', 'fetch_small_body_state_REMOVED(')


PLANTS = [
    ("Jupiter's row read ten times finer", _row_finer, {}, 'PLANET FINER THAN ITS ROW'),
    ('a missing sigma turned into a tiny one', _sigma_invented, {},
     'NUMBER WHERE NONE IS EARNED'),
    ('the kilometre floor moved to metres', _floor_meters, {}, 'FINER THAN THE FLOOR'),
    ('the light-time line left out', _line_dropped, {}, 'LINE DROPPED'),
    ('a typed sky value put back', _typed_sky,
     {'sky_source': 'table'}, 'TYPED SKY VALUE'),
    ("the speed's floor moved to a millimetre a second", _speed_finer, {},
     'SPEED FINER THAN ITS ERROR'),
    ("fetch_position's 2xr call removed", None, {'orrery_source': 'no2xr'}, 'DISPATCH'),
    ('the 2xr columns read by position', _read_by_position, {}, '2XR READ BY POSITION'),
    ("the plot's centre ignored", _centre_ignored, {}, 'CENTRE IGNORED'),
    ('a zero sigma taken as a figure', _zero_sigma_kept, {}, 'ZERO SIGMA TAKEN AS A FIGURE'),
    ("a Voyager's sky angle setting its distance", _voyager_angle, {},
     'SPACECRAFT NOT ON THE FALLBACK'),
    ('the surface line dropped for a giant planet', _surface_dropped_for_giants, {},
     'SURFACE LINE DROPPED'),
    ('the small-body database named for a planet', _database_for_planets, {},
     'DATABASE MENTIONED FOR A PLANET OR MOON'),
    ("a period asked of another body printed as the body's own", _target_words_dropped, {},
     'TARGET WORDS DROPPED'),
    ('JPL\'s "n.a." said as not included', _jpl_none_called_not_fetched, {},
     "JPL'S NONE SAID AS NOT INCLUDED"),
    ('a failed question said as no source read', _failed_given_a_number, {},
     'NOT-INCLUDED WORDS MISSING'),
    ('"not shown" put back for a figure not fetched', _not_shown_back, {},
     'NOT SHOWN WHERE FOUR FIGURES STAND'),
    ("a slow body's speed said as four figures", _slow_speed_four, {},
     'SLOW SPEED NOT SAID TO THE METRE'),
    ('a British spelling put back in a hover', _british_speed, {}, 'RETIRED WORDS'),
    ("a speed whose figure was not fetched said as JPL stating none",
     _not_included_speed_as_none, {}, 'NOT-INCLUDED SPEED SAID AS NONE STATED'),
    ("the period's old year sentence put back", _old_year_sentence, {},
     'PERIOD REASON NOT THE RULED WORDS'),
    ("the export's reason worded apart", _export_reason_apart, {},
     "EXPORT REASON NOT THE HOVER'S"),
    ('kilometres printed whole, not in millions', _km_whole, {}, 'NOT IN MILLIONS OF KM'),
    ('each unit keeping only its own count', _counts_apart, {}, 'FEWER FIGURES THAN EARNED'),
    ('au put first near a body', _au_always_first, {}, 'UNITS IN THE WRONG ORDER'),
    ('the fallback printed to the whole kilometre', _fallback_whole, {},
     'FALLBACK NOT FOUR FIGURES'),
    ("Pluto's and Charon's row not used", _pair_row_dropped, {},
     'PLUTO AND CHARON NOT BY THEIR ROW'),
    ('sentence 8 given to a moon nobody checked', _checks_claimed, {},
     'CHECKS CLAIMED WHERE NONE WAS MADE'),
    ('a Lagrange point put on the fallback', _lagrange_on_fallback, {},
     'LAGRANGE POINT NOT TO THE WHOLE KILOMETRE'),
    ('a removed class row still read', _removed_row_read, {},
     'A REMOVED ROW STILL READ'),
    ('a class figure printed for a Jupiter moon', _class_figure_printed, {},
     'CLASS FIGURE PRINTED'),
    ('Callisto given sentence 8', _callisto_checked, {},
     'CHECKS CLAIMED WHERE NONE WAS MADE'),
    ("Titan's row dropped, sentence 8 back", _titan_checked, {},
     'CHECKS CLAIMED WHERE NONE WAS MADE'),
    ('a ring moon given sentence 5', _ring_moon_unread, {}, 'PREDICTION NOT SAID'),
    ("the prediction's year not Cassini's end", _prediction_year_typed, {},
     'PREDICTION NOT SAID'),
    ("Triton given the ring moons' sentence", _triton_predicted, {}, 'PREDICTION CLAIMED'),
    ('the four-figures half served to the website', _four_figures_served, {},
     'FOUR FIGURES SERVED'),
    ("the export written without Pan's prediction", _export_without_pan, {},
     'PREDICTION NOT SERVED'),
    ("the prediction's sources left off", _sources_left_off, {},
     'PREDICTION SOURCE MISSING'),
]


def main():
    problems = []
    for label, ctx, sources, expected_cls in PLANTS:
        kw = {}
        if sources.get('sky_source') == 'table':
            kw['sky_source'] = _sky_source_with_table()
        if sources.get('orrery_source') == 'no2xr':
            kw['orrery_source'] = _orrery_source_without_2xr()
        try:
            if ctx is None:
                findings, _ = run_checks(**kw)
            else:
                with ctx():
                    findings, _ = run_checks(**kw)
        except Exception as ex:
            print('planted: %-42s COULD NOT BE PLACED (%s: %s)'
                  % (label, type(ex).__name__, ex))
            problems.append('planted fault could not be placed: %s' % label)
            continue
        hits = [d for c, d in findings if c == expected_cls]
        if hits:
            print('planted: %-42s caught as %s (%s)' % (label, expected_cls, hits[0]))
        else:
            print('planted: %-42s NOT CAUGHT; findings: %s'
                  % (label, sorted(set(c for c, _ in findings)) or 'none'))
            problems.append('planted fault not caught: %s' % label)

    findings, counts = run_checks()
    for cls, detail in findings:
        print('FAIL: %s -- %s' % (cls, detail))
        problems.append('%s -- %s' % (cls, detail))
    rows = sorted(set(fx[3][1] for fx in FIXTURES
                      if fx[3][0] in ('row', 'centre_row', 'four_or_row', 'class')) | {PLU})
    sigmas = ['%s from %s' % (fx[0], fx[1]) for fx in FIXTURES if 'sigma' in fx[3][0]]
    print('compared: every distance line (au and millions of km, light time, surface) and '
          'every speed line (au/day, km/hr, km/sec), against figures worked out here from '
          '%s; the fixture 3-sigma figures for %s; four figures on the fallback; the stated '
          'floors (whole kilometres, one metre per second); the one sentence for each, typed '
          'from the rulings; plus the sky-position note, celestial_coordinates.py and the '
          'dispatch in palomas_orrery.py' % (', '.join(rows), ', '.join(sigmas)))
    print('examined: %s' % ', '.join(
        '%s from %s%s' % (fx[0], fx[1], ' (its 2xr missing)'
                          if fx[2].get('position_uncertainty', {}).get('missing') else '')
        for fx in FIXTURES))
    if problems:
        print('POSITION DIGITS: FAIL -- %d problem(s)' % len(problems))
        return 1
    print('POSITION DIGITS: PASS -- %d of %d planted faults caught by name; %d hovers '
          'examined, %d lines compared against their figures; %d pairs printed the same '
          'from either end; %d hovers of every listed object from the Sun, Earth and '
          'Neptune; %d recorded 2xr answers read by column name; %d period sentences; '
          '%d listed objects checked for the ring moons\' prediction, sent to the website '
          'for Pan, Prometheus and Pandora only'
          % (len(PLANTS), len(PLANTS), counts['hovers'], counts['lines'], counts['pairs'],
             counts['sweep'], counts['answers'], counts['period'], counts['prediction']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
