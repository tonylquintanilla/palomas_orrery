"""
jupiter_visualization_shells.py - Jupiter interior, ring, and magnetosphere shell traces.

Sphere shells for Jupiter's interior (core through cloud layer). Custom
geometry for the ring system, Io plasma torus, radiation belts, and
magnetosphere. Jupiter's magnetosphere is the largest structure in the
solar system after the heliosphere.

Consumed by: planet_visualization.py (routing dispatcher)

Role: rendering/shells
Domain: orrery

Module updated: May 2026 with Anthropic's Claude Opus 4.7
    D3.1 sweep (May 2026): hovertext/legendgroup consolidation.
    April 17, 2026: provenance audit source citations added, Gemini fact-check applied.
    Hill sphere inconsistency resolved (info string said 530 R_J / 0.25 AU;
    correct is 740 R_J / 0.35 AU). Hill sphere "around a" typo fixed.
    Provenance audit identified by Anthropic's Claude Opus 4.7
May 27, 2026: Stage 3 info-marker standard sweep + Sun Direction cleanup
    (Opus 4.7). 6 info markers brought to red-border standard;
    2 dormant sun_direction calls removed (upper_atmosphere, hill_sphere
    -- v9 Residual Cleanup item 1); dead import removed.
Module updated: October 27, 2026 with Anthropic's Claude Opus 5.5 (L-492:
    the stale "set manual scale" and "MB per frame" sentences removed
    from the hover and info text; the opening view frames every shell).
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    the surfaces: jupiter_cloud_layer_info is the approved words of
    documentation/WORDS_L558_surfaces_rewrite_20261214.md in three parts,
    every figure printed from its row; the hover and the checkbox
    tooltip both show it. The dead create_jupiter_cloud_layer_shell()
    reads the same string, where it held an older copy.)
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    Half 1b: the giants' surface key is one_bar_level, Tony's word of
    Dec 16; the approved words are
    jupiter_one_bar_level_info. The dead create_jupiter_cloud_layer_shell()
    keeps its name, with a note where it is defined.)
Module updated: December 19, 2026 with Anthropic's Claude Opus 5.5 (L-597,
    after Tony's phone look: the short box's sentence numbers, short= beside jupiter_one_bar_level_info; the two sentences of row JU-5a rewritten from Helled (2011))
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-610:
a source for every sentence of the 1 bar level's box,
JUPITER_ONE_BAR_LEVEL_SOURCES).
"""
import numpy as np
import math
import plotly.graph_objs as go
from planet_visualization_utilities import (JUPITER_RADIUS_AU, KM_PER_AU, create_sphere_points, create_magnetosphere_shape, create_bow_shock_shape)
# L-558 (2026-12-16): the surface words print their figures from the store.
from planet_visualization_utilities import (SHARED_SOURCES, give_or_take,
                                            surface_box)
from constants_rows import row_text
from orrery_rendering import rotate_to_sunward, create_info_marker
from idealized_orbits import orient_to_planet_pole  # N15: pole-vector ring orientation

