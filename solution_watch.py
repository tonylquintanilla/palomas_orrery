"""
solution_watch.py -- the solution JPL's Horizons names for each body
whose printed figures rest on it, recorded each night, with a flag when
it changes (L-558, Part 3 of the brief of Dec 1, 2026).

WHY IT EXISTS

    Tony's rule of Dec 1, 10:29: "a source must describe the solution
    Horizons actually serves ... until JPL moves to a new solution".
    Jupiter's eight print four figures because the papers read describe
    other solutions than jup365, the one Horizons serves; if JPL moves
    Horizons to another (jup380, say), the thesis is read again. So the
    move has to be noticed: this step asks Horizons, for each watched
    body, which solution its answer names ("Target body name: Io (501)
    {source: jup365_merged}") and records it; a name unlike the last one
    recorded is a CHANGE, named in the verdict, and the night's title
    carries it.

WHAT IT WATCHES

    - Every moon whose period the orrery measures once around
      (once_around.py's moons), around its planet.
    - Every body an accuracy row serves, from the row maps of
      position_accuracy.py (PUBLISHED_ROW_NAMES, MOON_ROW_NAME,
      SATELLITE_ROW_NAMES, PAIR_ROW_NAMES, CLASS_ROW_NAMES), never a
      second list: a planet from the Sun, a moon from its planet, Pluto
      and Charon from their centre of mass.
    Each is asked once per UTC day at most: one vectors question, one
    day, around its centre, OBJ_DATA off.

THE ROWS AGAINST THE SERVED SOLUTION (the brief's Part 3, the review's
item 5)

    ROW_SOLUTIONS names the solution each accuracy row's own source
    describes, read from the row. On the run that first writes the record,
    and on any run with --rows, every row is listed beside the solution
    Horizons names for each body it serves, and each that differs is
    named with the case of the rule it falls under (provenance-discipline,
    Finding a body's evidence, step 7): the served solution documented no
    worse (kept), documented worse (refused), or neither documented (to
    be read). Reported, never changed.

WHAT MAKES IT FAIL

    Any failure to get JPL's answer is UNREACHABLE, by name; nothing is
    recorded for that body and nothing more is asked today. An answer that
    names no solution is FAIL (a blind spot announced, never skipped). A
    row with no declared solution is FAIL.

WHAT IT WRITES

    data/horizons_solutions.json: for each watched body its question, the
    solution named, the day it was first and last seen; and every change,
    dated, old and new.

RUN COMMAND

    python solution_watch.py            the day's run
    python solution_watch.py --rows     the rows listed again

    The maintenance run runs it as a generator, by day and at night. Its
    offline test is test_solution_watch.py, on JPL's answers recorded in
    documentation/worksheets/solution_watch_answers_L558.json.

Role: devtool
Domain: dev_tools

Module created: December 1, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Part 3 of the brief of Dec 1, version 2).
Module updated: December 1, 2026, evening, with Anthropic's Claude Opus
5.5 (L-558, Tony's rulings on Part 3's review: the night's title carries
"JPL NEW SOLUTION" with the bodies changed, title_words(); a night JPL
does not answer is UNREACHABLE, reported and not red, as L-485 rules for
every tool that asks JPL; the DE430 rows' header names DE441 now, so
DOCUMENTED_NO_WORSE reads it.)
Module updated: December 5, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Uranus's fold, Part 3: ROW_SOLUTIONS gains Uranus's five rows (ura184);
DOCUMENTED_NO_WORSE gains jup365, sat441l and ura184 for the DE430 rows,
by L-564's readings.)
Module updated: December 7, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Pluto's fold, Part 3: DOCUMENTED_NO_WORSE gains plu060 for the DE430 rows,
by ruling 12's reading. "Charon from Pluto" leaves the record with the
Pluto-centred view (ruling 13); the four small moons join it, from the
centre of mass, once their periods are fetched there.)
"""

import datetime
import json
import os
import re
import sys
import time

import utc_clock   # L-504: the clock read as UTC

RECORD = os.path.join("data", "horizons_solutions.json")
LINE = "=" * 70
PAUSE_SECONDS = 2.0
# Source: horizons_check.PAUSE_SECONDS's courtesy pause between questions
# Source+: to JPL, followed here; our choice, not a measurement.

