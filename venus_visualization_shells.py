"""
venus_visualization_shells.py - Venus interior and atmosphere shell traces.

Sphere shells for Venus: core, mantle, crust, dense atmosphere, upper
atmosphere, induced magnetosphere, and Hill sphere. Venus has no intrinsic
magnetic field; its induced magnetosphere results from solar wind
interaction with the ionosphere.

Consumed by: planet_visualization.py (routing dispatcher)

Role: rendering/shells
Domain: orrery

Module updated: May 2026 with Anthropic's Claude Opus 4.7
    D3.1 sweep (May 2026): hovertext/legendgroup consolidation.
April 18, 2026: provenance audit source citations added, Gemini fact-check applied.
One correction: core radius updated from ~3,000 km to ~3,200 km per current
interior models (NASA Venus Fact Sheet; NASA Solar System Exploration).
All other claims confirmed (ESA Venus Express, NASA Pioneer Venus, NASA SSD).
Provenance audit identified by Anthropic's Claude Opus 4.7.
May 27, 2026: Stage 3 info-marker standard sweep + Sun Direction cleanup
    (Opus 4.7). 6 info markers brought to red-border standard;
    2 dormant sun_direction calls removed (upper_atmosphere, hill_sphere
    -- v9 Residual Cleanup item 1); dead import removed.
May 28, 2026: Phase 1 re-pipe (Opus 4.7). 1 live inline info marker
    routed through orrery_rendering.create_info_marker() factory
    (Hill Sphere). Already at factory size 8 / opacity 1.0; no visual
    change beyond factory routing.
September 1, 2026 (L-254, Opus 5): the six dead create_venus_*_shell
    functions are marked as dead in their own docstrings, and a dispatch
    note above the section names the one that is live
    (create_venus_magnetosphere_shell). Annotation only -- no function
    removed and no behaviour changed.
Module updated: October 27, 2026 with Anthropic's Claude Opus 5.5 (L-492:
    the stale "set manual scale" and "MB per frame" sentences removed
    from the hover and info text; the opening view frames every shell).
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    the surfaces: venus_crust_info is the approved words of
    documentation/WORDS_L558_surfaces_rewrite_20261214.md in three parts,
    every figure printed from its row; the hover and the checkbox
    tooltip both show it. The dead create_venus_crust_shell()
    reads the same string, where it held an older copy.)
Module updated: December 19, 2026 with Anthropic's Claude Opus 5.5 (L-597,
    after Tony's phone look: the short box's sentence numbers, short= beside venus_crust_info)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-600:
    a comma in the surface's radius.)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-610:
a source for every sentence of the crust's box, VENUS_CRUST_SOURCES).
"""
import numpy as np
import math
import plotly.graph_objs as go
from planet_visualization_utilities import (VENUS_RADIUS_AU, KM_PER_AU, create_sphere_points, create_magnetosphere_shape, create_bow_shock_shape)
# L-558 (2026-12-16): the surface words print their figures from the store.
from planet_visualization_utilities import (SHARED_SOURCES, give_or_take,
                                            surface_box)
from constants_rows import row_text
from orrery_rendering import rotate_to_sunward, create_info_marker

# Venus Shell Creation Functions

# DISPATCH NOTE (L-254, 2026-09-01). ONE builder in this file is live:
# create_venus_magnetosphere_shell, reached through the CUSTOM_SHELLS
# 'builder' string in shell_configs.py that planet_visualization.py
# resolves by rsplit('.', 1) + getattr. EVERY OTHER create_venus_*_shell
# function in this file is dead and says so in its own docstring. This
# body's sphere shells render through SHELL_CONFIGS ->
# build_sphere_shell(), so editing a dead function here changes nothing.
#
# No count is written here, on purpose. A count in a comment is a
# hand-maintained copy of something the file already reports; add a
# builder and the number rots with nothing to catch it. The live one is
# named and the dead ones are marked one by one, so both survive the
# file changing.
#
# ON THE PATTERN: L-254 measures create_*_shell. Live builders that do
# NOT match that pattern exist in other modules --
# create_jupiter_ring_system, create_sun_streamer_band and
# create_mercury_sodium_tail among them. Read "dead" here as "dead, and
# measured against create_*_shell".
#
# The _info strings in this file are NOT dead. They are the canonical `\n`
# form, read by the Tk checkbox tooltips through celestial_objects.
# get_shell_tooltip_names() and globals(), and imported by
# shell_configs.py, which derives `<br>` from them at the Plotly
# boundary. Editing one changes what the user reads in two places.

