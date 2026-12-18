#!/usr/bin/env python3
"""
test_ledger_history.py - Faults planted in copies of the ledger and its
history file, each of which ledger_history.py must catch by name (L-522,
step 4 of the document caps; A Check That Cannot Fail Is Not Passing).

Nothing on disk is changed: every plant is made in memory.

On copies of the real LEDGER_CONSOLIDATED.md and LEDGER_HISTORY.md:
  0. untouched: the check finds nothing (the control);
  1. a closed block dropped from the history file;
  2. a note cut partway (its first two lines gone from the history file);
  3. a handle whole in both files (a closed block copied back to the ledger);
  4. an item over the 300-line limit (lines added to an open item);
  5. a note gone from the history file, its item's pointer line unchanged.
On a small ledger made here, moved and then proved:
  6. untouched: the proof passes (the control);
  7. one byte changed in a moved run: the proof fails, naming the run;
  8. a moved run dropped from the history file: the proof fails.

Usage: python test_ledger_history.py   (from the orrery's root)
Prints one line per plant and ends with "LEDGER HISTORY TEST: PASS" or
"LEDGER HISTORY TEST: RED -- <what was missed>"; exit 1 on red.

Role: test
Domain: dev_tools

Module updated: December 18, 2026 with Anthropic's Claude Opus 5.5 (new:
L-522 step 4).
"""
import pathlib
import re
import sys

import ledger_history as lh
import ledger_index as li

ROOT = pathlib.Path(__file__).resolve().parent
CLOSED = li.CLOSED_STATUSES


def read(name):
    return (ROOT / name).read_text(encoding='utf-8').split('\n')


def caught(probs, pattern):
    return [p for p in probs if re.search(pattern, p)]


def main():
    results = []

    def record(name, ok, detail):
        results.append((name, ok))
        print('%-4s %s -- %s' % ('ok' if ok else 'MISS', name, detail))

    led = read('LEDGER_CONSOLIDATED.md')
    his = read(lh.HISTORY_NAME)

    # 0. the control
    probs = lh.check(led, his, CLOSED)
    record('0 untouched copies', not probs,
           'no problem found' if not probs else '%d found: %s' % (len(probs), probs[0]))

    runs, _ = lh.parse_history(his)
    closed = [(lab, body, i) for lab, body, i in runs if lab.endswith('closed')]
    notes = [(lab, body, i) for lab, body, i in runs if lab.endswith(' note') and len(body) > 4]

    # 1. a closed block dropped
    lab, body, i = closed[len(closed) // 2]
    h = lab.split()[0]
    plant = his[:i] + his[i + 1 + len(body):]
    hit = caught(lh.check(led, plant, CLOSED), r'^%s: no block in either file' % re.escape(h))
    record('1 a closed block dropped (%s)' % h, bool(hit), hit[0] if hit else 'not named')

    # 2. a note cut partway
    lab, body, i = notes[0]
    h = lab.split()[0]
    m = lh.MARK_RE.match(his[i])
    marker = '<!-- moved %s: %s, %d lines -->' % (m.group(1), lab, len(body) - 2)
    plant = his[:i] + [marker] + his[i + 3:]
    hit = caught(lh.check(led, plant, CLOSED), r'^%s: a note in .* does not begin at a note' % re.escape(h))
    record('2 a note cut partway (%s)' % h, bool(hit), hit[0] if hit else 'not named')

    # 3. a handle whole in both files
    lab, body, i = closed[-1]
    h = lab.split()[0]
    d = next(k for k, l in enumerate(led) if l.startswith('## D. '))
    plant = led[:d] + body + led[d:]
    hit = caught(lh.check(plant, his, CLOSED), r'^%s: a whole block in both files' % re.escape(h))
    record('3 a handle whole in both files (%s)' % h, bool(hit), hit[0] if hit else 'not named')

    # 4. an item over the limit
    spans = lh.block_spans(led)
    h, s, e = max(((h, s, e) for h, s, e in spans
                   if lh.status_of(led, s) not in CLOSED and lh.trimmed_len(led, s, e) <= lh.ITEM_LIMIT),
                  key=lambda x: lh.trimmed_len(led, x[1], x[2]))
    n = lh.trimmed_len(led, s, e)
    plant = led[:s + n] + ['- a planted line %d' % k for k in range(lh.ITEM_LIMIT + 1 - n + 5)] + led[s + n:]
    hit = caught(lh.check(plant, his, CLOSED), r'L-%s: \d+ lines, over the %d-line limit' % (h, lh.ITEM_LIMIT))
    record('4 an item over the limit (L-%s)' % h, bool(hit), hit[0] if hit else 'not named')

    # 5. a note gone, its pointer unchanged
    lab, body, i = notes[-1]
    h = lab.split()[0]
    plant = his[:i] + his[i + 1 + len(body):]
    hit = caught(lh.check(led, plant, CLOSED), r'^%s: its pointer line says \d+ older notes' % re.escape(h))
    record('5 a note gone, its pointer unchanged (%s)' % h, bool(hit), hit[0] if hit else 'not named')

    # 6-8. the proof, on a small ledger made here
    small = ['# A small ledger', '', 'Module updated: a stamp', 'that runs two lines', '',
             '## A. ACTIVE', '',
             '#### [L-001] An open item that is long',
             '<!-- L:001 status:OPEN upd:2026-12-18 section:A flag: rice: -->',
             'Its opening.', '']
    for k in range(40):
        small += ['**Note:** (2026-12-%02d) note %d' % (1 + k % 18, k)] + ['  a line of note %d' % k] * 9 + ['']
    small += ['**Gap:** what is left.', '**Ref:** none.', '',
              '#### [L-002] A closed item', '<!-- L:002 status:DONE upd:2026-12-18 section:C flag: rice: -->',
              'Done.', '', '## C. RECONCILED LEDGER -- DONE', '']
    text = '\n'.join(small)
    new_l, new_h, _rep = lh.apply(text, None, CLOSED, ['## C. RECONCILED LEDGER'], today='2026-12-18')
    ok, rep = lh.prove(text, new_l, None, new_h, li.START, li.END)
    record('6 the proof, untouched', ok, rep[-1])

    hl = new_h.split('\n')
    j = next(k for k, l in enumerate(hl) if 'L-001 note' in l) + 2
    hl[j] = hl[j][:-1] + ('X' if hl[j][-1:] != 'X' else 'Y')
    ok, rep = lh.prove(text, new_l, None, '\n'.join(hl), li.START, li.END)
    fail = [r for r in rep if r.startswith('FAIL: L-001 note') and 'byte for byte' in r]
    record('7 one byte changed in a moved note', (not ok) and bool(fail),
           fail[0] if fail else 'not named')

    hl = new_h.split('\n')
    j = next(k for k, l in enumerate(hl) if 'L-002 closed' in l)
    n = int(lh.MARK_RE.match(hl[j]).group(3))
    ok, rep = lh.prove(text, new_l, None, '\n'.join(hl[:j] + hl[j + 1 + n:]), li.START, li.END)
    fail = [r for r in rep if r.startswith('FAIL: the old ledger')]
    record('8 a moved closed item dropped', (not ok) and bool(fail), fail[0][:120] if fail else 'not named')

    missed = [n for n, ok in results if not ok]
    print('')
    if missed:
        print('LEDGER HISTORY TEST: RED -- missed: ' + '; '.join(missed))
        return 1
    print('LEDGER HISTORY TEST: PASS -- %d plants and controls, each as expected, by name'
          % len(results))
    return 0


if __name__ == '__main__':
    sys.exit(main())