# The words the verdict and the night's title carry when a solution
# changes (Tony, Dec 1, evening: "JPL NEW SOLUTION", as proposed; not
# red). After them, in brackets, the bodies changed: the name alone for
# one, the count and the names for several (JPL would move Jupiter's
# eight together), as title_words() writes them; the night's title takes
# the words with their brackets (orrery_maintenance_run.NIGHT_TITLE_NAMED).
CHANGE_WORDS = "JPL NEW SOLUTION"

# The solution each accuracy row's source describes, read from the row's
# own lines in constants_new.py on 2026-12-01: the DE430 rows, Folkner et
# al. (2014), "The Planetary and Lunar Ephemerides DE430 and DE431"; the
# MAR099 row, JPL's paper on MAR099; the PLU060 row, Brozovic and
# Jacobson (2024) on PLU060. With each, what the row's own lines say of
# the solution served now, for the rule's two cases.
ROW_SOLUTIONS = {
    'DE430_TERRESTRIAL_POSITION_PLACE_KM': 'de430',
    'DE430_JUPITER_SATURN_POSITION_PLACE_KM': 'de430',
    'DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM': 'de430',
    'DE430_MOON_POSITION_PLACE_KM': 'de430',
    'MAR099_PHOBOS_DEIMOS_POSITION_PLACE_KM': 'mar099',
    'PLU060_PLUTO_CHARON_POSITION_PLACE_KM': 'plu060',
    # Saturn's nine (L-558, Dec 3, 2026): each row's source is Jacobson
    # (2022), the paper on SAT441; JPL's satellite ephemeris page
    # (https://ssd.jpl.nasa.gov/sats/ephem/, read 2026-12-03) lists the
    # file sat441l.bsp under SAT441, and Horizons names "sat441l".
    'SAT441_MIMAS_POSITION_PLACE_KM': 'sat441l',
    'SAT441_ENCELADUS_POSITION_PLACE_KM': 'sat441l',
    'SAT441_TETHYS_POSITION_PLACE_KM': 'sat441l',
    'SAT441_DIONE_POSITION_PLACE_KM': 'sat441l',
    'SAT441_RHEA_POSITION_PLACE_KM': 'sat441l',
    'SAT441_TITAN_POSITION_PLACE_KM': 'sat441l',
    'SAT441_HYPERION_POSITION_PLACE_KM': 'sat441l',
    'SAT441_IAPETUS_POSITION_PLACE_KM': 'sat441l',
    'SAT441_PHOEBE_POSITION_PLACE_KM': 'sat441l',
    # Uranus's five (L-558, Dec 5, 2026): each row's source is Jacobson and
    # Park (2025), the paper on URA182. Horizons names "ura184_merged"
    # (base() reads "ura184"), and NAIF's comment files for ura184_part-1
    # to -3 (Sep 25, 2025) record that bodies 701 to 705 came into ura184
    # unchanged from ura183, which took them from ura182. So the row's
    # source describes what is served, under the name served.
    'URA182_MIRANDA_POSITION_PLACE_KM': 'ura184',
    'URA182_ARIEL_POSITION_PLACE_KM': 'ura184',
    'URA182_UMBRIEL_POSITION_PLACE_KM': 'ura184',
    'URA182_TITANIA_POSITION_PLACE_KM': 'ura184',
    'URA182_OBERON_POSITION_PLACE_KM': 'ura184',
}
# Documented, by a source a row cites, as no worse than the row's own
# solution: the DE430 rows' header, DE440 (Park et al. 2021, AJ 161:105)
# "improved Jupiter, Saturn and Pluto and left Uranus and Neptune
# consistent with DE430" (read 2026-10-01, L-398); and, corrected Dec 1
# (L-558), DE441, which JPL's page for the ephemeris files
# (https://ssd.jpl.nasa.gov/planets/eph_export.html, read 2026-12-01)
# says agrees with DE440 "to within one meter" for the planets, and by
# about 10 meters along the Moon's orbit at 100 years from the present.
# And (L-564, read Dec 2 and Dec 5, 2026; Tony, Dec 5, 16:35, "Yes" to
# the three row notes) the satellite files Horizons serves Jupiter, Saturn
# and Uranus themselves from, each with a Note on its DE430 row in
# constants_new.py: jup365 and sat441l carry DE441's barycenter, which
# DE440's description says improved Jupiter and Saturn on DE430; ura184
# carries DE442's, which Jacobson and Park (2025) built and describe, at
# the row's own place. Each planet's centre from its barycenter is worked
# out to meters (FINDING_L564_jupiter_itself_jup365_20261202.md,
# FINDING_L564_saturn_itself_sat441l_20261205.md,
# FINDING_L564_uranus_itself_ura184_20261205.md). Neptune's nep098 was
# read Dec 6, 2026 (L-558, Neptune's fold;
# FINDING_L564_neptune_itself_nep098_20261206.md): it carries DE442's
# barycenter, and no source read describes DE442's Neptune, so nep098 is
# not listed here; the DE430 row stands for Neptune with a Note saying so.
# Pluto's plu060 was read Dec 7, 2026 (L-558, Pluto's fold, ruling 12;
# NAIF's plu060.cmt, documentation/worksheets/
# read_L558_plu060_cmt_20261207.txt: "Planetary Ephemeris Number:
# DE-0440/LE-0440"): it carries DE440's barycenter, 0.000 km from DE441's
# (documentation/worksheets/
# measure_L564_barycenter_first_leg_pluto_20261207.json), which DE440's
# description says improved Pluto on DE430; the Note on the DE430 row
# says so.
DOCUMENTED_NO_WORSE = {
    'de430': ('de440', 'de441', 'jup365', 'sat441l', 'ura184', 'plu060'),
}
# Documented as worse than a solution a source described: the thesis's
# (Fayolle 2025, p. 76) "tidal dissipation was not modelled in the latest
# release version from JPL (jup365), leading to much larger differences".
DOCUMENTED_WORSE = {
    'jup380': ('jup365',),
}

