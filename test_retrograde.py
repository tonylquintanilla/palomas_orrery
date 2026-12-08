"""
test_retrograde.py -- the rule that says which bodies are retrograde
(retrograde.py, L-574), on the real object list, the real stores and
planted faults, with no network. Each check that can be planted is run
against its fault and must catch it.

WHAT IT CHECKS, AND THE FAULT PLANTED FOR EACH

    1. Every entry of celestial_objects.py is decided, and the ones the
       rule calls retrograde are, by name, the sixteen bodies around the
       Sun Part 1 found over 90 degrees by JPL's figures, Phoebe and
       Triton (L-558, Dec 6);
       Hale-Bopp (89.29) is not; nor any planet. Any entry the rule
       cannot decide fails by name, except 6AC4721, which JPL's database
       does not carry under that name (L-512), named. Planted: the store
       with Halley's i removed -- Halley named.
    2. Just over and just under the line: a planted moon at 90.1 degrees
       from its plane is retrograde, at 89.9 and at 90.0 is not. Planted
       fault: "over 90" read as "at or over 90".
    3. A moon with no plane stored has no word: no verdict, no sentence,
       no hover lines. Every moon the orrery lists has a plane since
       Pluto's fold (Dec 7), so the check takes Charon's out while it
       runs. Planted fault: a quiet default tilt of 0.0 for a moon with
       no plane.
    4. Agreement with JPL's table: each stored moon's orbit axis, from
       its cached elements, measured from its stored plane's pole, against
       the tilt JPL's table prints for it, within TOLERANCE_DEG. Each moon
       printed with both figures. Planted: Titan's plane's pole turned
       over -- Titan named.
    5. Uranus's pole end (Tony's ruling of Dec 4, 21:47): the planes
       stored for Ariel, Umbriel, Titania, Oberon and Miranda (Jacobson
       and Park's pole, once_around.py) and for Portia and Mab (JPL's
       Laplace pole) sit at the end of Uranus's axis opposite the IAU
       north pole in constants_new.planet_poles, the five within
       POLE_GAP_DEG of it turned over, the two within 1 degree; and no
       moon's cached orbit agrees with JPL's table from IAU north.
       Planted: the five's plane turned over -- each named.
    6. The spin sentence is said only where true: Phoebe's orbit axis is
       over 90 degrees from Saturn's spin axis, Triton's from Neptune's.
       Planted: Saturn's spin turned the other way -- Phoebe's sentence
       refused by name.
    7. The export: Halley's and Phoebe's descriptions end with the rule's
       sentence, Titan's does not say the word, and the descriptions
       carrying a sentence are exactly the exported bodies the rule calls
       retrograde (MAPS among them, which said nothing before). Planted: Halley's i removed --
       the export stops naming Halley.
    8. Every hover line the rule makes for the 36 stored moons is at most
       98 characters.
    9. The closing search: every string literal in the orrery's Python
       files, docstrings aside, outside the tests and documentation/,
       for the word and its other wordings. Each hit must be the rule's
       own module or a named exception, printed with its file, line and
       first words. Planted: a typed "Its orbit is retrograde." found.
   10. Neptune's pole, one figure (L-558, Dec 6): the planes stored for
       Triton, Despina, Galatea, Larissa and Proteus in once_around.py
       equal constants_new.planet_poles['Neptune'] to the last figure.
       Planted: the row back at its old 299.36, 43.46 -- each named.
   11. "The same way <planet> spins" only where true: each stored moon
       that is not retrograde says it when its orbit axis is 90 degrees
       or less from its planet's spin axis, and not when over. Planted:
       Neptune's spin turned the other way, with the rule's check taken
       out -- Despina named.
   12. "The plane its orbit slowly turns around" only where that was read:
       a moon in once_around.TABLE_PLANE_ONLY (Nereid) says only "its tilt
       from <the plane>" in JPL's table; every other stored moon keeps the
       turning words. Planted: the table emptied -- Nereid named.
   13. The Pluto system (L-558, Pluto's fold, ruling 9): its six planes
       equal the pole of Charon's orbit (JPL's PLU060 pole), each small
       moon's hover says "so it goes around the same way Pluto and Charon
       circle each other" and its orbit axis is 90 degrees or less from
       that pole, measured from its elements around the centre of mass;
       Charon, one of the pair, says no such words. Planted: the pole
       turned over -- Styx, Nix, Kerberos and Hydra named.

    Pluto's own plane ('999', PLANE_NOT_A_MOON) is stored for its
    once-around measure only; Pluto is not a moon, and the checks that
    walk the stored planes name it and pass it by.

Role: test
Domain: orrery

Module created: December 4, 2026 with Anthropic's Claude Opus 5.5 (L-574,
"retrograde" said by rule).
Module updated: December 5, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Uranus's fold, Part 3: Ariel leaves NO_PLANE; check 5 reads the stored
planes and tilts instead of typing JPL's table again, and gains a planted
fault.)
Module updated: December 6, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Neptune's fold, Part 3: Triton, Despina and Galatea leave NO_PLANE;
Triton joins the retrograde; check 6 names each moon's own planet; checks
10 and 11, each with its planted fault; the exception for
idealized_orbits.py's "Retrograde" goes with test_triton_rotations, the
trial it named.)
Module updated: December 6, 2026, night, with Anthropic's Claude Opus 5.5
(L-558, after Tony's look: check 12, with its planted fault.)
Module updated: December 7, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Pluto's fold, Part 3: Charon leaves NO_PLANE, which is empty, so check 3
takes Charon's plane out while it runs; the five moons join EXPECTED_NOT;
the checks read a Pluto moon's elements around the centre of mass, and
Pluto's own plane is named and passed by; check 13, with its planted
fault.)
"""

