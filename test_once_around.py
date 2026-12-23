"""
test_once_around.py -- the check that a moon's printed period is the time
it takes to go once around, measured from JPL's positions (L-536), and
that nothing that draws an orbit took it in place of the fitted period.

WHAT IT CHECKS

    1. THE MEASURE AGAINST THE SURVEY. once_around.measure, run on JPL's
       positions recorded in
       documentation/worksheets/once_around_answers_L536.json (asked as
       once_around.measure_body asks them), must agree with the survey's
       once-around figures for Io, Phobos, Deimos, the Moon, Titan and
       Charon within the limits the brief gives (the review of Dec 1, item
       1, from each figure's fit error and its two halves). The survey
       (documentation/check_L557_real_miss_from_nights_20261130.py) took
       its angles from the website's stored nights; this measure takes
       them from JPL's positions, so the two share no arithmetic.
    2. A KNOWN ORBIT. On positions this file makes for a circle of a period
       it chooses, sampled as the measure samples, the measure returns
       that period, counts its trips and finds its two halves equal.
    3. THE STORE AND THE HOVER. Every moon's period record in
       data/osculating_cache.json (once_around.is_moon_record) carries its
       measure; the hover prints it at the figures its range earns, with
       sentence P, whose words are typed here from Tony's ruling of Dec 1,
       11:36, never read from orbital_period.py.
    4. THE EXPORT. export_objects.period_block serves the same figures,
       trips and sentence the hover prints; "days" stays the fitted period.
    5. THE FITTED PERIOD STILL DRAWS. orbital_period.period_for_computation,
       which dates a moon's markers and sets its Keplerian motion, returns
       the record's fitted days for every moon, never the once-around.
    6. A REFETCH KEEPS THE MEASURE. once_around.carry_forward keeps the
       block for a record fetched again around the same centre, of the
       same target, and drops it for another centre.
    7. THE PLANE (Tony, Dec 1, 15:20). On positions this file makes for a
       tilted orbit whose plane turns about a pole it chooses, the measure
       in that pole's plane returns the time once around the pole, and the
       orbit's mean plane does not. The Moon, measured in the ecliptic from
       JPL's recorded positions, agrees with a sidereal month this file
       sources (NASA's Moon fact sheet) within the two figures' errors.
    8. THE DIGITS. Every stored moon prints at the place the Report test,
       written out here, earns for the largest difference among its whole
       and its halves, unrounded, or at three figures where that earns
       more (Tony, Dec 4, 2026, "Yes": three figures for a visitor). Three
       is the fallback, not a ceiling (Tony, Dec 4, 15:38; Pluto's fold,
       ruling 11, Dec 7): a body of the Pluto system, whose mean-motion
       uncertainty JPL's paper states and a constants row stores, prints
       what the larger of its measure's error and three times P squared
       over 360 times that row earns, with no limit; a
       made-up measure whose halves differ by more than its third figure
       allows loses that figure; a made-up measure that earns seven
       figures, Pan's, prints three; and one just under a power of ten
       keeps three when it rounds up (0.99961 prints 1.00).
    9. ONE FORMATTER. Records of one target and centre carry one block,
       and the hover, the parameters window and the export print one
       figure for a body in every view.
   10. NEREID'S SAMPLING (Tony, Dec 6, 15:57, "A"). measure_body asks
       Nereid (802) at 32 positions a trip and every other moon at 8, the
       counts typed here from the ruling; a stored block's count is its
       rule's.
   11. PLUTO'S SIX IN BOTH VIEWS (the review of Part 3, Dec 7, points 1
       and 2), as the store stands after a plot renewed it. One record for
       one body and centre: no '<moon>@9' beside the plain record, and the
       pre-fetch (osculating_cache_manager.view_record_centre, which both
       of palomas_orrery.py's pre-fetches call) keeps it so. In the
       centre-of-mass view and centred on Pluto, the object's hover and
       the orbit's print each body's measure with its sentence, never
       JPL's fitted period. Centred on Pluto, each moon's orbit is drawn
       from its own '<moon>@999' record with the sentence typed here from
       Tony's ruling of Dec 8, 08:52; Charon with that record taken away
       draws no orbit and says so.
   12. ONE RECORD FOR ONE BODY AND CENTRE, across the whole store (Tony,
       Dec 8: "Please fix the moon too."): no '<name>@<c>' beside a plain
       record already taken around '@<c>'; centred on Earth the pre-fetch
       renews the Moon's own record.
   13. THE PLUTO SYSTEM'S BOX (L-596), in the hover the still plot and the
       animation print: three headings once each, six bullets, each sentence
       as typed here from Tony's approval of Dec 21, the days as Pluto's
       and Charon's records print them, no line over 98 characters or
       wrapped twice; the whole hover, with its date and its sky position,
       31 lines at most with the Sun at the center and 28 with itself
       (Tony's look of Dec 22, "the hover is cut off"); and with the two
       figures unlike, that sentence left out and named in the console.

THE PLANTED FAULTS, each caught by its own name

    the fitted period in place of the measured   OUTSIDE THE SURVEY'S LIMIT
    the hover printing the fitted period         FITTED PERIOD PRINTED
    the once-around figure used to draw          ONCE AROUND USED TO DRAW
    the measure dropped on a refetch             MEASURE LOST ON A REFETCH
    the export's sentence worded apart           EXPORT NOT THE HOVER'S
    a turning orbit measured in its mean plane   MEASURED IN THE WRONG PLANE
    the halves left out of the error             FIGURE NOT EARNED
    the three-figure limit taken away            MORE FIGURES THAN A VISITOR READS
    the paper's figure ignored for Pluto's moons  FIGURE NOT EARNED
    a view formatting the period on its own      VIEWS PRINT APART
    the centre-of-mass view left on the typed    VIEWS PRINT APART
    the orbits' hovers on the typed 27.32        ORBIT HOVER NOT THE MEASURE
    Nereid asked at the common 8 a trip          NEREID SAMPLED TOO COARSELY
    each of Pluto's six with a fetched period    PLUTO VIEW NOT THE MEASURE
      and no measure (six faults, each caught
      naming its body)
    Styx stored twice around the centre of mass  ONE BODY STORED TWICE
    the Moon stored twice around Earth           ONE BODY STORED TWICE
    the centre-of-mass view's fetch keyed to     ONE BODY STORED TWICE
      its own record
    the Pluto view printing its own record       PLUTO VIEW NOT THE MEASURE
    the ruled sentence changed                   PLUTO VIEW SENTENCE NOT AS RULED
    a heading of the Pluto system's box reworded SYSTEM BOX NOT AS APPROVED
    the Pluto system's words not laid out        SYSTEM BOX NOT AS APPROVED
    the Pluto system's box wrapped again at 80   SYSTEM BOX WRAPPED TWICE
    the Pluto system's box too wide              SYSTEM BOX LINE TOO LONG
    the Pluto system's box at the old width      SYSTEM BOX TOO TALL
    the Pluto system's blank lines back          SYSTEM BOX TOO TALL
    a line of the Pluto system's hover too long  SYSTEM BOX LINE TOO LONG
    one figure printed for two bodies unlike     SYSTEM BOX SPEAKS FOR BOTH

The last line starts "ONCE AROUND TEST:", which the maintenance run
quotes, and names what was compared.

Run (VS Code Run button, or):
    python test_once_around.py

Never contacts Horizons.

Role: devtool
Domain: dev_tools

Module created: December 1, 2026 with Anthropic's Claude Opus 5.5 (L-536,
the time once around; Part 1 of the brief of Dec 1, version 2).
Module updated: December 1, 2026, afternoon, with Anthropic's Claude Opus
5.5 (L-536, Tony's word of 15:20: checks 7 to 9, the plane, the digits
and one formatter, with three planted faults.)
Module updated: December 4, 2026 with Anthropic's Claude Opus 5.5 (L-536
and L-558, Saturn's fold, Part 4: check 8 holds the printed period to
three figures at most, Tony's "Yes" of Dec 4, with the limit typed here
from the ruling, not read from orbital_period.py; its made-up measure
now earns two figures, so leaving the halves out still shows; a new
planted fault takes the limit away.)
Module updated: December 6, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Neptune's fold, Part 3: check 10, Nereid asked at 32 positions a trip,
Tony's ruling of 15:57, with its planted fault.)
Module updated: December 7, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Pluto's fold, Part 3: the centre of mass's words, "the center of mass of
Pluto and Charon"; no record is taken around Pluto's own centre; check 8
prints a Pluto-system body by its paper's figure, the rows named here from
ruling 11 and read from constants_new.py, with a planted fault; check 4
reads Pluto's export through its period centre.)
Module updated: December 8, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Pluto's fold, the review of Part 3, points 1 and 2: check 11, Pluto's six
in both views as the store stands after a plot renewed it, replaces the
Pluto and Charon half of the orbit-hover check; ten planted faults, one
for each of the six naming its body.) Later the same day: check 12, one
record for one body and centre across the store, with the Moon's twin
planted (Tony: "Please fix the moon too.").
Module updated: December 21, 2026 with Anthropic's Claude Opus 5.6 (L-596:
check 13, the Pluto system's box in three parts, its sentences typed here
from Tony's approval, with five planted faults.)
Module updated: December 22, 2026 with Anthropic's Claude Opus 5.6 (L-596:
check 13 counts the hover's lines, with the Sun and with itself at the
center; the planted width of 98 is no fault now, so three stand in its
place: wrapped again at 80, a line too long, and a box too tall twice.)
"""
import json
import math
import os
import sys
from contextlib import contextmanager

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import once_around as oa
import orbital_period as op
import export_objects

