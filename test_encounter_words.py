"""
test_encounter_words.py - Mercury's sodium tail and Hill sphere, and
BepiColombo's story, held to their approved words, sources and rows.

WHAT IT CHECKS (L-529, L-177)

    1. TO THE LETTER. Every bullet of the orrery's two boxes, and every
       sentence encounter_words.py exports for the story, is, in order, a
       line of documentation/WORDS_L529_approved_set_20261225.md, and so is
       every one room_words() exports for the live rooms, whose i panel is
       the orrery's own box. The hover,
       the checkbox tooltip and the plot entry's tooltip are one text.
    2. SOURCES. Every panel sentence has a source with a web address, or
       only says what is drawn; a figure's row is cited behind it.
    3. THE SHORT BOX fits: 19 lines at most of 34 characters, its title
       among them, laid out as the website lays it out.
    4. THE DRAWING FOLLOWS THE ROWS, through the live dispatch: the Hill
       sphere's radius and its dashed circle's; the tail's length, its two
       measured widths, and its direction, away from the Sun; and the plane
       of the circle, Mercury's equator by its axis's two rows.
    5. "Solar activity" is said nowhere in Mercury's texts: no source for it
       was found.

THE PLANTED FAULTS, each caught by its own name

    one word changed in the orrery's box         WORDS DIFFER
    a story sentence taken out                   WORDS DIFFER
    a source taken off the sentence it had       NO SOURCE
    the card's opening with no source            NO SOURCE
    a line of the story's i panel with none      NO SOURCE
    a short box grown by three lines             BOX TOO TALL
    the Hill sphere back at 94.4 radii           HILL SPHERE SIZE
    a tail that opens as a 7 degree cone         TAIL WIDTH
    a tail drawn toward the Sun                  TAIL DIRECTION
    the circle in Venus's equator plane          CIRCLE PLANE
    a room given the story's dated box           WORDS DIFFER

The last line starts "ENCOUNTER WORDS:", which the maintenance run quotes.

Run (VS Code Run button, or):
    python test_encounter_words.py

Role: devtool
Domain: dev_tools

Module created: December 25, 2026 with Anthropic's Claude Opus 5.6 (L-529
and L-177, BepiColombo's build, the orrery's half).
"""
import contextlib
import copy
import io
import math
import os
import re
import sys

import numpy as np
import plotly.graph_objs as go

import constants_new as store
import idealized_orbits
import encounter_words as ew
import mercury_visualization_shells as mercury
import planet_visualization as pv
from planet_visualization_utilities import (SURFACE_BOX_HEADINGS,
                                            SURFACE_BOX_PARTS, box_sources,
                                            surface_box)
from shell_configs import CUSTOM_SHELLS, SHELL_CONFIGS

ROOT = os.path.dirname(os.path.abspath(__file__))
WORDS = os.path.join(ROOT, 'documentation',
                     'WORDS_L529_approved_set_20261225.md')
STORY = 'bepicolombo_arrival'
BOX_LINES, BOX_WIDTH = 19, 34
SUN = (-0.30, 0.10, 0.02)       # AU, Mercury at the center


def approved(path=WORDS):
    """{'orrery / hill_sphere': {'see': [bullet]}} from the words file."""
    out, block, part = {}, None, None
    for line in open(path, encoding='utf-8').read().split('\n'):
        if line.startswith('## '):
            block, part = out.setdefault(line[3:].strip(), {}), None
        elif line.startswith('### ') and block is not None:
            part = block.setdefault(line[4:].strip(), [])
        elif line.startswith('- ') and part is not None:
            part.append(line[2:].strip())
    return out


def printed(text):
    """{part: [bullet]} of a box as it prints, its lines joined again."""
    out, part = {}, None
    for line in text.replace('<br>', '\n').split('\n'):
        if line in SURFACE_BOX_HEADINGS:
            part = out.setdefault(
                SURFACE_BOX_PARTS[SURFACE_BOX_HEADINGS.index(line)], [])
        elif line.startswith('- '):
            part.append(line[2:])
        elif line.strip():
            part[-1] += ' ' + line.strip()
    return out


def orrery_texts():
    return {'orrery / sodium_tail': mercury.mercury_sodium_tail_info,
            'orrery / hill_sphere': mercury.mercury_hill_sphere_info}


