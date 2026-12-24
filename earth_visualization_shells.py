"""
earth_visualization_shells.py - Earth interior and orbital shell traces.

Sphere shells for Earth's interior layers (inner core through crust),
atmosphere, and upper atmosphere. Custom geometry for the magnetosphere,
LEO altitude shell, and geostationary belt. Each function returns Plotly
Scatter3d traces positioned relative to a center_position in AU.

Consumed by: planet_visualization.py (routing dispatcher)

Role: rendering/shells
Domain: earth_science

Module updated: May 2026 with Anthropic's Claude Opus 4.7
Module updated: September 2026 with Anthropic's Claude Fable 5.1 --
    L-291: magnetosphere, bow shock, LEO, geostationary and Hill sphere
    values read constants_new.py; no drawn literal remains.
    April 17, 2026: provenance audit source citations added, Gemini fact-check applied.
    Stratopause/tropopause temperature label corrected. LEO satellite/debris
    counts updated to 2026 values. Hill sphere typo fixed.
    Provenance audit identified by Anthropic's Claude Opus 4.7
May 27, 2026: Stage 3 info-marker standard sweep (Opus 4.7). Re-applied
    after recovery from a single-file regression incident -- this file's
    /mnt/project snapshot at session start was a stale pre-Phase-D2
    version (lost magnetosphere sun_position parameter, lost
    rotate_to_sunward() calls, lost partial create_info_marker factory
    adoption). Recovered by starting from the May 21 GitHub baseline that
    Tony uploaded after visual verification caught the magnetosphere
    rotation regression. 8 interior/atmosphere/hill_sphere inline marker
    dicts converted to red-border standard. The 5 already-factory sites
    (magnetosphere, bow shock, 2 radiation belts, LEO, GEO) unchanged
    -- factory style already matches the new standard.
May 27, 2026 (Thread 1 cleanup, Opus 4.7): per-shell sun_traces calls
    in upper_atmosphere and hill_sphere removed -- duplicates of the
    unified dispatch's post-loop Sun Direction indicator (v9 Residual
    Cleanup item 1). Dead create_sun_direction_indicator import removed.
May 28, 2026: Phase 1 re-pipe (Opus 4.7). 1 live inline info marker
    converted to factory call (Hill Sphere). Van Allen loop retrofit
    to per-belt borders (white on inner reddish belt, red on outer
    blue belt) per the two-standards convention locked this session
    (red border default; white border for reddish fills). The 5 sites
    already factory-routed in this file (magnetosphere, bow shock,
    Van Allen loop, LEO, GEO) were untouched -- they already use the
    factory default (red border) and Tony's earlier Mode 5 testing
    marked them acceptable.
August 26, 2026 (L-254, Opus 5): the eight dead create_earth_*_shell
    functions are marked as dead in their own docstrings, and the
    dispatch note above the section says which three are live. No
    function removed and no behaviour changed -- the sweep is L-254.
August 26, 2026 (L-249, Opus 5): the four interior info strings stop
    typing their boundary figures and interpolate constants_new.py
    instead, and the four dead create_earth_*_shell builders take their
    radius_fraction from the same constants. Tony's ruling that day:
    constants_new.py is the only store for a numeric value, in prose as
    much as in code, and a literal in dead code is still a store.
September 12, 2026 (L-305, Opus 5): the two magnetosphere standoffs are
    superseded in constants_new.py -- Shue et al. (1998) for the
    magnetopause, Jelinek et al. (2012) for the bow shock -- so the six
    quotes of them here round to the reporting figure their rows state,
    the retired Lugaz-midpoint sentence is deleted, and the bow shock's
    source attribution moves from Lugaz to Jelinek. Deletion and
    correction only; the rewrite is item 7.
September 22, 2026 (L-322 Stage C2, Opus 5): the four quotes of the two
    standoffs print at the count their rows declare, read from the store
    by _declared(), where they printed four figures by a fixed format
    (provenance-discipline 2.17, Rule 7) -- the rows are arithmetic again
    and declare three. The outer belt's typed "L = 4 to 5" band prints
    from the two band rows now in the store. Three comments that typed a
    dipole tilt in degrees now name the store row instead.
September 25, 2026 (L-322 Stage D, patch D8, Opus 5.5): Earth's
    magnetosphere is drawn from constants_new.py. The magnetopause is
    Shue's own surface, stopped at the store's cut angle, where it was an
    ellipsoid with widths chosen by eye; the tail starts where that
    surface stops, widens in a straight line to where Slavin et al. (1985)
    found it stops widening, keeps the width they measured, and ends
    where ISEE-3 stopped observing it. Five numbers chosen by eye are
    gone: the 12 and 10 widths and the tail's 100, 15 and 25. Each
    radiation belt is drawn across its inner and outer edge rows, with a
    brighter ring at the peak, where it was a 0.5 Earth-radius spread
    chosen by eye (belt_thickness). The hover and the checkbox tooltip
    say what is measured and what is our rule. Earth no longer calls the
    shared create_magnetosphere_shape; the other planets still do.
September 25, 2026 (L-322 Stage D, patch D9, Opus 5.5): the belts' rings
    are evenly spaced, on a step that lands on both edge rows and on the
    peak row, so the brighter ring sits at the peak's true place and no
    gap is uneven (Tony's Mode 5 note on D8: the uneven gaps read as a
    physical feature). The peak ring is fully opaque and drawn with larger
    points. The hover says the belt is one continuous region and the
    rings only mark its extent.
September 27, 2026 (L-322 Stage D, patch D15, Opus 5.5): the six hover
    lines that print an exact row -- the solar wind pressure three times,
    the outer belt's drawn peak twice and the LEO altitudes once -- print
    it through constants_rows.exact_text(), at the print count its row
    states, where they used a width chosen on the line (":g", ",.0f").
    The text shown does not change.
Module updated: September 27, 2026 with Anthropic's Claude Opus 5.5
October 5, 2026 (L-413's orrery patch, Opus 5.5): earth_geocorona_info,
    the words for Earth's new exosphere shell (L-292), printing the
    geocorona row at its count in Earth radii, km and AU; the upper
    atmosphere's tooltip shows its hover's words, where it typed a
    different top for the layer; the inner belt says it is drawn near
    the measured proton flux peak (L-349). Words approved by Tony.
Module updated: October 5, 2026 with Anthropic's Claude Opus 5.5
October 17, 2026 (L-330, L-314, Earth round 1, Opus 5.5): the radiation
    belts are drawn curved along dipole field lines, as dots scattered at
    random and thickest at each belt's measured peak, from
    van_allen_belt_sampler.py's stored drawing, where they were evenly
    spaced flat rings; _even_belt_rings() is gone with the rings, and
    _au_above_surface() gives the hover its AU. The magnetopause and bow
    shock hovers say the shapes are drawn along the Sun-Earth line while
    the real noses are turned a few degrees. The LEO shell starts at ESA's
    180 km, from its row, and its hover cites ESA and the IADC revision
    actually read. All words approved by Tony.
Module updated: October 17, 2026 with Anthropic's Claude Opus 5.5
October 17, 2026, evening (L-410, Earth's fade, Opus 5.5): the exosphere
    is drawn by create_earth_exosphere_shell() as dots that thin out from
    3 to 100 Earth radii, earth_exosphere_sampler.py's stored drawing,
    where it was a sphere shell at the detection floor; earth_geocorona_info
    says what is measured and what is drawn by choice. The LEO dots are
    full opacity and size 2.5, to show against the inner belt (Tony's
    option A), and its tooltip reads both edges from their rows.
Module updated: October 17, 2026 with Anthropic's Claude Opus 5.5
October 18, 2026 (L-455, Earth's typed numbers, Opus 5.5): the LEO
    tooltip and hover print the orbit periods, the residents' heights and
    the satellite counts from their rows, and drop the six minutes across
    the sky and the "5x"; the dots spread evenly between the two edges
    instead of clustering at a typed Starlink height.
Module updated: October 18, 2026 with Anthropic's Claude Opus 5.5
Module updated: October 27, 2026 with Anthropic's Claude Opus 5.5 (L-492:
    the stale "set manual scale" and "MB per frame" sentences removed
    from the hover and info text; the opening view frames every shell).
Module updated: December 23, 2026 with Anthropic's Claude Opus 5.6 (L-588: the
    crust's words in three parts, one text read by the tooltip and the
    hover, with its list of sources beside it; then the website's short
    box, as sentence numbers, short= beside earth_crust_info).
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-600: the crust's
    mean radius is JPL's, with its comma and its source; US spelling.)
"""
import numpy as np
import math
import plotly.graph_objs as go
# L-322 Stage D, patch D8: create_magnetosphere_shape is no longer
# imported; Earth draws Shue's surface itself (_earth_magnetosphere_points).
from planet_visualization_utilities import (EARTH_RADIUS_AU, create_sphere_points, create_bow_shock_shape)
from planet_visualization_utilities import surface_box, give_or_take
from constants_new import (
    KM_PER_AU,  # L-178: direct km<->AU conversion, no shadow constant
    # L-249: Earth's interior boundaries have exactly one home. The _KM
    # values below are quoted in the info strings; the _RADII draw the
    # dead builders further down. Neither is ever retyped as a literal.
    EARTH_MEAN_RADIUS_KM,
    EARTH_INNER_CORE_KM, EARTH_INNER_CORE_RADII,
    EARTH_OUTER_CORE_KM, EARTH_OUTER_CORE_RADII,
    EARTH_D660_DEPTH_KM, EARTH_LOWER_MANTLE_RADII,
    EARTH_UPPER_MANTLE_KM, EARTH_UPPER_MANTLE_RADII,
    # L-291: the orbital and magnetospheric shells read the store too.
    # Every number a hover quotes below is formatted from these names.
    EARTH_EQUATORIAL_RADIUS_KM,
    EARTH_MAGNETOPAUSE_STANDOFF_RADII, EARTH_BOW_SHOCK_STANDOFF_RADII,
    EARTH_VAN_ALLEN_INNER_RADII, EARTH_VAN_ALLEN_OUTER_RADII,
    # L-305 item 7: the belt edges and the observed magnetotail extent.
    # The spans used to be typed into the strings below.
    EARTH_VAN_ALLEN_INNER_BELT_INNER_EDGE, EARTH_VAN_ALLEN_INNER_BELT_OUTER_EDGE,
    EARTH_VAN_ALLEN_OUTER_BELT_INNER_EDGE, EARTH_VAN_ALLEN_OUTER_BELT_OUTER_EDGE,
    EARTH_MAGNETOTAIL_OBSERVED_RADII,
    # L-322 Stage D, patch D8: the magnetopause's shape and the tail's.
    # Shue's flaring coefficients and the declared north-south field give
    # the surface; the cut angle stops it; the four tail rows build the
    # tail.
    EARTH_MAGNETOPAUSE_SHUE_A6, EARTH_MAGNETOPAUSE_SHUE_A7_PER_NT,
    EARTH_MAGNETOPAUSE_SHUE_A8, EARTH_SOLAR_WIND_BZ_NT,
    EARTH_MAGNETOPAUSE_CUT_ANGLE_DEG,
    EARTH_MAGNETOTAIL_FLARE_END_RADII, EARTH_MAGNETOTAIL_DIAMETER_RADII,
    EARTH_MAGNETOTAIL_DRAWN_RADIUS_RADII, EARTH_MAGNETOTAIL_DRAWN_END_RADII,
    # L-322 Stage C2: the band the outer belt's drawn peak is the midpoint
    # of. The hover typed it as literal text until then.
    EARTH_VAN_ALLEN_OUTER_BAND_LOW_L, EARTH_VAN_ALLEN_OUTER_BAND_HIGH_L,
    # L-305 item 7 part 4: the conditions a model standoff is evaluated at,
    # and how far real crossings sit from the surface it draws.
    EARTH_SOLAR_WIND_PRESSURE_NPA,
    EARTH_MAGNETOPAUSE_SHUE_SCATTER_RADII,
    EARTH_BOW_SHOCK_JELINEK_SCATTER_RADII,
    EARTH_LEO_INNER_KM, EARTH_LEO_OUTER_KM,
    EARTH_LEO_INNER_RADII, EARTH_LEO_OUTER_RADII,
    EARTH_LEO_LOWER_ALTITUDE_KM, EARTH_LEO_UPPER_ALTITUDE_KM,
    EARTH_GEOSTATIONARY_RADIUS_KM, EARTH_GEOSTATIONARY_RADII,
    EARTH_HILL_SPHERE_KM, EARTH_HILL_SPHERE_RADII,
    # 2026-10-05: the upper atmosphere's tooltip reads the same rows as
    # its hover (it typed a different top for the layer), and the
    # geocorona gets a shell.
    EARTH_STRATOPAUSE_ALTITUDE_KM, EARTH_THERMOPAUSE_ALTITUDE_KM,
    EARTH_GEOCORONA_RADII,
)
from orrery_rendering import rotate_to_sunward, create_info_marker
import constants_new as _store
from constants_rows import figures_of, uncertainty_of, exact_text, row_text