ANSWERS = os.path.join(HERE, 'documentation', 'worksheets', 'once_around_answers_L536.json')


def _centres_named():
    with open(os.path.join(HERE, export_objects.SOURCE), 'rb') as fh:
        return export_objects.period_centres(
            fh.read().decode('utf-8').replace('\r\n', '\n'))


# The entries that name their period centre (Pluto's '@9'), read as the
# export reads them.
CENTRES_NAMED = _centres_named()
CACHE = os.path.join(HERE, 'data', 'osculating_cache.json')

# The survey's once-around figures and the limits within which a correct
# measure agrees with them, in days.
# Source: documentation/COORD_L536_L558_orrery_periods_fallback_brief_v2_20261201.md,
# Source+: Part 1, "THE CHECK THAT CAN FAIL" -- "Io 1.769138 within
# Source+: 0.00002; Phobos 0.318928 within 0.00004; Deimos 1.262439
# Source+: within 0.00005; the Moon 27.318974 within 0.06; Titan
# Source+: 15.946840 within 0.015; Charon 6.387223 within 0.00001"; the
# Source+: limits are the review's (REVIEW_L536_L558_orrery_brief_20261201.md,
# Source+: item 1), from each figure's fit error and its two halves.
SURVEY = {
    'Io': (1.769138, 0.00002),
    'Phobos': (0.318928, 0.00004),
    'Deimos': (1.262439, 0.00005),
    'Moon': (27.318974, 0.06),
    'Titan': (15.946840, 0.015),
    'Charon': (6.387223, 0.00001),
}

# Sentence P, typed from the ruling (Tony, Dec 1, 11:36, "Yes"): "1.7691
# days. This is how long Io takes to go once around Jupiter. We measured
# it by following where JPL places Io through 80 trips around the
# planet." The planet's words where the centre is a planet; the Moon
# takes "the".
P_WHAT = 'This is how long %s takes to go once around %s.'
P_HOW = 'We measured it by following where JPL places %s through %d trips around %s.'
PLANETS = {'@199': 'Mercury', '@299': 'Venus', '@399': 'Earth', '@499': 'Mars',
           '@599': 'Jupiter', '@699': 'Saturn', '@799': 'Uranus', '@899': 'Neptune'}
OTHER_CENTRES = {'@9': 'the center of mass of Pluto and Charon'}

# The Pluto system's mean-motion uncertainties, by Horizons id: the rows
# that hold them, named here from ruling 11 (Pluto's fold, Dec 7, 2026,
# "B"; Pluto takes Charon's), their values read from constants_new.py,
# where each is cited (Brozovic & Jacobson 2024, AJ 167:256, Section 3.5).
# Used at three sigma.
PAPER_ROWS = {
    '999': 'PLU060_PLUTO_MEAN_MOTION_SIGMA_DEG_PER_DAY',
    '901': 'PLU060_CHARON_MEAN_MOTION_SIGMA_DEG_PER_DAY',
    '902': 'PLU060_NIX_MEAN_MOTION_SIGMA_DEG_PER_DAY',
    '903': 'PLU060_HYDRA_MEAN_MOTION_SIGMA_DEG_PER_DAY',
    '904': 'PLU060_KERBEROS_MEAN_MOTION_SIGMA_DEG_PER_DAY',
    '905': 'PLU060_STYX_MEAN_MOTION_SIGMA_DEG_PER_DAY',
}
PAPER_SIGMAS = 3


def paper_error(block):
    """Three sigma of a Pluto-system body's period from its paper row, in
    days, or None for any other body: dP = P^2/360 dn."""
    row = PAPER_ROWS.get(str(block.get('target')))
    if row is None:
        return None
    import constants_new
    days = float(block['days'])
    return PAPER_SIGMAS * days * days / 360.0 * float(getattr(constants_new, row))


def _flat(text):
    return ' '.join(text.replace('<br>', ' ').split())


def check_survey(findings, counts):
    with open(ANSWERS, encoding='utf-8') as fh:
        answers = json.load(fh)
    for name, (want, limit) in sorted(SURVEY.items()):
        body = answers['bodies'].get(name)
        if not body:
            findings.append(('ANSWER MISSING', '%s: not in %s' % (name, ANSWERS)))
            continue
        got = oa.measure(body['rows'], oa.plane_for(body['target'])[0])
        counts['survey'].append('%s %.7f' % (name, got['days']))
        if abs(got['days'] - want) > limit:
            findings.append(("OUTSIDE THE SURVEY'S LIMIT",
                             '%s: measured %.7f days, the survey %.6f within %g'
                             % (name, got['days'], want, limit)))


def check_known_orbit(findings, counts):
    period, radius, tilt = 3.25, 1.0e-3, math.radians(30.0)
    n = oa.ORBITS * oa.PER_ORBIT
    rows = []
    for i in range(n + 1):
        t = 2461000.5 + i * oa.ORBITS * period / n
        a = 2 * math.pi * (t - 2461000.5) / period
        x, y = radius * math.cos(a), radius * math.sin(a)
        w = 2 * math.pi / period
        vx, vy = -radius * w * math.sin(a), radius * w * math.cos(a)
        rows.append((t, x, y * math.cos(tilt), y * math.sin(tilt),
                     vx, vy * math.cos(tilt), vy * math.sin(tilt)))
    got = oa.measure(rows)
    counts['known'] = 1
    if abs(got['days'] - period) > 1e-9 * period:
        findings.append(('KNOWN ORBIT MISSED', 'a circle of %g days measured %.12f'
                         % (period, got['days'])))
    if got['trips'] != oa.ORBITS:
        findings.append(('TRIPS MISCOUNTED', 'a circle over %d orbits counted %d'
                         % (oa.ORBITS, got['trips'])))
    if got['error_days'] > 1e-9 * period:
        findings.append(('HALVES APART ON A CIRCLE', 'range %g' % got['error_days']))


