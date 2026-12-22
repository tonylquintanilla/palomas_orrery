#!/usr/bin/env python3
"""
ledger_history.py - The ledger's companion file, LEDGER_HISTORY.md: what
moves there, the proof that nothing was lost, the checks, and one search
over both files (L-522, step 4 of the document caps).

Tony's rulings of Nov 10 and Dec 18, 2026 (L-522): the ledger keeps what a
session works from. Three things move, word for word, to LEDGER_HISTORY.md
beside it, under the same handles:
  - every closed item (status DONE), its whole detail block. Its row stays
    in the ledger's index, one line, and says the detail is in the history
    file;
  - the oldest whole notes of an open item over ITEM_LIMIT (300) lines,
    oldest first, until it is at or under the limit. The item keeps its
    title, metadata line, opening, current Gap, its Refs and its newest
    notes, and one pointer line saying how many older notes are in the
    history file and up to which date. An item that whole notes cannot
    bring under the limit is named and left whole;
  - the "Module updated:" stamps at the ledger's top. No stamp is added
    there from now on: each note's first line is its stamp (Tony, Dec 18,
    15:32, "A").

A NOTE is a run of lines inside an item that begins at a note's edge:
  - a line beginning **Note, **Claude, **Tony (not **Tony-action), **Gap,
    **Ref, or a '##### ' subheading; or
  - before the item's first such line, a bullet at the margin that opens
    with bold ('- **'), the form older items keep their dated entries in.
The first note is the item's opening, always kept. The current Gap is the
last Gap whose first line does not say "superseded". A note is never cut.

Nothing is written unless the proof passes: the old ledger with every run
the history file gained taken out of it equals the new ledger without its
pointer lines and index zone, byte for byte; and the old history file is
the new one with those runs taken out. Each run is found by its own text,
not by the plan that moved it.

The functions here are called by ledger_index.py, whose run (the
maintenance run's "Ledger index" row, and the dashboard's "Ledger Index"
button) moves and checks; `ledger_index.py --check` checks both files and
`ledger_index.py --find WORDS` searches both.

Role: devtool
Domain: dev_tools

Module updated: December 18, 2026 with Anthropic's Claude Opus 5.5 (new:
L-522 step 4, the ledger reduced).
Module updated: December 21, 2026 with Anthropic's Claude Opus 5.6 (L-522:
check() holds a closed item's pointer line to its older notes too; until
now an older note of a closed item could go missing unnamed.)
"""
import datetime
import re

HISTORY_NAME = 'LEDGER_HISTORY.md'
ITEM_LIMIT = 300
LEDGER_BEGAN = '2026-06-01'   # consolidated June 7, 2026 from handoff v28

# Handles that never had a block (a draft handle superseded before it
# landed). Pinned here so a block that vanished from both files is caught
# by name rather than counted as one more retired handle. Read from the
# ledger's index line at orrery e5a8134 on 2026-12-18. A new retirement is
# added here by hand, with its date.
KNOWN_RETIRED = {59, 81, 82, 83, 84, 438, 439}

HEAD_RE = re.compile(r'^####\s*\[L-(\d+)(?:\s*\|\s*#?([\w.\-/]+))?\]\s*(.+?)\s*$')
SECTION_RE = re.compile(r'^#{1,3}\s')
POINTER = '**In LEDGER_HISTORY.md:**'
FIELD_RE = re.compile(r'^(\*\*(Note|Claude|Tony(?!-action)|Gap|Ref)\b|##### )')
BULLET_RE = re.compile(r'^- \*\*')
STAMP_RE = re.compile(r'^Module updated:')
MARK_RE = re.compile(r'^<!-- moved (\d{4}-\d\d-\d\d): (L-\d+ closed|L-\d+ note|stamps), (\d+) lines -->$')
OLDER_RE = re.compile(r'^### Older notes of L-(\d+)\b')

SEC_STAMPS = '## Header stamps, moved from the ledger\'s top'
SEC_CLOSED = '## Closed items'
SEC_OLDER = '## Older notes of open items'

