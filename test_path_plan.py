"""
test_path_plan.py -- the path plan, offline, against a made-up solar
system answered in JPL's own vector format (L-443, slice 2).

WHAT IT CHECKS

    A small list with two spacecraft and one served asteroid, and a fake
    Horizons that answers vector questions from simple motions: each
    planet on a circle, the Moon on a circle around Earth, the asteroid
    on a circle at 2.5 AU. Spacecraft A passes Earth at 30,000 km and
    10 km/s on 2025-03-01 12:17 TDB; spacecraft B passes the asteroid at
    500 km and 5 km/s on 2026-02-10 06:43, both off the hour so the
    minute pass is needed. Both relative paths are
    straight lines, so the nearest moment, distance and speed are known
    exactly.

      1. Each flyby is found, at its minute, distance and speed, with the
         window and step the orrery's encounter rule gives.
         Earth's is asked centred on Earth, the asteroid's around the Sun
         and differenced.
      2. A second run the same day asks JPL nothing.
      3. Thirty-one days later the plans are made again: the flybys, now
         more than 30 days old, are carried, not asked again, and none is
         doubled.
      4. A change to what a plan was made from (the day the list asks
         the path from) makes it again at once, in full; the span's end
         stays JPL's. (Until L-476 the change was to the list's end_date,
         which is no longer among a plan's inputs.)
      5. JPL unreachable: UNREACHABLE by name, the previous plans kept,
         the file unchanged.
      6. A body JPL gives no positions for is named as not searched, and
         the run goes on.
      9. Each span is JPL's own, read from its refusals: Craft A's list
         end runs past the made-up JPL's data and is clipped, Craft B's
         list start comes before it and moves on.
      8. An unkeyed spacecraft is not planned (until 2026-10-25 a
         --preview flag planned some by name; it went when slice 2's
         twelve were keyed).
      7. Two planted faults must fail check 1: the backbone's step set to
         nothing (so no flyby can need finer steps), and the fine passes
         skipped (so the nearest minute is not found).
     10. As it goes: the first line comes before JPL is asked anything and
         names the paths due; then a line for each path's span, each
         body's positions and each flyby found.
     11. Each plan is saved as it is made: when Craft B is first looked
         at closely, Craft A's plan is already on disk. Planted fault:
         the plans written only at the end.
     12. The time limit: when it has passed, the next path is not started
         but named as left for the next run, and a run with no limit then
         plans it and asks nothing about the path already planned.
         Planted fault: the limit never passing.
     13. The orbiter rule, on two made-up orbiters around Mars: Craft D
         loops five times and leaves, and has exactly an arrival at its
         first nearest approach and a departure at its last, each to the
         minute; Craft E is still looping when its data ends, and has
         one arrival, marked as staying, and no departure. Planted
         fault: every nearest approach inside the Hill sphere kept, as
         rule 1 did.
     14. Every event names its kind (a flyby says "flyby"), and a plan
         made by the older rule is made again.
     15. Two made-up comets on open paths, each a straight line past the
         Sun: each has one event, its perihelion, found in JPL's
         positions to the minute (Comet One's data sheet writes TP 1.3
         days early, as a calendar day; Comet Two's as a Julian date),
         with the encounter rule's window and step; Comet One's span runs
         a year before its perihelion to a year after today, Comet Two's
         is clipped at both ends to JPL's data. A comet whose database e
         is below 1 is not planned, whatever its typed object_type (L-510),
         and no spacecraft searches a comet.
     16. The same day asks nothing; 31 days later each comet is planned
         again, Comet One's end moved 31 days, Comet Two's still JPL's.
     17. Two planted faults must fail check 15: the perihelion taken from
         the data sheet's TP, and JPL's limits ignored.
     18. An ended mission (L-507): Craft A given a mission_end before
         JPL's data ends is asked to that day and no further, its flyby
         still found; Craft B, with none, keeps its fingerprint, so no
         plan of a mission still flying is made again. Planted fault:
         the field not read.
     19. No path this module plans carries a typed end_date in the real
         celestial_objects.py (L-476): its span is its plan's. The
         paths examined are counted, and named when one carries it.
         Planted fault: an end_date put back on Voyager 1.
     20. Passes of the Sun inside a capture (L-507, more voyages): a
         made-up orbiter looping a body every ten days; the capture and
         the body's own two nearest days to the Sun are found, and only
         the Sun pass riding the body's perihelion is kept inside it.
         Two planted faults: the filter off, and the body's own
         perihelion dropped too.
     21. A cutoff (L-507, more voyages): a path is asked to the earlier
         of its mission_end and its path_cutoff (made-up dates; Akatsuki's
         real cutoff is 2024-04-26), and the cutoff is among the plan's
         inputs only where set. L-554: a craft still flying with a cutoff
         alone (BepiColombo's, 2026-11-17) stops at it, and the cutoff
         makes its plan again. Planted fault: the cutoff ignored.
     22. The loiter (L-533, ESCAPADE's path): two made-up craft ride a
         loop on Earth's far side for months. Craft F, as ESCAPADE did,
         makes a powered flyby and leaves about 12 days later: its plan
         is one loiter at SEMB-L2, ending at the flyby, and the flyby,
         its loop's pass of Earth
         and its passes of the Sun inside the loiter (the flyby's among
         them) not events. Craft G leaves gently, 70 days after its
         loop's pass of Earth: its plan is the loiter alone (Tony's
         tightening of 2026-11-18). Each loiter begins at launch, the
         day of JPL's first position. Three planted faults: no loiter
         found, any pass inside a loiter taken for its flyby, and the
         launch not read.
     23. JPL's zeros (L-582): planned on 2026-01-15, while Craft B is
         still flying; a month later JPL answers Craft B's path around
         the Sun with 0, 0, 0 from Feb 1 to Feb 20, 2026, over its flyby
         (as JPL's Parker file of Dec 8, 2026 did). Craft B's plan is kept as it was,
         byte for byte in the saved file; the run names it, "JPL ZEROS
         (craft_b)", which the night's title carries as the runner reads
         it (night_title_flags), and Craft A's plan is still made. Planted fault:
         the zeros not looked for, and the plan made from them.
     24. The zeros watch (L-582, Tony's "weekly from 30 days back to span
         end"): three days after Craft B is planned, its plan not due,
         the run asks it once, around the Sun, every 7 days from 30 days
         back to its span's end. With JPL's zeros over Feb 1 to 20, 2026
         the run names it, JPL ZEROS (craft_b), in the night's title, and
         its plan is unchanged; with none, it is not named. A path whose
         span has ended is not asked, nor a plan made that day (check 16
         holds it). Planted fault: the watch off.

RUN COMMAND

    Open this file in VS Code and click Run. It takes no arguments, and
    reaches no network.

        python test_path_plan.py

    The last line is "PATH PLAN SUITE: N of N checks passed" or names
    each failure.

Role: devtool
Domain: dev_tools

Module created: October 24, 2026 with Anthropic's Claude Opus 5.5
(L-443, slice 2).
Module updated: October 24, 2026, late night, with Anthropic's Claude
Opus 5.5 (L-443: checks 10 to 12, the lines as it goes, each plan saved
as it is made, the time limit, two of them with a planted fault).
Module updated: October 25, 2026 with Anthropic's Claude Opus 5.5
(L-443, build B: checks 13 and 14, the orbiter rule with a planted
fault, and each event's kind; check 8 now holds that an unkeyed entry is
not planned, the --preview flag it checked having gone).
Module updated: October 26, 2026 with Anthropic's Claude Opus 5.5
(L-443, build B part 2: checks 15 to 17, comets on open paths, with two
planted faults).
Module updated: November 2, 2026 with Anthropic's Claude Opus 5.5
(L-507: check 18, an ended mission's mission_end, with a planted fault).
Module updated: November 4, 2026 with Anthropic's Claude Opus 5.5
(L-510: a comet is planned by its database e, not by a typed open_path.
Each made-up root carries data/small_body_solutions.json; Comet Two,
typed 'orbital', is planned because its e is 1.2, and Comet Closed, at
0.9, is not.)
Module updated: November 5, 2026 with Anthropic's Claude Opus 5.5
(L-507, more voyages: check 20, passes of the Sun inside a capture, with
two planted faults; check 21, a path's cutoff, with one.)
Module updated: November 18, 2026 with Anthropic's Claude Opus 5.5
(L-533, ESCAPADE's path: check 22, the loiter, with two planted faults;
the made-up JPL answers for SEMB-L1 and SEMB-L2, and Earth can be made
slightly eccentric for that check.)
Module updated: November 25, 2026 with Anthropic's Claude Opus 5.5
(L-554: check 21 also stops a craft still flying at a cutoff alone,
BepiColombo's day, and its plan is made again for it.)
Module updated: December 10, 2026, late night, with Anthropic's Claude
Opus 5.5 (L-582: check 24, the zeros watch, with a planted fault.)
Module updated: December 10, 2026 with Anthropic's Claude Opus 5.5
(L-582: check 23, a plan kept when JPL's answer holds zeros, with a
planted fault; ZeroJPL answers a path around the Sun with 0, 0, 0 on the
days asked.)
"""

