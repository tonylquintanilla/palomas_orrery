"""
path_drawing.py - the orrery draws a planned path by its path plan
(L-476): a spacecraft's flown and planned trajectory, or a comet on an
open path, around the Sun.

Tony's rulings of 2026-10-23
(documentation/DESIGN_L443_slice2_rulings_20261023.md): the orrery
works out each path's plan once (path_plan.py, data/path_plans.json),
the website fetches by it, and the orrery's own plot draws by it
(ruling 2); solid to today and dashed after, the part after today being
JPL's own planned trajectory or prediction, never extended (ruling 6).
And on Oct 24, 17:26: "the orrery's object list for served windows
should be updated to match the website" -- so a planned entry's dates
are read from its plan here, never typed a second time.

The drawing is the website's, point for point: the backbone across the
plan's span at its step, thinned by Douglas-Peucker where it runs
straight; each event's window at its own step, thinned at its own scale
(WINDOW_THIN_FRACTION of the passing distance) and merged after the
backbone's thinning, so a flyby is never thinned away; then a daily
tail around today, as the website's builder adds one, so the path has a
point of its own at today and the solid part ends where the spacecraft
or comet is. (Fixed 2026-11-03, evening, on Tony's look: built first
without the tail, Voyager 1's solid part ended about ten years back,
at 135.8 AU, with the spacecraft at 172.2 AU; on a straight run the
thinning keeps no point near today.) The website's tail has the same
length and step; its moments are each night's, so only an ended path,
which has no tail, agrees point for point. An ended path also gets the
website's last-day pair, 00:00 and 00:01 UTC of its span's last day,
since an ended mission's marker sits on that day (marker_moment): its
line ends at its marker (added 2026-11-06, L-476; Tony: "Yes, add
them"; before, the line could stop up to six days short, 0.12 AU for
Akatsuki near Venus). Its twin is
fetch_path_by_plan, fetch_path_tail, _plan_span, fetch_vectors_range
and douglas_peucker in the website's tools/gallery_cache_builder.py
(tonyquintanilla.github.io); the two repositories cannot import each
other, so each holds its own copy, and test_path_drawing.py --galileo
compares them against JPL.

Only around the Sun (Tony, 2026-11-03, 12:06 Chicago: "yes and the
orrery and the website should both follow this"). A plan's backbone and
thinning are worked in distances around the Sun; centred on Jupiter, a
7-day step thinned at 0.02 AU would erase Juno's orbits. So a planned
path centred on any other body is drawn as before, its span read from
the plan.

Key functions:
    entry_span() - a planned entry's first and last moment, from its
                   plan; an unplanned entry's typed dates
    draw_plan()  - the dates and positions of a planned path, asked of
                   JPL by the website's method
    plan_path_traces() - the path solid to today and dashed after, one
                   colour, one legend entry, one info marker
    span_label() - a planned entry's "(start to end)" checkbox label
    marker_moment() - the moment a marker is asked for: an ended
                   mission's last day, when the date chosen is after it
    hold_last_day() - an animation's frames after an ended mission's
                   last day hold its marker there

Consumed by: palomas_orrery.py (plot_actual_orbits, plot_objects'
worker, animate_objects' worker), orbit_data_manager.py,
spacecraft_encounters.py; test_path_drawing.py.

Module created: November 3, 2026 with Anthropic's Claude Opus 5.5
(L-476).
Module updated: November 3, 2026, evening, with Anthropic's Claude Opus
5.5 (L-476, Tony's look: the website's daily tail added, so the solid
part ends at today; see the third paragraph).
Module updated: November 6, 2026 with Anthropic's Claude Opus 5.5
(L-476, the ended missions' markers: last_day, marker_moment and
hold_last_day, so an ended mission's marker sits on its path's last day
in the static plot and the animation, as the website puts it; and
draw_plan adds the website's last-day pair to a path that has ended, so
its line ends at that marker).
Module updated: November 25, 2026 with Anthropic's Claude Opus 5.5
(L-554: last_day also answers for a craft still flying whose path is cut,
'path_cutoff' with no 'mission_end' -- BepiColombo's at JPL's fit date,
17 November 2026 -- so its marker sits on its cut in the static plot and
the animation, not on JPL's prediction; the console says PATH CUT for
it, console_word).
Module updated: December 10, 2026 with Anthropic's Claude Opus 5.5
(L-582, a source's answer that is not a position; Tony's ruling of Dec
10): draw_plan drops every point JPL gives that is not a position
(jpl_outcome.not_a_position: 0, 0, 0 around the Sun, or not a number)
and records each run of them as a gap; plan_path_traces breaks the line
across a gap and adds its words to the path's hover (gap_lines), and the
day's "no marker" sentence when the plot's marker found no position
(no_marker). JPL's Parker file of Dec 8 gave 0, 0, 0 from Nov 22, 2026
to Apr 5, 2027.
Module updated: December 10, 2026 with Anthropic's Claude Opus 5.5 (L-554,
BepiColombo's refit: comments only. BepiColombo's cut, the first, came
off at JPL's refit (fit through 2026-12-07); no craft is cut now.)
"""

