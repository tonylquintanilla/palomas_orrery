"""Pluto's fold, Part 1, steps 6, 8 and 9 (COORD_L558_pluto_fold_brief_20261207.md):
from one set of JPL positions per body (the orrery's own
once_around.ask_positions: 80 fitted periods, 8 a period, ICRF, around the
Pluto-Charon barycentre '@9'), each orbit's mean axis (kept as a unit
vector, so any pole read later can be set against it), its angle from the
stored pole and the ecliptic, and the once-around period by
once_around.measure, in the stored pole's plane and in the orbit's own
mean plane. Then the reach: each served-style orbit (the slip measure's
osculating block) sampled at 3600 points in the ecliptic of J2000, its
largest coordinate from the barycentre. A copy of
measure_L558_neptune_planes_once_around_20261206.py with Pluto's poles.
Writes only <out.json>.
Usage: python -I -B planes.py <orrery_repo> <slip.json> <stop_jd> <out.json> <website_repo>
The reach's orbit is the website builder's own fetch_elements at stop_jd."""
import json
import math
import statistics
import sys
sys.path.insert(0, sys.argv[1])
import once_around as oa      # noqa: E402
import orbital_period as op   # noqa: E402
sys.path.insert(0, sys.argv[5] + '/tools')
import gallery_cache_builder as g  # noqa: E402
slip = json.load(open(sys.argv[2]))
stop_jd = float(sys.argv[3])
KM_PER_AU = 149597870.7
STORED = (132.99, -6.16)      # constants_new.py planet_poles, Pluto (no source line)
T = (stop_jd - 2451545.0) / 36525.0
# NAIF pck00011.tpc BODY999_POLE_RA/DEC, "unchanged in the 2015 IAU report".
IAU = (132.993, -6.163)
# NAIF plu060.cmt, additional constants: ZACPL9, ZDEPL9 and their rates
# DACPL9, DDEPL9 (deg, deg/century, from POLTIM 2451545.0).
JPL = (133.0073 + 0.0036 * T, -6.2449 + 0.000025 * T)
POLE_FIGURES = {'stored': STORED, 'iau': IAU, 'jpl_plu060': JPL}
POLES = {k: oa.pole_vector(v) for k, v in POLE_FIGURES.items()}
POLES['ecliptic'] = oa.pole_vector(oa.ECLIPTIC)
TYPED = {'999': 6.39, '901': 6.39, '905': 20.16, '902': 24.86, '904': 32.17,
         '903': 38.20}


def ang(a, b):
    return math.degrees(math.acos(max(-1.0, min(1.0, oa._dot(a, b)))))


def reach_km(el):
    a, e = float(el['a']), float(el['e'])
    i, node, w = (math.radians(float(el[k])) for k in ('i', 'Omega', 'omega'))
    best = [0.0, 0.0, 0.0]
    for k in range(3600):
        nu = 2 * math.pi * k / 3600
        r = a * (1 - e * e) / (1 + e * math.cos(nu))
        u = w + nu
        x = r * (math.cos(node) * math.cos(u) - math.sin(node) * math.sin(u) * math.cos(i))
        y = r * (math.sin(node) * math.cos(u) + math.cos(node) * math.sin(u) * math.cos(i))
        z = r * math.sin(u) * math.sin(i)
        best = [max(best[j], abs(c)) for j, c in enumerate((x, y, z))]
    return {'x_km': best[0] * KM_PER_AU, 'y_km': best[1] * KM_PER_AU,
            'z_km': best[2] * KM_PER_AU, 'widest_km': max(best) * KM_PER_AU}


out = {'pole_figures': POLE_FIGURES, 'stop_jd': stop_jd, 'bodies': {}}
for slug, r in slip.items():
    hid = r['horizons_id']
    fitted = r['fitted_period_days']
    rows = oa.ask_positions(hid, '@9', stop_jd - oa.ORBITS * fitted, stop_jd,
                            oa.ORBITS * oa.PER_ORBIT)
    hs = [oa._unit(oa._cross(x[1:4], x[4:7])) for x in rows]
    mean, stray = oa.axes(rows)
    tilt = {k: {'median': statistics.median(ang(h, p) for h in hs),
                'mean_axis': ang(mean, p)} for k, p in POLES.items()}
    m = oa.measure(rows, POLES['stored'])
    m_mean = oa.measure(rows, None)
    shown = op.printed(m['days'], op.once_around_shown_error(dict(m)))
    earned = op.printed(m['days'], op.once_around_error(dict(m)))
    el = g.fetch_elements(hid, 'majorbody', '@9', stop_jd)
    far = max(math.sqrt(sum(c * c for c in x[1:4])) for x in rows)
    near = min(math.sqrt(sum(c * c for c in x[1:4])) for x in rows)
    out['bodies'][slug] = {
        'id': hid, 'fitted_days': fitted, 'samples': len(rows),
        'start_jd': rows[0][0], 'stop_jd': rows[-1][0], 'mean_axis_icrf': mean,
        'axis_stray_deg': stray, 'tilt': tilt, 'measure_stored_plane': m,
        'refused': oa.refused(m), 'measure_mean_plane': m_mean,
        'earned_text': earned['text'], 'shown_text': shown['text'],
        'typed': TYPED.get(hid), 'farthest_km': far, 'nearest_km': near,
        'elements_at_stop': {k: el[k] for k in ('a', 'e', 'i', 'Omega', 'omega')},
        'reach': reach_km(el)}
    print(slug, 'P %.7f halves %.7f %.7f trips %d shown %s earned %s typed %s stray %.3f refused %s'
          % (m['days'], m['halves'][0], m['halves'][1], m['trips'], shown['text'],
             earned['text'], TYPED.get(hid), stray, oa.refused(m)), flush=True)
    print('   ', ' '.join('%s=%.3f' % (k, v['mean_axis']) for k, v in tilt.items()))
    print('   mean-plane P %.7f; from stored pole %.3f, from ecliptic %.3f; span %.1f to %.1f; far %.0f near %.0f km; widest %.0f km'
          % (m_mean['days'], tilt['stored']['mean_axis'], tilt['ecliptic']['mean_axis'],
             rows[0][0], rows[-1][0], far, near, out['bodies'][slug]['reach']['widest_km']), flush=True)
with open(sys.argv[4], 'w', encoding='ascii', newline='\n') as f:
    json.dump(out, f, indent=1)
