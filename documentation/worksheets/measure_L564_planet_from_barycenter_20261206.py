"""Worked-out offset of a planet's centre from its system barycenter, checked
against Horizons (L-564, the method of FINDING_L564_jupiter_itself_jup365_20261202.md).

Usage: python -I planet_from_barycenter.py <system> <out.json> [<gm.json>]
system: uranus | saturn | jupiter | neptune (saturn, jupiter and neptune
take their GMs, and may take their two dates, from <gm.json>)
Scratch copy, Dec 5 2026; the same file is filed as a worksheet. Filed again
Dec 6 2026 as measure_L564_planet_from_barycenter_20261206.py, with
Neptune added; the Dec 5 file is left as it was run.
Jupiter added Dec 5 2026 in Part 3 of Uranus's fold, by the review of
that day (REVIEW_L558_uranus_design_record_20261205.md, point 6): its
check of Dec 2 had no filed script. Run as
... jupiter <out.json> measure_L564_planet_from_barycenter_jupiter_gm_20261205.json
Neptune added Dec 6 2026 in Part 2 of Neptune's fold, on Tony's "A" to
its Decision 8. Run as
... neptune <out.json> measure_L564_planet_from_barycenter_neptune_gm_20261206.json
"""
import json
import math
import sys
import urllib.parse
import urllib.request

API = 'https://ssd.jpl.nasa.gov/api/horizons.api'
DATES = ['2026-12-05', '2026-12-06']

# GM, km3/s2, and its uncertainty as the source prints it (formal 1 sigma).
SYSTEMS = {
    'uranus': {
        'planet': '799', 'bary': '7',
        'source': 'Jacobson & Park (2025), AJ 169:65, Table 2, "Current" (formal 1 sigma)',
        'system_gm': (5794560.69, 2.18),
        'moons': {
            '701': ('Ariel', 83.43, 0.56),
            '702': ('Umbriel', 85.40, 0.68),
            '703': ('Titania', 222.80, 1.45),
            '704': ('Oberon', 214.21, 2.14),
            '705': ('Miranda', 4.11, 0.11),
            '715': ('Puck', 0.1275, 0.0425),
        },
    },
    'jupiter': {
        'planet': '599', 'bary': '5',
        'source': None,  # filled from the command line file below
        'system_gm': None,
        'moons': {},
    },
    'neptune': {
        'planet': '899', 'bary': '8',
        'source': None,  # filled from the command line file below
        'system_gm': None,
        'moons': {},
    },
    'saturn': {
        'planet': '699', 'bary': '6',
        'source': None,  # filled from the command line file below
        'system_gm': None,
        'moons': {},
    },
}


def ask(command, centre, start, stop):
    q = {
        'format': 'text', 'COMMAND': "'%s'" % command, 'CENTER': "'500@%s'" % centre,
        'EPHEM_TYPE': 'VECTORS', 'START_TIME': "'%s'" % start, 'STOP_TIME': "'%s'" % stop,
        'STEP_SIZE': "'1 d'", 'REF_PLANE': 'ECLIPTIC', 'REF_SYSTEM': 'ICRF',
        'VEC_TABLE': '1', 'OUT_UNITS': 'KM-S', 'CSV_FORMAT': 'YES', 'TIME_TYPE': 'TDB',
        'OBJ_DATA': 'NO',
    }
    url = API + '?' + urllib.parse.urlencode(q)
    with urllib.request.urlopen(url, timeout=60) as r:
        text = r.read().decode('utf-8', 'replace')
    source = None
    for line in text.splitlines():
        if 'Target body name' in line:
            source = line.strip()
    body = text.split('$$SOE')[1].split('$$EOE')[0]
    rows = []
    for line in body.strip().splitlines():
        parts = [p.strip() for p in line.split(',')]
        rows.append({'jd': float(parts[0]), 'cal': parts[1],
                     'xyz': [float(parts[2]), float(parts[3]), float(parts[4])]})
    return rows, source, url


def main():
    name, out = sys.argv[1], sys.argv[2]
    sysd = SYSTEMS[name]
    if name in ('saturn', 'jupiter', 'neptune'):
        extra = json.load(open(sys.argv[3], encoding='utf-8'))
        sysd['source'] = extra['source']
        sysd['system_gm'] = tuple(extra['system_gm'])
        sysd['moons'] = {k: tuple(v) for k, v in extra['moons'].items()}
    dates = extra.get('dates', DATES) if name in ('saturn', 'jupiter', 'neptune') else DATES
    start, stop = dates[0], dates[-1]
    planet, psrc, purl = ask(sysd['planet'], sysd['bary'], start, stop)
    moons = {}
    for mid, (mname, gm, sig) in sysd['moons'].items():
        rows, src, _ = ask(mid, sysd['planet'], start, stop)
        moons[mid] = {'name': mname, 'gm': gm, 'sigma': sig, 'rows': rows, 'source': src}
    gsys = sysd['system_gm'][0]
    result = {'system': name, 'gm_source': sysd['source'], 'planet_source': psrc,
              'planet_url_example': purl, 'dates': []}
    for i, prow in enumerate(planet):
        worked = [0.0, 0.0, 0.0]
        per_moon = []
        for mid, m in moons.items():
            r = m['rows'][i]['xyz']
            share = m['gm'] / gsys
            for k in range(3):
                worked[k] -= share * r[k]
            dist = math.sqrt(sum(c * c for c in r))
            per_moon.append({'moon': m['name'], 'share': share, 'dist_km': dist,
                             'pull_km': share * dist,
                             'mass_sigma_m': 1000.0 * m['sigma'] / gsys * dist,
                             'source': m['source']})
        served = prow['xyz']
        apart_m = 1000.0 * math.sqrt(sum((worked[k] - served[k]) ** 2 for k in range(3)))
        result['dates'].append({
            'cal': prow['cal'], 'served_km': served,
            'served_len_km': math.sqrt(sum(c * c for c in served)),
            'worked_km': worked, 'worked_len_km': math.sqrt(sum(c * c for c in worked)),
            'apart_m': apart_m, 'moons': per_moon,
            'sum_share': sum(p['share'] for p in per_moon),
            'all_lined_up_km': sum(p['pull_km'] for p in per_moon),
            'mass_sigma_sum_m': sum(p['mass_sigma_m'] for p in per_moon),
        })
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=1)
    for d in result['dates']:
        print(d['cal'], 'served %.4f km  worked %.4f km  apart %.2f m  shares %.4e  lined up %.1f km  mass 1-sigma sum %.1f m'
              % (d['served_len_km'], d['worked_len_km'], d['apart_m'], d['sum_share'],
                 d['all_lined_up_km'], d['mass_sigma_sum_m']))
        for p in d['moons']:
            print('   %-10s share %.4e  dist %12.0f km  pull %8.2f km  mass 1-sigma %7.2f m'
                  % (p['moon'], p['share'], p['dist_km'], p['pull_km'], p['mass_sigma_m']))
    print('planet source:', psrc)
    for m in moons.values():
        print('  ', m['source'])


if __name__ == '__main__':
    main()
