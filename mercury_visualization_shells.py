"""
mercury_visualization_shells.py - Mercury interior, exosphere, and unique feature traces.

Custom geometry for the sodium exosphere tail (anti-sunward) and
magnetosphere (compressed by solar wind). Sphere shells (inner core,
outer core, mantle, crust, exosphere, Hill sphere) are now handled by
build_sphere_shell() in orrery_rendering.py via configs in shell_configs.py.
The _info strings remain here for GUI tooltip consumption via globals().

Mercury's core is proportionally the largest of any planet (~85% of its radius).

Consumed by: planet_visualization.py (dispatch loop via CUSTOM_SHELLS lazy import),
             palomas_orrery.py (_info strings via globals() for build_shell_checkboxes)

Role: rendering/shells
Domain: orrery

Module updated: May 2026 with Anthropic's Claude Opus 4.7
    D3.1 sweep (May 2026): hovertext/legendgroup consolidation.
    April 17, 2026: provenance audit source citations added, Gemini fact-check applied.
    Sodium tail decimal error corrected (2.4 Mkm -> 24 Mkm).
    Provenance audit identified by Anthropic's Claude Opus 4.7
Module updated: October 27, 2026 with Anthropic's Claude Opus 5.5 (L-492:
    the stale "set manual scale" and "MB per frame" sentences removed
    from the hover and info text; the opening view frames every shell).
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    the surfaces: mercury_crust_info is the approved words of
    documentation/WORDS_L558_surfaces_rewrite_20261214.md in three parts,
    every figure printed from its row; the hover and the checkbox
    tooltip both show it.)
Module updated: December 19, 2026 with Anthropic's Claude Opus 5.5 (L-597,
    after Tony's phone look: the short box's sentence numbers, short= beside mercury_crust_info)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-600:
    a comma in the surface's radius.)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-610:
a source for every sentence of the crust's box, MERCURY_CRUST_SOURCES).
Module updated: December 25, 2026 with Anthropic's Claude Opus 5.6 (L-529 and
    L-177, BepiColombo's build, the orrery's half: the sodium tail widens with
    distance by its two measured widths, Tony's choice 2, and its words and
    the Hill sphere's are the approved ones in three parts, each sentence
    once, in MERCURY_SODIUM_TAIL_WORDS and MERCURY_HILL_SPHERE_WORDS, which
    encounter_words.py also reads; the Hill sphere's largest size is a dashed
    circle on a checkbox of its own, create_mercury_hill_sphere_largest.)
"""
import numpy as np
import math
import plotly.graph_objs as go
from orrery_rendering import create_info_marker, rotate_to_sunward
from planet_visualization_utilities import (MERCURY_RADIUS_AU, KM_PER_AU, create_magnetosphere_shape, create_bow_shock_shape)
# L-558 (2026-12-16): the surface words print their figures from the store.
from planet_visualization_utilities import (box_from_table, give_or_take,
                                            surface_box)
from constants_rows import figures_of, row_text
# L-529 (2026-12-25): the sodium tail and the Hill sphere, drawn from rows.
import constants_new
from constants_new import (
    MERCURY_HILL_SPHERE_LARGEST_KM,
    MERCURY_SODIUM_TAIL_LONGEST_KM,
    MERCURY_SODIUM_TAIL_SIDE_KM,
    MERCURY_SODIUM_TAIL_WIDTH_AT_KM,
    MERCURY_SODIUM_TAIL_WIDTH_KM,
)


# ============================================================
# GUI tooltip strings (_info)
# ============================================================
# These are consumed by palomas_orrery.py via globals() for
# build_shell_checkboxes() tooltip wiring. They remain here
# until Phase D migrates tooltips to shell_configs.py.

mercury_inner_core_info = (
            "Inner Core: Mercury has a very large metallic core, unlike Earth's which is proportionally smaller.\n" 
            "Evidence suggests that Mercury has a solid inner core, similar to Earth's. It is estimated to be about \n" 
            "1,000 kilometers thick based on Messenger findings (2019)."
)

# Source: Hauck et al. 2013, JGR Planets 118:1204 -- Mercury core radius
# Source+: 2020 +/- 30 km (MESSENGER gravity and spin state). Used for visualization.
# Cross-checked: GPT 2026-08-03 -- Hauck et al. 2013 (batch1_blind_source_lookup_gpt.md)
# Cross-checked: Gemini 2026-08-03 -- Hauck et al. 2013 (batch1_tier2_cross_check_gemini.md)
mercury_outer_core_info = (
            "Outer Core: Surrounding the solid inner core is a liquid metallic outer core. The movement of this molten iron \n" 
            "is thought to be the source of Mercury's weak magnetic field. Core radius approximately 2020 km."
)

