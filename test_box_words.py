"""
test_box_words.py - Earth's crust's and the Sun's photosphere's boxes, held to
their approved words and to their sources.

WHAT IT CHECKS (L-588)

    1. TO THE LETTER. Every sentence each box prints is, in order, a "V:"
       sentence of documentation/WORDS_L588_crust_photosphere_20261223.md, in
       the same part: what we see, what we measure, what we infer. A sentence
       that differs, is missing or is extra is named, with its row. The box
       is read from SHELL_CONFIGS' hover_text, and the checkbox tooltip and
       the plot entry's own tooltip must be the same text.
    2. SOURCES. Every sentence has a source in the box's list, and every
       source ends in a web address (planet_visualization_utilities'
       source_problems and box_sources). The only sentences let off are those
       that say what our ball shows, and each must begin "This ball shows".

    3. THE COMMA (L-600), in all ten surfaces' boxes, the eight planets'
       too: surface_box's rule. A figure from 1,000 up has its thousands
       comma, but one with exactly three decimals has none, since
       "3,390.219" reads like three million. A year is let off only after
       a word of YEAR_AFTER or before one of YEAR_BEFORE.

THE PLANTED FAULTS, each caught by its own name

    one word changed in one sentence             WORDS DIFFER
    one sentence taken out                       WORDS DIFFER
    a source taken off the one sentence it had   NO SOURCE
    a source naming a sentence that is not there sentence 99
    a sentence let off that shows no ball        LET OFF
    Mars's equator radii given commas            READS LIKE MILLIONS
    Mercury's comma taken out                    NO COMMA
    a year-like figure's comma taken out         NO COMMA

documentation/check_L558_surface_words.py holds the eight planets' boxes to
their own words file; their sources are L-610.

The last line starts "BOX WORDS:", which the maintenance run quotes.

Run (VS Code Run button, or):
    python test_box_words.py

Role: devtool
Domain: dev_tools

Module created: December 23, 2026 with Anthropic's Claude Opus 5.6 (L-588,
the orrery's half).
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-600:
part 3, the comma and its one exception, in all ten boxes).
"""
import os
import re
import sys

import earth_visualization_shells as earth
import solar_visualization_shells as sun
from planet_visualization_utilities import (SURFACE_BOX_PARTS, box_sources,
                                            source_problems)
from shell_configs import SHELL_CONFIGS

ROOT = os.path.dirname(os.path.abspath(__file__))
WORDS = os.path.join(ROOT, 'documentation',
                     'WORDS_L588_crust_photosphere_20261223.md')
HEADINGS = ('What we see', 'What we measure', 'What we infer')
# (name, row prefix, body, shell, the text's one home, its sources, let off)
BOXES = (
    ("Earth's crust", 'EA', 'Earth', 'crust', earth.earth_crust_info,
     earth.EARTH_CRUST_SOURCES, {'see': (2,)}),
    ("the Sun's photosphere", 'SU', 'Sun', 'photosphere', sun.photosphere_info,
     sun.PHOTOSPHERE_SOURCES, {'see': (3,)}),
)


# The ten surfaces' boxes the comma is read in: (body, shell).
SURFACES = tuple((b, 'crust') for b in ('Mercury', 'Venus', 'Earth', 'Mars',
                                        'Pluto')) + tuple(
    (b, 'one_bar_level') for b in ('Jupiter', 'Saturn', 'Uranus', 'Neptune')
) + (('Sun', 'photosphere'),)
FIGURE = re.compile(r'(?<![\d.,])(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(?!\d)')
YEAR_AFTER = ('in', 'since', 'of', 'until', 'by')       # "in 2015"
YEAR_BEFORE = ('study', "study's", 'paper', 'model', 'analysis')  # "a 2015 study"


def approved(prefix, path=WORDS):
    """[(part, row id, sentence)] of one box, in the words file's order."""
    part, row, rows = None, None, []
    for line in open(path, encoding='utf-8').read().split('\n'):
        if line.capitalize() in HEADINGS:
            part, row = HEADINGS.index(line.capitalize()), None
            continue
        found = re.match(r'^- ([A-Z]{2}-\d[a-z]) V: (.*)$', line)
        if found:
            row = None
            if found.group(1).startswith(prefix):
                row = [part, found.group(1), found.group(2)]
                rows.append(row)
        elif re.match(r'^  (Q:|REWORDED|CORRECTED)', line):
            row = None
        elif row is not None and line.startswith('  '):
            row[2] += ' ' + line.strip()
        else:
            row = None
    return [(p, rid, s) for p, rid, raw in rows
            for s in re.split(r'(?<=[.])\s+(?=[A-Z])', raw)]


def printed(text):
    """[(part, sentence)] of a box as it prints, its lines joined again."""
    part, out = None, []
    for line in text.replace('<br>', '\n').split('\n'):
        if line in HEADINGS:
            part = HEADINGS.index(line)
        elif line.startswith('- '):
            out.append([part, line[2:]])
        elif line.startswith('  ') and out:
            out[-1][1] += ' ' + line[2:]
        elif line.strip():
            out.append([None, line])
    return [tuple(s) for s in out]


def check_words(name, want, text):
    got, findings = printed(text), []
    for i in range(max(len(want), len(got))):
        p, rid, w = want[i] if i < len(want) else (None, '(none)', None)
        gp, g = got[i] if i < len(got) else (None, None)
        if (p, w) != (gp, g):
            findings.append('WORDS DIFFER: %s, row %s: the words file has %r, '
                            'the box prints %r' % (name, rid, w, g))
    return findings