def _moons(cache):
    types = oa.object_types(HERE)
    return sorted(k for k, v in cache.items() if isinstance(v, dict)
                  and oa.is_moon_record(k, v.get('period'), types))


def check_store(findings, counts):
    with open(CACHE, encoding='utf-8') as fh:
        cache = json.load(fh)
    moons = _moons(cache)
    if not moons:
        findings.append(('NO MOON FOUND', 'no moon record in %s' % CACHE))
    for key in moons:
        rec = cache[key]['period']
        block = rec.get('once_around')
        name = key.split('@')[0]
        if not isinstance(block, dict):
            findings.append(('MOON NOT MEASURED', '%s has no once_around' % key))
            continue
        counts['store'].append(key)
        three = (block['days'],) + tuple(block['halves'])
        err = max(three) - min(three)
        paper = paper_error(block)
        capped = paper is None
        if paper is not None:
            err = max(err, paper)
        text = op.once_around_text(block)
        counts['digits'].append(key)
        if text != expected_text(block['days'], err, capped):
            findings.append(('FIGURE NOT EARNED', '%s prints %s; the Report test on %.3g '
                             '%s give %s, the 10^%d place'
                             % (key, text, err,
                                'and the three-figure limit' if capped else
                                "(the larger of the measure's and the paper's)",
                                expected_text(block['days'], err, capped),
                                shown_place(block['days'], err, capped))))
        centre = rec['center']
        label = PLANETS.get(centre) or OTHER_CENTRES.get(centre)
        where = 'the planet' if centre in PLANETS else label
        body = 'the Moon' if name == 'Moon' else name
        want = ['Orbital period: %s days.' % text, P_WHAT % (body, label),
                P_HOW % (body, int(block['trips']), where)]
        hover = _flat(op.period_hover_lines({'kind': 'fetched', 'days': rec['days'],
                                             'record': rec, 'label': label,
                                             'name': name}))
        for part in want:
            if part not in hover:
                findings.append(('FITTED PERIOD PRINTED' if part == want[0]
                                 else 'SENTENCE P NOT AS RULED',
                                 '%s: the hover lacks "%s" -- it reads "%s"'
                                 % (key, part, hover)))
        # 4. the export, for the record the export reads (the plain key,
        # or the key of the entry's period centre: Pluto's 'Pluto@9')
        centre_named = CENTRES_NAMED.get(name)
        if '@' not in key or key == export_objects.period_key(name, centre_named):
            got, _inputs = export_objects.period_block(
                name, 'satellite', cache, {},
                centre_named if '@' in key else None)
            served = (got or {}).get('once_around') or {}
            counts['export'].append(key)
            if (served.get('days') or {}).get('text') != text \
                    or served.get('trips') != int(block['trips']) \
                    or served.get('sentence') != ' '.join(want)[len('Orbital period: '):]:
                findings.append(("EXPORT NOT THE HOVER'S",
                                 '%s: served %r, the hover %r' % (key, served, ' '.join(want))))
            if (got or {}).get('record', {}).get('days') != rec['days']:
                findings.append(('ONCE AROUND USED TO DRAW',
                                 "%s: the export's record days is not the fitted period" % key))
        # 5. the fitted period still draws
        for_drawing = op.period_for_computation(name, None if '@' not in key else
                                                {'@9': 'Pluto-Charon Barycenter',
                                                 '@399': 'Earth'}.get(centre),
                                                cache=cache)
        if for_drawing.get('days') != rec['days']:
            findings.append(('ONCE AROUND USED TO DRAW',
                             '%s: period_for_computation gave %r, the fitted period is %r'
                             % (key, for_drawing.get('days'), rec['days'])))


# The Report test, written out here (provenance-discipline: the place whose
# half-unit is nearest the error on a log scale, a tie to the coarser;
# never fewer than one figure).
def report_place(value, err):
    p = int(math.floor(math.log10(2.0 * err) + 0.5))
    return min(p, int(math.floor(math.log10(abs(value)))))


# Three figures for a visitor, typed from the ruling (Tony, Dec 4, 2026,
# asked "Should every moon's period show three figures, so Pan's line
# reads "0.575 days"?", "Yes"): the figures earned, and never more than
# three. The place of the third figure is taken from the value rounded to
# three, so 0.99961 prints 1.00.
VISITOR_FIGURES = 3


def shown_place(value, err, capped=True):
    if not capped:
        return report_place(value, err)
    third = (int(math.floor(math.log10(float('%.2e' % abs(value)))))
             - (VISITOR_FIGURES - 1))
    return max(report_place(value, err), third)


def expected_text(value, err, capped=True):
    """value written out to shown_place, compared as text: a place read
    back from text cannot tell 550 at the units from 550 at the tens."""
    p = shown_place(value, err, capped)
    if p < 0:
        return '%.*f' % (-p, value)
    return str(int(round(value / 10.0 ** p)) * 10 ** p)


def printed_place(text):
    t = text.replace(',', '')
    return -len(t.split('.')[1]) if '.' in t else len(t) - len(t.rstrip('0'))


# A sidereal month, sourced here for the Moon's check.
# Source: NASA Goddard, "Moon Fact Sheet",
# Source+: https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html,
# Source+: read 2026-12-01: "Revolution period (days) 27.3217" (the page
# Source+: last updated 11 January 2024). Printed to 0.0001 day, so it
# Source+: carries half of that as its own error.
SIDEREAL_MONTH_DAYS = 27.3217
SIDEREAL_MONTH_HALF_UNIT = 0.00005


def tilted_turning(period, tilt_deg, node_period, pole):
    """Positions of a circular orbit of `period` days tilted tilt_deg to
    the plane square to `pole`, its node turning once in node_period days,
    sampled as the measure samples. Returns (rows, the time once around
    the pole): 360 over the rate of the longitude about the pole, which is
    the rate along the orbit plus the node's."""
    k = [float(c) for c in pole]
    seed = [1.0, 0.0, 0.0] if abs(k[0]) < 0.9 else [0.0, 1.0, 0.0]
    d = sum(a * b for a, b in zip(seed, k))
    e1 = [a - d * b for a, b in zip(seed, k)]
    m = math.sqrt(sum(c * c for c in e1))
    e1 = [c / m for c in e1]
    e2 = [k[1] * e1[2] - k[2] * e1[1], k[2] * e1[0] - k[0] * e1[2],
          k[0] * e1[1] - k[1] * e1[0]]
    inc = math.radians(tilt_deg)
    n = oa.ORBITS * oa.PER_ORBIT
    span = oa.ORBITS * period

    def at(t):
        node = 2 * math.pi * t / node_period
        u = 2 * math.pi * t / period
        # in the pole's frame: node line, then the orbit tilted about it
        xn, yn = math.cos(u), math.sin(u) * math.cos(inc)
        zn = math.sin(u) * math.sin(inc)
        x = xn * math.cos(node) - yn * math.sin(node)
        y = xn * math.sin(node) + yn * math.cos(node)
        return [x * e1[i] + y * e2[i] + zn * k[i] for i in range(3)]
    rows = []
    for i in range(n + 1):
        t = i * span / n
        r = at(t)
        r2 = at(t + 1e-4)
        v = [(b - a) / 1e-4 for a, b in zip(r, r2)]
        rows.append((2461000.5 + t, r[0], r[1], r[2], v[0], v[1], v[2]))
    rate = 1.0 / period + 1.0 / node_period
    return rows, 1.0 / rate