def create_ring_points_jupiter (inner_radius, outer_radius, n_points=100, thickness=0.01):
    """
    Create points for a ring structure (for planets like Saturn).
    
    Parameters:
        inner_radius (float): Inner radius of the ring in AU
        outer_radius (float): Outer radius of the ring in AU
        n_points (int): Number of points to generate for each ring dimension
        thickness (float): Thickness of the ring in AU
        
    Returns:
        tuple: (x, y, z) coordinates as flattened arrays
    """
    # Generate radial and angular points
    radii = np.linspace(inner_radius, outer_radius, n_points // 4)
    thetas = np.linspace(0, 2*np.pi, n_points)
    
    # Create a meshgrid of radii and angles
    r, theta = np.meshgrid(radii, thetas)
    
    # Generate the ring coords on x-y plane
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    
    # Generate some points along z to give minimal thickness
    z_values = np.linspace(-thickness/2, thickness/2, 3)
    
    # Replicate the x, y coordinates for each z value
    x_all = []
    y_all = []
    z_all = []
    
    for z_val in z_values:
        x_all.append(x.flatten())
        y_all.append(y.flatten())
        z_all.append(np.full_like(x.flatten(), z_val))
    
    # Combine all points
    return np.concatenate(x_all), np.concatenate(y_all), np.concatenate(z_all)

# Jupiter Shell Creation Functions

# Source: NASA Juno Mission; Wahl et al. (2017)
# Verified: April 2026 via Gemini fact-check
jupiter_core_info = (
            "Jupiter's core is believed to be a dense mixture of rock, metal, and hydrogen compounds.<br>"
            "It may be up to 10 times the mass of Earth. Recent models suggest the core might be<br>"
            "partially dissolved or 'fuzzy' rather than a distinct solid structure. Its temperature<br>"
            "is estimated at about 20,000K and up to 40,000K. The color chosen approximates a black body."
)

def create_jupiter_core_shell(center_position=(0, 0, 0)):
    """Creates Jupiter's core shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 0.1,  # Approximately 10% of Jupiter's radius
        'color': 'rgb(175, 175, 255)',  # estimated black body color at about 20,000 K
        'opacity': 1.0,
        'name': 'Core',
        'description': (
            "Jupiter's core is believed to be a dense mixture of rock, metal, and hydrogen compounds.<br>"
            "It may be up to 10 times the mass of Earth. Recent models suggest the core might be<br>"
            "partially dissolved or 'fuzzy' rather than a distinct solid structure. Its temperature<br>"
            "is estimated at about 20,000K and up to 40,000K. The color chosen approximates a black body."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * JUPITER_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Jupiter: {layer_info['name']}"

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

# Source: NASA Jupiter Fact Sheet; Juno Science Results
# Verified: April 2026 via Gemini fact-check
jupiter_metallic_hydrogen_info = (
            "Under extreme pressure, hydrogen transitions to a metallic state in this layer.<br>"
            "It behaves like an electrical conductor and is responsible for generating<br>"
            "Jupiter's powerful magnetic field. Temperatures in this region may reach 10,000K."
)

def create_jupiter_metallic_hydrogen_shell(center_position=(0, 0, 0)):
    """Creates Jupiter's metallic hydrogen shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 0.8,  # Up to about 80% of Jupiter's radius
        'color': 'rgb(225, 225, 255)',  # estimated black body color at about 10,000 K
        'opacity': 0.9,
        'name': 'Metallic Hydrogen Layer',
        'description': (
            "Metallic Hydrogen Layer:<br>" 
            "Under extreme pressure, hydrogen transitions to a metallic state in this layer.<br>"
            "It behaves like an electrical conductor and is responsible for generating<br>"
            "Jupiter's powerful magnetic field. Temperatures in this region may reach 10,000K."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * JUPITER_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Jupiter: {layer_info['name']}"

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

# Source: NASA Jupiter Fact Sheet; Juno Science Results
# Verified: April 2026 via Gemini fact-check
jupiter_molecular_hydrogen_info = (
            "This layer consists of hydrogen in its molecular form. The transition from metallic<br>"
            "to molecular hydrogen is gradual. This layer makes up the bulk of Jupiter's mass<br>"
            "and is marked by decreasing temperature and pressure as you move outward. The temperature<br>"
            "ranges from about 5,000K (outer) to 10,000K (inner)."
)

def create_jupiter_molecular_hydrogen_shell(center_position=(0, 0, 0)):
    """Creates Jupiter's molecular hydrogen shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 0.97,  # Up to about 97% of Jupiter's radius
        'color': 'rgb(255, 255, 200)',  # estimated black body color at about 5,000 K 
        'opacity': 0.5,
        'name': 'Molecular Hydrogen Layer',
        'description': (
            "Molecular Hydrogen Layer:<br>" 
            "This layer consists of hydrogen in its molecular form. The transition from metallic<br>"
            "to molecular hydrogen is gradual. This layer makes up the bulk of Jupiter's mass<br>"
            "and is marked by decreasing temperature and pressure as you move outward. The temperature<br>"
            "ranges from about 5,000K (outer) to 10,000K (inner)."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * JUPITER_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Jupiter: {layer_info['name']}"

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

# L-558 (2026-12-16): Jupiter's surface words, as Tony approved them
# (documentation/WORDS_L558_surfaces_rewrite_20261214.md, rows GI-1a to JU-5d, in
# that file's order), every figure printed from its row in constants_new.py.
# One store: the checkbox tooltip shows this text, and SHELL_CONFIGS'
# hover is made from it. The words it replaces, and their citations and
# cross-checks, went with them (the cloud composition and the 120 K to 200 K range).
# The box's sources, as data a panel can read (surface_box, source_problems):
# a source for every sentence (L-610, Dec 24, 2026).
JUPITER_ONE_BAR_LEVEL_SOURCES = [
    {'text': 'NASA, "Jupiter Facts"',
     'url': 'https://science.nasa.gov/jupiter/jupiter-facts/',
     'see': (1, 6, 7), 'infer': (10,)},
    {'row': 'GIANT_RADIUS_LEVEL_BAR', 'see': (2,), 'infer': (2, 3, 7)},
    {**SHARED_SOURCES['NIST_BAR'], 'see': (3,)},
    {**SHARED_SOURCES['CGPM_ATMOSPHERE'], 'see': (3,)},
    {**SHARED_SOURCES['NOAA_AIR_PRESSURE'],
     'see': (3,), 'measure': (8,), 'infer': (1,)},
    {'row': 'JUPITER_1BAR_TEMPERATURE_GALILEO_K',
     'see': (4,), 'measure': (9,), 'infer': (5, 6)},
    {'row': 'JUPITER_1BAR_HELIUM_CORRECTION_K',
     'see': (5,), 'infer': (7, 8, 9)},
    {'row': 'JUPITER_EQUATORIAL_RADIUS_KM', 'measure': (1,)},
    {'row': 'JUPITER_POLAR_RADIUS_KM', 'measure': (1,)},
    {'text': 'Militzer, B. and others (2022), "Juno Spacecraft Measurements '
             'of Jupiter\'s Gravity Imply a Dilute Core", Planetary Science '
             'Journal 3',
     'url': 'https://iopscience.iop.org/article/10.3847/PSJ/ac7ec8',
     'measure': (3,)},
    {'row': 'JUPITER_1BAR_TEMPERATURE_VOYAGER_K', 'measure': (3, 8)},
    {**SHARED_SOURCES['JPL_OCCULTATION'], 'measure': (4, 5, 6, 7)},
    {'row': 'JUPITER_GALILEO_CLOUD_HIGH_BAR', 'measure': (10,)},
    {'row': 'JUPITER_GALILEO_DEEP_TEMPERATURE_K', 'measure': (11,)},
    {'row': 'GIANT_OCCULTATION_LEVEL_MBAR', 'infer': (1, 2)},
    {'row': 'JUPITER_1BAR_TEMPERATURE_VOYAGER1_A_K', 'infer': (3, 4)},
    {'text': 'Irwin, P. G. J. and others (2025), "Clouds and Ammonia in the '
             'Atmospheres of Jupiter and Saturn Determined From a Band-Depth '
             'Analysis of VLT/MUSE Observations", JGR Planets',
     'url': 'https://ora.ox.ac.uk/objects/uuid:f781e0b0-545d-4719-881e-'
            'a71dc4e441ce/files/rrj430664b',
     'infer': (11,)},
]
jupiter_one_bar_level_info = surface_box(
    see=[
        "Jupiter has no true surface.",
        f"This ball marks the level where the pressure is "
        f"{row_text('GIANT_RADIUS_LEVEL_BAR')} bar.",
        "One bar is close to the pressure of the air at sea level on Earth.",
        "Where a giant planet's atmosphere ends and its interior begins is "
        "difficult to determine.",
        "By convention, its radius is given at this level.",
        "Jupiter's face shows dark orange stripes called belts and lighter "
        "bands called zones.",
        "The Great Red Spot is a giant storm bigger than Earth.",
    ],
    measure=[
        f"Jupiter's equatorial radius at this level is "
        f"{row_text('JUPITER_EQUATORIAL_RADIUS_KM', grouping=True)} km, give or take "
        f"{give_or_take('JUPITER_EQUATORIAL_RADIUS_KM')} km, and its polar radius is "
        f"{row_text('JUPITER_POLAR_RADIUS_KM', grouping=True)} km, give or take "
        f"{give_or_take('JUPITER_POLAR_RADIUS_KM')} km.",
        "This ball is drawn at the equatorial radius.",
        "The equator's figure comes from an analysis of Voyager's radio "
        "occultation measurements.",
        "A radio occultation uses a signal that passes through an "
        "atmosphere.",
        "The atmosphere changes the signal.",
        "The way the signal is changed gives the temperature and the "
        "pressure in the atmosphere.",
        "The technique has been part of the exploration of Venus, Mars and "
        "the outer planets.",
        f"Voyager's radio measurements gave a temperature of "
        f"{row_text('JUPITER_1BAR_TEMPERATURE_VOYAGER_K')} kelvin at this "
        f"level, give or take "
        f"{give_or_take('JUPITER_1BAR_TEMPERATURE_VOYAGER_K')} kelvin.",
        f"The Galileo probe measured "
        f"{row_text('JUPITER_1BAR_TEMPERATURE_GALILEO_K')} kelvin at this "
        f"level, in one of Jupiter's dry spots.",
        f"The Galileo probe detected tenuous cloud layers where the pressure "
        f"was {row_text('JUPITER_GALILEO_CLOUD_HIGH_BAR')}, "
        f"{row_text('JUPITER_GALILEO_CLOUD_MID_BAR')} and "
        f"{row_text('JUPITER_GALILEO_CLOUD_LOW_BAR')} bar.",
        f"Deeper down, the Galileo probe found the atmosphere at "
        f"{row_text('JUPITER_GALILEO_DEEP_TEMPERATURE_K')} kelvin where the "
        f"pressure was {row_text('JUPITER_GALILEO_DEEP_PRESSURE_BAR')} bar.",
    ],
    infer=[
        # L-597 (Dec 19, 2026): the two sentences of row JU-5a
        # rewritten from Helled (2011), pp. 3-4, Tony's "yes" of 22:49.
        # L-597 (Dec 20, 2026): reworded on Tony's look of Dec 20 ("a
        # higher level" and "that higher level" said as 100 millibar);
        # JU-5b's first sentence ends "at the 1 bar level", its source's
        # level (MIGUEL2023), not "at this level". All four sentences
        # approved as written, Tony's "Yes." of Dec 20, 15:42.
        f"Radio signals passing through Jupiter's atmosphere give its "
        f"radius directly where the pressure is "
        f"{row_text('GIANT_OCCULTATION_LEVEL_MBAR')} millibar, a tenth of "
        f"a bar.",
        f"The radius at the {row_text('GIANT_RADIUS_LEVEL_BAR')} bar "
        f"level, lower down, is worked out from the radius at "
        f"{row_text('GIANT_OCCULTATION_LEVEL_MBAR')} millibar, not "
        f"measured directly.",
        f"A later reading of the Voyager 1 radio measurements gives "
        f"{row_text('JUPITER_1BAR_TEMPERATURE_VOYAGER1_A_K')} kelvin at one "
        f"place and {row_text('JUPITER_1BAR_TEMPERATURE_VOYAGER1_B_K')} "
        f"kelvin at another, at the {row_text('GIANT_RADIUS_LEVEL_BAR')} "
        f"bar level.",
        f"Each figure is give or take "
        f"{give_or_take('JUPITER_1BAR_TEMPERATURE_VOYAGER1_A_K')} kelvin.",
        "Each of these temperatures was measured at one place.",
        "How well they stand for the whole planet is unclear.",
        f"A 2005 paper looks at the {row_text('GIANT_RADIUS_LEVEL_BAR')} bar "
        f"temperatures that come from radio occultation measurements.",
        "It says they were worked out with a ratio of helium to hydrogen "
        "that was shown to be incorrect, at least for Jupiter and Saturn.",
        f"With new values, it says, the temperature rises by about "
        f"{row_text('JUPITER_1BAR_HELIUM_CORRECTION_K')} kelvin for Jupiter.",
        "NASA says the top cloud is probably made of ammonia ice.",
        "A 2025 study finds that the main clouds we see lie deeper than the "
        "level where ammonia ice forms.",
    ],
    sources=JUPITER_ONE_BAR_LEVEL_SOURCES,
    shows={'measure': (2,)},
    # L-597 (Dec 19, 2026): the short box, as sentence numbers of the
    # parts above, counted from 1; the website's box shows only these,
    # its i panel every sentence. Tony's approval of the drafts, Dec 19
    # (21:32 and 21:51; the words stay here, never a second copy).
    short={'measure': (1, 2, 3, 8), 'infer': (1, 2, 10, 11)},
)

# L-558 Half 1b (Dec 16, 2026): the key is one_bar_level now; this dead
# builder keeps its old name (nothing calls it; SHELL_CONFIGS draws).
def create_jupiter_cloud_layer_shell(center_position=(0, 0, 0)):
    """Creates Jupiter's cloud layer shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.0,  # The visible "surface" - 100% of Jupiter's radius
        'color': 'rgb(255, 255, 235)',  # optical
        'opacity': 1.0,
        'name': 'Cloud Layer',
        'description': jupiter_one_bar_level_info,
    }
    
    # Calculate radius in AU
    radius = layer_info['radius_fraction'] * JUPITER_RADIUS_AU
    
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
        name=f"Jupiter: {layer_info['name']}",
        legendgroup=f"Jupiter: {layer_info['name']}",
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
    trace_name = f"Jupiter: {layer_info['name']}"

    hover_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=8, color=layer_info['color'], opacity=1.0,
                    symbol='cross', line=dict(color='red', width=2)),
        name=trace_name,
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[f"Jupiter: {layer_info['name']}"],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    return [surface_trace, hover_trace]