# Source: NASA Venus Fact Sheet; NASA Solar System Exploration;
# Source+: iron-nickel core, radius ~3,200 km, lack of dynamo due to slow rotation or solid core.
# Cross-checked: Claude 2026-08-03 -- NASA Venus Fact Sheet (worksheet_claude_batch1_tier2.md)
# Cross-checked: GPT 2026-08-03 -- NASA Venus Fact Sheet (batch1_tier2_cross_check_gpt.md)
venus_core_info = (
            "Scientists infer that Venus has a central core, likely composed primarily of iron and nickel, similar to Earth's. \n" 
            "Its radius is estimated to be around 3,200 km. Due to the lack of a strong magnetic field, it's speculated that Venus's \n" 
            "core might be solid or only partially liquid, or that Venus's very slow rotation (243 days) prevents the convection \n" 
            "needed to drive a magnetic dynamo. The exact state and dynamics of Venus's core remain a topic of ongoing research."
)

def create_venus_core_shell(center_position=(0, 0, 0)):
    """Creates Venus's core shell.

    DEAD CODE (L-254, 2026-09-01). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 0.5,  # Inner core: 0-50% of Venus's radius
        'color': 'rgb(255, 180, 140)',  # Orange-red for hot iron core
        'opacity': 1.0,
        'name': 'Core',
        # Source: NASA Venus Fact Sheet; NASA Solar System Exploration;
        # Source+: iron-nickel core, radius ~3,200 km, no dynamo (slow rotation or solid core).
        # Cross-checked: Claude 2026-08-03 -- NASA Venus Fact Sheet (worksheet_claude_batch1_tier2.md)
        # Cross-checked: GPT 2026-08-03 -- NASA Venus Fact Sheet (batch1_tier2_cross_check_gpt.md)
        'description': (
            "Scientists infer that Venus has a central core, likely composed primarily of iron and nickel, similar to Earth's. <br>" 
            "Its radius is estimated to be around 3,200 km. Due to the lack of a strong magnetic field, it's speculated that Venus's <br>" 
            "core might be solid or only partially liquid, or that Venus's very slow rotation (243 days) prevents the convection <br>" 
            "needed to drive a magnetic dynamo. The exact state and dynamics of Venus's core remain a topic of ongoing research."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * VENUS_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Venus: {layer_info['name']}"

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

venus_mantle_info = (
            "Surrounding the core is a mantle made of hot, dense silicate rock, much like Earth's mantle. It's believed that heat \n" 
            "generated by radioactive decay within Venus drives slow convection currents in the mantle. These currents are thought \n" 
            "to be responsible for the planet's volcanism and tectonic activity, albeit different from Earth's plate tectonics"
)

def create_venus_mantle_shell(center_position=(0, 0, 0)):
    """Creates Venus's mantle shell.

    DEAD CODE (L-254, 2026-09-01). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 0.98,  # Lower mantle: 50-98% of Venus's radius; actually it is nearly 100%, but representing as 98%
        'color': 'rgb(230, 100, 20)',  # Reddish-brown
        'opacity': 0.7,
        'name': 'Mantle',
        'description': (
            "Surrounding the core is a mantle made of hot, dense silicate rock, much like Earth's mantle. It's believed that heat <br>" 
            "generated by radioactive decay within Venus drives slow convection currents in the mantle. These currents are thought <br>" 
            "to be responsible for the planet's volcanism and tectonic activity, albeit different from Earth's plate tectonics"
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * VENUS_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Venus: {layer_info['name']}"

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
    
# L-558 (2026-12-16): Venus's surface words, as Tony approved them
# (documentation/WORDS_L558_surfaces_rewrite_20261214.md, rows VE-1a to VE-5f, in
# that file's order), every figure printed from its row in constants_new.py.
# One store: the checkbox tooltip shows this text, and SHELL_CONFIGS'
# hover is made from it. The words it replaces, and their citations and
# cross-checks, went with them (basalt, 10 to 30 km, no plate tectonics, a single plate).
# The box's sources, as data a panel can read (surface_box, source_problems):
# a source for every sentence (L-610, Dec 24, 2026).
VENUS_CRUST_SOURCES = [
    {'text': 'NASA, "Venus: Facts"',
     'url': 'https://science.nasa.gov/venus/venus-facts/',
     'see': (1, 3), 'infer': (1, 2)},
    {'text': 'Taylor, F. W., Svedhem, H. and Head, J. W. (2018), "Venus: The '
             'Atmosphere, Climate, Surface, Interior and Near-Space '
             'Environment of an Earth-Like Planet", Space Science Reviews 214',
     'url': 'https://link.springer.com/article/10.1007/s11214-018-0467-8',
     'see': (2, 4), 'infer': (9, 10)},
    {'row': 'VENUS_RADIUS_KM', 'measure': (1, 2)},
    {'text': "NASA Planetary Data System, the Magellan topography data set's "
             'catalog',
     'url': 'https://pds.nasa.gov/data/mgn-v-rss-5-gravity-l2-v1.0/mg_5201/'
            'CATALOG/TOPODS.CAT',
     'measure': (2,)},
    {'row': 'VENUS_SURFACE_TEMPERATURE_K', 'measure': (3,)},
    {**SHARED_SOURCES['NIST_BAR'], 'measure': (4,)},
    {**SHARED_SOURCES['CGPM_ATMOSPHERE'], 'measure': (4,)},
    {**SHARED_SOURCES['NOAA_AIR_PRESSURE'], 'measure': (4,)},
    {'row': 'VENUS_CRUST_THICKNESS_LOW_KM', 'infer': (3,)},
    {'text': 'NASA, "NASA\'s Magellan Data Reveals Volcanic Activity on '
             'Venus", 2023',
     'url': 'https://www.nasa.gov/solar-system/nasas-magellan-data-reveals-'
            'volcanic-activity-on-venus/',
     'infer': (4,)},
    {'text': 'Sulcanese, D., Mitri, G. and Mastrogiuseppe, M. (2024), '
             '"Evidence of ongoing volcanic activity on Venus revealed by '
             'Magellan radar", Nature Astronomy 8',
     'url': 'https://www.nature.com/articles/s41550-024-02272-1',
     'infer': (5, 6)},
    {'text': 'Bhiravarasu, S. S. and others (2026), "Challenges to detecting '
             'present-day volcanism on Venus", Nature Astronomy 10',
     'url': 'https://doi.org/10.1038/s41550-026-02832-7',
     'infer': (7,)},
    {'text': 'Sulcanese, D., Mitri, G. and Mastrogiuseppe, M. (2026), "Reply '
             'to: Challenges to detecting present-day volcanism on Venus", '
             'Nature Astronomy 10',
     'url': 'https://doi.org/10.1038/s41550-026-02833-6',
     'infer': (8,)},
    {'text': 'Bjonnes, E. E. and others (2012), "Equilibrium resurfacing of '
             'Venus: Results from new Monte Carlo modeling and implications '
             'for Venus surface histories", Icarus 217',
     'url': 'https://www.d.umn.edu/dees/research/planetaryLab/documents/'
            'BjonnesEtAlMonteCarloVenus.Icarus2012.pdf',
     'infer': (10,)},
]
venus_crust_info = surface_box(
    see=[
        "Venus has a rocky outer crust.",
        "Radar on the Venera 15 and 16 spacecraft, and then on Magellan, "
        "revealed the surface in detail.",
        "Venus has valleys and high mountains dotted with volcanoes.",
        "The first photographs from the ground, taken at Venera 9's landing "
        "site in 1975, showed plains of broken volcanic rock.",
    ],
    measure=[
        f"This ball is drawn at Venus's mean radius: "
        f"{row_text('VENUS_RADIUS_KM', grouping=True)} km, give or take "
        f"{give_or_take('VENUS_RADIUS_KM')} km.",
        "Height measurements by the Magellan spacecraft, with Pioneer Venus "
        "and Venera data added, gave nearly the same mean radius.",
        f"Where one probe landed, a table of temperatures and pressures "
        f"gives {row_text('VENUS_SURFACE_TEMPERATURE_K')} kelvin and "
        f"{row_text('VENUS_SURFACE_PRESSURE_BAR')} bar.",
        "One bar is close to the pressure of the air at sea level on Earth.",
    ],
    infer=[
        "Venus's surface is relatively young.",
        "It was reshaped recently, in geologic terms.",
        f"A 2013 study puts the crust's average thickness between "
        f"{row_text('VENUS_CRUST_THICKNESS_LOW_KM')} and "
        f"{row_text('VENUS_CRUST_THICKNESS_HIGH_KM')} km, somewhat lower "
        f"than earlier estimates.",
        "A study reported in 2023 found that a vent on the volcano Maat Mons "
        "grew larger and changed shape over eight months in 1991, a sign "
        "that it erupted.",
        "A 2024 study suggests that the changes it describes are most "
        "reasonably explained as evidence of new lava flows.",
        "It relates the flows to volcanic activity during the Magellan "
        "spacecraft's radar mapping mission.",
        "In 2026 a paper argued instead that those changes fit differences "
        "in the angle of view.",
        "The 2024 study's authors replied that these objections do not "
        "account for their observations.",
        "How Venus's surface was renewed has two competing readings: all at "
        "once, or steadily, in local regions.",
        "Studies have shown that steady renewal fits the available crater "
        "data as well as renewal all at once.",
    ],
    sources=VENUS_CRUST_SOURCES,
    # L-597 (Dec 19, 2026): the short box, as sentence numbers of the
    # parts above, counted from 1; the website's box shows only these,
    # its i panel every sentence. Tony's approval of the drafts, Dec 19
    # (21:32 and 21:51; the words stay here, never a second copy).
    short={'infer': (1, 2, 9, 10)},
)

def create_venus_crust_shell(center_position=(0, 0, 0)):
    """Creates Venus's crust shell using Mesh3d for better performance with improved hover.

    DEAD CODE (L-254, 2026-09-01). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.0,  # Crust: 100% of Venus's radius
        'color': 'rgb(255, 255, 224)',  
        'opacity': 1.0,
        'name': 'Crust',
        'description': venus_crust_info,
    }
    
    # Calculate radius in AU
    radius = layer_info['radius_fraction'] * VENUS_RADIUS_AU
    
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
        name=f"Venus: {layer_info['name']}",
        legendgroup=f"Venus: {layer_info['name']}",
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
    trace_name = f"Venus: {layer_info['name']}"

    hover_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=8, color=layer_info['color'], opacity=1.0,
                    symbol='cross', line=dict(color='red', width=2)),
        name=trace_name,
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[f"Venus: {layer_info['name']}"],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    return [surface_trace, hover_trace]

# Source: NASA NSSDCA Venus Fact Sheet -- surface pressure 92 bars, surface
# Source+: temperature 464 degC, CO2 96.5%, N2 3.5%.
# Source+: Sanchez-Lavega 2018 -- troposphere/tropopause top range 60-65 km.
# Cross-checked: Claude 2026-08-03 -- NSSDCA Venus Fact Sheet (worksheet_claude_batch1_tier1_sourcing.md)
# Cross-checked: GPT 2026-08-03 -- NSSDCA Venus Fact Sheet (batch1_tier1_sourcing_gpt_independent.md)
# Note: duplicated text -- the description entry in create_venus_atmosphere_shell
# Note+: below carries a <br> copy of this block. Edit both copies together.
venus_atmosphere_info = (
            "Venus boasts an extremely dense atmosphere, about 92 to 93 times the pressure of Earth's atmosphere at the \n" 
            "surface. It is composed primarily of carbon dioxide (about 96.5%) and nitrogen (about 3.5%), with trace \n" 
            "amounts of other gases, including sulfuric acid clouds that completely enshroud the planet. This thick, \n" 
            "CO2-rich atmosphere creates a runaway greenhouse effect, making Venus the hottest planet in our solar \n" 
            "system with surface temperatures around 464 degC. The upper atmosphere exhibits a phenomenon called \n" 
            "\"super-rotation,\" where winds blow much faster than the planet's slow rotation."
)

def create_venus_atmosphere_shell(center_position=(0, 0, 0)):
    """Creates Venus's lower atmosphere shell.

    DEAD CODE (L-254, 2026-09-01). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.01,  
        'color': 'rgb(150, 200, 255)',  # Light blue for atmosphere
        'opacity': 0.5,
        'name': 'Lower Atmosphere',
        'description': (
            "Venus boasts an extremely dense atmosphere, about 92 to 93 times the pressure of Earth's atmosphere at the <br>" 
            "surface. It is composed primarily of carbon dioxide (about 96.5%) and nitrogen (about 3.5%), with trace <br>" 
            "amounts of other gases, including sulfuric acid clouds that completely enshroud the planet. This thick, <br>" 
            "CO2-rich atmosphere creates a runaway greenhouse effect, making Venus the hottest planet in our solar <br>" 
            "system with surface temperatures around 464 degC. The upper atmosphere exhibits a phenomenon called <br>" 
            "\"super-rotation,\" where winds blow much faster than the planet's slow rotation.<br><br>"
            "The \"lower atmosphere\" of Venus is generally considered to be the troposphere, which extends from the <br>" 
            "surface up to approximately 60-65 kilometers (visualization uses 60 km). This region contains the dense, <br>" 
            "hot air and the main cloud layers."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * VENUS_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Venus: {layer_info['name']}"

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

venus_upper_atmosphere_info = (
            "In summary, the upper atmosphere of Venus is a significant region:\n" 
            "* The mesosphere occupies roughly 1.5-1.6% of Venus's radius.\n" 
            "* The thermosphere extends to at least 3.3% of Venus's radius.\n" 
            "* The ionosphere spans a considerable range within the thermosphere and exosphere, potentially reaching about 8% or \n" 
            "  more of Venus's radius for significant charged particle densities. The exosphere gradually fades out into space."
)

def create_venus_upper_atmosphere_shell(center_position=(0, 0, 0)):
    """Creates Venus's upper atmosphere shell.

    DEAD CODE (L-254, 2026-09-01). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.08,  # Mesosphere, thermosphere, and exosphere
        'color': 'rgb(100, 150, 255)',  # Lighter blue
        'opacity': 0.3,
        'name': 'Upper Atmosphere',
        # Source: Bertaux et al. 2007, Nature 450:646 -- Venus mesosphere 60-100 km
        # Source+: (SPICAV/Venus Express stellar occultation). Mesosphere extent only.
        # Removed: thermosphere temperature and ionosphere peak altitude as specific
        #          values. Both are model- and time-dependent; softened in the display
        #          text rather than cited. VIRA-sourced values may restore them later.
        # Cross-checked: Claude 2026-08-03 -- Bertaux et al. 2007 (worksheet_claude_batch1_blind_lookup.md)
        # Cross-checked: GPT 2026-08-03 -- Bertaux et al. 2007 (batch1_blind_source_lookup_gpt.md)
        'description': (
            "The upper atmosphere of Venus is a complex and dynamic region extending far beyond the troposphere. It doesn't have the same distinct layers <br>" 
            "(stratosphere, mesosphere, thermosphere) as Earth's in the same way due to the very different thermal structure and composition. However, we can <br>" 
            "broadly consider the regions above the main cloud deck (around 70 km) as the upper atmosphere. Here's a look at some key parts of the upper atmosphere <br>" 
            "and their approximate extents:<br>" 
            "* Mesosphere (approximately 60 km to 90-100 km): Above the main cloud layers, the temperature starts to decrease with altitude. This region is considered <br>" 
            "  the mesosphere. It's a transition zone between the lower, rapidly rotating atmosphere and the upper atmosphere where solar radiation plays a more dominant <br>" 
            "  role. Extent in Venus radii: The top of this layer is around 90-100 km. So, the mesosphere extends up to about 1.5-1.6% of Venus's radius.<br>" 
            "* Thermosphere (approximately 90-100 km to 200+ km): Above the mesosphere, the temperature increases significantly with altitude due to the absorption of solar <br>" 
            "  extreme ultraviolet (EUV) radiation. This is the thermosphere. Unlike Earth's thermosphere, Venus's thermosphere is surprisingly cold. Temperatures <br>" 
            "  vary significantly with altitude, local time, and solar conditions, and the night side (the \"cryosphere\") is colder still. This is due to efficient <br>" 
            "  radiative cooling by carbon dioxide. The thermosphere is also where significant day-night differences in temperature and density occur due to Venus's slow <br>" 
            "  rotation. A global circulation pattern moves hot air from the dayside to the nightside at high altitudes. Extent in Venus radii: The thermosphere extends to at <br>" 
            "  least 200 km, and potentially much higher, gradually thinning into the exosphere. So, the thermosphere extends to at least 3.3% of Venus's radius.<br>" 
            "* Ionosphere (approximately 120 km to several hundred km): Within the thermosphere and extending into the exosphere lies the ionosphere, a region where solar <br>" 
            "  radiation has ionized the atmospheric gases, creating a layer of charged particles (ions and electrons). Venus has a substantial ionosphere, with peak electron <br>" 
            "  densities occurring in the upper atmosphere. The ionosphere plays a crucial role in interacting with the solar wind, as Venus lacks a strong global magnetic <br>" 
            "  field.<br>" 
            "  * The solar wind directly impacts the ionosphere, leading to the formation of an induced magnetosphere.<br>" 
            "  * The nightside ionosphere is more variable and less dense than the dayside ionosphere, but it can extend to very high <br>" 
            "    altitudes, even forming a long, comet-like tail under certain solar wind conditions.<br>" 
            "  Extent in Venus radii: The main part of the ionosphere extends from about 120 km to several hundred kilometers. If we consider an upper limit of, say, 500 km <br>" 
            "  for a significant ionospheric density: So, the ionosphere can extend up to about 8.3% of Venus's radius. However, the outermost fringes can be even more extended.<br>" 
            "* Exosphere (extends from where the atmosphere is very thin outwards into space): The uppermost layer of Venus's atmosphere is the exosphere, where the gas <br>" 
            "  density is so low that atoms and molecules can escape into space. The boundary between the thermosphere and exosphere (the exobase) is not sharply defined but <br>" 
            "  is generally considered to be above where collisions between particles become infrequent. This is likely several hundred kilometers above the surface. The <br>" 
            "  exosphere gradually fades into space and interacts directly with the solar wind. Extent in Venus radii: The exosphere has no well-defined upper limit. It extends <br>" 
            "  outwards until the planet's gravity is no longer the dominant force.<br>" 
            "In summary, the upper atmosphere of Venus is a significant region:<br>" 
            "* The mesosphere occupies roughly 1.5-1.6% of Venus's radius.<br>" 
            "* The thermosphere extends to at least 3.3% of Venus's radius.<br>" 
            "* The ionosphere spans a considerable range within the thermosphere and exosphere, potentially reaching about 8% or more of <br>" 
            "  Venus's radius for significant charged particle densities.<br>" 
            "* The exosphere gradually fades out into space. It's important to remember that these are approximate extents, and the <br>" 
            "  boundaries between these regions are not always sharp and can vary with solar activity and other factors. The upper <br>" 
            "  atmosphere of Venus is a subject of ongoing research, and future missions will undoubtedly refine our understanding of <br>" 
            "  its structure and dynamics."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * VENUS_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Venus: {layer_info['name']}"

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

# Source: ESA Venus Express: Magnetosphere; NASA Pioneer Venus Results;
# Source+: Zhang et al. 2007 -- induced magnetopause ~1.05 R_V;
# Source+: Shan et al. 2015 -- induced bow shock 1.4 R_V (range 1.36-1.46).
# Cross-checked: Claude 2026-08-03 -- Zhang 2007 / Shan 2015 (worksheet_claude_batch1_tier2.md)
# Cross-checked: GPT 2026-08-03 -- Zhang 2007 / Shan 2015 (batch1_tier2_cross_check_gpt.md)
venus_magnetosphere_info = (

            "Venus has a very weak, induced magnetosphere. Unlike Earth's magnetic field, which is generated internally by its \n" 
            "liquid iron core, Venus's weak magnetosphere is formed by the interaction of the solar wind with the planet's \n" 
            "ionosphere (the upper layer of its atmosphere containing charged particles). This induced magnetosphere is not as \n" 
            "effective at deflecting charged particles from the Sun as Earth's strong magnetic field."
)

def create_venus_magnetosphere_shell(center_position=(0, 0, 0), sun_position=(0, 0, 0)):

    """Creates Venus's magnetosphere."""
    traces = []
    
    # Parameters for magnetosphere components (in Venus radii)
    params = {
        # Compressed sunward side
        'sunward_distance': 1.05,  # Source: Zhang et al. 2007, Venus Express -- induced magnetopause ~300 km alt = 1.05 R_V (was 1.5; sits inside the 1.40 bow shock)
        
        # Equatorial extension (wider than polar)
        'equatorial_radius': 1.0,
        'polar_radius': 1.0,
        
        # Magnetotail parameters
        'tail_length': 60,  # Length of visible magnetotail
        'tail_base_radius': 1.5,  # Radius at the base of the tail
        'tail_end_radius': 30,  # Radius at the end of the tail
        
        # Radiation belts
    #    'inner_belt_distance': 1.5,  # Distance in Earth radii
    #    'outer_belt_distance': 4.5,  # Distance in Earth radii
    #    'belt_thickness': 0.5,
    }
    
    # Scale everything by Venus's radius in AU
    for key in params:
        params[key] *= VENUS_RADIUS_AU
    
    # Create magnetosphere main shape
    x, y, z = create_magnetosphere_shape(params)
    
    # Unpack center position
    center_x, center_y, center_z = center_position
    
    # 1. Add the main magnetosphere structure
    # Rotate to actual sunward direction, then offset to center position
    x, y, z = np.array(x), np.array(y), np.array(z)
    x, y, z = rotate_to_sunward(x, y, z, center_position=center_position, sun_position=sun_position)

    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    # Source: Edberg et al. 2024, JGR Space Physics 129, e2024JA032603 -- magnetotail
    # Source+: extends to ~45-60 R_V under active conditions;
    # Source+: Shan et al. 2015 -- induced bow shock 1.3-1.7 R_V.
    # Cross-checked: GPT 2026-08-03 -- Edberg et al. 2024 (batch1_tier2_cross_check_gpt.md)
    # Cross-checked: Gemini 2026-08-03 -- Edberg et al. 2024 (worksheet_gemini_batch1_followup.md)
    magnetosphere_text = ["Venus has no internal magnetic field. Its weak, induced magnetosphere forms where the solar wind <br>"
            "interacts with the planet's ionosphere, draping the solar-wind field into a comet-shaped cavity with a <br>"
            "sunward bow shock and a long anti-sunward magnetotail. Its size varies strongly with solar-wind conditions.<br><br>"
            "Extent (Venus radii, R_V):<br>"
            "* Bow shock (dayside): ~1.3 - 1.7 R_V from center. Points sunward along +X; XY plane is the ecliptic.<br>"
            "* Magnetopause (dayside): ~1.05 - 1.1 R_V; pushed inward under high solar-wind pressure.<br>"
            "* Magnetotail (nightside): tens of R_V, reaching ~45 - 60 R_V under active conditions."]
    
    magnetosphere_customdata = ['Venus: Magnetosphere']

    traces.append(
        go.Scatter3d(
            x=x, y=y, z=z,
            mode='markers',
            marker=dict(
                size=2.0,
                color='rgb(180, 180, 255)', # Light blue for magnetic field
                opacity=0.2
            ),
            name='Venus: Magnetosphere',
            legendgroup='Venus: Magnetosphere',
            hoverinfo='skip',
            showlegend=True
        )
    )
    # Info marker at first point on magnetosphere structure
    traces.append(create_info_marker(
        x[0], y[0], z[0],
        'rgb(180, 180, 255)', f"Venus: Magnetosphere<br><br>{magnetosphere_text[0]}", 'Venus: Magnetosphere'
    ))
    
    # 2. Create and add bow shock
    bow_shock_standoff = 1.4 * VENUS_RADIUS_AU  # Source: Shan et al. 2015, Venus Express (induced; range 1.36-1.46)
    bow_shock_width = 25 * VENUS_RADIUS_AU  # legacy flank scale; ignored on conic path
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
        bow_shock_x, bow_shock_y, bow_shock_z, center_position=center_position, sun_position=sun_position
    )

    bow_shock_x = bow_shock_x + center_x
    bow_shock_y = bow_shock_y + center_y
    bow_shock_z = bow_shock_z + center_z
    
    bow_shock_text = ["Bow Shock: The bow shock, which is the outermost boundary where the supersonic solar wind is slowed and <br>" 
                      "deflected by Venus, typically stands off a few thousand kilometers above the dayside surface. At the subsolar <br>" 
                      "point (the point directly facing the Sun), it's often located around ~0.3 to 0.7 radii above the surface, or <br>" 
                      "about 1.3 to 1.7 radii from the planet's center. However, this distance can vary significantly with solar wind <br>" 
                      "conditions.<br>"
                      "The Bow Shock points towards the Sun along the X-axis. The XY plane is the ecliptic."]
    
    bow_shock_customdata = ['Venus: Bow Shock']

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
            name='Venus: Bow Shock',
            legendgroup='Venus: Bow Shock',
            hoverinfo='skip',
            showlegend=True
        )
    )
    # Info marker at first point on bow shock structure
    traces.append(create_info_marker(
        bow_shock_x[0], bow_shock_y[0], bow_shock_z[0],
        'rgb(255, 200, 150)', f"Venus: Bow Shock<br><br>{bow_shock_text[0]}", 'Venus: Bow Shock'
    ))

    return traces

