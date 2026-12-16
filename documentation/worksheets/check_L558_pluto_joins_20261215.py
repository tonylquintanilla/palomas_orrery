"""L-558 (the folds after Mars), Pluto's two joins and one line on Tharsis: quotations on their pages.

Written 2026-12-15 with Anthropic's Claude Opus 5.5, a research session
in Claude Code, by documentation/COORD_L558_pluto_joins_search_brief_20261215.md.
A copy of check_L558_words_recheck_20261215.py, changed: its own pages
folder, the sources this search opened (the eight the brief names, then
any new page tried), the strings this search quotes in place of that
check's eleven, a plant of one changed word in two strings, and the
transcription check made against this search's report.

Second round, 2026-12-16 (J2 only, at most six more pages, by Tony's
prompt of that night): the leads the report's "Not chased" lists, and
the page that answered; their strings, and one more planted change.

Run from the orrery folder:
    python -I -W ignore documentation/worksheets/check_L558_pluto_joins_20261215.py <command>
Commands:
    fetch     save the pages to the session's scratch folder (fresh)
    plant     show the check can fail (one word changed in two strings)
    check     match the strings; write check_L558_pluto_joins_20261215.json
    context   print every passage of a page matching a pattern:
              context <SOURCE> <regex> [width]

The normalisation and matching are the second read's own functions,
imported from check_L558_quotations_20261214.py (its rules 1 to 15),
left as it is. That file's SHA-256 is written into the JSON.
"""
import hashlib
import json
import os
import re
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_L558_quotations_20261214 as SR  # noqa: E402  the second read

ORRERY = os.path.abspath(os.path.join(HERE, '..', '..'))
WORDS = os.path.join(ORRERY, 'documentation', 'WORDS_L558_surfaces_rewrite_20261214.md')
BRIEF = os.path.join(ORRERY, 'documentation', 'COORD_L558_pluto_joins_search_brief_20261215.md')
REPORT = os.path.join(ORRERY, 'documentation', 'REPORT_L558_pluto_joins_search_20261215.md')
SR_PY = os.path.join(HERE, 'check_L558_quotations_20261214.py')
OUT_JSON = os.path.join(HERE, 'check_L558_pluto_joins_20261215.json')
PAGES_DIR = os.environ.get(
    'L558P_PAGES',
    r'C:\Users\tonyq\AppData\Local\Temp\claude\s\372267712667\scratchpad\L558p_pages')
SR.PAGES_DIR = PAGES_DIR  # the imported loader reads this folder's manifest

# ---------------------------------------------------------------------
# The sources. The eight the brief names: addresses from the first
# check's JSON "pages" record (check_L558_words_20261214.json) and the
# second read's SOURCES (check_L558_quotations_20261214.py).
# ---------------------------------------------------------------------
SOURCES = {
    'FROZEN_PLAINS': ['https://www.nasa.gov/news-release/nasas-new-horizons-discovers-frozen-plains-in-the-heart-of-plutos-heart/'],
    'KEANE2016': ['https://doi.org/10.1038/nature20120'],
    'GAZ_SPUTNIK': ['https://planetarynames.wr.usgs.gov/Feature/15669'],
    'MOORE2016': ['https://arxiv.org/pdf/1604.05702', 'https://arxiv.org/abs/1604.05702'],
    'MCKINNON': ['https://pubmed.ncbi.nlm.nih.gov/27251279/'],
    'TRILLING': ['https://pmc.ncbi.nlm.nih.gov/articles/PMC4720356/'],
    'NIMMO2016': ['https://arxiv.org/abs/1903.05574'],
    'SMITH1999_REC': ['https://authors.library.caltech.edu/52119'],
    # New pages, opened only for a statement still not found (the brief's
    # step 2, at most six for each statement). J1 and J2:
    'IAU1704': ['https://iauarchive.eso.org/news/pressreleases/detail/iau1704/'],
    'NASA_NAMES2017': ['https://www.nasa.gov/solar-system/pluto-features-given-first-official-names'],
    'JPL_PIA21944': ['https://www.jpl.nasa.gov/images/pia21944-first-official-pluto-feature-names/'],
    'MIT_NEWS2016': ['https://news.mit.edu/2016/new-horizons-water-ice-ocean-pluto-1116'],
    'NASA_HEART': ['https://www.nasa.gov/image-article/plutos-heart/'],
    # J2 only, the second round (2026-12-16): the leads the report lists
    # under "Not chased", at most six more pages.
    'WHITE2017': ['https://ui.adsabs.harvard.edu/abs/2017Icar..287..261W/abstract',
                  'https://www.boulder.swri.edu/~layoung/eprint/White+2017_Icarus_287_261.pdf'],
    'HAMILTON2016': ['https://www.nature.com/articles/nature20586.pdf'],
    'IAU1704_B': ['https://www.iau.org/news/pressreleases/detail/iau1704'],
    'IAU1704_C': ['https://www.iau.org/Iau/News/PR2017/pluto-features-first-official-names.aspx'],
    'BERTRAND2016': ['https://www.nature.com/articles/nature19337'],
    # J3:
    'JPL_PIA00408': ['https://www.jpl.nasa.gov/images/pia00408-tharsis/'],
}