import datetime
import json
import math
import os
import re
import shutil
import sys
import tempfile
import urllib.parse

import horizons_check as hc
import path_plan as pp

AU = pp.AU_KM
DAY = 86400.0

LIST = '''from datetime import datetime
OBJECT_DEFINITIONS = [
    {'name': 'Craft A', 'key': 'craft_a', 'id': '-901', 'id_type': 'id',
     'object_type': 'trajectory', 'start_date': datetime(2025, 1, 1),
     'end_date': datetime(2025, 6, 1)},
    {'name': 'Craft B', 'key': 'craft_b', 'id': '-902', 'id_type': 'id',
     'object_type': 'trajectory', 'start_date': datetime(2025, 11, 1),
     'end_date': datetime(2026, 5, 1)},
    {'name': 'Testroid', 'key': 'testroid', 'id': 'X1', 'id_type': 'smallbody',
     'object_type': 'orbital'},
    {'name': 'Gone', 'key': 'gone_rock', 'id': 'X2', 'id_type': 'smallbody',
     'object_type': 'orbital'},
    {'name': 'Craft C', 'id': '-903', 'id_type': 'id',
     'object_type': 'trajectory', 'start_date': datetime(2025, 1, 1),
     'end_date': datetime(2025, 6, 1)},
]
'''

FLYBY_A = {"jd": hc.calendar_jd("2025-03-01 12:17"), "b_km": 30000.0,
           "v": 10.0, "around": "399"}
FLYBY_B = {"jd": hc.calendar_jd("2026-02-10 06:43"), "b_km": 500.0,
           "v": 5.0, "around": "X1"}

# Where the made-up JPL has positions for each craft, in its own words.
# Craft A's ends before the list's end_date (2025-06-01), as Juno's did
# on 2026-10-24; Craft B's starts after the list's start_date.
LIMITS = {"-904": ("2025-01-01 00:00", "2025-09-01 00:00", "Craft D"),
          "-905": ("2025-01-01 00:00", "2025-06-01 00:00", "Craft E"),
          "-901": ("2025-01-01 00:00", "2025-05-20 12:00", "Craft A"),
          "-902": ("2025-11-05 10:00", "2026-05-01 06:00", "Craft B"),
          "-903": ("2025-01-01 00:00", "2025-06-01 00:00", "Craft C")}


def mon(text):
    y, m, d = text[:10].split("-")
    return "%s-%s-%s %s" % (y, pp.MONTHS[int(m) - 1], d, text[11:])

CIRCLES = {"199": 0.387, "299": 0.723, "399": 1.0, "499": 1.524,
           "599": 5.2, "699": 9.58, "799": 19.2, "899": 30.1, "999": 39.5,
           "X1": 2.5, "X2": 3.1}


# Data sheets in JPL's three GM spellings, as read 2026-10-24; the 1-sigma
# line comes first in one of them, which the reader must pass over.
SHEETS = dict((k, "API VERSION: 1.2\n" + v + "\n") for k, v in {
    "10": "GM, km^3/s^2          = 132712440041.93938  Mass, 10^24 kg = ~1988410",
    "199": "  GM, km^3/s^2             = 22031.86855",
    "299": "  GM, km^3/s^2             = 324858.592",
    "399": "  GM 1-sigma, km^3/s^2     =      0.0014\n"
           "  GM, km^3/s^2             = 398600.435436   Inner core rad  = 1215 km",
    "301": "  Radius (IAU), km      = 1737.4           GM, km^3/s^2          = 4902.800066",
    "499": "  GM (km^3/s^2)         = 42828.375214",
    "599": "  GM (km^3/s^2)         = 126686531.900     GM 1-sigma (km^3/s^2) =  +- 1.2732",
    "699": "  GM (km^3/s^2)         = 37931206.234",
    "799": "  GM (km^3/s^2)         = 5793951.256",
    "899": "  GM (km^3/s^2)         = 6835099.97",
    "999": " GM (planet) km^3/s^2  = 869.326         Density (R=1195 km)   = 1.86 g/cm^3",
    "X1": "  GM= 0.001",
}.items())


def circle(r_au, jd, phase=0.0, inc=0.0):
    period = 365.25 * r_au ** 1.5
    w = 2 * math.pi / period
    a = w * (jd - 2451545.0) + phase
    x, y = r_au * math.cos(a), r_au * math.sin(a)
    vx, vy = -r_au * w * math.sin(a), r_au * w * math.cos(a)
    return [x, y * math.cos(inc), y * math.sin(inc),
            vx, vy * math.cos(inc), vy * math.sin(inc)]


# Check 22 (L-533): Earth made slightly eccentric for that check only,
# farthest from the Sun at Craft F's flyby and nearest 500 days either
# side, outside the days asked, so Earth has no nearest day to the Sun of
# its own that a pass of the Sun could ride (riding_passes). On a circle
# its distance from the Sun varies only by rounding, which makes nearest
# days of its own at random.
ECCENTRIC = {"on": False, "e": 0.0167, "period": 1000.0,
             "aph": hc.calendar_jd("2025-07-10 07:29")}


def earth_state(jd):
    e = circle(CIRCLES["399"], jd, phase=0.9, inc=0.02)
    if ECCENTRIC["on"]:
        f = 1.0 + ECCENTRIC["e"] * math.cos(
            2 * math.pi * (jd - ECCENTRIC["aph"]) / ECCENTRIC["period"])
        e = [c * f for c in e[:3]] + e[3:]
    return e


def unit(v):
    n = math.sqrt(sum(c * c for c in v))
    return [c / n for c in v]


def body_state(ident, jd):
    if ident == "10":
        return [0.0] * 6
    if ident == "399":
        return earth_state(jd)
    if ident in ("31", "32"):
        # JPL's SEMB-L1 and SEMB-L2, here 0.01 AU sunward and anti-sunward
        # of Earth (about 1.5 million km, as they are).
        e = earth_state(jd)
        r = math.sqrt(sum(c * c for c in e[:3]))
        k = 1.0 + (-0.01 if ident == "31" else 0.01) / r
        return [c * k for c in e]
    if ident == "301":
        e = circle(1.0, jd)
        m = circle(0.00257, jd)        # a small circle, its own period
        mw = 2 * math.pi / 27.32
        a = mw * (jd - 2451545.0)
        m = [0.00257 * math.cos(a), 0.00257 * math.sin(a), 0.0,
             -0.00257 * mw * math.sin(a), 0.00257 * mw * math.cos(a), 0.0]
        return [e[i] + m[i] for i in range(6)]
    return circle(CIRCLES[ident], jd, phase=0.3 * len(ident), inc=0.02)


# Two orbiters around Mars (check 13). Each comes in along a straight
# line, loops N times between PERI and PERI + LOOP km every PERIOD days,
# nearest at T0 + k x PERIOD (off the hour, so the minute pass is
# needed), then leaves along a straight line -- or, for Craft E, is
# still looping when its data ends. Mars's Hill sphere at 1.524 AU is
# about 1.08 million km, so every loop lies inside it. By rule 1 each
# loop's nearest approach was an event: D had 5, E 7.
ORBITERS = {
    "-904": {"t0": hc.calendar_jd("2025-03-10 05:23"), "period": 9.7,
             "loops": 5, "peri": 20000.0, "loop": 600000.0, "vt": 3.0,
             "out": 1.0e6},
    "-905": {"t0": hc.calendar_jd("2025-03-10 05:23"), "period": 9.7,
             "loops": 99, "peri": 20000.0, "loop": 600000.0, "vt": 3.0,
             "out": 1.0e6},
}

LIST_ORBIT = '''from datetime import datetime
OBJECT_DEFINITIONS = [
    {'name': 'Craft D', 'key': 'craft_d', 'id': '-904', 'id_type': 'id',
     'object_type': 'trajectory', 'start_date': datetime(2025, 1, 1),
     'end_date': datetime(2025, 9, 1)},
    {'name': 'Craft E', 'key': 'craft_e', 'id': '-905', 'id_type': 'id',
     'object_type': 'trajectory', 'start_date': datetime(2025, 1, 1),
     'end_date': datetime(2025, 6, 1)},
]
'''


