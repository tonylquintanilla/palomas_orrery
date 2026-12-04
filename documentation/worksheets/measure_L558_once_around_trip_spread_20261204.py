"""The length of every single trip once around, for each moon the orrery
measures (once_around.py), from JPL's positions, in the plane once_around
uses: 64 positions an orbit over its last 80 trips, each crossing of a
whole turn found by a cubic through four positions. Prints each moon's
shortest and longest trip, their spread, and the figures the Report test
gives on half the spread and on the whole.

Measured 2026-12-04 for the Saturn fold's build (L-558, Part 4), before
Tony's ruling that a moon's period shows three figures; the output of
that run is measure_L558_once_around_trip_spread_20261204.md beside this.
Writes nothing in either repository; asks JPL Horizons (once_around's own
query) 23 times.

Usage, from the orrery folder:
    python documentation/worksheets/measure_L558_once_around_trip_spread_20261204.py <objects_export.json> <out.json>
The export gives each moon's Horizons id, centre and once-around block;
the span is 80 times the mean of its two halves.

Written December 4, 2026 with Anthropic's Claude Opus 5.5.
"""
import json, sys, math
sys.path.insert(0, __import__("os").getcwd())
import once_around as oa
import orbital_period as op

EXPORT, OUT = sys.argv[1], sys.argv[2]
d = json.load(open(EXPORT))
objs = d["objects"] if "objects" in d else d
PER = 64
STOP = 2461378.5   # 2026-12-04 00:00 TDB

def crossings(times, turned):
    out = []
    k = 1
    for i in range(1, len(turned) - 2):
        while turned[i] >= 360.0 * k + turned[0]:
            k += 1
        target = 360.0 * k + turned[0]
        if turned[i] <= target < turned[i + 1]:
            # cubic through i-1..i+2, solved by bisection
            xs, ys = times[i - 1:i + 3], turned[i - 1:i + 3]
            def f(t):
                s = 0.0
                for j in range(4):
                    L = 1.0
                    for m in range(4):
                        if m != j:
                            L *= (t - xs[m]) / (xs[j] - xs[m])
                    s += ys[j] * L
                return s - target
            a, b = times[i], times[i + 1]
            for _ in range(60):
                c = 0.5 * (a + b)
                if f(a) * f(c) <= 0:
                    b = c
                else:
                    a = c
            out.append(0.5 * (a + b))
            k += 1
    return out

rows_out = []
for key in sorted(objs):
    o = objs[key]
    p = o.get("period") or {}
    blk = p.get("once_around") if isinstance(p, dict) else None
    if not blk:
        continue
    days = sum(blk["halves"]) / 2.0
    target, centre = o["horizons_id"], p["center"]
    rows = oa.ask_positions(target, centre, STOP - 80 * days, STOP, 80 * PER)
    pole, _w = oa.plane_for(target)
    times, turned = oa.angles(rows, pole)
    cs = crossings(times, turned)
    trips = [b - a for a, b in zip(cs, cs[1:])]
    lo, hi = min(trips), max(trips)
    mean = (cs[-1] - cs[0]) / len(trips)
    spread = hi - lo
    rows_out.append((key, blk["days"]["text"], len(trips), lo, hi, spread,
                     op.format_by_error(mean, spread / 2.0),
                     op.format_by_error(mean, spread)))
    print("%-11s shown %-10s trips %d  shortest %.6f  longest %.6f  "
          "spread %.6f d (%.1f min)  by half-spread %s  by spread %s"
          % (key, blk["days"]["text"], len(trips), lo, hi, spread,
             spread * 1440, rows_out[-1][6], rows_out[-1][7]), flush=True)
json.dump(rows_out, open(OUT, "w"), indent=1)
