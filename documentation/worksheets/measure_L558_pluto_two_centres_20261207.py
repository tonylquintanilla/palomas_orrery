"""Pluto's fold, Part 1, step 4 (COORD_L558_pluto_fold_brief_20261207.md):
each small moon's osculating orbit asked around the Pluto-Charon
barycentre ('@9') and around Pluto's centre ('@999') at the same moments,
every 4 hours across one of Charon's trips, by the website builder's own
fetch_elements_series. For each centre: e and a, their least and most, and
the farthest point a(1+e). Writes only <out.json>.
Usage: python -I -B two_centres.py <website_repo> <start_jd> <out.json>"""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]).resolve() / 'tools'))
import gallery_cache_builder as g  # noqa: E402
start = float(sys.argv[2])
stop = start + 6.3872
MOONS = [('styx', '905'), ('nix', '902'), ('kerberos', '904'), ('hydra', '903'),
         ('charon', '901')]
out = {'start_jd': start, 'stop_jd': stop, 'step': '4h', 'moons': {}}
for slug, hid in MOONS:
    rec = {}
    for c in ('@9', '@999'):
        rows = g.fetch_elements_series(hid, 'majorbody', c, start, stop, '4h')
        km = g.KM_PER_AU
        es = [r['e'] for r in rows]
        az = [r['a'] * km for r in rows]
        apo = [r['a'] * km * (1 + r['e']) for r in rows]
        rec[c] = {'n': len(rows), 'e_min': min(es), 'e_max': max(es),
                  'e_mean': sum(es) / len(es), 'a_min_km': min(az),
                  'a_max_km': max(az), 'apo_max_km': max(apo),
                  'i_deg': [rows[0]['i'], rows[-1]['i']]}
        print(slug, c, 'n %d e %.4f..%.4f a %.0f..%.0f km apo max %.0f'
              % (len(rows), min(es), max(es), min(az), max(az), max(apo)), flush=True)
    out['moons'][slug] = rec
Path(sys.argv[3]).write_text(json.dumps(out, indent=1), encoding='ascii')