def orbiter_rel(o, jd):
    """[r, dr/dt in km/day] of an orbiter around Mars."""
    t_in = o["t0"] - o["period"] / 2.0
    t_out = o["t0"] + (o["loops"] - 1) * o["period"] + o["period"] / 2.0
    top = o["peri"] + o["loop"]
    if jd < t_in:
        return top + o["out"] * (t_in - jd), -o["out"]
    if jd > t_out:
        return top + o["out"] * (jd - t_out), o["out"]
    ph = 2 * math.pi * (jd - o["t0"]) / o["period"]
    return (o["peri"] + o["loop"] * (1 - math.cos(ph)) / 2.0,
            o["loop"] * math.pi / o["period"] * math.sin(ph))


# Two made-up loiterers near Earth (check 22, L-533), each from
# 2025-01-01. While loitering each rides on Earth's far side from the Sun,
# so nearer L2 than L1 every day, between 0.9 and 2.6 million km from
# Earth, drifting along Earth's path at 1.2 km/s; Earth's Hill sphere
# here is about 1.5 million km, so a loiter stays within twice it.
#   Craft F, as ESCAPADE did: its loop comes nearest Earth on day 60,
#   900,000 km out, inside the Hill sphere (ESCAPADE's 2026-06-29), then
#   makes a powered flyby on 2025-07-10 07:29, 8,000 km at 3 km/s, along
#   a straight line, and leaves twice the Hill sphere about 12 days later
#   (ESCAPADE's 11). From the Sun the flyby is a pass of the Sun.
#   Craft G leaves gently: its loop comes nearest on day 110, then it
#   drifts out at 15,000 km a day more, leaving twice the Hill sphere
#   about 70 days after. That nearest approach is a loop, not a flyby.
LOITER_T0 = hc.calendar_jd("2025-01-01 00:00")
LOITER_TF = hc.calendar_jd("2025-07-10 07:29")
LOITERERS = {"-906": {"pass": 60.0, "drift": 0.0, "flyby": LOITER_TF},
             "-907": {"pass": 110.0, "drift": 15000.0, "flyby": None}}
LOITER_B_KM, LOITER_V, LOITER_VT = 8000.0, 3.0, 1.2
LIMITS["-906"] = ("2025-01-01 00:00", "2025-09-01 00:00", "Craft F")
LIMITS["-907"] = ("2025-01-01 00:00", "2025-09-01 00:00", "Craft G")

LIST_LOITER = """from datetime import datetime
OBJECT_DEFINITIONS = [
    {'name': 'Craft F', 'key': 'craft_f', 'id': '-906', 'id_type': 'id',
     'object_type': 'trajectory', 'start_date': datetime(2025, 1, 1)},
    {'name': 'Craft G', 'key': 'craft_g', 'id': '-907', 'id_type': 'id',
     'object_type': 'trajectory', 'start_date': datetime(2025, 1, 1)},
]
"""


def loiter_state(ident, jd):
    o = LOITERERS[ident]
    e = earth_state(jd)
    if o["flyby"] is not None and jd >= o["flyby"] - 10.0:
        ef = earth_state(o["flyby"])
        u, w = unit(ef[:3]), unit(ef[3:])
        s, vd = jd - o["flyby"], LOITER_V * DAY
        rel = ([(LOITER_B_KM * u[i] + vd * s * w[i]) / AU for i in range(3)]
               + [vd * w[i] / AU for i in range(3)])
    else:
        t = jd - LOITER_T0
        th = 2 * math.pi * (t - o["pass"]) / 240.0
        d = 1.75e6 - 0.85e6 * math.cos(th)
        dd = 0.85e6 * (2 * math.pi / 240.0) * math.sin(th)
        if t > o["pass"]:
            d, dd = d + o["drift"] * (t - o["pass"]), dd + o["drift"]
        u, w = unit(e[:3]), unit(e[3:])
        vt = LOITER_VT * DAY
        rel = ([d * u[i] / AU for i in range(3)]
               + [(dd * u[i] + vt * w[i]) / AU for i in range(3)])
    return [e[i] + rel[i] for i in range(6)]


def craft_state(ident, jd):
    if ident in LOITERERS:
        return loiter_state(ident, jd)
    if ident in ORBITERS:
        o = ORBITERS[ident]
        base = body_state("499", jd)
        r, dr = orbiter_rel(o, jd)
        rel = [r / AU, 0.0, 0.0, dr / AU, o["vt"] * DAY / AU, 0.0]
        return [base[i] + rel[i] for i in range(6)]
    fly = FLYBY_A if ident == "-901" else FLYBY_B
    base = body_state(fly["around"], jd)
    v_au_d = fly["v"] * DAY / AU
    b_au = fly["b_km"] / AU
    t = jd - fly["jd"]
    # straight relative line: offset along z, motion along x
    rel = [v_au_d * t, 0.0, b_au, v_au_d, 0.0, 0.0]
    return [base[i] + rel[i] for i in range(6)]


# Two made-up comets on open paths (checks 15 to 17). Each moves along a
# straight line past the Sun, so its perihelion -- the nearest moment, its
# distance and speed -- is known exactly. Comet One's perihelion falls off
# the hour; its data sheet writes TP as a calendar day 1.3 days early (an
# osculating TP is not the nearest moment), so the plan must find the
# perihelion in the positions, not take the TP. Comet Two's sheet writes TP
# as a Julian date, and JPL's data for it begins after a year before its
# perihelion and ends before a year after today, so both ends are clipped.
COMETS = {
    "C/2025 Z9": {"t0": hc.calendar_jd("2026-01-15 03:41"), "q": 0.4,
                  "v": 50.0, "tp": "TP= 2026-Jan-13.95"},
    "C/2024 Z8": {"t0": hc.calendar_jd("2024-06-02 17:09"), "q": 1.2,
                  "v": 30.0, "tp": "TP= 2460464.2"},
}
LIMITS["C/2024 Z8"] = ("2023-09-01 00:00", "2027-03-01 00:00", "Comet Two")

LIST_COMET = """from datetime import datetime
OBJECT_DEFINITIONS = [
    {'name': 'Craft A', 'key': 'craft_a', 'id': '-901', 'id_type': 'id',
     'object_type': 'trajectory', 'start_date': datetime(2025, 1, 1),
     'end_date': datetime(2025, 6, 1)},
    {'name': 'Comet One', 'key': 'comet_one', 'id': 'C/2025 Z9',
     'id_type': 'smallbody', 'object_type': 'trajectory'},
    {'name': 'Comet Two', 'key': 'comet_two', 'id': 'C/2024 Z8',
     'id_type': 'smallbody', 'object_type': 'orbital'},
    {'name': 'Comet Closed', 'key': 'comet_closed', 'id': 'C/2020 Z7',
     'id_type': 'smallbody', 'object_type': 'orbital'},
]
"""


def comet_state(ident, jd):
    c = COMETS[ident]
    v_au_d = c["v"] * DAY / AU
    t = jd - c["t0"]
    return [v_au_d * t, c["q"], 0.0, v_au_d, 0.0, 0.0]


def parse_step(step):
    m = re.match(r"^(\d+)([dhm])$", step)
    n, u = int(m.group(1)), m.group(2)
    return n * {"d": 1.0, "h": 1 / 24.0, "m": 1 / 1440.0}[u]


class FakeJPL(object):
    def __init__(self, refuse=(), down=False):
        self.calls = []
        self.refuse, self.down = set(refuse), down

    def __call__(self, url):
        self.calls.append(url)
        if self.down:
            raise hc.Unreachable("network unreachable (planted)")
        q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
        val = lambda k: urllib.parse.unquote(q[k][0]).strip("'")
        cmd = val("COMMAND").rstrip(";")
        if val("MAKE_EPHEM") == "NO":
            if cmd in COMETS:
                return ("API VERSION: 1.2\n   %s\n   GM= n.a.\n"
                        % COMETS[cmd]["tp"])
            return SHEETS.get(cmd, "API VERSION: 1.2\n  GM= n.a.\n")
        center = val("CENTER").split("@")[1]
        if cmd in self.refuse:
            return ("API VERSION: 1.2\nNo ephemeris for target \"%s\" in "
                    "the span asked.\n" % cmd)
        jd0 = hc.calendar_jd(val("START_TIME"))
        jd1 = hc.calendar_jd(val("STOP_TIME"))
        if cmd in LIMITS:
            lo, hi, label = LIMITS[cmd]
            what = "spacecraft" if cmd.startswith("-") else cmd
            scale = "UT" if cmd.startswith("-") else "TDB"
            if jd0 < hc.calendar_jd(lo):
                return ('API VERSION: 1.2\nNo ephemeris for target "%s '
                        '(%s)" prior to A.D. %s:00.0000 %s\n'
                        % (label, what, mon(lo), scale))
            if jd1 > hc.calendar_jd(hi):
                return ('API VERSION: 1.2\nNo ephemeris for target "%s '
                        '(%s)" after A.D. %s:00.0000 %s\n'
                        % (label, what, mon(hi), scale))
        step = parse_step(val("STEP_SIZE"))
        state = (craft_state if cmd.startswith("-") else
                 comet_state if cmd in COMETS else body_state)
        lines = ["API VERSION: 1.2", "$$SOE"]
        n = int(round((jd1 - jd0) / step))
        for i in range(n + 1):
            jd = jd0 + i * step
            s = state(cmd, jd)
            c = body_state(center, jd)
            r = [s[k] - c[k] for k in range(6)]
            lines.append("%.9f, A.D. x, %s," % (
                jd, ", ".join("%.16E" % v for v in r)))
        lines.append("$$EOE")
        return "\n".join(lines) + "\n"