def everything(texts, story, rooms):
    """The same shape as approved(), from the code. A room's panel answers to
    the orrery's block, so it is held under that name beside the box."""
    out = dict((name, printed(text)) for name, text in texts.items())
    for key, f in rooms['mercury'].items():
        out['room / %s / box' % key] = f['box']
        if f['panel'] != out['orrery / %s' % key]:
            out['room / %s / panel' % key] = f['panel']
    for key, f in story['features'].items():
        for form in ('box', 'panel'):
            out['story / %s / %s' % (key, form)] = f[form]
    card = story['card']
    out['story / card'] = dict(
        (k, v if isinstance(v, list) else [v]) for k, v in card.items()
        if k not in ('links', 'sources'))
    out['story / points'] = {'points': story['points']}
    for part, p in story['panel'].items():
        out['story / panel / %s' % part] = {'title': [p['title']],
                                            'lines': p['lines']}
    out['story / craft_box'] = dict(
        (k, [v]) for k, v in story['craft_box'].items())
    return out


def check_words(want, got):
    findings, compared = [], 0
    for block in sorted(set(want) | set(got)):
        a, b = want.get(block, {}), got.get(block, {})
        for part in sorted(set(a) | set(b)):
            x, y = a.get(part, []), b.get(part, [])
            for i in range(max(len(x), len(y))):
                compared += 1
                w = x[i] if i < len(x) else None
                g = y[i] if i < len(y) else None
                if w != g:
                    findings.append('WORDS DIFFER: %s, %s %d: the words file '
                                    'has %r, the code %r'
                                    % (block, part, i + 1, w, g))
    return findings, compared


def check_box_heights(story, rooms):
    findings, seen = [], []
    for key, f in list(story['features'].items()) + [
            ('room ' + k, v) for k, v in rooms['mercury'].items()]:
        text = f['title'] + '\n' + surface_box(
            width=BOX_WIDTH, between='\n', **f['box'])
        n = len(text.split('\n'))
        seen.append('%s %d' % (key, n))
        if n > BOX_LINES:
            findings.append('BOX TOO TALL: %s is %d lines, the limit is %d'
                            % (key, n, BOX_LINES))
    return findings, seen


def check_sources(story):
    findings, n = [], 0
    for key, f in story['features'].items():
        for s in f['sources']:
            n += 1
            if not (s['text'] and re.match(r'https?://\S+$', s['url'])):
                findings.append('NO SOURCE address: %s, %r' % (key, s))
    for s in story['card']['sources'] + [
            s for p in story['panel'].values() for s in p['sources']]:
        n += 1
        if not (s['text'] and re.match(r'https?://\S+$', s['url'])):
            findings.append('NO SOURCE address: the card or i panel, %r' % s)
    for sources in (mercury.MERCURY_SODIUM_TAIL_SOURCES,
                    mercury.MERCURY_HILL_SPHERE_SOURCES):
        n += len(box_sources(sources))
    return findings, n


def refused(stories):
    try:
        ew.encounter_words(stories)
    except ValueError as exc:
        return [str(exc)]
    return []


def drawn(sun=SUN):
    """{legend name: an array of points in km} through the live dispatch."""
    fig = go.Figure()
    with contextlib.redirect_stdout(io.StringIO()):
        pv.create_celestial_body_visualization(
            fig, 'Mercury', {'mercury_hill_sphere': 1,
                             'mercury_hill_sphere_largest': 1,
                             'mercury_sodium_tail': 1},
            center_position=(0, 0, 0), sun_position=sun,
            center_object='Mercury')
    return dict((t.name, np.array([t.x, t.y, t.z], float).T * store.KM_PER_AU)
                for t in fig.data
                if t.type == 'scatter3d' and t.name and len(t.x) > 100)