def _declared(name):
    """Store row `name` as text, at the figure count its row declares.

    L-322 Stage C2. The provenance skill's display rule: a display prints
    the declared count, never more, and never chooses fewer. The value is
    taken from the store by the same name as the count, so the two cannot
    come from different rows. It formats with the skill's rounding rule,
    percent-g, which switches to exponent notation when the count is
    below a number's whole digits, so it is used only for the small
    numbers at the sites below. A way for every orrery display to format
    by the declared count is the follow-on recorded on L-322, not this.
    """
    return "%.*g" % (figures_of(name), getattr(_store, name))


def _with_uncertainty(name):
    """A row's value and its stated uncertainty as text, for a hover:
    ("120", "10") for EARTH_MAGNETOTAIL_FLARE_END_RADII.

    The value ends in the same decimal place as the uncertainty, which is
    how the reference page on significant figures says a value is printed
    with its uncertainty beside it. That place must also be the one the
    row's declared figure count gives, or the row and the hover would say
    different things; a mismatch raises instead of printing either one
    (provenance-discipline Rule 7: a display prints the declared count).
    L-322 Stage D, patch D8.
    """
    value = getattr(_store, name)
    stated = uncertainty_of(name)
    if stated is None:
        raise ValueError("%s states no uncertainty" % name)
    number, literal = stated
    if "." in literal:
        place = -len(literal.split(".", 1)[1])
    else:
        # A whole number's trailing zeros are placeholders: "10" states
        # the tens place, as the figures checker reads it.
        place = len(literal) - len(literal.rstrip("0"))
    figures = figures_of(name)
    count_place = int(math.floor(math.log10(abs(value)))) - figures + 1
    if count_place != place:
        raise ValueError(
            "%s declares %s figures, which end at 10^%d, but its "
            "uncertainty %s ends at 10^%d" % (name, figures, count_place,
                                             literal, place))
    if place >= 0:
        return "%.0f" % round(value, -place), literal
    return "%.*f" % (-place, value), literal


def _whole_figures(name):
    """A row at its declared count, written out in full rather than in
    exponent form: 220 at two figures prints "220", where percent-g would
    print "2.2e+02". For whole-number rows only. L-322 Stage D, patch D8.
    """
    figures = figures_of(name)
    value = float("%.*g" % (figures, getattr(_store, name)))
    if value != int(value):
        raise ValueError("%s is not a whole number at %s figures"
                         % (name, figures))
    return "%d" % int(value)


def _au_above_surface(radii, sig):
    """Altitude above Earth's equatorial surface, in AU, as text at `sig`
    significant figures, from a geocentric distance in Earth radii.

    The AU beside _km_above_surface()'s kilometres, which the hover
    convention asks for (orrery-coding-conventions, Hover Text AU
    Convention). Worked from the full distance, not from the rounded
    kilometres, so the two round once each (provenance-discipline, Rule
    4). Written out in decimals, never in exponent form. L-330, 2026-10-17.
    """
    au = (radii - 1.0) * EARTH_EQUATORIAL_RADIUS_KM / KM_PER_AU
    if au <= 0.0:
        return "0"
    places = sig - 1 - int(math.floor(math.log10(au)))
    return "%.*f" % (max(places, 0), round(au, places))


# L-231 (2026-09-15): the belts are drawn in Earth's equatorial plane now,
# using the same call Saturn's belt builder has always used.
from idealized_orbits import orient_to_planet_pole


def _km_above_surface(radii, sig):
    """Altitude above Earth's equatorial surface, in km, from a geocentric
    distance in Earth radii, rounded to `sig` significant figures.

    L-305 item 7 (2026-09-14). Two things live here on purpose.

    The SUBTRAHEND is EARTH_EQUATORIAL_RADIUS_KM, not the mean radius, and
    that is not a taste. Everything in these shells is scaled by
    EARTH_RADIUS_AU, which is equatorial; L-178 retired a local mean-radius
    copy because mixing the two put a small systematic error into every
    altitude band. A hover that subtracted a different Earth from the one the
    shell is drawn against would put two Earths in one exhibit.

    The ROUNDING lives here rather than in the text, because a rounded figure
    typed into a string is exactly the failure this item removes, one digit
    smaller.

    `sig` is DECLARED, not derived. A Python float cannot say whether its
    source wrote "2" or "2.0", so nothing here can read the figure count off
    the input. Two is a choice, made for the callers this helper has: belt
    rows stated as schematic spans carrying one or two figures each, where a
    four-digit altitude would claim precision the input does not have. It
    over-reports the ends their sources state to a single figure, and that
    is the declared cost of one uniform rule over a per-number judgment.
    A caller whose row supports more figures must pass its own `sig`; this
    default must not be read as a claim about that row's source.
    """
    km = (radii - 1.0) * EARTH_EQUATORIAL_RADIUS_KM
    if km <= 0.0:
        return 0
    step = 10.0 ** (math.floor(math.log10(km)) - (sig - 1))
    return int(round(km / step) * step)

# Earth Shell Creation Functions
#
# DISPATCH, read this before editing anything below (L-254, 2026-08-26).
# Eleven create_earth_*_shell functions live in this file. THREE are on
# the live render path, all of them reached through a CUSTOM_SHELLS
# 'builder' string that planet_visualization.py resolves by rsplit and
# getattr:
#     create_earth_magnetosphere_shell
#     create_earth_leo_shell
#     create_earth_geostationary_belt_shell
# The other EIGHT are dead. They are imported at planet_visualization.py
# lines 129-139 and called nowhere. Sphere shells render through
# SHELL_CONFIGS -> build_sphere_shell() -> create_info_marker() instead,
# and have since the Phase A-D migration; orrery_rendering.py's docstring
# has recorded it since May 2026. Each dead function says so in its own
# docstring below.
#
# The _info strings above are NOT dead. They are the canonical `\n` form,
# read by the Tk checkbox tooltips through celestial_objects.
# get_shell_tooltip_names() and globals(), and imported by
# shell_configs.py, which derives `<br>` from them at the Plotly boundary.
# Editing one changes what the user reads in two places. Editing a dead
# function below changes nothing at all.

# Source: USGS Interior of the Earth, NASA Earth Fact Sheet
# Verified: April 2026 via Gemini fact-check
earth_inner_core_info = (
            "Earth's inner core is a solid sphere composed primarily of iron and nickel.\n"
            "Despite incredible pressure, temperatures of 5,400 degC (9,800 degF) keep it nearly\n"
            "at melting point. It rotates slightly faster than the rest of Earth, creating\n"
            "complex dynamics in Earth's magnetic field. The inner core is\n"
            f"{EARTH_INNER_CORE_KM:,.1f} km in radius.\n\n"
            "Source (radius): Dziewonski & Anderson (1981), PREM, Phys. Earth Planet. Inter. 25:297."
)

def create_earth_inner_core_shell(center_position=(0, 0, 0)):
    """Creates Earth's inner core shell.

    DEAD CODE (L-254, 2026-08-26). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': EARTH_INNER_CORE_RADII,  # L-249: derived, not typed
        'color': 'rgb(255, 180, 140)',  # Orange-red for hot iron core
        'opacity': 1.0,
        'name': 'Inner Core',
        'description': earth_inner_core_info.replace('\n', '<br>')
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * EARTH_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Earth: {layer_info['name']}"

    shell_trace = go.Scatter3d(
        x=x, y=y, z=z,
        mode='markers',
        marker=dict(
            size=4.0,
            color=layer_info['color'],
            opacity=layer_info['opacity']
        ),
        name=trace_name,
        legendgroup=trace_name,
        hoverinfo='skip',
        showlegend=True
    )
    info_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=8, color=layer_info['color'], opacity=1.0,
                    symbol='cross', line=dict(color='red', width=2)),
        name='',
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[trace_name],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    traces = [shell_trace, info_trace]
    
    return traces

# Source: USGS Interior of the Earth, NASA Earth Fact Sheet
# Verified: April 2026 via Gemini fact-check
earth_outer_core_info = (
            "The outer core is a liquid layer of iron, nickel, and lighter elements.\n"
            "Convection currents in this highly conductive fluid generate Earth's\n"
            "magnetic field through a process called the geodynamo. It extends from\n"
            f"{EARTH_INNER_CORE_KM:,.1f} to {EARTH_OUTER_CORE_KM:,.0f} km from Earth's center and has temperatures ranging from\n"
            "4,500 degC (8,100 degF) to 5,400 degC (9,800 degF).\n\n"
            "Source (radius): Dziewonski & Anderson (1981), PREM, Phys. Earth Planet. Inter. 25:297."
)

def create_earth_outer_core_shell(center_position=(0, 0, 0)):
    """Creates Earth's outer core shell.

    DEAD CODE (L-254, 2026-08-26). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': EARTH_OUTER_CORE_RADII,  # L-249: derived, not typed
        'color': 'rgb(255, 140, 0)',  # Deeper orange for liquid metal
        'opacity': 0.8,
        'name': 'Outer Core',
        'description': earth_outer_core_info.replace('\n', '<br>')
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * EARTH_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Earth: {layer_info['name']}"

    shell_trace = go.Scatter3d(
        x=x, y=y, z=z,
        mode='markers',
        marker=dict(
            size=3.7,
            color=layer_info['color'],
            opacity=layer_info['opacity']
        ),
        name=trace_name,
        legendgroup=trace_name,
        hoverinfo='skip',
        showlegend=True
    )
    info_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=8, color=layer_info['color'], opacity=1.0,
                    symbol='cross', line=dict(color='red', width=2)),
        name='',
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[trace_name],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    traces = [shell_trace, info_trace]
    
    return traces

# Source: USGS Interior of the Earth, NASA Earth Fact Sheet
# Verified: April 2026 via Gemini fact-check
earth_lower_mantle_info = (
            "The lower mantle is composed of solid silicate rocks rich in iron and magnesium.\n"
            "Despite being solid, it flows very slowly through convection, driving plate tectonics.\n"
            f"This region extends from {EARTH_D660_DEPTH_KM:,.0f} to "
            f"{EARTH_MEAN_RADIUS_KM - EARTH_OUTER_CORE_KM:,.0f} km below Earth's surface and experiences\n"
            "temperatures from 2,200 degC to 4,500 degC (4,000 degF to 8,100 degF) and extreme pressure.\n\n"
            "Source (boundaries): Dziewonski & Anderson (1981), PREM, Phys. Earth Planet. Inter. 25:297; Ishii et al. (2019), Nature Geoscience 12:869."
)