import ast
import contextlib
import copy
import io
import math
import os
import re
import sys
import tokenize
import types

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

import celestial_objects   # noqa: E402
import constants_new       # noqa: E402
import export_objects      # noqa: E402
import once_around         # noqa: E402
import path_or_orbit       # noqa: E402
import retrograde          # noqa: E402

TOLERANCE_DEG = 1.5
# Source: our choice, method: Part 1's measure (the worksheet,
# Source+: documentation/worksheets/measure_L574_retrograde_by_rule_20261204.md)
# Source+: put every stored moon within 0.5 of JPL's figure from JPL's own
# Source+: positions, Hyperion 0.92 for 0.6; a cached osculating orbit is one
# Source+: instant, so the line is wider. A pole turned over misses by
# Source+: 180 - 2i, at least 9.6 degrees for these moons (the Moon's).

EXPECTED_RETROGRADE = {
    "Halley", "Hyakutake", "Lemmon", "Ikeya-Seki", "NEOWISE", "MAPS",
    "Tsuchinshan", "ATLAS", "C/2025_K1", "C/2025_K1-B", "C/2025_K1-C",
    "C/2025_K1-D", "PANSTARRS", "Borisov", "1I/Oumuamua", "3I/ATLAS",
    "Phoebe", "Triton",
}
EXPECTED_NOT = {"Hale-Bopp", "Mercury", "Venus", "Earth", "Mars", "Jupiter",
                "Saturn", "Uranus", "Neptune", "Pluto", "Titan", "Moon",
                "Iapetus", "Hyperion", "Despina", "Galatea", "Larissa",
                "Proteus", "Nereid", "Charon", "Styx", "Nix", "Kerberos",
                "Hydra"}
NO_PLANE = ()
# Check 3's moon whose plane is taken out while it runs, since NO_PLANE is
# empty (Pluto's fold, Dec 7, 2026).
TAKEN_OUT = ("901",)
# A stored plane that is not a moon's: Pluto's, for its once-around
# measure around the centre of mass (L-558, Pluto's fold). Named and passed
# by where the checks walk the stored planes.
PLANE_NOT_A_MOON = {"999": "Pluto"}
# The Pluto system (check 13): the small moons that say the system's
# words, and the pair that says none.
PLUTO_SMALL_MOONS = ("Styx", "Nix", "Kerberos", "Hydra")
PLUTO_SYSTEM_WORDS = "the same way Pluto and Charon circle each other"
KNOWN_UNDECIDED = {
    "6AC4721": "JPL's Small-Body Database carries no record by that name "
               "(L-512); its orbit is drawn from its typed elements",
}

# Uranus's moons whose pole end check 5 tests, by Horizons id: the five
# in JPL's "mean equatorial" table (URA182), and the two in its Laplace
# table (URA184). Their planes and tilts are read from once_around.py,
# where they are cited.
URANUS_EQUATORIAL_IDS = ("701", "702", "703", "704", "705")
URANUS_LAPLACE_IDS = ("712", "726")
POLE_GAP_DEG = 0.01
# Source: our choice, method: Jacobson and Park's pole and the IAU's
# Source+: turned over are 0.003 degrees apart (the fold's design record,
# Source+: documentation/DESIGN_L558_uranus_fold_20261205.md, item 4); a
# Source+: stored figure mistyped in its first or second decimal misses by
# Source+: more.

# Neptune's moons whose plane is Neptune's equator, by Horizons id (check
# 10): their stored pole is constants_new.planet_poles['Neptune'], typed
# twice and held equal here (the design record of Dec 6,
# documentation/DESIGN_L558_neptune_fold_20261206.md, section 4, point 4).
NEPTUNE_EQUATORIAL_IDS = ("801", "805", "806", "807", "808")