ISO_RE = re.compile(r'\b(20\d\d)-(\d\d)-(\d\d)\b')
MONTHS = {m: i + 1 for i, m in enumerate(
    ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'])}
MONTH_RE = re.compile(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? (\d{1,2})(?:, (20\d\d))?\b')


# ---- reading ---------------------------------------------------------------

def block_spans(lines):
    """[(handle, start, end)] for every #### [L-NNN] block; end is the next
    block header or '#'/'##'/'###' heading (trailing blank lines included)."""
    heads = [i for i, l in enumerate(lines) if HEAD_RE.match(l) or SECTION_RE.match(l)
             or OLDER_RE.match(l) or MARK_RE.match(l)]
    out = []
    for k, i in enumerate(heads):
        m = HEAD_RE.match(lines[i])
        if m:
            end = heads[k + 1] if k + 1 < len(heads) else len(lines)
            out.append((m.group(1), i, end))
    return out


def trimmed_len(lines, s, e):
    """An item's length: its header to its last non-blank line."""
    while e > s + 1 and lines[e - 1].strip() == '':
        e -= 1
    return e - s


def status_of(lines, s):
    m = re.match(r'^<!--\s*L:\d+\s+status:(\S+)', lines[s + 1]) if s + 1 < len(lines) else None
    return m.group(1) if m else None


def notes_of(lines, s, e):
    """Split an item's body (after its metadata line) into notes:
    [(start, end, kind)], kind one of opening, pointer, gap, gap-old, ref, note."""
    starts, seen_field = [], False
    for i in range(s + 2, e):
        line = lines[i]
        if line.startswith(POINTER):
            starts.append(i)
        elif FIELD_RE.match(line):
            starts.append(i)
            seen_field = True
        elif not seen_field and BULLET_RE.match(line):
            starts.append(i)
    if not starts or starts[0] != s + 2:
        starts = [s + 2] + starts
    out = []
    for k, a in enumerate(starts):
        b = starts[k + 1] if k + 1 < len(starts) else e
        first = lines[a]
        if k == 0:
            kind = 'opening'
        elif first.startswith(POINTER):
            kind = 'pointer'
        elif first.startswith('**Gap'):
            kind = 'gap-old' if 'superseded' in first.lower() else 'gap'
        elif first.startswith('**Ref'):
            kind = 'ref'
        else:
            kind = 'note'
        out.append((a, b, kind))
    gaps = [n for n in out if n[2] == 'gap']
    if len(gaps) > 1:  # only the last un-superseded Gap is current
        out = [(a, b, 'gap-old') if (a, b, k) in gaps[:-1] else (a, b, k) for a, b, k in out]
    return out


def note_date(text_lines, fallback_year):
    """The date a note carries on its first three lines, as YYYY-MM-DD, and
    where it was read; (None, None) if it carries none."""
    # Only a date inside the ledger's own span counts: a note that quotes
    # an older commit's date ("On 2025-04-05 (e3ca900) ...") is not dated
    # by it.
    head = ' '.join(text_lines[:3])
    today = datetime.date.today().isoformat()
    for m in ISO_RE.finditer(head):
        if LEDGER_BEGAN <= m.group(0) <= today:
            return m.group(0), 'iso'
    m = MONTH_RE.search(head)
    if m and fallback_year:
        year = m.group(3) or fallback_year
        d = '%s-%02d-%02d' % (year, MONTHS[m.group(1).lower()], int(m.group(2)))
        if LEDGER_BEGAN <= d <= today:
            return d, 'month'
    return None, None


def stamp_span(lines):
    """(start, end) of the run of 'Module updated:' stamps above the ledger's
    first '## ' heading, or None. The run ends at the first blank line."""
    top = next((i for i, l in enumerate(lines) if l.startswith('## ')), len(lines))
    s = next((i for i in range(top) if STAMP_RE.match(lines[i])), None)
    if s is None:
        return None
    e = s
    while e < top and lines[e].strip() != '':
        e += 1
    return s, e


def parse_history(lines):
    """Every moved run in the history file: [(label, text_lines, marker_line)],
    label 'L-NNN closed', 'L-NNN note' or 'stamps'. A run is the lines after
    its marker comment, as many as the marker says."""
    runs, problems = [], []
    i = 0
    while i < len(lines):
        m = MARK_RE.match(lines[i])
        if m:
            n = int(m.group(3))
            body = lines[i + 1:i + 1 + n]
            if len(body) != n:
                problems.append('LEDGER_HISTORY.md line %d: %s says %d lines, the file ends first'
                                % (i + 1, m.group(2), n))
            runs.append((m.group(2), body, i))
            i += 1 + n
            continue
        i += 1
    return runs, problems


def history_skeleton(today):
    return [
        '<!-- Doc-Kind: generated | The ledger\'s companion: its closed items, the older notes of its long items and its old header stamps, word for word under their handles. Written by ledger_index.py. -->',
        '# LEDGER_HISTORY.md -- the ledger\'s closed items and older notes',
        '',
        'This file holds, word for word, what left LEDGER_CONSOLIDATED.md:',
        'every closed item, the oldest notes of any item over %d lines, and the' % ITEM_LIMIT,
        'stamps its top carried until %s. Every item keeps its row in the' % today,
        'ledger\'s index, and an item with notes here carries a line saying so.',
        'Tony\'s rulings of Nov 10 and Dec 18, 2026 (L-522, document caps).',
        '',
        'Search both files at once, never one: `python ledger_index.py --find',
        'WORDS` prints each hit with its handle and its file. ledger_index.py',
        'writes this file; each run is opened by a line saying when it moved',
        'and how many lines it has, and nothing here is edited by hand.',
        '',
        SEC_STAMPS,
        '',
        SEC_CLOSED,
        '',
        SEC_OLDER,
        '',
    ]


# ---- moving ------------------------------------------------------------------

def plan(lines, closed_statuses):
    """What the run would move: {'stamps': (s, e) or None,
    'closed': [(handle, s, e)], 'trim': [(handle, title, [(a, b)], total_after)],
    'whole': [(handle, length, why)]}."""
    out = {'stamps': stamp_span(lines), 'closed': [], 'trim': [], 'whole': []}
    for handle, s, e in block_spans(lines):
        st = status_of(lines, s)
        if st in closed_statuses:
            out['closed'].append((handle, s, e))
            continue
        if trimmed_len(lines, s, e) <= ITEM_LIMIT:
            continue
        notes = notes_of(lines, s, e)
        has_pointer = any(k == 'pointer' for _a, _b, k in notes)
        movable = [(a, b) for a, b, k in notes if k in ('note', 'gap-old')]
        gone, moved = set(), []
        for a, b in movable:
            kept = [ln for i, ln in enumerate(lines[s:e], s)
                    if not any(x <= i < y for x, y in moved)]
            size = trimmed_len(kept, 0, len(kept)) + (0 if (has_pointer or not moved) else 1)
            if size <= ITEM_LIMIT:
                break
            moved.append((a, b))
        kept = [ln for i, ln in enumerate(lines[s:e], s) if not any(x <= i < y for x, y in moved)]
        size = trimmed_len(kept, 0, len(kept)) + (0 if (has_pointer or not moved) else 1)
        if size > ITEM_LIMIT:
            out['whole'].append((handle, trimmed_len(lines, s, e),
                                 'whole notes cannot bring it under %d (it would still be %d)'
                                 % (ITEM_LIMIT, size)))
            continue
        m = HEAD_RE.match(lines[s])
        out['trim'].append((handle, m.group(3), moved, size))
    return out


def _insert_at_section_end(hist, section, new_lines):
    """Insert new_lines at the end of a '## ' section of the history file."""
    # The end is the next heading, not the last non-blank line: a run's own
    # trailing blank lines belong to it (its marker counts them).
    s = hist.index(section)
    e = next((i for i in range(s + 1, len(hist)) if hist[i].startswith('## ')), len(hist))
    hist[e:e] = new_lines
    return hist


def _older_section(hist, handle, title):
    """Return the index just past the end of handle's '### Older notes of'
    sub-section inside SEC_OLDER, creating it at the section's end if needed."""
    head = '### Older notes of L-%s: %s' % (handle, title)
    idx = next((i for i, l in enumerate(hist) if OLDER_RE.match(l) and OLDER_RE.match(l).group(1) == handle), None)
    if idx is None:
        _insert_at_section_end(hist, SEC_OLDER, [head, ''])
        idx = hist.index(head)
    e = next((i for i in range(idx + 1, len(hist)) if hist[i].startswith('## ') or hist[i].startswith('### ')), len(hist))
    return e


def pointer_line(count, date):
    return ('%s %d older note%s of this item, to %s, are there under "Older notes of '
            'this handle"; search both files with `python ledger_index.py --find`.'
            % (POINTER, count, '' if count == 1 else 's', date or 'notes that carry no date'))


CLOSED_POINTER = ('%s the closed items that stood under this heading, each under its handle, '
                  'word for word; every one keeps its row in the index above. An item that closes '
                  'moves there at ledger_index.py\'s next run.' % POINTER)


def apply(ledger_text, history_text, closed_statuses, closed_headings=(), today=None):
    """Move what plan() names. closed_headings: the ledger's headings that
    held closed items, each given a pointer line once. Returns (new_ledger,
    new_history, report)."""
    today = today or datetime.date.today().isoformat()
    lines = ledger_text.split('\n')
    hist = history_text.split('\n') if history_text is not None else history_skeleton(today)
    p = plan(lines, closed_statuses)
    report = {'stamps': 0, 'closed': [], 'trim': [], 'whole': p['whole']}
    delete = set()        # ledger line indexes that leave
    insert = {}           # ledger line index -> line to put before it

    for heading in closed_headings:
        h = next((i for i, l in enumerate(lines) if l.startswith(heading)), None)
        if h is None:
            continue
        at = h + 2 if h + 1 < len(lines) and lines[h + 1] == '' else h + 1
        if at < len(lines) and lines[at].startswith(POINTER):
            continue
        insert[at] = CLOSED_POINTER

    if p['stamps']:
        s, e = p['stamps']
        block = lines[s:e]
        _insert_at_section_end(hist, SEC_STAMPS,
                               ['<!-- moved %s: stamps, %d lines -->' % (today, len(block))] + block)
        delete.update(range(s, e))
        insert[s] = ('%s the %d "Module updated:" stamps this top carried until %s. No stamp is '
                     'added here: each note\'s first line is its stamp (Tony, Dec 18, 2026, L-522).'
                     % (POINTER, sum(1 for l in block if STAMP_RE.match(l)), today))
        report['stamps'] = sum(1 for l in block if STAMP_RE.match(l))

    for handle, s, e in p['closed']:
        block = lines[s:e]
        _insert_at_section_end(hist, SEC_CLOSED,
                               ['<!-- moved %s: L-%s closed, %d lines -->' % (today, handle, len(block))] + block)
        delete.update(range(s, e))
        report['closed'].append(handle)

    for handle, title, moved, size in p['trim']:
        s = next(b for h, b, _e in block_spans(lines) if h == handle)
        e = next(_e for h, b, _e in block_spans(lines) if h == handle)
        upd_year = re.search(r'upd:(20\d\d)', lines[s + 1])
        fallback = upd_year.group(1) if upd_year else None
        for a, b in moved:
            run = lines[a:b]
            at = _older_section(hist, handle, title)
            hist[at:at] = ['<!-- moved %s: L-%s note, %d lines -->' % (today, handle, len(run))] + run
            delete.update(range(a, b))
        # the pointer: count every note of this handle now in the history file
        runs, _ = parse_history(hist)
        mine = [r for r in runs if r[0] == 'L-%s note' % handle]
        date = None
        year = fallback
        for _lab, body, _i in mine:            # walk forward so a month-only date takes the last year seen
            d, how = note_date(body, year)
            if d:
                date = d
                year = d[:4]
        notes = notes_of(lines, s, e)
        old_ptr = [a for a, _b, k in notes if k == 'pointer']
        new_ptr = pointer_line(len(mine), date)
        if old_ptr:
            delete.add(old_ptr[0])
            insert[old_ptr[0]] = new_ptr
        else:
            opening_end = notes[0][1]
            insert[opening_end] = new_ptr
        kept_first = next(((a, b) for a, b, k in notes if k == 'note' and (a, b) not in moved), None)
        kept_date = note_date(lines[kept_first[0]:kept_first[1]], year)[0] if kept_first else None
        report['trim'].append((handle, len(moved), sum(b - a for a, b in moved),
                               trimmed_len(lines, s, e), size, date, kept_date))

    if not (p['stamps'] or p['closed'] or p['trim']):
        insert = {}   # nothing moved: no pointer under an empty heading either
    out = []
    for i, line in enumerate(lines):
        if i in insert:
            out.append(insert[i])
        if i not in delete:
            out.append(line)
    if len(lines) in insert:
        out.append(insert[len(lines)])
    return '\n'.join(out), '\n'.join(hist), report


def describe(report):
    """The run's own account of what moved, one line per item trimmed."""
    out = []
    if report['stamps']:
        out.append('MOVED: %d "Module updated:" stamps from the ledger\'s top.' % report['stamps'])
    if report['closed']:
        out.append('MOVED: %d closed item(s): %s.' % (len(report['closed']),
                                                      fmt_handles(['L-' + h for h in report['closed']])))
    for handle, n, nlines, before, after, to_date, kept_date in report['trim']:
        out.append('TRIMMED: L-%s, %d -> %d lines: %d older note(s), %d lines, to %s; '
                   'its oldest note kept is dated %s.'
                   % (handle, before, after, n, nlines, to_date or 'notes that carry no date',
                      kept_date or 'nothing (no dated note kept)'))
    return out


# ---- the proof (item 5 of the brief) ------------------------------------------

def _strip_for_proof(lines, start_marker, end_marker):
    """Drop the index zone and every pointer line."""
    out, inside = [], False
    for line in lines:
        if line.startswith(start_marker[:30]):
            inside = True
        if not inside and not line.startswith(POINTER):
            out.append(line)
        if inside and line.startswith(end_marker):
            inside = False
    return out


def prove(old_ledger, new_ledger, old_history, new_history, start_marker, end_marker):
    """Return (ok, lines_of_report). Each run the history file gained is
    found by its own text in the old ledger, inside its own handle's block
    (or the top, for stamps), and taken out; what is left must equal the new
    ledger without pointer lines or index zone. The old history file must
    equal the new one with those runs taken out."""
    rep, ok = [], True
    old_runs, p1 = parse_history(old_history.split('\n')) if old_history is not None else ([], [])
    new_runs, p2 = parse_history(new_history.split('\n'))
    for p in p1 + p2:
        rep.append('FAIL: ' + p)
        ok = False
    # runs gained = new runs minus old runs, matched by marker line text and body
    old_keys = {}
    for lab, body, _i in old_runs:
        old_keys[(lab, tuple(body))] = old_keys.get((lab, tuple(body)), 0) + 1
    gained = []
    for lab, body, i in new_runs:
        k = (lab, tuple(body))
        if old_keys.get(k):
            old_keys[k] -= 1
        else:
            gained.append((lab, body, i))
    lost = [k for k, v in old_keys.items() if v]
    for lab, body in lost:
        rep.append('FAIL: %s (%d lines) was in the old history file and is not in the new one' % (lab, len(body)))
        ok = False

    # the history check: new history minus gained runs (and their markers,
    # and section headings it created) equals the old history
    if old_history is not None:
        nh = new_history.split('\n')
        drop = set()
        for lab, body, i in gained:
            drop.update(range(i, i + 1 + len(body)))
        rest = [l for j, l in enumerate(nh) if j not in drop]
        def norm(ls):
            return [l for l in ls if l != '' and not OLDER_RE.match(l)]
        if norm(rest) != norm(old_history.split('\n')):
            rep.append('FAIL: the history file changed other than by the runs it gained')
            ok = False

    # the ledger check
    old = old_ledger.split('\n')
    spans = {h: (s, e) for h, s, e in block_spans(old)}
    stamp = stamp_span(old)
    taken = [False] * len(old)
    counts = {'closed': [], 'note': {}, 'stamps': 0}
    for lab, body, _i in gained:
        n = len(body)
        if lab == 'stamps':
            lo, hi = (stamp if stamp else (0, 0))
        else:
            h = lab.split()[0][2:]
            if h not in spans:
                rep.append('FAIL: %s has no block in the old ledger' % lab)
                ok = False
                continue
            lo, hi = spans[h]
        hit = None
        for a in range(lo, hi - n + 1):
            if not any(taken[a:a + n]) and old[a:a + n] == body:
                hit = a
                break
        if hit is None:
            rep.append('FAIL: %s (%d lines) is not found byte for byte in the old ledger where it belongs'
                       % (lab, n))
            ok = False
            continue
        for j in range(hit, hit + n):
            taken[j] = True
        if lab == 'stamps':
            counts['stamps'] += sum(1 for l in body if STAMP_RE.match(l))
        elif lab.endswith('closed'):
            counts['closed'].append(lab.split()[0])
        else:
            counts['note'][lab.split()[0]] = counts['note'].get(lab.split()[0], 0) + 1
    rest = [l for j, l in enumerate(old) if not taken[j]]
    a = _strip_for_proof(rest, start_marker, end_marker)
    b = _strip_for_proof(new_ledger.split('\n'), start_marker, end_marker)
    if a != b:
        k = next((j for j in range(min(len(a), len(b))) if a[j] != b[j]), min(len(a), len(b)))
        rep.append('FAIL: the old ledger, with the moved runs taken out, differs from the new ledger '
                   'at its line %d of %d (old %r / new %r)'
                   % (k + 1, len(b), a[k][:60] if k < len(a) else None, b[k][:60] if k < len(b) else None))
        ok = False
    moved_lines = sum(len(b) for _l, b, _i in gained)
    rep.append('PROOF: %d run(s) gained by %s, %d lines, each found byte for byte where it left: '
               '%d closed item(s), %d note(s) of %d item(s), %d stamp(s); the ledger left behind '
               'equals the new ledger without its pointer lines and index (%d lines compared)%s.'
               % (len(gained), HISTORY_NAME, moved_lines, len(counts['closed']),
                  sum(counts['note'].values()), len(counts['note']), counts['stamps'], len(b),
                  '' if old_history is None else '; the old history file is the new one without them'))
    rep.append('  notes by item: ' + (', '.join('%s %d' % (h, n) for h, n in sorted(
        counts['note'].items(), key=lambda x: int(x[0][2:]))) or 'none'))
    rep.append('  closed items: ' + (fmt_handles(counts['closed']) or 'none'))
    rep.append('PROOF: ' + ('PASS' if ok else 'FAIL -- nothing written'))
    return ok, rep


def fmt_handles(handles):
    nums = sorted(int(h[2:]) for h in handles)
    if not nums:
        return ''
    parts, lo = [], nums[0]
    prev = lo
    for n in nums[1:] + [None]:
        if n is not None and n == prev + 1:
            prev = n
            continue
        parts.append('L-%03d' % lo if lo == prev else 'L-%03d-%03d' % (lo, prev))
        if n is not None:
            lo = prev = n
    return ', '.join(parts)


# ---- the checks (item 5, every run) -------------------------------------------

def pointer_problem(h, block, counts):
    """[text] when a block's pointer line and the older notes the history
    file holds for it (counts, by handle) disagree."""
    ptr = [l for l in block if l.startswith(POINTER)]
    m = re.match(re.escape(POINTER) + r' (\d+) older note', ptr[0]) if ptr else None
    have = counts.get('L-' + h, 0)
    if (m and int(m.group(1)) != have) or (not m and have):
        return ['L-%s: its pointer line says %s older notes, %s holds %d'
                % (h, m.group(1) if m else 'no', HISTORY_NAME, have)]
    return []


def check(ledger_lines, history_lines, closed_statuses):
    """Problems with the two files together, each by name."""
    probs = []
    led = {h: (s, e) for h, s, e in block_spans(ledger_lines)}
    his = {h: (s, e) for h, s, e in block_spans(history_lines)}
    for h in sorted(set(led) & set(his), key=int):
        probs.append('L-%s: a whole block in both files (the ledger and %s)' % (h, HISTORY_NAME))
    every = set(int(h) for h in led) | set(int(h) for h in his)
    if every:
        for n in range(1, max(every) + 1):
            if n not in every and n not in KNOWN_RETIRED:
                probs.append('L-%03d: no block in either file, and not a retired handle' % n)
    runs, p = parse_history(history_lines)
    probs.extend(p)
    for lab, body, i in runs:
        if lab == 'stamps':
            if body and not STAMP_RE.match(body[0]):
                probs.append('%s line %d: the stamps run does not begin at a stamp' % (HISTORY_NAME, i + 2))
            continue
        h = lab.split()[0]
        if lab.endswith('closed'):
            if not body or not HEAD_RE.match(body[0]):
                probs.append('%s: its closed run in %s does not begin at its header' % (h, HISTORY_NAME))
            elif HEAD_RE.match(body[0]).group(1) != h[2:]:
                probs.append('%s: its closed run in %s holds L-%s' % (h, HISTORY_NAME, HEAD_RE.match(body[0]).group(1)))
        elif not body or not (FIELD_RE.match(body[0]) or BULLET_RE.match(body[0])):
            probs.append('%s: a note in %s (line %d) does not begin at a note\'s edge: %r'
                         % (h, HISTORY_NAME, i + 2, (body[0] if body else '')[:60]))
    # a closed block in history whose status is not closed
    for h, (s, e) in his.items():
        st = status_of(history_lines, s)
        if st not in closed_statuses:
            probs.append('L-%s: status %s, but its block is in %s' % (h, st, HISTORY_NAME))
    # in the ledger: closed blocks still there, items over the limit,
    # pointer counts that disagree with the history file
    counts = {}
    for lab, _b, _i in runs:
        if lab.endswith(' note'):
            counts[lab.split()[0]] = counts.get(lab.split()[0], 0) + 1
    for h, (s, e) in led.items():
        if status_of(ledger_lines, s) in closed_statuses:
            probs.append('[auto-fix] L-%s: closed, moves to %s at the next run' % (h, HISTORY_NAME))
            continue
        n = trimmed_len(ledger_lines, s, e)
        if n > ITEM_LIMIT:
            probs.append('[auto-fix] L-%s: %d lines, over the %d-line limit for one item' % (h, n, ITEM_LIMIT))
        probs.extend(pointer_problem(h, ledger_lines[s:e], counts))
    # a closed item keeps its pointer line in the block that moved, so its
    # older notes are counted there too (L-597, the first such, Dec 21, 2026)
    for h, (s, e) in his.items():
        probs.extend(pointer_problem(h, history_lines[s:e], counts))
    for h in counts:
        if h[2:] not in led and h[2:] not in his:
            probs.append('%s: notes in %s, and no block in either file' % (h, HISTORY_NAME))
    st = stamp_span(ledger_lines)
    if st:
        probs.append('[auto-fix] the ledger\'s top carries %d "Module updated:" line(s); they move to %s'
                     % (sum(1 for l in ledger_lines[st[0]:st[1]] if STAMP_RE.match(l)), HISTORY_NAME))
    return probs


# ---- the one search (item 6) ----------------------------------------------------

def find(words, files):
    """Print every line holding all the words (any case), with the handle it
    sits under and its file. files: [(name, lines)]."""
    ws = [w.lower() for w in words]
    total = {}
    for name, lines in files:
        handle = '(top)'
        for i, line in enumerate(lines):
            m = HEAD_RE.match(line) or OLDER_RE.match(line)
            if m:
                handle = 'L-' + m.group(1)
            elif line.startswith('## '):
                handle = '(%s)' % line[3:40].strip()
            low = line.lower()
            if all(w in low for w in ws):
                print('%-8s %-22s %6d: %s' % (handle, name, i + 1, line.strip()[:110]))
                total[name] = total.get(name, 0) + 1
    print('FIND: %s -- %s' % (' '.join(words), ', '.join(
        '%d in %s' % (total.get(n, 0), n) for n, _l in files)))