class ZeroJPL(FakeJPL):
    """FakeJPL, except that one path's positions around the Sun are 0, 0,
    0 from day jd0 to day jd1, every number of the row, as JPL's Parker
    file of Dec 8, 2026 gave them (L-582)."""
    def __init__(self, cmd, jd0, jd1, **kw):
        FakeJPL.__init__(self, **kw)
        self.cmd, self.jd0, self.jd1 = cmd, jd0, jd1

    def __call__(self, url):
        text = FakeJPL.__call__(self, url)
        q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
        val = lambda k: urllib.parse.unquote(q[k][0]).strip("'")
        if (val("COMMAND").rstrip(";") != self.cmd or val("MAKE_EPHEM") == "NO"
                or val("CENTER").split("@")[1] != "10"):
            return text
        out = []
        for line in text.split("\n"):
            cells = line.split(",")
            if len(cells) >= 8 and self.jd0 <= float(cells[0]) <= self.jd1:
                line = ",".join(cells[:2] + [" 0.0000000000000000E+00"] * 6
                                + cells[8:])
            out.append(line)
        return "\n".join(out)


# L-510: each made-up small body's database e, which decides whether it is
# a path (at or above 1) or an orbit; written into every made-up root.
SOLUTIONS = dict((n, {"search": s, "e": e, "class": None, "epoch_jd": None,
                      "fullname": n, "fetched": "2026-10-24"})
                 for n, s, e in (("Testroid", "X1", "0.2"),
                                 ("Gone", "X2", "0.3"),
                                 ("Comet One", "C/2025 Z9", "1.5"),
                                 ("Comet Two", "C/2024 Z8", "1.2"),
                                 ("Comet Closed", "C/2020 Z7", "0.9")))


def make_root(source=LIST):
    root = tempfile.mkdtemp(prefix="path_plan_test_")
    with open(os.path.join(root, "celestial_objects.py"), "w") as handle:
        handle.write(source)
    os.makedirs(os.path.join(root, "data"), exist_ok=True)
    pp.path_or_orbit.save_solutions(root, SOLUTIONS)
    return root


RESULTS = []


def check(ok, label):
    RESULTS.append((bool(ok), label))
    return ok


def flyby_ok(plan, fly, body, centred):
    ev = [e for e in plan["events"] if e["body"] == body]
    if len(ev) != 1:
        return False, "%d %s events" % (len(ev), body)
    e = ev[0]
    want = pp.jd_to_calendar(fly["jd"])
    w0, w1, step = pp.window_and_step(fly["jd"], fly["b_km"], fly["v"])
    probs = []
    if e["closest"] != want:
        probs.append("closest %s, not %s" % (e["closest"], want))
    if abs(e["dist_km"] - fly["b_km"]) > max(1.0, fly["b_km"] * 1e-3):
        probs.append("distance %s km, not %s" % (e["dist_km"], fly["b_km"]))
    if abs(e["v_kms"] - fly["v"]) > 1e-3 * fly["v"]:
        probs.append("speed %s, not %s" % (e["v_kms"], fly["v"]))
    if [w0, w1, step] != e["window"] + [e["step"]]:
        probs.append("window %s step %s, not %s %s" % (
            e["window"], e["step"], [w0, w1], step))
    return not probs, "; ".join(probs) or "ok"


def suite(today=datetime.date(2026, 10, 24), plant=None):
    root = make_root()
    try:
        jpl = FakeJPL(refuse=("X2",))
        if plant:
            saved = plant()
        verdict, lines, out = pp.run(root, jpl, today, pause=0.0)
        if plant:
            saved()
        plans = out["plans"]
        okA, whyA = flyby_ok(plans.get("craft_a", {"events": []}),
                             FLYBY_A, "Earth", True)
        okB, whyB = flyby_ok(plans.get("craft_b", {"events": []}),
                             FLYBY_B, "Testroid", False)
        if plant:
            return okA and okB
        check(okA, "1. Craft A's Earth flyby found exactly (%s)" % whyA)
        sa, sb = plans["craft_a"]["span"], plans["craft_b"]["span"]
        check(sa == {"start": "2025-01-01", "end": "2025-05-20"}
              and sb == {"start": "2025-11-06", "end": "2026-05-01"},
              "9. each span is JPL's own: a list end past JPL's data is "
              "clipped, a start JPL refuses moves on (%s, %s)" % (sa, sb))
        far = [e["body"] for e in plans["craft_a"]["events"]
               if e["body"] not in ("Earth", "Sun")]
        check(not far, "1. no distant body is reported as a pass (%s)"
              % (", ".join(far) or "none"))
        check(okB, "1. Craft B's Testroid flyby found exactly (%s)" % whyB)
        earth_q = [u for u in jpl.calls if "-901" in u and "500%40399" in u
                   or ("-901" in u and "500@399" in u)]
        roid_q = [u for u in jpl.calls if "X1" in u and "1h" in u]
        check(earth_q and roid_q,
              "1. Earth's flyby asked centred on Earth (%d), the "
              "asteroid's around the Sun (%d)" % (len(earth_q), len(roid_q)))
        check("Gone" in "\n".join(lines) and "Not searched" in
              "\n".join(lines), "6. the refused body is named as not "
              "searched")
        check("UNREACHABLE" not in verdict and "craft_a" in verdict,
              "verdict names the paths: " + verdict)
        n_first = len(jpl.calls)
        jpl2 = FakeJPL(refuse=("X2",))
        v2, _, out2 = pp.run(root, jpl2, today, pause=0.0)
        check(not jpl2.calls and out2["plans"] == plans,
              "2. a second run the same day asks nothing (%d calls)"
              % len(jpl2.calls))
        later = today + datetime.timedelta(days=31)
        jpl3 = FakeJPL(refuse=("X2",))
        v3, l3, out3 = pp.run(root, jpl3, later, pause=0.0)
        pa = out3["plans"]["craft_a"]
        check(pa["carried"] == len(plans["craft_a"]["events"])
              and pa["events"] == plans["craft_a"]["events"],
              "3. 31 days later the old events are carried, none doubled "
              "(%d carried, %d events)" % (pa["carried"], len(pa["events"])))
        check(not [u for u in jpl3.calls if "1m" in u],
              "3. ... and no carried flyby is asked again")
        with open(os.path.join(root, "celestial_objects.py"), "w") as h:
            h.write(LIST.replace("'start_date': datetime(2025, 1, 1)",
                                 "'start_date': datetime(2025, 1, 2)", 1))
        jpl4 = FakeJPL(refuse=("X2",))
        v4, l4, out4 = pp.run(root, jpl4, later, pause=0.0)
        p4 = out4["plans"]["craft_a"]
        check(p4["carried"] == 0 and p4["span"]["end"] == "2025-05-20"
              and "changed" in "\n".join(l4),
              "4. a changed list entry makes the plan again in full, and "
              "the span stays JPL's")
        with open(os.path.join(root, pp.PLANS), "rb") as h:
            before = h.read()
        with open(os.path.join(root, "celestial_objects.py"), "w") as h:
            h.write(LIST.replace("'start_date': datetime(2025, 1, 1)",
                                 "'start_date': datetime(2025, 1, 3)", 1))
        jpl5 = FakeJPL(down=True)
        v5, l5, out5 = pp.run(root, jpl5, later, pause=0.0)
        with open(os.path.join(root, pp.PLANS), "rb") as h:
            after = h.read()
        check(v5.startswith("PATH PLAN: UNREACHABLE") and before == after
              and len(jpl5.calls) == 1,
              "5. JPL down: UNREACHABLE by name, plans kept, one question "
              "asked (%d)" % len(jpl5.calls))
        check("craft_c" not in out5["plans"]
              and "preview_craft_c" not in out5["plans"],
              "8. an entry with no key is not planned: Craft C, unkeyed, "
              "has no plan")
        print("  first run asked JPL %d questions" % n_first)
        for line in lines:
            print("  " + line)
    finally:
        shutil.rmtree(root, ignore_errors=True)


