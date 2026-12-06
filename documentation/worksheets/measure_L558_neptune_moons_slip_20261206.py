"""Part 1, item 1 of COORD_L558_uranus_fold_brief_20261204.md: Uranus's
moons' slip, measured by the website builder's OWN functions (method
page_place_vs_jpl_v1), against real JPL. A copy of the Saturn fold's
measure_L558_saturn_moons_slip_20261203.py with the moon list and centre
as arguments. Writes nothing in either repository.

Usage: python measure_slip.py <website_repo> <epoch_jd> <out.json> slug:Name:id:parent:centre ...
"""
import json
import sys
import time
import traceback
from pathlib import Path

web = Path(sys.argv[1]).resolve()
epoch_jd = float(sys.argv[2])
out_path = Path(sys.argv[3])
MOONS = [tuple(a.split(':')) for a in sys.argv[4:]]
sys.path.insert(0, str(web / 'tools'))
import gallery_cache_builder as g  # noqa: E402
# SCRATCH ONLY: the builder has no Neptune centre (website 042a91a0); added in
# memory for this measure, as Part 4 would add it. The repository is untouched.
g.CENTER_SLUG_MAP.update({'@899': 'neptune', '899': 'neptune', 'Neptune': 'neptune'})

results = {}
for slug, name, hid, parent, centre in MOONS:
    warns = []
    warn = warns.append
    obj = {'slug': slug, 'name': name, 'horizons_id': hid,
           'id_type': 'majorbody', 'category': 'moon', 'parent': parent,
           'canonical_center': centre, 'center_slug': parent,
           'overrides': {}}
    rec = {'name': name, 'horizons_id': hid, 'epoch_jd': epoch_jd}
    t = time.time()
    try:
        els = g.fetch_elements(hid, 'majorbody', centre, epoch_jd)
        osc = g.build_osculating_block(els, parent, obj, warn)
        rec['a_km'] = float(osc['a_au']) * g.KM_PER_AU
        rec['e'] = float(osc['e'])
        rec['n_deg_per_day'] = osc.get('n_deg_per_day')
        if rec['n_deg_per_day']:
            rec['fitted_period_days'] = 360.0 / float(rec['n_deg_per_day'])
        miss_pts = []
        trust = g.measure_trust(obj, osc, warn, miss_points=miss_pts)
        rec['trust_error'] = trust.get('error')
        r = {'osc_block': osc, 'trust': trust}
        log = {'measured': [], 'not_measured': {}, 'series': {},
               'series_failed': {}, 'ceiling': [], 'seconds': 0.0}
        manifest = {'objects': {slug: ''}}
        g.add_miss_and_series(r, obj, warn, miss_pts, manifest, log)
        rec['miss'] = r.get('miss')
        s = r.get('osculating_series')
        if s:
            rec['series'] = {k: s[k] for k in ('spacing_hours', 'ceiling',
                                                'worst', 'tried', 'samples')}
            rec['series']['n_orbits'] = len(s['orbits'])
        rec['log'] = {k: v for k, v in log.items() if k != 'seconds'}
    except Exception as exc:
        rec['error'] = '%s: %s' % (type(exc).__name__, exc)
        rec['trace'] = traceback.format_exc()[-1500:]
    rec['warns'] = warns
    rec['seconds'] = round(time.time() - t, 1)
    results[slug] = rec
    m = (rec.get('miss') or {}).get('one_orbit', {}).get('worst')
    print(slug, 'ERROR ' + rec['error'] if 'error' in rec else
          ('%.6g deg, %.6f km' % (m['position_deg'], m['position_km']) if m
           else 'no miss'),
          ('series %dh' % rec['series']['spacing_hours']) if rec.get('series')
          else '', flush=True)

out_path.write_text(json.dumps(results, indent=1, default=str), encoding='ascii')
print('wrote', out_path)
