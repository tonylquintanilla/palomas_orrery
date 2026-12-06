"""
test_solution_watch.py -- the check that the night notices when JPL's
Horizons moves a body to another solution (L-558, Part 3), and that it
says nothing when nothing moved.

WHAT IT CHECKS, offline, on JPL's answers recorded in
documentation/worksheets/solution_watch_answers_L558.json:

    1. READ. The solution each recorded answer names, read by
       solution_watch.solution_named, is the one recorded with it.
    2. AN UNCHANGED RUN raises no flag: the same names a day later give a
       PASS with no change words and no change recorded.
    3. A CHANGED NAME raises the flag: Io's answer rewritten to name
       jup380 gives the change words, "Io from Jupiter jup365_merged ->
       jup380", and one change recorded, dated, old and new.
    4. A BLIND SPOT IS ANNOUNCED: an answer that names no solution fails
       the run, by name; it is never read as unchanged.
    5. JPL NOT REACHED is UNREACHABLE, by name, with nothing recorded.
    6. THE ROWS. Every accuracy row the hover reads (position_accuracy.
       ROW_VALUES) declares the solution its source describes; and the
       rule's two cases are told apart: a DE430 row against DE440 and
       DE441, kept (JPL's page, corrected Dec 1); jup365 under a jup380
       source, refused; a name no source compares (nep098), to be read.
    7. THE NIGHT'S TITLE. A changed solution raises "JPL NEW SOLUTION"
       with the body's name; several in one night (Jupiter's eight
       together) with the count and the names; another row's words never
       raise it. A night JPL does not answer the watch is reported by the
       night's own gate, not red (L-485).

THE PLANTED FAULTS, each caught by its own name

    a change compared as no change               CHANGE NOT FLAGGED
    every name taken as changed                  FLAG ON NO CHANGE
    an answer with no solution read as unchanged BLIND SPOT SKIPPED
    a row left without its solution              ROW WITHOUT A SOLUTION
    the title without the bodies changed         TITLE WITHOUT THE BODIES
    an unanswered night made red                 UNANSWERED NIGHT MADE RED

The last line starts "SOLUTION WATCH TEST:", which the maintenance run
quotes.

Run (VS Code Run button, or):
    python test_solution_watch.py

Never contacts Horizons.

Role: devtool
Domain: dev_tools

Module created: December 1, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Part 3 of the brief of Dec 1, version 2).
Module updated: December 1, 2026, evening, with Anthropic's Claude Opus
5.5 (L-558, Tony's rulings on Part 3's review: check 7, the night's title
for one body and for eight, and a night JPL does not answer; DE441 kept
for the DE430 rows by JPL's page, sat441l the name left to be read.)
Module updated: December 5, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Uranus's fold, Part 3: sat441l is now documented no worse for the DE430
rows (L-564's readings), so check 6's name no source compares is nep098,
Neptune's, not read.)
"""
import datetime
import json
import os
import sys
from contextlib import contextmanager

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import solution_watch as sw
import position_accuracy as pa
import orrery_maintenance_run as runner

ANSWERS = os.path.join(HERE, 'documentation', 'worksheets',
                       'solution_watch_answers_L558.json')


def _answers():
    with open(ANSWERS, encoding='utf-8') as fh:
        return json.load(fh)


def _watch(answers):
    return [{'label': k, 'command': v['command'], 'center': v['center'], 'rows': []}
            for k, v in sorted(answers['answers'].items())]


def _run(answers, record, day, texts=None, unreachable=False):
    """solution_watch.run on recorded answers and a record in memory."""
    texts = texts or dict((k, v['text']) for k, v in answers['answers'].items())
    by_url = {}
    for w in _watch(answers):
        by_url[sw.question_url(w['command'], w['center'], day)] = texts[w['label']]
    box = {'record': json.loads(json.dumps(record)) if record else None}

    def ask(url):
        if unreachable:
            raise sw.Unreachable('the test says no network')
        return by_url[url]
    lines = []
    code, summary = sw.run(HERE, datetime.datetime.fromisoformat(day), ask=ask,
                           echo=lines.append, watch=_watch(answers), pause=0,
                           load=lambda root: box['record'],
                           save=lambda root, rec: box.update(record=rec))
    return code, summary, lines, box['record']