def as_it_goes():
    """Check 10. One list holds JPL's questions and the lines, in order."""
    root = make_root()
    try:
        seen = []

        class Logged(FakeJPL):
            def __call__(self, url):
                seen.append(("ask", url))
                return FakeJPL.__call__(self, url)

        progress = pp.Progress(out=lambda t: seen.append(("say", t)))
        pp.run(root, Logged(refuse=("X2",)), datetime.date(2026, 10, 24),
               pause=0.0, progress=progress)
        said = [t for k, t in seen if k == "say"]
        first = seen[0] if seen else ("none", "")
        want = ["Craft A: JPL has positions", "Craft B: JPL has positions",
                "Earth: asking JPL for its daily positions",
                "Earth: ", "days received", "flyby of Earth",
                "flyby of Testroid", "Craft A: planned", "saved"]
        missing = [w for w in want if not any(w in t for t in said)]
        ok = (first[0] == "say" and "started" in first[1]
              and "2 due" in first[1] and "Craft A" in first[1]
              and not missing)
        return ok, ("first: %s; missing: %s" % (first[1][:70],
                                                ", ".join(missing) or "none"))
    finally:
        shutil.rmtree(root, ignore_errors=True)


def saved_as_it_goes(plant=False):
    """Check 11. Looks at the file on disk when Craft B is first looked at
    closely (its first hourly question)."""
    root = make_root()
    real = pp.write_plans
    try:
        on_disk = []

        class Watching(FakeJPL):
            def __call__(self, url):
                if "-902" in url and "1h" in url and not on_disk:
                    path = os.path.join(root, pp.PLANS)
                    if os.path.exists(path):
                        with open(path, "r", encoding="utf-8") as h:
                            on_disk.append(sorted(json.load(h)["plans"]))
                    else:
                        on_disk.append([])
                return FakeJPL.__call__(self, url)

        if plant:
            pp.write_plans = lambda path_file, plans: {
                "schema": pp.SCHEMA, "plans": plans}
        pp.run(root, Watching(refuse=("X2",)), datetime.date(2026, 10, 24),
               pause=0.0)
        got = on_disk[0] if on_disk else None
        return got == ["craft_a"], "on disk then: %s" % got
    finally:
        pp.write_plans = real
        shutil.rmtree(root, ignore_errors=True)


def time_limit(plant=False):
    """Check 12. The clock passes the limit the moment Craft A's plan is
    saved; Craft B is then left. A second run with no limit plans it."""
    root = make_root()
    real_write, real_over = pp.write_plans, pp.Progress.over
    try:
        now = [0.0]
        progress = pp.Progress(clock=lambda: now[0], limit=600)

        def write_then_late(path_file, plans):
            out = real_write(path_file, plans)
            if "craft_a" in plans:
                now[0] = 10000.0
            return out

        pp.write_plans = write_then_late
        if plant:
            pp.Progress.over = lambda self: False
        jpl = FakeJPL(refuse=("X2",))
        verdict, lines, out = pp.run(root, jpl, datetime.date(2026, 10, 24),
                                     pause=0.0, progress=progress)
        pp.write_plans, pp.Progress.over = real_write, real_over
        b_asked = [u for u in jpl.calls if "-902" in u and "1h" in u]
        first_ok = (sorted(out["plans"]) == ["craft_a"]
                    and "Left for the next run" in verdict
                    and "craft_b" in verdict.split("Left for the next run")[1]
                    and not b_asked)
        jpl2 = FakeJPL(refuse=("X2",))
        v2, _, out2 = pp.run(root, jpl2, datetime.date(2026, 10, 24),
                             pause=0.0)
        a_asked = [u for u in jpl2.calls if "-901" in u]
        second_ok = (sorted(out2["plans"]) == ["craft_a", "craft_b"]
                     and not a_asked and "Left for" not in v2)
        return (first_ok and second_ok,
                "first run: %s; then: %s" % (verdict[:120], v2[:80]))
    finally:
        pp.write_plans, pp.Progress.over = real_write, real_over
        shutil.rmtree(root, ignore_errors=True)


def orbiters(plant=False):
    """Check 13. Craft D loops 5 times around Mars and leaves; Craft E is
    still looping when its data ends. Planted fault: the orbiter rule
    off, every nearest approach inside the Hill sphere kept (rule 1)."""
    root = make_root(LIST_ORBIT)
    real = pp.orbiter_rule
    try:
        if plant:
            pp.orbiter_rule = lambda series, gate: [
                (i, "flyby", False) for i, k, st in real(series, None)]
        verdict, lines, out = pp.run(root, FakeJPL(), datetime.date(
            2026, 10, 24), pause=0.0)
        plans = out["plans"]
        probs = []
        for key, ident, kinds in (("craft_d", "-904",
                                   [("arrival", False), ("departure",
                                                         False)]),
                                  ("craft_e", "-905", [("arrival", True)])):
            o = ORBITERS[ident]
            ev = [e for e in plans.get(key, {"events": []})["events"]
                  if e["body"] == "Mars"]
            got = [(e.get("kind"), e.get("stays")) for e in ev]
            if got != kinds:
                probs.append("%s: %s" % (key, got))
                continue
            want = [pp.jd_to_calendar(o["t0"])]
            if len(kinds) == 2:
                want.append(pp.jd_to_calendar(
                    o["t0"] + (o["loops"] - 1) * o["period"]))
            if [e["closest"] for e in ev] != want:
                probs.append("%s at %s, not %s" % (
                    key, [e["closest"] for e in ev], want))
            if any(abs(e["dist_km"] - o["peri"]) > 1.0
                   or abs(e["v_kms"] - o["vt"]) > 1e-3 for e in ev):
                probs.append("%s: distance or speed" % key)
        stray = [e["body"] for k in plans for e in plans[k]["events"]
                 if e["body"] not in ("Mars", "Sun")]
        if stray:
            probs.append("stray events: %s" % stray)
        return not probs, "; ".join(probs) or (
            "craft_d %s; craft_e %s" % (
                [(e["kind"], e["closest"]) for e in plans["craft_d"]
                 ["events"] if e["body"] == "Mars"],
                [(e["kind"], e["stays"]) for e in plans["craft_e"]
                 ["events"] if e["body"] == "Mars"]))
    finally:
        pp.orbiter_rule = real
        shutil.rmtree(root, ignore_errors=True)


def kinds_named():
    """Check 14. A flyby says it is one, and a plan made by the old rule is
    made again."""
    root = make_root()
    try:
        _, _, out = pp.run(root, FakeJPL(refuse=("X2",)),
                           datetime.date(2026, 10, 24), pause=0.0)
        kinds = sorted(set(e.get("kind") for k in out["plans"]
                           for e in out["plans"][k]["events"]))
        path = os.path.join(root, pp.PLANS)
        with open(path, "r", encoding="utf-8") as h:
            data = json.load(h)
        bodies = pp.searched_bodies(pp.keyed_entries(LIST), SOLUTIONS)
        ent = [f for f in pp.keyed_entries(LIST) if f["key"] == "craft_a"][0]
        old = pp.plan_inputs(ent, bodies)
        old["rule"] = 1
        data["plans"]["craft_a"]["inputs_sha256"] = pp.inputs_sha256(old)
        with open(path, "w", encoding="utf-8") as h:
            json.dump(data, h)
        _, lines, _ = pp.run(root, FakeJPL(refuse=("X2",)),
                             datetime.date(2026, 10, 25), pause=0.0)
        remade = any("craft_a" in l and "changed" in l for l in lines)
        return ("flyby" in kinds and None not in kinds and remade,
                "kinds %s; rule-1 plan made again: %s" % (kinds, remade))
    finally:
        shutil.rmtree(root, ignore_errors=True)