import datetime
import json
import os

from constants_new import KM_PER_AU
from utc_clock import utc_now, HORIZONS_CACHE  # L-504: the clock read as UTC; JPL asked fresh
from jpl_outcome import not_a_position, no_position_line   # L-582

ROOT = os.path.dirname(os.path.abspath(__file__))
PLANS = os.path.join("data", "path_plans.json")

# A window's points are thinned at its own event's scale: a point is
# kept where the path bends away from the chord by more than this
# fraction of the passing distance. The website's WINDOW_THIN_FRACTION,
# the same number (gallery-cache-builder, A Spacecraft Is Fetched by Its
# Plan).
WINDOW_THIN_FRACTION = 0.01

# The daily tail around today, the website's: its builder's
# PATH_TAIL_AHEAD_DAYS (2) ahead, and its config's freeze_after_days (7)
# behind, at a day's step, never thinned (fetch_path_tail). Drawing
# choices mirrored from the website, not measured values.
TAIL_BEHIND_DAYS = 7
TAIL_AHEAD_DAYS = 2
TAIL_STEP = "1d"

# JPL labels each point on its own clock, 69 s ahead of UTC (TDB_OFFSET
# below). The tail is asked from two minutes earlier, so its point for
# today is labelled before now and ends the solid part.
TAIL_LEAD_MINUTES = 2

# Points are keyed to the minute, as the website keys them: a window's
# step can be a minute, and a window point lands on a backbone point of
# the same minute and replaces it.
MINUTE_KEY = "%Y-%m-%d %H:%M"

# TDB runs 69 s ahead of UTC (orbit_data_manager.utc_to_tdb, the
# website's own copy of it).
TDB_OFFSET = datetime.timedelta(seconds=69)

_DRAWN = {}     # (key, made, span) -> points, for this run of the orrery
_NO_MARKER = {}  # body name -> the day its marker found no position (L-582)


class PathPoints(list):
    """draw_plan's points, a plain list to every caller, carrying the gaps
    where JPL gave no position (L-582): [{'first', 'last', 'before',
    'after', 'zeros', 'name'}], 'before' and 'after' the drawn points
    either side (None at an end), 'zeros' True when every one was 0, 0,
    0 rather than a number that is not finite."""
    def __init__(self, points, gaps=()):
        list.__init__(self, points)
        self.gaps = list(gaps)


def no_marker(name, when):
    """The plot's marker loop says, for each body, the day its marker
    found no position (L-582), or None when it found one; the path's
    hover reads it (plan_path_traces)."""
    if when is None:
        _NO_MARKER.pop(name, None)
    else:
        _NO_MARKER[name] = when


def find_gaps(points, name=""):
    """(good, gaps) from {minute key: {'jd', 'x', 'y', 'z'}}: the points
    that are positions, in time order, and each run of those that are
    not (L-582), as PathPoints describes it."""
    rows = sorted(points.items(), key=lambda kv: kv[1]["jd"])
    good, gaps, run = [], [], []

    def close(after):
        if run:
            gaps.append({"first": run[0][0], "last": run[-1][0],
                         "before": good[-1]["date"] if good else None,
                         "after": after, "name": name,
                         "zeros": all(z for _, z in run)})
            del run[:]

    for key, p in rows:
        when = datetime.datetime.strptime(key, MINUTE_KEY)
        if not_a_position(p["x"], p["y"], p["z"]):
            zero = all(isinstance(p[c], (int, float)) and p[c] == 0.0
                       for c in ("x", "y", "z"))
            run.append((when, zero))
            continue
        close(when)
        good.append(dict(p, date=when))
    close(None)
    return good, gaps