# Removed: the mantle diamond-layer claim ("might even contain a layer of
#          diamonds, formed from ancient carbon-rich material under immense
#          pressure"). Same unsourced assertion Batch 1 removed from the crust
#          (see the Removed note below): mis-parsed author name, wrong mechanism,
#          wrong location. Removed rather than re-cited.
mercury_mantle_info = (
            "Mantle: Surrounding the core is a rocky mantle. The mantle is significantly thinner than \n" 
            "Earth's, estimated to be only about 331 kilometers thick."
)

# L-558 (2026-12-16): Mercury's surface words, as Tony approved them
# (documentation/WORDS_L558_surfaces_rewrite_20261214.md, rows ME-1a to ME-5c, in
# that file's order), every figure printed from its row in constants_new.py.
# One store: the checkbox tooltip shows this text, and SHELL_CONFIGS'
# hover is made from it. The words it replaces, and their citations and
# cross-checks, went with them (Sori 2018's 26 km is Held 1 there).
# The box's sources, as data a panel can read (surface_box, source_problems):
# a source for every sentence (L-610, Dec 24, 2026).
MERCURY_CRUST_SOURCES = [
    {'text': 'NASA, "Mercury: Facts"',
     'url': 'https://science.nasa.gov/mercury/facts/',
     'see': (1, 3, 4)},
    {'text': 'NASA Photojournal PIA12083, "Mapping Mercury\'s Crust", 2009',
     'url': 'https://science.nasa.gov/photojournal/mapping-mercurys-crust/',
     'see': (5, 6)},
    {'row': 'MERCURY_RADIUS_KM', 'measure': (1, 2, 3)},
    {'row': 'MERCURY_CRUST_THICKNESS_PADOVAN_KM', 'infer': (3, 4, 5)},
    {'row': 'MERCURY_CRUST_THICKNESS_BEUTHE_DEFAULT_KM', 'infer': (1, 2, 6)},
    {'text': 'European Space Agency, "Science with BepiColombo"',
     'url': 'https://sci.esa.int/web/bepicolombo/-/59928-science-with-'
            'bepicolombo',
     'infer': (7, 8)},
]
mercury_crust_info = surface_box(
    see=[
        "Mercury has a central core, a rocky mantle and a solid crust.",
        "This ball shows the crust.",
        "Mercury's surface is scarred by many impact craters.",
        "It resembles the surface of Earth's Moon.",
        "Smooth plains are widespread.",
        "Many large areas of smooth plains show signs that volcanoes made them.",
    ],
    measure=[
        f"This ball is drawn at Mercury's mean radius: "
        f"{row_text('MERCURY_RADIUS_KM', grouping=True)} km, give or take "
        f"{give_or_take('MERCURY_RADIUS_KM')} km.",
        "The data from the MESSENGER spacecraft use this radius.",
        "The choice follows a 2015 analysis of laser altimeter and radio "
        "measurements.",
    ],
    infer=[
        "Over Mercury's first billion years, melting in its mantle and "
        "volcanoes at its surface produced crust.",
        "What this crust is made of varies from place to place.",
        f"A 2015 study worked out the average thickness of Mercury's crust "
        f"as {row_text('MERCURY_CRUST_THICKNESS_PADOVAN_KM')} km, give or "
        f"take {give_or_take('MERCURY_CRUST_THICKNESS_PADOVAN_KM')} km.",
        "The study used the MESSENGER spacecraft's measurements of "
        "Mercury's gravity and of the height of its ground.",
        "Its calculation covers the northern half of the planet.",
        f"A 2020 study took the average thickness as "
        f"{row_text('MERCURY_CRUST_THICKNESS_BEUTHE_DEFAULT_KM')} km, and "
        f"also worked with {row_text('MERCURY_CRUST_THICKNESS_BEUTHE_THIN_KM')}"
        f" km and {row_text('MERCURY_CRUST_THICKNESS_BEUTHE_THICK_KM')} km.",
        "The BepiColombo mission asks whether Mercury is geologically "
        "active today.",
        "It also asks whether Mercury is volcanically active.",
    ],
    sources=MERCURY_CRUST_SOURCES,
    shows={'see': (2,)},
    # L-597 (Dec 19, 2026): the short box, as sentence numbers of the
    # parts above, counted from 1; the website's box shows only these,
    # its i panel every sentence. Tony's approval of the drafts, Dec 19
    # (21:32 and 21:51; the words stay here, never a second copy).
    short={'infer': (1, 2, 3, 5, 7)},
)

# Source: NASA MESSENGER; NASA Mercury Fact Sheet
# Cross-checked: Claude 2026-08-03 -- NASA Mercury Fact Sheet (worksheet_claude_batch1_tier2.md)
# Cross-checked: GPT 2026-08-03 -- NASA Mercury Fact Sheet (batch1_tier2_cross_check_gpt.md)
mercury_atmosphere_info = (
            "Exosphere: Unlike Earth's substantial atmosphere, Mercury has an extremely thin exosphere. This exosphere is not \n" 
            "dense enough to trap heat or offer significant protection from space. It is composed mostly of oxygen, sodium, \n" 
            "hydrogen, helium, and potassium atoms that have been blasted off the surface by the solar wind and micrometeoroid impacts."
)