SEARCH = re.compile(r"retrograd|left-handed|runs backward|"
                    r"opposite direction to (the|most) planets", re.I)
SKIP_DIRS = {".git", "__pycache__", "documentation", "skills", "docs",
             "test_output", "reports", "papers", "images", "star_data",
             "data"}
HOME = "retrograde.py"
# (file, the literal's own words that mark it -- one text or several, any
# one of which marks it -- why it may say the word)
EXCEPTIONS = [
    ("info_dictionary.py", None,
     "Tony's ruling of Dec 4: the legacy i button's text is left for its "
     "own redesign (L-571)"),
    ("coordinate_system_guide.py", "PROGRADE VS RETROGRADE",
     "the guide's reference text, which teaches what the word means"),
    ("orbital_param_viz.py", "ORBITAL PARAMETER TRANSFORMATION VISUALIZATION",
     "the explainer's info text, which teaches what the word means"),
    ("planet_visualization_utilities.py",
     ("'retrograde'", " d (retrograde)", " h (retrograde)",
      "Retrograde: spins backwards", "' (retrograde)'"),
     "a planet's own spin -- Venus's, Uranus's, Pluto's -- not an orbit "
     "(out of L-574's scope)"),
    ("shell_configs.py", "spin direction (prograde/retrograde)",
     "a planet's own spin arrow, not an orbit"),
    ("orrery_maintenance_run.py",
     ("Retrograde suite", "test_retrograde.py", "RETROGRADE TEST:"),
     "the run's row for this test, its name"),
    ("palomas_orrery_dashboard.py",
     ("Retrograde Suite", "test_retrograde.py", "RETROGRADE TEST:"),
     "the dashboard's button for this test, its name"),
    ("module_atlas.py", ("'retrograde'",),
     "the rule's module named in the atlas's list of roles"),
]

results = []


def check(ok, label):
    results.append((ok, label))
    print("  %s %s" % ("ok   " if ok else "FAIL ", label), flush=True)


def quiet(call, *args, **kwargs):
    with contextlib.redirect_stdout(io.StringIO()):
        return call(*args, **kwargs)


def plant(old, new):
    """retrograde.py with old replaced by new, as a module of its own."""
    path = os.path.join(ROOT, HOME)
    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()
    if text.count(old) != 1:
        raise SystemExit("planted fault does not match retrograde.py: %r"
                         % old)
    mod = types.ModuleType("retrograde_planted")
    mod.__file__ = path
    exec(compile(text.replace(old, new), path, "exec"), mod.__dict__)
    return mod


def without_i(solutions, name):
    sols = copy.deepcopy(solutions)
    sols[name].pop("i", None)
    return sols


def satellites_by_id():
    return dict((str(f.get("id")), f) for f in celestial_objects.OBJECT_DEFINITIONS
                if f.get("object_type") == "satellite")


def moon_plane_ids(planes=None):
    """The stored planes' ids, Pluto's own (PLANE_NOT_A_MOON) passed by."""
    planes = once_around.REFERENCE_PLANES if planes is None else planes
    return sorted(i for i in planes if i not in PLANE_NOT_A_MOON)


def moon_record(f, cache):
    """A moon's cached elements around the centre retrograde.py checks it
    against: its planet's, or for the Pluto system the centre of mass
    ('@9', the plain record or the view's '<name>@9')."""
    ident = str(f.get("id"))
    system = retrograde.SYSTEM_CIRCLING.get(ident[0])
    want = system["centre"] if system else "@%s99" % ident[0]
    rec = cache.get(f["name"]) or {}
    if (rec.get("metadata") or {}).get("center_body") != want and system:
        rec = cache.get("%s@%s" % (f["name"], want.lstrip("@"))) or rec
    return rec, want


def _axis(rec):
    eps = math.radians(constants_new.EARTH_OBLIQUITY_J2000_DEG)
    inc = math.radians(float(rec["elements"]["i"]))
    node = math.radians(float(rec["elements"]["Omega"]))
    n = [math.sin(inc) * math.sin(node), -math.sin(inc) * math.cos(node),
         math.cos(inc)]
    return [n[0], n[1] * math.cos(eps) - n[2] * math.sin(eps),
            n[1] * math.sin(eps) + n[2] * math.cos(eps)]