SOURCE_RE = re.compile(r"^Target body name:.*\{source:\s*([^}]+?)\s*\}", re.M)
CENTRES = {'Sun': '10', 'Mercury': '199', 'Venus': '299', 'Earth': '399',
           'Mars': '499', 'Jupiter': '599', 'Saturn': '699', 'Uranus': '799',
           'Neptune': '899', 'Pluto': '999', 'Pluto-Charon Barycenter': '9'}


class Unreachable(Exception):
    """JPL could not be reached, or its answer could not be read."""


def changed(old, new):
    """True when the solution named today is not the one recorded: the
    names as JPL gives them, compared exactly."""
    return str(old) != str(new)


def base(solution):
    """A solution's name compared: lower case, with Horizons' "_merged"
    (a satellite file merged for serving) taken off."""
    s = str(solution or '').strip().lower()
    return s[:-len('_merged')] if s.endswith('_merged') else s


# ------------------------------------------------------------- what is watched

def watched(objects=None, parent_planets=None, cache=None):
    """[(label, command, centre id, rows)] -- each body watched once, with
    the accuracy rows that rest on it. From position_accuracy's maps and
    once_around's moons."""
    import position_accuracy as pa
    if objects is None:
        from celestial_objects import OBJECT_DEFINITIONS as objects
    if parent_planets is None:
        from orbital_elements import parent_planets
    ids = dict((o['name'], str(o.get('id'))) for o in objects)
    ids.setdefault('Pluto', '999')
    out = {}

    def add(name, centre, row=None):
        cmd = ids.get(name)
        if not cmd or cmd == 'None' or centre not in CENTRES:
            return
        key = '%s from %s' % (name, centre)
        entry = out.setdefault(key, {'label': key, 'command': cmd,
                                     'center': CENTRES[centre], 'rows': []})
        if row and row not in entry['rows']:
            entry['rows'].append(row)

    for name, row in pa.PUBLISHED_ROW_NAMES.items():
        add(name, 'Sun', row)
    add('Moon', 'Earth', pa.MOON_ROW_NAME)
    for table in (pa.SATELLITE_ROW_NAMES, pa.CLASS_ROW_NAMES):
        for name, row in table.items():
            add(name, pa.parent_of(name, parent_planets), row)
    for (name, centre), row in pa.PAIR_ROW_NAMES.items():
        add(name, centre, row)
    # once_around's moons, around the planet each is measured about
    if cache is None:
        import once_around
        cache = once_around._load()
    import once_around
    types = once_around.object_types(os.path.dirname(os.path.abspath(__file__)))
    for key, entry in sorted(cache.items()):
        rec = entry.get('period') if isinstance(entry, dict) else None
        if once_around.is_moon_record(key, rec, types):
            name = key.split('@')[0]
            centre = [c for c, i in CENTRES.items()
                      if '@' + i == str(rec.get('center'))]
            if centre:
                add(name, centre[0])
    return [out[k] for k in sorted(out)]


