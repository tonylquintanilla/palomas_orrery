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
"""
import numpy as np
import math
import plotly.graph_objs as go
from orrery_rendering import create_info_marker, rotate_to_sunward
from planet_visualization_utilities import (MERCURY_RADIUS_AU, KM_PER_AU, create_magnetosphere_shape, create_bow_shock_shape)
# L-558 (2026-12-16): the surface words print their figures from the store.
from planet_visualization_utilities import surface_box, give_or_take
from constants_rows import row_text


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

# Source: Baumgardner et al. 2008, GRL 35 -- sodium tail observed to ~1,400 R_M;
# Source+: Schmidt et al. 2010, Icarus -- tail >1,000 R_M, highly variable.
# Note: Potter & Morgan 1985 is the exosphere sodium DISCOVERY paper; it does not
# Note+: establish tail extent. The former "10,000 R_M" was unsupported by either
# Note+: source and has been replaced with the observed range.
# Cross-checked: Claude 2026-08-03 -- Baumgardner et al. 2008 (worksheet_claude_batch1_blind_lookup.md)
# Cross-checked: GPT 2026-08-03 -- Baumgardner et al. 2008 (batch1_blind_source_lookup_gpt.md)
mercury_sodium_tail_info = (
            "TO VISUALIZE THE COMPLETE TAIL INCLUDE VENUS IN THE PLOT.\n\n" 

            "Sodium Tail: Mercury has a remarkable sodium tail. Observations place its extent in the range \n"
            "~120 to ~1,400 Mercury radii (approximately 0.3 to 3.4 million kilometers), varying strongly \n"
            "with orbital position and solar activity. This tail is created when sodium atoms from Mercury's exosphere \n"
            "are pushed away by solar radiation pressure. The tail always points away from the Sun, similar to a comet's tail.\n\n"
            "The sodium tail is highly dynamic and can vary significantly based on Mercury's position in its orbit and solar activity. \n"
            "It's one of Mercury's most distinctive features and can be observed from Earth using specialized telescopes."
)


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
    
    # Define layer properties
    layer_info = {
        'name': 'Sodium Tail',
        'description': (
            "Sodium Tail: Mercury has a remarkable sodium tail. Observations place its extent in the range <br>"
            "~120 to ~1,400 Mercury radii (approximately 0.3 to 3.4 million kilometers), varying strongly <br>"
            "with orbital position and solar activity. This tail is created when sodium atoms from Mercury's exosphere <br>"
            "are pushed away by solar radiation pressure. The tail always points away from the Sun, similar to a comet's tail.<br><br>"
            "The sodium tail is highly dynamic and can vary significantly based on Mercury's position in its orbit and solar activity. <br>"
            "It's one of Mercury's most distinctive features and can be observed from Earth using specialized telescopes."
        )
    }
    
    # Sodium tail observed extent ~120 to ~1,400 Mercury radii; drawn at the upper end.
    # Source: Baumgardner et al. 2008, GRL 35 (~1,400 R_M maximum observed extent)
    max_tail_length = 1400 * MERCURY_RADIUS_AU
    
    # Create a conical tail shape pointing away from the Sun.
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

    # Create tail as a cone of particles with varying density
    num_particles = 500
    tail_points_x = []
    tail_points_y = []
    tail_points_z = []
    
    for i in range(num_particles):
        # Distance along tail (0 to max_tail_length)
        tail_distance = (i / num_particles) * max_tail_length
        
        # Cone widens as it extends (opening angle ~5-10 degrees)
        max_radius = tail_distance * math.tan(math.radians(7))
        
        # Random position within cone cross-section
        theta = np.random.uniform(0, 2 * math.pi)
        r = np.random.uniform(0, max_radius)
        
        # Create perpendicular vectors to tail direction
        if abs(dir_z) < 0.9:
            perp1_x = -dir_y
            perp1_y = dir_x
            perp1_z = 0
        else:
            perp1_x = 1
            perp1_y = 0
            perp1_z = -dir_x / dir_z if dir_z != 0 else 0
        
        # Normalize perp1
        perp1_len = math.sqrt(perp1_x**2 + perp1_y**2 + perp1_z**2)
        if perp1_len > 0:
            perp1_x /= perp1_len
            perp1_y /= perp1_len
            perp1_z /= perp1_len
        
        # Cross product for second perpendicular
        perp2_x = dir_y * perp1_z - dir_z * perp1_y
        perp2_y = dir_z * perp1_x - dir_x * perp1_z
        perp2_z = dir_x * perp1_y - dir_y * perp1_x
        
        # Position in tail
        x = center_x + tail_distance * dir_x + r * (math.cos(theta) * perp1_x + math.sin(theta) * perp2_x)
        y = center_y + tail_distance * dir_y + r * (math.cos(theta) * perp1_y + math.sin(theta) * perp2_y)
        z = center_z + tail_distance * dir_z + r * (math.cos(theta) * perp1_z + math.sin(theta) * perp2_z)
        
        tail_points_x.append(x)
        tail_points_y.append(y)
        tail_points_z.append(z)
    
    # Create color gradient with alpha channel for fading effect
    # RGBA colors where alpha decreases with distance
    colors = []
    for i in range(num_particles):
        alpha = 0.6 * (1 - i/num_particles)**2  # Fades with distance
        # Ensure alpha is at least 0.001 to avoid scientific notation issues
        alpha = max(alpha, 0.001)
        colors.append(f'rgba(255, 200, 100, {alpha:.3f})')
    
    trace_name = f"Mercury: {layer_info['name']}"
    traces = [
        go.Scatter3d(
            x=tail_points_x,
            y=tail_points_y,
            z=tail_points_z,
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
        'rgb(255, 200, 100)', f"{trace_name}<br><br>{layer_info['description']}", trace_name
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

# Source: Derived from NASA NSSDCA Mercury Fact Sheet inputs (Mercury GM,
# Source+: perihelion distance) via the standard Hill approximation,
# Source+: Claude Opus 5 2026-08-03. Perihelion convention.
# Source+: Mercury has no significant companion, so body mass is the correct
# Source+: input (no system-mass term).
# Cross-checked: Claude 2026-08-03 -- NSSDCA-derived Hill radius (worksheet_claude_batch1_tier2.md)
# Cross-checked: GPT 2026-08-03 -- NSSDCA-derived Hill radius (batch1_tier2_followup_gpt.md)
mercury_hill_sphere_info = (
            "Hill Sphere: Every celestial body has a Hill sphere (also known as the Roche sphere), which is the region around it \n" 
            "where its gravity is the dominant gravitational force. Mercury certainly has a Hill sphere, but its size depends on \n" 
            "its mass and its distance from the Sun. Being the closest planet to the Sun, the Sun's powerful gravity limits the \n" 
            "extent of Mercury's Hill sphere compared to planets farther out."
)
