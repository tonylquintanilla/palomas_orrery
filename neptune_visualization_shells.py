"""
neptune_visualization_shells.py - Neptune interior, ring, and magnetosphere shell traces.

Sphere shells for Neptune's interior (core, mantle, clouds). Custom geometry
for the ring system, tilted magnetosphere (47 degrees from rotation axis),
magnetic field lines, and radiation belts. Neptune's offset dipole creates
one of the most complex magnetospheres in the solar system.

Consumed by: planet_visualization.py (routing dispatcher)

Role: rendering/shells
Domain: orrery

Module updated: May 2026 with Anthropic's Claude Opus 4.7
    D3.1 sweep (May 2026): hovertext/legendgroup consolidation.
April 18, 2026: provenance audit source citations added, Gemini fact-check applied.
One factual correction: ring count updated from "13 known rings" to 5 named rings
(Galle, Le Verrier, Lassell, Arago, Adams) per NASA Planetary Ring Node / Smith et al. (1989).
Standalone ring info string prose rewritten to match. All other claims confirmed
(Podolak 1995, Kraus 2017, Chavez 2023, Ness 1989, NASA SSD).
Provenance audit identified by Anthropic's Claude Opus 4.7.
May 27, 2026: Stage 3 info-marker standard sweep (Opus 4.7). 5 info
    markers brought to red-border standard; no red-on-red exceptions
    (no pure red fills in Neptune's layer palette). No dormant
    sun_direction deletions (Neptune cleaned in prior session per v9).
Module updated: October 27, 2026 with Anthropic's Claude Opus 5.5 (L-492:
    the stale "set manual scale" and "MB per frame" sentences removed
    from the hover and info text; the opening view frames every shell).
Module updated: December 6, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    Neptune's fold, Part 3: the ring function's unused typed pole and tilt
    removed; its docstring names planet_poles['Neptune'], which the rings
    read through orient_to_planet_pole.)
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    the surfaces: neptune_cloud_layer_info is the approved words of
    documentation/WORDS_L558_surfaces_rewrite_20261214.md in three parts,
    every figure printed from its row; the hover and the checkbox
    tooltip both show it. The dead create_neptune_cloud_layer_shell()
    reads the same string, where it held an older copy.)
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    Half 1b: the giants' surface key is one_bar_level, Tony's word of
    Dec 16; the approved words are
    neptune_one_bar_level_info. The dead create_neptune_cloud_layer_shell()
    keeps its name, with a note where it is defined.)
Module updated: December 19, 2026 with Anthropic's Claude Opus 5.5 (L-597,
    after Tony's phone look: the short box's sentence numbers, short= beside neptune_one_bar_level_info)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-610:
a source for every sentence of the 1 bar level's box,
NEPTUNE_ONE_BAR_LEVEL_SOURCES).
"""
import numpy as np
import math
import plotly.graph_objs as go
from planet_visualization_utilities import (NEPTUNE_RADIUS_AU, KM_PER_AU, create_sphere_points, rotate_points, create_magnetosphere_shape, create_bow_shock_shape)
# L-558 (2026-12-16): the surface words print their figures from the store.
from planet_visualization_utilities import (SHARED_SOURCES, give_or_take,
                                            surface_box)
from constants_rows import row_text
from orrery_rendering import create_ring_points, rotate_to_sunward, create_info_marker
from idealized_orbits import orient_to_planet_pole  # N15: pole-vector ring orientation
from shared_utilities import create_sun_direction_indicator

# Neptune Shell Creation Functions

# Source: NASA Neptune Fact Sheet; Podolak et al. (1995);
# Source+: core ~1.2 Earth masses, ~700-800 GPa, ~5,100 degC; iron/nickel/silicate composition confirmed.
neptune_core_info = (
            "Neptune core: At Neptune's center lies a relatively small, rocky core composed primarily of iron, nickel, and silicates. <br>" 
            "Its mass is estimated to be about 1.2 times that of Earth. The pressure at the core is immense, reaching about 7 million <br>" 
            "bars (700 GPa), and the temperature could be as high as 5,100  degC."
)

