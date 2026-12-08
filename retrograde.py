"""
retrograde.py -- the one home of the word "retrograde" (L-574): which
bodies the orrery and the website call retrograde, and the words they
say it in. Every hover, description and export asks here; nothing types
the word for a body.

THE RULE (Tony's rulings of Dec 4, 2026, the talk of L-574 Part 2)

    A body around the Sun is retrograde when its inclination from the
    ecliptic in JPL's orbit solution is over 90 degrees. For a small body
    that is the solution's i in JPL's Small-Body Database, kept in
    data/small_body_solutions.json (path_or_orbit.solution_i). A planet
    has no record there; its i is the one the orrery's cache of JPL's
    elements holds around the Sun.

    A moon is retrograde when its tilt is over 90 degrees from the plane
    JPL's table of mean elements gives for that moon: its Laplace plane,
    the planet's equator, or the ecliptic. The Laplace plane is the plane
    the moon's orbit slowly turns around, like a wobbling top (its tilt
    stays nearly the same while its direction circles); close in it is
    the planet's equator, far out it lies near the planet's path around
    the Sun. The
    table's plane and tilt are stored in once_around.py (REFERENCE_PLANES,
    TABLE_TILT_DEG), for the 36 moons whose plane is stored.

    No plane on record, no word. A moon with no stored plane (Pluto's
    until its fold stores them) gets nothing.

    Tony, Dec 4: "use JPL's table, as proposed"; the sentence for a moon
    names the planet's spin ("Spin sentence for all").

URANUS'S POLE END: DO NOT "FIX" IT (Tony's ruling of Dec 4, 21:47, "Yes":
the stored direction stays; a moon's plane is stored with JPL's direction)

    JPL's table (https://ssd.jpl.nasa.gov/sats/elem/sep.html, the page
    https://ssd.jpl.nasa.gov/sats/elem/ opens; read 2026-12-04 and
    2026-12-05) measures Uranus's five large moons ("mean equatorial
    orbital elements", URA182) from the end of Uranus's axis OPPOSITE the
    IAU north pole stored in constants_new.planet_poles (257.311,
    -15.175). The table prints no pole for those five; JPL's paper on
    URA182 does (Jacobson and Park 2025, AJ 169:65, the pole equation):
    77.311258, +15.171977 at J2000, that opposite end, 0.003 degrees
    from the IAU pole turned over. Uranus's fold (L-558, Dec 5) stores it
    as the five moons' plane in once_around.REFERENCE_PLANES, cited
    there. For Portia and Mab (URA184, Laplace planes) the table gives
    the pole, 77.3, +15.2, with a Tilt of 180.0, the same end. Horizons'
    own body-equator frame uses IAU north, and in it Ariel's i is 179.98
    (2026-12-05). So anything that measures a Uranian moon from
    Horizons' planet-equator frame, or from planet_poles as it stands,
    gets Uranus's regular moons backwards. test_retrograde.py holds the
    stored planes to the cached orbits (check 5) and fails if an end
    turns.

THE WORDS (approved by Tony, Dec 4, 2026)

    Around the Sun:  SUN_SENTENCE.
    Around a planet: MOON_SENTENCE, with the planet's name. It is said
    only where it is true: the angle of the moon's orbit axis (from the
    cache's elements) from the planet's spin axis (its pole in
    constants_new.planet_poles, turned over where
    constants_new.planet_spin_sense is -1) must be over 90 degrees, or
    the sentence is refused by name (Refused). Phoebe's is 152 degrees.
    The orbit hover of a moon with a stored plane carries the deciding
    figure in two more lines (orbit_hover_lines). A moon that is not
    retrograde is said to go around "the same way <planet> spins" under
    the same check turned round: its orbit axis must be 90 degrees or
    less from the spin axis, or those words are left out and the failure
    printed by name (L-558, Dec 6: built for a moon added later).

A NAMED FAILURE, NEVER A QUIET DEFAULT

    A small body with no i on record raises path_or_orbit.NoSolution; a
    moon sentence that would be false raises Refused. The export stops on
    either by name; the orrery prints it by name and says no word.

Functions:
    moon_tilt(horizons_id)        -> JPL's table figure (text) or None
    moon_verdict(horizons_id)     -> True, False, or None (no plane)
    sun_tilt(f, solutions, cache) -> i from the ecliptic (text) or None
    verdict(f, solutions, cache)  -> True, False, or None (no word)
    spin_angle(f, cache)          -> degrees, orbit axis from spin axis
    sentence(f, solutions, cache) -> the sentence, or ""
    entry_named(name)             -> the entry of celestial_objects.py
    sentence_or_none(f)           -> the sentence, or "" with the failure
                                     printed (the orrery's own use)
    orbit_hover_lines(name, lead) -> the moon orbit hover's lines, or ""
    with_sentence(text, f)        -> text with the sentence after it

Consumed by: celestial_objects.build_objects_list (every orrery hover
that prints mission_info), export_objects.py (the website's
description), idealized_orbits.py (the moon orbit hovers),
orbital_param_viz.py (the explainer's arrow). Tested by
test_retrograde.py.

Role: computation
Domain: orrery

Module created: December 4, 2026 with Anthropic's Claude Opus 5.5 (L-574,
"retrograde" said by rule; the brief
documentation/COORD_L574_retrograde_by_rule_brief_20261204.md, the
measure documentation/worksheets/measure_L574_retrograde_by_rule_20261204.md).
Module updated: December 5, 2026 with Anthropic's Claude Opus 5.5 (L-574:
the hover's plane "turns around like a wobbling top", Tony's word, TOP).
Module updated: December 5, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Uranus's fold, Part 3: words only. Uranus's seven moons now have stored
planes, so 30 moons; the pole paragraph cites Jacobson and Park's pole
where it said the end was inferred, and credits Tony's ruling of Dec 4,
21:47; LIMIT_DEG's source says where the words its quotation cuts are
on record. No code changed.)
Module updated: December 5, 2026, night, with Anthropic's Claude Opus 5.5
(L-558: a moon's "Not retrograde" hover ends "so it goes around <planet>
the same way <planet> spins", where it said "the usual way"; Tony's
ruling of Dec 5, "yes", his run record WHERE_WE_ARE_12-5-26_1443. Checked
the same night: each of the 29 such moons' orbit axis is 0.0 to 27.7
degrees from its planet's spin axis (spin_angle; the Moon the largest),
so the words are true for each. Words only.)
Module updated: December 6, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Neptune's fold, Part 3: Neptune's six moons have stored planes, so 36;
the "same way <planet> spins" words are now checked by spin_angle, as the
retrograde sentence is, and left out by name when they would be false
(the design record's first leftover, built without a ruling).)
Module updated: December 6, 2026, night, with Anthropic's Claude Opus 5.5
(L-558, after Tony's look: a moon whose plane is in
once_around.TABLE_PLANE_ONLY, Nereid, has its tilt said only as "its tilt
from the ecliptic ... in JPL's table", not "the plane its orbit slowly
turns around", which was not read for it; Tony's ruling of Dec 6, "A".)
Module updated: December 7, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Pluto's fold, Part 3, ruling 9: the relevant spin for Pluto's moons is
the way Pluto and Charon circle their centre of mass, not Pluto's own.
SYSTEM_CIRCLING: a Pluto moon's "same way" words read "so it goes around
the same way Pluto and Charon circle each other", checked by spin_angle
against the pole of Charon's orbit (once_around.REFERENCE_PLANES, JPL's
PLU060 pole) with the moon's cached elements around '@9'; Charon, one of
the pair, carries no such words.)
"""