# Source: Derived from NASA NSSDCA Venus Fact Sheet inputs (Venus GM, perihelion
# Source+: distance 107.48 Mkm) via the standard Hill approximation,
# Source+: Claude Opus 5 2026-08-03.
# Source+: Perihelion gives ~1.004 Mkm = 166 Venus radii (the shell uses this);
# Source+: semi-major axis gives ~1.011 Mkm = 167.1 Venus radii.
# Source+: Venus has no natural moons, so body mass is the correct input.
# Cross-checked: GPT 2026-08-03 -- derived Hill radius (batch1_tier2_followup_gpt.md)
# Cross-checked: Claude 2026-08-03 -- derived Hill radius (worksheet_claude_batch1_tier2.md)
venus_hill_sphere_info = (
            "Venus's Hill Sphere is the region where its gravitational influence is dominant over the gravitational influence of \n" 
            "the Sun. The size of the Hill sphere depends on its mass and its distance from the Sun. Venus's Hill sphere extends \n" 
            "to approximately 1 million kilometers from the planet. Within this sphere, Venus's gravity is the primary force \n" 
            "attracting its own moons or any potential debris. However, Venus has no natural moons."
)

def create_venus_hill_sphere_shell(center_position=(0, 0, 0)):
    """Creates Venus's Hill sphere.

    DEAD CODE (L-254, 2026-09-01). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Hill sphere radius in Venus radii
    radius_fraction = 166  # Venus's Hill sphere is about 1 million km or 166 Venus radii
    
    # Calculate radius in AU
    radius_au = radius_fraction * VENUS_RADIUS_AU
    
    # Create sphere points with fewer points for memory efficiency
    n_points = 30  # Reduced for large spheres
    x, y, z = create_sphere_points(radius_au, n_points=n_points)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    # Create hover text
    hover_text = ("Venus's Hill Sphere (extends to ~166 Venus radii or about 1 million km)<br><br>" 
                "The Hill sphere is the region around a where its own gravity is the dominant force in attracting satellites. For <br>" 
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
            name='Venus: Hill Sphere',
            legendgroup='Venus: Hill Sphere',
            hoverinfo='skip',
            showlegend=True
        )
    ]
    r_info = radius_au * 1.05
    # Phase 1 re-pipe (May 28, 2026): factory-routed for centralized styling.
    traces.append(create_info_marker(
        center_x, center_y, center_z + r_info,
        'rgb(0, 255, 0)',
        f"Venus: Hill Sphere<br><br>{hover_text}",
        'Venus: Hill Sphere'
    ))
    

    return traces