def check_drawing(traces, width_km, sun=SUN):
    findings = []
    far = np.linalg.norm(traces['Mercury: Hill Sphere'], axis=1)
    ring = np.linalg.norm(traces['Mercury: Hill Sphere, largest size'], axis=1)
    for name, r, want in (
            ('smallest', far, store.MERCURY_HILL_SPHERE_SMALLEST_KM),
            ('largest', ring, store.MERCURY_HILL_SPHERE_LARGEST_KM)):
        if max(abs(r.min() - want), abs(r.max() - want)) > 1.0:
            findings.append('HILL SPHERE SIZE: %s drawn at %.0f to %.0f km, '
                            'the row says %.0f' % (name, r.min(), r.max(),
                                                   want))
    ra, dec = (math.radians(v) for v in (store.MERCURY_POLE_RA_J2000_DEG,
                                         store.MERCURY_POLE_DEC_J2000_DEG))
    tilt = math.radians(store.EARTH_OBLIQUITY_J2000_DEG)
    x, y, z = (math.cos(dec) * math.cos(ra), math.cos(dec) * math.sin(ra),
               math.sin(dec))
    pole = np.array([x, math.cos(tilt) * y + math.sin(tilt) * z,
                     math.cos(tilt) * z - math.sin(tilt) * y])
    circle = traces['Mercury: Hill Sphere, largest size']
    slant = math.degrees(math.asin(min(1.0, float(
        np.abs(circle @ pole).max() / store.MERCURY_HILL_SPHERE_LARGEST_KM))))
    if slant > 0.01:
        findings.append("CIRCLE PLANE: the dashed circle stands %.3f degrees "
                        "off Mercury's equator" % slant)
    tail = traces['Mercury: Sodium Tail']
    axis = -np.array(sun) / np.linalg.norm(sun)
    along = tail @ axis
    off = np.linalg.norm(tail - np.outer(along, axis), axis=1)
    if along.min() < -1.0:
        findings.append('TAIL DIRECTION: dots %.0f km toward the Sun'
                        % -along.min())
    if not 0.98 < along.max() / store.MERCURY_SODIUM_TAIL_LONGEST_KM <= 1.0001:
        findings.append('TAIL LENGTH: drawn to %.0f km' % along.max())
    near = float(width_km(store.MERCURY_SODIUM_TAIL_WIDTH_AT_KM))
    if abs(near - store.MERCURY_SODIUM_TAIL_WIDTH_KM) > 1.0:
        findings.append('TAIL WIDTH: the rule gives %.0f km where %.0f was '
                        'measured' % (near, store.MERCURY_SODIUM_TAIL_WIDTH_KM))
    if off.max() > store.MERCURY_SODIUM_TAIL_SIDE_KM + 1.0:
        findings.append('TAIL WIDTH: a dot %.0f km from the middle, the sides '
                        'reach %.0f' % (off.max(),
                                        store.MERCURY_SODIUM_TAIL_SIDE_KM))
    # The dots themselves follow the rule: for light spread as a Gaussian,
    # half of them lie within half the width of the middle.
    behind = along > 1.0
    if not behind.any():
        return findings, 0.0
    share = float(np.mean(off[behind] < width_km(along[behind]) / 2.0))
    if not 0.40 < share < 0.60:
        findings.append('TAIL WIDTH: %.0f percent of the dots within half the '
                        'width, about 50 expected' % (100 * share))
    return findings, share


def cone_7(center_position=(0, 0, 0), sun_position=(0, 0, 0)):
    """The tail as it was until Dec 25, 2026: a 7 degree cone."""
    axis = -np.array(sun_position) / np.linalg.norm(sun_position)
    side = np.cross(axis, [0, 0, 1.0])
    side /= np.linalg.norm(side)
    s = np.linspace(0, store.MERCURY_SODIUM_TAIL_LONGEST_KM, 500)
    r = s * math.tan(math.radians(7)) * np.linspace(0, 1, 500) ** 0.5
    p = (np.outer(s, axis) + np.outer(r, side)) / store.KM_PER_AU
    return [go.Scatter3d(x=p[:, 0], y=p[:, 1], z=p[:, 2], mode='markers',
                         name='Mercury: Sodium Tail')]


def one_text():
    findings = []
    for shell, table, info in (
            ('hill_sphere', SHELL_CONFIGS, mercury.mercury_hill_sphere_info),
            ('sodium_tail', CUSTOM_SHELLS, mercury.mercury_sodium_tail_info),
            ('hill_sphere_largest', CUSTOM_SHELLS,
             mercury.mercury_hill_sphere_info)):
        config = table['Mercury'][shell]
        if config['tooltip'] != info or (
                'hover_text' in config
                and config['hover_text'].replace('<br>', '\n') != info):
            findings.append('TEXT IN TWO COPIES: %s' % shell)
    texts = [str(c.get(k)) for t in (SHELL_CONFIGS, CUSTOM_SHELLS)
             for c in t['Mercury'].values() for k in ('hover_text', 'tooltip')]
    if any('solar activity' in t.lower() for t in texts):
        findings.append('SOLAR ACTIVITY is said in one of Mercury\'s texts')
    return findings