# ============================================================
# Custom geometry functions (live -- called via CUSTOM_SHELLS lazy import)
# ============================================================

# L-529 (2026-12-25): the sodium tail's words, as Tony approved them
# (documentation/WORDS_L529_approved_set_20261225.md). Each sentence is
# written once, here, by a short name. The orrery's box below and
# BepiColombo's story (encounter_words.py) both take theirs from this table,
# so a word is changed in one place.
def _million_km(name):
    """A length row in millions of km, at the figures its row gives it.
    Worked from the number and not from row_text's text, because the
    website's tools/surface_words.py runs this module with row_text swapped
    for a marker."""
    return '%.*g' % (figures_of(name), getattr(constants_new, name) / 1.0e6)


MERCURY_SODIUM_TAIL_WORDS = {
    'comet_like': "Mercury has a long, comet-like tail of sodium atoms.",
    'orange': "Sunlight makes them glow orange, like a sodium street light.",
    'filter': "The tail shows in long exposures taken through a filter for "
              "sodium's light.",
    'length_2007':
        f"In 2007 astronomers followed it for nearly "
        f"{row_text('MERCURY_SODIUM_TAIL_LONGEST_RADII', grouping=True)} "
        f"times Mercury's radius, about "
        f"{_million_km('MERCURY_SODIUM_TAIL_LONGEST_KM')} million km.",
    'drawn_length': "The tail is drawn here at that length.",
    'length_2008':
        f"Its length changes. In January 2008 none was seen past "
        f"{row_text('MERCURY_SODIUM_TAIL_2008_LIMIT_RADII')} times Mercury's "
        f"radius, about "
        f"{row_text('MERCURY_SODIUM_TAIL_2008_LIMIT_KM', grouping=True)} km.",
    'width_near':
        f"In 2000 and 2002, about "
        f"{row_text('MERCURY_SODIUM_TAIL_WIDTH_AT_KM', grouping=True)} km "
        f"behind Mercury, the bright part of the tail was about "
        f"{row_text('MERCURY_SODIUM_TAIL_WIDTH_KM', grouping=True)} km "
        f"across.",
    'width_far':
        f"In 2007, farther out, the tail's faint sides reached about "
        f"{row_text('MERCURY_SODIUM_TAIL_SIDE_KM', grouping=True)} km from "
        f"its middle.",
    'width_drawn': "The shape drawn between these two measurements is our "
                   "choice.",
    'pressure': "Sunlight pushes the atoms away from the Sun. This push is "
                "called solar radiation pressure.",
    'push_changes': "Over Mercury's year the push on sodium changes by more "
                    "than 10 times.",
    'push_when': "The push is strongest about 10 days before Mercury is "
                 "closest to the Sun, and about 11 days after.",
    'escape': "In computer models, more sodium escapes while Mercury is "
              "moving away from the Sun.",
    'vanish': "Whether the tail vanishes or only fades when Mercury is "
              "closest to the Sun is not known.",
    'freed': "Sunlight and the impacts of tiny meteoroids both free sodium "
             "from the surface. How much each one matters is not settled.",
    'mio': "Japan's orbiter, Mio, carries an instrument made to image this "
           "sodium, the tail included.",
}

# The sources, each once, by the short names the words file uses. A paper
# whose figure is a row is named by the row, whose own "# Source:" is read.
MERCURY_TAIL_SOURCE = {
    'ESA': {'text': 'European Space Agency, "MSASI"',
            'url': 'https://www.cosmos.esa.int/web/bepicolombo/msasi'},
    'BU': {'text': 'Boston University, February 2008, the release on '
                   'Mercury\'s sodium tail, the Internet Archive\'s copy',
           'url': 'https://web.archive.org/web/20130928055044/http://'
                  'www.eurekalert.org/pub_releases/2008-02/bu-bua020508.php'},
    'APOD': {'text': 'NASA, Astronomy Picture of the Day, "Mercury\'s Sodium '
                     'Tail", July 8, 2020',
             'url': 'https://science.nasa.gov/apod/?date=200708'},
    'B2008': {'row': 'MERCURY_SODIUM_TAIL_LONGEST_RADII'},
    'S2010': {'row': 'MERCURY_SODIUM_TAIL_2008_LIMIT_RADII'},
    'P2002': {'row': 'MERCURY_SODIUM_TAIL_WIDTH_KM'},
    'B2025': {'text': 'Burger and others (2025), "Seasonal Effects of the '
                      'Changing Photon Scattering Rates on Mercury\'s '
                      'Exospheric Structure", sections 2.2.1 and 4',
              'url': 'https://iopscience.iop.org/article/10.3847/PSJ/ae1579'},
    'S2012': {'text': 'Schmidt and others (2012), "Escape rates and '
                      'variability constraints for high-energy sodium '
                      'sources at Mercury"',
              'url': 'https://doi.org/10.1029/2011JA017217'},
    'M2020': {'text': 'Milillo and others (2020), "Investigating Mercury\'s '
                      'Environment with the Two-Spacecraft BepiColombo '
                      'Mission", section 4.10',
              'url': 'https://arxiv.org/abs/2202.13243'},
}