def comets(plant=None, today=datetime.date(2026, 10, 24)):
    """Checks 15 to 17: two comets on open paths. Returns (ok, why,
    plans, lines, calls)."""
    root = make_root(LIST_COMET)
    saved = plant() if plant else None
    try:
        jpl = FakeJPL()
        verdict, lines, out = pp.run(root, jpl, today, pause=0.0)
        plans = out["plans"]
        probs = []
        for key, ident, span in (
                ("comet_one", "C/2025 Z9",
                 {"start": "2025-01-15", "end": "2027-10-24"}),
                ("comet_two", "C/2024 Z8",
                 {"start": "2023-09-02", "end": "2027-02-28"})):
            c = COMETS[ident]
            plan = plans.get(key)
            if not plan:
                probs.append("%s not planned" % key)
                continue
            ev = plan["events"]
            if len(ev) != 1 or ev[0]["kind"] != "perihelion" \
                    or ev[0]["body"] != "Sun":
                probs.append("%s events %s" % (key, [(e["body"], e["kind"])
                                                   for e in ev]))
                continue
            e = ev[0]
            want = pp.jd_to_calendar(c["t0"])
            d_km = c["q"] * AU
            w0, w1, step = pp.window_and_step(c["t0"], d_km, c["v"])
            if e["closest"] != want:
                probs.append("%s perihelion %s, not %s" % (key, e["closest"],
                                                           want))
            if abs(e["dist_km"] - d_km) > d_km * 1e-6 \
                    or abs(e["v_kms"] - c["v"]) > 1e-3:
                probs.append("%s distance or speed" % key)
            if [w0, w1, step] != e["window"] + [e["step"]]:
                probs.append("%s window %s %s, not %s %s" % (
                    key, e["window"], e["step"], [w0, w1], step))
            if plan["span"] != span:
                probs.append("%s span %s, not %s" % (key, plan["span"], span))
            if plan["kind"] != "comet":
                probs.append("%s kind %s" % (key, plan["kind"]))
        if "comet_closed" in plans:
            probs.append("a comet whose database e is below 1 was planned")
        sa = plans.get("craft_a", {}).get("searched", [])
        if any(n.startswith("Comet") for n in sa):
            probs.append("Craft A searched a comet: %s" % sa)
        return (not probs, "; ".join(probs) or "both perihelia to the minute, "
                "spans %s and %s" % (plans["comet_one"]["span"],
                                     plans["comet_two"]["span"]),
                plans, lines, jpl.calls, root)
    finally:
        if saved:
            saved()


def comet_cycle():
    """Check 16. The same day asks nothing; 31 days later each comet is
    planned again and its span's end has moved 31 days."""
    ok, why, plans, lines, calls, root = comets()
    try:
        jpl2 = FakeJPL()
        _, _, out2 = pp.run(root, jpl2, datetime.date(2026, 10, 24),
                            pause=0.0)
        same = not jpl2.calls and out2["plans"] == plans
        jpl3 = FakeJPL()
        _, l3, out3 = pp.run(root, jpl3, datetime.date(2026, 11, 24),
                             pause=0.0)
        one = out3["plans"]["comet_one"]
        moved = (one["span"]["end"] == "2027-11-24"
                 and one["events"][0]["closest"]
                 == plans["comet_one"]["events"][0]["closest"])
        two = out3["plans"]["comet_two"]["span"]["end"] == "2027-02-28"
        return (ok and same and moved and two,
                "same day %d calls; 31 days later comet_one ends %s, "
                "comet_two %s" % (len(jpl2.calls), one["span"]["end"],
                                  out3["plans"]["comet_two"]["span"]["end"]))
    finally:
        shutil.rmtree(root, ignore_errors=True)


def plant_tp_taken():
    """The perihelion taken from the data sheet's TP, not found in JPL's
    positions."""
    real = pp.make_comet_plan

    def fake(fetch, path, today, found, pause=0.0, progress=None):
        plan = real(fetch, path, today, found, pause, progress)
        tp = found[3]
        plan["events"][0]["closest"] = pp.jd_to_calendar(tp)
        return plan
    pp.make_comet_plan = fake

    def restore():
        pp.make_comet_plan = real
    return restore


def plant_no_clip():
    """JPL's limits ignored, so a span JPL refuses is not moved."""
    real = pp.jpl_limit
    pp.jpl_limit = lambda text: None

    def restore():
        pp.jpl_limit = real
    return restore


def mission_end_clip(plant=False):
    """(ok, why): Craft A given a mission_end of 2025-04-01, before JPL's
    made-up data ends (2025-05-20), is asked to that day and no further,
    its Earth flyby of 2025-03-01 still found; Craft B, with none, keeps
    the fingerprint it had without the field. Planted fault: the field
    not read, so the span runs on to JPL's end (L-507)."""
    ended = LIST.replace(
        "'end_date': datetime(2025, 6, 1)},",
        "'end_date': datetime(2025, 6, 1),\n"
        "     'mission_end': datetime(2025, 4, 1)},", 1)
    root, root0 = make_root(ended), make_root()
    fields = pp.FIELDS
    if plant:
        pp.FIELDS = tuple(f for f in fields if f != "mission_end")
    try:
        _, _, out = pp.run(root, FakeJPL(refuse=("X2",)),
                           datetime.date(2026, 10, 24), pause=0.0)
        _, _, out0 = pp.run(root0, FakeJPL(refuse=("X2",)),
                            datetime.date(2026, 10, 24), pause=0.0)
    finally:
        pp.FIELDS = fields
        shutil.rmtree(root, ignore_errors=True)
        shutil.rmtree(root0, ignore_errors=True)
    a, b = out["plans"]["craft_a"], out["plans"]["craft_b"]
    probs = []
    if a["span"]["end"] != "2025-04-01":
        probs.append("Craft A's span ends %s, not 2025-04-01"
                     % a["span"]["end"])
    if not flyby_ok(a, FLYBY_A, "Earth", True)[0]:
        probs.append("Craft A's Earth flyby not found")
    if b["inputs_sha256"] != out0["plans"]["craft_b"]["inputs_sha256"]:
        probs.append("Craft B's fingerprint moved")
    return not probs, "; ".join(probs) or "ok"


def riding_sun_passes(plant=None):
    """(ok, why): check 20 (L-507, more voyages). A made-up orbiter loops
    a body every ten days for 200 days, the body's own distance from the
    Sun least on days 50 and 150. capture_spans finds the one capture,
    with the body's two nearest days; riding_passes then keeps the Sun
    passes outside it (day -5) and the one riding the body's perihelion
    (day 50.3), and drops the loop's (day 20). plant 'off' keeps every
    pass; plant 'all' drops the body's own perihelion too."""
    body, path = [], []
    for t in range(0, 201):
        r = 1.0 + 0.01 * math.cos(2 * math.pi * t / 100.0)
        bx, by = r, 0.0
        body.append((float(t), bx, by, 0.0, 0.0, 0.017, 0.0))
        a = 2 * math.pi * t / 10.0
        rad = 0.001 * (1.0 + 0.5 * math.cos(a))
        path.append((float(t), bx + rad * math.cos(a), by + rad * math.sin(a),
                     0.0, -0.003 * math.sin(a), 0.017 + 0.003 * math.cos(a),
                     0.0))
    held = pp.capture_spans(path, body, lambda jd: 1.0e6, "Planet")
    if len(held) != 1 or held[0][2] != "Planet":
        return False, "captures found: %r" % ([h[:3] for h in held],)
    own = [round(d) for d in held[0][3]]
    if own != [50, 150]:
        return False, "the body's own nearest days: %r" % own
    near = [(-5.0, 1, 1, "perihelion", False),
            (20.0, 1, 1, "perihelion", False),
            (50.3, 1, 1, "perihelion", False)]
    if plant == "off":
        kept, dropped = near, 0
    elif plant == "all":
        kept = [c for c in near if not (held[0][0] <= c[0] <= held[0][1])]
        dropped = len(near) - len(kept)
    else:
        kept, dropped = pp.riding_passes(near, held)
    days = [c[0] for c in kept]
    if days != [-5.0, 50.3] or dropped != 1:
        return False, "kept %r, dropped %d" % (days, dropped)
    return True, "one capture, days %.0f to %.0f; kept days -5 and 50.3, " \
                 "dropped day 20" % (held[0][0], held[0][1])