# ---------------------------------------------------------------------
# The strings this search quotes: (statement, source, the page's words).
# Each is checked to stand in this search's report, so the report's
# table and this list are one.
# ---------------------------------------------------------------------
STRINGS = [
    # Found: one string for each statement found.
    ('J1', 'MIT_NEWS2016', 'During its flyby of Pluto, New Horizons collected measurements of surface features, including the dimensions of Pluto\'s bright, heart-shaped region. In particular, the spacecraft focused on a circular region in its left "ventricle," named Sputnik Planitia, which is thought to be a giant impact basin.'),
    ('J2b', 'MOORE2016', 'the ~1000 km wide uncratered plain, Sputnik Planum (SP), centered on the EH'),
    ('J3', 'JPL_PIA00408', 'The Tharsis bulge encompasses the most intensely and most recently active volcanic region of the planet.'),
    # What the pages tried do say, where a statement is not found or a
    # page came near: matched too, so the report's words are the pages'.
    ('J1-said', 'FROZEN_PLAINS', 'In the center left of Pluto\'s vast heart-shaped feature - informally named "Tombaugh Regio" - lies a vast, craterless plain'),
    ('J1-said', 'FROZEN_PLAINS', "This frozen region is north of Pluto's icy mountains and has been informally named Sputnik Planum (Sputnik Plain), after Earth's first artificial satellite."),
    ('J1-said', 'KEANE2016', 'The interior of Sputnik Planitia is characterized by a smooth, craterless plain three to four kilometres beneath the surrounding rugged uplands'),
    ('J2-said', 'KEANE2016', 'Reorientation and faulting of Pluto due to volatile loading within Sputnik Planitia'),
    ('J2-said', 'KEANE2016', 'Reorientation and faulting of Pluto due to the progressive loading of Sputnik Planum'),
    ('J2-said', 'NIMMO2016', 'The deep nitrogen-covered Sputnik Planitia (SP; informal name) basin on Pluto'),
    ('J2-said', 'NASA_NAMES2017', 'Sputnik Planitia is a large plain named for Sputnik 1, the first space satellite, launched by the Soviet Union in 1957.'),
    ('J2-said', 'NASA_NAMES2017', 'The New Horizons science team had been using these and other place names informally'),
    ('J2-said', 'NASA_HEART', 'Sputnik Planum is the informal name of the smooth, light-bulb shaped region on the left of this composite of several New Horizons images of Pluto.'),
    ('J3-said', 'SMITH1999_REC', 'Dominant features include the low northern hemisphere, the Tharsis province, and the Hellas impact basin.'),
    # Second round, 2026-12-16: J2 only.
    ('J2', 'BERTRAND2016', 'This points to atmospheric-topographic processes as the origin of the prominent equatorial N2 glacier known as Sputnik Planitia (formerly Sputnik Planum).'),
    ('J2-said', 'BERTRAND2016', '"Sputnik Planum" was replaced with "Sputnik Planitia" throughout, and ref. 13 was updated.'),
    ('J2-said', 'WHITE2017', 'The geology and stratigraphy of the feature on Pluto informally named Sputnik Planitia is documented through geologic mapping at 1:2,000,000 scale.'),
    ('J2-said', 'WHITE2017', 'Note that all feature names used in this paper are presently informal.'),
    ('J1-said', 'WHITE2017', 'The high albedo plains of Sputnik Planitia, which have an area of 870,000 km2 and form the western lobe of the heart-shaped region dubbed Tombaugh Regio'),
    ('J1-said', 'HAMILTON2016', 'Sputnik Planitia, the informally named western lobe of the white heart-shaped feature, is approximately 1,000 km across'),
    ('J2-said', 'HAMILTON2016', "Formation of the Sputnik Planum basin and the thickness of Pluto's subsurface ocean"),
    ('J2-said', 'IAU1704_C', 'Sputnik Planitia is a large plain named after Sputnik 1, the first space satellite, launched by the Soviet Union in 1957.'),
    ('J2-said', 'IAU1704_C', 'Other names had been used informally by the New Horizons science team'),
]