def _split_bad(got, bad):
    """got without its points that are not positions, each of those put
    in bad (L-582)."""
    out = {}
    for k, p in got.items():
        if not_a_position(p["x"], p["y"], p["z"]):
            bad[k] = p
        else:
            out[k] = p
    return out


def thin_runs(points, tol_au, bad):
    """douglas_peucker on each run of points between the points in bad,
    so the last point before a gap and the first after it are kept
    (L-582). With no gap it is douglas_peucker itself."""
    if not bad:
        return douglas_peucker(points, tol_au)
    cuts = sorted(p["jd"] for p in bad.values())
    runs = {}
    for k, p in points.items():
        n = sum(1 for c in cuts if c < p["jd"])
        runs.setdefault(n, {})[k] = p
    out = {}
    for run in runs.values():
        out.update(douglas_peucker(run, tol_au))
    return out


def _day(d):
    """Nov 16, 2026: the visitor's form of a date."""
    return "%s %d, %d" % (d.strftime("%b"), d.day, d.year)


def gap_lines(gap):
    """A gap's words for the path's hover, one sentence a line, each
    line held under the hover's width (L-582; Tony's words of Dec 10,
    the third sentence as he gave it)."""
    out = ["No position from %s to %s." % (_day(gap["first"]),
                                            _day(gap["last"]))]
    if gap["zeros"]:
        out += ["For these dates, JPL's file puts %s at the exact center"
                % gap["name"], "of the Sun, which is not a real position."]
    else:
        out += ["For these dates, JPL's file gives numbers that are not"
                " a position."]
    if gap["before"] and gap["after"]:
        out += ["So the line stops at its last point before that, %s,"
                % _day(gap["before"]), "and starts again on %s."
                % _day(gap["after"])]
    elif gap["before"]:
        out += ["So the line stops at its last point before that, %s."
                % _day(gap["before"])]
    elif gap["after"]:
        out += ["So the line starts on %s." % _day(gap["after"])]
    return out


def marker_line(when):
    """The hover's sentence for a day the plot's marker found no
    position (L-582)."""
    return ("No marker is shown for %s, because JPL gives no position"
            " for that day." % _day(when))


def _break_at_gaps(part, gaps):
    """x, y and z lists for a line, with a None between two points a gap
    lies between, so Plotly draws no line across it."""
    xs, ys, zs = [], [], []
    for i, p in enumerate(part):
        if i and any(part[i - 1]["date"] < g["first"] and p["date"] > g["last"]
                     for g in gaps):
            xs.append(None); ys.append(None); zs.append(None)
        xs.append(p["x"]); ys.append(p["y"]); zs.append(p["z"])
    return xs, ys, zs


def load_plans(root=ROOT):
    """{key: plan} from data/path_plans.json; {} when there is none."""
    path = os.path.join(root, PLANS)
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle).get("plans") or {}


def plan_for(obj, plans=None):
    """The entry's plan, or None: an entry is planned when its 'key' has
    a plan in data/path_plans.json."""
    key = obj.get("key")
    if not key:
        return None
    if plans is None:
        plans = load_plans()
    return plans.get(key)


def plan_span(plan):
    """(start, end) of a plan's span as plain UTC datetimes. The span's
    days are JPL's (TDB); the end is taken back by the 69 s that every
    question to JPL adds, so the last moment asked is the span's end on
    JPL's clock and never past it (the website's _plan_span)."""
    span = plan["span"]
    start = datetime.datetime.strptime(span["start"], "%Y-%m-%d")
    end = datetime.datetime.strptime(span["end"], "%Y-%m-%d")
    return start, end - TDB_OFFSET


def entry_span(obj, plans=None):
    """(start, end) of an entry's path: a planned entry's from its plan;
    any other entry's typed start_date and end_date (None where there is
    none). Every reader that means the span of the path asks here."""
    plan = plan_for(obj, plans)
    if plan:
        return plan_span(plan)
    return obj.get("start_date"), obj.get("end_date")


# The minute of an ended mission's last day its marker is asked for: the
# website's last served point, 00:01 UTC (fetch_path_last_day in its
# tools/gallery_cache_builder.py asks 00:00 and 00:01 of that day, and
# the room puts the marker on the later). A drawing choice mirrored from
# the website, not a measured value.
# Source: tools/gallery_cache_builder.py, fetch_path_last_day, read at
# gallery 8ff3e74 (tonyquintanilla.github.io): it asks last_day and
# last_day + 1 minute, at a 1m step.
LAST_DAY_MINUTE = 1