def check_plane(findings, counts):
    pole = oa.pole_vector(oa.ECLIPTIC)
    # the node turns a third of the way round over the span, as the
    # Moon's does over 80 months (18.6 years against about 6)
    rows, truth = tilted_turning(27.3, 5.0, 27.3 * oa.ORBITS * 3, pole)
    right = oa.measure(rows, pole)['days']
    wrong = oa.measure(rows)['days']
    counts['plane'] = '%.7f against %.7f' % (right, truth)
    if abs(right - truth) > 1e-6 * truth:
        findings.append(('MEASURED IN THE WRONG PLANE',
                         'a tilted, turning orbit measured %.7f days about its pole; '
                         'once around the pole is %.7f' % (right, truth)))
    if abs(wrong - truth) <= 1e-6 * truth:
        findings.append(('PLANE CHECK CANNOT FAIL',
                         'the mean plane also gave %.7f, so the check sees nothing' % wrong))
    with open(ANSWERS, encoding='utf-8') as fh:
        moon = json.load(fh)['bodies']['Moon']
    got = oa.measure(moon['rows'], oa.plane_for(moon['target'])[0])
    err = op.once_around_error(got)
    counts['month'] = '%.7f (error %.2g) against %.4f' % (got['days'], err,
                                                          SIDEREAL_MONTH_DAYS)
    if abs(got['days'] - SIDEREAL_MONTH_DAYS) > err + SIDEREAL_MONTH_HALF_UNIT:
        findings.append(('MEASURED IN THE WRONG PLANE',
                         "the Moon measured %.7f days, error %.2g; NASA's sidereal "
                         "month is %.4f" % (got['days'], err, SIDEREAL_MONTH_DAYS)))


def check_digits(findings, counts):
    # Halves 0.02 apart earn two figures, under the limit: "1.0".
    block = {'days': 1.0003, 'halves': [1.0001, 1.0201], 'trips': 80}
    text = op.once_around_text(block)
    counts['made_up'] = text
    if printed_place(text) != report_place(1.0003, 0.02):
        findings.append(('FIGURE NOT EARNED', 'halves 0.02 apart printed %s; the '
                         'Report test earns the 10^%d place'
                         % (text, report_place(1.0003, 0.02))))
    # Pan's measure of Dec 3 earns seven figures; a visitor reads three.
    pan = {'days': 0.5750507, 'halves': [0.5750506846445342, 0.5750507280157918],
           'trips': 80}
    for made_up, want in ((pan, '0.575'),
                          ({'days': 0.99961, 'halves': [0.9996101, 0.9996102],
                            'trips': 80}, '1.00')):
        text = op.once_around_text(made_up)
        shown = op.period_printed({'once_around': made_up})['days'] or {}
        counts.setdefault('limited', []).append(text)
        if text != want or shown.get('text') != want                 or shown.get('figures') != VISITOR_FIGURES:
            findings.append(('MORE FIGURES THAN A VISITOR READS',
                             'a measure of %s days printed %s (the export %s at %s '
                             'figures), not %s' % (made_up['days'], text, shown.get('text'),
                                                   shown.get('figures'), want)))


def check_one_formatter(findings, counts):
    with open(CACHE, encoding='utf-8') as fh:
        cache = json.load(fh)
    groups = {}
    for key in _moons(cache):
        rec = cache[key]['period']
        groups.setdefault((str(rec.get('target')), rec['center']), []).append(key)
    for (target, centre), keys in sorted(groups.items()):
        blocks = [json.dumps(cache[k]['period'].get('once_around'), sort_keys=True)
                  for k in keys]
        if len(set(blocks)) > 1:
            findings.append(('TWO FIGURES FOR ONE BODY', '%s around %s: %s carry '
                             'different measures' % (target, centre, ', '.join(keys))))
        for key in keys:
            rec = cache[key]['period']
            name = key.split('@')[0]
            label = op.centre_label(rec['center'])
            resolved = {'kind': 'fetched', 'days': rec['days'], 'record': rec,
                        'label': label, 'name': name}
            hover = _flat(op.period_hover_lines(resolved))
            panel = op.period_panel_text(resolved)
            shown = op.period_printed(rec)['days']['text']
            counts['views'].append(key)
            if not hover.startswith('Orbital period: %s days.' % shown) \
                    or not panel.startswith('%s days ' % shown):
                findings.append(('VIEWS PRINT APART', '%s: the export prints %s; the hover '
                                 '"%s"; the window "%s"' % (key, shown, hover[:40], panel)))
    # The Moon seen from the Earth-Moon centre of mass prints its period
    # around Earth (Tony, Dec 1, evening), never the typed table.
    moon = op.period_printed(cache['Moon']['period'])['days']['text']
    seen = op.resolve_display_period('Moon', 'Earth-Moon Barycenter',
                                     typed_table={'Moon': 27.321582}, cache=cache,
                                     for_printing=True)
    hover = _flat(op.period_hover_lines(seen))
    counts['views'].append('Moon from the Earth-Moon centre of mass')
    if not hover.startswith('Orbital period: %s days. This is how long the Moon' % moon):
        findings.append(('VIEWS PRINT APART', 'the Moon from the Earth-Moon centre of '
                         'mass prints "%s"; around Earth it prints %s' % (hover[:60], moon)))


def check_orbit_hovers(findings, counts):
    """The hovers of Earth's and the Moon's drawn orbits around their
    centre of mass print the Moon's measured period with sentence P, never
    the typed 27.321582 as "27.32" (Tony, Dec 1, evening)."""
    import contextlib
    import io as _io
    from datetime import datetime
    import plotly.graph_objs as go
    import idealized_orbits
    with open(CACHE, encoding='utf-8') as fh:
        cache = json.load(fh)
    moon = op.period_printed(cache['Moon']['period'])['days']['text']
    fig = go.Figure()
    with contextlib.redirect_stdout(_io.StringIO()):
        for name in ('Earth', 'Moon'):
            idealized_orbits.plot_earth_moon_barycenter_orbit(
                fig, name, datetime(2026, 12, 1), 'white',
                center_id='Earth-Moon Barycenter')
    seen = 0
    for trace in fig.data:
        text = trace.text if isinstance(trace.text, str) else (
            trace.text[0] if trace.text else '')
        if not text or 'Osculating Orbit around Barycenter' not in text:
            continue
        seen += 1
        flat = _flat(text)
        if ('Orbital period: %s days. This is how long the Moon' % moon) not in flat                 or 'Period: 27.32 days' in flat or '27.321582' in flat:
            line = [l for l in text.split('<br>') if 'eriod' in l] or ['no period line']
            findings.append(('ORBIT HOVER NOT THE MEASURE',
                             '%s prints "%s"; the measure is %s days'
                             % (trace.name or 'an orbit', line[0], moon)))
    counts['orbit_hovers'] = seen
    if seen != 2:
        findings.append(('ORBIT HOVER NOT THE MEASURE',
                         '%d centre-of-mass orbit hovers drawn, expected 2' % seen))
    # Pluto's and Charon's orbits around their centre of mass: check 11,
    # check_pluto_views, with the four small moons and the Pluto view.


# 11. PLUTO'S SIX IN BOTH VIEWS (L-558, Pluto's fold, the review of Part 3,
# Dec 7, late, points 1 and 2). The bodies and their Horizons ids, typed
# here from celestial_objects.py's entries; the two views and the centre
# each draws around; and the hover's sentence, typed from Tony's ruling of
# Dec 8, 08:52, never read from idealized_orbits.py.
PLUTO_SIX = (('Pluto', '999'), ('Charon', '901'), ('Styx', '905'),
             ('Nix', '902'), ('Kerberos', '904'), ('Hydra', '903'))
PLUTO_VIEWS = (('Pluto-Charon Barycenter', '@9'), ('Pluto', '@999'))
PLUTO_VIEW_RULED = ("Drawn as seen from Pluto's center. The moons circle the "
                    "center of mass of Pluto and Charon, so this orbit looks "
                    "stretched here; the Pluto-Charon Barycenter view shows "
                    "its true shape.")