def check_commas(name, text):
    """([finding], figures from 1,000 up, those let off as years)."""
    findings, big, years = [], 0, 0
    for _part, sentence in printed(text):
        for m in FIGURE.finditer(sentence):
            whole, decimals = m.group(1), m.group(2) or ''
            if int(whole.replace(',', '')) < 1000:
                continue
            big += 1
            three = len(decimals) == 4      # the point and three figures
            if ',' in whole and three:
                findings.append('READS LIKE MILLIONS: %s: %s, a comma and '
                                'exactly three decimals, in %r'
                                % (name, m.group(0), sentence))
            elif ',' not in whole and not three:
                before = sentence[:m.start()].lower().split()[-1:]
                after = sentence[m.end():].lower().split()[:1]
                if not decimals and len(whole) == 4 and (
                        (before and before[0] in YEAR_AFTER)
                        or (after and after[0] in YEAR_BEFORE)):
                    years += 1
                    continue
                findings.append('NO COMMA: %s: %s in %r'
                                % (name, m.group(0), sentence))
    return findings, big, years


def surface_text(body, shell):
    return SHELL_CONFIGS[body][shell]['hover_text']


def check_sources(name, sources, let_off, text):
    parts = [[s for p, s in printed(text) if p == n] for n in range(3)]
    findings = ['%s: %s' % (name, p)
                for p in source_problems(sources, let_off, *parts)]
    for part, numbers in let_off.items():
        for n in numbers:
            sentence = parts[SURFACE_BOX_PARTS.index(part)][n - 1]
            if not sentence.startswith('This ball shows'):
                findings.append('%s: LET OFF with no source, and it is not '
                                'about our ball: %r' % (name, sentence))
    if not findings:
        for entry in box_sources(sources):
            if not (entry['text'] and re.match(r'https?://\S+$', entry['url'])):
                findings.append('%s: a source with no text or address: %r'
                                % (name, entry))
    return findings


def planted():
    """[(label, wanted words, findings)] of each fault, on copies."""
    name, prefix, _b, _s, text, sources, let_off = BOXES[0]
    want = approved(prefix)
    one = text.replace('solid crust', 'hard crust', 1)
    out = text.replace('- This boundary is called the Moho.\n', '', 1)
    bare = [dict(s) for s in sources]
    for s in bare:
        if s.get('infer') == (5,):
            s['infer'] = (4,)
    far = [dict(s) for s in sources]
    far[0]['see'] = (1, 99)
    mars = re.sub(r'(?<!\d)3(\d{3}\.\d{3})', r'3,\1',
                  surface_text('Mars', 'crust'))
    mercury = surface_text('Mercury', 'crust').replace('2,439.4', '2439.4', 1)
    granules = surface_text('Sun', 'photosphere').replace('1,050', '1050', 1)
    return (
        ('one word changed', 'WORDS DIFFER', check_words(name, want, one)),
        ('one sentence taken out', 'WORDS DIFFER', check_words(name, want, out)),
        ('a source taken off its sentence', 'NO SOURCE',
         check_sources(name, bare, let_off, text)),
        ('a source for a sentence not there', 'sentence 99',
         check_sources(name, far, let_off, text)),
        ('a sentence let off that shows no ball', 'LET OFF',
         check_sources(name, sources, {'see': (2, 3)}, text)),
        ("Mars's equator radii given commas", 'READS LIKE MILLIONS',
         check_commas('Mars', mars)[0]),
        ("Mercury's comma taken out", 'NO COMMA',
         check_commas('Mercury', mercury)[0]),
        ("a year-like figure's comma taken out", 'NO COMMA',
         check_commas('Sun', granules)[0]),
    )


def main():
    problems, counts = [], []
    faults = planted()
    for label, wanted, findings in faults:
        hits = [f for f in findings if wanted in f]
        print('planted: %-38s %s' % (label, 'caught (%s)' % hits[0][:110]
                                     if hits else 'NOT CAUGHT'))
        if not hits:
            problems.append('planted fault not caught: %s' % label)
    for name, prefix, body, shell, text, sources, let_off in BOXES:
        want, config = approved(prefix), SHELL_CONFIGS[body][shell]
        found = check_words(name, want, config['hover_text'])
        for where in ('hover_text', 'tooltip'):
            if config[where].replace('<br>', '\n') != text:
                found.append("%s: the plot entry's %s is not the one text"
                             % (name, where))
        found += check_sources(name, sources, let_off, text)
        problems += found
        counts.append('%s %d sentences, %d sources'
                      % (name, len(want), len(box_sources(sources))))
        if not want:
            problems.append('%s: no row read from the words file' % name)
    figures = let = 0
    for body, shell in SURFACES:
        found, big, years = check_commas(body, surface_text(body, shell))
        problems += found
        figures, let = figures + big, let + years
    counts.append("the comma in %d surfaces' boxes, %d figures from 1,000 up, "
                  '%d of them years' % (len(SURFACES), figures, let))
    for p in problems:
        print('FAIL: %s' % p)
    if problems:
        print('BOX WORDS: FAIL -- %d problem(s)' % len(problems))
        return 1
    print('BOX WORDS: PASS -- %s; %d of %d planted faults caught'
          % ('; '.join(counts), len(faults), len(faults)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
