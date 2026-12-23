"""
test_info_crosses.py - The check that each info cross can be seen and used.

Draws every shell of every body alone, each body at the plot's center,
through the live dispatch (planet_visualization.
create_celestial_body_visualization), and reads where each info cross
landed. Never opens a window and never contacts JPL.

WHAT IT CHECKS

    1. IN VIEW. Every cross stands inside the opening view, the farthest
       shell drawn plus 20 percent (auto_cube_half_width). One case cannot
       be brought in and is named here: Jupiter's core ticked alone, whose
       magnetic center is drawn past the view the core sets. If that case
       ever comes into view, the check says the exception is stale.
    2. THE MOON (L-590). Its crust's and its exosphere's crosses stand off
       its rotation axis line, which is almost upright, and off each other.
       So do the surface crosses of VENUS AND JUPITER, whose axes lean least
       of the planets', each shell alone; and each stands clear of every
       other cross drawn with it.
    3. THE MAGNETIC CROSS (L-591). It stands no farther from the planet's
       center than 1.16 times the farthest shell, typed here from the
       picture Tony ruled on (Dec 21, 2026, 22:03: "Yes, A."), and
       Mercury's, which lies on its rotation axis, stands clear of that
       axis's own cross.
    4. THE SUN (L-588). The photosphere's and the chromosphere's crosses,
       both ticked, stand clear of each other and of the rotation axis's.

THE PLANTED FAULTS, each caught by its own name

    the Moon's crust cross back on the pole      CROSS ON THE AXIS LINE
    the exosphere's cross on the crust's         CROSSES ON ONE ANOTHER
    Venus's crust cross back on the pole         CROSS ON THE AXIS LINE
    Jupiter's 1 bar level's back on the pole     CROSS ON THE AXIS LINE
    the magnetic line's limit taken away         CROSS OUT OF VIEW
    the limit set at the rotation axis's own     CROSSES ON ONE ANOTHER
    the chromosphere's cross back on the pole    CROSSES ON ONE ANOTHER

The last line starts "INFO CROSSES:", which the maintenance run quotes.

Run (VS Code Run button, or):
    python test_info_crosses.py

Role: devtool
Domain: dev_tools

Module created: December 21, 2026 with Anthropic's Claude Opus 5.6 (L-590
and L-591, slice 4's orrery session).
Module updated: December 22, 2026 with Anthropic's Claude Opus 5.6 (L-590,
Tony's look of Dec 22: Venus's and Jupiter's surface crosses, with two
planted faults).
Module updated: December 23, 2026 with Anthropic's Claude Opus 5.6 (L-588:
the Sun's photosphere and chromosphere, with a planted fault).
"""
import contextlib
import io
import math
import sys

import plotly.graph_objs as go

import planet_visualization as pv
from constants_new import CENTER_BODY_RADII, KM_PER_AU
from shell_configs import CUSTOM_SHELLS, SHELL_CONFIGS

BODIES = ('Mercury', 'Venus', 'Earth', 'Moon', 'Mars', 'Jupiter', 'Saturn',
          'Uranus', 'Neptune', 'Pluto', 'Eris', 'Planet 9')
# The Sun is judged as one pair, 'Sun-pair' in run_checks, not shell by
# shell: its shells run out to the Oort cloud.
NOT_SHELLS = ('rotation_axis', 'dipole_cone')   # drawn with the body itself
# The one cross no line length brings into view, by body, shell and cross.
CANNOT = ('Jupiter', 'core', 'Jupiter: Dipole Cone')
TIP_MOST = 1.16
# How far apart two crosses must stand, as a part of the view's half-width.
# The Moon's by the skill's worked cases (Marker Separation for Near-Equal
# Radii), 0.08 and more. Mercury's gold and magnetic crosses lie on one
# line, and the room between them is what 1.1 and 1.16 leave: 0.05. Only
# Mercury's ball is judged: in a view as wide as a magnetosphere every
# cross near the planet falls together, and always did.
MOON_APART_LEAST = 0.08
# Held to the Moon's distance too: (body, shell, its cross).
STEPPED = (('Venus', 'crust', 'Venus: Crust'),
           ('Jupiter', 'one_bar_level', 'Jupiter: 1 Bar Level'))
MERCURY_APART_LEAST = 0.04
MERCURY_BALL = ('inner_core', 'outer_core', 'mantle', 'crust')