PLUTO_WHAT = ('Orbital period: %s days. This is how long %s takes to go once '
              'around the center of mass of Pluto and Charon.')


def _measured_key(name):
    """The one record around the centre of mass that holds a body's
    measure: 'Pluto@9' for Pluto, whose plain record is its orbit around
    the Sun; the plain record for each moon (one record for one body and
    centre, the review's point 1)."""
    return 'Pluto@9' if name == 'Pluto' else name


def check_pluto_views(findings, counts):
    """Pluto and its five moons, in the centre-of-mass view and centred on
    Pluto, as the store stands after a plot has renewed it: one record for
    one body and centre, and the pre-fetch keeps it so; the object's hover
    and the orbit's print each body's measure with its sentence, never
    JPL's fitted period; centred on Pluto, each moon's orbit is drawn from
    its own '@999' record with the ruled sentence, and a moon JPL gave no
    elements for draws none and says so. The expected figures are read
    from the file; the code reads the store through
    osculating_cache_manager.load_cache and orbital_period's own reader,
    which the planted faults replace."""
    import contextlib
    import io as _io
    import re
    from datetime import datetime
    import plotly.graph_objs as go
    import constants_new as cn
    import idealized_orbits
    import osculating_cache_manager as ocm
    from celestial_objects import OBJECT_DEFINITIONS
    from orbital_elements import parent_planets
    from visualization_utils import format_detailed_hover_text
    with open(CACHE, encoding='utf-8') as fh:
        on_disk = json.load(fh)
    with contextlib.redirect_stdout(_io.StringIO()):
        store = ocm.load_cache()
    seen = []
    # One record for one body and centre, and the pre-fetch keeps it so.
    for name, hid in PLUTO_SIX:
        if name != 'Pluto' and '%s@9' % name in store:
            findings.append(('ONE BODY STORED TWICE', "%s is stored twice around the "
                             "centre of mass, '%s' and '%s@9'" % (name, name, name)))
        got = ocm.view_record_centre(hid, '@9')
        want = '@9' if name == 'Pluto' else None
        if got != want:
            findings.append(('ONE BODY STORED TWICE', '%s fetched for the centre-of-mass '
                             'view is keyed to %r, its record is %r'
                             % (name, got, want)))
        if name != 'Pluto' and ocm.view_record_centre(hid, '@999') != '@999':
            findings.append(('PLUTO VIEW NOT ITS OWN RECORD', "%s fetched for the Pluto "
                             "view is not keyed to '%s@999'" % (name, name)))
    with open(os.path.join(HERE, 'palomas_orrery.py'), encoding='utf-8') as fh:
        calls = len(re.findall(r'=\s*view_record_centre\(', fh.read()))
    if calls != 4:
        findings.append(('ONE BODY STORED TWICE', "palomas_orrery.py's pre-fetches "
                         'call view_record_centre %d times, expected 4 (the Pluto '
                         'system and the Earth and Moon, in the still plot and the '
                         'animation)' % calls))
    od = {'x': 1e-4, 'y': 1e-4, 'z': 0.0, 'velocity': 'N/A'}
    for view, centre in PLUTO_VIEWS:
        for name, _hid in PLUTO_SIX:
            if name == view:
                continue    # Pluto is the centre of its own view
            block = (on_disk.get(_measured_key(name)) or {}).get('period') or {}
            if not isinstance(block.get('once_around'), dict):
                findings.append(('PLUTO VIEW NOT THE MEASURE', '%s: the store holds no '
                                 'measure in %s' % (name, _measured_key(name))))
                continue
            sentence = PLUTO_WHAT % (op.period_printed(block)['days']['text'], name)
            with contextlib.redirect_stdout(_io.StringIO()):
                full, _mini, _note = format_detailed_hover_text(
                    dict(od), name, view, OBJECT_DEFINITIONS, {}, parent_planets,
                    cn.CENTER_BODY_RADII, cn.KM_PER_AU, cn.LIGHT_MINUTES_PER_AU,
                    cn.KNOWN_ORBITAL_PERIODS)
            if sentence not in _flat(full):
                line = [l for l in full.split('<br>') if 'eriod' in l] or ['no period line']
                findings.append(('PLUTO VIEW NOT THE MEASURE', '%s, %s view, object hover '
                                 'prints "%s"; wanted "%s"' % (name, view, line[0], sentence)))
            fig = go.Figure()
            with contextlib.redirect_stdout(_io.StringIO()):
                idealized_orbits.plot_pluto_barycenter_orbit(
                    fig, name, datetime(2026, 12, 8), 'white', center_id=view)
            texts = [t.text[0] for t in fig.data
                     if t.text and "Osculating Orbit</b>" in (t.text[0] or '')]
            if not texts:
                findings.append(('PLUTO VIEW ORBIT NOT DRAWN', "%s's orbit in the %s view "
                                 'drew no hover' % (name, view)))
                continue
            flat = _flat(texts[0])
            if sentence not in flat or 'Period: ' in flat:
                line = [l for l in texts[0].split('<br>') if 'eriod' in l] or [
                    'no period line']
                findings.append(('PLUTO VIEW NOT THE MEASURE', '%s, %s view, orbit hover '
                                 'prints "%s"; wanted "%s"' % (name, view, line[0], sentence)))
            if view == 'Pluto':
                key = idealized_orbits.pluto_view_record_key(name, view, store)
                if key != '%s@999' % name or (store.get(key) or {}).get(
                        'metadata', {}).get('center_body') != '@999':
                    findings.append(('PLUTO VIEW NOT ITS OWN RECORD', "%s's orbit centred "
                                     "on Pluto is drawn from %r" % (name, key)))
                if PLUTO_VIEW_RULED not in flat:
                    findings.append(('PLUTO VIEW SENTENCE NOT AS RULED', "%s's orbit "
                                     'hover centred on Pluto lacks the ruled sentence'
                                     % name))
            seen.append('%s in the %s view' % (name, view))
    # A moon JPL gave no elements for around Pluto's centre draws no orbit
    # there and says so (Graceful Fallback): Charon, its record taken away.
    bare = dict(store)
    bare.pop('Charon@999', None)
    fig = go.Figure()
    with contextlib.redirect_stdout(_io.StringIO()):
        with _patched(ocm, 'load_cache', lambda *a, **k: bare):
            idealized_orbits.plot_pluto_barycenter_orbit(
                fig, 'Charon', datetime(2026, 12, 8), 'white', center_id='Pluto')
    drawn = [t for t in fig.data if "Osculating Orbit" in (t.name or '')]
    said = [t for t in fig.data if 'no orbit drawn' in (t.name or '')]
    if drawn or not said:
        findings.append(('PLUTO VIEW SILENT WITHOUT ELEMENTS', 'Charon with no record '
                         "around Pluto's centre: %d orbit(s) drawn, %d line(s) saying so"
                         % (len(drawn), len(said))))
    counts['pluto_views'] = seen


# The Pluto system's box (L-596), typed here from Tony's words of Dec 21,
# 2026, 16:57 ("Approved as worded."), never read from the entry; %s is
# the once-around figure of Pluto's and Charon's records.
SYSTEM = 'Pluto-Charon Barycenter'
SYSTEM_BOX = (
    ('What we see', (
        'Pluto is one of the five dwarf planets the International '
        'Astronomical Union (IAU) recognizes.',
        'The center of mass of Pluto and Charon (barycenter).',
        'The Pluto system is tipped over: Pluto and Charon circle their '
        'center of mass backward compared with their path around the Sun.',
        'Each spins in step with that circling, so the two always keep the '
        'same faces turned toward each other.')),
    ('What we measure', (
        'Pluto and Charon each take %s days to go once around their center '
        'of mass.',)),
    ('What we infer', (
        'Their center of mass lies outside Pluto, because Charon has about '
        "one eighth of Pluto's mass.",)),
)
HOVER_LINE_MOST = 98   # orrery-coding-conventions, Hover Line Width
# The most lines of the whole hover, by what is at the center: Tony's screen
# lost the last line at 34 (his look of Dec 22, 2026), so it holds about 33.
SYSTEM_LINES_MOST = {'Sun': 31, SYSTEM: 28}