import json
import math
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join("data", "osculating_cache.json")

LIMIT_DEG = 90.0
# Source: the meaning of the word, Tony's ruling of Dec 4, 2026 (L-574):
# Source+: "for planets that is determined by the ecliptic inclination
# Source+: greater than 90 degrees ... the same rule applies for moons".
# Source+: His whole sentence is not on record; the words the "..." cuts
# Source+: are on record only as the ledger restates them (L-574, RULED,
# Source+: 3): "the same rule as for planets, over 90 degrees, from the
# Source+: plane the moon's orbit turns around". A definition, not a
# Source+: measurement.

SUN_SENTENCE = ("Retrograde: it moves around the Sun in the opposite "
                "direction to the planets.")
MOON_SENTENCE = ("Retrograde: it moves around {planet} in the opposite "
                 "direction to the way {planet} spins.")

HOVER_LINE_MAX = 97
# Source: orrery-coding-conventions, Hover Line Width: every hover line
# Source+: under 98 characters (orbital_period.period_hover_lines says the
# Source+: same). A convention, not a measurement.

# The hover's picture of the precession: the orbit's tilt circles the
# plane the way a top's axis wobbles while it spins. Tony, Dec 5, 2026:
# "Yes, wobbling top" (the picture his; "wobbling" so the reader sees the
# slow circle of the axis, not the fast spin).
TOP = "like a wobbling top"