def crosses(body, shells):
    """(reach in body radii, {name: (x, y, z) in body radii}) for the body
    at the center with `shells` ticked, through the live dispatch."""
    radius = CENTER_BODY_RADII[body] / KM_PER_AU
    fig = go.Figure()
    with contextlib.redirect_stdout(io.StringIO()):
        pv.create_celestial_body_visualization(
            fig, body, dict((s, 1) for s in shells), center_position=(0, 0, 0),
            sun_position=(1.0, 0.2, 0.0), center_object=body)
    reach = getattr(fig, '_body_shell_reach_au', {}).get(body, 0.0) / radius
    found = {}
    for t in fig.data:
        if (t.type == 'scatter3d' and t.marker.symbol == 'cross'
                and t.x is not None and len(t.x) == 1):
            found[t.legendgroup or t.name] = tuple(
                float(v[0]) / radius for v in (t.x, t.y, t.z))
    return reach, found


def shells_of(body):
    return list(SHELL_CONFIGS.get(body, {})) + [
        k for k in CUSTOM_SHELLS.get(body, {}) if k not in NOT_SHELLS]


def off_line(point, line_end):
    """The distance of a point from the line through the center."""
    n = math.sqrt(sum(v * v for v in line_end))
    along = sum(p * v / n for p, v in zip(point, line_end))
    return math.sqrt(max(0.0, sum(p * p for p in point) - along ** 2))


def run_checks(bodies=BODIES):
    findings, seen, stepped = [], [], []
    for body in [b for b in bodies if b != 'Sun-pair']:
        for shell in shells_of(body):
            reach, found = crosses(body, [shell])
            if not found or reach <= 0:
                findings.append(('NOTHING READ', '%s, %s alone: no cross or no '
                                 'reach' % (body, shell)))
                continue
            view = pv.auto_cube_half_width(reach, 0.0)
            seen.append((body, shell, len(found)))
            for name, at in found.items():
                far = max(abs(v) for v in at)
                if (body, shell, name) == CANNOT:
                    if far <= view:
                        findings.append(('EXCEPTION STALE', '%s with %s alone is '
                                         'in view now' % (name, shell)))
                elif far > view:
                    findings.append(('CROSS OUT OF VIEW', '%s with %s alone: %.3f '
                                     'of a radius out, the view ends at %.3f'
                                     % (name, shell, far, view)))
            tip = found.get('%s: Dipole Cone' % body)
            axis = found.get('%s: Rotation Axis' % body)
            for name in [n for b, s, n in STEPPED if (b, s) == (body, shell)]:
                at, least = found[name], MOON_APART_LEAST * view
                stepped.append('%s %.3f' % (name, off_line(at, axis)))
                if off_line(at, axis) < least:
                    findings.append(('CROSS ON THE AXIS LINE', '%s, %.3f of a '
                                     'radius off it' % (name, off_line(at, axis))))
                for other, there in found.items():
                    if other != name and math.dist(at, there) < least:
                        findings.append(('CROSSES ON ONE ANOTHER',
                                         '%s and %s' % (name, other)))
            if tip and (body, shell) != CANNOT[:2]:
                out = math.dist(tip, (0, 0, 0))
                if out > TIP_MOST * reach + 1e-6:
                    findings.append(('MAGNETIC TIP TOO FAR', '%s, %s alone: %.3f '
                                     'against %.3f' % (body, shell, out,
                                                       TIP_MOST * reach)))
                if (body == 'Mercury' and shell in MERCURY_BALL
                        and math.dist(tip, axis) < MERCURY_APART_LEAST * view):
                    findings.append(('CROSSES ON ONE ANOTHER', "Mercury, %s alone: "
                                     "the magnetic cross and the axis's" % shell))
    if 'Moon' in bodies:
        _reach, found = crosses('Moon', ['crust', 'exosphere'])
        axis = found['Moon: Rotation Axis']
        crust, exo = found['Moon: Crust'], found['Moon: Exosphere']
        view = pv.auto_cube_half_width(_reach, 0.0)
        for name, at in (('crust', crust), ('exosphere', exo)):
            if off_line(at, axis) < MOON_APART_LEAST * view:
                findings.append(('CROSS ON THE AXIS LINE', "the Moon's %s" % name))
        if math.dist(crust, exo) < MOON_APART_LEAST * view:
            findings.append(('CROSSES ON ONE ANOTHER', "the Moon's crust's and "
                             "exosphere's"))
    if 'Sun-pair' in bodies:
        reach, found = crosses('Sun', ['photosphere', 'chromosphere'])
        least = MOON_APART_LEAST * pv.auto_cube_half_width(reach, 0.0)
        at = found['Sun: Chromosphere']
        for other in ('Sun: Photosphere', 'Sun: Rotation Axis'):
            apart = math.dist(at, found[other])
            stepped.append('Sun: Chromosphere to %s %.3f' % (other, apart))
            if apart < least:
                findings.append(('CROSSES ON ONE ANOTHER', 'Sun: Chromosphere '
                                 'and %s, %.3f of a radius apart'
                                 % (other, apart)))
    return findings, seen, stepped