def run_checks():
    findings, counts = [], {}
    answers = _answers()
    # 1. read
    for label, a in sorted(answers['answers'].items()):
        got = sw.solution_named(a['text'])
        if got != a['source']:
            findings.append(('MISREAD', '%s: read %r, recorded %r' % (label, got, a['source'])))
    counts['read'] = len(answers['answers'])
    # a first run, then the same names the next day
    code, s1, _l, rec = _run(answers, None, '2026-12-01')
    code2, s2, lines2, rec2 = _run(answers, rec, '2026-12-02')
    verdict2 = lines2[-1]
    if sw.CHANGE_WORDS in verdict2 or s2['changes'] or rec2['changes']:
        findings.append(('FLAG ON NO CHANGE', 'an unchanged day says: %s' % verdict2))
    counts['unchanged'] = verdict2
    # 3. a changed name
    texts = dict((k, v['text']) for k, v in answers['answers'].items())
    texts['Io from Jupiter'] = texts['Io from Jupiter'].replace(
        '{source: jup365_merged}', '{source: jup380}', 1)
    code3, s3, lines3, rec3 = _run(answers, rec, '2026-12-02', texts=texts)
    verdict3 = lines3[-1]
    want = 'Io from Jupiter jup365_merged -> jup380'
    if sw.CHANGE_WORDS not in verdict3 or want not in verdict3 \
            or not [c for c in rec3['changes'] if c['new'] == 'jup380'
                    and c['old'] == 'jup365_merged' and c['day'] == '2026-12-02']:
        findings.append(('CHANGE NOT FLAGGED', 'Io moved to jup380 and the run says: %s'
                         % verdict3))
    counts['changed'] = verdict3
    # 4. a blind spot
    texts4 = dict((k, v['text']) for k, v in answers['answers'].items())
    texts4['Phobos from Mars'] = texts4['Phobos from Mars'].replace('{source: mar099}', '', 1)
    code4, s4, lines4, rec4 = _run(answers, rec, '2026-12-02', texts=texts4)
    if code4 == 0 or 'names no solution' not in lines4[-1]:
        findings.append(('BLIND SPOT SKIPPED', 'an answer naming no solution gave: %s'
                         % lines4[-1]))
    # 5. JPL not reached
    code5, s5, lines5, rec5 = _run(answers, rec, '2026-12-02', unreachable=True)
    if 'UNREACHABLE' not in lines5[-1] or rec5 != rec:
        findings.append(('UNREACHABLE NOT SAID', lines5[-1]))
    # 6. the rows
    for row in sorted(pa.ROW_VALUES):
        if row not in sw.ROW_SOLUTIONS:
            findings.append(('ROW WITHOUT A SOLUTION', '%s declares none' % row))
    counts['rows'] = len(pa.ROW_VALUES)
    watch = [{'label': 'A', 'rows': ['DE430_MOON_POSITION_PLACE_KM']}]
    cases = {}
    for served in ('DE440', 'DE441', 'nep098_merged'):
        _ln, differ = sw.rows_report({'A': served, '_watched': watch})
        cases[served] = [c for r, b, c in differ if b == 'A']
    saved = dict(sw.ROW_SOLUTIONS)
    try:
        sw.ROW_SOLUTIONS['DE430_MOON_POSITION_PLACE_KM'] = 'jup380'
        _ln, differ = sw.rows_report({'A': 'jup365_merged', '_watched': watch})
        cases['jup365'] = [c for r, b, c in differ if b == 'A']
    finally:
        sw.ROW_SOLUTIONS.clear()
        sw.ROW_SOLUTIONS.update(saved)
    if not (cases['DE440'] and 'kept' in cases['DE440'][0]
            and cases['DE441'] and 'kept' in cases['DE441'][0]
            and cases['nep098_merged']
            and 'to be read' in cases['nep098_merged'][0]
            and cases['jup365'] and 'refused' in cases['jup365'][0]):
        findings.append(('CASES NOT TOLD APART', repr(cases)))
    counts['cases'] = 3
    check_title(findings, counts)
    return findings, counts