# A moon's planet by the first digit of its Horizons id (3xx the Moon,
# 4xx Mars's, ... 9xx Pluto's); the planet's own id is that digit and 99.
PLANETS = {"3": "Earth", "4": "Mars", "5": "Jupiter", "6": "Saturn",
           "7": "Uranus", "8": "Neptune", "9": "Pluto"}

HELIO_CENTRES = ("@sun", "@10", "sun", "10", "@0", "0", "@ssb", "ssb")

# A system whose moons are checked against the way its two largest bodies
# circle each other, not the planet's spin, by the first digit of the
# moon's id (L-558, Pluto's fold, ruling 9, Tony: "the relevant spin axis
# for the system is not Pluto but the barycenter and all the bodies
# orbital rotation around it"). "centre": where the moon's elements are
# cached around; "pole_of": the id whose stored plane in
# once_around.REFERENCE_PLANES is the circling's pole (the pole of
# Charon's orbit, JPL's PLU060 pole; Charon goes around it the forward
# way, its tilt 0.0 in JPL's table); "words": what goes around the same
# way; "pair": the ids that ARE the circling, which carry no such words.
SYSTEM_CIRCLING = {
    "9": {"centre": "@9", "pole_of": "901",
          "words": "Pluto and Charon circle each other",
          "pair": ("901",)},
}


class Refused(Exception):
    """A sentence the rule will not say, because it would be false."""

    def __init__(self, name, why):
        Exception.__init__(self, "%s: %s" % (name, why))
        self.name = name
        self.why = why


# ------------------------------------------------------------ the store

_LOADED = {}


def load_cache(root=ROOT):
    """The orrery's cache of JPL's elements, {name: record}; {} when there
    is none. Read again when the file changes on disk."""
    path = os.path.join(root, CACHE)
    try:
        stamp = os.path.getmtime(path)
    except OSError:
        return {}
    held = _LOADED.get(path)
    if held and held[0] == stamp:
        return held[1]
    with open(path, "r", encoding="utf-8") as handle:
        cache = json.load(handle)
    _LOADED[path] = (stamp, cache)
    return cache


def planet_of(horizons_id):
    """The planet a moon goes around, by its Horizons id; None for an id
    that is not a planet's moon (a planet itself, or a small body's
    moon)."""
    ident = str(horizons_id)
    if len(ident) != 3 or not ident.isdigit() or ident.endswith("99"):
        return None
    return PLANETS.get(ident[0])


# ------------------------------------------------------------ the verdicts

def moon_tilt(horizons_id):
    """The moon's tilt from its stored plane as JPL's table prints it, or
    None when no plane is stored for it."""
    import once_around
    ident = str(horizons_id)
    if ident not in once_around.REFERENCE_PLANES:
        return None
    return once_around.TABLE_TILT_DEG.get(ident)


def moon_verdict(horizons_id):
    """True when the moon's tilt from its stored plane is over LIMIT_DEG,
    False when not, None when no plane is stored (no word)."""
    tilt = moon_tilt(horizons_id)
    if tilt is None:
        return None
    return float(tilt) > LIMIT_DEG


def _around_sun(f):
    ident = str(f.get("id", ""))
    return (f.get("object_type") in ("orbital", "trajectory")
            and not ident.startswith("-"))


def sun_tilt(f, solutions=None, cache=None):
    """A body around the Sun's i from the ecliptic, as text, or None (no
    word): for a small body the solution's i (raises NoSolution); for any
    other the i of its cached elements around the Sun, when it has them."""
    import path_or_orbit
    if not _around_sun(f):
        return None
    if path_or_orbit.is_small_body(f):
        return path_or_orbit.solution_i(f, solutions)
    if cache is None:
        cache = load_cache()
    rec = cache.get(f.get("name")) or {}
    centre = str((rec.get("metadata") or {}).get("center_body", "")).lower()
    i = (rec.get("elements") or {}).get("i")
    if centre not in HELIO_CENTRES or i is None:
        return None
    return repr(float(i))