@contextlib.contextmanager
def _step(body, shell, degrees):
    config = SHELL_CONFIGS[body][shell]
    old = config['info_polar_deg']
    config['info_polar_deg'] = degrees
    try:
        yield
    finally:
        config['info_polar_deg'] = old


@contextlib.contextmanager
def _tip_limit(change):
    import planet_visualization_utilities as pvu
    real = pvu.build_dipole_cone_traces

    def built(*a, **k):
        k['max_tip_au'] = change(k.get('max_tip_au'))
        return real(*a, **k)
    pvu.build_dipole_cone_traces = built
    try:
        yield
    finally:
        pvu.build_dipole_cone_traces = real


PLANTS = (
    ("the Moon's crust cross back on the pole", _step('Moon', 'crust', 0.0),
     ('Moon',), 'CROSS ON THE AXIS LINE', 'crust'),
    ("the exosphere's cross on the crust's", _step('Moon', 'exosphere', 10.0),
     ('Moon',), 'CROSSES ON ONE ANOTHER', "the Moon's"),
    ("Venus's crust cross back on the pole", _step('Venus', 'crust', 0.0),
     ('Venus',), 'CROSS ON THE AXIS LINE', 'Venus: Crust'),
    ("Jupiter's 1 bar level's back on the pole",
     _step('Jupiter', 'one_bar_level', 0.0),
     ('Jupiter',), 'CROSS ON THE AXIS LINE', 'Jupiter: 1 Bar Level'),
    ("the magnetic line's limit taken away", _tip_limit(lambda tip: None),
     ('Mercury',), 'CROSS OUT OF VIEW', 'crust alone'),
    ("the limit set at the rotation axis's own",
     _tip_limit(lambda tip: tip and tip * 1.1 / TIP_MOST),
     ('Mercury',), 'CROSSES ON ONE ANOTHER', 'Mercury'),
    ("the chromosphere's cross back on the pole",
     _step('Sun', 'chromosphere', 0.0),
     ('Sun-pair',), 'CROSSES ON ONE ANOTHER', 'Sun: Photosphere'),
)


def main():
    problems = []
    for label, ctx, bodies, want, mention in PLANTS:
        with ctx:
            findings, _seen, _off = run_checks(bodies)
        hits = [d for c, d in findings if c == want and mention in d]
        if hits:
            print('planted: %-42s caught as %s (%s)' % (label, want, hits[0]))
        else:
            print('planted: %-42s NOT CAUGHT; findings: %s' % (label, findings))
            problems.append('planted fault not caught: %s' % label)
    findings, seen, stepped = run_checks(BODIES + ('Sun-pair',))
    for cls, detail in findings:
        print('FAIL: %s -- %s' % (cls, detail))
        problems.append(detail)
    print('compared, each shell ticked alone: %s' % '; '.join(
        '%s %s' % (b, ', '.join(s for bb, s, _n in seen if bb == b))
        for b in BODIES))
    print('off the axis line, or apart, in radii: %s' % ', '.join(stepped))
    print('out of view by its place, and known: %s with %s alone'
          % (CANNOT[2], CANNOT[1]))
    if problems:
        print('INFO CROSSES: FAIL -- %d problem(s)' % len(problems))
        return 1
    print('INFO CROSSES: PASS -- %d crosses in %d views read, all in view but one '
          'named; %d of %d planted faults caught'
          % (sum(n for _b, _s, n in seen), len(seen), len(PLANTS), len(PLANTS)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