# One word changed in two strings: a check that cannot fail is not passing.
PLANTS = [
    ('J3', 'JPL_PIA00408',
     'The Tharsis bulge encompasses the most intensely and most recently active volcanic region of the planet.',
     'The Tharsis bulge encompasses the most intensely and most recently active tectonic region of the planet.'),
    ('J1', 'MIT_NEWS2016',
     'During its flyby of Pluto, New Horizons collected measurements of surface features, including the dimensions of Pluto\'s bright, heart-shaped region. In particular, the spacecraft focused on a circular region in its left "ventricle," named Sputnik Planitia, which is thought to be a giant impact basin.',
     'During its flyby of Pluto, New Horizons collected measurements of surface features, including the dimensions of Pluto\'s bright, heart-shaped region. In particular, the spacecraft focused on a circular region in its right "ventricle," named Sputnik Planitia, which is thought to be a giant impact basin.'),
    # Second round, 2026-12-16: one planted change, in the J2 string.
    ('J2', 'BERTRAND2016',
     'This points to atmospheric-topographic processes as the origin of the prominent equatorial N2 glacier known as Sputnik Planitia (formerly Sputnik Planum).',
     'This points to atmospheric-topographic processes as the origin of the prominent equatorial N2 glacier known as Sputnik Planitia (also Sputnik Planum).'),
]


def _flat(path):
    with open(path, encoding='utf-8') as f:
        return SR.norm_quote(re.sub(r'\s+', ' ', f.read()))


def check_transcription():
    """Every string stands in this search's report, so the report's
    table and this list are one. Returns the misses."""
    rep = _flat(REPORT)
    return [(r, t) for r, k, t in STRINGS if SR.norm_quote(t) not in rep]


# ---------------------------------------------------------------------
# FETCH, the same route as the first check's: one plain download each
# ---------------------------------------------------------------------
UA = 'L558-pluto-joins/1.0 (a one-off check of quotations; python-requests)'


def cmd_fetch(only=None):
    import requests
    os.makedirs(PAGES_DIR, exist_ok=True)
    man_path = os.path.join(PAGES_DIR, 'manifest.json')
    man = json.load(open(man_path)) if os.path.exists(man_path) else {}
    for key in sorted(SOURCES):
        if only and key not in only:
            continue
        for n, url in enumerate(SOURCES[key]):
            mk = '%s#%d' % (key, n)
            if mk in man and man[mk].get('ok') and not only:
                continue
            rec = {'key': key, 'url': url, 'route': 'download',
                   'fetched_utc': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}
            try:
                r = requests.get(url, headers={'User-Agent': UA}, timeout=90,
                                 allow_redirects=True)
                ctype = r.headers.get('Content-Type', '')
                ext = 'pdf' if r.content[:5] == b'%PDF-' else 'html'
                fn = '%s__%d.%s' % (key, n, ext)
                with open(os.path.join(PAGES_DIR, fn), 'wb') as f:
                    f.write(r.content)
                rec.update({'status': r.status_code, 'final_url': r.url,
                            'content_type': ctype, 'file': fn, 'bytes': len(r.content),
                            'sha256': hashlib.sha256(r.content).hexdigest()})
                ok = r.status_code == 200
                if ok:
                    texts, _ = SR.extract_texts(os.path.join(PAGES_DIR, fn), ctype)
                    words = max(len(t.split()) for t in texts)
                    rec['words'] = words
                    if words < 40:
                        ok = False
                        rec['reason'] = 'the page holds only %d words of text' % words
                else:
                    rec['reason'] = 'HTTP %d' % r.status_code
                rec['ok'] = ok
            except Exception as e:  # reported, never dropped
                rec.update({'ok': False, 'reason': '%s: %s' % (type(e).__name__, str(e)[:160])})
            man[mk] = rec
            print('%-16s %-4s %8s %s %s' % (mk, 'ok' if rec['ok'] else 'FAIL',
                                            rec.get('bytes', '-'), rec.get('status', '-'),
                                            rec.get('reason', '')))
            json.dump(man, open(man_path, 'w'), indent=1)
            time.sleep(1.0)