# Source: NASA Jupiter Fact Sheet; Juno Science Results
# Verified: April 2026 via Gemini fact-check
jupiter_upper_atmosphere_info = (
            "Jupiter's upper atmosphere includes the stratosphere and thermosphere.<br>"
            "It's less dense than the cloud layer below and contains hydrocarbon haze<br>"
            "produced by solar ultraviolet radiation. Aurora activity can be observed<br>"
            "at Jupiter's poles, caused by interactions with its magnetic field. Temperature<br>"
            "ranges from 200K in the stratosphere to 1000K in the thermosphere and exosphere."
)

# Fix for create_jupiter_upper_atmosphere_shell function - Implementation missing
def create_jupiter_upper_atmosphere_shell(center_position=(0, 0, 0)):
    """Creates Jupiter's upper atmosphere shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.1,  # Extends about 10% beyond the visible radius
        'color': 'rgb(220, 240, 255)',  # optical
        'opacity': 0.5,
        'name': 'Upper Atmosphere',
        'description': (
            "Jupiter's upper atmosphere includes the stratosphere and thermosphere.<br>"
            "It's less dense than the cloud layer below and contains hydrocarbon haze<br>"
            "produced by solar ultraviolet radiation. Aurora activity can be observed<br>"
            "at Jupiter's poles, caused by interactions with its magnetic field. Temperature<br>"
            "ranges from 200K in the stratosphere to 1000K in the thermosphere and exosphere."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * JUPITER_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Jupiter: {layer_info['name']}"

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

def create_jupiter_magnetosphere(center_position=(0, 0, 0), sun_position=(0, 0, 0)):
    """Creates Jupiter's main magnetosphere structure."""
    # Parameters for magnetosphere components (in Jupiter radii)
    params = {
        # Compressed sunward side
        'sunward_distance': 65,  # Source: Joy et al. 2002 -- median subsolar magnetopause ~65 R_J (Gemini Mode-7: was 50, too compressed)
        
        # Equatorial extension (wider than polar)
        'equatorial_radius': 100,
        'polar_radius': 80,
        
        # Magnetotail parameters
        'tail_length': 500,  # Length of visible magnetotail
        'tail_base_radius': 150,  # Radius at the base of the tail
        'tail_end_radius': 200,  # Radius at the end of the tail
    }
    
    # Scale everything by Jupiter's radius in AU
    for key in params:
        params[key] *= JUPITER_RADIUS_AU
    
    # Create magnetosphere main shape (generated with -X as sunward)
    x, y, z = create_magnetosphere_shape(params)
    
    # Unpack center position
    center_x, center_y, center_z = center_position
    
    # Rotate to actual sunward direction, then offset to center position
    x, y, z = np.array(x), np.array(y), np.array(z)
    # Phase D2: sun_position + magnetic tilt. Jupiter's magnetic dipole
    # is tilted ~10 deg from its rotation axis.
    x, y, z = rotate_to_sunward(
        x, y, z, center_position=center_position,
        sun_position=sun_position, magnetic_tilt_deg=10,
    )
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    traces = [
        go.Scatter3d(
            x=x, y=y, z=z,
            mode='markers',
            marker=dict(
                size=2.0,
                color='rgb(200, 200, 255)', # Light blue for magnetic field
                opacity=0.3
            ),
            name='Jupiter: Magnetosphere',
            legendgroup='Jupiter: Magnetosphere',
            hoverinfo='skip',
            showlegend=True
        )
    ]
    mag_desc = ("Jupiter's magnetosphere extends up to 100 Jupiter radii on the sunward side<br>"
               "and forms a magnetotail stretching beyond Saturn's orbit in the opposite direction.<br>"
               "It traps charged particles, creating intense radiation belts that would be lethal to humans.<br>"
               "The Bow Shock points towards the Sun along the X-axis. The XY plane is the ecliptic.")
    traces.append(create_info_marker(
        x[0], y[0], z[0],
        'rgb(200, 200, 255)', f"Jupiter: Magnetosphere<br><br>{mag_desc}", 'Jupiter: Magnetosphere'
    ))
    
    # ------------------------------------------------------------------
    # Bow shock (conic-section model via shared builder).
    # Module updated: June 2026 with Anthropic's Claude Opus 4.8.
    # ------------------------------------------------------------------
    bs_standoff = 82 * JUPITER_RADIUS_AU  # Source: Joy et al. 2002 (mean ~84 R_J, highly variable)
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
        "Jupiter: Bow Shock<br><br>"
        "Subsolar standoff ~82 R_J "
        f"({bs_km:,.0f} km / {bs_standoff:.4f} AU).<br>"
        "Source: Joy et al. 2002 (mean ~84 R_J, highly variable).<br>"
        "The Bow Shock points towards the Sun along the X-axis. The XY plane is the ecliptic."
    )
    traces.append(
        go.Scatter3d(
            x=bs_x, y=bs_y, z=bs_z,
            mode='markers',
            marker=dict(size=1.5, color='rgb(255, 200, 150)', opacity=0.2),
            name='Jupiter: Bow Shock',
            legendgroup='Jupiter: Bow Shock',
            hoverinfo='skip',
            showlegend=True,
        )
    )
    traces.append(create_info_marker(
        bs_x[0], bs_y[0], bs_z[0],
        'rgb(255, 200, 150)', bs_text, 'Jupiter: Bow Shock'
    ))

    return traces