# ------------------------------------------------------------- asking JPL

def question_url(command, centre, day):
    """One vectors question for one day, around the centre."""
    import horizons_check
    nxt = (datetime.date.fromisoformat(day) + datetime.timedelta(days=1)).isoformat()
    return ("%s?format=text&COMMAND='%s'&CENTER='500@%s'&MAKE_EPHEM=YES"
            "&EPHEM_TYPE=VECTORS&START_TIME='%s'&STOP_TIME='%s'&STEP_SIZE='1d'"
            "&OBJ_DATA=NO" % (horizons_check.MAIN, command, centre, day, nxt))


def live_ask(url):
    import horizons_check
    try:
        return horizons_check.live_fetch(url)
    except horizons_check.Unreachable as exc:
        raise Unreachable(str(exc))


def solution_named(text):
    """The solution JPL's answer names for its target, or None."""
    m = SOURCE_RE.search(text or '')
    return m.group(1) if m else None


# ------------------------------------------------------------- the rows

def rows_report(served):
    """[line] listing every accuracy row's solution beside the served
    solution of each body it serves; and [(row, body, case)] for each
    that differs. served: {label: solution named}."""
    import position_accuracy as pa
    lines, differ = [], []
    bodies = {}
    for w in served.get('_watched', []):
        for row in w['rows']:
            bodies.setdefault(row, []).append(w['label'])
    for row in sorted(pa.ROW_VALUES):
        described = ROW_SOLUTIONS.get(row)
        if described is None:
            lines.append('  %s: NO SOLUTION DECLARED for this row' % row)
            differ.append((row, None, 'FAIL: no solution declared'))
            continue
        for label in sorted(bodies.get(row, [])):
            now = served.get(label)
            if now is None:
                lines.append('  %-46s %-8s %-28s not asked' % (row, described, label))
                continue
            if base(now) == described:
                lines.append('  %-46s %-8s %-28s %s, the same' % (row, described, label, now))
                continue
            if base(now) in DOCUMENTED_NO_WORSE.get(described, ()):
                case = 'kept: the served solution is documented no worse'
            elif described in DOCUMENTED_WORSE.get(base(now), ()) or \
                    base(now) in DOCUMENTED_WORSE.get(described, ()):
                case = 'refused: the served solution is documented worse'
            else:
                case = 'to be read: no source read says how %s compares' % now
            lines.append('  %-46s %-8s %-28s %s -- DIFFERS; %s'
                         % (row, described, label, now, case))
            differ.append((row, label, '%s against %s: %s' % (described, now, case)))
    return lines, differ


# ------------------------------------------------------------- the run

def _load_record(root):
    path = os.path.join(root, RECORD)
    if not os.path.exists(path):
        return None
    with open(path, encoding='utf-8') as fh:
        return json.load(fh)


def _save_record(root, record):
    path = os.path.join(root, RECORD)
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(record, fh, indent=1, sort_keys=True)
        fh.write('\n')


def title_words(changes):
    """The change words with the bodies changed, for the verdict and the
    night's title: "JPL NEW SOLUTION (Io)" for one; "JPL NEW SOLUTION
    (2: Io, Europa)" for several. A body is named without its centre
    unless two changed share a name (Pluto from the Sun and from the
    balance point), when each carries its whole label."""
    labels = [c[0] for c in changes]
    names = [label.split(' from ')[0] for label in labels]
    shown = [name if names.count(name) == 1 else label
             for name, label in zip(names, labels)]
    if len(shown) == 1:
        return '%s (%s)' % (CHANGE_WORDS, shown[0])
    return '%s (%d: %s)' % (CHANGE_WORDS, len(shown), ', '.join(shown))