def match(key, text):
    return SR.match_one(SR.norm_quote(text), key)


def cmd_plant(quiet=False):
    res = []
    for r, key, good, bad in PLANTS:
        g = match(key, good)
        b = match(key, bad)
        caught = g['outcome'] == 'FOUND' and b['outcome'] != 'FOUND'
        res.append({'row': r, 'source': key, 'as_given': good, 'as_given_outcome': g['outcome'],
                    'changed': bad, 'changed_outcome': b['outcome'],
                    'changed_detail': b.get('differs') or b.get('reason'),
                    'caught': caught})
        if not quiet:
            print('%s %s: as given -> %s; changed -> %s %s%s' % (
                r, key, g['outcome'], b['outcome'], json.dumps(b.get('differs') or b.get('reason')),
                '' if caught else '  NOT CAUGHT'))
    return res


def cmd_context(key, pattern, width=220):
    """Every passage of a source's page text that matches a pattern, with
    its place in the text (character offset, and of how many)."""
    pages = SR.load_pages().get(key) or []
    rx = re.compile(pattern)
    for p in pages:
        if not p['ok']:
            print(key, 'NOT REACHED', p['url'], p['reason'])
            continue
        v = p['variants'][0]
        hits = list(rx.finditer(v))
        print('== %s %s: %d characters, %d matches of %r' % (key, p['url'], len(v), len(hits), pattern))
        for m in hits:
            i, j = m.start(), m.end()
            line = '@%d: ...%s[[%s]]%s...' % (i, v[max(0, i - width):i], v[i:j], v[j:j + width])
            print(line.encode('ascii', 'backslashreplace').decode('ascii'))


def cmd_check():
    miss = check_transcription()
    if miss:
        for r, t in miss:
            print('NOT IN THE BRIEF:', r, t[:80])
        sys.exit('stopped: the list is not the report\'s')
    out = []
    for r, key, text in STRINGS:
        res = match(key, text)
        out.append({'row': r, 'source': key, 'text': text, 'outcome': res['outcome'], 'result': res})
    plants = cmd_plant(quiet=True)
    man = json.load(open(os.path.join(PAGES_DIR, 'manifest.json')))
    with open(SR_PY, 'rb') as f:
        sr_sha = hashlib.sha256(f.read()).hexdigest()
    doc = {'built_on': 'first round: orrery 7a94c8eedfc8392a73dfe50ce86aeda09c8676dd, website d0831740fc7733a2d6ec036e80518d7aedd6fb8e; second round (2026-12-16): orrery 8861aa25ac26694974e56b58c2f8b802b9d4a636 (GitHub one nightly data commit ahead, 18e46269a0929bb4f5771ef88e9fb3275dbc5788), website f909903562dc9a08952ab463f797a8f992f0d938',
           'brief': os.path.basename(BRIEF), 'report': os.path.basename(REPORT), 'pages_dir': PAGES_DIR,
           'rules': 'the second read\'s rules 1 to 15, imported',
           'second_read_script_sha256': sr_sha,
           'strings_compared': len(out), 'plants': plants, 'results': out, 'pages': man}
    with open(OUT_JSON, 'w', encoding='ascii', newline='\n') as f:
        json.dump(doc, f, indent=1, ensure_ascii=True)
        f.write('\n')
    from collections import Counter
    print('strings compared:', len(out), ' outcomes:', dict(Counter(o['outcome'] for o in out)))
    for o in out:
        res = o['result']
        shown = (res.get('context') or [res.get('nearest') or res.get('reason')])[0]
        print('%-6s %-13s %-17s %s' % (o['row'], o['source'], o['outcome'],
                                      str(shown).encode('ascii', 'backslashreplace').decode('ascii')))
        if res.get('differs'):
            print('       differs:', res['differs'])
    print('plants caught: %d of %d' % (sum(p['caught'] for p in plants), len(plants)))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'fetch':
        cmd_fetch(sys.argv[2:] or None)
    elif cmd == 'plant':
        cmd_plant()
    elif cmd == 'check':
        cmd_check()
    elif cmd == 'context':
        cmd_context(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 220)
    else:
        sys.exit('unknown command ' + cmd)