def create_earth_lower_mantle_shell(center_position=(0, 0, 0)):
    """Creates Earth's lower mantle shell.

    DEAD CODE (L-254, 2026-08-26). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': EARTH_LOWER_MANTLE_RADII,  # L-249: derived, not typed
        'color': 'rgb(230, 100, 20)',  # Reddish-brown
        'opacity': 0.7,
        'name': 'Lower Mantle',
        'description': earth_lower_mantle_info.replace('\n', '<br>')
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * EARTH_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Earth: {layer_info['name']}"

    shell_trace = go.Scatter3d(
        x=x, y=y, z=z,
        mode='markers',
        marker=dict(
            size=3.4,
            color=layer_info['color'],
            opacity=layer_info['opacity']
        ),
        name=trace_name,
        legendgroup=trace_name,
        hoverinfo='skip',
        showlegend=True
    )
    info_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=8, color=layer_info['color'], opacity=1.0,
                    symbol='cross', line=dict(color='red', width=2)),
        name='',
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[trace_name],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    traces = [shell_trace, info_trace]
    
    return traces

# Source: USGS Interior of the Earth, NASA Earth Fact Sheet
# Verified: April 2026 via Gemini fact-check
earth_upper_mantle_info = (
            "The upper mantle includes the asthenosphere, a partially molten layer where\n"
            "most magma originates. This region flows more readily than the lower mantle,\n"
            "allowing tectonic plates to move. It reaches from the base of the crust,\n"
            f"{EARTH_MEAN_RADIUS_KM - EARTH_UPPER_MANTLE_KM:,.1f} km below the surface in the reference model, down to\n"
            f"{EARTH_D660_DEPTH_KM:,.0f} km, with temperatures from 500 degC to 2,200 degC\n"
            "(900 degF to 4,000 degF).\n\n"
            "Source (boundaries): Ishii et al. (2019), Nature Geoscience 12:869; Dziewonski & Anderson (1981), PREM, Phys. Earth Planet. Inter. 25:297."
)

def create_earth_upper_mantle_shell(center_position=(0, 0, 0)):
    """Creates Earth's upper mantle shell.

    DEAD CODE (L-254, 2026-08-26). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': EARTH_UPPER_MANTLE_RADII,  # L-249: derived, not typed
        'color': 'rgb(205, 85, 85)',  # Lighter reddish-brown
        'opacity': 0.6,
        'name': 'Upper Mantle',
        'description': earth_upper_mantle_info.replace('\n', '<br>')
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * EARTH_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Earth: {layer_info['name']}"

    shell_trace = go.Scatter3d(
        x=x, y=y, z=z,
        mode='markers',
        marker=dict(
            size=3.1,
            color=layer_info['color'],
            opacity=layer_info['opacity']
        ),
        name=trace_name,
        legendgroup=trace_name,
        hoverinfo='skip',
        showlegend=True
    )
    info_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=8, color=layer_info['color'], opacity=1.0,
                    symbol='cross', line=dict(color='red', width=2)),
        name='',
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[trace_name],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    traces = [shell_trace, info_trace]
    
    return traces

# L-588 (2026-12-23): Earth's crust in three parts, in the words Tony approved
# (documentation/WORDS_L588_crust_photosphere_20261223.md, rows EA-1a to
# EA-5c, in that file's order), every figure printed from its row in
# constants_new.py. One home: the checkbox tooltip shows this text, and
# SHELL_CONFIGS' hover is made from it.
# The box's sources, as data a panel can read (surface_box, source_problems).
EARTH_CRUST_SOURCES = [
    {'text': 'NASA, "Facts About Earth"',
     'url': 'https://science.nasa.gov/earth/facts/',
     'see': (1,), 'measure': (3,)},
    {'text': 'NASA Scientific Visualization Studio, "Blue Marble"',
     'url': 'https://svs.gsfc.nasa.gov/2915',
     'see': (3,)},
    {'row': 'EARTH_MEAN_RADIUS_KM', 'measure': (1, 3)},
    {'text': "NASA's Jet Propulsion Laboratory, \"NASA Research Confirms "
             "it's a Small World, After All\", 2011",
     'url': 'https://www.jpl.nasa.gov/news/nasa-research-confirms-its-a-'
            'small-world-after-all/',
     'measure': (2,)},
    {'row': 'EARTH_OCEAN_AREA_KM2', 'measure': (3,)},
    {'text': "Charette, M. A. and Smith, W. H. F. (2010), \"The Volume of "
             "Earth's Ocean\", Oceanography 23(2)",
     'url': 'https://tos.org/oceanography/assets/docs/23-2_charette.pdf',
     'measure': (3,)},
    {'text': 'U.S. Geological Survey, "The Interior of the Earth"',
     'url': 'https://pubs.usgs.gov/gip/interior/',
     'measure': (4, 5)},
    {'row': 'EARTH_CRUST_CONTINENTAL_MEAN_THICKNESS_KM', 'measure': (6,)},
    {'row': 'EARTH_CRUST_OCEANIC_MEAN_THICKNESS_KM', 'measure': (6,)},
    {'row': 'EARTH_SURFACE_COLDEST_K', 'measure': (7,)},
    {'row': 'EARTH_SURFACE_HOTTEST_K', 'measure': (8,)},
    {'text': 'Ildefonse, B. and others (2010), "The MoHole: A Crustal '
             'Journey and Mantle Quest", Scientific Drilling 10',
     'url': 'https://sd.copernicus.org/articles/10/56/2010/'
            'sd-10-56-2010.pdf',
     'infer': (1,)},
    {'row': 'EARTH_DEEPEST_HOLE_KM', 'infer': (2, 3)},
    {'row': 'EARTH_OLDEST_CRUST_GRAIN_AGE_GYR', 'infer': (4,)},
    {'text': 'Palin, R. M. and others (2020), "Secular change and the onset '
             'of plate tectonics on Earth", Earth-Science Reviews 207',
     'url': 'https://ora.ox.ac.uk/objects/uuid:40557a31-d11d-47e0-a80f-'
            '513bd840aebf/files/r2b88qc335',
     'infer': (5,)},
    {'row': 'EARTH_PLATES_DOMINANT_ONSET_GYR', 'infer': (6,)},
    {'text': 'Stern, R. J. (2018), "The evolution of plate tectonics", '
             'Philosophical Transactions of the Royal Society A',
     'url': 'https://doi.org/10.1098/rsta.2017.0406',
     'infer': (7,)},
    {'row': 'EARTH_NEOPROTEROZOIC_START_GYR', 'infer': (7,)},
]
earth_crust_info = surface_box(
    see=[
        "Earth has an inner core, an outer core, a mantle and a solid crust.",
        "This ball shows the crust.",
        "From space we see ocean, land, sea ice and clouds.",
    ],
    measure=[
        f"This ball is drawn at Earth's mean radius: "
        f"{row_text('EARTH_MEAN_RADIUS_KM', grouping=True)} km.",
        "Laser pulses timed from the ground to satellites and back help "
        "measure changes in Earth's size.",
        f"The ocean covers about {row_text('EARTH_OCEAN_COVER_PERCENT')} "
        f"percent of the surface.",
        "Earthquake waves speed up sharply at the bottom of the crust.",
        "This boundary is called the Moho.",
        f"The crust averages "
        f"{row_text('EARTH_CRUST_CONTINENTAL_MEAN_THICKNESS_KM')} km thick "
        f"under the continents, give or take "
        f"{give_or_take('EARTH_CRUST_CONTINENTAL_MEAN_THICKNESS_KM')} km, and "
        f"{row_text('EARTH_CRUST_OCEANIC_MEAN_THICKNESS_KM')} km under the "
        f"oceans, give or take "
        f"{give_or_take('EARTH_CRUST_OCEANIC_MEAN_THICKNESS_KM')} km, "
        f"counting the sediment on top.",
        f"The coldest weather temperature on record is "
        f"{row_text('EARTH_SURFACE_COLDEST_K')} kelvin, in Antarctica.",
        f"The hottest is {row_text('EARTH_SURFACE_HOTTEST_K')} kelvin, in "
        f"California.",
    ],
    infer=[
        "What kind of rock lies on each side of the Moho is assumed, not "
        "tested.",
        "As of 2013, no one had drilled that deep.",
        f"The deepest hole reaches {row_text('EARTH_DEEPEST_HOLE_KM')} km.",
        f"As of 2001, the oldest known piece of crust was a mineral grain "
        f"from Australia, about "
        f"{row_text('EARTH_OLDEST_CRUST_GRAIN_AGE_GYR')} billion years old.",
        "When the movement of Earth's plates took hold is disputed.",
        f"One study says it became dominant worldwide about "
        f"{row_text('EARTH_PLATES_DOMINANT_ONSET_GYR')} billion years ago.",
        f"Another says its modern episode began within the last "
        f"{row_text('EARTH_NEOPROTEROZOIC_START_GYR')} billion years.",
    ],
    sources=EARTH_CRUST_SOURCES,
    shows={'see': (2,)},
    # L-588 (Dec 23, 2026): the short box, as sentence numbers of the
    # parts above, counted from 1; the website's box shows only these,
    # its i panel every sentence. Tony's approval, Dec 23.
    short={'measure': (1, 2, 3, 4, 5, 6), 'infer': (1, 2, 4, 5, 6, 7)},
)

def create_earth_crust_shell(center_position=(0, 0, 0)):
    """Creates Earth's crust shell using Mesh3d for better performance with improved hover.

    DEAD CODE (L-254, 2026-08-26). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.0,  # Crust: 100% of Mars's radius
        'color': 'rgb(70, 120, 160)',  # Bluish for oceans, brown for land
        'opacity': 1.0,
        'name': 'Crust',
        'description': earth_crust_info,
    }
    
    # Calculate radius in AU
    radius = layer_info['radius_fraction'] * EARTH_RADIUS_AU
    
    # Unpack center position
    center_x, center_y, center_z = center_position
    
    # Create mesh with reasonable resolution for performance
    resolution = 24  # Reduced from typical 50 for markers
    
    # Create a UV sphere
    phi = np.linspace(0, 2*np.pi, resolution)
    theta = np.linspace(-np.pi/2, np.pi/2, resolution)
    phi, theta = np.meshgrid(phi, theta)
    
    x = radius * np.cos(theta) * np.cos(phi)
    y = radius * np.cos(theta) * np.sin(phi)
    z = radius * np.sin(theta)
    
    # Apply center position offset
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    # Create triangulation
    indices = []
    for i in range(resolution-1):
        for j in range(resolution-1):
            p1 = i * resolution + j
            p2 = i * resolution + (j + 1)
            p3 = (i + 1) * resolution + j
            p4 = (i + 1) * resolution + (j + 1)
            
            indices.append([p1, p2, p4])
            indices.append([p1, p4, p3])
    
    # Create main surface
    surface_trace = go.Mesh3d(
        x=x.flatten(), 
        y=y.flatten(), 
        z=z.flatten(),
        i=[idx[0] for idx in indices],
        j=[idx[1] for idx in indices],
        k=[idx[2] for idx in indices],
        color=layer_info['color'],
        opacity=layer_info['opacity'],
        name=f"Earth: {layer_info['name']}",
        legendgroup=f"Earth: {layer_info['name']}",
        showlegend=True,
        hoverinfo='none',  # Disable hover on mesh surface
        # Add these new parameters to make hover text invisible
        hovertemplate=' ',  # Empty template instead of None
        hoverlabel=dict(
    #        bgcolor='rgba(0,0,0,0)',  # Transparent background
            font=dict(
                color='rgba(0,0,0,0)',  # Transparent text
    #            size=0                  # Zero font size
            ),
            bordercolor='rgba(0,0,0,0)'  # Transparent border
        ), 
        # Add these new parameters to eliminate shading
        flatshading=True,  # Use flat shading instead of smooth
        lighting=dict(
            ambient=1.0,     # Set to maximum (1.0)
            diffuse=0.0,     # Turn off diffuse lighting
            specular=0.0,    # Turn off specular highlights
            roughness=1.0,   # Maximum roughness
            fresnel=0.0      # Turn off fresnel effect
        ),
        lightposition=dict(
            x=0,  # Centered light
            y=0,  # Centered light
            z=10000  # Light from very far above to minimize shadows
        )       
    )
        
    # Use the Fibonacci sphere algorithm for more even point distribution
    def fibonacci_sphere(samples=1000):
        points = []
        phi = math.pi * (3. - math.sqrt(5.))  # Golden angle in radians
        
        for i in range(samples):
            y = 1 - (i / float(samples - 1)) * 2  # y goes from 1 to -1
            radius_at_y = math.sqrt(1 - y * y)  # Radius at y
            
            theta = phi * i  # Golden angle increment
            
            x = math.cos(theta) * radius_at_y
            z = math.sin(theta) * radius_at_y
            
            points.append((x, y, z))
        
        return points
    
    # Generate fibonacci sphere points
    fib_points = fibonacci_sphere(samples=50)  # Originally, 50 hover points evenly distributed
    
    # Scale and offset the points
    x_hover = [p[0] * radius + center_x for p in fib_points]
    y_hover = [p[1] * radius + center_y for p in fib_points]
    z_hover = [p[2] * radius + center_z for p in fib_points]
        
    # Create a list of repeated descriptions for each point
    # This is crucial - we need exactly one text entry per point

    # Just the name for "Object Names Only" mode

    # Create hover trace with direct text assignment
    # Single info marker at north pole, 5% above radius
    r_info = radius * 1.05
    trace_name = f"Earth: {layer_info['name']}"

    hover_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=8, color=layer_info['color'], opacity=1.0,
                    symbol='cross', line=dict(color='red', width=2)),
        name=trace_name,
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[f"Earth: {layer_info['name']}"],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    return [surface_trace, hover_trace]

# Source: NOAA, NASA Earth Fact Sheet
# Verified: April 2026 via Gemini fact-check
earth_atmosphere_info = (
            "The lower atmosphere includes the troposphere (0-12 km) where weather occurs, and\n"
            "the stratosphere (12-50 km) which contains the ozone layer. These regions contain\n"
            "99% of atmospheric mass, primarily nitrogen and oxygen. Temperature varies from\n"
            "about 15 degC (59 degF) at sea level to -60 degC (-76 degF) at the tropopause (12 km).\n"
            "The stratopause (50 km) warms to near 0 degC (32 degF) due to ozone absorption."
)

def create_earth_atmosphere_shell(center_position=(0, 0, 0)):
    """Creates Earth's lower atmosphere shell.

    DEAD CODE (L-254, 2026-08-26). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.05,  # Troposphere and stratosphere
        'color': 'rgb(150, 200, 255)',  # Light blue for atmosphere
        'opacity': 0.5,
        'name': 'Lower Atmosphere',
        'description': (
            "The lower atmosphere includes the troposphere (0-12 km) where weather occurs, and<br>"
            "the stratosphere (12-50 km) which contains the ozone layer. These regions contain<br>"
            "99% of atmospheric mass, primarily nitrogen and oxygen. Temperature varies from<br>"
            "about 15 degC (59 degF) at sea level to -60 degC (-76 degF) at the tropopause (12 km).<br>"
            "The stratopause (50 km) warms to near 0 degC (32 degF) due to ozone absorption."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * EARTH_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Earth: {layer_info['name']}"

    shell_trace = go.Scatter3d(
        x=x, y=y, z=z,
        mode='markers',
        marker=dict(
            size=2.5,
            color=layer_info['color'],
            opacity=layer_info['opacity']
        ),
        name=trace_name,
        legendgroup=trace_name,
        hoverinfo='skip',
        showlegend=True
    )
    info_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=8, color=layer_info['color'], opacity=1.0,
                    symbol='cross', line=dict(color='red', width=2)),
        name='',
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[trace_name],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    traces = [shell_trace, info_trace]
    
    return traces