def cutoff_stop(plant=False):
    """(ok, why): check 21 (L-507, more voyages). path_stop asks a path to
    the earlier of its mission_end and its path_cutoff, else FAR_STOP;
    and a cutoff is among the plan's inputs only where it is set. plant
    True stands in a path_stop that ignores the cutoff."""
    d = datetime.datetime
    both = {"mission_end": d(2025, 9, 18), "path_cutoff": d(2025, 7, 23)}
    stop = ((lambda p: p["mission_end"].date() if p.get("mission_end")
             else pp.FAR_STOP) if plant else pp.path_stop)
    # L-554: a craft still flying, cut alone (BepiColombo's day).
    flying = {"path_cutoff": d(2026, 11, 17)}
    got = (stop(both), stop({"mission_end": d(2003, 9, 21)}), stop({}),
           stop(flying))
    want = (datetime.date(2025, 7, 23), datetime.date(2003, 9, 21),
            pp.FAR_STOP, datetime.date(2026, 11, 17))
    if got != want:
        return False, "stops %r, not %r" % (got, want)
    base = {"id": "-5", "start_date": d(2010, 5, 22)}
    if ("path_cutoff" in pp.plan_inputs(base, [])
            or pp.plan_inputs(dict(base, **both), [])["path_cutoff"]
            != "2025-07-23"):
        return False, "the cutoff is not among the inputs only where set"
    # L-554: setting a cutoff on a flying craft changes what its plan was
    # made from, so the plan is made again.
    flown = {"id": "-121", "start_date": d(2018, 10, 21)}
    if (pp.inputs_sha256(pp.plan_inputs(flown, []))
            == pp.inputs_sha256(pp.plan_inputs(dict(flown, **flying), []))):
        return False, "a cut on a flying craft does not make its plan again"
    return True, "2026-11-17 for a flying craft cut alone, its plan made " \
                 "again; 2025-07-23 for a cutoff before the end, the end alone "                  "otherwise, FAR_STOP for neither"


def loiters(plant=None):
    """(ok, why): check 22 (L-533). Craft F and Craft G, made-up
    loiterers. F's plan is its loiter at SEMB-L2, from its first day to
    its flyby (Tony, 2026-11-18: "the loiter ends at its flyby"), drawn
    daily, and its flyby of Earth at its minute: its loop's nearest approach to Earth
    (day 60) and its passes of the Sun inside the loiter, the flyby's
    among them, are not events. G's is its loiter alone: its loop's
    nearest approach, inside Earth's Hill sphere 70 days before it
    leaves, is not a flyby (Tony's tightening of 2026-11-18). plant
    'off' finds no loiter (the rule as it was); 'loose' lets any pass
    inside a loiter be its flyby; 'nolaunch' leaves out the launch, JPL's
    first position (both loiters begin on their path's first day)."""
    root = make_root(LIST_LOITER)
    saved = (pp.LOITER_MIN_DAYS, pp.LOITER_FLYBY_DAYS, pp.first_position)
    ECCENTRIC["on"] = True
    try:
        if plant == "off":
            pp.LOITER_MIN_DAYS = 10 ** 6
        if plant == "loose":
            pp.LOITER_FLYBY_DAYS = 10 ** 6
        if plant == "nolaunch":
            pp.first_position = lambda fetch, path, day, pause: None
        _, _, out = pp.run(root, FakeJPL(), datetime.date(2026, 10, 24),
                           pause=0.0)
        plans, probs = out["plans"], []
        evs = dict((k, (plans.get(k) or {}).get("events", []))
                   for k in ("craft_f", "craft_g"))
        names = dict((k, [(e["kind"], e["body"]) for e in v])
                     for k, v in evs.items())
        if names["craft_f"] != [("loiter", "SEMB-L2"), ("flyby", "Earth")]:
            probs.append("Craft F: %s" % names["craft_f"])
        else:
            lo, fly = evs["craft_f"]
            gap = hc.calendar_jd(lo["left"]) - LOITER_TF
            if (lo["start"] != "2025-01-01 00:00" or lo["stays"]
                    or lo["end"] != pp.jd_to_calendar(LOITER_TF)
                    or lo["body_id"] != "32" or lo["step"] != "1d"
                    or lo["window"] != [lo["start"], lo["end"]]
                    or not 10.0 <= gap <= 14.0
                    or lo["days"] != int(LOITER_TF - LOITER_T0) + 1
                    or lo["nearer_days"] != lo["days"]
                    or (lo.get("launch") or "")[:10] != "2025-01-01"):
                probs.append("Craft F's loiter: %s to %s (left %s), %s "
                             "days, nearer %s, stays %s, step %s, launch %s"
                             % (lo["start"], lo["end"], lo["left"],
                                lo["days"], lo["nearer_days"], lo["stays"],
                                lo["step"], lo.get("launch")))
            if (fly["closest"] != pp.jd_to_calendar(LOITER_TF)
                    or abs(fly["dist_km"] - LOITER_B_KM) > 8.0
                    or abs(fly["v_kms"] - LOITER_V) > 3e-3):
                probs.append("Craft F's flyby: %s, %s km, %s km/s" % (
                    fly["closest"], fly["dist_km"], fly["v_kms"]))
        if names["craft_g"] != [("loiter", "SEMB-L2")]:
            probs.append("Craft G: %s" % names["craft_g"])
        elif (evs["craft_g"][0]["stays"]
              or evs["craft_g"][0]["end"] != evs["craft_g"][0]["left"]
              or (evs["craft_g"][0].get("launch") or "")[:10]
              != "2025-01-01"):
            probs.append("Craft G's loiter: stays %s, ends %s, left %s, "
                         "launch %s" % (
                             evs["craft_g"][0]["stays"],
                             evs["craft_g"][0]["end"],
                             evs["craft_g"][0]["left"],
                             evs["craft_g"][0].get("launch")))
        return not probs, "; ".join(probs) or (
            "Craft F: loiter %s to its flyby %s, %d days; Craft G: "
            "loiter %s to %s, no flyby" % (
                evs["craft_f"][0]["start"][:10],
                evs["craft_f"][0]["end"],
                evs["craft_f"][0]["days"],
                evs["craft_g"][0]["start"][:10],
                evs["craft_g"][0]["end"][:10]))
    finally:
        pp.LOITER_MIN_DAYS, pp.LOITER_FLYBY_DAYS, pp.first_position = saved
        ECCENTRIC["on"] = False
        shutil.rmtree(root, ignore_errors=True)


def no_typed_ends(plant=False):
    """(ok, why): the real list's planned paths carry no end_date
    (L-476). Planted fault: one put back on Voyager 1."""
    with open(os.path.join(pp.ROOT, pp.SOURCE), encoding="utf-8") as h:
        text = h.read()
    if plant:
        text = text.replace("'key': 'voyager_1',",
                            "'key': 'voyager_1', 'end_date': "
                            "datetime(2029, 12, 31),", 1)
    entries = pp.keyed_entries(text)
    paths = [f for f in entries if pp.is_spacecraft(f)
             or pp.is_comet_path(f)]
    bad = pp.typed_ends(entries)
    return (bool(paths) and not bad,
            "%d planned paths examined; carrying one: %s"
            % (len(paths), ", ".join(bad) or "none"))


def plant_no_backbone():
    old = pp.BACKBONE_STEP_SECONDS
    pp.BACKBONE_STEP_SECONDS = 0.0

    def restore():
        pp.BACKBONE_STEP_SECONDS = old
    return restore


def plant_no_fine_pass():
    old = pp.PASS_TWO
    pp.PASS_TWO = (0, "1h")

    def restore():
        pp.PASS_TWO = old
    return restore


