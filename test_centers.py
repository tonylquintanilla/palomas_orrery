"""
test_centers.py - The center list offers only what JPL can center on, a center
with dates refuses a plot outside them, and a body marked 'words_first' prints
its words at the top of its hover.

WHAT IT CHECKS (L-547, L-603)

    1. OFFERED. palomas_orrery.can_be_horizons_center, taken from the file and
       run on every entry, says no to each of the 18 bodies JPL refused on
       January 1, 2027, and yes to the five it serves between two dates. Each
       refusal carries its reason and the day JPL was asked.
    2. DATES. celestial_objects.center_problem is silent inside a center's
       dates and, one day outside either end, answers with both dates in
       words. plot_objects and animate_objects each ask it first, before
       anything is fetched.
    3. WORDS FIRST. For the five asteroids, with and without a sky position:
       the name, the words with one sentence to a bullet, a blank line, then
       the hover every other body has, line for line, and "Horizons: <id>"
       last. The stored words stay one paragraph, and the checkbox tooltip
       says the same.

It asks JPL nothing: whether each center still answers is L-547's to check.

THE PLANTED FAULTS, each caught by its own name

    Itokawa's refusal taken off                  OFFERED
    a refusal with no day on it                  NO REASON OR DAY
    Eros's dates taken off                       NO DATES
    a guard that never refuses                   ACCEPTED OUTSIDE ITS DATES
    plot_objects without its guard               NOT ASKED FIRST
    Gaspra's words not first                     WORDS NOT FIRST
    a line break in Ida's stored words           NOT ONE PARAGRAPH
    one word changed in Torifune's tooltip       TOOLTIP DIFFERS

The last line starts "CENTERS:", which the maintenance run quotes.

Run (VS Code Run button, or):
    python test_centers.py

Role: devtool
Domain: dev_tools

Module created: January 1, 2027 with Anthropic's Claude Opus 5.6 (L-547,
L-603).
"""
import ast
import contextlib
import io
import os
import sys
from datetime import datetime, timedelta

import celestial_objects as co
from constants_new import (CENTER_BODY_RADII, KM_PER_AU, KNOWN_ORBITAL_PERIODS,
                           LIGHT_MINUTES_PER_AU)
from info_dictionary import INFO
from orbital_elements import parent_planets
from visualization_utils import format_detailed_hover_text

HERE = os.path.dirname(os.path.abspath(__file__))
# What JPL answered on January 1, 2027; a name comes off only when JPL does
# center on it, asked again.
REFUSED = ('Itokawa', 'Ryugu', 'Haumea', 'Gonggong', 'Makemake', 'Tempel 2',
           'Schaumasse', 'Howell', 'Churyumov', 'Halley', 'Encke', 'MK2',
           'Xiangliu', "Hi'iaka", 'Namaka', 'Mab', 'Styx', '16 Psyche')
DATED = ('Eros', 'Apophis', 'Daphnis', 'Didymos', 'Steins')
WORDS_FIRST = ('Didymos', 'Torifune', '1998 KY26', 'Gaspra', 'Ida')
SKY = {'ra': 216.0724, 'dec': -17.4297, 'ra_3sigma': 0.002, 'dec_3sigma': 0.002}


def orrery_source():
    with open(os.path.join(HERE, 'palomas_orrery.py'), encoding='utf-8') as f:
        return f.read()


def function_of(source, name):
    return next(n for n in ast.parse(source).body
                if isinstance(n, ast.FunctionDef) and n.name == name)


def offered_problems(entries, source):
    """[text]: what the center list offers against JPL's answers."""
    ns = {}
    exec(compile(ast.Module([function_of(source, 'can_be_horizons_center')], []),
                 'palomas_orrery.py', 'exec'), ns)
    with contextlib.redirect_stdout(io.StringIO()):
        offered = [e['name'] for e in entries if ns['can_be_horizons_center'](e)]
    by_name = dict((e['name'], e) for e in entries)
    out = ['OFFERED: %s, which JPL cannot center on' % n
           for n in REFUSED if n in offered]
    for n in REFUSED:
        mark = by_name[n].get('center_refused') or {}
        if not (mark.get('reason') and mark.get('asked')):
            out.append("NO REASON OR DAY: %s's refusal" % n)
    for n in DATED:
        if n not in offered:
            out.append('NOT OFFERED: %s, which JPL serves between two dates' % n)
    return out, offered


def date_problems(entries, source, problem=co.center_problem):
    """[text]: a dated center accepted outside its dates, or refused inside."""
    out = []
    day = timedelta(days=1)
    for e in entries:
        if e['name'] not in DATED:
            continue
        if not e.get('center_dates'):
            out.append('NO DATES: %s' % e['name'])
            continue
        first, last = e['center_dates']
        said = [co._day(first), co._day(last)]
        if problem(e, first, last - day):
            out.append('REFUSED INSIDE ITS DATES: %s' % e['name'])
        for start, end in ((first - day, first + day), (last - day, last + day),
                           (last + day, last + 2 * day)):
            answer = problem(e, start, end)
            if not answer:
                out.append('ACCEPTED OUTSIDE ITS DATES: %s, %s to %s'
                           % (e['name'], start, end))
            elif not all(d in answer for d in said):
                out.append('DATES NOT SAID: %s: %s' % (e['name'], answer))
    for name in ('plot_objects', 'animate_objects'):
        first_step = function_of(source, name).body[0]
        if not (isinstance(first_step, ast.If)
                and isinstance(first_step.test, ast.Call)
                and getattr(first_step.test.func, 'id', '') == 'center_refused'
                and isinstance(first_step.body[0], ast.Return)):
            out.append('NOT ASKED FIRST: %s does not begin with the center'
                       % name)
    return out