def last_day(obj, plans=None):
    """The day an ended mission's path ends, or a cut path's (L-554), as a
    plain UTC datetime at 00:00; None for an entry with neither
    'mission_end' nor 'path_cutoff' (a mission still flying, uncut, or no
    mission at all). A planned entry's is its plan's last day, which
    already stops at the earlier of mission_end and path_cutoff and inside
    JPL's data (path_plan.path_stop): Akatsuki's is 2024-04-26, not its
    mission_end; a craft still flying with a cut, its cut (BepiColombo's
    was 2026-11-17 until JPL's refit; none is cut now). An entry with no plan takes the
    earlier of those two days from the entry itself."""
    # L-554: a craft still flying whose path is cut has no mission_end; its
    # marker stops at the cut as an ended mission's does at its last day,
    # not on JPL's prediction past it.
    if not obj.get("mission_end") and not obj.get("path_cutoff"):
        return None
    plan = plan_for(obj, plans)
    if plan:
        return datetime.datetime.strptime(plan["span"]["end"], "%Y-%m-%d")
    end = min(d for d in (obj.get("mission_end"), obj.get("path_cutoff"))
              if d)
    return datetime.datetime(end.year, end.month, end.day)


def marker_moment(obj, when, plans=None):
    """(moment, ended): the moment an entry's marker is asked of JPL for.
    The moment chosen, except for an ended mission chosen after its
    path's last day: then that day at LAST_DAY_MINUTE, so the marker sits
    at the end of its drawn path, where the website puts it (L-476; Tony,
    2026-11-05: "an ended mission's marker on its last day, static plot
    and animation, Galileo too"). Before that day nothing changes, and
    neither does any entry with no 'mission_end' and no 'path_cutoff'.
    A cut path still flying (L-554; none now) is held at its cut the
    same way."""
    day = last_day(obj, plans)
    if day is None:
        return when, False
    moment = day + datetime.timedelta(minutes=LAST_DAY_MINUTE)
    if when > moment:
        return moment, True
    return when, False


def hold_last_day(obj, dates, positions, fetch_at, plans=None):
    """An animation's positions for an ended mission, with every frame
    after its path's last day holding the marker on that day instead of
    hiding it. fetch_at(moment) is asked once, for the day's position;
    each such frame holds a copy of it with 'position_date' set to that
    moment, so the hover says which day it shows. Frames up to the last
    day, and any entry with no 'mission_end', are returned as they came.
    When JPL gives nothing for the day the frames stay as they came and
    the console says so."""
    day = last_day(obj, plans)
    if day is None:
        return positions
    moment = day + datetime.timedelta(minutes=LAST_DAY_MINUTE)
    after = [i for i, d in enumerate(dates)
             if d > moment and i < len(positions)]
    if not after:
        return positions
    point = fetch_at(moment)
    if not point or "x" not in point:
        print("[%s] %s: JPL gave no position for its last day, "
              "%s, so its marker is hidden after it"
              % (console_word(obj), obj.get("name"),
                 moment.strftime("%Y-%m-%d")), flush=True)
        return positions
    out = list(positions)
    for i in after:
        held = dict(point)
        held["position_date"] = moment
        out[i] = held
    print("[%s] %s: marker held on its last day, %s, for %d "
          "frame(s) after it" % (console_word(obj), obj.get("name"),
                                 moment.strftime("%Y-%m-%d"), len(after)),
          flush=True)
    return out


def console_word(obj):
    """The console's word for an entry held on its path's last day: ENDED
    MISSION where it has a 'mission_end', PATH CUT for a craft still
    flying whose path is cut (L-554), which has none."""
    return "ENDED MISSION" if obj.get("mission_end") else "PATH CUT"


def span_label(key, plans=None):
    """"(YYYY-MM-DD to YYYY-MM-DD)" for a planned entry's checkbox, read
    from its plan when the window is built. A key with no plan prints so
    and labels nothing, which shows on the window."""
    plan = (load_plans() if plans is None else plans).get(key)
    if not plan:
        print("[PATH PLAN] %s: no plan in %s, so no dates on its label"
              % (key, PLANS), flush=True)
        return ""
    return "(%s to %s)" % (plan["span"]["start"], plan["span"]["end"])


def _norm_id_type(id_type):
    """astroquery deprecates 'id' and 'majorbody'; None is the value that
    finds spacecraft and major bodies (the website's _norm_id_type)."""
    return None if id_type in ("majorbody", "id") else id_type