def night_title(rows):
    """The night's title words as the runner's own night_title_flags()
    reads them from a night record holding rows (label, verdict)."""
    import orrery_maintenance_run as runner
    tmp = tempfile.mkdtemp(prefix="path_plan_title_")
    try:
        os.makedirs(os.path.join(tmp, "data"))
        with open(os.path.join(tmp, runner.NIGHT_RECORD), "w") as fh:
            json.dump({"rows": [{"row": r, "verdict": v} for r, v in rows]},
                      fh)
        return runner.night_title_flags(tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def zeros_kept(plant=False):
    """Check 23 (L-582): (ok, why)."""
    root = make_root()
    try:
        today = datetime.date(2026, 1, 15)     # inside Craft B's span,
        _, _, out = pp.run(root, FakeJPL(refuse=("X2",)), today, pause=0.0)
        with open(os.path.join(root, pp.PLANS), "rb") as h:
            first = json.loads(h.read().decode("ascii"))["plans"]
        later = today + datetime.timedelta(days=31)
        jpl = ZeroJPL("-902", hc.calendar_jd("2026-02-01"),
                      hc.calendar_jd("2026-02-20"), refuse=("X2",))
        saved = pp.no_position_rows
        if plant:
            pp.no_position_rows = lambda rows: []
        try:
            verdict, lines, out2 = pp.run(root, jpl, later, pause=0.0)
        finally:
            pp.no_position_rows = saved
        with open(os.path.join(root, pp.PLANS), "rb") as h:
            second = json.loads(h.read().decode("ascii"))["plans"]
        said = [l for l in lines if "craft_b" in l and "JPL ZEROS" in l]
        probs = []
        if second.get("craft_b") != first.get("craft_b"):
            probs.append("Craft B's plan was written over (made %s, %d "
                         "events; before, made %s, %d)" % (
                             second.get("craft_b", {}).get("made"),
                             len(second.get("craft_b", {}).get("events", [])),
                             first["craft_b"]["made"],
                             len(first["craft_b"]["events"])))
        if "JPL ZEROS (craft_b)" not in verdict:
            probs.append("the verdict does not name it: %s" % verdict)
        if not said or "kept as it was" not in said[0]:
            probs.append("no line says its plan is kept")
        if second.get("craft_a", {}).get("made") != pp.ymd(later):
            probs.append("Craft A was not planned again")
        title = night_title([("Path plan", verdict)])
        if "JPL ZEROS (craft_b)" not in title:
            probs.append("the night's title is %r" % title)
        return not probs, "; ".join(probs) or (said[0].strip() if said else "")
    finally:
        shutil.rmtree(root, ignore_errors=True)


def zeros_watched(plant=False):
    """Check 24 (L-582): (ok, why)."""
    root = make_root()
    try:
        today = datetime.date(2026, 1, 15)
        pp.run(root, FakeJPL(refuse=("X2",)), today, pause=0.0)
        with open(os.path.join(root, pp.PLANS), "rb") as h:
            first = json.loads(h.read().decode("ascii"))["plans"]
        later = today + datetime.timedelta(days=3)
        saved = pp.watch_zeros
        if plant:
            pp.watch_zeros = lambda *a, **k: ([], [], [], 0)
        try:
            clean = FakeJPL(refuse=("X2",))
            v0, _, _ = pp.run(root, clean, later, pause=0.0)
            jpl = ZeroJPL("-902", hc.calendar_jd("2026-02-01"),
                          hc.calendar_jd("2026-02-20"), refuse=("X2",))
            verdict, lines, _ = pp.run(root, jpl, later, pause=0.0)
        finally:
            pp.watch_zeros = saved
        with open(os.path.join(root, pp.PLANS), "rb") as h:
            second = json.loads(h.read().decode("ascii"))["plans"]
        probs = []
        asks = [urllib.parse.parse_qs(urllib.parse.urlparse(u).query)
                for u in jpl.calls]
        got = [(urllib.parse.unquote(q["COMMAND"][0]).strip("'"),
                urllib.parse.unquote(q["START_TIME"][0]).strip("'"),
                urllib.parse.unquote(q["STOP_TIME"][0]).strip("'"),
                urllib.parse.unquote(q["STEP_SIZE"][0]).strip("'"),
                urllib.parse.unquote(q["CENTER"][0]).strip("'"))
               for q in asks]
        want = [("-902", pp.ymd(later - datetime.timedelta(days=30)),
                 first["craft_b"]["span"]["end"], "7d", "500@10")]
        if got != want:
            probs.append("asked %s, not %s" % (got, want))
        if "JPL ZEROS" in v0:
            probs.append("named with no zeros: %s" % v0)
        if "JPL ZEROS (craft_b)" not in night_title([("Path plan", verdict)]):
            probs.append("the night's title does not name it: %s" % verdict)
        if second != first:
            probs.append("a plan changed")
        said = [l.strip() for l in lines if "zeros watch" in l]
        return not probs, "; ".join(probs) or (said[0] if said else "")
    finally:
        shutil.rmtree(root, ignore_errors=True)


def main():
    suite()
    ok, why = as_it_goes()
    check(ok, "10. a first line before JPL is asked, then a line for each "
              "span, each body's positions and each flyby (%s)" % why)
    ok, why = saved_as_it_goes()
    check(ok, "11. each plan saved as it is made (%s)" % why)
    check(not saved_as_it_goes(plant=True)[0],
          "11. planted fault caught: the plans written only at the end")
    ok, why = time_limit()
    check(ok, "12. past the time limit the next path is left for the next "
              "run, which plans it (%s)" % why)
    check(not time_limit(plant=True)[0],
          "12. planted fault caught: the limit never passing")
    ok, why = orbiters()
    check(ok, "13. the orbiter rule: an orbiter that leaves has one "
              "arrival and one departure, one that stays has one arrival "
              "and no departure, each at its minute (%s)" % why)
    check(not orbiters(plant=True)[0],
          "13. planted fault caught: every nearest approach inside the "
          "Hill sphere kept (rule 1)")
    ok, why = kinds_named()
    check(ok, "14. every event names its kind, and a plan made by the "
              "older rule is made again (%s)" % why)
    ok, why, _, lines, _, root = comets()
    shutil.rmtree(root, ignore_errors=True)
    check(ok, "15. each comet on an open path has its perihelion found in "
              "JPL's positions to the minute, as its one event, and its "
              "span from a year before it to a year after today, clipped "
              "to JPL's data; a comet whose database e is below 1 is not "
              "planned, and no spacecraft searches a comet (%s)" % why)
    for line in lines:
        if "comet" in line:
            print("  " + line)
    ok, why = comet_cycle()
    check(ok, "16. a comet's plan is not asked again the same day, and 31 "
              "days later is made again with its end moved (%s)" % why)
    for name, plant in (("the perihelion taken from the data sheet's TP",
                         plant_tp_taken),
                        ("JPL's limits ignored", plant_no_clip)):
        got = comets(plant=plant)
        shutil.rmtree(got[5], ignore_errors=True)
        check(not got[0], "17. planted fault caught: %s" % name)
    ok, why = mission_end_clip()
    check(ok, "18. an ended mission's path is asked to its mission_end and "
              "no further, its flyby still found, and a path with none "
              "keeps its fingerprint (%s)" % why)
    check(not mission_end_clip(plant=True)[0],
          "18. planted fault caught: mission_end not read")
    ok, why = no_typed_ends()
    check(ok, "19. no planned path carries a typed end_date in "
              "celestial_objects.py (%s)" % why)
    check(not no_typed_ends(plant=True)[0],
          "19. planted fault caught: an end_date put back on Voyager 1")
    ok, why = riding_sun_passes()
    check(ok, "20. inside a capture, a pass of the Sun is an event only "
              "where the body passes the Sun too (%s)" % why)
    for name, plant in (("the filter off", "off"),
                        ("the body's own perihelion dropped too", "all")):
        check(not riding_sun_passes(plant=plant)[0],
              "20. planted fault caught: %s" % name)
    ok, why = cutoff_stop()
    check(ok, "21. a path is asked to the earlier of its mission_end and "
              "its path_cutoff (%s)" % why)
    check(not cutoff_stop(plant=True)[0],
          "21. planted fault caught: the cutoff ignored")
    ok, why = loiters()
    check(ok, "22. a loiter near Earth is one event at its Lagrange point; "
              "inside it a pass of Earth is a flyby only when the path "
              "leaves within %d days after it, the loiter ending there, "
              "and no pass of the Sun is an event (%s)" % (pp.LOITER_FLYBY_DAYS, why))
    for name, plant in (("no loiter found (the rule as it was)", "off"),
                        ("any pass inside a loiter taken for its flyby",
                         "loose"),
                        ("the launch not read from JPL's first position",
                         "nolaunch")):
        check(not loiters(plant=plant)[0],
              "22. planted fault caught: %s" % name)
    ok, why = zeros_kept()
    check(ok, "23. JPL's zeros: a path whose answer holds days at 0, 0, 0 "
              "keeps its previous plan as it was, and the run names it "
              "JPL ZEROS (%s)" % why)
    check(not zeros_kept(plant=True)[0],
          "23. planted fault caught: the zeros not looked for, the plan "
          "made from them")
    ok, why = zeros_watched()
    check(ok, "24. the zeros watch: a path still flying, its plan not due, "
              "is asked weekly from 30 days back to its span's end, named "
              "JPL ZEROS when JPL gives zeros, its plan unchanged (%s)" % why)
    check(not zeros_watched(plant=True)[0],
          "24. planted fault caught: the watch off")
    for name, plant in (("the backbone's step set to nothing",
                         plant_no_backbone),
                        ("the fine pass skipped", plant_no_fine_pass)):
        caught = not suite(plant=plant)
        check(caught, "7. planted fault caught: %s" % name)
    failed = [label for ok, label in RESULTS if not ok]
    for ok, label in RESULTS:
        print("  %s  %s" % ("ok  " if ok else "FAIL", label))
    print()
    if failed:
        print("PATH PLAN SUITE: %d of %d checks FAILED: %s"
              % (len(failed), len(RESULTS), "; ".join(failed)))
        return 1
    print("PATH PLAN SUITE: %d of %d checks passed" % (len(RESULTS),
                                                       len(RESULTS)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
