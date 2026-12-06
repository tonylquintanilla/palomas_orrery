"""Neptune's fold, review point 1 (Dec 6 2026): Nereid's two-halves gap in
once_around.measure at 8 positions a trip (PER_ORBIT, the orrery's) and at
32, the 80-trip span ending today and 30, 365 and 1825 days earlier, in the
ecliptic (Nereid's stored plane). Writes only <out.json>.
Usage: python measure_L558_nereid_once_around_sampling_20261206.py
       <orrery_repo> <slip.json> <out.json>"""
import json, sys
sys.path.insert(0, sys.argv[1])
import once_around as oa  # noqa: E402
FITTED = json.load(open(sys.argv[2]))['nereid']['fitted_period_days']
STOP = 2461380.5
out = []
for back in (0, 30, 365, 1825):
    stop = STOP - back
    for per in (8, 32):
        rows = oa.ask_positions('802', '@899', stop - oa.ORBITS * FITTED, stop, oa.ORBITS * per)
        m = oa.measure(rows, oa.pole_vector(oa.ECLIPTIC))
        h = m['halves']; gap = abs(h[0] - h[1])
        out.append({'days_back': back, 'per_trip': per, 'period_days': m['days'],
                    'halves': h, 'gap_days': gap,
                    'gap_of_limit': gap / (oa.HALVES_LIMIT * m['days']),
                    'trips': m['trips'], 'refused': oa.refused(m)})
        print('ends %5d d back, %2d a trip: P %.4f halves %.4f %.4f gap %.3f d = %.2f of limit trips %d'
              % (back, per, m['days'], h[0], h[1], gap, gap / (oa.HALVES_LIMIT * m['days']), m['trips']), flush=True)
with open(sys.argv[3], 'w', encoding='ascii', newline=chr(10)) as f:
    json.dump({'fitted_days': FITTED, 'stop_jd': STOP, 'rows': out}, f, indent=1)