def fetch_range(ident, id_type, start, stop, step):
    """{minute key: {'jd', 'x', 'y', 'z'}} around the Sun, in AU, on the
    ecliptic: JPL's positions from start to stop (plain UTC datetimes) at
    step, asked as the website asks them (fetch_vectors_range)."""
    from astroquery.jplhorizons import Horizons
    from astropy.time import Time
    epochs = {"start": (start + TDB_OFFSET).strftime("%Y-%m-%d %H:%M"),
              "stop": (stop + TDB_OFFSET).strftime("%Y-%m-%d %H:%M"),
              "step": step}
    query = Horizons(id=ident, id_type=_norm_id_type(id_type),
                     location="@sun", epochs=epochs)
    rows = query.vectors(refplane="ecliptic", cache=HORIZONS_CACHE)
    out = {}
    for row in rows:
        jd = float(row["datetime_jd"])
        when = Time(jd, format="jd").datetime
        out[when.strftime(MINUTE_KEY)] = {
            "jd": jd, "x": float(row["x"]), "y": float(row["y"]),
            "z": float(row["z"])}
    return out


def douglas_peucker(points, tol_au):
    """Iterative 3D Ramer-Douglas-Peucker on {key: {jd, x, y, z}}: keep
    the ends and any point further than tol_au from its local chord. The
    website's douglas_peucker, unchanged."""
    items = sorted(points.items(), key=lambda kv: kv[1]["jd"])
    n = len(items)
    if n < 3:
        return points
    P = [(kv[1]["x"], kv[1]["y"], kv[1]["z"]) for kv in items]
    keep = [False] * n
    keep[0] = keep[n - 1] = True
    stack = [(0, n - 1)]
    while stack:
        lo, hi = stack.pop()
        ax, ay, az = P[lo]
        bx, by, bz = P[hi]
        ux, uy, uz = bx - ax, by - ay, bz - az
        u2 = ux * ux + uy * uy + uz * uz
        dmax, idx = -1.0, -1
        for i in range(lo + 1, hi):
            px, py, pz = P[i]
            if u2 == 0.0:
                d = ((px - ax) ** 2 + (py - ay) ** 2 + (pz - az) ** 2) ** 0.5
            else:
                t = ((px - ax) * ux + (py - ay) * uy + (pz - az) * uz) / u2
                cx, cy, cz = ax + t * ux, ay + t * uy, az + t * uz
                d = ((px - cx) ** 2 + (py - cy) ** 2 + (pz - cz) ** 2) ** 0.5
            if d > dmax:
                dmax, idx = d, i
        if dmax > tol_au and idx != -1:
            keep[idx] = True
            stack.append((lo, idx))
            stack.append((idx, hi))
    return {items[i][0]: items[i][1] for i in range(n) if keep[i]}