def _angle(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return math.degrees(math.acos(max(-1.0, min(1.0, dot))))


def _pole(pole):
    if pole is None:
        eps = math.radians(constants_new.EARTH_OBLIQUITY_J2000_DEG)
        return [0.0, -math.sin(eps), math.cos(eps)]
    return retrograde._radec(pole[0], pole[1])


# ------------------------------------------------------------ the checks

def check_bodies(rule, solutions, show=False):
    yes, no, none, undecided = [], [], [], []
    for f in celestial_objects.OBJECT_DEFINITIONS:
        try:
            v = rule.verdict(f, solutions)
        except path_or_orbit.NoSolution as exc:
            undecided.append((f.get("name"), str(exc)))
            continue
        (yes if v else none if v is None else no).append(f.get("name"))
    probs = []
    bad = [n for n, _w in undecided if n not in KNOWN_UNDECIDED]
    if bad:
        probs.append("undecided: %s" % ", ".join(bad))
    if set(yes) != EXPECTED_RETROGRADE:
        probs.append("retrograde not as Part 1 found: extra %s, missing %s"
                     % (sorted(set(yes) - EXPECTED_RETROGRADE),
                        sorted(EXPECTED_RETROGRADE - set(yes))))
    wrong = sorted(EXPECTED_NOT - set(no))
    if wrong:
        probs.append("not called 'not retrograde': %s" % ", ".join(wrong))
    if show:
        print("        retrograde (%d): %s" % (len(yes), ", ".join(yes)))
        print("        not retrograde: %d; no word: %d; undecided: %s"
              % (len(no), len(none), "; ".join(
                  "%s (%s)" % (n, KNOWN_UNDECIDED.get(n, "NOT KNOWN"))
                  for n, _w in undecided) or "none"))
    return not probs, "; ".join(probs) or (
        "%d entries examined" % len(celestial_objects.OBJECT_DEFINITIONS))


def check_line(rule):
    saved = (dict(once_around.REFERENCE_PLANES),
             dict(once_around.TABLE_TILT_DEG))
    probs = []
    try:
        once_around.REFERENCE_PLANES["698"] = ((40.6, 83.5), "planted")
        for tilt, want in (("90.1", True), ("89.9", False), ("90.0", False)):
            once_around.TABLE_TILT_DEG["698"] = tilt
            got = rule.moon_verdict("698")
            if got is not want:
                probs.append("%s gave %r" % (tilt, got))
    finally:
        once_around.REFERENCE_PLANES.clear()
        once_around.REFERENCE_PLANES.update(saved[0])
        once_around.TABLE_TILT_DEG.clear()
        once_around.TABLE_TILT_DEG.update(saved[1])
    return not probs, "; ".join(probs) or "90.1 yes, 89.9 and 90.0 no"


def check_no_plane(rule):
    saved = dict(once_around.REFERENCE_PLANES)
    names = list(NO_PLANE) + [satellites_by_id()[i]["name"] for i in TAKEN_OUT]
    probs = []
    try:
        for ident in TAKEN_OUT:
            once_around.REFERENCE_PLANES.pop(ident, None)
        for name in names:
            f = retrograde.entry_named(name)
            if f is None:
                probs.append("%s not in the list" % name)
                continue
            if (rule.moon_verdict(f.get("id")) is not None
                    or quiet(rule.sentence_or_none, f)
                    or quiet(rule.orbit_hover_lines, name)):
                probs.append("%s has a word" % name)
    finally:
        once_around.REFERENCE_PLANES.clear()
        once_around.REFERENCE_PLANES.update(saved)
    return not probs, "; ".join(probs) or (
        "%s: silent (its plane taken out while the check runs)"
        % ", ".join(names))


def check_agreement(planes, show=False):
    cache = retrograde.load_cache()
    sats = satellites_by_id()
    probs, rows = [], []
    for ident in moon_plane_ids(planes):
        pole = planes[ident][0]
        f = sats.get(ident)
        if f is None:
            probs.append("%s: no entry with this id" % ident)
            continue
        rec, want = moon_record(f, cache)
        centre = (rec.get("metadata") or {}).get("center_body")
        if centre != want:
            probs.append("%s: no cached elements around %s (%r)"
                         % (f["name"], want, centre))
            continue
        got = _angle(_axis(rec), _pole(pole))
        table = float(once_around.TABLE_TILT_DEG[ident])
        rows.append("%s %.2f/%s" % (f["name"], got,
                                    once_around.TABLE_TILT_DEG[ident]))
        if abs(got - table) > TOLERANCE_DEG:
            probs.append("%s: %.2f deg from its plane, JPL's table %s"
                         % (f["name"], got, once_around.TABLE_TILT_DEG[ident]))
    if show:
        print("        measured/JPL's table, deg: " + ", ".join(rows))
    return not probs, "; ".join(probs) or (
        "%d moons compared, within %g deg" % (len(rows), TOLERANCE_DEG))


def check_uranus_end(planes, show=False):
    cache = retrograde.load_cache()
    sats = satellites_by_id()
    p = constants_new.planet_poles["Uranus"]
    north = retrograde._radec(p["ra"], p["dec"])
    south = [-c for c in north]
    probs, rows = [], []
    for ident in URANUS_EQUATORIAL_IDS + URANUS_LAPLACE_IDS:
        name = (sats.get(ident) or {}).get("name", ident)
        stored = planes.get(ident)
        if stored is None:
            probs.append("%s: no plane stored" % name)
            continue
        sp = _pole(stored[0])
        gap = _angle(sp, south)
        limit = POLE_GAP_DEG if ident in URANUS_EQUATORIAL_IDS else 1.0
        if gap > limit:
            probs.append("%s: its plane's pole is %.3f deg from the end "
                         "opposite IAU north" % (name, gap))
        rec = cache.get(name) or {}
        if (rec.get("metadata") or {}).get("center_body") != "@799":
            probs.append("%s: no cached elements around Uranus" % name)
            continue
        table = float(once_around.TABLE_TILT_DEG[ident])
        from_north = _angle(_axis(rec), north)
        rows.append("%s %.3f/%.2f" % (name, gap, from_north))
        if abs(from_north - table) <= TOLERANCE_DEG:
            probs.append("%s agrees from IAU north: the end turned" % name)
    if show:
        print("        pole's gap from IAU south/orbit from IAU north, deg: "
              + ", ".join(rows))
    return not probs, "; ".join(probs) or (
        "%d moons: stored at the end opposite IAU north" % len(rows))


def check_spin(rule, sense=None):
    saved = dict(constants_new.planet_spin_sense)
    probs = []
    try:
        if sense:
            constants_new.planet_spin_sense.update(sense)
        for name in sorted(EXPECTED_RETROGRADE):
            f = retrograde.entry_named(name)
            if f.get("object_type") != "satellite":
                continue
            try:
                said = rule.sentence(f)
                angle = rule.spin_angle(f)
            except rule.Refused as exc:
                probs.append(str(exc))
                continue
            if ("%s spins" % rule.planet_of(f.get("id"))) not in said \
                    or angle <= 90.0:
                probs.append("%s: %r at %.1f deg" % (name, said, angle))
    finally:
        constants_new.planet_spin_sense.clear()
        constants_new.planet_spin_sense.update(saved)
    return not probs, "; ".join(probs) or (
        "Phoebe %.1f deg from Saturn's spin, Triton %.1f from Neptune's"
        % (rule.spin_angle(retrograde.entry_named("Phoebe")),
           rule.spin_angle(retrograde.entry_named("Triton"))))


def check_neptune_pole(planes, poles):
    p = poles["Neptune"]
    want = (p["ra"], p["dec"])
    probs = []
    for ident in NEPTUNE_EQUATORIAL_IDS:
        name = (satellites_by_id().get(ident) or {}).get("name", ident)
        stored = planes.get(ident)
        if stored is None or tuple(stored[0] or ()) != want:
            probs.append("%s: plane %r, planet_poles['Neptune'] %r"
                         % (name, stored and stored[0], want))
    return not probs, "; ".join(probs) or (
        "%d moons' plane equal to planet_poles['Neptune'], %r"
        % (len(NEPTUNE_EQUATORIAL_IDS), want))


def check_same_way(rule, sense=None):
    saved = dict(constants_new.planet_spin_sense)
    probs, n = [], 0
    try:
        if sense:
            constants_new.planet_spin_sense.update(sense)
        for ident in moon_plane_ids():
            f = satellites_by_id()[ident]
            if rule.moon_verdict(ident):
                continue
            planet = rule.planet_of(ident)
            system = rule.SYSTEM_CIRCLING.get(ident[0])
            words = ("the same way %s" % system["words"] if system
                     else "the same way %s spins" % planet)
            said = words in quiet(rule.orbit_hover_lines,
                                  f["name"]).replace("<br>", " ")
            try:
                true = rule.spin_angle(f) <= 90.0
            except rule.Refused:
                true = False
            if system and ident in system["pair"]:
                # One of the pair that IS the circling (Charon): no words.
                n += 1
                if said:
                    probs.append("%s, one of the pair, says %r"
                                 % (f["name"], words))
                continue
            n += 1
            if said and not true:
                probs.append("%s says it goes around %s the same way, and "
                             "it does not" % (f["name"], planet))
            elif true and not said:
                probs.append("%s leaves out the same way %s spins"
                             % (f["name"], planet))
    finally:
        constants_new.planet_spin_sense.clear()
        constants_new.planet_spin_sense.update(saved)
    return not probs, "; ".join(probs) or (
        "%d moons not retrograde, each says the same way only where true" % n)


def check_plane_words(rule, table_only=None):
    """Check 12: a hover says the orbit turns around its plane only where
    that was read. Each id in once_around.TABLE_PLANE_ONLY, as stored, must
    say "its tilt from <its plane>" and never "slowly turns around"; every
    other stored moon must say "slowly turns around". table_only, when
    given, replaces the table while the hovers are made (a planted fault)."""
    real = dict(once_around.TABLE_PLANE_ONLY)
    probs, n = [], 0
    try:
        if table_only is not None:
            once_around.TABLE_PLANE_ONLY.clear()
            once_around.TABLE_PLANE_ONLY.update(table_only)
        for ident in sorted(real):
            if ident not in once_around.REFERENCE_PLANES:
                probs.append("%s is in TABLE_PLANE_ONLY with no stored plane"
                             % ident)
        by_id = satellites_by_id()
        for ident in moon_plane_ids():
            f = by_id[ident]
            lines = quiet(rule.orbit_hover_lines, f["name"])
            turns = "slowly turns around" in lines
            n += 1
            if ident in real:
                if turns or ("its tilt from %s" % real[ident]) not in lines:
                    probs.append("%s says its orbit turns around a plane not "
                                 "read as that plane" % f["name"])
            elif not turns:
                probs.append("%s leaves out the plane its orbit turns around"
                             % f["name"])
    finally:
        once_around.TABLE_PLANE_ONLY.clear()
        once_around.TABLE_PLANE_ONLY.update(real)
    return not probs, "; ".join(probs) or (
        "%d moons; the plane named only as JPL's table's for %s"
        % (n, ", ".join(satellites_by_id()[i]["name"] for i in sorted(real))))


def check_export(solutions):
    with open(os.path.join(ROOT, export_objects.SOURCE), "rb") as handle:
        text = handle.read().decode("utf-8").replace("\r\n", "\n")
    try:
        objects, _numbers = quiet(export_objects.build_objects, text,
                                  solutions=solutions)
    except export_objects.ExportError as exc:
        return False, "the export stopped: %s" % exc
    probs = []
    said = set(v["name"] for v in objects.values()
               if (v.get("description") or "").endswith(
                   (retrograde.SUN_SENTENCE, " spins.")))
    exported = set(v["name"] for v in objects.values())
    want = EXPECTED_RETROGRADE & exported
    if said != want:
        probs.append("sentence on %s, rule says %s" % (sorted(said),
                                                       sorted(want)))
    by_name = dict((v["name"], v.get("description") or "")
                   for v in objects.values())
    if not by_name.get("Halley", "").endswith(retrograde.SUN_SENTENCE):
        probs.append("Halley's description: %r" % by_name.get("Halley"))
    if not by_name.get("Phoebe", "").endswith(
            retrograde.MOON_SENTENCE.format(planet="Saturn")):
        probs.append("Phoebe's description: %r" % by_name.get("Phoebe"))
    if "etrograde" in by_name.get("Titan", ""):
        probs.append("Titan's description says it")
    return not probs, "; ".join(probs) or (
        "%d exported, %d with the sentence: %s"
        % (len(objects), len(said), ", ".join(sorted(said))))


def check_pluto_system(rule, pole=None):
    """Check 13. pole, when given, replaces the pole of Charon's orbit
    (once_around.REFERENCE_PLANES['901']) while the check runs (a planted
    fault)."""
    saved = dict(once_around.REFERENCE_PLANES)
    want = tuple(saved["901"][0])
    probs, rows = [], []
    try:
        if pole is not None:
            once_around.REFERENCE_PLANES["901"] = (pole, saved["901"][1])
        for ident in ("999", "901", "902", "903", "904", "905"):
            if tuple(saved.get(ident, ((None,),))[0]) != want:
                probs.append("%s: its stored plane is not Charon's orbit "
                             "pole %r" % (ident, want))
        for name in PLUTO_SMALL_MOONS + ("Charon",):
            f = retrograde.entry_named(name)
            lines = quiet(rule.orbit_hover_lines, name).replace("<br>", " ")
            said = PLUTO_SYSTEM_WORDS in lines
            if name == "Charon":
                if said:
                    probs.append("Charon, one of the pair, says the "
                                 "system's words")
                continue
            try:
                angle = rule.spin_angle(f)
            except rule.Refused as exc:
                probs.append("%s: %s" % (name, exc))
                continue
            rows.append("%s %.2f" % (name, angle))
            if not said or angle > 90.0:
                probs.append("%s: %s the system's words at %.2f deg"
                             % (name, "says" if said else "lacks", angle))
    finally:
        once_around.REFERENCE_PLANES.clear()
        once_around.REFERENCE_PLANES.update(saved)
    return not probs, "; ".join(probs) or (
        "six planes at Charon's orbit pole %r; from it, deg: %s; Charon "
        "says nothing of it" % (want, ", ".join(rows)))


def check_hover_widths():
    probs, n = [], 0
    for ident in moon_plane_ids():
        name = satellites_by_id()[ident]["name"]
        for line in quiet(retrograde.orbit_hover_lines, name).split("<br>"):
            n += 1
            if len(line) > 98:
                probs.append("%s: %d characters" % (name, len(line)))
    return not probs, "; ".join(probs) or "%d lines, none over 98" % n


def _docstring_spots(tree):
    spots = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef,
                             ast.AsyncFunctionDef, ast.ClassDef)):
            body = getattr(node, "body", [])
            if (body and isinstance(body[0], ast.Expr)
                    and isinstance(body[0].value, ast.Constant)
                    and isinstance(body[0].value.value, str)):
                spots.add((body[0].value.lineno, body[0].value.col_offset))
    return spots