jupiter_io_plasma_torus_info = (
              "Donut-shaped region of charged particles from Jupiter's moon Io")

def create_jupiter_io_plasma_torus(center_position=(0, 0, 0)):
    """Creates Jupiter's Io plasma torus."""
    # Parameters
    io_torus_distance = 5.9 * JUPITER_RADIUS_AU  # Io's orbit is at about 5.9 Jupiter radii
    io_torus_thickness = 2 * JUPITER_RADIUS_AU
    io_torus_width = 1 * JUPITER_RADIUS_AU
    
    # Unpack center position
    center_x, center_y, center_z = center_position
    
    # Create the Io plasma torus points
    io_torus_x = []
    io_torus_y = []
    io_torus_z = []
    
    n_points = 100
    n_rings = 8
    
    for i_ring in range(n_rings):
        # Vary the radius slightly to create thickness
        radius_offset = (i_ring / (n_rings-1) - 0.5) * io_torus_thickness
        torus_radius = io_torus_distance + radius_offset
        
        for i in range(n_points):
            angle = (i / n_points) * 2 * np.pi

            # Position in x-y plane (equatorial)
            x = torus_radius * np.cos(angle)
            y = torus_radius * np.sin(angle)
            z = 0  # In the equatorial plane    
            
            # Add some thickness variation
            jitter = (np.random.random() - 0.5) * io_torus_width
            
            io_torus_x.append(x)
            io_torus_y.append(y)
            io_torus_z.append(z + jitter)     # Apply jitter to z axis
    
    # Apply center position offset
    io_torus_x = np.array(io_torus_x) + center_x
    io_torus_y = np.array(io_torus_y) + center_y
    io_torus_z = np.array(io_torus_z) + center_z

    # Create the Io plasma torus hover text and customdata arrays
    io_desc = ("Io plasma torus: A donut-shaped region of charged particles emanating from<br>"
              "Jupiter's moon Io due to volcanic activity. These particles become trapped<br>"
              "in Jupiter's magnetic field, forming this distinctive structure.")
    
    traces = [
        go.Scatter3d(
            x=io_torus_x,
            y=io_torus_y,
            z=io_torus_z,
            mode='markers',
            marker=dict(
                size=1.5,
                color='rgb(255, 100, 100)',  # Reddish color for plasma torus
                opacity=0.3
            ),
            name='Jupiter: Io Plasma Torus',
            legendgroup='Jupiter: Io Plasma Torus',
            hoverinfo='skip',
            showlegend=True
        )
    ]
    traces.append(create_info_marker(
        io_torus_x[0], io_torus_y[0], io_torus_z[0],
        'rgb(255, 100, 100)', f"Jupiter: Io Plasma Torus<br><br>{io_desc}", 'Jupiter: Io Plasma Torus'
    ))
    
    return traces

