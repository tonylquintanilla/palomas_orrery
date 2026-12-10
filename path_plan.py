"""
path_plan.py -- the orrery's plan for drawing each path the website
serves: a spacecraft's flown and planned trajectory, and a comet on an
open path around its perihelion (L-443, slice 2).

WHY IT EXISTS

    Tony's rulings of 2026-10-23
    (documentation/DESIGN_L443_slice2_rulings_20261023.md):
      1. "One path rule, the orrery's": every path gets a coarse
         backbone, thinned where it runs straight, with fine steps
         around each event, the window and the step worked out from that
         event's distance and speed, and the events read from the
         orrery. "Yes, confirmed. Good solution."
      2. The orrery and the website alike: the orrery works out each
         path's plan once and serves it, as it places the stored
         drawings; the website's builder fetches by it, and the orrery's
         own plot later draws by it (L-476, after slice 2).
      5. "Maybe use the nearest approach which is mechanical instead of
         a sourced date": an event is a nearest approach found in JPL's
         own positions, and needs no citation.
      7. The future part is fetched again on the 30-day cycle.
    Until this module the website's only path, Voyager 1's, carried two
    flyby windows typed into the gallery's config with no source.

WHAT A PLAN IS

    For each served path (an entry in celestial_objects.py with a 'key'
    whose object_type is 'trajectory' and whose id starts with '-', a
    spacecraft), data/path_plans.json holds:
      span      the first and last day JPL has positions for, read from
                JPL itself: the path is asked from the entry's start_date
                (the launch) to the year 2100, and clipped to the limits
                JPL names when it refuses ("No ephemeris for target ...
                after A.D. 2028-SEP-02"). A planned entry carries no
                end_date since L-476 (2026-11-03): on 2026-10-24 Juno's
                and Psyche's typed ends ran past JPL's data and New
                Horizons' stopped 21 years short of it, so the orrery's
                plot and labels read the span from here
                (path_drawing.py), and typed_ends names any that comes
                back. The
                part after today is JPL's planned trajectory; nothing is
                extended here. A mission that has ended carries
                'mission_end', the day it ended as NASA's own page states
                it, and its path is asked to that day and no further
                (L-507): JPL's positions for Galileo run on nine days
                past its impact into Jupiter on 2003-09-21, on a path
                that leaves Jupiter as if the impact never happened, and
                the website puts an ended mission's marker on the path's
                last day (Tony's ruling of 2026-11-02, "Yes stop at
                impact").
      backbone  one step and one thinning tolerance for every path, the
                ones Voyager 1's path was built and proven with on
                2026-07-11: a point every 7 days, thinned by
                Douglas-Peucker where the path runs straighter than
                0.02 AU. The website's builder applies them.
      events    each nearest approach that needs finer steps than the
                backbone gives, with the body, the moment, the distance
                and the speed, and the window and step to fetch around it;
                and its kind, by the orbiter rule below: flyby, arrival
                (stays true when it never leaves), departure,
                perihelion (a pass of the Sun), or loiter (months spent
                near a Lagrange point, L-533).
      searched  every body whose nearest approaches were looked for.
      made      the day the plan was made.

    A COMET ON AN OPEN PATH (a small body whose orbit solution's e in
    JPL's Small-Body Database is at or above 1, path_or_orbit.py, L-510;
    until 2026-11-04 an entry the list marked 'open_path') has a plan too, by Tony's ruling of 2026-10-24
    (documentation/COORD_L443_comet_span_ruling_20261024.md): "On the
    comet window, yes but within the JPL served window which may be
    less." Its one event is its perihelion: the nearest day to the Sun in
    JPL's daily positions, found to the minute by the same two passes,
    with the encounter rule's window and step. Its span runs from a year
    before that perihelion to a year after today (two drawing choices,
    which the website's words say), both ends clipped to the limits JPL
    names when it refuses. The record's own time of perihelion, TP from
    its data sheet, only says where to ask; JPL's positions decide. A
    comet is not searched for a spacecraft's flybys (its sheet gives no
    GM), and is planned again every 30 days, its end moving with today.

HOW AN EVENT IS FOUND

    The bodies searched are the Sun, the eight planets, the Moon, Pluto,
    and every small body the website serves (by the record the website
    serves it by, export_objects.served_identity) whose data sheet gives
    a GM. Each body's position
    and each path's are fetched from JPL Horizons once a day across the
    path's span, all around the Sun, and the distance between them is
    worked out here day by day.

    A day nearer than the days either side is a candidate. It is a PASS
    only when it lies inside the body's Hill sphere, the region where the
    body's own gravity outweighs the Sun's pull: its distance from the Sun
    times (GM / (3 GM of the Sun)) ** (1/3), the Moon's reckoned against
    Earth. Every GM is JPL's own, read from the body's Horizons data sheet
    when the plan is made, so no number is typed here. The Sun, the
    drawing's own centre, needs no gate. A body whose sheet gives no GM
    -- most small bodies -- has no Hill sphere to pass inside and is
    named as not searched. (Without this gate the first offline run
    called nearest approaches 85 million km from Mercury and 103 million
    km from the Moon events: the curvature rule alone cannot tell a pass
    from two bodies merely being nearest.)

    A pass becomes an EVENT only when the path bends there faster than
    the backbone could draw: by the orrery's own curvature rule
    (spacecraft_encounters._calculate_encounter_resolution), about 30
    points through a half circle at the passing distance and speed, so
    the ideal step is pi x distance / speed / 30. Kept only when that is
    shorter than the backbone's 7 days. A daily sample can sit up to half
    a day of travel from the true nearest moment, so both tests use the
    distance less half a day's travel; nothing that could pass is
    dropped.

    THE ORBITER RULE (Tony's ruling of 2026-10-24, L-443). The days a
    path spends inside one body's Hill sphere form a stretch. A stretch
    with one nearest approach is a flyby. A stretch with more than one is
    a capture: its first nearest approach, the arrival, is an event, and
    its last before the spacecraft leaves, the departure; the approaches
    between are not events, because in the Solar System room the
    spacecraft rides with the body there, and the loops wait for that
    body's room. A capture that runs to the end of JPL's data is an
    arrival with no departure (a landing, or a mission's end). Passes of
    the Sun are not captures, having no Hill-sphere gate, and stay
    events. So Juno's 110 passes of Jupiter were one arrival, Europa
    Clipper's 83 one arrival, BepiColombo's 40 at Mercury its flybys and
    one arrival (the preview of 2026-10-24). The rule a plan was made by
    is among its inputs (RULE), so a plan made by an older rule is made
    again.

    THE LOITER (Tony's ruling of 2026-11-18, L-533, ESCAPADE's path). A
    stretch of 60 days or more in which a path stays within twice Earth's
    Hill sphere (about 3 million km) is a LOITER, one event named for the
    Lagrange point the path is nearer on most of those days, JPL's
    SEMB-L1 (31) or SEMB-L2 (32), asked daily over them. Its closest is
    its nearest day to that point. It ends at its flyby, where it has one
    (Tony, 2026-11-18), else on the last of those days; its window runs
    to its end at a 1-day step, since the loop lies within the backbone's
    0.02 AU of Earth's own path and would be thinned away. Inside it the
    path rides with Earth, as in a capture: its nearest approaches to
    Earth are its loops, and one is its FLYBY only where the path leaves
    twice the Hill sphere within 15 days after it (Tony's tightening: "A
    craft that leaves L2 gently must not get a loop pass printed as a
    flyby"); ESCAPADE's twins left 11 days after theirs. Its passes of the Sun are dropped as a capture's are
    (riding_passes). No other planned path stays near Earth longer than
    22 days, so the rule made no other plan again and RULE stays 2.

    A candidate is then found exactly in two passes, the orrery's
    resolve_encounter_time numbers: hourly for a day and a half either
    side, then each minute for an hour and a half either side of the
    nearest hour. Around a major body the path is asked of Horizons
    centred on that body; around a small body, which Horizons cannot
    centre on by its designation, both are asked around the Sun and the
    difference taken. The nearest minute gives the distance and the
    speed. The window and the step then follow from them by
    _calculate_encounter_resolution itself, so the website and the
    orrery's encounter views use one rule. Where the ideal step is longer
    than Horizons' six-hour step, the step is in whole days, never more
    than the ideal.

THE 30-DAY CYCLE, AND WHAT IT ASKS

    Only what is due. A plan is made again when it is 30 days old, or at
    once when what it was made from changed (the id, its type, the day it
    is asked from, or the bodies searched). A plan made again keeps the events it found
    more than 30 days before today, which JPL has already reconstructed,
    and looks again from three days before that onward: the planned
    part is what JPL revises. So most runs ask JPL nothing.

    Any failure to get JPL's answer stops the plan for that path; its
    previous plan, if any, is kept, nothing is written for it, and the
    verdict says UNREACHABLE by name. It never passes.

RUN COMMAND

    Open this file in VS Code and click Run. It takes no arguments.

        python path_plan.py            what is due, within the time
                                       limit
        python path_plan.py --all      every path, now
        python path_plan.py --no-limit no time limit (a first full plan)

    The dashboard's "Path Plan -- every path, now" button runs it with
    --all --no-limit, for when a new spacecraft is keyed or the rule
    changes and every plan must be made at once. The --preview flag, which
    planned slice 2's twelve by name before they were keyed, went when
    they were keyed (L-443 build B, 2026-10-25); their plans were carried
    from its file into data/path_plans.json by the patch that keyed them.

    orrery_maintenance_run.py runs it as a GENERATOR, before the objects
    export, which carries each plan to the website.

AS IT GOES, AND ITS TIME LIMIT

    Tony, 2026-10-24, after the first preview sat 20 minutes on a blank
    window: "i was wondering if we can break this up so that we can get
    interim reports, especially an initial report that says that we are
    pinging jpl at least. especially if this runs automatically every 30
    days, a long pause may be an issue." So:
      - A first line before JPL is asked anything: the time, how many
        paths are listed and which are due. Then a line, with the seconds
        since the start, as each path's span comes back, as each body's
        data sheet and daily positions arrive, as each body's near
        approaches are looked at closely, and for each flyby found.
      - Each path's plan is saved as soon as it is made, so a run that
        stops keeps what it finished, and the next run asks only what is
        left.
      - A time limit, 10 minutes (TIME_LIMIT_SECONDS), below the
        maintenance run's 15 for any one step. After it no new path is
        started, and a path being looked at when it passes is left as its
        previous plan said; each is named in the verdict as left for the
        next run, which takes it up. --no-limit lifts it, for the first
        full plan from the dashboard, where nothing stops the run.

    The last line is the verdict: "PATH PLAN: ..." naming each path, how
    many events it has, and what was asked.

Role: devtool
Domain: dev_tools

Module created: October 24, 2026 with Anthropic's Claude Opus 5.5
(L-443, slice 2).
Module updated: October 24, 2026, late night, with Anthropic's Claude
Opus 5.5 (L-443, Tony's ask of that night: a line as it goes, each plan
saved as it is made, a 10-minute limit unless --no-limit; see AS IT GOES,
AND ITS TIME LIMIT).
Module updated: October 25, 2026 with Anthropic's Claude Opus 5.5
(L-443, build B: the orbiter rule; each event names its kind; RULE 2
among a plan's inputs).
Module updated: October 25, 2026 with Anthropic's Claude Opus 5.5
(L-443, build B: the twelve keyed, so the temporary --preview flag and
its list are gone; see RUN COMMAND).
Module updated: October 26, 2026 with Anthropic's Claude Opus 5.5
(L-443, build B part 2: comets on open paths, by the span ruling; see
WHAT A PLAN IS).
Module updated: November 2, 2026 with Anthropic's Claude Opus 5.5
(L-507, historical missions: an ended mission's 'mission_end' ends its
span, and is among its plan's inputs only where it is set, so no other
plan is made again; see WHAT A PLAN IS).
Module updated: November 3, 2026 with Anthropic's Claude Opus 5.5
(L-476: a plan's inputs carry the day its path is asked from and no
longer the list's typed end_date, which planned entries no longer have;
typed_ends names any that comes back, and the plans file's fingerprints
were carried to the new inputs once, by hand, so no plan was made again
for it; the plan is drawn in the orrery by path_drawing.py).
Module updated: November 4, 2026 with Anthropic's Claude Opus 5.5
(L-510, part 1: a comet is planned when its database e is at or above 1,
path_or_orbit.drawn_as_path, no longer by the list's retired 'open_path';
a keyed small body with no database e stops the run by name, FAIL, with
every plan kept as it was.)
Module updated: November 18, 2026 with Anthropic's Claude Opus 5.5
(L-533, ESCAPADE's path: the loiter, a new kind of event, by Tony's
ruling of that day; see HOW AN EVENT IS FOUND.)
Module updated: December 10, 2026 with Anthropic's Claude Opus 5.5
(L-582, a source's answer that is not a position; Tony's ruling of Dec
10): when JPL's positions for a path, spacecraft or comet, hold a day
that is not a position (jpl_outcome.not_a_position: 0, 0, 0 around the
Sun, or not a number), its previous plan is kept as it was and the run
says JPL ZEROS with the path named, so a plan made from good positions
is never written over by one made from JPL's zeros. JPL's Parker file of
Dec 8 gave 0, 0, 0 from Nov 22, 2026 to Apr 5, 2027; a plan made from it
would have lost the perihelion of Feb 28, 2027, which the website
fetches by. The plan is asked again at its next due run.
Module updated: December 10, 2026, late night, with Anthropic's Claude
Opus 5.5 (L-582, Tony's word of that night, "weekly from 30 days back to
span end"): THE ZEROS WATCH. Every run, each path still flying whose plan
was not asked of JPL this run is asked once more, around the Sun, at
WATCH_STEP (7 days) from WATCH_BACK_DAYS (30) before today to its plan's
span end (watch_zeros); a sample that is not a position names the path
JPL ZEROS, its plan unchanged. Measured Dec 10: 26 paths, 11,395 rows,
about 2.3 MB. A watch question JPL does not answer is named and changes
nothing.
"""

