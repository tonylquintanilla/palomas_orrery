"""check_L557_real_miss_from_nights_20261130.py -- read-only; writes nothing.

What it measures, from the website's own stored nights
(data/solar-system/raw/elements/<body>.jsonl, JPL's osculating orbit of
each night, fetched by tools/gallery_cache_builder.py):

1. THE TIME ONCE AROUND. JPL's position each night gives the body's
   longitude along its orbit (Omega + omega + TA). The slope of that
   longitude against time, over all the nights, is how fast JPL's own
   positions go round. Beside it: the period of each night's fitted
   ellipse (from MA and TP), the figure a period fetch returns.
2. THE REAL MISS. Each night's orbit is carried forward one and two
   days as the page does (two-body), and compared with the next
   nights' JPL positions: the miss in position, in angle seen from the
   planet, and in the distance from the planet (the number a box prints).

Usage, from the website repository's root:
    python check_L557_real_miss_from_nights_20261130.py data/solar-system/raw/elements io phobos deimos moon titan charon

No figure is typed: every number comes from the stored nights. The
astronomical unit is the IAU's defined 149,597,870.7 km.
Written November 30, 2026 with Anthropic's Claude Fable 5.2 (L-557,
L-536, L-558), a coordinating session.
"""
import json
import math
import os
import statistics
import sys

AU_KM = 149597870.7  # IAU 2012 Resolution B2, exact by definition


def load(folder, body):
    rows = {}
    with open(os.path.join(folder, body + '.jsonl'), encoding='utf-8') as fh:
        for line in fh:
            line = line.strip()
            if line:
                row = json.loads(line)
                if 'TA' in row and 'TP' in row:
                    rows[row['epoch_jd']] = row  # the last fetch of a night wins
    return rows


def fitted_rate(row):
    """Degrees a day of the night's fitted ellipse, from MA and TP."""
    gap = row['TP'] - row['epoch_jd']
    return ((360 - row['MA']) % 360) / gap if gap > 0 else (row['MA'] % 360) / (-gap)


def to_vector(row, true_anomaly_deg, radius_au):
    node, incl, peri = (math.radians(row[k]) for k in ('Omega', 'i', 'omega'))
    u = peri + math.radians(true_anomaly_deg)
    x = radius_au * (math.cos(node) * math.cos(u) - math.sin(node) * math.sin(u) * math.cos(incl))
    y = radius_au * (math.sin(node) * math.cos(u) + math.cos(node) * math.sin(u) * math.cos(incl))
    z = radius_au * math.sin(u) * math.sin(incl)
    return (x * AU_KM, y * AU_KM, z * AU_KM)


def jpl_position(row):
    e, nu = row['e'], math.radians(row['TA'])
    return to_vector(row, row['TA'], row['a'] * (1 - e * e) / (1 + e * math.cos(nu)))


def carried_forward(row, days):
    e = row['e']
    mean = math.radians((row['MA'] + fitted_rate(row) * days) % 360)
    ecc = mean
    for _ in range(60):
        ecc -= (ecc - e * math.sin(ecc) - mean) / (1 - e * math.cos(ecc))
    nu = 2 * math.atan2(math.sqrt(1 + e) * math.sin(ecc / 2), math.sqrt(1 - e) * math.cos(ecc / 2))
    return to_vector(row, math.degrees(nu), row['a'] * (1 - e * math.cos(ecc)))


def length(v):
    return math.sqrt(sum(c * c for c in v))


def report(folder, body):
    rows = load(folder, body)
    nights = sorted(rows)
    if len(nights) < 3:
        print('%s: only %d stored nights; NOT MEASURED' % (body, len(nights)))
        return False
    rates = [fitted_rate(rows[t]) for t in nights]
    typical = statistics.median(rates)
    lon = lambda r: (r['Omega'] + r['omega'] + r['TA']) % 360
    track = [lon(rows[nights[0]])]
    for a, b in zip(nights, nights[1:]):
        step = (lon(rows[b]) - lon(rows[a])) % 360
        turns = round((typical * (b - a) - step) / 360)  # whole turns only; the rate comes from the positions
        track.append(track[-1] + step + 360 * turns)
    mt, ml = statistics.mean(nights), statistics.mean(track)
    slope = sum((t - mt) * (x - ml) for t, x in zip(nights, track)) / sum((t - mt) ** 2 for t in nights)
    scatter = statistics.pstdev([x - (ml + slope * (t - mt)) for t, x in zip(nights, track)])
    print('%s: %d nights, JD %.1f to %.1f (longest gap %.0f d)' % (
        body, len(nights), nights[0], nights[-1], max(b - a for a, b in zip(nights, nights[1:]))))
    print('  fitted-ellipse period, days: median %.6f, lowest %.6f, highest %.6f' % (
        360 / typical, 360 / max(rates), 360 / min(rates)))
    print('  once around by JPL\'s positions, days: %.6f (scatter about the line %.3f deg)' % (360 / slope, scatter))
    print('  an orbit worked out from one night slips %.3f deg a day in the long run' % abs(slope - typical))
    for days in (1, 2):
        found = []
        for t in nights:
            if t + days in rows:
                ours, theirs = carried_forward(rows[t], days), jpl_position(rows[t + days])
                cosine = sum(p * q for p, q in zip(ours, theirs)) / (length(ours) * length(theirs))
                found.append((length([p - q for p, q in zip(ours, theirs)]),
                              math.degrees(math.acos(max(-1.0, min(1.0, cosine)))),
                              abs(length(ours) - length(theirs))))
        if not found:
            print('  %d day(s) on: no pair of nights; NOT MEASURED' % days)
            continue
        med = lambda k: statistics.median(f[k] for f in found)
        top = lambda k: max(f[k] for f in found)
        print('  %d day(s) on, %d pairs: position %.0f km (worst %.0f); angle %.3f deg (worst %.3f); '
              'distance from the planet %.0f km (worst %.0f)' % (
                  days, len(found), med(0), top(0), med(1), top(1), med(2), top(2)))
    return True


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    measured = [report(sys.argv[1], body) for body in sys.argv[2:]]
    print('measured %d of %d bodies named' % (sum(measured), len(measured)))
    sys.exit(0 if all(measured) else 1)