_T = MERCURY_TAIL_SOURCE
MERCURY_SODIUM_TAIL_SOURCES = [
    dict(_T['ESA'], see=(1,), infer=(1, 2, 6)),
    {'row': 'MERCURY_SEMI_MAJOR_AXIS_AU', 'infer': (2,)},   # the days
    dict(_T['BU'], see=(2,)),
    dict(_T['APOD'], see=(3,)),
    dict(_T['B2008'], measure=(1, 4)),
    dict(_T['S2010'], measure=(2,)),
    dict(_T['P2002'], measure=(3,)),
    dict(_T['B2025'], infer=(3, 4)),
    dict(_T['S2012'], infer=(5,)),
    dict(_T['M2020'], infer=(5,)),
]
# The box's bullets, by the names above; the export reads them too.
MERCURY_SODIUM_TAIL_PARTS = dict(
    see=['comet_like', 'orange', 'filter'],
    measure=[('length_2007', 'drawn_length'), 'length_2008', 'width_near',
             'width_far', 'width_drawn'],
    infer=['pressure', ('push_changes', 'push_when'), 'escape', 'vanish',
           'freed', 'mio'],
)
MERCURY_SODIUM_TAIL_SHOWS = {'measure': (5,)}
mercury_sodium_tail_info = box_from_table(
    MERCURY_SODIUM_TAIL_WORDS, sources=MERCURY_SODIUM_TAIL_SOURCES,
    shows=MERCURY_SODIUM_TAIL_SHOWS, **MERCURY_SODIUM_TAIL_PARTS)


def sodium_tail_width_km(distance_km):
    """The drawn tail's full width at half its brightness, in km, at a
    distance behind Mercury.

    TWO MEASUREMENTS AND A CHOICE (Tony, Dec 25, 2026: "Choice 2"). It is
    MERCURY_SODIUM_TAIL_WIDTH_KM at MERCURY_SODIUM_TAIL_WIDTH_AT_KM (Potter
    et al. 2002), and it grows with the square root of the distance, a
    parabola, the shape Baumgardner et al. (2008, section 2.1) expect. It
    stops growing where its faint sides, one full width from the middle,
    reach MERCURY_SODIUM_TAIL_SIDE_KM, the even reach they measured farther
    out (section 2.2). The curve between the two is a drawing choice, and the
    box says so."""
    width = MERCURY_SODIUM_TAIL_WIDTH_KM * np.sqrt(
        np.asarray(distance_km, dtype=float) / MERCURY_SODIUM_TAIL_WIDTH_AT_KM)
    return np.minimum(width, MERCURY_SODIUM_TAIL_SIDE_KM)