def draw_plan(obj, plan, fetch=None, now=None):
    """[{'date', 'jd', 'x', 'y', 'z'}] in time order: the path by its
    plan, the website's whole fetch with its daily tail around now (UTC;
    utc_now() when not given), and for a path whose span ended before
    now its last-day pair, as the website's fetch_path_last_day adds it.
    'date' is the minute key read back as a plain datetime. Asked of JPL
    once per plan in a run of the orrery. None, with the reason printed,
    when JPL gives nothing."""
    fetch = fetch or fetch_range
    start, end = plan_span(plan)
    memo = (obj.get("key"), plan.get("made"), start, end)
    if fetch is fetch_range and memo in _DRAWN:
        return _DRAWN[memo]
    ident, id_type = obj["id"], obj.get("id_type")
    backbone = plan.get("backbone") or {}
    bad = {}    # L-582: JPL's points that are not positions, never drawn
    try:
        glide = _split_bad(fetch(ident, id_type, start, end,
                                 backbone.get("step", "7d")), bad)
        tol = backbone.get("thin_tol_au")
        if tol:
            glide = thin_runs(glide, float(tol), bad)
        points = dict(glide)
        for ev in plan.get("events") or []:
            w0 = datetime.datetime.strptime(ev["window"][0], MINUTE_KEY)
            w1 = datetime.datetime.strptime(ev["window"][1], MINUTE_KEY)
            w0, w1 = max(w0, start), min(w1, end)
            if w0 >= w1:
                continue
            got = _split_bad(fetch(ident, id_type, w0, w1, ev["step"]), bad)
            if ev.get("dist_km"):
                got = thin_runs(
                    got, float(ev["dist_km"]) * WINDOW_THIN_FRACTION
                    / KM_PER_AU, bad)
            points.update(got)
        today = (now or utc_now()).replace(second=0, microsecond=0)
        t0 = max(start, today - datetime.timedelta(
            days=TAIL_BEHIND_DAYS, minutes=TAIL_LEAD_MINUTES))
        t1 = min(end, today + datetime.timedelta(days=TAIL_AHEAD_DAYS))
        if t0 < t1:
            points.update(_split_bad(fetch(ident, id_type, t0, t1,
                                           TAIL_STEP), bad))
        # The last-day pair (L-476, 2026-11-06): a path whose span ended
        # before today gets 00:00 and 00:01 UTC of its last day, as the
        # website's fetch_path_last_day asks them, so an ended mission's
        # line ends where its marker sits (marker_moment, 00:01).
        day = datetime.datetime.strptime(plan["span"]["end"], "%Y-%m-%d")
        if day + datetime.timedelta(days=1) <= today:
            points.update(_split_bad(fetch(ident, id_type, day,
                day + datetime.timedelta(minutes=LAST_DAY_MINUTE), "1m"), bad))
    except Exception as exc:
        print("[PATH PLAN] %s: not drawn by its plan; JPL gave no path "
              "(%s)" % (obj.get("name"), exc), flush=True)
        return None
    # L-582: a point JPL gives that is not a position is never drawn; each
    # run of them is a gap, said in the path's hover.
    every = dict(bad)
    every.update(points)
    good, gaps = find_gaps(every, obj.get("name") or obj.get("key") or "")
    for g in gaps:
        print(no_position_line(obj.get("name"), sum(
            1 for k in bad if g["first"] <= datetime.datetime.strptime(
                k, MINUTE_KEY) <= g["last"]), len(every),
            g["first"], g["last"]), flush=True)
    out = PathPoints(good, gaps)
    print("[PATH PLAN] %s: %d points by its plan made %s, %s to %s"
          % (obj.get("name"), len(out), plan.get("made"),
             plan["span"]["start"], plan["span"]["end"]), flush=True)
    if fetch is fetch_range:
        _DRAWN[memo] = out
    return out


def split_at(points, now):
    """(solid, dashed): the points up to now, and from the last of them
    on, so the two lines meet. Either can be empty."""
    solid = [p for p in points if p["date"] <= now]
    later = [p for p in points if p["date"] > now]
    dashed = (solid[-1:] + later) if later else []
    return solid, dashed


def plan_path_traces(points, color, name, hover_text, legendgroup,
                     now=None, body=None):
    """The traces of a path drawn by its plan: solid to now (UTC), dashed
    after, one colour and one legend entry, and one info marker at the
    middle point carrying the hover (orrery-coding-conventions, Single
    Info Marker Pattern). L-582: the line breaks across each gap where JPL
    gave no position, and the hover says so; with body, the name the
    plot's marker loop used, it also says when the day's marker found no
    position (no_marker)."""
    import plotly.graph_objs as go
    gaps = getattr(points, "gaps", [])
    lines = []
    for g in gaps:
        lines += gap_lines(g)
    if body in _NO_MARKER:
        lines.append(marker_line(_NO_MARKER[body]))
    if lines:
        hover_text = "<br>".join([hover_text] + lines)
    solid, dashed = split_at(points, now or utc_now())
    traces = []
    for part, dash in ((solid, None), (dashed, "dash")):
        if len(part) < 2:
            continue
        line = dict(color=color, width=2)
        if dash:
            line["dash"] = dash
        xs, ys, zs = _break_at_gaps(part, gaps)
        traces.append(go.Scatter3d(
            x=xs, y=ys, z=zs, mode="lines", line=line,
            name=name, hoverinfo="skip", legendgroup=legendgroup,
            showlegend=not traces))
    mid = points[len(points) // 2]
    traces.append(go.Scatter3d(
        x=[mid["x"]], y=[mid["y"]], z=[mid["z"]], mode="markers",
        marker=dict(size=8, color=color, symbol="cross", opacity=1.0,
                    line=dict(color="white", width=2)),
        name="", text=[hover_text], customdata=[hover_text],
        hovertemplate="%{text}<extra></extra>", legendgroup=legendgroup,
        showlegend=False))
    return traces