# Source: NOAA, NASA Earth Fact Sheet
# Verified: April 2026 via Gemini fact-check
# 2026-10-05: the checkbox tooltip shows the plot hover's words, so the
# two cannot disagree again; it had typed a different top for the layer
# from the one the shell is drawn to. shell_configs.py now derives the
# hover from this string. The altitudes and the geocorona's floor are
# read from constants_new.py, where each row carries its own source.
earth_upper_atmosphere_info = (
            f"The upper atmosphere is drawn from the stratopause ({EARTH_STRATOPAUSE_ALTITUDE_KM:,.0f} km) to the\n"
            f"thermopause, about {EARTH_THERMOPAUSE_ALTITUDE_KM:,.0f} km up (NOAA JetStream; NASA). It includes\n"
            "the mesosphere where meteors burn up and the thermosphere where the aurora occurs and\n"
            "the International Space Station orbits. In the thermosphere, temperatures can reach\n"
            "2,000 degC (3,600 degF), though the gas is so thin that it would feel cold to human skin.\n"
            "Above the thermopause the exosphere thins into space with no boundary; its hydrogen\n"
            f"halo, the geocorona, is detected past {EARTH_GEOCORONA_RADII:.0f} Earth radii."
)

# L-410 (2026-10-17): Earth's exosphere drawn as dots that thin out, from
# EARTH_EXOSPHERE_H_FIT_INNER_RADII to EARTH_GEOCORONA_RADII
# (earth_exosphere_sampler.py); until then a sharp shell at the detection
# floor (L-292, 2026-10-05).
# Source: every figure below is read from its row in constants_new.py,
# Source+: where each carries its citation: Zoennchen et al. (2022), Ann.
# Source+: Geophys. 40:271 (the profile, 3 to 15 Earth radii, and 35 per
# Source+: cubic centimetre at 10); Zoennchen et al. (2024), Front. Astron.
# Source+: Space Sci. 11:1409744 (denser near the Sun-Earth line, day and
# Source+: night); Baliukin et al. (2019), J. Geophys. Res. Space Physics
# Source+: 124:861 (the glow detected to at least 100 Earth radii).
# One string for the checkbox tooltip and the plot hover (shell_configs.py
# derives <br>).
earth_geocorona_info = (
            "Exosphere / Geocorona: a faint halo of hydrogen gas around Earth, the outermost\n"
            "trace of the atmosphere. The exosphere has no top; it simply thins into space.\n"
            "Its hydrogen glows faintly in ultraviolet light, a halo called the geocorona.\n"
            "The dots thin out as the hydrogen does. Out to "
            f"{row_text('EARTH_EXOSPHERE_H_FIT_OUTER_RADII')} Earth radii they follow a\n"
            "profile measured by spacecraft on the side facing the Sun: about "
            f"{row_text('EARTH_EXOSPHERE_H_AT_10_RADII_CM3')} atoms\n"
            f"per cubic centimeter at {row_text('EARTH_EXOSPHERE_H_AT_RADII')} Earth radii, a lower limit.\n"
            f"Beyond {row_text('EARTH_EXOSPHERE_H_FIT_OUTER_RADII')} Earth radii the measured rate of thinning "
            "is carried on outward,\n"
            "our choice for the picture.\n"
            f"The dots start at {row_text('EARTH_EXOSPHERE_H_FIT_INNER_RADII')} Earth radii, "
            f"about {row_text('EARTH_EXOSPHERE_H_FIT_INNER_RADII', 'km', grouping=True)} km "
            f"({row_text('EARTH_EXOSPHERE_H_FIT_INNER_RADII', 'au')} AU), where the measurements start;\n"
            "the hydrogen continues inward to the upper atmosphere.\n"
            f"They stop at {row_text('EARTH_GEOCORONA_RADII')} Earth radii, "
            f"about {row_text('EARTH_GEOCORONA_RADII', 'km', grouping=True)} km "
            f"({row_text('EARTH_GEOCORONA_RADII', 'au')} AU), where instruments\n"
            "lose the glow -- not where the hydrogen ends. It reaches beyond the Moon's orbit.\n"
            "The drawing is round. The real hydrogen is denser near the line from the Sun\n"
            "to Earth, on both the day side and the night side.\n"
            "Only the shape of the thinning is drawn; a dot is not a count of atoms.\n"
            "Source: Zoennchen et al. (2022), Ann. Geophys. 40:271; Zoennchen et al. (2024),\n"
            "Front. Astron. Space Sci. 11:1409744; Baliukin et al. (2019),\n"
            "J. Geophys. Res. Space Physics 124:861."
)