# Source: NASA Jupiter Magnetosphere Overview; Juno Mission
# Verified: April 2026 via Gemini fact-check
jupiter_radiation_belts_info = (
            "Zones of trapped high-energy particles in Jupiter's magnetosphere"                     
)

def create_jupiter_radiation_belts(center_position=(0, 0, 0)):
    """Creates Jupiter's radiation belts."""
    belt_colors = ['rgb(255, 255, 100)', 'rgb(100, 255, 150)', 'rgb(100, 200, 255)']
    belt_names = ['Jupiter: Inner Radiation Belt', 'Jupiter: Middle Radiation Belt', 'Jupiter: Outer Radiation Belt']
    belt_texts = [
        "Inner radiation belt: Intense region of trapped high-energy particles near Jupiter",
        "Middle radiation belt: Region of trapped charged particles at intermediate distances from Jupiter",
        "Outer radiation belt: Extended region of trapped particles in Jupiter's outer magnetosphere"
    ]
    
    # Belt distances in Jupiter radii
    belt_distances = [1.5, 3.0, 6.0]
    belt_thickness = 0.5 * JUPITER_RADIUS_AU
    
    # Scale distances by Jupiter's radius in AU
    belt_distances = [d * JUPITER_RADIUS_AU for d in belt_distances]
    
    # Unpack center position
    center_x, center_y, center_z = center_position
    
    traces = []
    
    for i, belt_distance in enumerate(belt_distances):
        belt_x = []
        belt_y = []
        belt_z = []
        
        n_points = 80
        n_rings = 5
        
        for i_ring in range(n_rings):
            # Vary the radius slightly to create thickness
            radius_offset = (i_ring / (n_rings-1) - 0.5) * belt_thickness
            belt_radius = belt_distance + radius_offset
            
            for j in range(n_points):
                angle = (j / n_points) * 2 * np.pi
                
                # Create a belt around Jupiter's rotational axis
                x = belt_radius * np.cos(angle)
                y = belt_radius * np.sin(angle)
                
                # Add some z variation based on angle to create the shape of a belt
                # rather than a perfect torus (thinner near poles)
                z_scale = 0.2 * belt_radius  # Controls how flat the belts are
                z = z_scale * np.sin(2 * angle)
                
                belt_x.append(x)
                belt_y.append(y)
                belt_z.append(z)
        
        # Apply center position offset
        belt_x = np.array(belt_x) + center_x
        belt_y = np.array(belt_y) + center_y
        belt_z = np.array(belt_z) + center_z
        
        # Create the radiation belt hover text and customdata arrays

        traces.append(
            go.Scatter3d(
                x=belt_x,
                y=belt_y,
                z=belt_z,
                mode='markers',
                marker=dict(
                    size=1.5,
                    color=belt_colors[i],
                    opacity=0.3
                ),
                name=belt_names[i],
                legendgroup=belt_names[i],
                hoverinfo='skip',
                showlegend=True
            )
        )
        traces.append(create_info_marker(
            belt_x[0], belt_y[0], belt_z[0],
            belt_colors[i], f"{belt_names[i]}<br><br>{belt_texts[i]}", belt_names[i]
        ))
    
    return traces
    