def create_mercury_sodium_tail(center_position=(0, 0, 0), sun_position=(0, 0, 0)):
    """Creates Mercury's sodium tail visualization extending away from the Sun.

    Parameters:
        center_position (tuple): (x, y, z) AU position of Mercury.
        sun_position (tuple): (x, y, z) AU position of the Sun. Default
                              (0, 0, 0) = Sun at origin (heliocentric view).
                              Phase D follow-through (May 2026): pass actual
                              Sun position from ephemeris so the tail points
                              anti-sunward in barycenter views and in body-
                              centered views with Mercury as the center.
    """
    
    # Drawn at the length of 2007, the longest measured.
    max_tail_length = MERCURY_SODIUM_TAIL_LONGEST_KM / KM_PER_AU
    
    # The tail points away from the Sun.
    # Anti-sunward direction = (Mercury - Sun) normalized; valid in any frame.
    # D3.1 follow-through (May 2026): previously assumed Sun at origin, which
    # broke in barycenter views and body-centered views with Mercury as center.
    center_x, center_y, center_z = center_position
    sun_x, sun_y, sun_z = sun_position
    
    # Calculate anti-sunward direction (Mercury -> away from Sun)
    dx = center_x - sun_x
    dy = center_y - sun_y
    dz = center_z - sun_z
    distance = math.sqrt(dx**2 + dy**2 + dz**2)
    if distance > 0:
        dir_x = dx / distance
        dir_y = dy / distance
        dir_z = dz / distance
    else:
        # Mercury and Sun coincident (degenerate case): default to +x direction
        dir_x, dir_y, dir_z = 1, 0, 0

    # The tail is dots along its length, spread across it like its light:
    # most near the middle, thinning out at the sides (a Gaussian whose full
    # width at half brightness is sodium_tail_width_km), and none past
    # MERCURY_SODIUM_TAIL_SIDE_KM. They stand closer together near Mercury (the
    # square), so that the widening shows there: a drawing choice. The dots
    # are the same each time the tail is drawn (a fixed seed), so an animated
    # tail swings and does not flicker.
    num_particles = 500
    rng = np.random.default_rng(529)
    along = (np.arange(num_particles) / num_particles) ** 2 * max_tail_length
    sigma = sodium_tail_width_km(along * KM_PER_AU) / KM_PER_AU / (
        2.0 * math.sqrt(2.0 * math.log(2.0)))
    side = MERCURY_SODIUM_TAIL_SIDE_KM / KM_PER_AU
    off = sigma * np.sqrt(-2.0 * np.log(1.0 - rng.uniform(0, 1, num_particles)))
    past = off > side
    off[past] = side * np.sqrt(rng.uniform(0, 1, int(past.sum())))
    theta = rng.uniform(0, 2 * math.pi, num_particles)

    # Two directions square to the tail and to each other.
    axis = np.array([dir_x, dir_y, dir_z])
    helper = np.array([0.0, 0.0, 1.0] if abs(dir_z) < 0.9 else [1.0, 0.0, 0.0])
    perp1 = np.cross(helper, axis)
    perp1 /= np.linalg.norm(perp1)
    perp2 = np.cross(axis, perp1)
    points = (np.array([center_x, center_y, center_z])
              + np.outer(along, axis)
              + np.outer(off * np.cos(theta), perp1)
              + np.outer(off * np.sin(theta), perp2))

    # Create color gradient with alpha channel for fading effect
    # RGBA colors where alpha decreases with distance
    colors = []
    for i in range(num_particles):
        alpha = 0.6 * (1 - i/num_particles)**2  # Fades with distance
        # Ensure alpha is at least 0.001 to avoid scientific notation issues
        alpha = max(alpha, 0.001)
        colors.append(f'rgba(255, 200, 100, {alpha:.3f})')
    
    trace_name = "Mercury: Sodium Tail"
    traces = [
        go.Scatter3d(
            x=points[:, 0],
            y=points[:, 1],
            z=points[:, 2],
            mode='markers',
            marker=dict(
                size=2.5,
                color=colors,  # Use RGBA colors for per-point opacity
            ),
            name=trace_name,
            legendgroup=trace_name,
            hoverinfo='skip',
            showlegend=True
        )
    ]
    # Info marker offset down the tail axis so it clears Mercury's body.
    # The original anchor (tail_points[0]) sits at tail_distance=0 = planet
    # center, occluded by the planet sphere when Mercury is the selected/center
    # body. Single-info-marker convention: one cross at a representative
    # uncluttered position -- here, on the anti-sunward tail axis just past the surface.
    marker_offset = 3.0 * MERCURY_RADIUS_AU  # MODE-5 KNOB: down-tail distance
    traces.append(create_info_marker(
        center_x + marker_offset * dir_x,
        center_y + marker_offset * dir_y,
        center_z + marker_offset * dir_z,
        'rgb(255, 200, 100)', "%s<br><br>%s" % (trace_name, mercury_sodium_tail_info.replace('\n', '<br>')),
        trace_name
    ))
    
    return traces


# Source: NASA MESSENGER Mission; Winslow et al. 2013 -- magnetopause subsolar
# Source+: 1.45 R_M and bow shock 1.96 R_M (the values used in the geometry below).
# Cross-checked: Claude 2026-08-03 -- Winslow et al. 2013 (worksheet_claude_batch1_tier2.md)
# Cross-checked: GPT 2026-08-03 -- Winslow et al. 2013 (batch1_tier2_cross_check_gpt.md)
mercury_magnetosphere_info = (

            "Magnetosphere: Mercury has a surprisingly active magnetosphere, given its small size and slow rotation. However, it is \n" 
            "significantly weaker and smaller than Earth's magnetosphere."
)