STRING_TYPES = set(t for t in (tokenize.STRING,
                               getattr(tokenize, "FSTRING_MIDDLE", None),
                               getattr(tokenize, "TSTRING_MIDDLE", None))
                   if t is not None)


def search_files(files):
    """files: [(relative path, text)]. Returns (hits, allowed, unread):
    each hit (path, line, first words)."""
    hits, allowed, unread = [], [], []
    for rel, text in files:
        try:
            spots = _docstring_spots(ast.parse(text))
            toks = list(tokenize.generate_tokens(io.StringIO(text).readline))
        except (SyntaxError, tokenize.TokenError) as exc:
            unread.append("%s (%s)" % (rel, exc.__class__.__name__))
            continue
        base = os.path.basename(rel)
        for tok in toks:
            if tok.type not in STRING_TYPES or tok.start in spots:
                continue
            if not SEARCH.search(tok.string):
                continue
            words = " ".join(tok.string.split())[:60]
            hit = (rel, tok.start[0], words)
            why = None
            for name, mark, reason in EXCEPTIONS:
                marks = (mark,) if isinstance(mark, str) else mark
                if base == name and (mark is None
                                     or any(m in tok.string for m in marks)):
                    why = reason
                    break
            if base == HOME:
                why = "the rule's own module"
            (allowed if why else hits).append(hit + ((why,) if why else ()))
    return hits, allowed, unread