# Source: NASA Solar System Dynamics
# Verified: April 2026 via Gemini fact-check
jupiter_hill_sphere_info = (
            "Jupiter's Hill Sphere (extends to ~740 Jupiter radii, about 0.35 AU or ~53 million km)"                      
)

def create_jupiter_hill_sphere_shell(center_position=(0, 0, 0)):
    """Creates Jupiter's Hill sphere shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 740,  
        'color': 'rgb(0, 255, 0)',  # Green for Hill sphere
        'opacity': 0.25,
        'name': 'Hill Sphere',
        'description': (
            "Jupiter's Hill Sphere (extends to ~740 Jupiter radii, ~0.35 AU or ~53 million km)<br><br>"
                "The Hill sphere is the region around a body where its own gravity is the dominant force in attracting satellites. For <br>" 
                "a planet orbiting a star, it's the region where the planet's gravity is stronger than the star's tidal forces.<br><br>" 
                "The Hill Sphere radius can be described in words as follows: it is equal to the planet's average distance from the <br>" 
                "Sun (its orbital semi-major axis) multiplied by the cube root of the ratio between the planet's mass and three times <br>" 
                "the Sun's mass. In other words, you take how far the planet orbits out from the Sun, then scale that distance by the <br>" 
                "cube root of (planet mass / [3 x solar mass]) to find the boundary within which the planet's gravity dominates over the Sun's."            
        )
    }
        
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * JUPITER_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Jupiter: {layer_info['name']}"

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
    
    # Add a sun direction indicator (arrow pointing toward Sun along negative X-axis)
#    sun_traces = create_sun_direction_indicator(center_position)
#    for trace in sun_traces:
#        traces.append(trace)


    return traces

jupiter_ring_system_info = (

                "The main ring is reddish and composed of dust ejected from Jupiter's small inner moons,<br>"
                "Metis and Adrastea, due to high-speed impacts by micrometeoroids.<br><br>"

                "The Halo Ring is a faint, thick torus of material.<br>"
                "The ring likely consists of fine dust particles pushed out of the main ring<br>"
                "by electromagnetic forces from Jupiter's powerful magnetosphere.<br><br>" 

                "The Amalthea Gossamer Ring is an extremely faint and wide ring.<br>"
                "It is composed of dust particles ejected from Amalthea by micrometeoroid impacts.<br><br>"   

                "The Thebe Gossamer Ring is another very faint and wide ring.<br>"
                "It is composed of dust particles ejected from Thebe by micrometeoroid impacts."                                           
)

def create_jupiter_ring_system(center_position=(0, 0, 0)):
    """
    Creates a visualization of Jupiter's ring system.
    
    Parameters:
        center_position (tuple): (x, y, z) position of Jupiter's center
        
    Returns:
        list: A list of plotly traces representing the ring components
    """
    traces = []
    
    # Source: NASA Jupiter Ring Fact Sheet; Galileo spacecraft data
    # Verified: April 2026 via Gemini fact-check
    # This citation covers ring geometry (inner/outer radius, thickness).
    # Colors below are selected by the developer for visual distinction,
    # not verified against the cited source or any other photometric
    # measurement -- they are not part of what this citation sources
    # (Tony's call, July 16, 2026; see LEDGER_CONSOLIDATED.md L-124).
    # Define Jupiter's ring parameters in kilometers from Jupiter's center
    # Then convert to Jupiter radii, and finally to AU
    ring_params = {
        # Source: NASA Jupiter Ring Fact Sheet; Galileo spacecraft data (full citation above ring_params)
        'main_ring': {
            'inner_radius_km': 122500,  # Inner edge (in km from Jupiter's center)
            'outer_radius_km': 129000,  # Outer edge (in km from Jupiter's center)
            'thickness_km': 30,         # Approximate thickness
            'color': 'rgb(180, 120, 100)',  # Reddish color
            'opacity': 0.7,
            'name': 'Main Ring',
            'description': (
                "Jupiter's Main Ring is a relatively bright and very thin ring.<br>"
                "It extends from about 122,500 km to 129,000 km from Jupiter's center.<br>"
                "Its thickness is only about 30-300 km.<br>"
                "The main ring is reddish and composed of dust ejected from Jupiter's small inner moons,<br>"
                "Metis and Adrastea, due to high-speed impacts by micrometeoroids."
            )
        },
        # Source: NASA Jupiter Ring Fact Sheet; Galileo spacecraft data (full citation above ring_params)
        'halo_ring': {
            'inner_radius_km': 100000,  # Inner edge (in km from Jupiter's center)
            'outer_radius_km': 122500,  # Outer edge (in km from Jupiter's center)
            'thickness_km': 12500,      # Approximate thickness (thicker than the main ring)
            'color': 'rgb(150, 150, 150)',  # Grayish color
            'opacity': 0.4,
            'name': 'Halo Ring',
            'description': (
                "The Halo Ring is a faint, thick torus of material.<br>"
                "It extends inward from the main ring to about 100,000 km from Jupiter's center.<br>"
                "It is much thicker than the main ring, extending about 12,500 km vertically.<br>"
                "The ring likely consists of fine dust particles pushed out of the main ring<br>"
                "by electromagnetic forces from Jupiter's powerful magnetosphere."
            )
        },
        # Source: NASA Jupiter Ring Fact Sheet; Galileo spacecraft data (full citation above ring_params)
        'amalthea_gossamer': {
            'inner_radius_km': 129000,  # Inner edge (in km from Jupiter's center)
            'outer_radius_km': 182000,  # Outer edge (at Amalthea's orbit)
            'thickness_km': 2000,       # Approximate thickness
            'color': 'rgb(170, 170, 190)',  # Faint bluish-gray
            'opacity': 0.2,
            'name': 'Amalthea Gossamer Ring',
            'description': (
                "The Amalthea Gossamer Ring is an extremely faint and wide ring.<br>"
                "It extends outwards from the main ring (129,000 km) to Amalthea's orbit (182,000 km).<br>"
                "It is composed of dust particles ejected from Amalthea by micrometeoroid impacts.<br>"
                "It is much fainter and more diffuse than the main ring."
            )
        },
        # Source: NASA Jupiter Ring Fact Sheet; Galileo spacecraft data (full citation above ring_params)
        'thebe_gossamer': {
            'inner_radius_km': 129000,  # Inner edge (in km from Jupiter's center)
            'outer_radius_km': 226000,  # Outer edge (at Thebe's orbit)
            'thickness_km': 8600,       # Approximate thickness
            'color': 'rgb(170, 170, 190)',  # Faint bluish-gray (same as Amalthea ring)
            'opacity': 0.15,
            'name': 'Thebe Gossamer Ring',
            'description': (
                "The Thebe Gossamer Ring is another very faint and wide ring.<br>"
                "It extends outwards from the main ring (129,000 km) to beyond Thebe's orbit (226,000 km).<br>"
                "It is composed of dust particles ejected from Thebe by micrometeoroid impacts.<br>"
                "It is the faintest of Jupiter's rings, with a vertical extension of about 8,600 km."
            )
        }
    }
    
    # Unpack center position
    center_x, center_y, center_z = center_position
    
    # Create traces for each ring
    for ring_name, ring_info in ring_params.items():
        # Convert km to AU
        inner_radius_au = ring_info['inner_radius_km'] / KM_PER_AU
        outer_radius_au = ring_info['outer_radius_km'] / KM_PER_AU
        thickness_au = ring_info['thickness_km'] / KM_PER_AU
        
        # Reduce point count for very large rings to improve performance
        n_points = 100
        if 'gossamer' in ring_name:
            n_points = 80  # Fewer points for larger gossamer rings
        
        # Create ring points
        x, y, z = create_ring_points_jupiter (inner_radius_au, outer_radius_au, n_points, thickness_au)
        
        # Orient into the ecliptic via the IAU pole vector (N15 migration June 2026;
        # Jupiter obliquity ~3 deg, so the shift is small -- done for consistency with
        # Saturn/Uranus/Neptune, replacing the prior no-rotation flat ring).
        x = np.array(x)
        y = np.array(y)
        z = np.array(z)
        x_final, y_final, z_final = orient_to_planet_pole(x, y, z, 'Jupiter')

        # Apply center position offset to the FINAL coordinates
        x_final = x_final + center_x
        y_final = y_final + center_y
        z_final = z_final + center_z

        # Add ring trace
        traces.append(
            go.Scatter3d(
                x=x_final, y=y_final, z=z_final,
                mode='markers',
                marker=dict(
                    size=1.5,  # Small markers for rings
                    color=ring_info['color'],
                    opacity=ring_info['opacity']
                ),
                name=f"Jupiter: {ring_info['name']}",
                legendgroup=f"Jupiter: {ring_info['name']}",
                hoverinfo='skip',
                showlegend=True
            )
        )
        # Ring marker -- first point of the oriented, offset ring (mirrors
        # Saturn/Uranus/Neptune), so it rides the ring's actual plane.
        traces.append(create_info_marker(
            x_final[0], y_final[0], z_final[0],
            ring_info['color'], f"Jupiter: {ring_info['name']}<br><br>{ring_info['description']}",
            f"Jupiter: {ring_info['name']}"
        ))
    
    return traces

# Source: NASA Jupiter Magnetosphere Overview; Juno Mission
# Verified: April 2026 via Gemini fact-check
jupiter_magnetosphere_info = (

            "Jupiter's magnetosphere extends up to 100 Jupiter radii on the sunward side<br>"
            "and forms a magnetotail stretching beyond Saturn's orbit in the opposite direction.<br>"
            "It traps charged particles, creating intense radiation belts that would be lethal to humans.<br><br>"

            "Io plasma torus: A donut-shaped region of charged particles emanating from<br>"
            "Jupiter's moon Io due to volcanic activity. These particles become trapped<br>"
            "in Jupiter's magnetic field, forming this distinctive structure.<br><br>"  

            "Inner radiation belt: Intense region of trapped high-energy particles near Jupiter<br>"
            "Middle radiation belt: Region of trapped charged particles at intermediate distances from Jupiter<br>"
            "Outer radiation belt: Extended region of trapped particles in Jupiter's outer magnetosphere"                      
)