import ast
import datetime
import utc_clock   # L-504: the clock read as UTC
import path_or_orbit   # L-510: which comets are paths, by the database's e
from jpl_outcome import not_a_position   # L-582
import hashlib
import json
import math
import os
import re
import sys
import time
import urllib.parse

import horizons_check as hc
from export_objects import served_identity

ROOT = os.path.dirname(os.path.abspath(__file__))
SOURCE = "celestial_objects.py"
PLANS = os.path.join("data", "path_plans.json")
SCHEMA = 1
# The rule a plan was made by, among its inputs, so a plan made by an
# older rule is made again: 1, every nearest approach inside a Hill
# sphere (2026-10-24); 2, the orbiter rule (orbiter_rule, same night).
RULE = 2
# How a run's lines name each kind of event.
WORD = {"flyby": "flyby", "arrival": "arrival", "departure": "departure",
        "perihelion": "pass of the Sun", "loiter": "loiter"}   # L-533
CADENCE_DAYS = 30
KEEP_PAST_DAYS = 30        # events older than this are carried, not re-found
OVERLAP_DAYS = 3           # the re-search starts this much before them
PAUSE_SECONDS = 1.0
# The maintenance run stops any one step at 900 s (TOOL_TIMEOUT_SECONDS in
# orrery_maintenance_run.py); the plan starts nothing new after 600.
TIME_LIMIT_SECONDS = 600

# The backbone: Voyager 1's proven numbers (gallery config, 2026-07-11),
# now in one place for every path.
BACKBONE_STEP = "7d"
# L-582 (Tony, 2026-12-10: "weekly from 30 days back to span end"): the
# zeros watch's step and how far back it starts.
WATCH_STEP = "7d"
WATCH_BACK_DAYS = 30
BACKBONE_STEP_SECONDS = 7 * 86400.0
THIN_TOL_AU = 0.02

# Searched around: Horizons' major-body ids (numeric, so Horizons can
# centre on them), then every served small body.
MAJOR_BODIES = [
    ("Sun", "10"), ("Mercury", "199"), ("Venus", "299"), ("Earth", "399"),
    ("Moon", "301"), ("Mars", "499"), ("Jupiter", "599"), ("Saturn", "699"),
    ("Uranus", "799"), ("Neptune", "899"), ("Pluto", "999"),
]

from constants_new import KM_PER_AU as AU_KM   # the store's AU, as
                                                # spacecraft_encounters uses
DAY_S = 86400.0
COARSE_STEP = "1d"
PASS_ONE = (1.5, "1h")     # days either side, step
PASS_TWO = (90, "1m")      # minutes either side, step
LINE = "=" * 70


class Unreachable(Exception):
    """JPL could not be reached, or its answer could not be read."""


class Refused(Exception):
    """JPL answered, and gave no positions for what was asked."""


# ------------------------------------------------------------ the list

def _value(node):
    """A literal, or a datetime(y, m, d[, ...]) call as a datetime."""
    if (isinstance(node, ast.Call) and getattr(node.func, "id", None)
            == "datetime"):
        return datetime.datetime(*[ast.literal_eval(a) for a in node.args])
    return ast.literal_eval(node)


FIELDS = ("name", "key", "id", "id_type", "helio_id", "helio_id_type",
          "object_type", "start_date", "end_date", "horizons_name",
          "mission_end", "path_cutoff")


def keyed_entries(text):
    """[{fields}] for every entry with a 'key', in list order."""
    tree = ast.parse(text)
    node = next(n for n in tree.body if isinstance(n, ast.Assign) and any(
        getattr(t, "id", None) == "OBJECT_DEFINITIONS" for t in n.targets))
    out = []
    for entry in node.value.elts:
        f = {}
        for k, v in zip(entry.keys, entry.values):
            if isinstance(k, ast.Constant) and k.value in FIELDS:
                f[k.value] = _value(v)
        if f.get("key"):
            out.append(f)
    return out


def is_spacecraft(f):
    return (f.get("object_type") == "trajectory"
            and str(f.get("id", "")).startswith("-"))


def is_comet_path(f, solutions=None):
    """A comet drawn as a path: a small body whose orbit solution's e in
    JPL's Small-Body Database is at or above 1 (L-510; until 2026-11-04
    the list's typed 'open_path', L-443). Raises path_or_orbit.NoSolution
    for a small body with no database e."""
    return (not is_spacecraft(f)
            and path_or_orbit.drawn_as_path(f, solutions))


# Whose gravity a body's Hill sphere is reckoned against: the Moon's
# against Earth's, every other body's against the Sun's.
PRIMARY = {"301": "399"}


def searched_bodies(entries, solutions=None):
    """[(name, kind, ident, id_type)]: the major bodies, then each served
    small body by the record the website serves it by."""
    out = [(n, "major", i, None) for n, i in MAJOR_BODIES]
    majors = set(i for _, i in MAJOR_BODIES)
    for f in entries:
        if is_spacecraft(f) or is_comet_path(f, solutions):
            continue
        ident, id_type = served_identity(f)
        if ident is None or ident in majors:
            continue
        if id_type in ("smallbody", "designation", "asteroid_name",
                       "comet_name"):
            out.append((f["name"], "small", ident, id_type))
    return out


# ------------------------------------------------------------- queries

def vectors_url(ident, id_type, center, start, stop, step):
    """Positions and velocities around center, in AU and days, ecliptic,
    as CSV. Times are TDB, Horizons' scale for a vector table."""
    command = hc.command_of(ident, id_type) if id_type else str(ident)
    return ("%s?format=text&COMMAND='%s'&OBJ_DATA=NO&MAKE_EPHEM=YES"
            "&EPHEM_TYPE=VECTORS&CENTER='%s'&START_TIME='%s'"
            "&STOP_TIME='%s'&STEP_SIZE='%s'&OUT_UNITS='AU-D'"
            "&REF_PLANE='ECLIPTIC'&REF_SYSTEM='ICRF'&VEC_TABLE='2'"
            "&CSV_FORMAT='YES'&VEC_LABELS='NO'"
            % (hc.MAIN, urllib.parse.quote(command, safe="="), center,
               urllib.parse.quote(start), urllib.parse.quote(stop), step))