def create_earth_upper_atmosphere_shell(center_position=(0, 0, 0)):
    """Creates Earth's upper atmosphere shell.

    DEAD CODE (L-254, 2026-08-26). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.25,  # Mesosphere, thermosphere, and exosphere
        'color': 'rgb(100, 150, 255)',  # Lighter blue
        'opacity': 0.3,
        'name': 'Upper Atmosphere',
        'description': (
            "The upper atmosphere extends from 50 km to about 1,000 km altitude. It includes<br>"
            "the mesosphere where meteors burn up, the thermosphere where the aurora occurs and<br>"
            "the International Space Station orbits, and the exosphere which gradually transitions<br>"
            "to space. In the thermosphere, temperatures can reach 2,000 degC (3,600 degF), though the<br>"
            "gas is so thin that it would feel cold to human skin."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * EARTH_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Earth: {layer_info['name']}"

    shell_trace = go.Scatter3d(
        x=x, y=y, z=z,
        mode='markers',
        marker=dict(
            size=2.0,
            color=layer_info['color'],
            opacity=layer_info['opacity']
        ),
        name=trace_name,
        legendgroup=trace_name,
        hoverinfo='skip',
        showlegend=True
    )
    info_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=8, color=layer_info['color'], opacity=1.0,
                    symbol='cross', line=dict(color='red', width=2)),
        name='',
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[trace_name],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    traces = [shell_trace, info_trace]
    
    return traces

# Source: every figure below interpolates a row in constants_new.py, and
# Source+: each row carries its own citation and access route:
# Source+: EARTH_MAGNETOPAUSE_STANDOFF_RADII (Shue et al. 1998),
# Source+: EARTH_BOW_SHOCK_STANDOFF_RADII (Jelinek et al. 2012),
# Source+: EARTH_MAGNETOTAIL_OBSERVED_RADII (Slavin et al. 1983),
# Source+: EARTH_MAGNETOTAIL_FLARE_END_RADII and
# Source+: EARTH_MAGNETOTAIL_DIAMETER_RADII (Slavin et al. 1985), and the
# Source+: four EARTH_VAN_ALLEN_*_EDGE rows (Meredith et al. 2014; Li, Tu
# Source+: et al. 2024). The tail's drawn shape follows the rules declared
# Source+: on EARTH_MAGNETOTAIL_DRAWN_RADIUS_RADII and
# Source+: EARTH_MAGNETOTAIL_DRAWN_END_RADII.
# Note: the two altitude pairs here were typed until 2026-09-14 and rested
# Note+: on a magazine article, a news article and a university outreach
# Note+: page. They are arithmetic on the belt rows now, which is why the
# Note+: outer figure changed. L-305 item 7.
earth_magnetosphere_info = (

            f"Earth's magnetosphere extends about {_declared('EARTH_MAGNETOPAUSE_STANDOFF_RADII')} Earth radii on the Sun-facing side\n"
            "and stretches into a long magnetotail on the night side. It deflects the solar\n"
            "wind and turns aside many of the energetic charged particles that reach Earth\n"
            "from the Sun and from beyond the solar system.\n\n"

            f"Magnetotail: spacecraft found it stops widening about {_with_uncertainty('EARTH_MAGNETOTAIL_FLARE_END_RADII')[0]} Earth radii\n"
            f"behind Earth, plus or minus {_with_uncertainty('EARTH_MAGNETOTAIL_FLARE_END_RADII')[1]}, and is about {_with_uncertainty('EARTH_MAGNETOTAIL_DIAMETER_RADII')[0]} Earth radii wide beyond\n"
            f"there, plus or minus {_with_uncertainty('EARTH_MAGNETOTAIL_DIAMETER_RADII')[1]}. It is drawn widening in a straight line to that\n"
            "point, which is our choice, and drawn round, which is close to its shape\n"
            "under average conditions.\n"
            f"The drawing stops at {_whole_figures('EARTH_MAGNETOTAIL_OBSERVED_RADII')} Earth radii, which is how far the spacecraft\n"
            "went rather than where the tail ends.\n\n"

            "Bow Shock: the boundary where the supersonic solar wind first slows\n"
            f"against Earth's magnetic field, about {_declared('EARTH_BOW_SHOCK_STANDOFF_RADII')} Earth radii upstream on the\n"
            f"Sun-facing side at a nominal solar wind pressure of {exact_text('EARTH_SOLAR_WIND_PRESSURE_NPA')} nPa.\n"
            f"Both standoffs above are models evaluated at that pressure rather than\n"
            f"measurements: real crossings scatter about the fitted surfaces by\n"
            f"{EARTH_MAGNETOPAUSE_SHUE_SCATTER_RADII:g} and {EARTH_BOW_SHOCK_JELINEK_SCATTER_RADII:g} Earth radii, and both boundaries move as the pressure\n"
            "changes.\n\n"

            "Inner Van Allen Belt: Region of trapped charged particles (mainly protons),\n"
            f"spanning about {EARTH_VAN_ALLEN_INNER_BELT_INNER_EDGE:g} to {EARTH_VAN_ALLEN_INNER_BELT_OUTER_EDGE:g} Earth radii in the geomagnetic equatorial plane --\n"
            f"roughly {_km_above_surface(EARTH_VAN_ALLEN_INNER_BELT_INNER_EDGE, 2):,} to {_km_above_surface(EARTH_VAN_ALLEN_INNER_BELT_OUTER_EDGE, 1):,} km above the surface at the equator.\n"
            "Outer Van Allen Belt: Region of trapped charged particles (mainly electrons),\n"
            f"spanning about {EARTH_VAN_ALLEN_OUTER_BELT_INNER_EDGE:g} to {EARTH_VAN_ALLEN_OUTER_BELT_OUTER_EDGE:g} Earth radii and moving with geomagnetic\n"
            f"activity -- roughly {_km_above_surface(EARTH_VAN_ALLEN_OUTER_BELT_INNER_EDGE, 1):,} to {_km_above_surface(EARTH_VAN_ALLEN_OUTER_BELT_OUTER_EDGE, 1):,} km above the surface at the\n"
            "equator. Every kilometer figure here is converted from Earth radii."
)

def _shue_flaring():
    """Shue et al. (1998) eq. 11, the flaring exponent at the declared
    solar wind: alpha = (a6 + a7 Bz)(1 + a8 ln Dp).

    Evaluated here from the coefficient rows, not stored: nothing prints
    it, and the gallery evaluates the same expression from the same served
    rows. At the declared conditions it is 0.5896, the figure the cut
    angle's row quotes.
    """
    return ((EARTH_MAGNETOPAUSE_SHUE_A6
             + EARTH_MAGNETOPAUSE_SHUE_A7_PER_NT * EARTH_SOLAR_WIND_BZ_NT)
            * (1.0 + EARTH_MAGNETOPAUSE_SHUE_A8
               * math.log(EARTH_SOLAR_WIND_PRESSURE_NPA)))


def _shue_radius(theta_rad, alpha):
    """Shue et al. (1998) eq. 10, in Earth radii, at angle theta from the
    nose: r = r0 * (2 / (1 + cos theta)) ** alpha."""
    return (EARTH_MAGNETOPAUSE_STANDOFF_RADII
            * (2.0 / (1.0 + math.cos(theta_rad))) ** alpha)


def _earth_magnetosphere_points():
    """Earth's magnetopause and magnetotail as points, in Earth radii, in
    the default frame: -X toward the Sun, +X down the tail, Z up.

    Returns (x, y, z, marker), where marker is the info marker's
    (x, y, z) in the same frame.

    L-322 Stage D, patch D8. Two pieces, one surface of revolution about
    the Sun line.

    THE MAGNETOPAUSE is Shue's own surface, from the nose to
    EARTH_MAGNETOPAUSE_CUT_ANGLE_DEG, where the paper stops plotting its
    model. It was an ellipsoid with widths of 12 and 10 Earth radii chosen
    by eye, which the hover itself called "an approximation of the
    shape, not the model's own".

    THE TAIL starts where the surface stops. Its starting radius and its
    starting distance are computed here from Shue's surface at the cut,
    about 20.1 and 11.6 Earth radii at the declared solar wind; they are
    not typed and not stored. From there its radius grows in a straight
    line to EARTH_MAGNETOTAIL_DRAWN_RADIUS_RADII at
    EARTH_MAGNETOTAIL_FLARE_END_RADII behind Earth, then stays at that
    radius to EARTH_MAGNETOTAIL_DRAWN_END_RADII. It is round. Those three
    rules are declared on their rows in constants_new.py with their
    reasons. The tail was 100 Earth radii long, 15 wide at its base and
    25 at its end, all chosen by eye.
    """
    # Rendering settings. They change how the drawing looks, not where
    # anything is, so they stay here in the drawing code
    # (provenance-discipline 2.18, Three Kinds of Drawing Number), and
    # inside the function, as the belts' dot counts are (in their sampler): at
    # module level the provenance scanner cannot tell them from claims.
    n_theta = 12          # rows of points from the nose to the cut
    n_phi = 24            # points round each row and each tail ring
    n_tail_rings = 20     # rings from the cut to the end of the drawing
    # The info marker sits on the surface 60 degrees from the nose, rolled
    # a quarter turn, so it is off the Sun line where the Sun direction
    # arrow runs. The gallery's Earth room puts its magnetopause marker
    # there too.
    marker_theta_deg = 60.0
    marker_roll_deg = 90.0

    alpha = _shue_flaring()
    cut = math.radians(EARTH_MAGNETOPAUSE_CUT_ANGLE_DEG)
    x, y, z = [], [], []

    def ring(x_value, radius):
        for j in range(n_phi):
            phi = 2.0 * math.pi * j / n_phi
            x.append(x_value)
            y.append(radius * math.cos(phi))
            z.append(radius * math.sin(phi))

    # The nose, then rings out to the cut.
    x.append(-EARTH_MAGNETOPAUSE_STANDOFF_RADII)
    y.append(0.0)
    z.append(0.0)
    for i in range(1, n_theta + 1):
        theta = cut * i / n_theta
        r = _shue_radius(theta, alpha)
        ring(-r * math.cos(theta), r * math.sin(theta))

    # The tail, from the cut (its first ring is the surface's last, so it
    # is not drawn twice).
    r_cut = _shue_radius(cut, alpha)
    tail_start_x = -r_cut * math.cos(cut)
    tail_start_radius = r_cut * math.sin(cut)
    flare_end = EARTH_MAGNETOTAIL_FLARE_END_RADII
    tail_radius = EARTH_MAGNETOTAIL_DRAWN_RADIUS_RADII
    tail_end = EARTH_MAGNETOTAIL_DRAWN_END_RADII
    if not tail_start_x < flare_end < tail_end:
        raise ValueError(
            "Earth's magnetotail rows are out of order: the surface stops "
            "%.1f Earth radii behind Earth, the widening ends at %g and the "
            "drawing at %g" % (tail_start_x, flare_end, tail_end))
    for k in range(1, n_tail_rings + 1):
        tail_x = tail_start_x + (tail_end - tail_start_x) * k / n_tail_rings
        if tail_x < flare_end:
            radius = (tail_start_radius + (tail_radius - tail_start_radius)
                      * (tail_x - tail_start_x) / (flare_end - tail_start_x))
        else:
            radius = tail_radius
        ring(tail_x, radius)

    theta = math.radians(marker_theta_deg)
    roll = math.radians(marker_roll_deg)
    r = _shue_radius(theta, alpha)
    rho = r * math.sin(theta)
    marker = (-r * math.cos(theta), rho * math.cos(roll), rho * math.sin(roll))
    return x, y, z, marker


def create_earth_magnetosphere_shell(center_position=(0, 0, 0), sun_position=(0, 0, 0)):

    """Creates Earth's magnetosphere: the magnetopause and its tail, the
    bow shock, and the two radiation belts, as four traces each with its
    info marker.

    L-322 Stage D, patch D8 (2026-09-25): the magnetopause is Shue's own
    surface and the tail is built from Slavin et al. (1985), both from
    constants_new.py; see _earth_magnetosphere_points(). The belts are
    drawn across their served edges.
    """
    traces = []

    # Unpack center position
    center_x, center_y, center_z = center_position

    # 1. The magnetopause and its tail, generated in Earth radii with -X
    # sunward, then scaled to AU.
    x, y, z, marker = _earth_magnetosphere_points()
    x = np.array(x) * EARTH_RADIUS_AU
    y = np.array(y) * EARTH_RADIUS_AU
    z = np.array(z) * EARTH_RADIUS_AU
    marker_x = np.array([marker[0]]) * EARTH_RADIUS_AU
    marker_y = np.array([marker[1]]) * EARTH_RADIUS_AU
    marker_z = np.array([marker[2]]) * EARTH_RADIUS_AU
    # Rotate to the actual sunward direction, then offset to the centre.
    # Phase D2: sun_position. No magnetic tilt is applied here; see the
    # L-305 note below. (This comment said the dipole was tilted ~11 deg
    # until L-322 C2; that figure was uncited and the code dropped it.)
    x, y, z = rotate_to_sunward(
        x, y, z, center_position=center_position,
        # L-305 (2026-09-15): magnetic_tilt_deg=11 removed. It was uncited,
        # it disagreed with the sourced tilt in PLANET_DIPOLE, and the bow
        # shock call below passes no tilt at all -- so this leaned the
        # magnetopause inside an upright bow shock. Both boundary models
        # are fitted symmetric about the Sun line from crossings taken at
        # every dipole tilt, so the tilt is already averaged into their
        # coefficients. The dipole cone is where Earth's tilt is shown.
        sun_position=sun_position,
    )
    marker_x, marker_y, marker_z = rotate_to_sunward(
        marker_x, marker_y, marker_z, center_position=center_position,
        sun_position=sun_position,
    )
    x = x + center_x
    y = y + center_y
    z = z + center_z

    flare_value, flare_unc = _with_uncertainty('EARTH_MAGNETOTAIL_FLARE_END_RADII')
    width_value, width_unc = _with_uncertainty('EARTH_MAGNETOTAIL_DIAMETER_RADII')
    observed = _whole_figures('EARTH_MAGNETOTAIL_OBSERVED_RADII')

    magnetosphere_text = ["Earth: Magnetosphere<br><br>"
                 f"Earth's magnetosphere reaches about {_declared('EARTH_MAGNETOPAUSE_STANDOFF_RADII')} Earth radii on the Sun-facing<br>"
                 f"side at a nominal solar wind pressure of {exact_text('EARTH_SOLAR_WIND_PRESSURE_NPA')} nPa. It stretches into a<br>"
                 "long magnetotail on the night side, deflects the solar wind, and turns<br>"
                 "aside many of the energetic charged particles that reach Earth.<br><br>"
                 "That distance is a model evaluated at those conditions, not something<br>"
                 f"anyone measured. Real crossings of the magnetopause scatter about the<br>"
                 f"fitted surface by {EARTH_MAGNETOPAUSE_SHUE_SCATTER_RADII:g} Earth radii, and the boundary itself moves in<br>"
                 "and out as the solar wind pressure changes.<br><br>"
                 "The Sun-facing surface is the model's own shape, drawn only as far round<br>"
                 "as the paper plots it. A second fit, Jelinek et al. (2012), puts the nose<br>"
                 "about an Earth radius farther out, which is inside the scatter above.<br><br>"
                 # L-314 (Tony, 2026-10-16: "Unturned until we can design the
                 # solar wind fetch"); words approved 2026-10-17. Source: the
                 # Shue and Jelinek rows, whose fits are made in frames turned
                 # this way (aberrated GSM and GSE).
                 "It is drawn along the line from the Sun to Earth; the real boundary's<br>"
                 "nose is turned a few degrees toward the direction Earth moves in its<br>"
                 "orbit, by an amount that depends on the solar wind's speed.<br><br>"
                 f"Spacecraft found that the tail stops widening about {flare_value} Earth radii<br>"
                 f"behind Earth, plus or minus {flare_unc}, and that beyond there it is about {width_value}<br>"
                 f"Earth radii wide, plus or minus {width_unc}. The tail is drawn widening in a<br>"
                 f"straight line from where the surface stops out to {flare_value} Earth radii, then<br>"
                 "at a constant width. The straight line is our choice; the measurements<br>"
                 "give only its two ends.<br><br>"
                 f"The drawing stops at {observed} Earth radii, which is how far the spacecraft<br>"
                 "went, not where the tail ends.<br><br>"
                 "The tail is drawn round. The real tail is often flattened, in a direction<br>"
                 "set by the solar wind's own magnetic field, which keeps changing. Under<br>"
                 "average conditions, measurements far down the tail find it about as tall<br>"
                 "as it is wide.<br><br>"
                 "Source (standoff): Shue et al. (1998), J. Geophys. Res. 103:17691.<br>"
                 "Source (second fit): Jelinek et al. (2012), J. Geophys. Res. 117:A05208.<br>"
                 "Source (tail width, end of widening): Slavin et al. (1985),<br>"
                 "J. Geophys. Res. 90:10875 -- ISEE-3.<br>"
                 "Source (how far observed): Slavin et al. (1983), Geophys. Res. Lett. 10:973.<br>"
                 "Source (tail shape): Sibeck and Lin (2014), doi:10.1002/2013JA019471;<br>"
                 "Maezawa et al. (1997), Adv. Space Res. 20:949 -- GEOTAIL."]

    magnetosphere_customdata = ['Earth: Magnetosphere']

    traces.append(
        go.Scatter3d(
            x=x, y=y, z=z,
            mode='markers',
            marker=dict(
                size=2.0,
                color='rgb(180, 180, 255)', # Light blue for magnetic field
                opacity=0.2
            ),
            name='Earth: Magnetosphere',
            legendgroup='Earth: Magnetosphere',
            hoverinfo='skip',
            showlegend=True
        )
    )
    # Info marker on the surface, off the Sun line (see
    # _earth_magnetosphere_points). It was the first point of the old shape,
    # the nose, which sits on the Sun direction arrow.
    traces.append(create_info_marker(
        marker_x[0] + center_x, marker_y[0] + center_y, marker_z[0] + center_z,
        'rgb(180, 180, 255)', magnetosphere_text[0], 'Earth: Magnetosphere'
    ))


    # 2. Create and add bow shock
    # L-291: was a typed 15 R_E (textbook) with a comment conceding the
    # measured 11-14. L-305: the midpoint is retired; the store now holds
    # Jelinek et al. (2012) eq. 14 at the declared pressure. See
    # EARTH_BOW_SHOCK_STANDOFF_RADII in constants_new.py for the source.
    bow_shock_standoff = EARTH_BOW_SHOCK_STANDOFF_RADII * EARTH_RADIUS_AU
    bow_shock_width = 25 * EARTH_RADIUS_AU  # legacy flank scale; ignored on conic path
    # Conic-section bow shock via shared builder (planet_visualization_utilities).
    # Module updated: June 2026 with Anthropic's Claude Opus 4.8.
    bow_shock_x, bow_shock_y, bow_shock_z = create_bow_shock_shape(
        bow_shock_standoff, width=bow_shock_width, eccentricity=1.05
    )
    
    # Apply rotation to sunward direction, then offset to center position
    bow_shock_x = np.array(bow_shock_x)
    bow_shock_y = np.array(bow_shock_y)
    bow_shock_z = np.array(bow_shock_z)
    bow_shock_x, bow_shock_y, bow_shock_z = rotate_to_sunward(
        bow_shock_x, bow_shock_y, bow_shock_z,
        center_position=center_position, sun_position=sun_position,
    )
    bow_shock_x = bow_shock_x + center_x
    bow_shock_y = bow_shock_y + center_y
    bow_shock_z = bow_shock_z + center_z
    
    bow_shock_text = ["Earth: Bow Shock<br><br>"
                "Bow Shock: the boundary where the supersonic solar wind first slows<br>"
                f"against Earth's magnetic field, about {_declared('EARTH_BOW_SHOCK_STANDOFF_RADII')} Earth radii upstream on the<br>"
                f"Sun-facing side at a nominal solar wind pressure of {exact_text('EARTH_SOLAR_WIND_PRESSURE_NPA')} nPa.<br><br>"
                "That distance is a model evaluated at that pressure, not something anyone<br>"
                f"measured. Real crossings of the bow shock scatter about the fitted<br>"
                f"surface by {EARTH_BOW_SHOCK_JELINEK_SCATTER_RADII:g} Earth radii, and the shock itself moves in and out as<br>"
                "the pressure changes.<br><br>"
                "The bow shock points towards the Sun along the X-axis. The XY plane is<br>"
                "the ecliptic.<br><br>"
                # L-314, as the magnetopause's sentence above.
                "It is drawn along the line from the Sun to Earth; the real shock's nose<br>"
                "is turned a few degrees toward the direction Earth moves in its orbit,<br>"
                "by an amount that depends on the solar wind's speed.<br><br>"
                "Source (standoff): Jelinek et al. (2012), J. Geophys. Res. 117:A05208, doi:10.1029/2011JA017252."]
    
    bow_shock_customdata = ['Earth: Bow Shock']

    traces.append(
        go.Scatter3d(
            x=bow_shock_x,
            y=bow_shock_y,
            z=bow_shock_z,
            mode='markers',
            marker=dict(
                size=1.5,
                color='rgb(255, 200, 150)',  # Orange-ish color for bow shock
                opacity=0.2
            ),
            name='Earth: Bow Shock',
            legendgroup='Earth: Bow Shock',
            hoverinfo='skip',
            showlegend=True
        )
    )
    # Info marker at first point on bow shock structure
    traces.append(create_info_marker(
        bow_shock_x[0], bow_shock_y[0], bow_shock_z[0],
        'rgb(255, 200, 150)', bow_shock_text[0], 'Earth: Bow Shock'
    ))
    
    # 3. Create and add Van Allen radiation belts
    # L-330 (2026-10-17, Tony's rulings): both belts are drawn curved along
    # dipole field lines, as dots scattered at random, thickest at each
    # belt's measured peak. The dots are placed once, by
    # van_allen_belt_sampler.drawn_van_allen_belts(), from a fixed seed, so
    # every plot and the website (which draws the stored copy,
    # data/drawings/van_allen_belts.json) show the same belts. Until then
    # each belt was evenly spaced flat rings in the equatorial plane
    # (L-322 Stage D, patches D8 and D9).
    belt_colors = ['rgb(255, 100, 100)', 'rgb(100, 200, 255)']
    belt_names = ['Earth: Inner Radiation Belt', 'Earth: Outer Radiation Belt']
    # Source: every figure below interpolates a row in constants_new.py --
    # Source+: EARTH_VAN_ALLEN_INNER_RADII, EARTH_VAN_ALLEN_OUTER_RADII and
    # Source+: the four EARTH_VAN_ALLEN_*_EDGE rows, each carrying its own
    # Source+: citation and access route. The spans were typed here until
    # Source+: 2026-09-14, when L-305 item 7 gave them rows to read.
    # Source+: The kilometres and AU are arithmetic on those rows, not a
    # Source+: second figure: see _km_above_surface() and _au_above_surface().
    # Source+: The field lines: Koskinen and Kilpua (2022), sec. 1.2.1, as
    # Source+: cited in van_allen_belt_sampler.py's docstring.
    # L-322 Stage C2: the band's two ends, from their store rows at their
    # declared counts, for the outer belt's source line below.
    _band_low = _declared('EARTH_VAN_ALLEN_OUTER_BAND_LOW_L')
    _band_high = _declared('EARTH_VAN_ALLEN_OUTER_BAND_HIGH_L')
    _field_lines = ("Source (field lines): Koskinen and Kilpua (2022), "
                    "Physics of Earth's Radiation Belts, sec. 1.2.1.")
    # L-330: Tony's approved words, 2026-10-17
    # (documentation/WORDS_earth_round1_20261017.md, item 1a).
    belt_texts = [
        f"Inner Van Allen Belt: Region of trapped charged particles (mainly protons).<br>"
        "The belt is one continuous region. Its dots follow Earth's magnetic<br>"
        "field lines, which curve from the equator down toward the ground, and<br>"
        f"they are thickest near the measured proton flux peak, {EARTH_VAN_ALLEN_INNER_RADII:g} Earth radii<br>"
        f"from Earth's center, about {_km_above_surface(EARTH_VAN_ALLEN_INNER_RADII, 2):,} km ({_au_above_surface(EARTH_VAN_ALLEN_INNER_RADII, 2)} AU) above the surface<br>"
        "at the equator.<br>"
        f"At the equator the belt spans about {EARTH_VAN_ALLEN_INNER_BELT_INNER_EDGE:g} to {EARTH_VAN_ALLEN_INNER_BELT_OUTER_EDGE:g} Earth radii -- roughly<br>"
        f"{_km_above_surface(EARTH_VAN_ALLEN_INNER_BELT_INNER_EDGE, 2):,} to {_km_above_surface(EARTH_VAN_ALLEN_INNER_BELT_OUTER_EDGE, 1):,} km above the surface (every kilometer figure here<br>"
        "converted from Earth radii).<br>"
        "Drawn by choice: the field lines are those of a magnet at Earth's center<br>"
        "lined up with its spin axis, the daily average of the tilted magnetic<br>"
        "field; the belt stops at the ground; and how the dots thin away from the<br>"
        "peak shows the shape, it is not measured.<br>"
        "Source (peak): Baker et al. (2018), Space Sci. Rev. 214:17, doi:10.1007/s11214-017-0452-7.<br>"
        "Source (extent): Meredith et al. (2014), J. Geophys. Res. Space Physics 119:5328.<br>"
        + _field_lines,
        f"Outer Van Allen Belt: Region of trapped charged particles (mainly electrons).<br>"
        "The belt is one continuous region. Its dots follow Earth's magnetic<br>"
        "field lines, which curve from the equator down toward the ground nearer<br>"
        f"the poles, and they are thickest at L = {exact_text('EARTH_VAN_ALLEN_OUTER_RADII')}, about {_km_above_surface(EARTH_VAN_ALLEN_OUTER_RADII, 2):,} km<br>"
        f"({_au_above_surface(EARTH_VAN_ALLEN_OUTER_RADII, 2)} AU) above the surface at the equator, where L equals<br>"
        "distance from Earth's center in Earth radii.<br>"
        f"At the equator the belt spans about {EARTH_VAN_ALLEN_OUTER_BELT_INNER_EDGE:g} to {EARTH_VAN_ALLEN_OUTER_BELT_OUTER_EDGE:g} Earth radii and moves<br>"
        f"with geomagnetic activity -- roughly {_km_above_surface(EARTH_VAN_ALLEN_OUTER_BELT_INNER_EDGE, 1):,} to {_km_above_surface(EARTH_VAN_ALLEN_OUTER_BELT_OUTER_EDGE, 1):,} km above the<br>"
        "surface (every kilometer figure here converted from Earth radii).<br>"
        "Drawn by choice: the same field lines, magnet and spin axis as the inner<br>"
        "belt; the belt stops at the ground; and how the dots thin away from the<br>"
        "peak shows the shape, it is not measured.<br>"
        "Source (peak): Li et al. (2025), doi:10.1029/2024JA033504 -- most intense across<br>"
        f"the L = {_band_low} to {_band_high} band; the drawn {exact_text('EARTH_VAN_ALLEN_OUTER_RADII')} is our midpoint of it.<br>"
        "Source (extent): Meredith et al. (2014); Li, Tu et al. (2024), doi:10.1029/2023JA032171.<br>"
        + _field_lines,
    ]

    # The dots, in Earth radii in Earth's body frame (z along the spin
    # axis), with each dot's weight from the declared fade. Shading by the
    # weight is a rendering setting: opacity and size rise toward the peak,
    # as in the render Tony approved on 2026-10-17.
    from van_allen_belt_sampler import drawn_van_allen_belts
    belt_dots = drawn_van_allen_belts()
    belt_peaks = [EARTH_VAN_ALLEN_INNER_RADII, EARTH_VAN_ALLEN_OUTER_RADII]
    belt_alpha_low, belt_alpha_high = 0.35, 1.0   # opacity at weight 0 and 1
    belt_size_low, belt_size_high = 1.5, 3.0      # point size at weight 0 and 1

    for i, key in enumerate(('inner', 'outer')):
        dots = belt_dots[key]
        weights = np.array(dots['w'])
        belt_rgb = belt_colors[i].replace('rgb(', '').replace(')', '')
        belt_point_colors = ['rgba(%s, %.3f)' % (
            belt_rgb, belt_alpha_low + (belt_alpha_high - belt_alpha_low) * w)
            for w in weights]
        belt_point_sizes = list(belt_size_low +
                                (belt_size_high - belt_size_low) * weights)

        # L-231 (Tony's ruling, 2026-09-15): around Earth's spin axis, in
        # its equatorial plane, before the centre offset: the spin equator
        # is the daily average of the magnetic one, and the geostationary
        # ring is drawn in the same plane. Same call Saturn's belts use.
        belt_x, belt_y, belt_z = orient_to_planet_pole(
            np.array(dots['x']) * EARTH_RADIUS_AU,
            np.array(dots['y']) * EARTH_RADIUS_AU,
            np.array(dots['z']) * EARTH_RADIUS_AU, 'Earth')
        belt_x = np.array(belt_x) + center_x
        belt_y = np.array(belt_y) + center_y
        belt_z = np.array(belt_z) + center_z

        belt_text = [f"{belt_names[i]}<br><br>{belt_texts[i]}"]

        traces.append(
            go.Scatter3d(
                x=belt_x,
                y=belt_y,
                z=belt_z,
                mode='markers',
                marker=dict(
                    # One colour and one size per dot, from its weight.
                    size=belt_point_sizes,
                    color=belt_point_colors,
                ),
                name=belt_names[i],
                legendgroup=belt_names[i],
                hoverinfo='skip',
                showlegend=True
            )
        )
        # Info marker for this belt, at its peak on the equator. Per-belt
        # border per two-standards (May 28, 2026): white on the inner
        # reddish belt, red on the outer blue belt.
        mx, my, mz = orient_to_planet_pole(
            np.array([belt_peaks[i] * EARTH_RADIUS_AU]), np.array([0.0]),
            np.array([0.0]), 'Earth')
        traces.append(create_info_marker(
            float(np.asarray(mx)[0]) + center_x,
            float(np.asarray(my)[0]) + center_y,
            float(np.asarray(mz)[0]) + center_z,
            belt_colors[i], belt_text[0], belt_names[i],
            border_color='white' if i == 0 else 'red'
        ))

    return traces

def create_earth_exosphere_shell(center_position=(0, 0, 0)):
    """Earth's hydrogen exosphere, the geocorona, as dots that thin out.

    L-410 (Tony's rulings of 2026-10-17): the dots are the stored drawing
    earth_exosphere_sampler.drawn_exosphere() places, from
    EARTH_EXOSPHERE_H_FIT_INNER_RADII to EARTH_GEOCORONA_RADII, in Earth
    radii in Earth's body frame; scaled by EARTH_RADIUS_AU, turned to
    Earth's pole like the belts (the drawing is round, so the turn
    changes nothing a visitor sees), and shaded by each dot's weight.
    The website draws the same dots from data/drawings/earth_exosphere.json.
    One info marker, at the detection floor over the north pole, where
    the sphere shell's sat until 2026-10-17.
    """
    from earth_exosphere_sampler import drawn_exosphere
    center_x, center_y, center_z = center_position
    dots = drawn_exosphere()
    weights = np.array(dots['w'])
    # Shading by the weight is a rendering setting, as for the belts:
    # opacity and size rise toward the dense inner end.
    alpha_low, alpha_high = 0.25, 0.9      # opacity at weight 0 and 1
    size_low, size_high = 1.5, 3.0         # point size at weight 0 and 1
    rgb = '200, 200, 255'
    point_colors = ['rgba(%s, %.3f)' % (rgb, alpha_low +
                                         (alpha_high - alpha_low) * w)
                    for w in weights]
    point_sizes = list(size_low + (size_high - size_low) * weights)
    ex, ey, ez = orient_to_planet_pole(
        np.array(dots['x']) * EARTH_RADIUS_AU,
        np.array(dots['y']) * EARTH_RADIUS_AU,
        np.array(dots['z']) * EARTH_RADIUS_AU, 'Earth')
    name = 'Earth: Exosphere (Geocorona)'
    traces = [go.Scatter3d(
        x=np.array(ex) + center_x, y=np.array(ey) + center_y,
        z=np.array(ez) + center_z,
        mode='markers',
        marker=dict(size=point_sizes, color=point_colors),
        name=name, legendgroup=name, hoverinfo='skip', showlegend=True,
    )]
    r_info = EARTH_GEOCORONA_RADII * EARTH_RADIUS_AU * 1.05
    mx, my, mz = orient_to_planet_pole(np.array([0.0]), np.array([0.0]),
                                       np.array([r_info]), 'Earth')
    traces.append(create_info_marker(
        float(np.asarray(mx)[0]) + center_x,
        float(np.asarray(my)[0]) + center_y,
        float(np.asarray(mz)[0]) + center_z,
        'rgb(200, 200, 255)', earth_geocorona_info.replace('\n', '<br>'),
        name))
    return traces

# Source: every figure below is read from its row in constants_new.py,
# Source+: where each carries its citation: ESA, "Types of orbits" (2020),
# Source+: and IADC-02-01 Revision 2 (2020) for the two edges; the periods
# Source+: are worked out from them and IERS GM_E.
# Source+: The residents' heights: ESA, "ISS: International Space
# Source+: Station"; NASA, "Hubble Space Telescope -- An Overview". The
# Source+: counts: ESA Space Environment Statistics (14 October 2026) and
# Source+: Jonathan's Space Report (15 October 2026); Starlink's height:
# Source+: NASA Orbital Debris Quarterly News 29(3), September 2025.
# L-455 (2026-10-18): the residents' heights and the counts are read
# from their rows, each read today from an open page; they were typed,
# under a stamp, from sources nobody here had read. The six minutes
# across the sky are gone: no source was found. The periods are worked
# out from the edges' rows (Kepler's third law).
# L-452 (2026-10-17): the altitudes read from the same rows as the hover
# below, so the checkbox tooltip cannot keep an edge the store has moved
# (it said "roughly 200 km" after the lower edge became ESA's row).
earth_leo_shell_info = (
            f"Low Earth Orbit (LEO) is the region from {row_text('EARTH_LEO_LOWER_ALTITUDE_KM')} km to {exact_text('EARTH_LEO_UPPER_ALTITUDE_KM', grouping=True)} km altitude\n"
            f"({EARTH_LEO_INNER_RADII:.2f} to {EARTH_LEO_OUTER_RADII:.2f} Earth radii), where satellites orbit at all inclinations.\n\n"
            "Unlike geostationary orbit, LEO satellites travel at all angles relative to the equator --\n"
            "forming a true shell around Earth rather than a ring. A LEO satellite completes\n"
            f"one orbit in about {row_text('EARTH_LEO_INNER_PERIOD_MIN')} to {row_text('EARTH_LEO_OUTER_PERIOD_MIN')} minutes.\n\n"
            "Notable LEO residents:\n"
            f"  * the International Space Station, {row_text('ISS_ALTITUDE_LOW_KM')} to {row_text('ISS_ALTITUDE_HIGH_KM')} km up, inclined {row_text('ISS_INCLINATION_DEG')} deg\n"
            f"  * the Hubble Space Telescope, about {row_text('HUBBLE_ALTITUDE_KM')} km up\n"
            f"  * Starlink, {row_text('STARLINK_WORKING_COUNT', grouping=True)} satellites working, most near {row_text('STARLINK_PEAK_ALTITUDE_KM')} km\n"
            "  * most Earth observation and weather satellites\n\n"
            f"About {row_text('SATELLITES_FUNCTIONING_COUNT', grouping=True)} satellites are still working in all orbits, and\n"
            f"{row_text('LEO_OBJECTS_TRACKED_COUNT', grouping=True)} objects are tracked and catalogued in low Earth orbit. (Counts: ESA,\n"
            "Space Environment Statistics, 14 October 2026; Starlink: J. McDowell,\n"
            "Jonathan's Space Report, 15 October 2026; its height: NASA Orbital Debris\n"
            "Quarterly News, September 2025.)\n\n"
            "The bright moving 'stars' visible at dusk and dawn are LEO objects --\n"
            "most commonly Starlink trains. GEO satellites, much farther out, are too faint\n"
            "and too slow to see with the naked eye."
)

def create_earth_leo_shell(center_position=(0, 0, 0)):
    """
    Creates a representation of Earth's Low Earth Orbit (LEO) shell.

    LEO spans the rows EARTH_LEO_LOWER_ALTITUDE_KM (ESA, the lowest height
    satellites fly) to EARTH_LEO_UPPER_ALTITUDE_KM (IADC) above the surface.
    Unlike GEO, LEO objects orbit at all inclinations -- forming a true
    spherical shell. Points are spread evenly across the full sphere and
    evenly in height between the two edges (L-455, 2026-10-18: the cluster
    at a typed Starlink height, a radius the mean Earth radius plus 550 km
    with a 150 km spread and a 60/40 mix, all chosen by eye, is gone).

    The contrast with the GEO ring is the whole point: LEO is what you
    see in the sky; GEO is invisible but controls global communications.
    """
    import numpy as np
    import plotly.graph_objs as go
    from planet_visualization_utilities import EARTH_RADIUS_AU

    center_x, center_y, center_z = center_position

    # L-178: converted directly via KM_PER_AU. The former local
    # EARTH_RADIUS_KM = 6371.0 (volumetric mean) was a shadow constant, and
    # dividing it into the equatorial-based EARTH_RADIUS_AU (6,378.137 km)
    # introduced a +0.112% error in every altitude band below.
    AU_PER_KM = 1.0 / KM_PER_AU

    # LEO altitude bands in km
    # L-291: were typed 6571 / 8371, which is the 6371 km MEAN radius plus
    # the altitude -- a shadow of the wrong radius. The store derives
    # both from the equatorial radius this shell is drawn against.
    LEO_LOW_KM  = EARTH_LEO_INNER_KM    # EARTH_LEO_LOWER_ALTITUDE_KM up
    LEO_HIGH_KM = EARTH_LEO_OUTER_KM    # EARTH_LEO_UPPER_ALTITUDE_KM up

    np.random.seed(7)      # Deterministic scatter

    # Main LEO shell: 300 points uniformly distributed across sphere
    n_main = 300
    # Uniform sphere distribution using spherical coordinates
    phi_main = np.random.uniform(0, 2 * np.pi, n_main)
    cos_theta_main = np.random.uniform(-1, 1, n_main)   # cos(theta) uniform -> uniform on sphere
    theta_main = np.arccos(cos_theta_main)

    # Radii drawn evenly across the band between the two edges' rows.
    radii_km = np.random.uniform(LEO_LOW_KM, LEO_HIGH_KM, n_main)
    radii_au = radii_km * AU_PER_KM

    x = radii_au * np.sin(theta_main) * np.cos(phi_main) + center_x
    y = radii_au * np.sin(theta_main) * np.sin(phi_main) + center_y
    z = radii_au * np.cos(theta_main) + center_z

    # Source: every figure below is read from its row in constants_new.py,
    # Source+: where each carries its citation (L-455, 2026-10-18), and
    # Source+: the hover's last lines name them.
    hover_text = (
        "Earth: Low Earth Orbit (LEO)<br><br>"
        "Low Earth Orbit (LEO)<br>"
        f"Altitude range: {row_text('EARTH_LEO_LOWER_ALTITUDE_KM', grouping=True)} km to {exact_text('EARTH_LEO_UPPER_ALTITUDE_KM', grouping=True)} km above surface<br>"
        f"Radius: {row_text('EARTH_LEO_INNER_KM', grouping=True)} km to {EARTH_LEO_OUTER_KM:,.0f} km from Earth's center "
        f"({EARTH_LEO_INNER_RADII:.2f} to {EARTH_LEO_OUTER_RADII:.2f} Earth radii)<br><br>"
        "LEO satellites orbit at all inclinations -- forming a true shell, not a ring.<br>"
        f"One orbit takes about {row_text('EARTH_LEO_INNER_PERIOD_MIN')} to {row_text('EARTH_LEO_OUTER_PERIOD_MIN')} minutes.<br><br>"
        "The bright moving points visible at dusk and dawn are LEO objects.<br>"
        f"The International Space Station flies {row_text('ISS_ALTITUDE_LOW_KM')} to {row_text('ISS_ALTITUDE_HIGH_KM')} km up, inclined {row_text('ISS_INCLINATION_DEG')} deg;<br>"
        f"the Hubble Space Telescope about {row_text('HUBBLE_ALTITUDE_KM')} km up; Starlink has {row_text('STARLINK_WORKING_COUNT', grouping=True)} satellites working,<br>"
        f"most near {row_text('STARLINK_PEAK_ALTITUDE_KM')} km.<br>"
        f"<b>Satellites still working, all orbits:</b> about {row_text('SATELLITES_FUNCTIONING_COUNT', grouping=True)}<br>"
        f"<b>Objects tracked and catalogued in low Earth orbit:</b> {row_text('LEO_OBJECTS_TRACKED_COUNT', grouping=True)}<br><br>"
        f"Compare with the Geostationary Belt (GEO) at {EARTH_GEOSTATIONARY_RADIUS_KM:,.0f} km from Earth's center, much farther out,<br>"
        "invisible to the naked eye, but controlling global communications.<br><br>"
        # L-330 round 1 (Tony, 2026-10-17, option A): the lower edge is
        # ESA's. The upper edge's revision was "Rev. 3 (2021)" here; the
        # document read is Revision 2 of March 2020 (fixed in passing).
        "Source (upper edge): IADC Space Debris Mitigation Guidelines, IADC-02-01 Revision 2<br>"
        "(2020), sec. 3.3.2.<br>"
        "Source (lower edge): ESA, \"Types of orbits\" (2020) -- satellites generally do not fly<br>"
        f"below {row_text('EARTH_LEO_LOWER_ALTITUDE_KM')} km, because of Earth's atmosphere.<br>"
        "Periods: a circular orbit at each edge, by Kepler's third law with Earth's<br>"
        "gravitational constant from the IERS Conventions (2010).<br>"
        "Residents: ESA, \"ISS: International Space Station\"; NASA, \"Hubble Space Telescope --<br>"
        "An Overview\"; Starlink's height: NASA Orbital Debris Quarterly News, September 2025.<br>"
        "Counts: ESA, Space Environment Statistics, 14 October 2026; Starlink: J. McDowell,<br>"
        "Jonathan's Space Report, 15 October 2026."
    )

    traces = [
        go.Scatter3d(
            x=x, y=y, z=z,
            mode='markers',
            # L-330 round 1 (Tony's look, 2026-10-17, option A): full
            # opacity and size 2.5, so the dots show against the inner
            # belt's, which reach size 3 and full opacity at its peak and
            # fill the same heights. Was size 1.5 at 35%. A rendering
            # setting; the warm white keeps its meaning.
            marker=dict(
                size=2.5,
                color='rgb(255, 248, 220)',   # Warm white -- visible satellites
                opacity=1.0,
                symbol='circle',
            ),
            name='Earth: Low Earth Orbit (LEO)',
            legendgroup='Earth: Low Earth Orbit (LEO)',
            hoverinfo='skip',
            showlegend=True,
        )
    ]
    # Info marker at LEO outer extent on the north pole
    r_info = np.max(z) - center_z  # LEO outer extent above center
    traces.append(create_info_marker(
        center_x, center_y, center_z + r_info,
        'rgb(255, 248, 220)', hover_text, 'Earth: Low Earth Orbit (LEO)'
    ))

    return traces

earth_geostationary_belt_info = (
            "The geostationary belt (GEO) is a ring of orbital space at 42,164 km from Earth's center\n"
            "(35,786 km altitude), where satellites orbit at exactly Earth's rotation rate\n"
            "and appear stationary over a fixed point on the equator.\n\n"
            "Approximately 550 active geostationary satellites currently occupy this belt --\n"
            "carrying TV broadcasts, weather imagery, GPS augmentation, and communications\n"
            "for roughly half the world's population.\n\n"
            "On April 13, 2029, asteroid Apophis will pass Earth at 38,013 km -- roughly 4,150 km\n"
            "INSIDE this belt. The closest operational satellites will be about 4,000 km away\n"
            "as it passes through. No impact risk to satellites is expected, but the flyby\n"
            "will be detectable from geostationary platforms as it transits the sky."
)

def create_earth_geostationary_belt_shell(center_position=(0, 0, 0)):
    """
    Creates a representation of Earth's geostationary satellite belt at 42,164 km.

    The belt is rendered as a sparse ring of discrete points -- evoking the real
    population of ~550 active satellites -- rather than a continuous torus.
    Subtle scatter in radius and inclination suggests the slight orbital variations
    of real satellites (station-keeping keeps them within +/-0.1 deg of the equator
    and within a few hundred km in radius).

    Physics:
        GEO radius:  42,164 km = 6.62 Earth radii
        GEO altitude: 35,786 km above the surface
        Apophis 2029: 38,013 km -- 4,151 km INSIDE this belt
    """
    import numpy as np
    import plotly.graph_objs as go
    from planet_visualization_utilities import EARTH_RADIUS_AU

    center_x, center_y, center_z = center_position

    # Geostationary orbit radius in AU
    GEO_RADIUS_KM = EARTH_GEOSTATIONARY_RADIUS_KM   # L-291: derived in the store from GM and rotation rate
    # L-178: converted directly via KM_PER_AU. The former local
    # EARTH_RADIUS_KM = 6371.0 (volumetric mean) was a shadow constant, and
    # dividing into the equatorial-based EARTH_RADIUS_AU drew the belt
    # ~47 km too high (+0.112%).
    geo_radius_au = GEO_RADIUS_KM / KM_PER_AU

    # Satellite scatter parameters
    # Real GEO satellites are station-kept within ~0.1 deg latitude and
    # a few hundred km in radius. We exaggerate slightly for visual clarity.
    n_satellites = 240          # ~240 points suggest a populated but sparse belt
    np.random.seed(42)          # Deterministic scatter for reproducibility

    # Azimuthal positions -- slightly irregular spacing (not perfectly even)
    # to avoid looking like a simple ring
    base_angles = np.linspace(0, 2 * np.pi, n_satellites, endpoint=False)
    angle_jitter = np.random.uniform(-0.008, 0.008, n_satellites)  # Small jitter
    angles = base_angles + angle_jitter

    # Radial scatter: +/- 0.0002 EARTH RADII (~1.3 km), not AU. Real GEO
    # station-keeping bands run to tens of km; widening this is a Mode 5
    # call, so the value is unchanged and only the comment is corrected.
    radial_scatter = np.random.uniform(-0.0002, 0.0002, n_satellites) * EARTH_RADIUS_AU
    radii = geo_radius_au + radial_scatter

    # z scatter: slight inclination variation (real GEO sats drift +/-0.1 deg in lat)
    # We exaggerate to +/-0.05 Earth radii for visibility
    z_scatter = np.random.uniform(-0.05, 0.05, n_satellites) * EARTH_RADIUS_AU

    x = radii * np.cos(angles) + center_x
    y = radii * np.sin(angles) + center_y
    z = z_scatter + center_z

    # Source: ITU, UCS Satellite Database, JPL CAD API (Apophis)
    # Verified: April 2026 via Gemini fact-check
    hover_text = (
        "Earth: Geostationary Belt (GEO)<br><br>"
        "Geostationary Belt (GEO)<br>"
        f"Altitude: {EARTH_GEOSTATIONARY_RADIUS_KM - EARTH_EQUATORIAL_RADIUS_KM:,.0f} km / "
        f"{(EARTH_GEOSTATIONARY_RADIUS_KM - EARTH_EQUATORIAL_RADIUS_KM) / KM_PER_AU:.6f} AU above surface<br>"
        f"Radius: {EARTH_GEOSTATIONARY_RADIUS_KM:,.0f} km / {EARTH_GEOSTATIONARY_RADIUS_KM / KM_PER_AU:.6f} AU "
        f"from Earth's center ({EARTH_GEOSTATIONARY_RADII:.2f} Earth radii)<br><br>"
        "Each point represents a region of this belt populated by active satellites.<br>"
        "Approximately 550 active geostationary satellites carry TV broadcasts,<br>"
        "weather imagery, communications, and GPS augmentation for half the world.<br><br>"
        "<b>Apophis 2029:</b> On April 13, 2029, Apophis passes at 38,013 km --<br>"
        "roughly 4,150 km INSIDE this belt. It will transit the sky as seen<br>"
        "from geostationary platforms and be visible to the naked eye from Earth.<br><br>"
        "Source: ITU, UCS Satellite Database, JPL CAD API"
    )

    traces = [
        go.Scatter3d(
            x=x, y=y, z=z,
            mode='markers',
            marker=dict(
                size=2.0,
                color='rgb(220, 220, 255)',   # Cool silver-white -- human infrastructure
                opacity=0.55,
                symbol='circle',
            ),
            name='Earth: Geostationary Belt (GEO)',
            legendgroup='Earth: Geostationary Belt (GEO)',
            hoverinfo='skip',
            showlegend=True,
        )
    ]
    # Info marker on GEO ring at phi=0
    traces.append(create_info_marker(
        center_x + geo_radius_au, center_y, center_z,
        'rgb(220, 220, 255)', hover_text, 'Earth: Geostationary Belt (GEO)'
    ))

    return traces

# Source: NASA Solar System Dynamics
# Verified: April 2026 via Gemini fact-check
earth_hill_sphere_info = (
            f"Earth's Hill Sphere (extends to about {EARTH_HILL_SPHERE_RADII:.0f} Earth radii or about {EARTH_HILL_SPHERE_KM / 1e6:.1f} million km)."
)

def create_earth_hill_sphere_shell(center_position=(0, 0, 0)):
    """Creates Earth's Hill sphere.

    DEAD CODE (L-254, 2026-08-26). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Hill sphere radius in Earth radii
    radius_fraction = EARTH_HILL_SPHERE_RADII  # L-291: derived in the store from the two GMs
    
    # Calculate radius in AU
    radius_au = radius_fraction * EARTH_RADIUS_AU
    
    # Create sphere points with fewer points for memory efficiency
    n_points = 30  # Reduced for large spheres
    x, y, z = create_sphere_points(radius_au, n_points=n_points)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    # Create hover text
    hover_text = (f"Earth's Hill Sphere (extends to about {EARTH_HILL_SPHERE_RADII:.0f} Earth radii or about {EARTH_HILL_SPHERE_KM / 1e6:.1f} million km)<br><br>"
                "The Hill sphere is the region around a body where its own gravity is the dominant force in attracting satellites. For <br>" 
                "a planet orbiting a star, it's the region where the planet's gravity is stronger than the star's tidal forces.<br><br>" 
                "The Hill Sphere radius can be described in words as follows: it is equal to the planet's average distance from the <br>" 
                "Sun (its orbital semi-major axis) multiplied by the cube root of the ratio between the planet's mass and three times <br>" 
                "the Sun's mass. In other words, you take how far the planet orbits out from the Sun, then scale that distance by the <br>" 
                "cube root of (planet mass / [3 x solar mass]) to find the boundary within which the planet's gravity dominates over the Sun's."                  
                )
    
    # Create the trace
    traces = [
        go.Scatter3d(
            x=x,
            y=y,
            z=z,
            mode='markers',
            marker=dict(
                size=1.0,
                color='rgb(0, 255, 0)',  # Green for Hill sphere
                opacity=0.25
            ),
            name='Earth: Hill Sphere',
            legendgroup='Earth: Hill Sphere',
            hoverinfo='skip',
            showlegend=True
        )
    ]
    r_info = radius_au * 1.05
    # Phase 1 re-pipe (May 28, 2026): factory-routed for centralized styling.
    traces.append(create_info_marker(
        center_x, center_y, center_z + r_info,
        'rgb(0, 255, 0)',
        f"Earth: Hill Sphere<br><br>{hover_text}",
        'Earth: Hill Sphere'
    ))
    
    return traces