def create_mercury_magnetosphere_shell(center_position=(0, 0, 0), sun_position=(0, 0, 0)):

    """Creates Mercury's magnetosphere.
    
    Geometry is generated with bow shock along -X and tail along +X
    (the default when Mercury is at origin). When center_position is
    non-zero, all points are rotated so that the bow shock points
    toward the Sun at (0,0,0) before the center offset is applied.
    """
    traces = []
    
    # Compute sunward rotation -- promoted to orrery_rendering.rotate_to_sunward()
    # Phase C1: import replaces the local nested function
    center_x, center_y, center_z = center_position
    
    # Parameters for magnetosphere components (in Mercury radii)
    params = {
        # Compressed sunward side
        'sunward_distance': 1.45,  # Source: Winslow et al. 2013, MESSENGER -- magnetopause subsolar Rss 1.45 R_M (was 10, Earth-scale copy; Gemini Mode-7 confirmed)
        
        # Equatorial extension (wider than polar)
        'equatorial_radius': 2.05,  # terminator radius 1.45*sqrt(2)=2.05 R_M from alpha=0.5 Shue fit (Winslow 2013; 2 independent Mode-7 reviews)
        'polar_radius': 2.0,  # proportioned, slightly oblate vs terminator (Mode-7)
        
        # Magnetotail parameters
        'tail_length': 15,  # drawn tail length, viz choice (Gemini Mode-7 endorsed)
        'tail_base_radius': 2.7,  # Source: Winslow 2013 -- tail radius ~2.7 R_M at 3 R_M downstream
        'tail_end_radius': 3.4,  # Gemini Mode-7: tail nearly cylindrical downstream; ~3.4 R_M at 15 R_M (was 4.0)
        
        # Radiation belts
    #    'inner_belt_distance': 1.5,  # Distance in Earth radii
    #    'outer_belt_distance': 4.5,  # Distance in Earth radii
    #    'belt_thickness': 0.5,
    }
    
    # Scale everything by Earth's radius in AU
    for key in params:
        params[key] *= MERCURY_RADIUS_AU
    
    # Create magnetosphere main shape (generated along -X sunward / +X tail)
    x, y, z = create_magnetosphere_shape(params)
    
    # Rotate to actual sunward direction, then offset to center position
    x, y, z = np.array(x), np.array(y), np.array(z)
    x, y, z = rotate_to_sunward(x, y, z, center_position=center_position, sun_position=sun_position)

    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    magnetosphere_text = ["Magnetosphere: Mercury has a surprisingly active magnetosphere, given its small size and slow rotation. <br>" 
                          "However, it is significantly weaker and smaller than Earth's magnetosphere.<br>" 
                          "* Intrinsic Magnetic Field: Mercury generates an internal magnetic field, likely due to dynamo action in its partially liquid outer core. This was a significant <br>" 
                          "  discovery by Mariner 10 in the 1970s and has been further studied by the MESSENGER and BepiColombo missions.<br>" 
                          "* Interaction with the Solar Wind: This weak magnetic field is still strong enough to deflect the solar wind, creating a small magnetosphere around the planet. <br>" 
                          "  This magnetosphere has features similar to Earth's, including a bow shock, magnetopause, and magnetotail.<br>" 
                          "  Dynamic and Leaky: Due to its proximity to the Sun, Mercury's magnetosphere experiences a much stronger and more dynamic solar wind than Earth. This interaction <br>" 
                          "  can lead to magnetic reconnection events and a \"leakier\" magnetosphere, allowing more solar wind particles to reach the planet's surface and contribute to its exosphere.<br>" 
                          "* No Stable Radiation Belts: Unlike Earth's Van Allen radiation belts, Mercury's small and dynamic magnetosphere doesn't have stable regions for trapping <br>" 
                          "  high-energy particles for extended periods.<br><br>" 
                          "Estimating the dimensions of Mercury's magnetosphere in terms of Mercury radii (~2440 km) involves <br>" 
                          "considering its interaction with the solar wind, which is quite dynamic. However, based on observations <br>" 
                          "from the MESSENGER and BepiColombo missions, we can provide some approximate ranges and typical values:<br>" 
                          "* Sunward Distance (to the Bow Shock): The bow shock is the outermost boundary where the supersonic solar wind is slowed and heated as it encounters Mercury's <br>" 
                          "  magnetosphere. This distance is highly variable depending on the solar wind conditions, but a typical sunward distance to the bow shock is estimated to be <br>" 
                          "  around 1.4 to 2.0 radii from the center of Mercury.<br>" 
                          "* Equatorial Radius (of the Magnetopause): The magnetopause is the boundary where Mercury's magnetic field pressure balances the solar wind pressure. In the <br>" 
                          "  equatorial plane (perpendicular to the magnetic poles), the magnetopause typically extends to about 1.1 to 1.5 radii from the center of Mercury. This is quite <br>" 
                          "  compressed due to the relatively weak magnetic field and strong solar wind pressure at Mercury's orbit.<br>" 
                          "* Polar Radius (of the Magnetopause): Along Mercury's magnetic poles, the magnetopause is closer to the planet than at the equator due to the field line geometry. <br>" 
                          "  Estimates for the distance to the magnetopause at the poles range from about 0.8 to 1.2 radii from the center. In some models, it can be very close to the surface.<br>" 
                          "* Tail Length (Magnetotail): The magnetotail is the region downstream of the planet, stretched out by the solar wind. Mercury's magnetotail is relatively short and <br>" 
                          "  dynamic compared to Earth's. Estimates for its typical length vary, but it's often considered to extend to around 10 to 30 radii downwind. However, it can be <br>" 
                          "  significantly longer or shorter depending on solar wind conditions and magnetic reconnection events.<br>" 
                          "* Tail Base Radius: The base of the magnetotail is the region just behind the planet where the magnetopause starts to be significantly stretched. The radius of this <br>" 
                          "  tail base in the equatorial plane is roughly comparable to the equatorial radius of the magnetopause, so we can estimate it to be around 1.1 to 1.5 radii.<br>" 
                          "* Tail End Radius: The \"end\" of Mercury's magnetotail isn't a sharply defined boundary. As the tail extends downwind, it gradually widens and becomes more turbulent, <br>" 
                          "  eventually merging with the interplanetary magnetic field. At the estimated lengths of 10 to 30 radii, the radius of the tail is expected to be larger than at the base, <br>" 
                          "  likely in the range of 2 to 5 radii, but this is highly variable and less well-defined."]

    traces.append(
        go.Scatter3d(
            x=x, y=y, z=z,
            mode='markers',
            marker=dict(
                size=2.0,
                color='rgb(180, 180, 255)', # Light blue for magnetic field
                opacity=0.2
            ),
            name='Mercury: Magnetosphere',
            legendgroup='Mercury: Magnetosphere',
            hoverinfo='skip',
            showlegend=True
        )
    )
    # Info marker at first point on magnetosphere structure
    traces.append(create_info_marker(
        x[0], y[0], z[0],
        'rgb(180, 180, 255)', f"Mercury: Magnetosphere<br><br>{magnetosphere_text[0]}", 'Mercury: Magnetosphere'
    ))
    
    # 2. Create and add bow shock
    bow_shock_standoff = 1.96 * MERCURY_RADIUS_AU  # Source: Winslow et al. 2013, MESSENGER (mp 1.45)
    bow_shock_width = 25 * MERCURY_RADIUS_AU  # legacy flank scale; ignored on conic path
    # Conic-section bow shock via shared builder (planet_visualization_utilities).
    # Module updated: June 2026 with Anthropic's Claude Opus 4.8.
    bow_shock_x, bow_shock_y, bow_shock_z = create_bow_shock_shape(
        bow_shock_standoff, width=bow_shock_width, eccentricity=1.05
    )
    
    # Rotate to actual sunward direction, then offset to center position
    bow_shock_x = np.array(bow_shock_x)
    bow_shock_y = np.array(bow_shock_y)
    bow_shock_z = np.array(bow_shock_z)
  
    bow_shock_x, bow_shock_y, bow_shock_z = rotate_to_sunward(
        bow_shock_x, bow_shock_y, bow_shock_z, center_position=center_position, sun_position=sun_position
    )

    bow_shock_x = bow_shock_x + center_x
    bow_shock_y = bow_shock_y + center_y
    bow_shock_z = bow_shock_z + center_z
    
    bow_shock_text = ["Bow Shock: The bow shock is the outermost boundary where the supersonic solar wind is slowed and heated as <br>" 
                      "it encounters Mercury's magnetosphere. This distance is highly variable depending on the solar wind conditions, <br>" 
                      "but a typical sunward distance to the bow shock is estimated to be around 1.4 to 2.0 radii from the center of Mercury.<br>"
                      "The Bow Shock points towards the Sun. The XY plane is the ecliptic."]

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
            name='Mercury: Bow Shock',
            legendgroup='Mercury: Bow Shock',
            hoverinfo='skip',
            showlegend=True
        )
    )
    # Info marker at first point on bow shock structure
    traces.append(create_info_marker(
        bow_shock_x[0], bow_shock_y[0], bow_shock_z[0],
        'rgb(255, 200, 150)', f"Mercury: Bow Shock<br><br>{bow_shock_text[0]}", 'Mercury: Bow Shock'
    ))
        
    # Phase A (May 2026): sun direction indicator emission moved to dispatch
    # loop in planet_visualization.py. One indicator per body, not per shell.

    return traces