def _title_from(rows):
    """The night's title as the runner's own night_title_flags() reads it,
    from a night record holding `rows` (label, verdict), in a throwaway
    folder."""
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix='solution_title_')
    try:
        os.makedirs(os.path.join(tmp, 'data'))
        with open(os.path.join(tmp, runner.NIGHT_RECORD), 'w') as fh:
            json.dump({'rows': [{'row': r, 'verdict': v} for r, v in rows]}, fh)
        return runner.night_title_flags(tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


EIGHT = ['Io', 'Europa', 'Ganymede', 'Callisto', 'Metis', 'Adrastea',
         'Amalthea', 'Thebe']


def _eight_run(moved, ask=None):
    """solution_watch.run over Jupiter's eight, all on jup365_merged the
    day before, with the moons in `moved` answering jup380 today."""
    watch = [{'label': '%s from Jupiter' % m, 'command': m, 'center': '599',
              'rows': []} for m in EIGHT]
    before = {'schema': 1, 'changes': [], 'bodies': dict(
        (w['label'], {'command': w['command'], 'center': w['center'], 'rows': [],
                      'source': 'jup365_merged', 'since': '2026-12-01',
                      'last_seen': '2026-12-01'}) for w in watch)}

    def answer(url):
        new = [m for m in moved if "COMMAND='%s'" % m in url]
        return 'Target body name: X {source: %s}\n' % (
            'jup380' if new else 'jup365_merged')
    lines = []
    code, _s = sw.run(HERE, datetime.datetime(2026, 12, 2), ask=ask or answer,
                      echo=lines.append, watch=watch, pause=0,
                      load=lambda root: json.loads(json.dumps(before)),
                      save=lambda root, r: None)
    return code, lines[-1]


def check_title(findings, counts):
    """7. The night's title, read from the watch's own verdict lines: one
    body, all eight together, another row's words; and a night JPL does
    not answer, judged by the runner's own gate."""
    for moved, want in ((EIGHT[:1], 'JPL NEW SOLUTION (Io) '),
                        (EIGHT, 'JPL NEW SOLUTION (8: %s) ' % ', '.join(EIGHT))):
        _code, verdict = _eight_run(moved)
        got = _title_from([('Solution watch', verdict),
                           ('Solution watch suite', 'SOLUTION WATCH TEST: PASS -- '
                            'JPL NEW SOLUTION (Ganymede) tested')])
        counts.setdefault('titles', []).append(got.strip())
        if got != want:
            findings.append(('TITLE WITHOUT THE BODIES', '%d moved; the title reads '
                             '%r, not %r' % (len(moved), got, want)))
    got = _title_from([('Solution watch suite', 'JPL NEW SOLUTION (Io) tested')])
    if got:
        findings.append(('TITLE FROM ANOTHER ROW', 'the suite\'s words raised %r' % got))

    def no_answer(url):
        raise sw.Unreachable('the test says JPL did not answer')
    code, verdict = _eight_run([], ask=no_answer)
    problems, reported, _i = runner.night_gate(
        HERE, [('Solution watch', code, 0.0, 'exit %d -- %s' % (code, verdict), '',
                False)], [], changed=[])
    counts['unanswered'] = verdict
    if problems or reported != ['Solution watch']:
        findings.append(('UNANSWERED NIGHT MADE RED', 'JPL not answering gave '
                         'problems %s, reported %s' % (problems, reported)))


@contextmanager
def _patched(module, attr, value):
    old = getattr(module, attr)
    setattr(module, attr, value)
    try:
        yield
    finally:
        setattr(module, attr, old)


@contextmanager
def _change_missed():
    with _patched(sw, 'changed', lambda old, new: False):
        yield


@contextmanager
def _always_changed():
    with _patched(sw, 'changed', lambda old, new: True):
        yield


@contextmanager
def _blind_spot_read():
    real = sw.solution_named
    with _patched(sw, 'solution_named', lambda text: real(text) or 'mar099'):
        yield


@contextmanager
def _row_dropped():
    saved = dict(sw.ROW_SOLUTIONS)
    sw.ROW_SOLUTIONS.pop('MAR099_PHOBOS_DEIMOS_POSITION_PLACE_KM')
    try:
        yield
    finally:
        sw.ROW_SOLUTIONS.clear()
        sw.ROW_SOLUTIONS.update(saved)


@contextmanager
def _title_bare():
    with _patched(runner, 'NIGHT_TITLE_NAMED', ()):
        yield


@contextmanager
def _unanswered_red():
    with _patched(runner, 'NIGHT_UNREACHABLE', 'NO SUCH WORD'):
        yield


PLANTS = [
    ('a change compared as no change', _change_missed, 'CHANGE NOT FLAGGED'),
    ('every name taken as changed', _always_changed, 'FLAG ON NO CHANGE'),
    ('an answer with no solution read as unchanged', _blind_spot_read, 'BLIND SPOT SKIPPED'),
    ('a row left without its solution', _row_dropped, 'ROW WITHOUT A SOLUTION'),
    ('the title without the bodies changed', _title_bare, 'TITLE WITHOUT THE BODIES'),
    ('an unanswered night made red', _unanswered_red, 'UNANSWERED NIGHT MADE RED'),
]


def main():
    problems = []
    for label, ctx, want in PLANTS:
        try:
            with ctx():
                findings, _c = run_checks()
        except Exception as exc:
            print('planted: %-44s COULD NOT BE PLACED (%s: %s)'
                  % (label, type(exc).__name__, exc))
            problems.append(label)
            continue
        hits = [d for c, d in findings if c == want]
        if hits:
            print('planted: %-44s caught as %s (%s)' % (label, want, hits[0][:120]))
        else:
            print('planted: %-44s NOT CAUGHT; findings: %s'
                  % (label, sorted(set(c for c, _d in findings)) or 'none'))
            problems.append('planted fault not caught: %s' % label)
    findings, counts = run_checks()
    for cls, detail in findings:
        print('FAIL: %s -- %s' % (cls, detail))
        problems.append(cls)
    print('compared: %d recorded answers read; an unchanged day ("%s"); Io moved to '
          'jup380 ("%s"); a blind spot; JPL not reached; %d accuracy rows and the '
          'rule\'s %d cases'
          % (counts.get('read', 0), counts.get('unchanged', ''), counts.get('changed', ''),
             counts.get('rows', 0), counts.get('cases', 0)))
    print('titles: %s; a night JPL does not answer ("%s"), reported, not red'
          % ('; '.join('"%s"' % t for t in counts.get('titles', [])),
             counts.get('unanswered', '')))
    if problems:
        print('SOLUTION WATCH TEST: FAIL -- %d problem(s)' % len(problems))
        return 1
    print('SOLUTION WATCH TEST: PASS -- %d of %d planted faults caught by name; a '
          'changed name flagged and an unchanged day not' % (len(PLANTS), len(PLANTS)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