def _system_hover(center='Sun'):
    """(the hover the still plot and the animation print for the Pluto
    system with `center` in the middle, its date, sky position and
    speed in it as in a plot; what the console said while its words were
    joined)."""
    import contextlib
    import io as _io
    import constants_new as cn
    from celestial_objects import OBJECT_DEFINITIONS, build_objects_list
    from orbital_elements import parent_planets
    from visualization_utils import format_detailed_hover_text
    from datetime import datetime
    place = (0.0, 0.0, 0.0) if center == SYSTEM else (18.0, -30.0, -2.0)
    said = _io.StringIO()
    with contextlib.redirect_stdout(said):
        objects = build_objects_list(
            [d for d in OBJECT_DEFINITIONS if d['name'] == SYSTEM], {},
            lambda key: 'white')
        full, _mini, _note = format_detailed_hover_text(
            {'x': place[0], 'y': place[1], 'z': place[2],
             'velocity': 'N/A' if center == SYSTEM else 0.0031,
             'position_date': datetime(2026, 12, 22), 'ra': 304.1, 'dec': -23.5},
            SYSTEM, center, objects, {}, parent_planets, cn.CENTER_BODY_RADII,
            cn.KM_PER_AU, cn.LIGHT_MINUTES_PER_AU, cn.KNOWN_ORBITAL_PERIODS)
    return full, said.getvalue()


def _box_of(full):
    """[(heading, [bullet, ...])] read back from a hover's lines."""
    parts = []
    for line in full.split('<br>'):
        if line in [h for h, _s in SYSTEM_BOX]:
            parts.append((line, []))
        elif parts and line.startswith('- '):
            parts[-1][1].append(line[2:])
        elif parts and line.strip():
            if parts[-1][1]:
                parts[-1][1][-1] += ' ' + line.strip()
    return parts


def check_system_box(findings, counts):
    """The Pluto system's box: the opening on its own line, the three
    headings once each, every sentence a bullet and to the letter, the
    figure its records print, no line over the width. And with Pluto's and
    Charon's figures unlike, the sentence that speaks for both is left out
    and named in the console."""
    with open(CACHE, encoding='utf-8') as fh:
        on_disk = json.load(fh)
    figures = [op.printed(b['days'], op.once_around_shown_error(b))['text']
               for b in ((on_disk[k]['period']['once_around'])
                         for k in ('Pluto@9', 'Charon'))]
    if figures[0] != figures[1]:
        findings.append(('SYSTEM BOX FIGURE UNLIKE', 'Pluto prints %s days and '
                         'Charon %s' % tuple(figures)))
    want = [(h, [s % figures[0] if '%s' in s else s for s in sentences])
            for h, sentences in SYSTEM_BOX]
    full, _said = _system_hover()
    lines = full.split('<br>')
    got = _box_of(full)
    if got != want:
        apart = [g for g in got if g not in want] or got
        findings.append(('SYSTEM BOX NOT AS APPROVED', 'the box reads %r' % (apart,)))
    if 'Horizons: 9.' not in lines:
        findings.append(('SYSTEM BOX NOT AS APPROVED', '"Horizons: 9." is not on a '
                         'line of its own'))
    # Every line of the box is a heading, a bullet, a bullet's indented
    # second line or a blank: a line that is none of these was wrapped
    # again by the hover, so the box was laid out too wide for it.
    at = lines.index(want[0][0]) if want[0][0] in lines else len(lines)
    twice = [line for line in lines[at:] if line.strip()
             and not line.startswith(('- ', '  '))
             and line not in [h for h, _s in SYSTEM_BOX]]
    if twice:
        findings.append(('SYSTEM BOX WRAPPED TWICE', '"%s"' % twice[0]))
    longest = max(len(line) for line in lines)
    if longest > HOVER_LINE_MOST:
        findings.append(('SYSTEM BOX LINE TOO LONG', '%d characters' % longest))
    tall = {}
    for center, most in SYSTEM_LINES_MOST.items():
        hover = _system_hover(center)[0]
        tall[center] = len(hover.split('<br>'))
        if 'Position at:' not in hover or 'Right Ascension:' not in hover:
            findings.append(('SYSTEM BOX COUNTED SHORT', 'no date or no sky '
                             'position in the hover centered on %s' % center))
        if tall[center] > most:
            findings.append(('SYSTEM BOX TOO TALL', '%d lines centered on %s, '
                             'at most %d' % (tall[center], center, most)))

    def unlike(store):
        store['Charon']['period']['once_around'].update(days=6.5, halves=[6.5, 6.5])
    with _store_as(unlike):
        left, said = _system_hover()
    if 'days to go once around their' in left or 'What we measure' in left:
        findings.append(('SYSTEM BOX SPEAKS FOR BOTH', 'with Charon at 6.5 days the '
                         'sentence still prints'))
    if '[WORDS] %s: left out of its box' % SYSTEM not in said:
        findings.append(('SYSTEM BOX SILENT', 'the sentence was left out and the '
                         'console did not say so'))
    counts['system_box'] = ('%d headings, %d bullets, %s days, longest line %d; %s' % (
        len(got), sum(len(b) for _h, b in got), figures[0], longest,
        ', '.join('%d lines centered on %s' % (n, c) for c, n in tall.items())))


def check_one_record(findings, counts):
    """One record for one body and centre, across the whole store (the
    review of Part 3, point 1; Tony, Dec 8: "Please fix the moon too."): no
    '<name>@<c>' beside a plain '<name>' already taken around '@<c>'. And
    centred on Earth the pre-fetch renews the Moon's own record (301 around
    '@399'), never a 'Moon@399'."""
    import contextlib
    import io as _io
    import osculating_cache_manager as ocm
    with contextlib.redirect_stdout(_io.StringIO()):
        store = ocm.load_cache()
    pairs = 0
    for key, entry in sorted(store.items()):
        name, _sep, centre = key.partition('@')
        plain = store.get(name)
        if not centre or not isinstance(plain, dict):
            continue
        pairs += 1
        plain_centre = (plain.get('metadata') or {}).get('center_body') or (
            plain.get('period') or {}).get('center')
        if str(plain_centre).lstrip('@') == centre.lstrip('@'):
            findings.append(('ONE BODY STORED TWICE', "%s is stored twice around '@%s', "
                             "'%s' and '%s'" % (name, centre.lstrip('@'), name, key)))
    if ocm.view_record_centre('301', '@399') is not None:
        findings.append(('ONE BODY STORED TWICE', 'the Moon fetched centred on Earth is '
                         "keyed to %r, its record is the plain 'Moon'"
                         % ocm.view_record_centre('301', '@399')))
    counts['one_record'] = pairs


# Positions a trip, typed from the ruling (Tony, Dec 6, 15:57, "A";
# documentation/DESIGN_L558_neptune_fold_20261206.md, section 4, point 1):
# Nereid at 32, every other moon at the common 8.
NEREID_PER_ORBIT = 32
COMMON_PER_ORBIT = 8