def verdict(f, solutions=None, cache=None):
    """True (retrograde), False (not), or None (no word) for an entry of
    celestial_objects.py. Raises path_or_orbit.NoSolution."""
    if f.get("object_type") == "satellite":
        return moon_verdict(f.get("id"))
    i = sun_tilt(f, solutions, cache)
    if i is None:
        return None
    return float(i) > LIMIT_DEG


def _radec(ra, dec):
    ra, dec = math.radians(ra), math.radians(dec)
    return [math.cos(dec) * math.cos(ra), math.cos(dec) * math.sin(ra),
            math.sin(dec)]


def spin_angle(f, cache=None):
    """Degrees between a moon's orbit axis and its planet's spin axis.
    The orbit axis is from the moon's cached elements around its planet
    (i and Omega from the ecliptic of J2000), turned into ICRF; the spin
    axis is the planet's stored pole, turned over where the planet spins
    the other way about it. Raises Refused when either is missing."""
    from constants_new import (planet_poles, planet_spin_sense,
                               EARTH_OBLIQUITY_J2000_DEG)
    name = f.get("name")
    ident = str(f.get("id"))
    planet = planet_of(ident)
    if planet is None or planet not in planet_spin_sense:
        raise Refused(name, "no planet with a stored spin for id %s" % ident)
    if cache is None:
        cache = load_cache()
    system = SYSTEM_CIRCLING.get(ident[0])
    want = system["centre"] if system else "@%s99" % ident[0]
    rec = cache.get(name) or {}
    if system and str((rec.get("metadata") or {}).get("center_body",
                                                       "")) != want:
        # The view of the system caches its moons as name@<centre>
        # (osculating_cache_manager.get_cache_key).
        rec = cache.get("%s@%s" % (name, want.lstrip("@"))) or rec
    centre = str((rec.get("metadata") or {}).get("center_body", ""))
    if centre != want:
        raise Refused(name, "no cached elements around %s to check the "
                            "spin sentence against (found %r)"
                      % (want, centre or None))
    try:
        inc = math.radians(float(rec["elements"]["i"]))
        node = math.radians(float(rec["elements"]["Omega"]))
    except (KeyError, TypeError, ValueError):
        raise Refused(name, "its cached elements carry no i or Omega")
    n = [math.sin(inc) * math.sin(node), -math.sin(inc) * math.cos(node),
         math.cos(inc)]
    eps = math.radians(EARTH_OBLIQUITY_J2000_DEG)
    axis = [n[0], n[1] * math.cos(eps) - n[2] * math.sin(eps),
            n[1] * math.sin(eps) + n[2] * math.cos(eps)]
    if system:
        import once_around
        ra, dec = once_around.REFERENCE_PLANES[system["pole_of"]][0]
        spin = _radec(ra, dec)
    else:
        pole = planet_poles[planet]
        spin = [c * planet_spin_sense[planet]
                for c in _radec(pole["ra"], pole["dec"])]
    dot = sum(a * b for a, b in zip(axis, spin))
    return math.degrees(math.acos(max(-1.0, min(1.0, dot))))


# ------------------------------------------------------------ the words

def sentence(f, solutions=None, cache=None):
    """The sentence for an entry of celestial_objects.py, or "" when it is
    not retrograde or has no word. Raises path_or_orbit.NoSolution, and
    Refused for a moon whose sentence would be false."""
    if not verdict(f, solutions, cache):
        return ""
    if f.get("object_type") == "satellite":
        angle = spin_angle(f, cache)
        if angle <= LIMIT_DEG:
            raise Refused(f.get("name"), "its orbit axis is %.1f deg from "
                                         "%s's spin axis, %g or less, so "
                                         "the spin sentence would be false"
                          % (angle, planet_of(f.get("id")), LIMIT_DEG))
        return MOON_SENTENCE.format(planet=planet_of(f.get("id")))
    return SUN_SENTENCE