# L-529 and L-177 (2026-12-25): the Hill sphere's words, as Tony approved them
# (documentation/WORDS_L529_approved_set_20261225.md), each sentence once, as
# the sodium tail's are above. The size drawn is
# MERCURY_HILL_SPHERE_SMALLEST_KM, worked out in constants_new.py.
MERCURY_HILL_SPHERE_WORDS = {
    'nothing': "Nothing. The Hill sphere is a distance we work out, not an "
               "object.",
    'bepicolombo': "BepiColombo drifted past the edge around November 1, "
                   "2026, and came back inside around November 15.",
    'inside': "Inside it, a craft can orbit Mercury without being pulled "
              "away by the Sun.",
    'mechanism': "The Sun's gravitation pulls on Mercury and the craft almost "
                 "equally, so they travel together. But that small difference "
                 "grows with distance, and past the edge it wins over "
                 "Mercury's pull.",
    'changes': "The sphere grows and shrinks once each orbit, with Mercury's "
               "distance from the Sun.",
    'two_sizes':
        f"It is about "
        f"{row_text('MERCURY_HILL_SPHERE_SMALLEST_KM', grouping=True)} km "
        f"from Mercury's center at the smallest, and about "
        f"{row_text('MERCURY_HILL_SPHERE_LARGEST_KM', grouping=True)} km at "
        f"the largest.",
    'guide': "It is a guide, not a wall. The formula is for a planet on a "
             "circular orbit, and Mercury's orbit is an ellipse.",
    'not_last': "An orbit close to the edge does not last. Only those well "
                "inside are stable for a long time.",
    'drawn': "The sphere is drawn at its smallest size. The dashed circle "
             "marks its largest.",
}
MERCURY_HILL_SOURCE = {
    'JPL': {'text': "NASA's JPL, Horizons: BepiColombo (-121) around "
                    "Mercury's center",
            'url': 'https://ssd.jpl.nasa.gov/horizons/'},
    'ORBIT': {'row': 'MERCURY_SEMI_MAJOR_AXIS_AU'},
    'MASS': {'row': 'MERCURY_GM_KM3_S2'},
    'F2010': {'text': 'Fabrycky (2010), "Non-Keplerian Dynamics", section '
                      '3.5',
              'url': 'https://arxiv.org/abs/1006.3834'},
    'PW2014': {'text': 'Pearce and Wyatt (2014), "Dynamical evolution of an '
                       'eccentric planet and a less massive debris disc", '
                       'equation 9',
               'url': 'https://arxiv.org/abs/1406.7294'},
    'ME2023': {'text': 'Makarov and Efroimsky (2023), "Pathways of survival '
                       'for exomoons and inner exoplanets", section 2',
               'url': 'https://arxiv.org/abs/2302.04646'},
}
_H = MERCURY_HILL_SOURCE
MERCURY_HILL_SPHERE_SOURCES = [
    dict(_H['JPL'], measure=(1,)),
    dict(_H['F2010'], infer=(1, 2, 4)),
    dict(_H['ORBIT'], infer=(3,)),
    dict(_H['MASS'], infer=(3,)),
    dict(_H['PW2014'], infer=(3,)),
    dict(_H['ME2023'], infer=(5,)),
]
MERCURY_HILL_SPHERE_PARTS = dict(
    see=['nothing'],
    measure=['bepicolombo'],
    infer=['inside', 'mechanism', ('changes', 'two_sizes'), 'guide',
           'not_last', 'drawn'],
)
MERCURY_HILL_SPHERE_SHOWS = {'see': (1,), 'infer': (6,)}
mercury_hill_sphere_info = box_from_table(
    MERCURY_HILL_SPHERE_WORDS, sources=MERCURY_HILL_SPHERE_SOURCES,
    shows=MERCURY_HILL_SPHERE_SHOWS, **MERCURY_HILL_SPHERE_PARTS)