def orrery_files():
    out = []
    for folder, dirs, names in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS
                         and not d.startswith("."))
        for name in sorted(names):
            if not name.endswith(".py") or name.startswith("test_"):
                continue
            path = os.path.join(folder, name)
            with open(path, "rb") as handle:
                text = handle.read().decode("utf-8", "replace")
            out.append((os.path.relpath(path, ROOT).replace(os.sep, "/"),
                        text))
    return out


def check_search(files, show=False):
    hits, allowed, unread = search_files(files)
    if show:
        print("        searched: %d Python files, every string literal but "
              "docstrings; skipped: test_*.py and the folders %s"
              % (len(files), ", ".join(sorted(SKIP_DIRS))))
        per = {}
        for rel, line, words, why in allowed:
            per.setdefault((rel, why), []).append(line)
        for (rel, why), lines in sorted(per.items()):
            print("        allowed: %s lines %s -- %s"
                  % (rel, ", ".join(map(str, lines)), why))
    probs = ["%s line %d: %s" % h for h in hits]
    probs += ["could not read %s" % u for u in unread]
    return not probs, "; ".join(probs) or (
        "%d files, found only the rule's module and %d named exceptions"
        % (len(files), len(allowed)))


# ------------------------------------------------------------ main

def main():
    print("=" * 70)
    print("  RETROGRADE TEST (L-574)")
    print("=" * 70)
    solutions = path_or_orbit.load_solutions()

    ok, why = check_bodies(retrograde, solutions, show=True)
    check(ok, "1. every entry decided, the retrograde ones by name (%s)"
          % why)
    planted = check_bodies(retrograde, without_i(solutions, "Halley"))
    check(not planted[0] and "Halley" in planted[1],
          "1. planted fault caught: Halley's i removed, named")

    ok, why = check_line(retrograde)
    check(ok, "2. over 90 degrees, by a planted moon (%s)" % why)
    check(not check_line(plant("    return float(tilt) > LIMIT_DEG\n",
                               "    return float(tilt) >= LIMIT_DEG\n"))[0],
          "2. planted fault caught: 'at or over 90' for 'over 90'")

    ok, why = check_no_plane(retrograde)
    check(ok, "3. no plane stored, no word (%s)" % why)
    check(not check_no_plane(plant(
        "        return None\n    return once_around.TABLE_TILT_DEG",
        "        return \"0.0\"\n    return once_around.TABLE_TILT_DEG"))[0],
        "3. planted fault caught: a quiet tilt of 0.0 where no plane is "
        "stored")

    ok, why = check_agreement(once_around.REFERENCE_PLANES, show=True)
    check(ok, "4. each stored moon agrees with JPL's table (%s)" % why)
    turned = dict(once_around.REFERENCE_PLANES)
    (ra, dec), words = turned["606"]
    turned["606"] = (((ra + 180.0) % 360.0, -dec), words)
    planted = check_agreement(turned)
    check(not planted[0] and "Titan" in planted[1],
          "4. planted fault caught: Titan's plane's pole turned over, named")

    ok, why = check_uranus_end(once_around.REFERENCE_PLANES, show=True)
    check(ok, "5. Uranus's pole end, the stored planes and the cached "
              "orbits (%s)" % why)
    turned = dict(once_around.REFERENCE_PLANES)
    for ident in URANUS_EQUATORIAL_IDS:
        (ra, dec), words = turned[ident]
        turned[ident] = (((ra + 180.0) % 360.0, -dec), words)
    planted = check_uranus_end(turned)
    check(not planted[0] and all(n in planted[1] for n in
                                 ("Ariel", "Umbriel", "Titania", "Oberon",
                                  "Miranda")),
          "5. planted fault caught: the five's plane turned over, each "
          "named")

    ok, why = check_spin(retrograde)
    check(ok, "6. the spin sentence only where true (%s)" % why)
    planted = check_spin(retrograde, {"Saturn": -1})
    check(not planted[0] and "Phoebe" in planted[1],
          "6. planted fault caught: Saturn's spin turned, Phoebe refused "
          "by name")

    ok, why = check_export(solutions)
    check(ok, "7. the export carries the rule's sentence (%s)" % why)
    planted = check_export(without_i(solutions, "Halley"))
    check(not planted[0] and "Halley" in planted[1],
          "7. planted fault caught: Halley's i removed, the export stops "
          "naming Halley")

    ok, why = check_hover_widths()
    check(ok, "8. the hover lines' widths (%s)" % why)

    files = orrery_files()
    ok, why = check_search(files, show=True)
    check(ok, "9. the closing search (%s)" % why)
    planted = check_search(files + [("planted.py",
                                     'X = "Its orbit is retrograde."\n')])
    check(not planted[0] and "planted.py" in planted[1],
          "9. planted fault caught: a typed 'Its orbit is retrograde.' "
          "found")

    ok, why = check_neptune_pole(once_around.REFERENCE_PLANES,
                                 constants_new.planet_poles)
    check(ok, "10. Neptune's pole, one figure (%s)" % why)
    old = dict(constants_new.planet_poles)
    old["Neptune"] = {"ra": 299.36, "dec": 43.46}
    planted = check_neptune_pole(once_around.REFERENCE_PLANES, old)
    check(not planted[0] and all(n in planted[1] for n in
                                 ("Triton", "Despina", "Galatea", "Larissa",
                                  "Proteus")),
          "10. planted fault caught: the row back at 299.36, 43.46, each "
          "named")

    ok, why = check_same_way(retrograde)
    check(ok, "11. 'the same way <planet> spins' only where true (%s)" % why)
    planted = check_same_way(plant(
        "            angle = spin_angle(f, cache)\n            if angle > LIMIT_DEG:",
        "            angle = 0.0\n            if angle > LIMIT_DEG:"),
        {"Neptune": -1})
    check(not planted[0] and "Despina" in planted[1],
          "11. planted fault caught: Neptune's spin turned, the check taken "
          "out, Despina named")

    ok, why = check_plane_words(retrograde)
    check(ok, "12. the plane its orbit turns around, only where read (%s)"
          % why)
    planted = check_plane_words(retrograde, {})
    check(not planted[0] and "Nereid" in planted[1],
          "12. planted fault caught: TABLE_PLANE_ONLY emptied, Nereid named")

    ok, why = check_pluto_system(retrograde)
    check(ok, "13. the Pluto system's words, by the circling's pole (%s)"
          % why)
    ra, dec = once_around.REFERENCE_PLANES["901"][0]
    planted = check_pluto_system(retrograde, ((ra + 180.0) % 360.0, -dec))
    check(not planted[0] and all(n in planted[1] for n in PLUTO_SMALL_MOONS),
          "13. planted fault caught: the pole turned over, Styx, Nix, "
          "Kerberos and Hydra named")
    print("        passed by, not a moon: %s"
          % ", ".join("%s (%s)" % (v, k) for k, v in
                      sorted(PLANE_NOT_A_MOON.items())))

    failed = [label for ok, label in results if not ok]
    print()
    if failed:
        print("RETROGRADE TEST: %d of %d checks FAILED: %s"
              % (len(failed), len(results), "; ".join(failed)))
        return 1
    print("RETROGRADE TEST: %d of %d checks passed, every planted fault "
          "caught" % (len(results), len(results)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
