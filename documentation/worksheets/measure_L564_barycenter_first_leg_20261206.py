"""The first leg of L-564's readings: which barycenter a moon file carries.

For each planet, three questions to Horizons, vectors, ecliptic of J2000,
km, 00:00 TDB on each date: the planet from the Sun (500@10), the planet
from its barycenter (500@<bary>), and the barycenter asked alone from the
Sun. The planet from the Sun less the planet from its barycenter is the
barycenter the planet's own file carries; it is compared with the
barycenter Horizons gives alone. Each answer's "{source: ...}" label is
kept. Filed by the review of Dec 5 (REVIEW_L558_uranus_design_record_20261205.md,
point 7): the findings' 1,232 km and 0.000 km had no filed measure.

Usage: python -I measure_L564_barycenter_first_leg_20261205.py <out.json> planet:bary ...
Run Dec 5, 2026 as: ... <out.json> 799:7 699:6 599:5
Writes only <out.json>.
"""
import json
import math
import sys
import urllib.parse
import urllib.request

API = 'https://ssd.jpl.nasa.gov/api/horizons.api'
DATES = ['2026-12-06', '2026-12-07']


def ask(command, centre):
    q = {
        'format': 'text', 'COMMAND': "'%s'" % command, 'CENTER': "'%s'" % centre,
        'EPHEM_TYPE': 'VECTORS', 'START_TIME': "'%s'" % DATES[0],
        'STOP_TIME': "'%s'" % DATES[-1], 'STEP_SIZE': "'1 d'",
        'REF_PLANE': 'ECLIPTIC', 'REF_SYSTEM': 'ICRF', 'VEC_TABLE': '1',
        'OUT_UNITS': 'KM-S', 'CSV_FORMAT': 'YES', 'TIME_TYPE': 'TDB',
        'OBJ_DATA': 'NO',
    }
    url = API + '?' + urllib.parse.urlencode(q)
    with urllib.request.urlopen(url, timeout=60) as r:
        text = r.read().decode('utf-8', 'replace')
    source = [l.strip() for l in text.splitlines() if 'Target body name' in l]
    body = text.split('$$SOE')[1].split('$$EOE')[0]
    rows = []
    for line in body.strip().splitlines():
        p = [x.strip() for x in line.split(',')]
        rows.append({'cal': p[1], 'xyz': [float(p[2]), float(p[3]), float(p[4])]})
    return {'source': source[0] if source else None, 'url': url, 'rows': rows}


def main():
    out = sys.argv[1]
    result = {'dates': DATES, 'planets': {}}
    for arg in sys.argv[2:]:
        planet, bary = arg.split(':')
        from_sun = ask(planet, '500@10')
        from_bary = ask(planet, '500@' + bary)
        bary_alone = ask(bary, '500@10')
        compared = []
        for i in range(len(DATES)):
            carried = [from_sun['rows'][i]['xyz'][k] - from_bary['rows'][i]['xyz'][k]
                       for k in range(3)]
            diff = [carried[k] - bary_alone['rows'][i]['xyz'][k] for k in range(3)]
            compared.append({'cal': from_sun['rows'][i]['cal'],
                             'carried_minus_alone_km': diff,
                             'apart_km': math.sqrt(sum(d * d for d in diff))})
            print('%s %s  carried minus alone %s km, apart %.3f km'
                  % (planet, compared[-1]['cal'], ['%.3f' % d for d in diff],
                     compared[-1]['apart_km']))
        print('  ', from_sun['source'], '|', from_bary['source'], '|', bary_alone['source'])
        result['planets'][planet] = {'barycenter': bary, 'from_sun': from_sun,
                                     'from_barycenter': from_bary,
                                     'barycenter_alone': bary_alone,
                                     'compared': compared}
    with open(out, 'w', encoding='ascii', newline='\n') as f:
        json.dump(result, f, indent=1)


if __name__ == '__main__':
    main()