# The largest size is on a checkbox of its own, and shows the same words.
mercury_hill_sphere_largest_info = mercury_hill_sphere_info
HILL_SPHERE_LARGEST_LEGEND = 'Mercury: Hill Sphere, largest size'


def create_mercury_hill_sphere_largest(center_position=(0, 0, 0)):
    """One dashed circle at the Hill sphere's largest size,
    MERCURY_HILL_SPHERE_LARGEST_KM, beside the sphere drawn at its smallest.

    L-454, kind 4 (Tony, Dec 25, 2026: "Dashed circles and words as
    recommended."): a feature that changes on a schedule we can work out has
    one fixed size, and one dashed circle marks the other end, on its own
    row, in the sphere's color. It lies in the plane of Mercury's equator, as
    the Alfven surface's circles lie in the Sun's; the plane, the width and
    the opacity are drawing choices. Wired via
    CUSTOM_SHELLS['Mercury']['hill_sphere_largest']."""
    from idealized_orbits import create_planet_transformation_matrix
    M = np.asarray(create_planet_transformation_matrix('Mercury'), dtype=float)
    cx, cy, cz = center_position
    color = 'rgb(0, 255, 0)'
    radius = MERCURY_HILL_SPHERE_LARGEST_KM / KM_PER_AU
    t = np.linspace(0.0, 2.0 * np.pi, 145)
    ring = M @ np.vstack([radius * np.cos(t), radius * np.sin(t), 0.0 * t])
    # A little outside the circle, so the cross does not sit on the line.
    mx, my, mz = M @ np.array([radius * 1.05, 0.0, 0.0])
    return [
        go.Scatter3d(
            x=ring[0] + cx, y=ring[1] + cy, z=ring[2] + cz,
            mode='lines', line=dict(color=color, width=2, dash='dash'),
            opacity=0.7, name=HILL_SPHERE_LARGEST_LEGEND,
            legendgroup=HILL_SPHERE_LARGEST_LEGEND, hoverinfo='skip',
            showlegend=True),
        create_info_marker(
            mx + cx, my + cy, mz + cz, color,
            '%s<br><br>%s' % (HILL_SPHERE_LARGEST_LEGEND,
                              mercury_hill_sphere_info.replace('\n', '<br>')),
            HILL_SPHERE_LARGEST_LEGEND)]