def sheet_url(ident, id_type):
    command = hc.command_of(ident, id_type) if id_type else str(ident)
    return ("%s?format=text&COMMAND='%s'&OBJ_DATA=YES&MAKE_EPHEM=NO"
            % (hc.MAIN, urllib.parse.quote(command, safe="=")))


# JPL prints a major body's GM three ways (read 2026-10-24 from the
# sheets of 399, 599, 301, 10 and 999): "GM, km^3/s^2 = ...",
# "GM (km^3/s^2) = ..." and "GM (planet) km^3/s^2 = ...". A small body's
# sheet writes "GM= <value>" or "GM= n.a." (none). Never the "GM 1-sigma"
# line.
GM = re.compile(r"\bGM(?!\s*1-sigma)(?:,|\s*\(|(?==))[^=\n]{0,24}=\s*"
                r"([0-9]+(?:\.[0-9]*)?(?:[Ee][-+]?[0-9]+)?)")


def parse_gm(text):
    """JPL's GM for a body in km^3/s^2, or None where its sheet gives
    none. Raises Unreachable when the answer is not JPL's."""
    if "API VERSION" not in text:
        raise Unreachable("the answer is not one of JPL's")
    m = GM.search(text)
    return float(m.group(1)) if m else None


def parse_vectors(text):
    """[(jd, x, y, z, vx, vy, vz)] from a CSV vector answer. Raises
    Unreachable when the answer is not JPL's, ValueError when JPL refused."""
    if "API VERSION" not in text:
        raise Unreachable("the answer is not one of JPL's")
    if "$$SOE" not in text or "$$EOE" not in text:
        raise Refused("JPL's answer holds no vectors: %s"
                         % " ".join(text.strip().splitlines()[-2:])[:200])
    rows = []
    block = text[text.index("$$SOE") + 5:text.index("$$EOE")]
    for line in block.strip().splitlines():
        cells = [c.strip() for c in line.split(",")]
        if len(cells) < 8:
            continue
        nums = [float(cells[0])] + [float(c) for c in cells[2:8]]
        rows.append(tuple(nums))
    if not rows:
        raise Refused("JPL's vector table is empty")
    return rows


def no_position_rows(rows):
    """The rows of a path's answer around the Sun that are not positions
    (L-582): 0, 0, 0, or a number that is not finite. A path is never the
    Sun, so 0, 0, 0 is never its own centre."""
    return [r for r in rows if not_a_position(r[1], r[2], r[3])]


def zeros_line(key, bad, rows, previous, unit="day(s)"):
    """The plan's line for a path whose answer held days that are not
    positions: what JPL gave, and that the previous plan is kept."""
    kept = ("its previous plan, made %s, is kept as it was"
            % previous["made"] if previous else "it has no previous plan, "
            "so it is not planned")
    return ("  %-22s JPL ZEROS: JPL gave no position for %d of %d %s, "
            "%s to %s (0, 0, 0 or not a number); %s (L-582)"
            % (key, len(bad), len(rows), unit, jd_to_calendar(bad[0][0])[:10],
               jd_to_calendar(bad[-1][0])[:10], kept))


def flying(path, plan, today):
    """True when a path's plan still reaches today or later and the entry
    names no end: no mission_end and no path_cutoff (L-582)."""
    if not plan or path.get("mission_end") or path.get("path_cutoff"):
        return False
    return datetime.date.fromisoformat(plan["span"]["end"]) >= today


def watch_zeros(fetch, entries, plans, today, skip, pause, progress):
    """The zeros watch (L-582): ([paths with days that are not positions],
    [lines], [paths JPL did not answer], how many paths it asked). Each path still flying and not
    in skip, and whose plan was not made today, is asked around the Sun
    at WATCH_STEP from WATCH_BACK_DAYS
    before today, or its span's start if later, to its span's end. Its
    plan is never changed here."""
    zeroed, lines, unanswered, n = [], [], [], 0
    for f in entries:
        key = f["key"]
        plan = plans.get(key)
        if (key in skip or not flying(f, plan, today)
                or plan.get("made") == ymd(today)):
            continue        # a plan made today was checked whole today
        if progress.over():
            lines.append("  %-22s zeros watch left for the next run (the "
                         "time limit)" % key)
            continue
        start = max(datetime.date.fromisoformat(plan["span"]["start"]),
                    today - datetime.timedelta(days=WATCH_BACK_DAYS))
        end = plan["span"]["end"]
        n += 1
        try:
            rows = ask(fetch, vectors_url(f["id"], f["id_type"], "500@10",
                                          ymd(start), end, WATCH_STEP),
                       pause)
        except (Unreachable, Refused) as exc:
            unanswered.append(key)
            lines.append("  %-22s zeros watch not answered: %s; its plan "
                         "is unchanged" % (key, exc))
            continue
        bad = no_position_rows(rows)
        if bad:
            zeroed.append(key)
            lines.append(zeros_line(key, bad, rows, plan,
                                    "weekly sample(s)").replace(
                "JPL ZEROS:", "JPL ZEROS (the zeros watch, %s samples from "
                "%s):" % (WATCH_STEP, ymd(start)), 1))
    if zeroed or unanswered or lines:
        progress.say("zeros watch: %d path(s) with days that are not "
                     "positions%s" % (len(zeroed), (": " + ", ".join(zeroed))
                                      if zeroed else ""))
    return zeroed, lines, unanswered, n


def ask(fetch, url, pause):
    try:
        text = fetch(url)
    except hc.Unreachable as exc:
        raise Unreachable(str(exc))
    if pause:
        time.sleep(pause)
    try:
        return parse_vectors(text)
    except ValueError as exc:            # a number JPL printed unreadably
        raise Unreachable("JPL's answer could not be read: %s" % exc)


def ymd(d):
    return d.strftime("%Y-%m-%d")


# Asked to this day, so JPL itself names where its positions for a path
# end: the list's end_date goes stale as JPL extends or shortens a plan
# (on 2026-10-24 Juno's ran past JPL's data, New Horizons' stopped 21
# years short of it).
FAR_STOP = datetime.date(2100, 1, 1)
LIMIT = re.compile(r'No ephemeris for target "[^"]*" (prior to|after) A\.D\. '
                   r'(\d{4})-([A-Z]{3})-(\d{2})(?: (\d{2}):(\d{2}))?')
MONTHS = ("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP",
          "OCT", "NOV", "DEC")


def jpl_limit(text):
    """('prior to' | 'after', date) from JPL's refusal, or None. The limit
    is to the second; a whole day inside it is used, a day earlier for an
    end that falls in the first minutes of a day (JPL states it in UT and
    the table is asked in TDB, about a minute apart)."""
    m = LIMIT.search(text or "")
    if not m:
        return None
    day = datetime.date(int(m.group(2)), MONTHS.index(m.group(3)) + 1,
                        int(m.group(4)))
    if m.group(1) == "prior to":
        return "prior to", day + datetime.timedelta(days=1)
    early = m.group(5) is not None and int(m.group(5)) == 0 and \
        int(m.group(6)) < 5
    return "after", day - datetime.timedelta(days=1) if early else day


def path_stop(path):
    """The last day a path is asked to: the earlier of an ended
    mission's 'mission_end' and the entry's 'path_cutoff' where either is
    set, else FAR_STOP (JPL's own limits clip it further). A cutoff is
    a day the entry names where JPL's positions after it are not to be
    drawn (L-507, more voyages). Akatsuki's is 2024-04-26, the last day
    JPL's solution is fitted to tracking (Tony, 2026-11-05, evening; its
    data sheet: "Final reconstruction fit to tracking data up to
    2024-Apr-26"); JPL's prediction after 2025-07-23 stops following
    Venus on 07-31."""
    days = [path[f].date() for f in ("mission_end", "path_cutoff")
            if path.get(f)]
    return min(days) if days else FAR_STOP


def path_rows_and_span(fetch, path, pause):
    """(rows, first day, last day): the path's daily positions around the
    Sun across everything JPL has for it, from the list's start_date (the
    launch) to FAR_STOP, or to the day an ended mission ended
    ('mission_end'), clipped to the limits JPL names when it refuses.
    Raises Unreachable, or Refused with JPL's words when it refuses for
    another reason."""
    first = path["start_date"].date()
    last = path_stop(path)
    for _ in range(4):
        try:
            text = fetch(vectors_url(path["id"], path["id_type"], "500@10",
                                     ymd(first), ymd(last), COARSE_STEP))
        except hc.Unreachable as exc:
            raise Unreachable(str(exc))
        if pause:
            time.sleep(pause)
        try:
            return parse_vectors(text), first, last
        except ValueError as exc:
            raise Unreachable("JPL's answer could not be read: %s" % exc)
        except Refused as exc:
            limit = jpl_limit(text)
            if limit is None:
                raise
            if limit[0] == "after":
                last = limit[1]
            else:
                first = limit[1]
            if first >= last:
                raise Refused("JPL's limits leave no span: %s" % exc)
    raise Refused("JPL kept refusing the span after four tries")


