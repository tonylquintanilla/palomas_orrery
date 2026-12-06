"""Neptune's fold, Part 1, items 5 to 8: from one set of JPL positions per
moon (the orrery's own once_around.ask_positions: 80 fitted periods, 8 a
period, ICRF, around Neptune), the orbit's angle from each candidate pole,
and the once-around period in the plane given, by once_around.measure.
A copy of measure_L558_uranus_planes_once_around_20261205.py with Neptune's
poles. Writes only <out.json>.
Usage: python planes.py <orrery_repo> <slip.json> <stop_jd> <out.json>"""
import json
import math
import statistics
import sys
sys.path.insert(0, sys.argv[1])
import once_around as oa      # noqa: E402
import orbital_period as op   # noqa: E402
slip = json.load(open(sys.argv[2]))
stop_jd = float(sys.argv[3])
T = (stop_jd - 2451545.0) / 36525.0     # Julian centuries from J2000


def iau(t):
    # NAIF pck00011.tpc, BODY899_POLE_RA/DEC, BODY899_NUT_PREC_RA/DEC and
    # BODY8_NUT_PREC_ANGLES' first pair (N = 357.85 + 52.316 T), the file's
    # "Current values" from the 2015 IAU report (its reference [1]).
    n = math.radians(357.85 + 52.316 * t)
    return (299.36 + 0.70 * math.sin(n), 43.46 - 0.51 * math.cos(n))


# NAIF nep098_part-2.cmt, "Additional Constants on the File" (NEP098,
# SATEPHGEN/25, 07-Jul-2026): ZACPL8, ZDEPL8 and the four periodic terms.
# Read here in the IAU's form (sine for R.A., cosine for Dec.); the file
# does not say which; the measure below tests it.
JPL = dict(za=2.994129156863023E+02, zd=4.335186141539896E+01,
           ra=[(5.416737533330001E-01, 3.577357930223000E+02, 5.241350615071000E+01),
               (-5.651676906000000E-03, 3.599197241416000E+02, 1.949605450032000E+01),
               (-1.080624839000000E-03, 3.548854352364000E+02, 1.192685055586000E+02),
               (9.390811100000000E-05, 3.519315830088000E+02, 1.686559329027000E+02)],
           de=[(-3.951188587370000E-01, 3.577357930223000E+02, 5.241350615071000E+01),
               (1.018167737000000E-02, 3.599197241416000E+02, 1.949605450032000E+01),
               (3.465851770000000E-04, 3.548854352364000E+02, 1.192685055586000E+02),
               (-2.198468600000000E-05, 3.519315830088000E+02, 1.686559329027000E+02)])


def jpl(t, ra_fn=math.sin, de_fn=math.cos):
    ra = JPL['za'] + sum(a * ra_fn(math.radians(p + f * t)) for a, p, f in JPL['ra'])
    de = JPL['zd'] + sum(a * de_fn(math.radians(p + f * t)) for a, p, f in JPL['de'])
    return (ra, de)


POLE_FIGURES = {
    'stored': (299.36, 43.46),
    'iau_J2000': iau(0.0),
    'iau_now': iau(T),
    'jpl_nep098_J2000': jpl(0.0),
    'jpl_nep098_now': jpl(T),
    'jpl_nep098_now_cos_sin': jpl(T, math.cos, math.sin),
    'jpl_mean_only': (JPL['za'], JPL['zd']),
}
POLES = {k: oa.pole_vector(v) for k, v in POLE_FIGURES.items()}
POLES['ecliptic'] = oa.pole_vector(oa.ECLIPTIC)
TO_STORE = {'801': 'jpl_nep098_now', '808': 'jpl_nep098_now',
            '807': 'jpl_nep098_now', '806': 'jpl_nep098_now',
            '805': 'jpl_nep098_now', '802': 'ecliptic'}
TABLE_I = {'801': 157.3, '808': 0.6, '807': 0.2, '806': 0.0, '805': 0.0,
           '802': 5.1}
TYPED = {'801': 5.88, '805': 0.334656, '806': 0.428744}


def ang(a, b):
    return math.degrees(math.acos(max(-1.0, min(1.0, oa._dot(a, b)))))


out = {'T_centuries': T, 'pole_figures': POLE_FIGURES, 'moons': {}}
for k, v in POLE_FIGURES.items():
    print('%-24s %.4f %.4f' % (k, v[0], v[1]))
for slug, r in slip.items():
    hid = r['horizons_id']
    fitted = r['fitted_period_days']
    rows = oa.ask_positions(hid, '@899', stop_jd - oa.ORBITS * fitted, stop_jd,
                            oa.ORBITS * oa.PER_ORBIT)
    hs = [oa._unit(oa._cross(x[1:4], x[4:7])) for x in rows]
    mean, stray = oa.axes(rows)
    tilt = {k: {'median': statistics.median(ang(h, p) for h in hs),
                'mean_axis': ang(mean, p)} for k, p in POLES.items()}
    m = oa.measure(rows, POLES[TO_STORE[hid]])
    m_mean = oa.measure(rows, None)
    block = dict(m, trips=m['trips'])
    shown = op.printed(m['days'], op.once_around_shown_error(block))
    earned = op.printed(m['days'], op.once_around_error(block))
    # Each orbit's farthest reach from Neptune over the span, km.
    reach = max(math.sqrt(sum(c * c for c in x[1:4])) for x in rows)
    out['moons'][slug] = {
        'id': hid, 'fitted_days': fitted, 'samples': len(rows),
        'start_jd': rows[0][0], 'stop_jd': rows[-1][0],
        'axis_stray_deg': stray, 'tilt': tilt, 'table_i': TABLE_I[hid],
        'plane_used': TO_STORE[hid], 'measure': m, 'refused': oa.refused(m),
        'measure_mean_plane_days': m_mean['days'],
        'earned_text': earned['text'], 'shown_text': shown['text'],
        'typed': TYPED.get(hid), 'farthest_km': reach}
    print(slug, 'P %.7f halves %.7f %.7f trips %d shown %s earned %s typed %s stray %.3f refused %s'
          % (m['days'], m['halves'][0], m['halves'][1], m['trips'], shown['text'],
             earned['text'], TYPED.get(hid), stray, oa.refused(m)), flush=True)
    print('   ', ' '.join('%s=%.3f' % (k, t['mean_axis']) for k, t in tilt.items()),
          'table', TABLE_I[hid])
with open(sys.argv[4], 'w', encoding='ascii', newline='\n') as f:
    json.dump(out, f, indent=1)
