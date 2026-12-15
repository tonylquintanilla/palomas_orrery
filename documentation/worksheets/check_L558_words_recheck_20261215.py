"""Second check of L-558's surface words, Part B: eleven page strings on their pages.

Written 2026-12-15 with Anthropic's Claude Opus 5.5, a check session in
Claude Code, by documentation/COORD_L558_surfaces_words_recheck_brief_20261215.md.
A copy of check_L558_words_20261214.py, changed: its own pages folder,
the nine sources Part B needs (addresses from the first check's pages
record and the second read's list), the brief's eleven strings in place
of the first check's quotations, a plant of one changed word in two
strings, and a context command for the two questions that are not a
string (UR-5a's "F" profile, MA-3b's join).

Run from the orrery folder:
    python -I -W ignore documentation/worksheets/check_L558_words_recheck_20261215.py <command>
Commands:
    fetch     save the nine pages to the session's scratch folder (fresh)
    plant     show the check can fail (one word changed in two strings)
    check     match the strings; write check_L558_words_recheck_20261215.json
    context   print every passage of a page matching a pattern:
              context <SOURCE> <regex> [width]

The normalisation and matching are the second read's own functions,
imported from check_L558_quotations_20261214.py (its rules 1 to 15), as
the first check imported them. That file's SHA-256 is written into the
JSON.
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
BRIEF = os.path.join(ORRERY, 'documentation', 'COORD_L558_surfaces_words_recheck_brief_20261215.md')
SR_PY = os.path.join(HERE, 'check_L558_quotations_20261214.py')
OUT_JSON = os.path.join(HERE, 'check_L558_words_recheck_20261215.json')
PAGES_DIR = os.environ.get(
    'L558R_PAGES',
    r'C:\Users\tonyq\AppData\Local\Temp\claude\s\029927245605\scratchpad\L558r_pages')
SR.PAGES_DIR = PAGES_DIR  # the imported loader reads this folder's manifest

# ---------------------------------------------------------------------
# The nine sources. Addresses: the first check's JSON "pages" record
# (check_L558_words_20261214.json) for seven; the second read's SOURCES
# for SEIFF1998 and HELLED2025, which are (G) sources.
# ---------------------------------------------------------------------
SOURCES = {
    'JPL_GENESIS': ['https://genesis.jpl.nasa.gov/background'],
    'ESA_BEPI_SCI': ['https://sci.esa.int/web/bepicolombo/-/59928-science-with-bepicolombo'],
    'MOLA2001_REC': ['https://authors.library.caltech.edu/27881'],
    'KNAPMEYER': ['https://pubmed.ncbi.nlm.nih.gov/34437117/'],
    'MIGUEL2023': ['https://arxiv.org/pdf/2302.07656'],
    'SEIFF1998': ['http://earthref.org/ERR/61065/'],
    'FLETCHER2021': ['https://arxiv.org/pdf/2105.06377'],
    'HELLED2025': ['https://arxiv.org/html/2504.18219v1'],
    'ORTON2014': ['https://www.arxiv.org/pdf/1407.2120'],
}

# ---------------------------------------------------------------------
# The strings, as the brief's Part B table prints them. Each is checked
# to stand in the brief (so the list is the brief's and not a retyping)
# and, where the words file quotes it, in the words file too.
# ---------------------------------------------------------------------
STRINGS = [
    ('GI-3x', 'JPL_GENESIS', 'a signal transmitted by the global positioning system (GPS) and received by a low-Earth orbiter'),
    ('ME-5c', 'ESA_BEPI_SCI', "BepiColombo will map Mercury's surface features--craters in particular--and explore surface deposits."),
    ('MA-3b', 'MOLA2001_REC', 'has measured the topography'),
    ('MA-3b', 'MOLA2001_REC', 'to produce global data sets'),
    ('MA-5b', 'KNAPMEYER', 'the crust beneath the InSight landing site'),
    ('JU-4b', 'MIGUEL2023', 'in situ measurements of the Galileo probe in'),
    ('JU-4c', 'SEIFF1998', 'during entry and descent of the Galileo probe'),
    ('JU-5e', 'MIGUEL2023', 'all these measurements provide local estimations of the temperature, and it is unclear how representative of the mean values in the entire planet they are.'),
    ('UR-2c', 'FLETCHER2021', 'Multi-spectral observations from Voyager, ground-based observatories, and space telescopes'),
    ('UR-5c', 'HELLED2025', 'Empirical models of Uranus and Neptune suggest that the interiors are non-adiabatic and that the planets do not consist of distinct layers.'),
]

# One word changed in two strings: a check that cannot fail is not passing.
PLANTS = [
    ('JU-5e', 'MIGUEL2023',
     'all these measurements provide local estimations of the temperature, and it is unclear how representative of the mean values in the entire planet they are.',
     'all these measurements provide global estimations of the temperature, and it is unclear how representative of the mean values in the entire planet they are.'),
    ('MA-5b', 'KNAPMEYER',
     'the crust beneath the InSight landing site',
     'the crust beneath the Viking landing site'),
]


def _flat(path):
    with open(path, encoding='utf-8') as f:
        return SR.norm_quote(re.sub(r'\s+', ' ', f.read()))


def check_transcription():
    """Every string stands in the brief's text, so this list is the
    brief's. Returns the misses."""
    brief = _flat(BRIEF)
    return [(r, t) for r, k, t in STRINGS if SR.norm_quote(t) not in brief]


# ---------------------------------------------------------------------
# FETCH, the same route as the first check's: one plain download each
# ---------------------------------------------------------------------
UA = 'L558-words-recheck/1.0 (a one-off check of quotations; python-requests)'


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
        sys.exit('stopped: the list is not the brief\'s')
    out = []
    for r, key, text in STRINGS:
        res = match(key, text)
        out.append({'row': r, 'source': key, 'text': text, 'outcome': res['outcome'], 'result': res})
    plants = cmd_plant(quiet=True)
    man = json.load(open(os.path.join(PAGES_DIR, 'manifest.json')))
    with open(SR_PY, 'rb') as f:
        sr_sha = hashlib.sha256(f.read()).hexdigest()
    doc = {'built_on': 'orrery af3d1faa53216275d59aa7c6b999d9cfbf229b72, website d0831740fc7733a2d6ec036e80518d7aedd6fb8e',
           'brief': os.path.basename(BRIEF), 'pages_dir': PAGES_DIR,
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