def jd_to_calendar(jd):
    """'YYYY-MM-DD HH:MM' for a Julian date, on the same calendar as
    horizons_check.calendar_jd (which it inverts to the minute)."""
    z = math.floor(jd + 0.5)
    f = jd + 0.5 - z
    a = z
    if z >= 2299161:
        alpha = math.floor((z - 1867216.25) / 36524.25)
        a = z + 1 + alpha - math.floor(alpha / 4)
    b = a + 1524
    c = math.floor((b - 122.1) / 365.25)
    d = math.floor(365.25 * c)
    e = math.floor((b - d) / 30.6001)
    day = b - d - math.floor(30.6001 * e)
    month = e - 1 if e < 14 else e - 13
    year = c - 4716 if month > 2 else c - 4715
    minutes = int(round(f * 1440))
    if minutes == 1440:
        nd = (datetime.date(int(year), int(month), int(day))
              + datetime.timedelta(days=1))
        year, month, day, minutes = nd.year, nd.month, nd.day, 0
    return "%04d-%02d-%02d %02d:%02d" % (year, month, day,
                                         minutes // 60, minutes % 60)


# ------------------------------------------------------------- as it goes

class TimeUp(Exception):
    """The time limit passed while a path was being planned."""


class Progress(object):
    """The lines a run prints as it goes, each with the seconds since it
    began, and its time limit (None: no limit). With no out it is silent,
    which is how the suite runs it unless it is looking at the lines."""

    def __init__(self, out=None, clock=time.monotonic, limit=None):
        self.out, self.clock, self.limit = out, clock, limit
        self.t0 = clock()

    def elapsed(self):
        return self.clock() - self.t0

    def say(self, text):
        if self.out is not None:
            self.out("  [%5.0f s] %s" % (self.elapsed(), text))

    def over(self):
        return self.limit is not None and self.elapsed() > self.limit

    def check(self):
        if self.over():
            raise TimeUp("the %d-second limit passed" % self.limit)


# ------------------------------------------------------------- geometry

def ideal_step_seconds(dist_km, v_kms):
    """The orrery's curvature rule: about 30 points through a half circle
    at the passing distance and speed
    (spacecraft_encounters._calculate_encounter_resolution)."""
    return math.pi * dist_km / v_kms / 30.0


def _rel(a, b):
    """distance km, speed km/s between two rows (jd, x, y, z, vx, vy, vz)."""
    dx, dy, dz = a[1] - b[1], a[2] - b[2], a[3] - b[3]
    dv = (a[4] - b[4], a[5] - b[5], a[6] - b[6])
    return (math.sqrt(dx * dx + dy * dy + dz * dz) * AU_KM,
            math.sqrt(sum(c * c for c in dv)) * AU_KM / DAY_S)


def hill_km(body_row, primary_row, gm, gm_primary):
    """The body's Hill sphere radius in km at a moment: its distance from
    its primary times (GM / (3 GM of the primary)) ** (1/3). None for the
    Sun, the drawing's own centre, which has no Hill sphere here."""
    if gm is None or gm_primary is None or primary_row is None:
        return None
    r, _ = _rel(body_row, primary_row)
    return r * (gm / (3.0 * gm_primary)) ** (1.0 / 3.0)


def daily_series(path_rows, body_rows):
    """[(jd, dist_km, v_kms)] for each day both have a position."""
    by_jd = dict((round(r[0], 4), r) for r in body_rows)
    series = []
    for r in path_rows:
        b = by_jd.get(round(r[0], 4))
        if b is not None:
            d, v = _rel(r, b)
            series.append((r[0], d, v))
    return series


def _lower(d, v):
    """The distance less half a day's travel: as near as the true nearest
    moment can be, when the daily sample sits up to half a day off it."""
    return max(d - v * DAY_S / 2.0, 1.0)


def nearest_days(series):
    """The index of each day nearer than the days either side."""
    return [i for i in range(1, len(series) - 1)
            if series[i][1] < series[i - 1][1]
            and series[i][1] <= series[i + 1][1] and series[i][2] > 0]


def stretches(series, gate):
    """[(first, last)] index runs of days inside the body's Hill sphere,
    each day tested at the distance less half a day's travel."""
    out, start = [], None
    for i, (jd, d, v) in enumerate(series):
        hill = gate(jd)
        inside = hill is not None and _lower(d, v) <= hill
        if inside and start is None:
            start = i
        if not inside and start is not None:
            out.append((start, i - 1))
            start = None
    if start is not None:
        out.append((start, len(series) - 1))
    return out


def orbiter_rule(series, gate):
    """[(index, kind, stays)]: which nearest approaches can be events,
    by the orbiter rule (Tony's ruling of 2026-10-24, L-443).

    Around the Sun, which has no Hill sphere here, every nearest approach
    can be one, kind 'perihelion' (Parker's 42 among them). Around any
    other body, the days inside its Hill sphere fall into stretches:
      - one nearest approach in a stretch is a FLYBY, as before;
      - more than one is a CAPTURE: its first nearest approach is the
        ARRIVAL, its last before the spacecraft leaves the DEPARTURE,
        and the approaches between are not events (in the Solar System
        room the spacecraft rides with the body; the loops wait for the
        body's own room);
      - a capture that runs to the end of the days searched is an
        arrival with no departure (stays True: a landing, or the end of
        JPL's data);
      - a capture already under way on the first day searched (a plan
        made again carries its arrival) gives no new arrival."""
    days = nearest_days(series)
    if gate is None:
        return [(i, "perihelion", False) for i in days]
    out = []
    last = len(series) - 1
    for a, b in stretches(series, gate):
        inside = [i for i in days if a <= i <= b]
        if len(inside) == 1:
            out.append((inside[0], "flyby", False))
        elif len(inside) > 1:
            if a > 0:
                out.append((inside[0], "arrival", b == last))
            if b < last:
                out.append((inside[-1], "departure", False))
    return out


def candidates(path_rows, body_rows, gate=None):
    """[(jd, dist_km, v_kms, kind, stays)] at each nearest approach the
    orbiter rule lets be an event (orbiter_rule) that bends faster than
    the backbone draws, by the curvature rule. gate(jd) gives the body's
    Hill sphere radius; None for the Sun. A daily sample can sit up to
    half a day's travel from the true nearest moment, so both tests use
    the distance less half a day's travel."""
    series = daily_series(path_rows, body_rows)
    out = []
    for i, kind, stays in orbiter_rule(series, gate):
        jd, d, v = series[i]
        if ideal_step_seconds(_lower(d, v), v) < BACKBONE_STEP_SECONDS:
            out.append((jd, d, v, kind, stays))
    return out


def sun_series(body_rows):
    """[(jd, dist_km, v_kms)] of a body's own distance from the Sun, from
    its rows around the Sun (500@10)."""
    return [(r[0], math.sqrt(r[1] * r[1] + r[2] * r[2] + r[3] * r[3]) * AU_KM,
             math.sqrt(r[4] * r[4] + r[5] * r[5] + r[6] * r[6]) * AU_KM / DAY_S)
            for r in body_rows]


def capture_spans(path_rows, body_rows, gate, name):
    """[(first jd, last jd, the body's name, [jd of each of the body's own
    nearest days to the Sun])] for each CAPTURE of the path by the body:
    a stretch inside its Hill sphere holding more than one nearest
    approach (orbiter_rule)."""
    series = daily_series(path_rows, body_rows)
    days = nearest_days(series)
    own_series = sun_series(body_rows)
    own = [own_series[i][0] for i in nearest_days(own_series)]
    out = []
    for a, b in stretches(series, gate):
        if len([i for i in days if a <= i <= b]) > 1:
            out.append((series[a][0], series[b][0], name, own))
    return out


def riding_passes(near, held):
    """(kept, dropped count): the Sun's candidates, less each pass of the
    Sun made by the path's loops around a body that holds it.

    The orbiter rule (Tony's ruling of 2026-10-24) already keeps a
    capture's loops from being events: in the Solar System room the
    spacecraft rides with the body. Its passes of the Sun while captured
    are those loops seen from the Sun -- Akatsuki's, one every ten days
    or so around Venus for nine years, about 330 (L-507, more voyages,
    2026-11-05). So inside a capture a pass of the Sun is kept only where
    the body itself passes the Sun within a day: the path riding the
    body's own perihelion, as BepiColombo rides Mercury's on 2027-02-06
    (46.0 million km). A pure filter: it removes, never adds."""
    kept, dropped = [], 0
    for c in near:
        jd = c[0]
        holders = [h for h in held if h[0] <= jd <= h[1]]
        if holders and not any(abs(jd - own) <= 1.0
                               for h in holders for own in h[3]):
            dropped += 1
            continue
        kept.append(c)
    return kept, dropped


# L-533 (ESCAPADE's path): THE LOITER, Tony's ruling of 2026-11-18
# ("Approved, with one tightening"). ESCAPADE's twins rode a loop around
# the Sun-Earth L2 point for a year after launch, in what NASA calls a
# "loiter" orbit, then made one powered flyby of Earth each
# and left for Mars. A Lagrange point has no mass, so the orbiter rule
# alone cannot see it: it took the loop's near side for a flyby of Earth
# (2026-06-29 and 06-30) and the loop seen from the Sun for passes of
# the Sun (2025-12-11 and 12, and an hour after each flyby).
LOITER_BODY = "399"            # Earth: the loiters drawn are near it
LOITER_HILL_RADII = 2.0        # within twice its Hill sphere (about
                               # 3 million km)
LOITER_MIN_DAYS = 60           # for 60 days or more; ESCAPADE's are 370
                               # and 372 days, and no other planned craft
                               # stays 23 (JUICE, 22, 2024-08)
LOITER_FLYBY_DAYS = 15         # a pass inside a loiter is its flyby only
                               # when the path leaves twice the Hill
                               # sphere within this many days after it;
                               # ESCAPADE's left 11 days after each flyby
LOITER_STEP = "1d"             # the loop lies within 0.02 AU of Earth's
                               # own path, so the backbone's thinning
                               # would draw Earth's orbit in its place
LAGRANGE_POINTS = (("SEMB-L1", "31"), ("SEMB-L2", "32"))   # JPL's ids,
                               # the Sun and the Earth-Moon barycentre's


def loiter_stretches(series, gate):
    """[(first, last)] index runs of LOITER_MIN_DAYS days or more in which
    the path stays within LOITER_HILL_RADII of the body's Hill sphere
    radius, each day tested at the distance less half a day's travel, as
    stretches tests the Hill sphere itself."""
    def wide(jd):
        hill = gate(jd)
        return None if hill is None else LOITER_HILL_RADII * hill
    return [(a, b) for a, b in stretches(series, wide)
            if b - a + 1 >= LOITER_MIN_DAYS]


def loiter_keeps(near, loiters):
    """(kept, dropped count): the body's candidates, less the loops of a
    loiter. loiters is [(first jd, last jd, ended)], the last jd the last
    day the path stays within twice the body's Hill sphere.

    Inside a loiter the path rides with the body, as in a capture, so its
    nearest approaches are its loops and not events. One is the loiter's
    FLYBY only where the path left within LOITER_FLYBY_DAYS after it
    (Tony's tightening of 2026-11-18: "A craft that leaves L2 gently must
    not get a loop pass printed as a flyby"); a loiter still running at
    the end of the days searched has none. A pure filter, as
    riding_passes is."""
    kept, dropped = [], 0
    for c in near:
        jd = c[0]
        inside = [s for s in loiters if s[0] <= jd <= s[1]]
        if inside and not any(s[2] and s[1] - jd <= LOITER_FLYBY_DAYS
                              for s in inside):
            dropped += 1
            continue
        kept.append(c)
    return kept, dropped


def lagrange_nearer(per_point):
    """(index, days nearer) of the point the path is nearer on most of the
    days, from [(name, id, series)], each series daily_series of the path
    against that point."""
    by = [dict((round(s[0], 4), s[1]) for s in p[2]) for p in per_point]
    counts = [0] * len(per_point)
    for jd in by[0]:
        ds = [m.get(jd) for m in by]
        if None in ds:
            continue
        counts[ds.index(min(ds))] += 1
    k = counts.index(max(counts))
    return k, counts[k]


def first_position(fetch, path, first_day, pause):
    """jd (TDB) of JPL's first position for the path, or None where JPL has
    positions before first_day (the plan's first whole day), so the path's
    first day is not where JPL's data begins. Asked for the day before,
    JPL refuses, naming its first moment to the minute in UT ("prior to
    A.D. 2025-NOV-13 21:31"); the path is then asked each minute for an
    hour from three minutes after it, which clears the minute or so TDB
    runs ahead of UT, and the first row is the first position. L-533:
    a loiter that begins on the path's first day begins at launch, and
    the box says so ("From its launch on 13 November 2025"; Tony,
    2026-11-18: "the launch day read from JPL's first position, never
    typed")."""
    day_before = first_day - datetime.timedelta(days=1)
    try:
        text = fetch(vectors_url(path["id"], path["id_type"], "500@10",
                                 ymd(day_before), ymd(first_day), "1h"))
    except hc.Unreachable as exc:
        raise Unreachable(str(exc))
    if pause:
        time.sleep(pause)
    try:
        parse_vectors(text)
        return None                 # JPL has positions before first_day
    except Refused:
        pass
    m = LIMIT.search(text)
    if not m or m.group(1) != "prior to" or m.group(5) is None:
        return None
    moment = datetime.datetime(int(m.group(2)), MONTHS.index(m.group(3)) + 1,
                               int(m.group(4)), int(m.group(5)),
                               int(m.group(6))) + datetime.timedelta(minutes=3)
    stop = moment + datetime.timedelta(hours=1)
    rows = ask(fetch, vectors_url(path["id"], path["id_type"], "500@10",
                                  moment.strftime("%Y-%m-%d %H:%M"),
                                  stop.strftime("%Y-%m-%d %H:%M"), "1m"),
               pause)
    return rows[0][0] if rows else None


def loiter_event(fetch, path_rows, first, end, left, ended, pause,
                 launch=None):
    """The event of a loiter from the jd first to the jd end: its flyby's
    minute where it has one (Tony, 2026-11-18: "the loiter ends at its
    flyby"), else left, the last day the path stays within twice the
    body's Hill sphere. Named for the Lagrange point it is nearer on most
    of its days, asked of JPL daily over them. Its closest is its nearest
    day to that point, daily and not refined; its window is its own days,
    drawn at LOITER_STEP. 'left' is kept for the next plan, which judges
    passes inside the loiter by it (loiter_keeps, riding_passes). launch
    is the jd of JPL's first position where the loiter begins on the
    path's first day (first_position), served as 'launch'; None else."""
    w0, w1 = jd_to_calendar(first), jd_to_calendar(end)
    per = []
    for name, ident in LAGRANGE_POINTS:
        try:
            got = ask(fetch, vectors_url(ident, None, "500@10", w0, w1,
                                         LOITER_STEP), pause)
        except Refused as exc:
            raise Unreachable("JPL gave no positions for %s from %s to %s "
                              "(%s)" % (name, w0, w1, exc))
        per.append((name, ident, daily_series(path_rows, got)))
    k, nearer = lagrange_nearer(per)
    name, ident, near = per[k]
    lo = min(near, key=lambda s: s[1])
    return {"body": name, "body_id": ident, "kind": "loiter",
            "stays": not ended, "start": w0, "end": w1,
            "left": jd_to_calendar(left),
            "launch": None if launch is None else jd_to_calendar(launch),
            "days": len(near), "nearer_days": nearer,
            "closest": jd_to_calendar(lo[0]), "jd": round(lo[0], 6),
            "dist_km": round(lo[1], 1), "v_kms": round(lo[2], 3),
            "ideal_step_s": None, "hill_km": None,
            "window": [w0, w1], "step": LOITER_STEP}


def refine(fetch, path, body, jd, pause):
    """(jd, dist_km, v_kms) at the nearest minute, in the two passes."""
    def rows(start_jd, stop_jd, step):
        start, stop = jd_to_calendar(start_jd), jd_to_calendar(stop_jd)
        if body[1] == "major":
            got = ask(fetch, vectors_url(path["id"], path["id_type"],
                                         "500@" + body[2], start, stop, step),
                      pause)
            zero = (0.0,) * 6
            return [(r[0], _rel(r, (r[0],) + zero)) for r in got]
        a = ask(fetch, vectors_url(path["id"], path["id_type"], "500@10",
                                   start, stop, step), pause)
        b = dict((round(r[0], 6), r) for r in ask(
            fetch, vectors_url(body[2], body[3], "500@10", start, stop, step),
            pause))
        return [(r[0], _rel(r, b[round(r[0], 6)])) for r in a
                if round(r[0], 6) in b]

    days, step = PASS_ONE
    one = rows(jd - days, jd + days, step)
    best = min(one, key=lambda t: t[1][0])
    minutes, step = PASS_TWO
    two = rows(best[0] - minutes / 1440.0, best[0] + minutes / 1440.0, step)
    best = min(two, key=lambda t: t[1][0])
    return best[0], best[1][0], best[1][1]


def window_and_step(jd, dist_km, v_kms):
    """(start, end, step) by spacecraft_encounters' own rule. Its steps
    stop at six hours; where the ideal step is a day or more, the step is
    whole days, never more than the ideal."""
    from spacecraft_encounters import _calculate_encounter_resolution
    enc = {"dist_km": dist_km, "v_kms": v_kms,
           "date": jd_to_calendar(jd)}
    res = _calculate_encounter_resolution(enc)
    if res is None:
        raise ValueError("the encounter rule gave no window")
    ideal = ideal_step_seconds(dist_km, v_kms)
    step = res["fetch_step"]           # the orrery's steps, up to 6h
    if ideal >= DAY_S:
        step = "%dd" % int(ideal // DAY_S)
    return (res["start_dt"].strftime("%Y-%m-%d %H:%M"),
            res["end_dt"].strftime("%Y-%m-%d %H:%M"), step)


# ------------------------------------------------------------- planning

def plan_inputs(path, bodies):
    # The day the path is asked from, and not a typed end: JPL names where
    # a path ends, and since L-476 (2026-11-03) a planned entry carries no
    # end_date (typed_ends).
    inputs = {"rule": RULE, "id": path["id"], "id_type": path.get("id_type"),
              "start": ymd(path["start_date"]),
              "searched": [b[2] for b in bodies]}
    # Only where it is set, so the plans of missions still flying keep
    # their fingerprint and are not made again (L-507).
    if path.get("mission_end"):
        inputs["mission_end"] = ymd(path["mission_end"])
    # L-507, more voyages: likewise a cutoff, only where it is set.
    if path.get("path_cutoff"):
        inputs["path_cutoff"] = ymd(path["path_cutoff"])
    return inputs


def typed_ends(entries, solutions=None):
    """[name] of every path this module plans (a keyed spacecraft, or a
    comet on an open path) whose entry carries a typed 'end_date'. Its
    span is its plan's (path_drawing.entry_span), so a typed end is a
    second copy that goes stale against JPL (L-476); test_path_plan.py
    fails on any."""
    return [f["name"] for f in entries
            if (is_spacecraft(f) or is_comet_path(f, solutions))
            and "end_date" in f]


def inputs_sha256(inputs):
    return hashlib.sha256(json.dumps(inputs, sort_keys=True)
                          .encode("ascii")).hexdigest()


def due(previous, inputs, today):
    """(due, why) for one path."""
    if previous is None:
        return True, "never planned"
    if previous.get("inputs_sha256") != inputs_sha256(inputs):
        return True, "what it was made from changed"
    made = datetime.date.fromisoformat(previous["made"])
    if (today - made).days >= CADENCE_DAYS:
        return True, "made %s, %d days ago" % (previous["made"],
                                               (today - made).days)
    return False, "made %s" % previous["made"]


def search_start(path, previous, inputs, today, start=None, end=None):
    """(first day to search, events carried from the previous plan),
    within the span JPL gave (start, end; the previous plan's span when
    none is given yet)."""
    if start is None:
        span = (previous or {}).get("span") or {}
        start = (datetime.date.fromisoformat(span["start"]) if span
                 else path["start_date"].date())
        end = (datetime.date.fromisoformat(span["end"]) if span
               else path_stop(path))
    if (previous is None
            or previous.get("inputs_sha256") != inputs_sha256(inputs)):
        return start, []
    cut = today - datetime.timedelta(days=KEEP_PAST_DAYS)
    # L-533: a loiter is carried once the path has left it before the cut
    # (its 'left' day); one not yet over is looked for again whole, from
    # its first day, so it is never found again as a shorter one.
    carried = [e for e in previous.get("events", [])
               if ((e.get("left") or e["end"]) if e.get("kind") == "loiter"
                   else e["closest"])[:10] < ymd(cut)]
    begin = max(start, cut - datetime.timedelta(days=OVERLAP_DAYS))
    for e in previous.get("events", []):
        if e.get("kind") == "loiter" and e not in carried:
            begin = min(begin, max(start, datetime.date.fromisoformat(
                e["start"][:10]) - datetime.timedelta(days=OVERLAP_DAYS)))
    # A path that ended before the cut has nothing left to look at: its
    # events are all carried and nothing is asked.
    return (min(begin, end), carried)


class BodyRows(object):
    """Each searched body's daily positions around the Sun, fetched once
    across every due path's span and shared. A body JPL gives nothing
    for is named once and left out, and never stops the run."""

    def __init__(self, fetch, first, last, pause, progress=None):
        self.fetch, self.pause = fetch, pause
        self.first, self.last = ymd(first), ymd(last)
        self.rows, self.refused, self.gms = {}, {}, {}
        self.progress = progress or Progress()

    def gm(self, body):
        """JPL's GM for the body, read once from its sheet; None (and the
        body named) where the sheet gives none."""
        k = body[2]
        if k not in self.gms:
            try:
                text = self.fetch(sheet_url(body[2], body[3]))
            except hc.Unreachable as exc:
                raise Unreachable(str(exc))
            if self.pause:
                time.sleep(self.pause)
            self.gms[k] = parse_gm(text)
            if self.gms[k] is None and k != "10":
                self.refused[k] = ("%s: its JPL data sheet gives no GM, so "
                                   "it has no Hill sphere to pass inside"
                                   % body[0])
                self.progress.say("%s: data sheet read; no GM, so not "
                                  "searched" % body[0])
            else:
                self.progress.say("%s: data sheet read; GM found"
                                  % body[0])
        return self.gms[k]

    def get(self, body):
        k = body[2]
        if k in self.refused:
            return None
        if body[2] != "10":
            self.gm(body)
            if k in self.refused:
                return None
        if k not in self.rows:
            self.progress.say("%s: asking JPL for its daily positions, %s "
                              "to %s" % (body[0], self.first, self.last))
            try:
                self.rows[k] = ask(self.fetch, vectors_url(
                    body[2], body[3], "500@10", self.first, self.last,
                    COARSE_STEP), self.pause)
            except Refused as exc:
                self.refused[k] = "%s: %s" % (body[0], exc)
                self.progress.say("%s: JPL gave no positions; not searched"
                                  % body[0])
                return None
            self.progress.say("%s: %d days received" % (body[0],
                                                         len(self.rows[k])))
        return self.rows[k]


def make_plan(fetch, path, bodies, today, rows, previous=None, pause=0.0,
              found=None, progress=None):
    """One path's plan. found is (rows, start, end) from
    path_rows_and_span, or None for a path with nothing left to search.
    Raises Unreachable, and TimeUp when the progress's limit passes before
    a near approach is looked at closely."""
    progress = progress or Progress()
    inputs = plan_inputs(path, bodies)
    if found is None:
        span = previous["span"]
        start = datetime.date.fromisoformat(span["start"])
        end = datetime.date.fromisoformat(span["end"])
    else:
        all_rows, start, end = found
    begin, carried = search_start(path, previous, inputs, today, start, end)
    if found is None or begin >= end:
        return {"name": path["name"], "horizons_id": path["id"],
                "id_type": path.get("id_type"), "kind": "spacecraft",
                "made": ymd(today), "inputs_sha256": inputs_sha256(inputs),
                "span": {"start": ymd(start), "end": ymd(end)},
                "backbone": {"step": BACKBONE_STEP,
                             "thin_tol_au": THIN_TOL_AU},
                "events": list(carried), "carried": len(carried),
                "searched_from": ymd(end),
                "searched": list(previous.get("searched", []))}
    begin_jd = hc.calendar_jd(ymd(begin))
    path_rows = [r for r in all_rows if r[0] >= begin_jd - 1e-6]
    events = list(carried)
    searched = []
    sun = ("Sun", "major", "10", None)

    def gate_for(body):
        """The body's Hill-sphere gate, or None for the Sun."""
        if body[2] == "10":
            return None
        prim = next((b for b in bodies
                     if b[2] == PRIMARY.get(body[2], "10")), sun)
        prim_rows = rows.get(prim) if prim[2] != "10" else None
        gm_b, gm_p = rows.gm(body), rows.gm(prim)
        at = dict((round(r[0], 4), r) for r in rows.get(body))
        pat = (dict((round(r[0], 4), r) for r in prim_rows)
               if prim_rows else None)

        def gate(jd, at=at, pat=pat, gm_b=gm_b, gm_p=gm_p):
            b = at.get(round(jd, 4))
            p = (pat.get(round(jd, 4)) if pat is not None
                 else (jd,) + (0.0,) * 6)
            if b is None or p is None:
                return 0.0
            return hill_km(b, p, gm_b, gm_p)
        return gate

    # L-507, more voyages: the captures, found before the Sun's passes are
    # judged (riding_passes).
    held = []
    for body in bodies:
        if body[2] == "10" or rows.get(body) is None:
            continue
        held.extend(capture_spans(path_rows, rows.get(body),
                                  gate_for(body), body[0]))
    # L-533: the loiters, carried and found, before Earth's passes and the
    # Sun's are judged (loiter_keeps, riding_passes).
    loiters = [(hc.calendar_jd(e["start"]),
                hc.calendar_jd(e.get("left") or e["end"]),
                not e.get("stays")) for e in carried
               if e.get("kind") == "loiter"]
    home = next((b for b in bodies if b[2] == LOITER_BODY), None)
    pending = []        # the loiters found, made once their flyby is known
    if home is not None and rows.get(home) is not None:
        series = daily_series(path_rows, rows.get(home))
        for a, b in loiter_stretches(series, gate_for(home)):
            ended = b < len(series) - 1
            loiters.append((series[a][0], series[b][0], ended))
            if a == 0 and begin > start:
                continue        # under way on the first day searched:
                                # the previous plan carries it
            pending.append(loiters[-1])
        own_series = sun_series(rows.get(home))
        own = [own_series[i][0] for i in nearest_days(own_series)]
        held.extend((s[0], s[1], home[0], own) for s in loiters)
    for body in bodies:
        body_rows = rows.get(body)
        if body_rows is None:
            continue
        searched.append(body[0])
        gate = gate_for(body)
        near = candidates(path_rows, body_rows, gate)
        if body is home and loiters:
            near, looped = loiter_keeps(near, loiters)
            if looped:
                progress.say("%s: %d nearest approach(es) to %s inside its "
                             "loiter are its loops, not events (the loiter "
                             "rule)" % (path["name"], looped, body[0]))
        if gate is None and held:
            near, dropped = riding_passes(near, held)
            if dropped:
                progress.say("%s: %d pass(es) of the Sun made by its loops "
                             "around %s, not events (the orbiter rule)"
                             % (path["name"], dropped,
                                " and ".join(sorted(set(h[2] for h in held)))))
        if near:
            progress.say("%s: %d near approach(es) to %s to look at closely"
                         % (path["name"], len(near), body[0]))
        for jd, _, _, kind, stays in near:
            progress.check()
            try:
                fjd, d, v = refine(fetch, path, body, jd, pause)
            except Refused as exc:
                raise Unreachable("JPL gave no positions around %s near %s "
                                  "(%s)" % (body[0], jd_to_calendar(jd), exc))
            if any(e["body"] == body[0] and abs(e["jd"] - fjd) < 1.0
                   for e in events):
                continue
            ideal = ideal_step_seconds(d, v)
            if ideal >= BACKBONE_STEP_SECONDS:
                continue
            hill = gate(jd) if gate else None
            if hill is not None and d > hill:
                continue
            w0, w1, step = window_and_step(fjd, d, v)
            events.append({"body": body[0], "body_id": body[2],
                           "kind": kind, "stays": stays,
                           "closest": jd_to_calendar(fjd),
                           "jd": round(fjd, 6), "dist_km": round(d, 1),
                           "v_kms": round(v, 3),
                           "ideal_step_s": round(ideal, 1),
                           "hill_km": None if hill is None else round(hill),
                           "window": [w0, w1], "step": step})
            progress.say("%s: %s of %s, %s TDB, %s km, %.3f km/s"
                         % (path["name"], WORD[kind], body[0],
                            jd_to_calendar(fjd), "{:,.0f}".format(d), v))
    # L-533: each loiter found ends at its flyby, where it has one.
    for first, left, ended in pending:
        progress.check()
        flybys = [e["jd"] for e in events if e["body"] == home[0]
                  and e["kind"] == "flyby" and first <= e["jd"] <= left + 1.0]
        # L-533: a loiter from the path's first day, on a plan made from
        # the start, begins at launch: JPL's first position.
        launch = (first_position(fetch, path, start, pause)
                  if begin == start and abs(first - path_rows[0][0]) < 1e-6
                  else None)
        ev = loiter_event(fetch, path_rows, first,
                          max(flybys) if flybys else left, left, ended, pause,
                          launch)
        events.append(ev)
        progress.say("%s: loiter at %s, %s to %s, %d days, nearer it than "
                     "the other point on %d; nearest %s TDB, %s km"
                     % (path["name"], ev["body"], ev["start"][:10],
                        ev["end"], ev["days"], ev["nearer_days"],
                        ev["closest"], "{:,.0f}".format(ev["dist_km"])))
    events.sort(key=lambda e: e["jd"])
    return {"name": path["name"], "horizons_id": path["id"],
            "id_type": path.get("id_type"), "kind": "spacecraft",
            "made": ymd(today), "inputs_sha256": inputs_sha256(inputs),
            "span": {"start": ymd(start), "end": ymd(end)},
            "backbone": {"step": BACKBONE_STEP, "thin_tol_au": THIN_TOL_AU},
            "events": events, "carried": len(carried),
            "searched_from": ymd(begin), "searched": searched}


# ------------------------------------------------------------- comets

# The span ruling of 2026-10-24 (documentation/COORD_L443_comet_span_
# ruling_20261024.md): "On the comet window, yes but within the JPL served
# window which may be less." A comet's path runs from a year before its
# perihelion to a year after today, both ends clipped to JPL's data. The
# two margins are drawing choices, and the website's words say so.
COMET_BEFORE_PERIHELION_DAYS = 365
COMET_AFTER_TODAY_DAYS = 365
# How far either side of the record's own TP the first ask reaches, so
# the perihelion found in JPL's positions lies inside it.
COMET_TP_SLACK_DAYS = 3
# The rule a comet's plan was made by, among its inputs.
COMET_RULE = 1

# A small body's data sheet prints its time of perihelion as a Julian date
# ("TP= 2460956.9397878055", C/2025 K1's record, 2026-10-24) or as a
# calendar day with its fraction ("TP= 2007-Jan-12.7988436329", McNaught's,
# read 2026-10-26).
TP = re.compile(r"\bTP=\s*(\d{4}-[A-Za-z]{3}-\d{1,2}(?:\.\d*)?|"
                r"\d+\.\d*)")


def parse_tp(text):
    """JPL's time of perihelion from a small body's data sheet, as a
    Julian date, or None where it gives none. Raises Unreachable when the
    answer is not JPL's. It only says where to look: the perihelion
    itself is found in JPL's positions."""
    if "API VERSION" not in text:
        raise Unreachable("the answer is not one of JPL's")
    m = TP.search(text)
    if not m:
        return None
    s = m.group(1)
    if "-" not in s:
        return float(s)
    y, mon, day = s.split("-")
    month = MONTHS.index(mon.upper()) + 1
    whole = int(float(day))
    return (hc.calendar_jd("%04d-%02d-%02d" % (int(y), month, whole))
            + float(day) - whole)


def jd_day(jd):
    """The calendar day a Julian date falls on."""
    return datetime.date.fromisoformat(jd_to_calendar(jd)[:10])


def comet_inputs(path):
    return {"rule": COMET_RULE, "id": path["id"],
            "id_type": path.get("id_type"),
            "span_rule": [COMET_BEFORE_PERIHELION_DAYS,
                          COMET_AFTER_TODAY_DAYS],
            "searched": ["10"]}


def comet_rows_and_span(fetch, path, today, pause):
    """(rows, first day, last day, tp_jd): the comet's daily positions
    around the Sun from a year (and COMET_TP_SLACK_DAYS) before its
    record's TP to a year after today, clipped to the limits JPL names
    when it refuses. Raises Unreachable, or Refused."""
    try:
        sheet = fetch(sheet_url(path["id"], path.get("id_type")))
    except hc.Unreachable as exc:
        raise Unreachable(str(exc))
    if pause:
        time.sleep(pause)
    tp = parse_tp(sheet)
    if tp is None:
        raise Refused("its JPL data sheet gives no time of perihelion (TP)")
    tp_day = jd_day(tp)
    if tp_day > today + datetime.timedelta(days=COMET_AFTER_TODAY_DAYS):
        raise Refused("its perihelion, %s, is more than a year after today, "
                      "past the end of what is drawn" % ymd(tp_day))
    first = tp_day - datetime.timedelta(
        days=COMET_BEFORE_PERIHELION_DAYS + COMET_TP_SLACK_DAYS)
    last = today + datetime.timedelta(days=COMET_AFTER_TODAY_DAYS)
    for _ in range(4):
        try:
            text = fetch(vectors_url(path["id"], path.get("id_type"),
                                     "500@10", ymd(first), ymd(last),
                                     COARSE_STEP))
        except hc.Unreachable as exc:
            raise Unreachable(str(exc))
        if pause:
            time.sleep(pause)
        try:
            return parse_vectors(text), first, last, tp
        except ValueError as exc:
            raise Unreachable("JPL's answer could not be read: %s" % exc)
        except Refused as exc:
            limit = jpl_limit(text)
            if limit is None:
                raise
            if limit[0] == "after":
                last = limit[1]
            else:
                first = limit[1]
            if first >= last:
                raise Refused("JPL's limits leave no span: %s" % exc)
    raise Refused("JPL kept refusing the span after four tries")


def make_comet_plan(fetch, path, today, found, pause=0.0, progress=None):
    """One comet's plan: its perihelion, the nearest day to the Sun in
    JPL's daily positions, found to the minute by the two passes, is its
    one event, with the window and step of the encounter rule; its span
    runs from a year before that perihelion to a year after today, inside
    JPL's data. Raises Unreachable, Refused, and TimeUp."""
    progress = progress or Progress()
    rows, first, last, tp = found
    origin = [(r[0],) + (0.0,) * 6 for r in rows]
    series = daily_series(rows, origin)
    days = nearest_days(series)
    if not days:
        raise Refused("its perihelion is not inside JPL's data, %s to %s"
                      % (ymd(first), ymd(last)))
    i = min(days, key=lambda k: series[k][1])
    progress.check()
    sun = ("Sun", "major", "10", None)
    try:
        fjd, d, v = refine(fetch, path, sun, series[i][0], pause)
    except Refused as exc:
        raise Unreachable("JPL gave no positions around its perihelion near "
                          "%s (%s)" % (jd_to_calendar(series[i][0]), exc))
    peri = jd_day(fjd)
    start = max(first, peri - datetime.timedelta(
        days=COMET_BEFORE_PERIHELION_DAYS))
    end = min(last, today + datetime.timedelta(days=COMET_AFTER_TODAY_DAYS))
    w0, w1, step = window_and_step(fjd, d, v)
    event = {"body": "Sun", "body_id": "10", "kind": "perihelion",
             "stays": False, "closest": jd_to_calendar(fjd),
             "jd": round(fjd, 6), "dist_km": round(d, 1),
             "v_kms": round(v, 3),
             "ideal_step_s": round(ideal_step_seconds(d, v), 1),
             "hill_km": None, "window": [w0, w1], "step": step}
    progress.say("%s: perihelion %s TDB, %s km from the Sun, %.3f km/s"
                 % (path["name"], jd_to_calendar(fjd),
                    "{:,.0f}".format(d), v))
    return {"name": path["name"], "horizons_id": path["id"],
            "id_type": path.get("id_type"), "kind": "comet",
            "made": ymd(today),
            "inputs_sha256": inputs_sha256(comet_inputs(path)),
            "span": {"start": ymd(start), "end": ymd(end)},
            "span_rule": {"before_perihelion_days":
                          COMET_BEFORE_PERIHELION_DAYS,
                          "after_today_days": COMET_AFTER_TODAY_DAYS,
                          "clipped_to_jpl": [start == first and start
                                             > peri - datetime.timedelta(
                                                 days=COMET_BEFORE_PERIHELION_DAYS),
                                             end == last and end < today
                                             + datetime.timedelta(
                                                 days=COMET_AFTER_TODAY_DAYS)]},
            "tp_jd": round(tp, 6),
            "backbone": {"step": BACKBONE_STEP, "thin_tol_au": THIN_TOL_AU},
            "events": [event], "carried": 0, "searched_from": ymd(first),
            "searched": ["Sun"]}


def kind_label(event):
    """The run's word for an event's kind; a plan made by rule 1 has
    none."""
    kind = event.get("kind")
    if kind is None:
        return ""
    if kind == "arrival" and event.get("stays"):
        return "arrival (stays to the end of JPL's data)"
    if kind == "loiter":                                    # L-533
        return "loiter, %s to %s, %d days%s" % (
            event["start"][:10], event["end"][:10], event["days"],
            " (still there at the end of JPL's data)"
            if event.get("stays") else "")
    return WORD.get(kind, kind)


def render(plans):
    return json.dumps(plans, indent=1, sort_keys=True) + "\n"


def write_plans(path_file, plans):
    """Write the plans file when its content changes; returns the dict
    written."""
    out = {"schema": SCHEMA, "cadence_days": CADENCE_DAYS,
           "backbone": {"step": BACKBONE_STEP, "thin_tol_au": THIN_TOL_AU},
           "plans": plans}
    content = render(out)
    os.makedirs(os.path.dirname(path_file), exist_ok=True)
    before = None
    if os.path.exists(path_file):
        with open(path_file, "rb") as handle:
            before = handle.read().replace(b"\r\n", b"\n")
    if before != content.encode("utf-8"):
        with open(path_file, "w", encoding="utf-8", newline="") as handle:
            handle.write(content)
    return out


def run(root, fetch, today, check_all=False, pause=PAUSE_SECONDS,
        progress=None):
    """(verdict, lines, plans). Writes data/path_plans.json when it changes,
    after each plan is made and at the end. progress prints as it goes and
    holds the time limit (Progress; silent and unlimited when None)."""
    progress = progress or Progress()
    with open(os.path.join(root, SOURCE), "r", encoding="utf-8") as handle:
        entries = keyed_entries(handle.read())
    paths = [f for f in entries if is_spacecraft(f)]
    # L-510: which comets are paths is their database e's; a keyed small
    # body with none stops the run by name, and every plan is kept.
    solutions = path_or_orbit.load_solutions(root)
    try:
        comets = [f for f in entries if is_comet_path(f, solutions)]
    except path_or_orbit.NoSolution as exc:
        return ("PATH PLAN: FAIL -- %s; nothing asked, every plan kept"
                % exc, ["  FAILED %s" % exc], None)
    bodies = searched_bodies(entries, solutions)
    path_file = os.path.join(root, PLANS)
    old = {}
    if os.path.exists(path_file):
        with open(path_file, "r", encoding="utf-8") as handle:
            old = json.load(handle)
    plans = dict(old.get("plans") or {})
    lines, asked, unreachable, not_planned = [], [], [], []
    for gone in sorted(set(plans) - set(f["key"] for f in paths + comets)):
        del plans[gone]
        lines.append("  %-22s removed: no longer a served path" % gone)
    todo = []
    for f in paths:
        key = f["key"]
        if not f.get("start_date"):
            not_planned.append(key)
            lines.append("  %-22s NOT PLANNED: the entry has no start_date"
                         % key)
            continue
        inputs = plan_inputs(f, bodies)
        is_due, why = due(plans.get(key), inputs, today)
        if is_due or check_all:
            todo.append((f, why if is_due else "asked with --all"))
        else:
            lines.append("  %-22s current (%s), %d events"
                         % (key, why, len(plans[key]["events"])))
    comets_todo = []
    for f in comets:
        key = f["key"]
        is_due, why = due(plans.get(key), comet_inputs(f), today)
        if is_due or check_all:
            comets_todo.append((f, why if is_due else "asked with --all"))
        else:
            lines.append("  %-22s current (%s), its perihelion %s"
                         % (key, why, plans[key]["events"][0]["closest"]
                            if plans[key].get("events") else "not found"))
    every = todo + comets_todo
    progress.say("started %s: %d path(s) listed, %d due%s"
                 % (utc_clock.utc_now().strftime("%H:%M:%S UTC"),
                    len(paths) + len(comets), len(every),
                    (" (%s); asking JPL for each one's span first"
                     % ", ".join(f["name"] for f, _ in every)) if every
                    else "; JPL is not asked"))
    found, firsts, lasts, left = {}, [], [], []
    zeroed = []    # L-582: paths whose answer held days that are not positions
    for f, why in todo:
        key, prev = f["key"], plans.get(f["key"])
        if progress.over():
            left.append(key)
            continue
        inputs = plan_inputs(f, bodies)
        if (prev is not None and prev.get("inputs_sha256")
                == inputs_sha256(inputs)
                and search_start(f, prev, inputs, today)[0]
                >= datetime.date.fromisoformat(prev["span"]["end"])):
            found[key] = None              # ended: nothing left to ask
            continue
        if unreachable:
            continue
        try:
            got = path_rows_and_span(fetch, f, pause)
        except Unreachable as exc:
            unreachable.append("%s (%s)" % (key, exc))
            continue
        except Refused as exc:
            not_planned.append(key)
            lines.append("  %-22s NOT PLANNED: JPL refused its positions: "
                         "%s" % (key, exc))
            continue
        bad = no_position_rows(got[0])      # L-582
        if bad:
            zeroed.append(key)
            lines.append(zeros_line(key, bad, got[0], prev))
            progress.say("%s: JPL gave no position for %d day(s); its "
                         "previous plan is kept" % (f["name"], len(bad)))
            continue
        found[key] = got
        progress.say("%s: JPL has positions from %s to %s"
                     % (f["name"], ymd(got[1]), ymd(got[2])))
        firsts.append(search_start(f, prev, inputs, today, got[1], got[2])[0])
        lasts.append(got[2])
    rows = (BodyRows(fetch, min(firsts), max(lasts), pause, progress)
            if firsts else None)
    for f, why in todo:
        key = f["key"]
        if key in not_planned or key in zeroed:
            continue
        if key in left or (progress.over() and found.get(key) is not None):
            if key not in left:
                left.append(key)
            lines.append("  %-22s left for the next run (the time limit); "
                         "its previous plan is kept" % key)
            continue
        if any(u.startswith(key + " (") for u in unreachable):
            lines.append("  %-22s UNREACHABLE; its previous plan is kept"
                         % key)
            continue
        if key not in found or (unreachable and found[key] is not None):
            lines.append("  %-22s not asked: JPL was unreachable earlier "
                         "this run; its previous plan is kept" % key)
            continue
        try:
            plan = make_plan(fetch, f, bodies, today, rows, plans.get(key),
                             pause, found[key], progress)
        except Unreachable as exc:
            unreachable.append("%s (%s)" % (key, exc))
            lines.append("  %-22s UNREACHABLE: %s; its previous plan is "
                         "kept" % (key, exc))
            continue
        except TimeUp:
            left.append(key)
            progress.say("%s: the time limit passed while it was being "
                         "looked at; left for the next run" % f["name"])
            lines.append("  %-22s left for the next run (the time limit); "
                         "its previous plan is kept" % key)
            continue
        plans[key] = plan
        asked.append(key)
        write_plans(path_file, plans)
        progress.say("%s: planned, %d event(s); saved" % (
            f["name"], len(plan["events"])))
        lines.append("  %-22s planned (%s): %d events, %d carried, "
                     "searched from %s" % (key, why, len(plan["events"]),
                                           plan["carried"],
                                           plan["searched_from"]))
        for e in plan["events"]:
            lines.append("      %s TDB  %-14s %13.0f km  %8.3f km/s  "
                         "step %-4s %s" % (
                             e["closest"], e["body"], e["dist_km"],
                             e["v_kms"], e["step"], kind_label(e)))
    for f, why in comets_todo:
        key = f["key"]
        if progress.over():
            left.append(key)
            lines.append("  %-22s left for the next run (the time limit); "
                         "its previous plan is kept" % key)
            continue
        if unreachable:
            lines.append("  %-22s not asked: JPL was unreachable earlier "
                         "this run; its previous plan is kept" % key)
            continue
        try:
            got = comet_rows_and_span(fetch, f, today, pause)
            progress.say("%s: JPL has positions from %s to %s"
                         % (f["name"], ymd(got[1]), ymd(got[2])))
            bad = no_position_rows(got[0])      # L-582
            if bad:
                zeroed.append(key)
                lines.append(zeros_line(key, bad, got[0], plans.get(key)))
                continue
            plan = make_comet_plan(fetch, f, today, got, pause, progress)
        except Unreachable as exc:
            unreachable.append("%s (%s)" % (key, exc))
            lines.append("  %-22s UNREACHABLE: %s; its previous plan is "
                         "kept" % (key, exc))
            continue
        except Refused as exc:
            not_planned.append(key)
            lines.append("  %-22s NOT PLANNED: %s" % (key, exc))
            continue
        except TimeUp:
            left.append(key)
            lines.append("  %-22s left for the next run (the time limit); "
                         "its previous plan is kept" % key)
            continue
        plans[key] = plan
        asked.append(key)
        write_plans(path_file, plans)
        progress.say("%s: planned; saved" % f["name"])
        e = plan["events"][0]
        lines.append("  %-22s planned (%s): span %s to %s, perihelion %s "
                     "TDB, %.0f km, %.3f km/s, step %s"
                     % (key, why, plan["span"]["start"], plan["span"]["end"],
                        e["closest"], e["dist_km"], e["v_kms"], e["step"]))
    if rows is not None and rows.refused:
        lines.append("  Not searched: "
                     + "; ".join(sorted(rows.refused.values())))
    # L-582: the zeros watch, for every path still flying that this run did
    # not ask; nothing is asked while JPL is unreachable.
    watched, n_watched = [], 0
    if not unreachable:
        asked_now = set(k for k, v in found.items() if v is not None)
        asked_now.update(zeroed, not_planned, asked, left)
        more, said, watched, n_watched = watch_zeros(
            fetch, paths + comets, plans, today, asked_now, pause, progress)
        zeroed.extend(more)
        lines.extend(said)
    out = write_plans(path_file, plans)
    names = ", ".join("%s %d" % (k, len(plans[k]["events"]))
                      for k in sorted(plans)) or "none"
    tail = (" Not planned: %s." % ", ".join(not_planned)) if not_planned \
        else ""
    if left:
        tail += (" Left for the next run (the %d-minute limit): %s."
                 % (progress.limit // 60, ", ".join(left)))
    if zeroed:      # L-582: named in the night's title, not red
        tail += (" JPL ZEROS (%s): JPL gave days that are not positions; "
                 "each previous plan kept as it was." % ", ".join(zeroed))
    if n_watched:
        tail += (" Zeros watch: %d path(s) still flying asked, every %s "
                 "from %d days back to its span's end." % (
                     n_watched, WATCH_STEP, WATCH_BACK_DAYS))
    if watched:
        tail += (" Zeros watch not answered: %s." % ", ".join(watched))
    if unreachable:
        verdict = ("PATH PLAN: UNREACHABLE -- %s; kept as they were. "
                   "Paths and events: %s.%s" % ("; ".join(unreachable),
                                                names, tail))
    else:
        verdict = ("PATH PLAN: %d paths, events %s. Asked JPL for: %s.%s"
                   % (len(plans), names, ", ".join(asked) or "nothing",
                      tail))
    return verdict, lines, out


def main(argv):
    check_all = "--all" in argv
    limit = None if "--no-limit" in argv else TIME_LIMIT_SECONDS
    today = utc_clock.utc_today()
    print(LINE)
    print("PATH PLAN -- where each served path needs finer steps (L-443)")
    print("  %s; a line as it goes, then the report" % (
        "no time limit" if limit is None
        else "time limit %d minutes" % (limit // 60)))
    print(LINE, flush=True)
    progress = Progress(out=lambda text: print(text, flush=True),
                        limit=limit)
    verdict, lines, _ = run(ROOT, hc.live_fetch, today, check_all,
                            progress=progress)
    print()
    print("REPORT")
    for line in lines:
        print(line)
    print()
    print(verdict)
    return 1 if ("UNREACHABLE" in verdict
                 or verdict.startswith("PATH PLAN: FAIL")) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