def run(root, when, ask=live_ask, echo=print, show_rows=False, watch=None,
        pause=PAUSE_SECONDS, load=_load_record, save=_save_record):
    """The whole step. Returns (exit code, summary)."""
    day = when.strftime('%Y-%m-%d')
    echo(LINE)
    echo('  SOLUTION WATCH -- %s' % day)
    echo(LINE)
    watch = watch if watch is not None else watched()
    record = load(root)
    first = record is None
    record = record or {'schema': 1, 'bodies': {}, 'changes': []}
    echo('Watched (%d): %s' % (len(watch), ', '.join(w['label'] for w in watch)))
    changes, problems, down, asked = [], [], None, []
    for w in watch:
        held = record['bodies'].get(w['label'])
        if held and held.get('last_seen') == day and held.get('command') == w['command'] \
                and held.get('center') == w['center']:
            continue
        if down is not None:
            continue
        url = question_url(w['command'], w['center'], day)
        try:
            text = ask(url)
        except Unreachable as exc:
            echo('  %s: could not reach JPL (%s); nothing recorded' % (w['label'], exc))
            down = w['label']
            continue
        asked.append(w['label'])
        name = solution_named(text)
        if not name:
            problems.append('%s: JPL\'s answer names no solution' % w['label'])
            echo('  FAIL: %s' % problems[-1])
            continue
        if held and held.get('source') and changed(held['source'], name):
            changes.append((w['label'], held['source'], name))
            record['changes'].append({'day': day, 'body': w['label'],
                                      'old': held['source'], 'new': name})
            echo('  %s: %s -- %s, was %s' % (w['label'], CHANGE_WORDS, name, held['source']))
            since = day
        else:
            since = (held or {}).get('since') or day
        record['bodies'][w['label']] = {'command': w['command'], 'center': w['center'],
                                        'rows': w['rows'], 'source': name,
                                        'since': since, 'last_seen': day}
        if pause:
            time.sleep(pause)
    served = dict((k, v.get('source')) for k, v in record['bodies'].items())
    served['_watched'] = watch
    echo('')
    echo('Solutions Horizons names (%d):' % len(record['bodies']))
    for k in sorted(record['bodies']):
        b = record['bodies'][k]
        echo('  %-30s %-16s since %s' % (k, b['source'], b['since']))
    row_lines, differ = rows_report(served)
    if first or show_rows:
        echo('')
        echo('The accuracy rows against the solution served (%s):'
             % ('the first run' if first else 'asked with --rows'))
        for ln in row_lines:
            echo(ln)
        if differ:
            echo('Differ (%d): %s' % (len(differ), '; '.join(
                '%s for %s' % (r, b) for r, b, _c in differ)))
    problems += ['%s: %s' % (r, c) for r, b, c in differ if c.startswith('FAIL')]
    if asked:
        record['last_run'] = day
        save(root, record)
    echo('')
    if down is not None:
        verdict = 'UNREACHABLE'
        line = ('SOLUTION WATCH: UNREACHABLE -- JPL did not answer for %s; %d of %d '
                'asked before it, the rest wait for the next run' % (down, len(asked), len(watch)))
    elif problems:
        verdict = 'FAIL'
        line = 'SOLUTION WATCH: FAIL -- %s' % '; '.join(problems)
    else:
        verdict = 'PASS'
        line = 'SOLUTION WATCH: PASS -- %d bodies watched, %d asked today' % (
            len(watch), len(asked))
    if changes:
        line += '; %s: %s' % (title_words(changes), '; '.join(
            '%s %s -> %s' % c for c in changes))
    elif verdict == 'PASS':
        line += '; no solution changed'
    echo(line)
    return (0 if verdict == 'PASS' else 1), {
        'verdict': verdict, 'changes': changes, 'asked': asked,
        'differ': differ, 'first': first}


def main(argv):
    root = os.path.dirname(os.path.abspath(__file__))
    code, _ = run(root, utc_clock.utc_now(), show_rows='--rows' in argv)
    return code


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