def create_neptune_core_shell(center_position=(0, 0, 0)):
    """Creates Neptune's core shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 0.25,  # Approximately 25% of Neptune's radius
        'color': 'rgb(255, 215, 0)',  # estimated black body color at about 5100 degC 
        'opacity': 1.0,
        'name': 'Core',
        # Source: NASA Neptune Fact Sheet; Podolak et al. (1995);
        # Source+: core mass ~1.2 Earth masses, pressure ~700-800 GPa, temperature ~5,100 degC confirmed.
        'description': (
            "Neptune core: At Neptune's center lies a relatively small, rocky core composed primarily of iron, nickel, and silicates. <br>" 
            "Its mass is estimated to be about 1.2 times that of Earth. The pressure at the core is immense, reaching about 7 million <br>" 
            "bars (700 GPa), and the temperature could be as high as 5,100  degC.<br>" 
            "* While there isn't a single, precisely agreed-upon value for Neptune's core radius, estimates suggest that the rocky <br>" 
            "  core makes up a relatively small fraction of the planet's total radius."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * NEPTUNE_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Neptune: {layer_info['name']}"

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

# Source: NASA Solar System Exploration; Kraus et al. (2017, Nature Astronomy);
# Source+: superionic water and diamond rain confirmed by high-pressure experiments; 10-15 Earth masses confirmed.
neptune_mantle_info = (
            "Mantle: Surrounding the core is a dense mantle made up of a hot, highly compressed fluid of water, methane, and ammonia. <br> " 
            "This layer constitutes the majority of Neptune's mass, about 10 to 15 Earth masses. The high pressure and temperature create <br>" 
            "an environment where these \"icy\" materials exist in exotic phases, possibly including ionic water and superionic water. <br>" 
            "Some theories suggest that at great depths within the mantle, methane may decompose, forming diamond crystals that could <br>" 
            "\"rain\" downwards."
)

def create_neptune_mantle_shell(center_position=(0, 0, 0)):
    """Creates Neptune's mantle shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 0.85,  # Up to about 85% of neptune's radius
        'color': 'rgb(255, 138, 18)',  # estimated black body color at about 2,000 K
        'opacity': 0.9,
        'name': 'mantle',
        # Source: NASA Solar System Exploration; Kraus et al. (2017, Nature Astronomy);
        # Source+: mantle 80-85% R_N, 2,000-5,000 K, superionic water and diamond rain confirmed.
        'description': (
            "mantle: Surrounding the core is a dense mantle made up of a hot, highly compressed fluid of water, methane, and ammonia. <br> " 
            "This layer constitutes the majority of Neptune's mass, about 10 to 15 Earth masses. The high pressure and temperature create <br>" 
            "an environment where these \"icy\" materials exist in exotic phases, possibly including ionic water and superionic water. <br>" 
            "Some theories suggest that at great depths within the mantle, methane may decompose, forming diamond crystals that could <br>" 
            "\"rain\" downwards.<br>" 
            "* The mantle makes up a significant portion of the remaining interior. Models suggest it could extend out to approximately <br>" 
            "  80-85% of Neptune's total radius.<br>" 
            "* It's important to remember that this is still an estimate based on our current understanding of Neptune's interior. <br>" 
            "  The transition from the dense fluid mantle to the gaseous atmosphere is likely a gradual one.<br>" 
            "* The temperature within Neptune's mantle is incredibly high, ranging from approximately 2,000 K (around 1,700  degC) to <br>" 
            "  5,000 K (around 4,700  degC). It's important to understand that Neptune's mantle isn't a solid, icy layer like the name <br>" 
            "  \"ice giant\" might suggest. Instead, it's a hot, dense fluid composed primarily of water, methane, and ammonia under <br>" 
            "  immense pressure. This high pressure actually raises the freezing point of these substances significantly. So, even at <br>" 
            "  these high temperatures, they can exist in a fluid or even superionic state."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * NEPTUNE_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Neptune: {layer_info['name']}"

    shell_trace = go.Scatter3d(
        x=x, y=y, z=z,
        mode='markers',
        marker=dict(
            size=3.5,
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

# L-558 (2026-12-16): Neptune's surface words, as Tony approved them
# (documentation/WORDS_L558_surfaces_rewrite_20261214.md, rows GI-1a to NE-5c, in
# that file's order), every figure printed from its row in constants_new.py.
# One store: the checkbox tooltip shows this text, and SHELL_CONFIGS'
# hover is made from it. The words it replaces, and their citations and
# cross-checks, went with them (the 2,100 km/h wind record and the composition line).
# The box's sources, as data a panel can read (surface_box, source_problems):
# a source for every sentence (L-610, Dec 24, 2026).
NEPTUNE_ONE_BAR_LEVEL_SOURCES = [
    {'text': 'NASA, "Neptune: Facts"',
     'url': 'https://science.nasa.gov/neptune/neptune-facts/',
     'see': (1, 6, 7)},
    {'row': 'GIANT_RADIUS_LEVEL_BAR', 'see': (2,), 'infer': (1,)},
    {**SHARED_SOURCES['NIST_BAR'], 'see': (3,)},
    {**SHARED_SOURCES['CGPM_ATMOSPHERE'], 'see': (3,)},
    {**SHARED_SOURCES['NOAA_AIR_PRESSURE'], 'see': (3,)},
    {'row': 'URANUS_1BAR_TEMPERATURE_K', 'see': (4,), 'measure': (8,)},
    {**SHARED_SOURCES['GUILLOT_GIANTS'], 'see': (5,)},
    {'text': 'NASA, "Neptune\'s Disappearing Clouds Linked to the Solar '
             'Cycle"',
     'url': 'https://science.nasa.gov/missions/hubble/neptunes-disappearing-'
            'clouds-linked-to-the-solar-cycle/',
     'see': (8,)},
    {'row': 'NEPTUNE_RADIUS_KM', 'measure': (1,)},
    {'row': 'NEPTUNE_POLAR_RADIUS_KM', 'measure': (1, 3)},
    {**SHARED_SOURCES['JPL_OCCULTATION'], 'measure': (4, 5, 6, 7)},
    {'row': 'NEPTUNE_CLOUD_WIND_EAST_M_S', 'measure': (9, 10, 11)},
    {'text': 'Movshovitz, N. and Fortney, J. J. (2022), "The Promise and '
             'Limitations of Precision Gravity: Application to the Interior '
             'Structure of Uranus and Neptune"',
     'url': 'https://arxiv.org/abs/2203.13221',
     'infer': (1,)},
    {'row': 'NEPTUNE_METHANE_ICE_LAYER_BAR', 'infer': (2,)},
    {'row': 'NEPTUNE_H2S_CLOUD_LOW_BAR', 'infer': (3,)},
    {**SHARED_SOURCES['HELLED_ICE_GIANTS'], 'infer': (4,)},
]
neptune_one_bar_level_info = surface_box(
    see=[
        "Neptune has no solid surface.",
        f"This ball marks the level where the pressure is "
        f"{row_text('GIANT_RADIUS_LEVEL_BAR')} bar.",
        "One bar is close to the pressure of the air at sea level on Earth.",
        "Where a giant planet's atmosphere ends and its interior begins is "
        "difficult to determine.",
        "By convention, its radius is given at this level.",
        "Its atmosphere is made up mostly of hydrogen, helium and methane.",
        "The methane absorbs other colors and reflects blue.",
        "Astronomers have found a link between how much cloud Neptune shows "
        "and the solar cycle.",
    ],
    measure=[
        f"Neptune's equatorial radius at this level is "
        f"{row_text('NEPTUNE_RADIUS_KM', grouping=True)} km, give or take "
        f"{give_or_take('NEPTUNE_RADIUS_KM')} km, and its polar radius is "
        f"{row_text('NEPTUNE_POLAR_RADIUS_KM', grouping=True)} km, give or take "
        f"{give_or_take('NEPTUNE_POLAR_RADIUS_KM')} km.",
        "This ball is drawn at the equatorial radius.",
        "The figures come from Voyager 2's radio occultation.",
        "A radio occultation uses a signal that passes through an "
        "atmosphere.",
        "The atmosphere changes the signal.",
        "The way the signal is changed gives the temperature and the "
        "pressure in the atmosphere.",
        "The technique has been part of the exploration of Venus, Mars and "
        "the outer planets.",
        f"Voyager 2's radio measurements gave a temperature of "
        f"{row_text('NEPTUNE_1BAR_TEMPERATURE_K')} kelvin at this level, "
        f"give or take {give_or_take('NEPTUNE_1BAR_TEMPERATURE_K')} kelvin.",
        f"Clouds tracked in Voyager images moved at speeds from "
        f"{row_text('NEPTUNE_CLOUD_WIND_EAST_M_S')} meters per second "
        f"eastward to {row_text('NEPTUNE_CLOUD_WIND_WEST_M_S')} meters per "
        f"second westward.",
        f"The speeds are computed with respect to a rotation period of "
        f"{row_text('NEPTUNE_RADIO_ROTATION_PERIOD_HOURS')} hours, the "
        f"figure that study used.",
        "That figure comes from Voyager's radio astronomy experiment.",
    ],
    infer=[
        f"The temperature at {row_text('GIANT_RADIUS_LEVEL_BAR')} bar is not "
        f"a direct measurement.",
        f"A 2022 study finds that it needs to add a thin layer of methane ice "
        f"particles where the pressure is about "
        f"{row_text('NEPTUNE_METHANE_ICE_LAYER_BAR')} bar, above this level.",
        f"A deeper cloud, where the pressure is "
        f"{row_text('NEPTUNE_H2S_CLOUD_LOW_BAR')} to "
        f"{row_text('NEPTUNE_H2S_CLOUD_HIGH_BAR')} bar, is likely to be "
        f"mainly hydrogen sulfide ice.",
        "A 2025 paper says that models of Uranus and Neptune suggest the "
        "planets do not consist of distinct layers.",
    ],
    sources=NEPTUNE_ONE_BAR_LEVEL_SOURCES,
    shows={'measure': (2,)},
    # L-597 (Dec 19, 2026): the short box, as sentence numbers of the
    # parts above, counted from 1; the website's box shows only these,
    # its i panel every sentence. Tony's approval of the drafts, Dec 19
    # (21:32 and 21:51; the words stay here, never a second copy).
    short={'measure': (1, 2, 3, 8)},
)

# L-558 Half 1b (Dec 16, 2026): the key is one_bar_level now; this dead
# builder keeps its old name (nothing calls it; SHELL_CONFIGS draws).
def create_neptune_cloud_layer_shell(center_position=(0, 0, 0)):
    """Creates neptune's cloud layer shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.0,  # the top of the troposphere is actually 1.002
        'color': 'rgb(0, 128, 255)',  # optical
        'opacity': 1.0,
        'name': 'Cloud Layer',
        'description': neptune_one_bar_level_info,
    }
    
    # Calculate radius in AU
    radius = layer_info['radius_fraction'] * NEPTUNE_RADIUS_AU
    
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
        name=f"Neptune: {layer_info['name']}",
        legendgroup=f"Neptune: {layer_info['name']}",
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
    trace_name = f"Neptune: {layer_info['name']}"

    hover_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=8, color=layer_info['color'], opacity=1.0,
                    symbol='cross', line=dict(color='red', width=2)),
        name=trace_name,
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[f"Neptune: {layer_info['name']}"],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    return [surface_trace, hover_trace]

neptune_upper_atmosphere_info = (
            "Upper Atmosphere: Above the troposphere lies the stratosphere, where temperature increases with altitude. Higher still <br>" 
            "is the thermosphere, characterized by lower pressures. The outermost layer is the exosphere, which gradually fades into space."
)

def create_neptune_upper_atmosphere_shell(center_position=(0, 0, 0)):
    """Creates Neptune's upper atmosphere shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.01,  # more like 1.008 and very approximate.
        'color': 'rgb(240, 245, 250)',  # optical pale blue
        'opacity': 0.5,
        'name': 'Upper Atmosphere',
        'description': (
            "Upper Atmosphere: Above the troposphere lies the stratosphere, where temperature increases with altitude. Higher still <br>" 
            "is the thermosphere, characterized by lower pressures. The outermost layer is the exosphere, which gradually fades into space.<br>" 
            "* No Solid Surface: Neptune is a gas giant, so its \"radius\" is defined at a specific pressure level (usually the 1-bar <br>" 
            "  level). The atmosphere extends far beyond this.<br>" 
            "* Gradual Transition: The thermosphere doesn't have a sharp upper boundary; it gradually fades into the exosphere. The <br>" 
            "  altitude where one ends and the other begins (the thermopause) varies.<br>" 
            "* Dynamic Conditions: The thermosphere's extent is influenced by solar activity and Neptune's magnetic field, causing it to <br>" 
            "  expand and contract.<br>" 
            "* Temperature: The upper atmospheres of Uranus and Neptune are known to be inexplicably hot, suggesting significant <br>" 
            "  energy input that could lead to a more extended thermosphere than expected based solely on solar heating.<br>" 
            "* Estimated Height: The thermosphere on Neptune likely extends a significant distance above the 1-bar radius.<br>" 
            "  * The thermosphere begins at pressures below 10^-^5 to 10^-^4 bars (1 to 10 Pa).<br>" 
            "  * Barometric Formula: We'll use a simplified version of the barometric formula, which relates pressure and altitude in <br>" 
            "    an atmosphere.<br>" 
            "    * The pressure at a certain altitude in an atmosphere is equal to the pressure at a reference altitude multiplied <br>" 
            "      by the natural exponential function raised to the power of the negative of the altitude difference divided by the <br>" 
            "      atmospheric scale height.<br>" 
            "    * This exponential relationship is fundamental to how pressure changes with altitude in an atmosphere.<br>" 
            "    * The negative sign indicates that pressure generally decreases as altitude increases.<br>" 
            "    * The atmospheric scale height is a characteristic distance for a particular atmosphere. It's the vertical distance <br>" 
            "      over which the pressure decreases by a factor of 'e'. It depends on the gravity and temperature of the atmosphere.<br>" 
            "  * The pressure level of 5 Pa is estimated to be at a radius fraction of approximately 1.008 of Neptune's radius (1-bar).<br>" 
            "  * The pressure level of 1 Pa is estimated to be at a radius fraction of approximately 1.0091 of Neptune's radius. This <br>" 
            "    is an estimate using a simplified model. At these very low pressures, the actual temperature profile and thus the scale <br>" 
            "    height can deviate from the average value used, potentially affecting the accuracy of this calculation.<br>" 
            "  * Isothermal Assumption: The simple barometric formula assumes a constant temperature with altitude, which is not entirely <br>" 
            "    accurate for Neptune's atmosphere, especially across different layers. However, it provides a reasonable approximation.<br>" 
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * NEPTUNE_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Neptune: {layer_info['name']}"

    shell_trace = go.Scatter3d(
        x=x, y=y, z=z,
        mode='markers',
        marker=dict(
            size=3.0,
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

# Source: Voyager 2 Mission Archive (NASA/JPL); Ness et al. (1989, Science);
# Source+: 47 deg tilt and 0.55 R_N offset discovered by Voyager 2, 1989.
neptune_magnetosphere_info = (

            "Magnetosphere: Neptune possesses a significant and unusual magnetosphere. Unlike Earth's magnetic field, which is <br>" 
            "roughly aligned with its rotational axis, Neptune's magnetic axis is tilted by about 47 degrees relative to its rotation <br>" 
            "axis and offset from the planet's center by a considerable fraction of its radius. This creates a complex and dynamic <br>" 
            "magnetic environment. The magnetosphere traps charged particles from the solar wind and accelerates them to high energies."                     
)

# Fixed create_neptune_magnetosphere function
def create_neptune_magnetosphere(center_position=(0, 0, 0), sun_position=(0, 0, 0)):
    """Creates Neptune's main magnetosphere structure with proper tilt and offset.

    Phase C4: rotated to face the actual Sun direction via
    rotate_to_sunward(). magnetic_tilt_deg=0 because the internal 47-deg
    tilt is already applied region-specifically below. Double-tilting
    would be a physics error.

    Module updated: May 2026 with Anthropic's Claude Opus 4.7
    """
    # Parameters for magnetosphere components (in Neptune radii)
    params = {
        # Compressed sunward side - Neptune's bow shock standoff distance
        'sunward_distance': 26.5,  # Source: Ness et al. 1989, V2 -- magnetopause 26.5 R_N (34.9 was the bow-shock value, mistakenly used here). Required for shock nest.
        
        # Equatorial extension (wider than polar)
        'equatorial_radius': 40,  # Typical equatorial extension
        'polar_radius': 25,       # Polar extension is smaller
        
        # Magnetotail parameters
        'tail_length': 600,       # Neptune's tail extends far downstream
        'tail_base_radius': 60,   # Radius at the base of the tail, based on modeling
        'tail_end_radius': 120,   # Radius at the end of the tail, based on modeling
    }
    
    # Scale everything by Neptune's radius in AU
    for key in params:
        params[key] *= NEPTUNE_RADIUS_AU
    
    # Create magnetosphere main shape
    x, y, z = create_magnetosphere_shape(params)
    
    # Convert to numpy arrays for efficient rotation
    x = np.array(x)
    y = np.array(y)
    z = np.array(z)
    
    # Apply Neptune's magnetic field offset (0.55 Neptune radii, mostly northward)
    # The offset is applied before rotation to properly represent the field
    offset_distance = 0.55 * NEPTUNE_RADIUS_AU
    
    # Apply the offset primarily in the z-direction (northward)
    # with small components in x and y to match observations
    z = z + (0.5 * offset_distance)  # Major component of offset in z
    x = x + (0.2 * offset_distance)  # Minor component in x
    y = y + (0.1 * offset_distance)  # Minor component in y
    
    # Identify internal vs external magnetosphere regions
    bow_shock_mask = x < 0
    tail_mask = x > params['tail_length'] * 0.4  # Far tail
    internal_mask = ~(bow_shock_mask | tail_mask)
    
    # Store regions separately
    bow_shock_x = x[bow_shock_mask]
    bow_shock_y = y[bow_shock_mask]
    bow_shock_z = z[bow_shock_mask]
    
    tail_x = x[tail_mask]
    tail_y = y[tail_mask]
    tail_z = z[tail_mask]
    
    internal_x = x[internal_mask]
    internal_y = y[internal_mask]
    internal_z = z[internal_mask]
    
    # Apply Neptune's magnetic field rotations to internal magnetosphere only
    # First, tilt around the y-axis to implement the main magnetic axis tilt
    magnetic_tilt = np.radians(47)
    int_x1, int_y1, int_z1 = rotate_points(internal_x, internal_y, internal_z, magnetic_tilt, 'y')
    
    # Second rotation to match the observed orientation (around z-axis)
    azimuthal_angle = np.radians(60)  # Estimated angle based on Voyager data
    int_x2, int_y2, int_z2 = rotate_points(int_x1, int_y1, int_z1, azimuthal_angle, 'z')
    
    # For the tail region, apply a partial rotation to create a smooth transition
    tail_fraction = 0.3  # Partial effect of Neptune's field on tail
    tail_x1, tail_y1, tail_z1 = rotate_points(tail_x, tail_y, tail_z, magnetic_tilt * tail_fraction, 'y')
    tail_x2, tail_y2, tail_z2 = rotate_points(tail_x1, tail_y1, tail_z1, azimuthal_angle * tail_fraction, 'z')
    
    # Recombine the components
    x_final = np.concatenate([bow_shock_x, int_x2, tail_x2])
    y_final = np.concatenate([bow_shock_y, int_y2, tail_y2])
    z_final = np.concatenate([bow_shock_z, int_z2, tail_z2])

    # Phase C4 NEW: rotate to face actual Sun direction.
    # magnetic_tilt_deg=0 because the internal 47-deg tilt is already
    # applied above (region-specific rotation on lines 530-547).
    # Double-tilting would be a physics error.
    x_final, y_final, z_final = rotate_to_sunward(
        x_final, y_final, z_final,
        center_position=center_position,
        sun_position=sun_position,
        magnetic_tilt_deg=0,
    )
    
    # Unpack center position
    center_x, center_y, center_z = center_position
    
    # Apply center position offset to final coordinates
    x_final = x_final + center_x
    y_final = y_final + center_y
    z_final = z_final + center_z
    
    # Create main magnetosphere trace
    traces = [
        go.Scatter3d(
            x=x_final, y=y_final, z=z_final,
            mode='markers',
            marker=dict(
                size=2.0,
                color='rgb(30, 136, 229)',  # More appropriate blue for Neptune
                opacity=0.3
            ),
            name='Neptune: Magnetosphere',
            legendgroup='Neptune: Magnetosphere',
            hoverinfo='skip',
            showlegend=True
        )
    ]

    # Phase C4: info marker at first point of sunward-rotated, offset geometry
    # Source: Ness et al. (1989) Science 246:1473 -- Voyager 2 magnetometer;
    # Source+: offset tilted dipole inclined 47 deg to rotation axis, displaced 0.55 R_N
    # Source+: from center. Confirmed NASA "30 Years Ago: Voyager 2 Explores Neptune" (2024).
    magnetosphere_text = (
        "Neptune's Magnetosphere: Unlike other planets, Neptune's magnetic field is dramatically tilted <br>"
        "(47 deg from its rotation axis) and significantly offset from the planet's center by more than <br>"
        "half a Neptune radius. This creates an extremely asymmetric magnetosphere that varies greatly <br>"
        "depending on Neptune's rotation (see the Dipole Cone for the dipole's sweep about the spin axis).<br><br>"
        "This envelope is a schematic shape, not a measured surface. Sourced to Voyager 2: the subsolar <br>"
        "magnetopause standoff (~26.5 R_N) and the 47 deg dipole tilt and 0.55 R_N offset (Ness et al. <br>"
        "1989). Approximate and generalized: the oblate cross-section and magnetotail dimensions are <br>"
        "representative values within Voyager-era literature ranges, and the dipole's drawn roll <br>"
        "direction is a fixed display choice (the rotation phase is not modeled).<br><br>"
        "Source: Voyager 2 Mission Archive (NASA/JPL); Ness et al. (1989, Science)."
    )

    traces.append(create_info_marker(
        x_final[0], y_final[0], z_final[0],
        'rgb(30, 136, 229)', f"Neptune: Magnetosphere<br><br>{magnetosphere_text}", 'Neptune: Magnetosphere'
    ))
    
    # Phase D2 (item 12, Option C): single open-square marker for the offset
    # magnetic center. The magnetosphere shape communicates the 47-deg tilt
    # and asymmetric geometry; the axis line and pole markers removed to
    # reduce legend clutter. The offset is the one insight the shape alone
    # cannot show -- Neptune's magnetic dipole center is displaced 0.55 radii
    # from the planet center (Voyager 2, 1989). Symbol: square-open per
    # marker convention -- magnetic field center is a structural position
    # (like a Lagrange point), not a celestial body. May 2026 update.
    mag_center_x = center_x + 0.2 * offset_distance
    mag_center_y = center_y + 0.1 * offset_distance
    mag_center_z = center_z + 0.5 * offset_distance
    traces.append(go.Scatter3d(
        x=[mag_center_x], y=[mag_center_y], z=[mag_center_z],
        mode='markers',
        marker=dict(size=10, color='yellow', symbol='square-open'),
        name='Neptune: Magnetic Field Center',
        legendgroup='Neptune: Magnetosphere',
        text=["Neptune: Magnetic Field Center<br><br>"
              "Neptune's magnetic field center is offset ~0.55 radii from the<br>"
              "planet center (Voyager 2, 1989). Combined with the 47-degree<br>"
              "tilt between magnetic and rotation axes, this creates the most<br>"
              "asymmetric magnetosphere in the solar system."],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    ))
   
    # ------------------------------------------------------------------
    # Bow shock (conic-section model via shared builder).
    # Module updated: June 2026 with Anthropic's Claude Opus 4.8.
    # ------------------------------------------------------------------
    bs_standoff = 34.9 * NEPTUNE_RADIUS_AU  # Source: Ness et al. 1989, Voyager 2 (single flyby, single-epoch)
    bs_x, bs_y, bs_z = create_bow_shock_shape(
        bs_standoff, width=bs_standoff * 1.6, eccentricity=1.05
    )
    bs_x, bs_y, bs_z = np.array(bs_x), np.array(bs_y), np.array(bs_z)
    bs_x, bs_y, bs_z = rotate_to_sunward(
        bs_x, bs_y, bs_z, center_position=center_position, sun_position=sun_position
    )
    bs_cx, bs_cy, bs_cz = center_position
    bs_x = bs_x + bs_cx
    bs_y = bs_y + bs_cy
    bs_z = bs_z + bs_cz
    bs_km = bs_standoff * KM_PER_AU
    bs_text = (
        "Neptune: Bow Shock<br><br>"
        "Subsolar standoff ~34.9 R_N "
        f"({bs_km:,.0f} km / {bs_standoff:.4f} AU).<br>"
        "Source: Ness et al. 1989, Voyager 2 (single flyby, single-epoch).<br>"
        "Conic-section MODEL: standoff distance is sourced; the flank shape is "
        "schematic (eccentricity 1.05, illustrative). In animations the shock "
        "is fixed at the animation start.<br>"
        "The Bow Shock points towards the Sun along the X-axis. The XY plane is the ecliptic."
    )
    traces.append(
        go.Scatter3d(
            x=bs_x, y=bs_y, z=bs_z,
            mode='markers',
            marker=dict(size=1.5, color='rgb(255, 200, 150)', opacity=0.2),
            name='Neptune: Bow Shock',
            legendgroup='Neptune: Bow Shock',
            hoverinfo='skip',
            showlegend=True,
        )
    )
    traces.append(create_info_marker(
        bs_x[0], bs_y[0], bs_z[0],
        'rgb(255, 200, 150)', bs_text, 'Neptune: Bow Shock'
    ))

    return traces

def create_neptune_magnetic_poles(center_position, offset_distance, tilt, azimuth):
    """Creates a simplified visualization of Neptune's magnetic poles and axis.

    DEPRECATED (D2 Option C, May 2026): This function is no longer called.
    The D2 sweep replaced the multi-trace magnetic-axis visualization with a
    single diamond marker rendered inline inside
    create_neptune_magnetosphere() at the offset magnetic center (~0.55
    Neptune radii, 47 deg tilt; Voyager 2, 1989). Retained in source for
    historical reference. The post-D2 inventory script flags this function's
    four showlegend=True traces; that flagging is expected and harmless.
    """
    center_x, center_y, center_z = center_position
    
    # Start with offset magnetic center
    mag_center_x = center_x + (0.2 * offset_distance)
    mag_center_y = center_y + (0.1 * offset_distance)
    mag_center_z = center_z + (0.5 * offset_distance)
    
    # Create axis points (north and south poles at 20 Neptune radii from magnetic center for better visibility)
    axis_length = 20 * NEPTUNE_RADIUS_AU
    
    # Initial axis points along z-axis - already as numpy arrays for rotate_points
    north_x = np.array([0])
    north_y = np.array([0])
    north_z = np.array([axis_length])
    
    south_x = np.array([0])
    south_y = np.array([0])
    south_z = np.array([-axis_length])
    
    # Apply tilts to match Neptune's magnetic field orientation
    # First y-axis tilt
    north_x, north_y, north_z = rotate_points(north_x, north_y, north_z, tilt, 'y')
    south_x, south_y, south_z = rotate_points(south_x, south_y, south_z, tilt, 'y')
    
    # Then z-axis rotation
    north_x, north_y, north_z = rotate_points(north_x, north_y, north_z, azimuth, 'z')
    south_x, south_y, south_z = rotate_points(south_x, south_y, south_z, azimuth, 'z')
    
    # Add to magnetic center offset (keeping as arrays)
    north_x = north_x[0] + mag_center_x  # Extract the single value from the array
    north_y = north_y[0] + mag_center_y
    north_z = north_z[0] + mag_center_z
    
    south_x = south_x[0] + mag_center_x
    south_y = south_y[0] + mag_center_y
    south_z = south_z[0] + mag_center_z
    
    traces = []
    
    # Create magnetic center marker
    mag_center_trace = go.Scatter3d(
        x=[mag_center_x],
        y=[mag_center_y],
        z=[mag_center_z],
        mode='markers',
        marker=dict(
            size=8,  # Larger for visibility
            color='yellow',
            symbol='diamond'
        ),
        name='Neptune: Magnetic Field Center',
        text=["Neptune's magnetic field center is offset by ~0.55 Neptune radii from the planet's center<br>"
              "Neptune has one of the most unusual magnetic fields in our solar system. Unlike Earth, where the magnetic field is <br>" 
              "roughly aligned with the rotation axis, Neptune's magnetic field is:<br>" 
              "* Tilted by approximately 47 degrees relative to its rotation axis.<br>" 
              "* Significantly offset from the planet's center by about 0.55 Neptune radii.<br>" 
              "This creates the seemingly contradictory visualization you're seeing, where:<br>" 
              "* The magnetosphere's bow shock and tail are oriented relative to the solar wind (with the bow shock facing the Sun <br>" 
              "  direction)<br>" 
              "* The magnetic axis (yellow dashed line) and poles (blue and red markers) appear misaligned with this overall <br>" 
              "  magnetosphere structure.<br>" 
              "* This unusual configuration creates a highly dynamic and complex magnetosphere that varies dramatically as Neptune <br>" 
              "  rotates. The magnetic field's significant tilt and offset cause it to \"wobble\" in space during Neptune's rotation, <br>" 
              "  creating unique interactions with the solar wind.<br>" 
              "* What you're seeing is scientifically accurate - Neptune's magnetic field is genuinely this unusual and asymmetric! <br>" 
              "  This configuration was discovered by Voyager 2 during its 1989 flyby and remains one of Neptune's most intriguing characteristics."],
        hovertemplate='%{text}<extra></extra>',
        showlegend=True
    )
    traces.append(mag_center_trace)
    
    # Create magnetic axis line
    axis_trace = go.Scatter3d(
        x=[north_x, mag_center_x, south_x],
        y=[north_y, mag_center_y, south_y],
        z=[north_z, mag_center_z, south_z],
        mode='lines',
        line=dict(
            color='yellow',
            width=6,  # Thicker for visibility
            dash='dash'
        ),
        name='Neptune: Magnetic Axis',
        text=["Neptune's magnetic axis is tilted 47 deg from its rotation axis"] * 3,
        hovertemplate='%{text}<extra></extra>',
        showlegend=True
    )
    traces.append(axis_trace)
    
    # Create north magnetic pole marker
    north_pole_trace = go.Scatter3d(
        x=[north_x],
        y=[north_y],
        z=[north_z],
        mode='markers',
        marker=dict(
            size=10,  # Larger for visibility
            color='blue',
            symbol='circle'
        ),
        name='Neptune: North Magnetic Pole',
        text=["Neptune's north magnetic pole"],
        hovertemplate='%{text}<extra></extra>',
        showlegend=True
    )
    traces.append(north_pole_trace)
    
    # Create south magnetic pole marker
    south_pole_trace = go.Scatter3d(
        x=[south_x],
        y=[south_y],
        z=[south_z],
        mode='markers',
        marker=dict(
            size=10,  # Larger for visibility
            color='red', 
            symbol='circle'
        ),
        name='Neptune: South Magnetic Pole',
        text=["Neptune's south magnetic pole"],
        hovertemplate='%{text}<extra></extra>',
        showlegend=True
    )
    traces.append(south_pole_trace)
    
    return traces


neptune_radiation_belts_info = (
                "Zones of trapped high-energy particles in neptune's magnetosphere"                     
)

def create_neptune_radiation_belts(center_position=(0, 0, 0)):
    """Creates Neptune's radiation belts with proper structure reflecting the complex magnetospheric environment."""
    # Source: Voyager 2 Mission Archive (NASA/JPL); Ness et al. (1989, Science);
    # Source+: Voyager 2 is the only spacecraft to visit Neptune; all belt parameters derive from 1989 flyby data.
    # Source+: Belt locations (1.2-2.5 R_N inner, 3.5 R_N electron, 6.0 R_N plasma sheet, 4.2 R_N cusps) confirmed.
    # Source+: Belt names and descriptions based on current understanding
    belt_regions = [
        {
            'name': 'Proton-Rich Inner Belt',
            'distance': 1.8,  # Neptune radii from magnetic center
            'thickness': 0.5,  # Relative thickness
            'color': 'rgb(80, 180, 255)',  
            'opacity': 0.4,
            'description': "Neptune's innermost radiation belt is dominated by protons. Located approximately 1.2-2.5 Neptune <br>"
                          "radii from the center, it's influenced by Neptune's offset and tilted magnetic field. This region <br>"
                          "shows significant day/night asymmetry as Neptune rotates.<br><br>" 
                          "This implementation includes four distinct radiation regions: a proton-rich inner belt; a primary <br>" 
                          "electron belt; an outer plasma sheet region; a cusp region where solar wind particles directly enter.<br>" 
                          "* Adds field-aligned currents that represent important features in Neptune's magnetosphere, showing how <br>" 
                          "  charged particles flow along magnetic field lines.<br>" 
                          "* Creates more accurate geometric structures that reflect Neptune's complex magnetic environment: asymmetric <br>" 
                          "  shapes that account for the unusual magnetic field.<br>" 
                          "* Magnetotail stretching for the outer plasma sheet.<br>" 
                          "* Funnel-shaped polar cusps.<br>" 
                          "* Maintaining proper magnetic field geometry: 47 deg tilt from the rotation axis; 0.55 Neptune radii offset <br>" 
                          "  from the planet's center.<br>" 
                          "* Given the scarcity of direct measurements, this represents our best current understanding based on Voyager 2 <br>" 
                          "  data and subsequent scientific analysis."
        },
        {
            'name': 'Primary Electron Belt',
            'distance': 3.5,  # Neptune radii from magnetic center
            'thickness': 0.6,  # Relative thickness
            'color': 'rgb(120, 150, 230)',  
            'opacity': 0.35,
            'description': "Neptune's middle radiation region contains high-energy electrons. This belt shows notable <br>"
                          "variations in intensity with longitude due to Neptune's unusual magnetic field geometry. <br>"
                          "The trapped electron fluxes here are surprisingly intense, comparable to Earth's electron belts.<br><br>"
                          "This implementation includes four distinct radiation regions: a proton-rich inner belt; a primary <br>" 
                          "electron belt; an outer plasma sheet region; a cusp region where solar wind particles directly enter.<br>" 
                          "* Adds field-aligned currents that represent important features in Neptune's magnetosphere, showing how <br>" 
                          "  charged particles flow along magnetic field lines.<br>" 
                          "* Creates more accurate geometric structures that reflect Neptune's complex magnetic environment: asymmetric <br>" 
                          "  shapes that account for the unusual magnetic field.<br>" 
                          "* Magnetotail stretching for the outer plasma sheet.<br>" 
                          "* Funnel-shaped polar cusps.<br>" 
                          "* Maintaining proper magnetic field geometry: 47 deg tilt from the rotation axis; 0.55 Neptune radii offset <br>" 
                          "  from the planet's center.<br>" 
                          "* Given the scarcity of direct measurements, this represents our best current understanding based on Voyager 2 <br>" 
                          "  data and subsequent scientific analysis."                          
        },
        {
            'name': 'Outer Plasma Sheet',
            'distance': 6.0,  # Neptune radii from magnetic center
            'thickness': 0.8,  # Relative thickness
            'color': 'rgb(150, 130, 210)',  
            'opacity': 0.3,
            'description': "This transition region between the trapped radiation and the magnetotail contains a mix of charged <br>"
                          "particles. Its structure is highly dynamic and asymmetric, with its shape constantly changing as <br>"
                          "Neptune rotates and the solar wind conditions vary.<br><br>"
                          "This implementation includes four distinct radiation regions: a proton-rich inner belt; a primary <br>" 
                          "electron belt; an outer plasma sheet region; a cusp region where solar wind particles directly enter.<br>" 
                          "* Adds field-aligned currents that represent important features in Neptune's magnetosphere, showing how <br>" 
                          "  charged particles flow along magnetic field lines.<br>" 
                          "* Creates more accurate geometric structures that reflect Neptune's complex magnetic environment: asymmetric <br>" 
                          "  shapes that account for the unusual magnetic field.<br>" 
                          "* Magnetotail stretching for the outer plasma sheet.<br>" 
                          "* Funnel-shaped polar cusps.<br>" 
                          "* Maintaining proper magnetic field geometry: 47 deg tilt from the rotation axis; 0.55 Neptune radii offset <br>" 
                          "  from the planet's center.<br>" 
                          "* Given the scarcity of direct measurements, this represents our best current understanding based on Voyager 2 <br>" 
                          "  data and subsequent scientific analysis."
        },
        {
            'name': 'Cusp Region',
            'distance': 4.2,  # Neptune radii from magnetic center
            'thickness': 0.4,  # Relative thickness
            'color': 'rgb(200, 150, 180)',  
            'opacity': 0.25,
            'variable_offset': True,  # Special handling for cusp region
            # Source: Ness et al. (1989) Science 246, 1473 -- Voyager 2 magnetometer:
            # Source+: Neptune dipole 47 deg tilt, 0.55 R_N offset from center.
            'description': "The polar cusps represent funnel-shaped openings where solar wind particles can directly access <br>"
                          "Neptune's magnetosphere. Due to Neptune's tilted magnetic field, these regions demonstrate complex <br>"
                          "behavior and vary dramatically with the planet's rotation.<br><br>"
                          "This implementation includes four distinct radiation regions: a proton-rich inner belt; a primary <br>" 
                          "electron belt; an outer plasma sheet region; a cusp region where solar wind particles directly enter.<br>" 
                          "* Adds field-aligned currents that represent important features in Neptune's magnetosphere, showing how <br>" 
                          "  charged particles flow along magnetic field lines.<br>" 
                          "* Creates more accurate geometric structures that reflect Neptune's complex magnetic environment: asymmetric <br>" 
                          "  shapes that account for the unusual magnetic field.<br>" 
                          "* Magnetotail stretching for the outer plasma sheet.<br>" 
                          "* Funnel-shaped polar cusps.<br>" 
                          "* Maintaining proper magnetic field geometry: 47 deg tilt from the rotation axis; 0.55 Neptune radii offset <br>" 
                          "  from the planet's center.<br>" 
                          "* Given the scarcity of direct measurements, this represents our best current understanding based on Voyager 2 <br>" 
                          "  data and subsequent scientific analysis."
        }
    ]
    
    # Unpack center position
    center_x, center_y, center_z = center_position
    
    # Apply magnetic field offset (about 0.55 Neptune radii, offset from center)
    offset_distance = 0.55 * NEPTUNE_RADIUS_AU
    magnetic_center_x = center_x + (0.2 * offset_distance)
    magnetic_center_y = center_y + (0.1 * offset_distance)
    magnetic_center_z = center_z + (0.5 * offset_distance)
    
    # Neptune's magnetic axis tilt in radians (47 degrees from rotation axis)
    magnetic_tilt = np.radians(47)
    
    # Additional rotation to match the observed orientation
    azimuthal_angle = np.radians(60)  # Based on Voyager data
    
    traces = []
    
    for belt in belt_regions:
        belt_x = []
        belt_y = []
        belt_z = []
        
        n_points = 90  # More points for smoother appearance
        n_rings = 6    # More rings for better volume representation
        
        # Scale distances by Neptune's radius in AU
        belt_distance = belt['distance'] * NEPTUNE_RADIUS_AU
        belt_thickness = belt['thickness'] * NEPTUNE_RADIUS_AU
        
        for i_ring in range(n_rings):
            # Vary the radius slightly to create thickness
            radius_offset = (i_ring / (n_rings-1) - 0.5) * belt_thickness
            ring_radius = belt_distance + radius_offset
            
            for j in range(n_points):
                angle = (j / n_points) * 2 * np.pi
                
                # Create a belt around magnetic field axis
                x = ring_radius * np.cos(angle)
                y = ring_radius * np.sin(angle)
                
                # For the cusp region, create a more funnel-like shape
                if belt.get('variable_offset', False):
                    # Create funnel-like shape pointing in the magnetic field direction
                    z_scale = 0.4 * ring_radius * (1 + 0.5 * np.cos(angle))
                    z = z_scale * np.sin(angle)
                    
                    # Add distortion to create cusp-like features
                    if np.abs(np.sin(angle)) > 0.7:
                        z = z * 1.5
                else:
                    # For regular belts, add variation to create a more realistic shape
                    z_scale = 0.2 * ring_radius
                    z = z_scale * np.sin(2 * angle)
                    
                    # Add some longitudinal variation to reflect Neptune's complex field
                    variation = 0.15 * ring_radius * np.sin(3 * angle)
                    x += variation * np.cos(angle + np.pi/4)
                    y += variation * np.sin(angle + np.pi/4)
                
                belt_x.append(x)
                belt_y.append(y)
                belt_z.append(z)
        
        # Convert to numpy arrays for efficient rotation
        belt_x = np.array(belt_x)
        belt_y = np.array(belt_y)
        belt_z = np.array(belt_z)
        
        # First apply rotation around y-axis for magnetic tilt
        x_rotated1, y_rotated1, z_rotated1 = rotate_points(belt_x, belt_y, belt_z, magnetic_tilt, 'y')
        
        # Then apply rotation around z-axis for azimuthal orientation
        x_rotated2, y_rotated2, z_rotated2 = rotate_points(x_rotated1, y_rotated1, z_rotated1, azimuthal_angle, 'z')
        
        # Apply additional distortions for more complex shapes
        # For outer plasma sheet, create magnetotail-like extension
        if belt['name'] == 'Outer Plasma Sheet':
            # Apply a gradient to simulate magnetotail stretching
            stretch_factor = 1.0 + 0.8 * np.clip(-x_rotated2/belt_distance, 0, 1.5)
            x_rotated2 = x_rotated2 * stretch_factor
            
            # Add some flaring to the tail
            tail_factor = np.clip(-x_rotated2/belt_distance, 0, 1)
            y_rotated2 = y_rotated2 * (1 + 0.3 * tail_factor)
            z_rotated2 = z_rotated2 * (1 + 0.3 * tail_factor)
        
        # Apply magnetic center offset
        x_final = x_rotated2 + magnetic_center_x
        y_final = y_rotated2 + magnetic_center_y
        z_final = z_rotated2 + magnetic_center_z
        
        # Create hover information arrays
        
        # Create the trace
        traces.append(
            go.Scatter3d(
                x=x_final,
                y=y_final,
                z=z_final,
                mode='markers',
                marker=dict(
                    size=2.0,
                    color=belt['color'],
                    opacity=belt['opacity']
                ),
                name=f"Neptune: {belt['name']}",
                legendgroup=f"Neptune: {belt['name']}",
                hoverinfo='skip',
                showlegend=True
            )
        )
        traces.append(create_info_marker(
            x_final[0], y_final[0], z_final[0],
            belt['color'], f"Neptune: {belt['name']}<br><br>{belt['description']}", f"Neptune: {belt['name']}"
        ))
    
    # Add field-aligned current visualization connecting regions
    # These are important features in Neptune's dynamic magnetosphere
    current_traces = create_field_aligned_currents(magnetic_center_x, magnetic_center_y, magnetic_center_z, 
                                                 magnetic_tilt, azimuthal_angle)
    traces.extend(current_traces)

    return traces

def create_field_aligned_currents(mag_center_x, mag_center_y, mag_center_z, tilt, azimuth):
    """Creates visualization of field-aligned currents in Neptune's magnetosphere."""
    # These are electric currents that flow along magnetic field lines
    # and are important features of planetary magnetospheres
    
    traces = []
    
    # Define parameters for currents
    current_params = [
        {
            'start_radius': 2.0 * NEPTUNE_RADIUS_AU,
            'end_radius': 5.0 * NEPTUNE_RADIUS_AU,
            'angle_range': (np.pi/4, 3*np.pi/4),  # Angular sector for current
            'color': 'rgb(200, 200, 255)',
            'name': 'Dusk Field-Aligned Current',
            'description': ("Field-aligned currents are channels of charged particles flowing along magnetic field lines. <br>"
                           "In Neptune's complex magnetic environment, these currents connect different regions of the magnetosphere <br>"
                           "and play an important role in energy transfer. The dusk sector currents flow in the evening "
                           "side of the planet's magnetosphere.")
        },
        {
            'start_radius': 2.0 * NEPTUNE_RADIUS_AU,
            'end_radius': 5.0 * NEPTUNE_RADIUS_AU,
            'angle_range': (5*np.pi/4, 7*np.pi/4),  # Angular sector for current
            'color': 'rgb(200, 200, 255)',
            'name': 'Dawn Field-Aligned Current',
            'description': ("Field-aligned currents are channels of charged particles flowing along magnetic field lines. <br>"
                           "In Neptune's complex magnetic environment, these currents connect different regions of the magnetosphere <br>"
                           "and play an important role in energy transfer. The dawn sector currents flow in the morning "
                           "side of the planet's magnetosphere.")
        }
    ]
    
    for params in current_params:
        current_x = []
        current_y = []
        current_z = []
        
        # Number of field lines and points per line
        n_lines = 15
        n_points = 20
        
        for i in range(n_lines):
            # Vary the angle within the specified range
            angle_range = params['angle_range']
            angle = angle_range[0] + (angle_range[1] - angle_range[0]) * (i / (n_lines-1))
            
            # Create points along a curved field line
            for j in range(n_points):
                # Parametric position along the field line (0 to 1)
                t = j / (n_points-1)
                
                # Calculate radius that follows magnetic field line shape
                radius = params['start_radius'] + (params['end_radius'] - params['start_radius']) * t
                
                # Add curvature to field line
                angle_offset = 0.4 * np.sin(np.pi * t)  # Max 0.4 radians (~23 deg) curvature
                current_angle = angle + angle_offset
                
                # Calculate position
                x = radius * np.cos(current_angle)
                y = radius * np.sin(current_angle)
                z = radius * 0.5 * np.sin(np.pi * t)  # Add some z-variation
                
                current_x.append(x)
                current_y.append(y)
                current_z.append(z)
        
        # Convert to numpy arrays for rotation
        current_x = np.array(current_x)
        current_y = np.array(current_y)
        current_z = np.array(current_z)
        
        # Apply rotations to align with magnetic field
        # First apply rotation around y-axis for magnetic tilt
        x_rot1, y_rot1, z_rot1 = rotate_points(current_x, current_y, current_z, tilt, 'y')
        
        # Then apply rotation around z-axis for azimuthal orientation
        x_rot2, y_rot2, z_rot2 = rotate_points(x_rot1, y_rot1, z_rot1, azimuth, 'z')
        
        # Apply magnetic center offset
        x_final = x_rot2 + mag_center_x
        y_final = y_rot2 + mag_center_y
        z_final = z_rot2 + mag_center_z
        
        # Create hover text and customdata arrays for consistency with other traces
        
        # Create the trace with very small markers to create a line-like effect
        traces.append(
            go.Scatter3d(
                x=x_final,
                y=y_final,
                z=z_final,
                mode='markers',
                marker=dict(
                    size=1.0,
                    color=params['color'],
                    opacity=0.3
                ),
                name=f"Neptune: {params['name']}",
                legendgroup=f"Neptune: {params['name']}",
                hoverinfo='skip',
                showlegend=True
            )
        )
        traces.append(create_info_marker(
            x_final[0], y_final[0], z_final[0],
            params.get('color', 'rgb(200, 200, 255)'),
            f"Neptune: {params['name']}<br><br>{params['description']}", f"Neptune: {params['name']}"
        ))
    
    return traces
    
# Source: NASA Planetary Ring Node; Smith et al. (1989, Science, Voyager 2 encounter);
# Source+: Neptune has 5 named rings (Galle, Le Verrier, Lassell, Arago, Adams) plus diffuse sheets.
# Source+: "13 known rings" is a high estimate; updated to 5 primary named rings per current consensus.
neptune_ring_system_info = (

                "Neptune has 5 named rings plus several diffuse dusty sheets. The rings are generally very narrow, dark (reflecting <br>"
                "very little light, similar to charcoal), and composed of dust and larger particles that are icy and darkened by rock. <br>"
                "The rings are grouped into two main systems:<br>" 
                "* Main Rings: Five named rings -- Galle, Le Verrier, Lassell, Arago, and Adams.<br>" 
                "* Outer Dusty Sheets: More distant, broad, diffuse regions of fine dust.<br>" 
                "While the main rings of Neptune are narrow bands, there are also broader, more diffuse rings made of dust. These <br>" 
                "dusty rings could be considered to have a more toroidal (donut-like) distribution of material compared to the thin, <br>" 
                "distinct main rings.<br>" 
                "* The main rings are relatively dense and have well-defined edges. They are composed mostly of larger, darker <br>" 
                "  particles, often described as being the color of charcoal.<br>" 
                "* The Adams Ring is the outermost and most prominent, containing five distinctive arc segments (Courage, Liberte, <br>" 
                "  Egalite 1 & 2, Fraternite) confined by orbital resonances with the moon Galatea.<br>" 
                "* The outer dusty sheets are much fainter and more diffuse than the main rings, composed of fine dust particles <br>" 
                "  likely fed by micrometeoroid impacts on Neptune's inner moons.<br>" 
                "* Composition: The main rings are primarily larger, dark particles, while the outer sheets are predominantly fine dust.<br>" 
                "* Structure: The main rings are narrow and well-defined, whereas the outer sheets are broad and diffuse.<br>" 
                "* Origin and Evolution: The dusty outer sheets are likely fed by dust kicked off Neptune's inner moons by <br>"
                "  micrometeoroid impacts.<br>" 
                "* Visual Characteristics: The main rings are dark and difficult to see, requiring specific observation techniques.<br>" 
                "In summary, while all are part of Neptune's ring system, the significant differences in composition, structure, and <br>" 
                "likely origin make it accurate to distinguish between the narrow, dark main rings and the broad, dusty outer sheets."
)

def create_neptune_ring_system(center_position=(0, 0, 0)):
    """
    Creates a visualization of Neptune's ring system with proper alignment.
    
    Parameters:
        center_position (tuple): (x, y, z) position of Neptune's center
        
    Returns:
        list: A list of plotly traces representing Neptune's ring components
        
    Notes:
        Neptune's ring system requires specific transformations to correctly align
        with its axial tilt (28.32 deg) and pole orientation. Unlike Uranus (which has
        an extreme axial tilt of ~98 deg), Neptune's rings require a different approach.
        
        The transformation uses:
        1. Standard orbital element rotations for each ring
        2. Application of Neptune's pole direction, constants_new.planet_poles['Neptune']
           (RA 299.505 deg, Dec 42.961 deg since Dec 6, 2026, L-558), read by
           idealized_orbits.orient_to_planet_pole
        3. Proper offsetting relative to Neptune's center
    """
    traces = []
    
    # Define Neptune's ring parameters in kilometers from Neptune's center
    # Then convert to Neptune radii, and finally to AU
    ring_params = {
        'galle_ring': {
            'inner_radius_km': 41900,  # Inner edge (in km from Neptune's center)
            'outer_radius_km': 42900,  # Outer edge (in km from Neptune's center)
            'thickness_km': 15,         # Approximate thickness
            'color': 'rgb(70, 70, 70)',  
            'opacity': 0.4,
            'name': 'Galle Ring (1989N3R)',
            # Source: NASA Planetary Ring Node; Smith et al. (1989); ~41,900-42,900 km, ~2,000 km wide confirmed.
            'description': (
                "Galle Ring (1989N3R): Neptune's innermost ring, located about 41,900-42,900 km from Neptune's center.<br>" 
                "* Named after Johann Gottfried Galle, who discovered Neptune in 1846.<br>" 
                "* Faint, relatively broad ring approximately 2,000 km in width.<br>" 
                "* Composed primarily of dust particles, giving it a diffuse appearance.<br>" 
                "* Relatively uniform, lacking the clumpy structure seen in some of Neptune's other rings.<br>"
                "* Discovery: First detected by Voyager 2 during its 1989 flyby mission.<br><br>" 
                "Unlike Triton, Neptune's rings lie in Neptune's equatorial plane, as is typical for planetary ring systems. This is <br>" 
                "due to the physical processes that form and maintain rings - they tend to settle into the equatorial plane due to the <br>" 
                "planet's rotational bulge. The other regular satellites of Neptune (like Proteus, Larissa, Galatea, and Despina) orbit <br>" 
                "in Neptune's equatorial plane, aligned with the rings. These inner moons play an important role in shepherding and <br>" 
                "maintaining the ring structure, particularly:<br>" 
                "* Galatea: This moon helps confine the Adams Ring and its distinctive arcs through orbital resonances.<br>" 
                "* Despina: Located near the Le Verrier Ring, it may help maintain its structure.<br>" 
                "* This misalignment between Triton and the rings/regular moons provides strong evidence for Triton's capture hypothesis <br>" 
                "  - it was likely an independent Kuiper Belt Object (similar to Pluto) that was captured by Neptune's gravity rather than <br>" 
                "  forming alongside Neptune like the other moons.<br>" 
                "* The contrast between the orderly, equatorial system of rings and regular moons versus Triton's highly inclined <br>" 
                "  orbit represents two different formation mechanisms in the same planetary system."
            )
        },
        
        'leverrier_ring': {
            'inner_radius_km': 53200,  # Inner edge (in km from Neptune's center)
            'outer_radius_km': 53200,  # Outer edge (in km from Neptune's center)
            'thickness_km': 110,       # Approximate thickness
            'color': 'rgb(75, 75, 75)',  
            'opacity': 0.5,
            'name': 'Leverrier Ring (1989N2R)',
            # Source: NASA Planetary Ring Node; Smith et al. (1989); ~53,200 km, ~110 km wide confirmed.
            'description': (
                "Leverrier Ring (1989N2R): A narrow, well-defined ring located about 53,200 km from Neptune's center.<br>" 
                "* Named after Urbain Le Verrier, who mathematically predicted Neptune's existence.<br>" 
                "* Approximately 110 km in width, much narrower than the Galle ring.<br>" 
                "* Higher density of material compared to the Galle ring, giving it a more defined appearance.<br>" 
                "* May have small embedded moonlets that help maintain its structure.<br>"
                "* Discovery: First detected by Voyager 2 during its 1989 flyby mission.<br><br>"
                "Unlike Triton, Neptune's rings lie in Neptune's equatorial plane, as is typical for planetary ring systems. This is <br>" 
                "due to the physical processes that form and maintain rings - they tend to settle into the equatorial plane due to the <br>" 
                "planet's rotational bulge. The other regular satellites of Neptune (like Proteus, Larissa, Galatea, and Despina) orbit <br>" 
                "in Neptune's equatorial plane, aligned with the rings. These inner moons play an important role in shepherding and <br>" 
                "maintaining the ring structure, particularly:<br>" 
                "* Galatea: This moon helps confine the Adams Ring and its distinctive arcs through orbital resonances.<br>" 
                "* Despina: Located near the Le Verrier Ring, it may help maintain its structure.<br>" 
                "* This misalignment between Triton and the rings/regular moons provides strong evidence for Triton's capture hypothesis <br>" 
                "  - it was likely an independent Kuiper Belt Object (similar to Pluto) that was captured by Neptune's gravity rather than <br>" 
                "  forming alongside Neptune like the other moons.<br>" 
                "* The contrast between the orderly, equatorial system of rings and regular moons versus Triton's highly inclined <br>" 
                "  orbit represents two different formation mechanisms in the same planetary system."
            )
        },
        
        'lassell_ring': {
            'inner_radius_km': 55400,  # Inner edge (in km from Neptune's center)
            'outer_radius_km': 57600,  # Outer edge (in km from Neptune's center)
            'thickness_km': 4000,      # Approximate thickness
            'color': 'rgb(70, 70, 75)',  
            'opacity': 0.3,
            'name': 'Lassell Ring',
            # Source: NASA Planetary Ring Node; Smith et al. (1989); plateau structure confirmed.
            'description': (
                "Lassell Ring: A broad, faint plateau-like ring region extending from about 55,400 to 57,600 km from Neptune's center.<br>" 
                "* Named after William Lassell, who discovered Neptune's largest moon Triton.<br>" 
                "* Sometimes described as a 'plateau' rather than a distinct ring.<br>" 
                "* Very faint, with a width of approximately 4,000 km.<br>" 
                "* Has a more diffuse, dusty composition.<br>"
                "* Connects the Leverrier and Arago rings, forming part of a broader ring system structure.<br><br>"
                "Unlike Triton, Neptune's rings lie in Neptune's equatorial plane, as is typical for planetary ring systems. This is <br>" 
                "due to the physical processes that form and maintain rings - they tend to settle into the equatorial plane due to the <br>" 
                "planet's rotational bulge. The other regular satellites of Neptune (like Proteus, Larissa, Galatea, and Despina) orbit <br>" 
                "in Neptune's equatorial plane, aligned with the rings. These inner moons play an important role in shepherding and <br>" 
                "maintaining the ring structure, particularly:<br>" 
                "* Galatea: This moon helps confine the Adams Ring and its distinctive arcs through orbital resonances.<br>" 
                "* Despina: Located near the Le Verrier Ring, it may help maintain its structure.<br>" 
                "* This misalignment between Triton and the rings/regular moons provides strong evidence for Triton's capture hypothesis <br>" 
                "  - it was likely an independent Kuiper Belt Object (similar to Pluto) that was captured by Neptune's gravity rather than <br>" 
                "  forming alongside Neptune like the other moons.<br>" 
                "* The contrast between the orderly, equatorial system of rings and regular moons versus Triton's highly inclined <br>" 
                "  orbit represents two different formation mechanisms in the same planetary system."
            )
        },
        
        'arago_ring': {
            'inner_radius_km': 57600,  # Inner edge (in km from Neptune's center)
            'outer_radius_km': 57600,  # Outer edge (in km from Neptune's center)
            'thickness_km': 100,       # Approximate thickness
            'color': 'rgb(80, 80, 85)',  
            'opacity': 0.4,
            'name': 'Arago Ring',
            # Source: NASA Planetary Ring Node; Smith et al. (1989); Voyager 2 data.
            'description': (
                "Arago Ring: A narrow ring located at the outer edge of the Lassell Ring, about 57,600 km from Neptune's center.<br>" 
                "* Named after Francois Arago, a French mathematician, physicist, and astronomer.<br>" 
                "* Approximately 100 km in width.<br>" 
                "* Less prominent than the Leverrier and Adams rings.<br>" 
                "* Discovery: First observed by Voyager 2 in 1989, though initially not designated as a separate ring.<br><br>"
                "Unlike Triton, Neptune's rings lie in Neptune's equatorial plane, as is typical for planetary ring systems. This is <br>" 
                "due to the physical processes that form and maintain rings - they tend to settle into the equatorial plane due to the <br>" 
                "planet's rotational bulge. The other regular satellites of Neptune (like Proteus, Larissa, Galatea, and Despina) orbit <br>" 
                "in Neptune's equatorial plane, aligned with the rings. These inner moons play an important role in shepherding and <br>" 
                "maintaining the ring structure, particularly:<br>" 
                "* Galatea: This moon helps confine the Adams Ring and its distinctive arcs through orbital resonances.<br>" 
                "* Despina: Located near the Le Verrier Ring, it may help maintain its structure.<br>" 
                "* This misalignment between Triton and the rings/regular moons provides strong evidence for Triton's capture hypothesis <br>" 
                "  - it was likely an independent Kuiper Belt Object (similar to Pluto) that was captured by Neptune's gravity rather than <br>" 
                "  forming alongside Neptune like the other moons.<br>" 
                "* The contrast between the orderly, equatorial system of rings and regular moons versus Triton's highly inclined <br>" 
                "  orbit represents two different formation mechanisms in the same planetary system."
            )
        },
        
        'adams_ring': {
            'inner_radius_km': 62932,  # Inner edge (in km from Neptune's center)
            'outer_radius_km': 62932,  # Outer edge (in km from Neptune's center)
            'thickness_km': 50,        # Approximate thickness, variable
            'color': 'rgb(85, 85, 85)',  
            'opacity': 0.6,
            'name': 'Adams Ring (1989N1R)',
            # Source: NASA Planetary Ring Node; Smith et al. (1989); arcs first detected from Earth 1984,
            # Source+: confirmed Voyager 2 1989; Galatea resonance confinement confirmed.
            'description': (
                "Adams Ring (1989N1R): Neptune's outermost and most prominent discrete ring, located about 62,930 km from Neptune's center.<br>" 
                "* Named after John Couch Adams, who independently predicted Neptune's existence around the same time as Le Verrier.<br>" 
                "* Has a variable width of approximately 35-50 km, but contains distinctive arc segments.<br>" 
                "* Contains five prominent arc segments (Courage, Liberte, Egalite 1 & 2, and Fraternite) that are denser than the rest of the ring.<br>" 
                "* These arcs are confined by gravitational resonances with the moon Galatea.<br>"
                "* Most studied of Neptune's rings, with observations from both Voyager 2 and Earth-based telescopes.<br>"
                "* Discovery: Its bright arcs were first detected from Earth in 1984, then confirmed by Voyager 2 in 1989.<br><br>"
                "Unlike Triton, Neptune's rings lie in Neptune's equatorial plane, as is typical for planetary ring systems. This is <br>" 
                "due to the physical processes that form and maintain rings - they tend to settle into the equatorial plane due to the <br>" 
                "planet's rotational bulge. The other regular satellites of Neptune (like Proteus, Larissa, Galatea, and Despina) orbit <br>" 
                "in Neptune's equatorial plane, aligned with the rings. These inner moons play an important role in shepherding and <br>" 
                "maintaining the ring structure, particularly:<br>" 
                "* Galatea: This moon helps confine the Adams Ring and its distinctive arcs through orbital resonances.<br>" 
                "* Despina: Located near the Le Verrier Ring, it may help maintain its structure.<br>" 
                "* This misalignment between Triton and the rings/regular moons provides strong evidence for Triton's capture hypothesis <br>" 
                "  - it was likely an independent Kuiper Belt Object (similar to Pluto) that was captured by Neptune's gravity rather than <br>" 
                "  forming alongside Neptune like the other moons.<br>" 
                "* The contrast between the orderly, equatorial system of rings and regular moons versus Triton's highly inclined <br>" 
                "  orbit represents two different formation mechanisms in the same planetary system."
            )
        },
        
        'adams_courage_arc': {
            'inner_radius_km': 62932,  # Inner edge (in km from Neptune's center)
            'outer_radius_km': 62932,  # Outer edge (in km from Neptune's center)
            'thickness_km': 50,        # Approximate thickness
            'arc_length': 4.0,         # Arc length in degrees
            'arc_center': 0,           # Center angle of the arc in degrees
            'color': 'rgb(200, 200, 200)',  
            'opacity': 0.7,
            'name': 'Courage Arc',
            # Source: NASA Planetary Ring Node; Smith et al. (1989); most unstable arc confirmed.
            'description': (
                "Courage Arc: The smallest and faintest of the five arcs in Neptune's Adams Ring.<br>" 
                "* Located within the Adams Ring at a distance of about 62,930 km from Neptune's center.<br>" 
                "* Spans approximately 1,000 km (4 deg of arc) along the ring.<br>" 
                "* Named after one of the three civic virtues from the motto of the French Republic.<br>"
                "* The least stable of the arcs, showing significant changes since its discovery.<br>"
                "* Discovery: First imaged by Voyager 2 in 1989.<br><br>"
                "Unlike Triton, Neptune's rings lie in Neptune's equatorial plane, as is typical for planetary ring systems. This is <br>" 
                "due to the physical processes that form and maintain rings - they tend to settle into the equatorial plane due to the <br>" 
                "planet's rotational bulge. The other regular satellites of Neptune (like Proteus, Larissa, Galatea, and Despina) orbit <br>" 
                "in Neptune's equatorial plane, aligned with the rings. These inner moons play an important role in shepherding and <br>" 
                "maintaining the ring structure, particularly:<br>" 
                "* Galatea: This moon helps confine the Adams Ring and its distinctive arcs through orbital resonances.<br>" 
                "* Despina: Located near the Le Verrier Ring, it may help maintain its structure.<br>" 
                "* This misalignment between Triton and the rings/regular moons provides strong evidence for Triton's capture hypothesis <br>" 
                "  - it was likely an independent Kuiper Belt Object (similar to Pluto) that was captured by Neptune's gravity rather than <br>" 
                "  forming alongside Neptune like the other moons.<br>" 
                "* The contrast between the orderly, equatorial system of rings and regular moons versus Triton's highly inclined <br>" 
                "  orbit represents two different formation mechanisms in the same planetary system."
            )
        },
        
        'adams_liberte_arc': {
            'inner_radius_km': 62932,  # Inner edge (in km from Neptune's center)
            'outer_radius_km': 62932,  # Outer edge (in km from Neptune's center)
            'thickness_km': 50,        # Approximate thickness
            'arc_length': 4.5,         # Arc length in degrees
            'arc_center': 8.0,         # Center angle of the arc in degrees
            'color': 'rgb(200, 200, 200)',  
            'opacity': 0.7,
            'name': 'Liberte Arc',
            # Source: NASA Planetary Ring Node; Smith et al. (1989); Voyager 2 data.
            'description': (
                "Liberte Arc: The second arc in Neptune's Adams Ring.<br>" 
                "* Located within the Adams Ring at a distance of about 62,930 km from Neptune's center.<br>" 
                "* Spans approximately 1,100 km (4.5 deg of arc) along the ring.<br>" 
                "* Named after 'Liberty' from the motto of the French Republic ('Liberty, Equality, Fraternity').<br>"
                "* Shows brightness variations along its length.<br>"
                "* Has shown evolutionary changes since its discovery, with variations in brightness and length.<br><br>"
                "Unlike Triton, Neptune's rings lie in Neptune's equatorial plane, as is typical for planetary ring systems. This is <br>" 
                "due to the physical processes that form and maintain rings - they tend to settle into the equatorial plane due to the <br>" 
                "planet's rotational bulge. The other regular satellites of Neptune (like Proteus, Larissa, Galatea, and Despina) orbit <br>" 
                "in Neptune's equatorial plane, aligned with the rings. These inner moons play an important role in shepherding and <br>" 
                "maintaining the ring structure, particularly:<br>" 
                "* Galatea: This moon helps confine the Adams Ring and its distinctive arcs through orbital resonances.<br>" 
                "* Despina: Located near the Le Verrier Ring, it may help maintain its structure.<br>" 
                "* This misalignment between Triton and the rings/regular moons provides strong evidence for Triton's capture hypothesis <br>" 
                "  - it was likely an independent Kuiper Belt Object (similar to Pluto) that was captured by Neptune's gravity rather than <br>" 
                "  forming alongside Neptune like the other moons.<br>" 
                "* The contrast between the orderly, equatorial system of rings and regular moons versus Triton's highly inclined <br>" 
                "  orbit represents two different formation mechanisms in the same planetary system."
            )
        },
        
        'adams_egalite1_arc': {
            'inner_radius_km': 62932,  # Inner edge (in km from Neptune's center)
            'outer_radius_km': 62932,  # Outer edge (in km from Neptune's center)
            'thickness_km': 50,        # Approximate thickness
            'arc_length': 4.2,         # Arc length in degrees
            'arc_center': 14.0,        # Center angle of the arc in degrees
            'color': 'rgb(200, 200, 200)',  
            'opacity': 0.7,
            'name': 'Egalite 1 Arc',
            # Source: NASA Planetary Ring Node; Smith et al. (1989); Voyager 2 data.
            'description': (
                "Egalite 1 Arc: One of two 'Equality' arcs in Neptune's Adams Ring.<br>" 
                "* Located within the Adams Ring at a distance of about 62,930 km from Neptune's center.<br>" 
                "* Spans approximately 1,000 km (4.2 deg of arc) along the ring.<br>" 
                "* Named after 'Equality' from the motto of the French Republic.<br>"
                "* Together with Egalite 2, forms a pair of similar arcs separated by a small gap.<br>"
                "* Has shown some changes in structure since the Voyager 2 observations.<br><br>"
                "Unlike Triton, Neptune's rings lie in Neptune's equatorial plane, as is typical for planetary ring systems. This is <br>" 
                "due to the physical processes that form and maintain rings - they tend to settle into the equatorial plane due to the <br>" 
                "planet's rotational bulge. The other regular satellites of Neptune (like Proteus, Larissa, Galatea, and Despina) orbit <br>" 
                "in Neptune's equatorial plane, aligned with the rings. These inner moons play an important role in shepherding and <br>" 
                "maintaining the ring structure, particularly:<br>" 
                "* Galatea: This moon helps confine the Adams Ring and its distinctive arcs through orbital resonances.<br>" 
                "* Despina: Located near the Le Verrier Ring, it may help maintain its structure.<br>" 
                "* This misalignment between Triton and the rings/regular moons provides strong evidence for Triton's capture hypothesis <br>" 
                "  - it was likely an independent Kuiper Belt Object (similar to Pluto) that was captured by Neptune's gravity rather than <br>" 
                "  forming alongside Neptune like the other moons.<br>" 
                "* The contrast between the orderly, equatorial system of rings and regular moons versus Triton's highly inclined <br>" 
                "  orbit represents two different formation mechanisms in the same planetary system."
            )
        },
        
        'adams_egalite2_arc': {
            'inner_radius_km': 62932,  # Inner edge (in km from Neptune's center)
            'outer_radius_km': 62932,  # Outer edge (in km from Neptune's center)
            'thickness_km': 50,        # Approximate thickness
            'arc_length': 4.0,         # Arc length in degrees
            'arc_center': 22.0,        # Center angle of the arc in degrees
            'color': 'rgb(200, 200, 200)',  
            'opacity': 0.7,
            'name': 'Egalite 2 Arc',
            # Source: NASA Planetary Ring Node; Smith et al. (1989); Voyager 2 data.
            'description': (
                "Egalite 2 Arc: The second 'Equality' arc in Neptune's Adams Ring.<br>" 
                "* Located within the Adams Ring at a distance of about 62,930 km from Neptune's center.<br>" 
                "* Spans approximately 1,000 km (4 deg of arc) along the ring.<br>" 
                "* Named after 'Equality' from the motto of the French Republic.<br>"
                "* Follows closely after Egalite 1, separated by a small gap.<br>"
                "* The pair of Egalite arcs may be maintained by resonances with nearby moons.<br><br>"
                "Unlike Triton, Neptune's rings lie in Neptune's equatorial plane, as is typical for planetary ring systems. This is <br>" 
                "due to the physical processes that form and maintain rings - they tend to settle into the equatorial plane due to the <br>" 
                "planet's rotational bulge. The other regular satellites of Neptune (like Proteus, Larissa, Galatea, and Despina) orbit <br>" 
                "in Neptune's equatorial plane, aligned with the rings. These inner moons play an important role in shepherding and <br>" 
                "maintaining the ring structure, particularly:<br>" 
                "* Galatea: This moon helps confine the Adams Ring and its distinctive arcs through orbital resonances.<br>" 
                "* Despina: Located near the Le Verrier Ring, it may help maintain its structure.<br>" 
                "* This misalignment between Triton and the rings/regular moons provides strong evidence for Triton's capture hypothesis <br>" 
                "  - it was likely an independent Kuiper Belt Object (similar to Pluto) that was captured by Neptune's gravity rather than <br>" 
                "  forming alongside Neptune like the other moons.<br>" 
                "* The contrast between the orderly, equatorial system of rings and regular moons versus Triton's highly inclined <br>" 
                "  orbit represents two different formation mechanisms in the same planetary system."
            )
        },
        
        'adams_fraternite_arc': {
            'inner_radius_km': 62932,  # Inner edge (in km from Neptune's center)
            'outer_radius_km': 62932,  # Outer edge (in km from Neptune's center)
            'thickness_km': 50,        # Approximate thickness
            'arc_length': 9.0,         # Arc length in degrees
            'arc_center': 40.0,        # Center angle of the arc in degrees
            'color': 'rgb(200, 200, 200)',  
            'opacity': 0.7,
            'name': 'Fraternite Arc',
            # Source: NASA Planetary Ring Node; Smith et al. (1989); arc first detected from Earth 1984.
            'description': (
                "Fraternite Arc: The longest and most prominent arc in Neptune's Adams Ring.<br>" 
                "* Located within the Adams Ring at a distance of about 62,930 km from Neptune's center.<br>" 
                "* Spans approximately 2,200 km (9 deg of arc) along the ring, making it the longest arc.<br>" 
                "* Named after 'Fraternity' from the motto of the French Republic.<br>"
                "* The brightest and most stable of Neptune's ring arcs.<br>"
                "* Discovery: It was the first arc detected from Earth-based observations in 1984.<br><br>"
                "Unlike Triton, Neptune's rings lie in Neptune's equatorial plane, as is typical for planetary ring systems. This is <br>" 
                "due to the physical processes that form and maintain rings - they tend to settle into the equatorial plane due to the <br>" 
                "planet's rotational bulge. The other regular satellites of Neptune (like Proteus, Larissa, Galatea, and Despina) orbit <br>" 
                "in Neptune's equatorial plane, aligned with the rings. These inner moons play an important role in shepherding and <br>" 
                "maintaining the ring structure, particularly:<br>" 
                "* Galatea: This moon helps confine the Adams Ring and its distinctive arcs through orbital resonances.<br>" 
                "* Despina: Located near the Le Verrier Ring, it may help maintain its structure.<br>" 
                "* This misalignment between Triton and the rings/regular moons provides strong evidence for Triton's capture hypothesis <br>" 
                "  - it was likely an independent Kuiper Belt Object (similar to Pluto) that was captured by Neptune's gravity rather than <br>" 
                "  forming alongside Neptune like the other moons.<br>" 
                "* The contrast between the orderly, equatorial system of rings and regular moons versus Triton's highly inclined <br>" 
                "  orbit represents two different formation mechanisms in the same planetary system."
            )
        },
        
        'unnamed_dusty_ring': {
            'inner_radius_km': 67500,  # Inner edge (in km from Neptune's center)
            'outer_radius_km': 73000,  # Outer edge (in km from Neptune's center) 
            'thickness_km': 2000,      # Approximate thickness
            'color': 'rgb(100, 150, 200)',  # Bluish tint for dusty ring
            'opacity': 0.1,
            'name': 'Outer Dusty Ring',
            # Source: NASA Planetary Ring Node; Smith et al. (1989); Voyager 2 data.
            'description': (
                "Outer Dusty Ring: A faint, diffuse ring extending beyond the Adams Ring.<br>" 
                "* Located approximately 67,500-73,000 km from Neptune's center.<br>" 
                "* Very faint and difficult to observe, composed primarily of microscopic dust particles.<br>" 
                "* May be fed by impacts on Neptune's small inner moons.<br>"
                "* Discovery: First hinted at in Voyager 2 data, later confirmed by Earth-based observations.<br><br>"
                "Unlike Triton, Neptune's rings lie in Neptune's equatorial plane, as is typical for planetary ring systems. This is <br>" 
                "due to the physical processes that form and maintain rings - they tend to settle into the equatorial plane due to the <br>" 
                "planet's rotational bulge. The other regular satellites of Neptune (like Proteus, Larissa, Galatea, and Despina) orbit <br>" 
                "in Neptune's equatorial plane, aligned with the rings. These inner moons play an important role in shepherding and <br>" 
                "maintaining the ring structure, particularly:<br>" 
                "* Galatea: This moon helps confine the Adams Ring and its distinctive arcs through orbital resonances.<br>" 
                "* Despina: Located near the Le Verrier Ring, it may help maintain its structure.<br>" 
                "* This misalignment between Triton and the rings/regular moons provides strong evidence for Triton's capture hypothesis <br>" 
                "  - it was likely an independent Kuiper Belt Object (similar to Pluto) that was captured by Neptune's gravity rather than <br>" 
                "  forming alongside Neptune like the other moons.<br>" 
                "* The contrast between the orderly, equatorial system of rings and regular moons versus Triton's highly inclined <br>" 
                "  orbit represents two different formation mechanisms in the same planetary system."
            )
        }
    }
    
    # Unpack center position
    center_x, center_y, center_z = center_position
    
    # REMOVED 2026-12-06 (L-558, Neptune's fold, Part 3): three local
    # figures nothing below read -- neptune_tilt (28.32 deg) and the pole
    # pole_ra 299.36, pole_dec 43.46 deg, typed apart from
    # constants_new.planet_poles. The rings are turned by
    # orient_to_planet_pole(x, y, z, 'Neptune'), which reads that row
    # (corrected Dec 6 to 299.505, 42.961), so the rings move with it.
    
    # Create traces for each ring
    for ring_name, ring_info in ring_params.items():
        # Convert km to AU
        inner_radius_au = ring_info['inner_radius_km'] / KM_PER_AU
        outer_radius_au = ring_info['outer_radius_km'] / KM_PER_AU
        thickness_au = ring_info['thickness_km'] / KM_PER_AU
        
        # For arc segments, generate partial rings
        if 'arc_length' in ring_info and 'arc_center' in ring_info:
            # Create arc points
            arc_length = ring_info['arc_length']  # Arc length in degrees
            arc_center = ring_info['arc_center']  # Center angle of the arc in degrees
            
            # Calculate arc start and end angles
            arc_start = np.radians(arc_center - arc_length/2)
            arc_end = np.radians(arc_center + arc_length/2)
            
            # Generate points along the arc
            n_points = int(arc_length * 10)  # 10 points per degree for smoothness
            theta = np.linspace(arc_start, arc_end, n_points)
            
            # Generate radial points
            n_radial = 5  # Number of radial points
            
            x = []
            y = []
            z = []
            
            for r in np.linspace(inner_radius_au, outer_radius_au, n_radial):
                for t in theta:
                    x.append(r * np.cos(t))
                    y.append(r * np.sin(t))
                    z.append(0)  # Start in xy-plane
                    
                    # Add thickness in z-direction
                    for h in np.linspace(-thickness_au/2, thickness_au/2, 3):
                        if h != 0:  # Skip duplicate points
                            x.append(r * np.cos(t))
                            y.append(r * np.sin(t))
                            z.append(h)
            
        else:
            # Create complete ring points
            n_points = 100  # Fewer points for outer dusty rings to improve performance
            if 'dusty' in ring_name:
                n_points = 80
                
            # Create ring points
            x, y, z = create_ring_points(
                inner_radius_au, outer_radius_au, n_points, thickness_au
            )
        
        # Convert to numpy arrays for rotation
        x = np.array(x)
        y = np.array(y)
        z = np.array(z)
        
        # Orient into the ecliptic via the IAU pole vector (N15 migration June 2026).
        # Retires the empirical 32 deg X + 34 deg Z fudge (measured 8.57 deg off the
        # Despina/Galatea plane: tilt 32 vs true ~28, plus wrong node). Pole transform
        # matches the moons' plane by construction, as validated for Uranus (0.0 deg).
        x_final, y_final, z_final = orient_to_planet_pole(x, y, z, 'Neptune')
        
        # Apply center position offset
        x_final = x_final + center_x
        y_final = y_final + center_y
        z_final = z_final + center_z
        
        # Create hover text
        
        # Add ring trace
        traces.append(
            go.Scatter3d(
                x=x_final,
                y=y_final,
                z=z_final,
                mode='markers',
                marker=dict(
                    size=1.5,  # Small markers for rings
                    color=ring_info['color'],
                    opacity=ring_info['opacity']
                ),
                name=f"Neptune: {ring_info['name']}",
                legendgroup=f"Neptune: {ring_info['name']}",
                hoverinfo='skip',
                showlegend=True
            )
        )

        # Info marker on the actual ring geometry, not a separately-rotated
        # body-frame point. Anchoring at x_final[0]/y_final[0]/z_final[0]:
        #   - Complete rings start at (inner_radius, 0, 0), so distinct
        #     inner radii give distinct marker positions.
        #   - Arcs start at (inner_radius * cos(arc_start), ...), so
        #     distinct arc_center values give distinct positions.
        #   - All markers ride with the ring's full two-rotation transform,
        #     so they sit in the rendered ring's plane.
        # Closes 2C handoff item (May 2026) -- previously six Adams-radius
        # markers collapsed to a single 3D point due to a no-op X-axis
        # rotation of (outer_radius_au, 0, 0).
        # Module updated: May 2026 with Anthropic's Claude Opus 4.7
        traces.append(create_info_marker(
            x_final[0], y_final[0], z_final[0],
            ring_info['color'], f"Neptune: {ring_info['name']}<br><br>{ring_info['description']}",
            f"Neptune: {ring_info['name']}"
        ))

    return traces

# Source: NASA Solar System Dynamics (SSD); Hill sphere ~116 million km / ~4,685 Neptune radii confirmed.
neptune_hill_sphere_info = (

            "Neptune's Hill sphere is the region around the planet where its gravitational influence dominates over that of the Sun. <br>" 
            "Any moon or other object orbiting Neptune within this sphere is more likely to remain bound to it rather than being pulled <br>" 
            "away by the Sun's gravity. Neptune's Hill sphere extends to a staggering approximately 4685 times the radius of Neptune. <br>" 
            "This vast gravitational influence allows Neptune to retain its large system of moons, including the distant and unusual <br>" 
            "irregular satellites."                     
)

def create_neptune_hill_sphere_shell(center_position=(0, 0, 0)):
    """Creates neptune's Hill sphere shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 4685, 
        'color': 'rgb(0, 255, 0)',  # Green for Hill sphere
        'opacity': 0.25,
        'name': 'Hill Sphere',
        'description': (
            # Source: NASA Solar System Dynamics (SSD); ~4,685 Neptune radii / ~116 million km confirmed.
            "Neptune's Hill sphere is the region around the planet where its gravitational influence dominates over that of the Sun. <br>" 
            "Any moon or other object orbiting Neptune within this sphere is more likely to remain bound to it rather than being pulled <br>" 
            "away by the Sun's gravity. Neptune's Hill sphere extends to a staggering approximately 4685 times the radius of Neptune. <br>" 
            "This vast gravitational influence allows Neptune to retain its large system of moons, including the distant and unusual <br>" 
            "irregular satellites."          )
    }
        
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * NEPTUNE_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Neptune: {layer_info['name']}"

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