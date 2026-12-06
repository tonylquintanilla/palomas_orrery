"""Part 1, items 3 and 4: from one set of JPL positions per moon (the
orrery's own once_around.ask_positions: 80 fitted periods, 8 a period,
ICRF, around Uranus), (3) the orbit's tilt from the plane to be stored,
and (4) the once-around period in that plane, by once_around.measure.
Writes only to this scratch folder.
Usage: python planes_and_period.py <orrery_repo> <slip.json> <stop_jd> <out.json>"""
import json, math, statistics, sys
sys.path.insert(0, sys.argv[1])
import once_around as oa      # noqa: E402
import orbital_period as op   # noqa: E402
slip = json.load(open(sys.argv[2]))
stop_jd = float(sys.argv[3])

def end(ra, dec):
    return oa.pole_vector((ra, dec))
def opposite(ra, dec):
    return oa.pole_vector(((ra + 180.0) % 360.0, -dec))
POLES = {
    'IAU_naif_other_end': opposite(257.311, -15.175),   # Uranus itself, other end
    'stored_other_end': opposite(257.43, -15.10),       # planet_poles today, other end
    'stored_end': end(257.43, -15.10),
    'table_laplace': end(77.3, 15.2),                   # URA184 table, Portia, Mab
}
TO_STORE = {'705': 'IAU_naif_other_end', '701': 'IAU_naif_other_end',
            '702': 'IAU_naif_other_end', '703': 'IAU_naif_other_end',
            '704': 'IAU_naif_other_end', '712': 'table_laplace',
            '726': 'table_laplace'}
TYPED = {'705': 1.41, '701': 2.52, '702': 4.14, '703': 8.71, '704': 13.46,
         '712': 0.513196, '726': 0.923293}

def ang(a, b):
    return math.degrees(math.acos(max(-1.0, min(1.0, oa._dot(a, b)))))

out = {}
for slug, r in slip.items():
    hid = r['horizons_id']
    if not hid.startswith('7'):
        continue
    fitted = r['fitted_period_days']
    rows = oa.ask_positions(hid, '@799', stop_jd - oa.ORBITS * fitted, stop_jd,
                            oa.ORBITS * oa.PER_ORBIT)
    hs = [oa._unit(oa._cross(x[1:4], x[4:7])) for x in rows]
    mean, stray = oa.axes(rows)
    tilt = {k: {'median': statistics.median(ang(h, p) for h in hs),
                'mean_axis': ang(mean, p)} for k, p in POLES.items()}
    pole = POLES[TO_STORE[hid]]
    m = oa.measure(rows, pole)
    m_mean = oa.measure(rows, None)
    block = dict(m, trips=m['trips'])
    shown = op.printed(m['days'], op.once_around_shown_error(block))
    earned = op.printed(m['days'], op.once_around_error(block))
    out[slug] = {'id': hid, 'fitted_days': fitted, 'samples': len(rows),
                 'start_jd': rows[0][0], 'stop_jd': rows[-1][0],
                 'axis_stray_deg': stray, 'tilt': tilt,
                 'plane_used': TO_STORE[hid], 'measure': m,
                 'refused': oa.refused(m), 'measure_mean_plane_days': m_mean['days'],
                 'earned_text': earned['text'], 'shown_text': shown['text'],
                 'typed': TYPED[hid]}
    print(slug, 'tilt to-store %.3f (median %.3f)' % (tilt[TO_STORE[hid]]['mean_axis'], tilt[TO_STORE[hid]]['median']),
          'P %.7f halves %.7f %.7f trips %d err %.2e shown %s earned %s typed %s stray %.3f refused %s' % (
              m['days'], m['halves'][0], m['halves'][1], m['trips'], m['error_days'],
              shown['text'], earned['text'], TYPED[hid], stray, oa.refused(m)), flush=True)
open(sys.argv[4], 'w').write(json.dumps(out, indent=1))