def check_sampling(findings, counts):
    asked = {}

    def ask(target, centre, start_jd, stop_jd, intervals):
        asked[str(target)] = intervals
        period = 360.0 if str(target) == '802' else 5.0
        rows = []
        for i in range(intervals + 1):
            t = start_jd + i * (stop_jd - start_jd) / intervals
            a = 2 * math.pi * (t - start_jd) / period
            w = 2 * math.pi / period
            rows.append((t, math.cos(a), math.sin(a), 0.0,
                         -w * math.sin(a), w * math.cos(a), 0.0))
        return rows
    for target, period, want in (('802', 360.0, NEREID_PER_ORBIT),
                                 ('801', 5.0, COMMON_PER_ORBIT),
                                 ('301', 5.0, COMMON_PER_ORBIT)):
        got = oa.measure_body(target, '@899', period, 2461380.5, ask)
        counts.setdefault('sampling', []).append('%s %d' % (target, got['per_orbit']))
        if asked.get(target) != oa.ORBITS * want or got['per_orbit'] != want:
            cls = ('NEREID SAMPLED TOO COARSELY' if target == '802'
                   else 'SAMPLED APART FROM ITS RULE')
            findings.append((cls, '%s asked %s positions over %d trips, %s a trip '
                             'recorded; the ruling is %d a trip'
                             % (target, asked.get(target), oa.ORBITS,
                                got['per_orbit'], want)))
    with open(CACHE, encoding='utf-8') as fh:
        cache = json.load(fh)
    for key in _moons(cache):
        block = cache[key]['period'].get('once_around')
        if not isinstance(block, dict):
            continue
        want = NEREID_PER_ORBIT if str(block.get('target')) == '802' else COMMON_PER_ORBIT
        if block.get('per_orbit') != want:
            findings.append(('SAMPLED APART FROM ITS RULE', '%s stored at %s positions a '
                             'trip; the ruling is %d' % (key, block.get('per_orbit'), want)))


def check_carry_forward(findings, counts):
    block = {'days': 1.0, 'trips': 80}
    prev = {'center': '@599', 'target': '501', 'once_around': block}
    kept = oa.carry_forward(prev, {'center': '@599', 'target': '501'})
    dropped = oa.carry_forward(prev, {'center': '@0', 'target': '501'})
    counts['carry'] = 2
    if kept.get('once_around') is not block:
        findings.append(('MEASURE LOST ON A REFETCH', 'the same centre and target lost it'))
    if 'once_around' in dropped:
        findings.append(('MEASURE KEPT FOR ANOTHER CENTRE', 'kept around @0'))


def run_checks():
    findings = []
    counts = {'survey': [], 'store': [], 'export': [], 'digits': [], 'views': []}
    check_survey(findings, counts)
    check_known_orbit(findings, counts)
    check_store(findings, counts)
    check_carry_forward(findings, counts)
    check_plane(findings, counts)
    check_digits(findings, counts)
    check_one_formatter(findings, counts)
    check_orbit_hovers(findings, counts)
    check_pluto_views(findings, counts)
    check_one_record(findings, counts)
    check_system_box(findings, counts)
    check_sampling(findings, counts)
    return findings, counts


@contextmanager
def _patched(module, attr, value):
    old = getattr(module, attr)
    setattr(module, attr, value)
    try:
        yield
    finally:
        setattr(module, attr, old)


@contextmanager
def _fitted_in_place():
    real = oa.measure
    with open(ANSWERS, encoding='utf-8') as fh:
        fitted = dict((b['rows'][0][0], b['fitted_days'])
                      for b in json.load(fh)['bodies'].values())

    def measure(rows, pole=None):
        got = real(rows, pole)
        got['days'] = fitted.get(rows[0][0], got['days'])
        return got
    with _patched(oa, 'measure', measure):
        yield


@contextmanager
def _hover_fitted():
    with _patched(op, 'once_around', lambda rec: None):
        yield


@contextmanager
def _drawn_by_once_around():
    real = op.resolve_display_period

    def resolve(*a, **k):
        got = real(*a, **k)
        rec = got.get('record')
        if isinstance(rec, dict) and isinstance(rec.get('once_around'), dict):
            rec = dict(rec, days=rec['once_around']['days'])
            got = dict(got, record=rec, days=rec['days'])
        return got
    with _patched(op, 'resolve_display_period', resolve):
        yield


@contextmanager
def _refetch_drops():
    with _patched(oa, 'carry_forward', lambda previous, new: new):
        yield


@contextmanager
def _export_apart():
    with _patched(op, 'once_around_sentence',
                  lambda *a, **k: 'Measured from JPL.'):
        yield


@contextmanager
def _mean_plane():
    real = oa.angles
    with _patched(oa, 'angles', lambda rows, pole=None: real(rows, None)):
        yield


@contextmanager
def _halves_left_out():
    with _patched(op, 'once_around_error',
                  lambda o: abs(float(o['days']) - float(o['halves'][0]))):
        yield


@contextmanager
def _limit_taken_away():
    with _patched(op, 'once_around_shown_error', op.once_around_error):
        yield


@contextmanager
def _paper_ignored():
    with _patched(op, 'mean_motion_error', lambda oa_block: None):
        yield


@contextmanager
def _view_apart():
    with _patched(op, 'once_around_text',
                  lambda o: op.format_by_error(o['days'], o.get('error_days', 0) * 0.01)):
        yield


@contextmanager
def _view_map_dropped():
    with _patched(op, 'PRINT_PERIOD_FROM', {}):
        yield


@contextmanager
def _orbit_hover_typed():
    import idealized_orbits

    class Typed(object):
        def __getattr__(self, attr):
            return getattr(op, attr)

        def period_hover_lines(self, resolved):
            return 'Period: 27.32 days'

        def period_text(self, resolved):
            return '27.32'
    with _patched(idealized_orbits, '_op', Typed()):
        yield


@contextmanager
def _nereid_common():
    with _patched(oa, 'PER_ORBIT_BY_TARGET', {}):
        yield


@contextmanager
def _store_as(change):
    """The store the code reads, changed by change(store); the file and
    the figures the checks expect are untouched."""
    import osculating_cache_manager as ocm
    with open(CACHE, encoding='utf-8') as fh:
        store = json.load(fh)
    change(store)
    with _patched(ocm, 'load_cache', lambda *a, **k: store), \
            _patched(op, '_load_cache_quietly', lambda: store):
        yield


def _measure_stripped(name):
    """The view's record of one of Pluto's six given a fetched period and
    no measure: the state Tony's plot of Dec 7 left Styx@9 in."""
    def change(store):
        store[_measured_key(name)]['period'].pop('once_around', None)

    @contextmanager
    def ctx():
        with _store_as(change):
            yield
    return ctx


@contextmanager
def _stored_twice():
    def change(store):
        twin = json.loads(json.dumps(store['Styx']))
        twin['period'].pop('once_around', None)
        store['Styx@9'] = twin
    with _store_as(change):
        yield


@contextmanager
def _moon_stored_twice():
    def change(store):
        store['Moon@399'] = json.loads(json.dumps(store['Moon']))
    with _store_as(change):
        yield


@contextmanager
def _keyed_to_the_view():
    import osculating_cache_manager as ocm
    with _patched(ocm, 'view_record_centre', lambda hid, centre: centre):
        yield


@contextmanager
def _sentence_changed():
    import idealized_orbits
    with _patched(idealized_orbits, 'PLUTO_VIEW_SENTENCE', 'Drawn around Pluto.'):
        yield


@contextmanager
def _heading_reworded():
    import planet_visualization_utilities as pvu
    with _patched(pvu, 'SURFACE_BOX_HEADINGS',
                  ('What we see', 'What is measured', 'What we infer')):
        yield


@contextmanager
def _parts_not_joined():
    import celestial_objects
    with _patched(celestial_objects, 'body_box', lambda words, defn: words):
        yield


@contextmanager
def _box_wrapped_again():
    import celestial_objects
    real = celestial_objects.build_objects_list

    def no_width(*a, **k):
        objects = real(*a, **k)
        for obj in objects:
            obj.pop('mission_info_width', None)
        return objects
    with _patched(celestial_objects, 'build_objects_list', no_width):
        yield