def entry_named(name):
    """The entry of celestial_objects.py with this name, or None."""
    from celestial_objects import OBJECT_DEFINITIONS
    for f in OBJECT_DEFINITIONS:
        if f.get("name") == name:
            return f
    return None


def sentence_or_none(f, solutions=None, cache=None):
    """sentence() for the orrery's own drawing: a failure is printed by
    name and no word is said."""
    try:
        return sentence(f, solutions, cache)
    except Exception as exc:
        print("[RETROGRADE] no word for %s: %s" % (f.get("name"), exc),
              flush=True)
        return ""


def with_sentence(text, f, solutions=None, cache=None):
    """text with the entry's sentence after it (the orrery's mission_info);
    text unchanged when there is none."""
    said = sentence_or_none(f, solutions, cache)
    if not said:
        return text
    return ("%s %s" % (text, said)).strip() if text else said


def orbit_hover_lines(name, cache=None, lead=False):
    """The lines a moon's osculating orbit hover carries under its
    elements, each ending in <br>: the sentence and the deciding figure
    for a retrograde moon, the figure for one that is not, "" for a moon
    with no stored plane. With lead, each line starts with <br> instead,
    for a hover whose last line has none. Only for a hover whose i is
    from the ecliptic, which its last line says. A refused sentence is
    printed by name and leaves the hover with its figure only."""
    text = _hover_lines(name, cache)
    if lead and text:
        return "<br>" + text[:-len("<br>")]
    return text


def _hover_lines(name, cache=None):
    f = entry_named(name)
    if f is None or f.get("object_type") != "satellite":
        return ""
    tilt = moon_tilt(f.get("id"))
    if tilt is None:
        return ""
    import once_around
    planet = planet_of(f.get("id"))
    last = "(The i above is measured from the ecliptic.)<br>"
    # A plane not read as the one the orbit turns around is named only as
    # the plane JPL's table measures from (once_around.TABLE_PLANE_ONLY;
    # Nereid, Tony's ruling of Dec 6, 2026, "A").
    table_only = once_around.TABLE_PLANE_ONLY.get(str(f.get("id")))
    if table_only:
        tilt_from = "its tilt from " + table_only
    else:
        tilt_from = ("its tilt from the plane its orbit slowly turns "
                     "around " + TOP)
    if float(tilt) > LIMIT_DEG:
        said = sentence_or_none(f, cache=cache)
        lines = [said + "<br>"] if said else []
        return "".join(lines + [
            "Decided by " + tilt_from + ":<br>",
            "%s deg in JPL's table. Over %g deg means it goes around "
            "backward.<br>" % (tilt, LIMIT_DEG),
            last])
    system = SYSTEM_CIRCLING.get(str(f.get("id"))[0])
    if system:
        same_way = ", so it goes around the same way %s" % system["words"]
        axis_words = "the axis %s around" % system["words"]
    else:
        same_way = ", so it goes around %s the same way %s spins" % (planet,
                                                                     planet)
        axis_words = "%s's spin axis" % planet
    if system and str(f.get("id")) in system["pair"]:
        same_way = ""
    else:
        try:
            angle = spin_angle(f, cache)
            if angle > LIMIT_DEG:
                raise Refused(f.get("name"), "its orbit axis is %.1f deg "
                                             "from %s, over %g, so \"the "
                                             "same way\" would be false"
                              % (angle, axis_words, LIMIT_DEG))
        except Refused as exc:
            print("[RETROGRADE] no spin words for %s: %s"
                  % (f.get("name"), exc), flush=True)
            same_way = ""
    if table_only:
        head = ("Not retrograde: %s is %s deg in JPL's table, under %g deg"
                % (tilt_from, tilt, LIMIT_DEG))
        if same_way:
            return head + ",<br>" + same_way[len(", "):] + ".<br>" + last
        return head + ".<br>" + last
    line = "is %s deg in JPL's table, under %g deg%s." % (tilt, LIMIT_DEG,
                                                          same_way)
    if len(line) > HOVER_LINE_MAX and same_way:
        # The Pluto system's words run past the hover's width (L-558):
        # the clause goes on a line of its own.
        line = ("is %s deg in JPL's table, under %g deg,<br>%s."
                % (tilt, LIMIT_DEG, same_way[len(", "):]))
    return "Not retrograde: " + tilt_from + "<br>" + line + "<br>" + last