def hover_of(entries, name, sky):
    data = {'x': 1.5, 'y': -2.0, 'z': 0.1, 'vx': 0.0, 'vy': 0.0, 'vz': 0.0,
            'velocity': 0.0097, 'position_date': datetime(2027, 1, 2),
            'range': 2.502}
    data.update(SKY if sky else {})
    with contextlib.redirect_stdout(io.StringIO()):
        return format_detailed_hover_text(
            data, name, 'Sun', entries, {}, parent_planets, CENTER_BODY_RADII,
            KM_PER_AU, LIGHT_MINUTES_PER_AU, KNOWN_ORBITAL_PERIODS)[0]


def words_problems(entries, tooltips):
    """[text]: the five asteroids' words in their hover, entry and tooltip."""
    out = []
    plain = [dict((k, v) for k, v in e.items() if k != 'words_first')
             for e in entries]
    for e in entries:
        name = e['name']
        if name not in WORDS_FIRST:
            continue
        stored = e['mission_info']
        if '\n' in stored or '<br>' in stored:
            out.append("NOT ONE PARAGRAPH: %s's stored words" % name)
            continue
        if ' '.join(tooltips[name].split()) != stored:
            out.append('TOOLTIP DIFFERS: %s' % name)
        opening, words = co.split_opening(stored)
        for sky in (True, False):
            lines = hover_of(entries, name, sky).split('<br>')
            blank = lines.index('') if '' in lines else 0
            top, rest = lines[1:blank], lines[blank + 1:]
            bullets = ' '.join(t[2:] for t in top)
            if (lines[0] != '<b>%s</b>' % name or bullets != words
                    or sum(t.startswith('- ') for t in top)
                    != len(co.sentences_of(words))
                    or not all(t.startswith(('- ', '  ')) for t in top)):
                out.append('WORDS NOT FIRST: %s' % name)
                break
            if rest[-1] != opening.rstrip('.'):
                out.append('HORIZONS NOT LAST: %s ends "%s"' % (name, rest[-1]))
            old = hover_of(plain, name, sky).split('<br>')[1:]
            cut = next(i for i, t in enumerate(old) if t.startswith('Horizons:'))
            if [t for t in old[:cut]][0 if sky else 1:] != rest[:-1]:
                out.append('THE REST CHANGED: %s' % name)
    return out


def changed(entries, name, **fields):
    """A copy of the entries with one entry's fields set, or dropped (None)."""
    out = []
    for e in entries:
        e = dict(e)
        if e['name'] == name:
            e.update(fields)
            e = dict((k, v) for k, v in e.items() if v is not None)
        out.append(e)
    return out


def planted(entries, source):
    """[problems]: each fault above, shown to be caught by its name."""
    ida = next(e for e in entries if e['name'] == 'Ida')['mission_info']
    bad_tip = dict(INFO, Torifune=INFO['Torifune'].replace('stuck', 'joined'))
    guard = "    if center_refused('plot'):   # L-547\n        return\n"
    faults = (
        ('OFFERED: Itokawa', lambda: offered_problems(
            changed(entries, 'Itokawa', center_refused=None), source)[0]),
        ('NO REASON OR DAY: Styx', lambda: offered_problems(
            changed(entries, 'Styx', center_refused={'reason': 'x'}), source)[0]),
        ('NO DATES: Eros', lambda: date_problems(
            changed(entries, 'Eros', center_dates=None), source)),
        ('ACCEPTED OUTSIDE ITS DATES: Eros', lambda: date_problems(
            entries, source, lambda *a: None)),
        ('NOT ASKED FIRST: plot_objects', lambda: date_problems(
            entries, source.replace(guard, ''))),
        ('WORDS NOT FIRST: Gaspra', lambda: words_problems(
            changed(entries, 'Gaspra', words_first=None), INFO)),
        ('NOT ONE PARAGRAPH: Ida', lambda: words_problems(
            changed(entries, 'Ida', mission_info=ida.replace('. ', '.\n')), INFO)),
        ('TOOLTIP DIFFERS: Torifune', lambda: words_problems(entries, bad_tip)),
    )
    missed = []
    for name, run in faults:
        found = run()
        caught = any(f.startswith(name) for f in found)
        print('  planted: %-36s %s' % (name, 'caught' if caught else 'MISSED'))
        if not caught:
            missed.append('a planted fault was missed: %s' % name)
    return missed, len(faults)


def main():
    entries, source = co.OBJECT_DEFINITIONS, orrery_source()
    problems, faults = planted(entries, source)
    found, offered = offered_problems(entries, source)
    problems += found + date_problems(entries, source)
    problems += words_problems(entries, INFO)
    print('  %d centers offered; %d refused by JPL; %d served between two '
          'dates; %d hovers with their words first'
          % (len(offered), len(REFUSED), len(DATED), len(WORDS_FIRST)))
    for p in problems:
        print('  FAIL ' + p)
    print('CENTERS: %s' % ('FAIL, %d problems' % len(problems) if problems else
                           'PASS, %d planted faults caught' % faults))
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