def _box_width(width):
    @contextmanager
    def laid_out():
        import celestial_objects
        with _patched(celestial_objects, 'BODY_BOX_WIDTH', width):
            yield
    return laid_out


@contextmanager
def _blank_lines_back():
    import planet_visualization_utilities as pvu
    real = pvu.surface_box

    def spaced(*a, **k):
        k['between'] = '\n\n'
        return real(*a, **k)
    with _patched(pvu, 'surface_box', spaced):
        yield


@contextmanager
def _line_too_long():
    with _patched(op, 'period_hover_lines', lambda resolved: 'x' * 120):
        yield


@contextmanager
def _unlike_let_through():
    def first_only(text, cache=None):
        return op.ONCE_AROUND_MARKER.sub('6.387222', text)
    with _patched(op, 'fill_once_around', first_only):
        yield


PLANTS = [
    ('the fitted period in place of the measured', _fitted_in_place,
     "OUTSIDE THE SURVEY'S LIMIT"),
    ('the hover printing the fitted period', _hover_fitted, 'FITTED PERIOD PRINTED'),
    ('the once-around figure used to draw', _drawn_by_once_around, 'ONCE AROUND USED TO DRAW'),
    ('the measure dropped on a refetch', _refetch_drops, 'MEASURE LOST ON A REFETCH'),
    ("the export's sentence worded apart", _export_apart, "EXPORT NOT THE HOVER'S"),
    ('a turning orbit measured in its mean plane', _mean_plane,
     'MEASURED IN THE WRONG PLANE'),
    ('the halves left out of the error', _halves_left_out, 'FIGURE NOT EARNED'),
    ('the three-figure limit taken away', _limit_taken_away,
     'MORE FIGURES THAN A VISITOR READS'),
    ("the paper's figure ignored for Pluto's moons", _paper_ignored,
     'FIGURE NOT EARNED'),
    ('a view formatting the period on its own', _view_apart, 'VIEWS PRINT APART'),
    ("the centre-of-mass view left on the typed table", _view_map_dropped,
     'VIEWS PRINT APART'),
    ("the centre-of-mass orbits' hovers on the typed figure", _orbit_hover_typed,
     'ORBIT HOVER NOT THE MEASURE'),
    ('Nereid asked at the common 8 a trip', _nereid_common,
     'NEREID SAMPLED TOO COARSELY'),
    ("Pluto's record with a fetched period, no measure", _measure_stripped('Pluto'),
     'PLUTO VIEW NOT THE MEASURE', 'Pluto'),
    ("Charon's record with a fetched period, no measure", _measure_stripped('Charon'),
     'PLUTO VIEW NOT THE MEASURE', 'Charon'),
    ("Styx's record with a fetched period, no measure", _measure_stripped('Styx'),
     'PLUTO VIEW NOT THE MEASURE', 'Styx'),
    ("Nix's record with a fetched period, no measure", _measure_stripped('Nix'),
     'PLUTO VIEW NOT THE MEASURE', 'Nix'),
    ("Kerberos's record with a fetched period, no measure", _measure_stripped('Kerberos'),
     'PLUTO VIEW NOT THE MEASURE', 'Kerberos'),
    ("Hydra's record with a fetched period, no measure", _measure_stripped('Hydra'),
     'PLUTO VIEW NOT THE MEASURE', 'Hydra'),
    ('Styx stored twice around the centre of mass', _stored_twice,
     'ONE BODY STORED TWICE', 'Styx'),
    ('the Moon stored twice around Earth', _moon_stored_twice,
     'ONE BODY STORED TWICE', 'Moon@399'),
    ("the centre-of-mass view's fetch keyed to its own", _keyed_to_the_view,
     'ONE BODY STORED TWICE'),
    ('the Pluto view printing its own record', _view_map_dropped,
     'PLUTO VIEW NOT THE MEASURE'),
    ('the ruled sentence changed', _sentence_changed,
     'PLUTO VIEW SENTENCE NOT AS RULED'),
    ("a heading of the Pluto system's box reworded", _heading_reworded,
     'SYSTEM BOX NOT AS APPROVED'),
    ("the Pluto system's words not laid out", _parts_not_joined,
     'SYSTEM BOX NOT AS APPROVED'),
    ("the Pluto system's box wrapped again at 80", _box_wrapped_again,
     'SYSTEM BOX WRAPPED TWICE'),
    ("the Pluto system's box too wide", _box_width(120),
     'SYSTEM BOX LINE TOO LONG'),
    ("the Pluto system's box at the old width", _box_width(78),
     'SYSTEM BOX TOO TALL'),
    ("the Pluto system's blank lines back", _blank_lines_back,
     'SYSTEM BOX TOO TALL'),
    ("a line of the Pluto system's hover too long", _line_too_long,
     'SYSTEM BOX LINE TOO LONG'),
    ("one figure printed for two bodies unlike", _unlike_let_through,
     'SYSTEM BOX SPEAKS FOR BOTH'),
]


def main():
    problems = []
    for plant in PLANTS:
        label, ctx, want = plant[:3]
        mention = plant[3] if len(plant) > 3 else ''
        try:
            with ctx():
                findings, _c = run_checks()
        except Exception as exc:
            print('planted: %-44s COULD NOT BE PLACED (%s: %s)'
                  % (label, type(exc).__name__, exc))
            problems.append('planted fault could not be placed: %s' % label)
            continue
        hits = [d for c, d in findings if c == want and mention in d]
        if hits:
            print('planted: %-44s caught as %s (%s)' % (label, want, hits[0]))
        else:
            print('planted: %-44s NOT CAUGHT; findings: %s'
                  % (label, sorted(set(c for c, _d in findings)) or 'none'))
            problems.append('planted fault not caught: %s' % label)
    findings, counts = run_checks()
    for cls, detail in findings:
        print('FAIL: %s -- %s' % (cls, detail))
        problems.append('%s -- %s' % (cls, detail))
    print('compared: the measure on JPL\'s recorded positions with the survey for %s; '
          'a circle of a known period; a tilted, turning orbit, %s; the Moon in the '
          'ecliptic, %s, NASA\'s sidereal month; the hover and sentence P for %s; the '
          'digits by the Report test for %s, halves 0.02 apart printed %s, and the '
          'three-figure limit printed %s; one '
          'figure in every view for %s; the export for %s; the period that draws, and a '
          'refetch'
          % (', '.join(counts['survey']), counts.get('plane'), counts.get('month'),
             ', '.join(counts['store']), ', '.join(counts['digits']),
             counts.get('made_up'), ' and '.join(counts.get('limited', [])),
             ', '.join(counts['views']),
             ', '.join(counts['export'])))
    print('compared: positions a trip asked, by Horizons id, %s'
          % ', '.join(counts.get('sampling', [])))
    print('compared: the object hover and the orbit hover, as the store stands, for %s'
          % ', '.join(counts.get('pluto_views', [])))
    print('compared: one record for one body and centre, %d centred record(s) beside a '
          'plain one, and the Moon centred on Earth' % counts.get('one_record', 0))
    print("compared: the Pluto system's box, word for word: %s"
          % counts.get('system_box'))
    if problems:
        print('ONCE AROUND TEST: FAIL -- %d problem(s)' % len(problems))
        return 1
    print('ONCE AROUND TEST: PASS -- %d of %d planted faults caught by name; %d moons '
          'within the survey\'s limits; %d moon records printed with sentence P; %d '
          'exported the same'
          % (len(PLANTS), len(PLANTS), len(counts['survey']), len(counts['store']),
             len(counts['export'])))
    return 0


if __name__ == '__main__':
    sys.exit(main())