def planted(want, story, texts, rooms):
    """[(label, wanted words, findings)], each on a copy."""
    word = dict(texts)
    word['orrery / hill_sphere'] = word['orrery / hill_sphere'].replace(
        'not a wall', 'not a barrier', 1)
    short = copy.deepcopy(story)
    short['features']['sodium_tail']['panel']['measure'].pop(2)
    bare = copy.deepcopy(ew._STORIES)
    bare[STORY]['features']['hill_sphere']['sources'].pop()
    card = copy.deepcopy(ew._STORIES)
    for s in card[STORY]['card']['sources']:  # every one the opening has
        s['items'] = [n for n in s['items'] if n != 0]
    line = copy.deepcopy(ew._STORIES)
    line[STORY]['panel']['arrival']['sources'].pop()     # Mio's name, its only one
    tall = copy.deepcopy(story)
    tall['features']['sodium_tail']['box']['infer'].append(
        'One more sentence, long enough to take three lines or more of the '
        'box, as a visitor would see it.')
    dated = copy.deepcopy(rooms)
    dated['mercury']['sodium_tail']['box'] = (
        story['features']['sodium_tail']['box'])
    out = [
        ("one word changed in the orrery's box", 'WORDS DIFFER',
         check_words(want, everything(word, story, rooms))[0]),
        ('a story sentence taken out', 'WORDS DIFFER',
         check_words(want, everything(texts, short, rooms))[0]),
        ('a room given the story\'s dated box', 'WORDS DIFFER',
         check_words(want, everything(texts, story, dated))[0]),
        ('a source taken off the sentence it had', 'NO SOURCE', refused(bare)),
        ("the card's opening with no source", 'NO SOURCE', refused(card)),
        ("a line of the story's i panel with none", 'NO SOURCE',
         refused(line)),
        ('a short box grown by three lines', 'BOX TOO TALL',
         check_box_heights(tall, rooms)[0]),
    ]
    config = SHELL_CONFIGS['Mercury']['hill_sphere']
    old, config['radius_fraction'] = config['radius_fraction'], 94.4
    try:
        out.append(('the Hill sphere back at 94.4 radii', 'HILL SPHERE SIZE',
                    check_drawing(drawn(), mercury.sodium_tail_width_km)[0]))
    finally:
        config['radius_fraction'] = old
    poles = idealized_orbits.planet_poles
    held = poles['Mercury']
    try:
        poles['Mercury'] = poles['Venus']
        out.append(("the circle in Venus's equator plane", 'CIRCLE PLANE',
                    check_drawing(drawn(), mercury.sodium_tail_width_km)[0]))
    finally:
        poles['Mercury'] = held
    real = mercury.create_mercury_sodium_tail
    try:
        mercury.create_mercury_sodium_tail = cone_7
        out.append(('a tail that opens as a 7 degree cone', 'TAIL WIDTH',
                    check_drawing(drawn(), mercury.sodium_tail_width_km)[0]))
        mercury.create_mercury_sodium_tail = (
            lambda center_position, sun_position: real(
                center_position, tuple(-v for v in sun_position)))
        out.append(('a tail drawn toward the Sun', 'TAIL DIRECTION',
                    check_drawing(drawn(), mercury.sodium_tail_width_km)[0]))
    finally:
        mercury.create_mercury_sodium_tail = real
    return out


def main():
    want, texts = approved(), orrery_texts()
    story = ew.encounter_words()[STORY]
    rooms = ew.room_words()
    problems, plants = [], planted(want, story, texts, rooms)
    for label, name, findings in plants:
        hits = [f for f in findings if name in f]
        if hits:
            print('planted: %-41s caught: %s' % (label, hits[0][:110]))
        else:
            print('planted: %-41s NOT CAUGHT; findings: %s' % (label, findings))
            problems.append('planted fault not caught: %s' % label)
    words, compared = check_words(want, everything(texts, story, rooms))
    heights, seen = check_box_heights(story, rooms)
    sources, n_sources = check_sources(story)
    drawing, share = check_drawing(drawn(), mercury.sodium_tail_width_km)
    findings = words + heights + sources + drawing + one_text()
    for f in findings:
        print('FAIL: %s' % f)
    problems += findings
    print('compared: %d lines with %s, in %s'
          % (compared, os.path.relpath(WORDS, ROOT).replace(os.sep, '/'),
             ', '.join(sorted(want))))
    print('short boxes, lines of %d: %s; the limit is %d'
          % (BOX_WIDTH, ', '.join(seen), BOX_LINES))
    print('drawn: the Hill sphere at %.0f km, its circle at %.0f km; the tail '
          'to %.0f km, %.0f percent of its dots within half its width'
          % (store.MERCURY_HILL_SPHERE_SMALLEST_KM,
             store.MERCURY_HILL_SPHERE_LARGEST_KM,
             store.MERCURY_SODIUM_TAIL_LONGEST_KM, 100 * share))
    if problems or not compared:
        print('ENCOUNTER WORDS: FAIL -- %d problem(s)' % len(problems))
        return 1
    print('ENCOUNTER WORDS: PASS -- %d lines to the letter, %d sources, two '
          'story and two room boxes, the sphere, its circle and the tail as '
          'their rows; %d of %d '
          'planted faults caught' % (compared, n_sources, len(plants),
                                     len(plants)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
