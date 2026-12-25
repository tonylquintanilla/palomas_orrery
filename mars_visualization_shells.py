"""
mars_visualization_shells.py - Mars interior and remnant field shell traces.

Sphere shells for Mars interior layers (inner core through crust),
atmosphere, upper atmosphere, remnant magnetosphere, and Hill sphere.
Mars lacks a global dipole field; its magnetosphere represents crustal
magnetic anomalies.

Consumed by: planet_visualization.py (routing dispatcher)

Role: rendering/shells
Domain: orrery

Module updated: May 2026 with Anthropic's Claude Opus 4.7
    D3.1 sweep (May 2026): hovertext/legendgroup consolidation.
    April 17, 2026: provenance audit source citations added, Gemini fact-check applied.
    All claims verified correct; no factual corrections needed.
    Provenance audit identified by Anthropic's Claude Opus 4.7
May 27, 2026: Stage 3 info-marker standard sweep + Sun Direction cleanup
    (Opus 4.7). 6 info markers brought to red-border standard;
    1 red-on-red exception preserved on crust (Mars red rgb(188, 39, 50));
    2 dormant sun_direction calls removed (upper_atmosphere, hill_sphere
    -- v9 Residual Cleanup item 1); dead import removed.
May 28, 2026: Phase 1 re-pipe (Opus 4.7). 1 live inline info marker
    routed through orrery_rendering.create_info_marker() factory
    (Hill Sphere). Already at factory size 8 / opacity 1.0; no visual
    change beyond factory routing.
May 29, 2026: Crustal Magnetic Fields info marker (magnetosphere builder)
    given border_color='white' for contrast against its magenta dots
    (Mode 5). Magnetosphere and bow-shock markers keep factory red.
September 1, 2026 (L-254, Opus 5): the seven dead create_mars_*_shell
    functions are marked as dead in their own docstrings, and a dispatch
    note above the section names the one that is live
    (create_mars_magnetosphere_shell). An orphaned second docstring in
    create_mars_hill_sphere_shell, wrongly reading 'Creates Mars's upper
    atmosphere shell.', was removed in the same pass. Annotation only --
    no function removed and no behaviour changed.
Module updated: October 27, 2026 with Anthropic's Claude Opus 5.5 (L-492:
    the stale "set manual scale" and "MB per frame" sentences removed
    from the hover and info text; the opening view frames every shell).
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    the surfaces: mars_crust_info is the approved words of
    documentation/WORDS_L558_surfaces_rewrite_20261214.md in three parts,
    every figure printed from its row; the hover and the checkbox
    tooltip both show it. The dead create_mars_crust_shell()
    reads the same string, where it held an older copy.)
Module updated: December 19, 2026 with Anthropic's Claude Opus 5.5 (L-597,
    after Tony's phone look: the short box's sentence numbers, short= beside mars_crust_info)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-600:
    a comma in the surface's mean radius; none in its three equator
    radii, surface_box's one exception.)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-610:
a source for every sentence of the crust's box, MARS_CRUST_SOURCES).
"""
import numpy as np
import math
import plotly.graph_objs as go
from planet_visualization_utilities import (MARS_RADIUS_AU, create_sphere_points, create_magnetosphere_shape, create_bow_shock_shape)
# L-558 (2026-12-16): the surface words print their figures from the store.
from planet_visualization_utilities import surface_box, give_or_take
from constants_rows import row_text
from orrery_rendering import rotate_to_sunward, create_info_marker

# Mars Shell Creation Functions

# DISPATCH NOTE (L-254, 2026-09-01). ONE builder in this file is live:
# create_mars_magnetosphere_shell, reached through the CUSTOM_SHELLS
# 'builder' string in shell_configs.py that planet_visualization.py
# resolves by rsplit('.', 1) + getattr. EVERY OTHER create_mars_*_shell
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

mars_inner_core_info = (
            "A Solid Inner Core: Based on seismic data from the InSight lander, scientists have strong evidence that Mars \n" 
            "possesses a solid inner core. This inner core is primarily composed of iron and nickel, similar to Earth's."
)

def create_mars_inner_core_shell(center_position=(0, 0, 0)):
    """Creates Mars's inner core shell.

    DEAD CODE (L-254, 2026-09-01). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 0.5,  # Inner core: 0-50% of Mars's radius
        'color': 'rgb(255, 180, 140)',  # Orange-red for hot iron core
        'opacity': 1.0,
        'name': 'Inner Core',
        'description': (
            "A Solid Inner Core: Based on seismic data from the InSight lander, scientists have strong evidence that Mars <br>" 
            "possesses a solid inner core. This inner core is primarily composed of iron and nickel, similar to Earth's.<br><br>"
            "The differentiation into a solid inner core and a liquid outer core is primarily driven by:<br>"
            "* Temperature Gradient: The temperature increases significantly as you move towards the center of the planet. <br>" 
            "  The very high pressure at the center raises the melting point of the metallic core material. The inner core <br>" 
            "  is where the pressure exceeds the melting point at that temperature, forcing the metal into a solid state. <br>" 
            "  The outer core is still hot enough to be liquid at the prevailing pressures.<br>"
            "* Compositional Differences: The presence of lighter elements in the outer core also contributes to its lower <br>" 
            "  melting point compared to the purer iron-nickel of the inner core.<br>"
            "* Differences from Earth's Core:"
            "  * Size: Mars' core is proportionally larger relative to the planet's overall size compared to Earth's core.<br>"
            "  * Density: The lower overall density of Mars suggests that its core likely contains a higher percentage of <br>" 
            "    lighter elements than Earth's core.<br>" 
            "  * Lack of a Global Dynamo (Currently): Earth's liquid outer core is convecting, which, along with the planet's <br>" 
            "    rotation, generates our global magnetic field (the geodynamo). The fact that Mars currently lacks a global <br>" 
            "    magnetic field suggests that the convection in its liquid outer core is either absent, very weak, or organized <br>" 
            "    differently. This could be due to its smaller size, different cooling history, or the higher abundance of <br>" 
            "    lighter elements affecting its fluid dynamics.<br>" 
            "The precise composition and dynamics of these layers are still subjects of ongoing research and analysis of data.<br><br>" 
            "Past Magnetosphere: Scientists believe that early in its history, Mars did possess a global magnetic field, <br>" 
            "much like Earth's. This would have created a significant magnetosphere, deflecting much of the solar wind and <br>" 
            "cosmic radiation. However, unlike Earth, Mars lost its global magnetic field billions of years ago. The exact <br>" 
            "reasons are still being investigated, but theories involve the cooling and solidification of its iron core, which <br>" 
            "would have stopped the dynamo process that generates a global magnetic field. Today, Mars doesn't have a planet-wide <br>" 
            "magnetosphere generated by a global magnetic field. However, the Mars Global Surveyor mission discovered strong, <br>" 
            "localized magnetic fields embedded in certain regions of the Martian crust, particularly in the ancient southern <br>" 
            "highlands. These are remnants of the early global field. These localized fields can create small, localized <br>" 
            "magnetospheres, but they don't provide planet-wide protection like Earth's magnetosphere."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * MARS_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Mars: {layer_info['name']}"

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

mars_outer_core_info = (
            "A Liquid Outer Core: Surrounding the solid inner core is believed to be a liquid outer core, also primarily \n" 
            "made of iron and nickel, but likely containing a significant amount of lighter elements like sulfur, oxygen, \n" 
            "or even hydrogen. The presence of these lighter elements would lower the melting point of the iron-nickel alloy, \n" 
            "allowing it to remain liquid despite the pressure."
)

def create_mars_outer_core_shell(center_position=(0, 0, 0)):
    """Creates Mars's outer core shell.

    DEAD CODE (L-254, 2026-09-01). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 0.8,  # Outer core: 50-80% of Mars's radius
        'color': 'rgb(255, 140, 0)',  # Deeper orange for liquid metal
        'opacity': 0.8,
        'name': 'Outer Core',
        'description': (
            "A Liquid Outer Core: Surrounding the solid inner core is believed to be a liquid outer core, also primarily <br>" 
            "made of iron and nickel, but likely containing a significant amount of lighter elements like sulfur, oxygen, <br>" 
            "or even hydrogen. The presence of these lighter elements would lower the melting point of the iron-nickel alloy, <br>" 
            "allowing it to remain liquid despite the pressure.<br><br>"
            "The differentiation into a solid inner core and a liquid outer core is primarily driven by:<br>"
            "* Temperature Gradient: The temperature increases significantly as you move towards the center of the planet. <br>" 
            "  The very high pressure at the center raises the melting point of the metallic core material. The inner core <br>" 
            "  is where the pressure exceeds the melting point at that temperature, forcing the metal into a solid state. <br>" 
            "  The outer core is still hot enough to be liquid at the prevailing pressures.<br>"
            "* Compositional Differences: The presence of lighter elements in the outer core also contributes to its lower <br>" 
            "  melting point compared to the purer iron-nickel of the inner core.<br>"
            "* Differences from Earth's Core:"
            "  * Size: Mars' core is proportionally larger relative to the planet's overall size compared to Earth's core.<br>"
            "  * Density: The lower overall density of Mars suggests that its core likely contains a higher percentage of <br>" 
            "    lighter elements than Earth's core.<br>" 
            "  * Lack of a Global Dynamo (Currently): Earth's liquid outer core is convecting, which, along with the planet's <br>" 
            "    rotation, generates our global magnetic field (the geodynamo). The fact that Mars currently lacks a global <br>" 
            "    magnetic field suggests that the convection in its liquid outer core is either absent, very weak, or organized <br>" 
            "    differently. This could be due to its smaller size, different cooling history, or the higher abundance of <br>" 
            "    lighter elements affecting its fluid dynamics.<br>" 
            "The precise composition and dynamics of these layers are still subjects of ongoing research and analysis of data."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * MARS_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Mars: {layer_info['name']}"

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

mars_mantle_info = (
            "Mantle: Surrounding the core is a silicate mantle, similar to Earth's. It's composed of dense rocks rich in \n" 
            "elements like silicon, oxygen, iron, and magnesium."
)

def create_mars_mantle_shell(center_position=(0, 0, 0)):
    """Creates Mars's mantle shell.

    DEAD CODE (L-254, 2026-09-01). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 0.98,  # Upper mantle: 80-98% of Mars's radius
        'color': 'rgb(205, 85, 85)',  # Lighter reddish-brown
        'opacity': 0.6,
        'name': 'Mantle',
        'description': (
            "Mantle: Surrounding the core is a silicate mantle, similar to Earth's. It's composed of dense rocks rich in <br>" 
            "elements like silicon, oxygen, iron, and magnesium. While \"upper mantle\" isn't a formal layer name in the <br>" 
            "same way as Earth's, scientists do discuss different regions within the mantle based on mineral phase transitions <br>" 
            "that occur at different depths and pressures. For example, there might be an upper and lower transition zone <br>" 
            "within the mantle, similar in concept to Earth's, although the specific minerals and depths would differ due to <br>" 
            "Mars' unique composition and internal pressures."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * MARS_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Mars: {layer_info['name']}"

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

# L-558 (2026-12-16): Mars's surface words, as Tony approved them
# (documentation/WORDS_L558_surfaces_rewrite_20261214.md, rows MA-1a to MA-2c, in
# that file's order), every figure printed from its row in constants_new.py.
# One store: the checkbox tooltip shows this text, and SHELL_CONFIGS'
# hover is made from it. The words it replaces, and their citations and
# cross-checks, went with them (the 70 km average, 'or even thicker').
# The box's sources, as data a panel can read (surface_box, source_problems):
# a source for every sentence (L-610, Dec 24, 2026).
MARS_CRUST_SOURCES = [
    {'text': 'NASA, "Mars: Facts"',
     'url': 'https://science.nasa.gov/mars/facts/',
     'see': (1,), 'measure': (5,)},
    {'text': 'Smith, D. E. and others (1999), "The Global Topography of Mars '
             'and Implications for Surface Evolution", Science 284',
     'url': 'https://authors.library.caltech.edu/52119',
     'see': (3, 4), 'infer': (8,)},
    {'text': 'JPL image page PIA00408, "Tharsis", 1998',
     'url': 'https://www.jpl.nasa.gov/images/pia00408-tharsis/',
     'see': (4,)},
    {'row': 'MARS_MEAN_RADIUS_KM', 'measure': (1,)},
    {'row': 'MARS_MOLA_SHAPE_ACCURACY_M', 'measure': (2, 3)},
    {'row': 'MARS_EQUATOR_RADIUS_MIN_KM', 'measure': (2, 4)},
    {'text': 'Connerney, J. E. P. and others (2001), "The Global Magnetic '
             'Field of Mars and Implications for Crustal Evolution"',
     'url': 'https://mgs-mager.gsfc.nasa.gov/publications/grl_28_connerney/'
            'grl_28_connerney_paper.html',
     'measure': (6,), 'infer': (1,)},
    {'text': 'NASA, "First 3-D Map of Mars Magnetic Topology", 2017',
     'url': 'https://science.nasa.gov/wp-content/uploads/2023/05/'
            'NuggetFirst3_DMapofMarsMagneticTopology20171013.pdf',
     'measure': (7,)},
    {'row': 'MARS_CRUST_THICKNESS_INSIGHT_SECOND_KM', 'infer': (2, 3, 4, 5)},
    {'row': 'MARS_CRUST_THICKNESS_AVERAGE_LOW_KM', 'infer': (6, 7)},
]
mars_crust_info = surface_box(
    see=[
        "Mars has a central core, a rocky mantle and a solid crust.",
        "This ball shows the crust.",
        "Mars's ground is low in the north and high in the south.",
        "Its main features include the volcanic Tharsis region and the "
        "Hellas impact basin.",
    ],
    measure=[
        f"This ball is drawn at Mars's mean radius: "
        f"{row_text('MARS_MEAN_RADIUS_KM', grouping=True)} km, give or take "
        f"{give_or_take('MARS_MEAN_RADIUS_KM')} km.",
        "The Mars Orbiter Laser Altimeter measured the height of Mars's "
        "ground.",
        f"Its measurements were turned into models of Mars's shape that are "
        f"accurate in height to about "
        f"{row_text('MARS_MOLA_SHAPE_ACCURACY_M')} meter.",
        # No comma in these three: surface_box's rule, a figure with exactly
        # three decimals (Tony, Dec 24, 2026, L-600).
        f"Around the equator the radius varies from "
        f"{row_text('MARS_EQUATOR_RADIUS_MIN_KM')} km to "
        f"{row_text('MARS_EQUATOR_RADIUS_MAX_KM')} km, with a mean of "
        f"{row_text('MARS_EQUATOR_RADIUS_MEAN_KM')} km.",
        "Mars has no global magnetic field today.",
        "Strong magnetism in its crust appears to be mainly confined to the "
        "ancient, heavily cratered highlands in the south.",
        "Some of these magnetic fields form closed loops (miniature "
        "magnetospheres).",
    ],
    infer=[
        "The way these magnetic sources are spread over the planet is "
        "consistent with a dynamo that reversed and that halted early in "
        "Mars's history.",
        "A study used InSight's seismic data to work out the structure of "
        "the crust beneath InSight's landing site.",
        "It gives two thicknesses for the crust there, depending on which "
        "boundary in the ground is the bottom of the crust.",
        f"One is {row_text('MARS_CRUST_THICKNESS_INSIGHT_SECOND_KM')} km, "
        f"give or take "
        f"{give_or_take('MARS_CRUST_THICKNESS_INSIGHT_SECOND_KM')} km.",
        f"The other is {row_text('MARS_CRUST_THICKNESS_INSIGHT_THIRD_KM')} "
        f"km, give or take "
        f"{give_or_take('MARS_CRUST_THICKNESS_INSIGHT_THIRD_KM')} km.",
        "Maps of Mars's gravity and of the height of its ground extend that "
        "one measurement to the whole planet.",
        f"They put the average thickness of the crust between "
        f"{row_text('MARS_CRUST_THICKNESS_AVERAGE_LOW_KM')} and "
        f"{row_text('MARS_CRUST_THICKNESS_AVERAGE_HIGH_KM')} km.",
        "Rock thrown out of Hellas adds to the height of the south.",
    ],
    sources=MARS_CRUST_SOURCES,
    shows={'see': (2,)},
    # L-597 (Dec 19, 2026): the short box, as sentence numbers of the
    # parts above, counted from 1; the website's box shows only these,
    # its i panel every sentence. Tony's approval of the drafts, Dec 19
    # (21:32 and 21:51; the words stay here, never a second copy).
    short={'measure': (1, 2, 3, 5), 'infer': (2, 3, 4, 5)},
)

def create_mars_crust_shell(center_position=(0, 0, 0)):
    """Creates Mars's crust shell using Mesh3d for better performance with improved hover.

    DEAD CODE (L-254, 2026-09-01). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.0,  # Crust: 100% of Mars's radius
        'color': 'rgb(188, 39, 50)',  # Mars red
        'opacity': 1.0,
        'name': 'Crust',
        'description': mars_crust_info,
    }
    
    # Calculate radius in AU
    radius = layer_info['radius_fraction'] * MARS_RADIUS_AU
    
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
        name=f"Mars: {layer_info['name']}",
        legendgroup=f"Mars: {layer_info['name']}",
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
    trace_name = f"Mars: {layer_info['name']}"

    # NOTE: red-on-red exception preserved -- Mars crust color is
    # rgb(188, 39, 50) ('Mars red'), which would lose contrast
    # against a red border. Entire old inline pattern kept per
    # v12 convention.
    hover_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=6, color=layer_info['color'], opacity=0.9,  # exception
                    symbol='cross', line=dict(color='white', width=1)),
        name=trace_name,
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[f"Mars: {layer_info['name']}"],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    return [surface_trace, hover_trace]

mars_atmosphere_info = (
            "Atmosphere: Mars has a thin atmosphere, much less dense than Earth's. It's primarily composed of carbon dioxide \n" 
            "(about 95%), with small amounts of nitrogen, argon, and other gases."
)

def create_mars_atmosphere_shell(center_position=(0, 0, 0)):
    """Creates Mars's lower atmosphere shell.

    DEAD CODE (L-254, 2026-09-01). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.02,  # Troposphere
        'color': 'rgb(150, 200, 255)',  # Light blue for atmosphere
        'opacity': 0.5,
        'name': 'Lower Atmosphere',
        'description': (
            "Atmosphere: Mars has a thin atmosphere, much less dense than Earth's. It's primarily composed of carbon dioxide <br>" 
            "(about 95%), with small amounts of nitrogen, argon, and other gases.<br><br>" 
            "Scientists often divide the Martian atmosphere into layers based on temperature profiles, similar to Earth's <br>" 
            "atmosphere, although some layers are absent or behave differently:<br>" 
            "* Troposphere: This is the lowest layer, extending from the surface up to about 40-50 kilometers (25-31 miles). <br>" 
            "  Most of Mars' weather, like dust storms and convection, occurs here. The temperature generally decreases with altitude.<br>" 
            "* Mesosphere: Above the troposphere, extending from about 50 to 100 kilometers (31 to 62 miles). This layer has the <br>" 
            "  lowest temperatures in the Martian atmosphere as carbon dioxide efficiently radiates heat into space. Carbon dioxide <br>" 
            "  ice clouds have even been observed in the Martian mesosphere.<br>" 
            "* Thermosphere: Above the mesosphere, starting around 100 kilometers (62 miles) and extending to about 200 kilometers <br>" 
            "  (124 miles). This layer is heated by extreme ultraviolet radiation from the Sun, and temperatures increase with <br>" 
            "  altitude. However, it's still much colder than Earth's thermosphere."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * MARS_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Mars: {layer_info['name']}"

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

# Source: NASA MAVEN Mission; NASA Mars Fact Sheet
# Cross-checked: Claude 2026-08-01 -- MAVEN data (worksheet_claude_mars_visualization.md)
# Cross-checked: GPT 2026-08-01 -- NASA MAVEN (track1_gpt_independent_worksheet_mars_visualization.md)
mars_upper_atmosphere_info = (
            "Upper Atmosphere: Like Earth, Mars has upper atmospheric layers, including an ionosphere and exosphere, where \n" 
            "the atmosphere becomes very thin and interacts with solar radiation and the solar wind.\n\n" 
            "Exosphere: This is the outermost layer, starting above the thermosphere (around 200 km/124 miles) and gradually \n" 
            "thinning out into space. Atoms and molecules here are so far apart that they can escape the planet's gravity.\n\n" 
            "Interaction with Solar Wind: Without a global magnetosphere, the Martian atmosphere is directly exposed to the \n" 
            "solar wind, a stream of charged particles from the Sun. This interaction is believed to have played a significant \n" 
            "role in stripping away much of Mars' early, potentially thicker atmosphere and contributing to the loss of liquid \n" 
            "water on the surface."
)

def create_mars_upper_atmosphere_shell(center_position=(0, 0, 0)):
    """Creates Mars's upper atmosphere shell.

    DEAD CODE (L-254, 2026-09-01). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.06,  # Mesosphere, thermosphere, and exosphere
        'color': 'rgb(100, 150, 255)',  # Lighter blue
        'opacity': 0.3,
        'name': 'Upper Atmosphere',
        'description': (
            "Upper Atmosphere: Like Earth, Mars has upper atmospheric layers, including an ionosphere and exosphere, where <br>" 
            "the atmosphere becomes very thin and interacts with solar radiation and the solar wind.<br><br>" 
            "Exosphere: This is the outermost layer, starting above the thermosphere (around 200 km/124 miles) and gradually <br>" 
            "thinning out into space. Atoms and molecules here are so far apart that they can escape the planet's gravity.<br><br>" 
            "Interaction with Solar Wind: Without a global magnetosphere, the Martian atmosphere is directly exposed to the <br>" 
            "solar wind, a stream of charged particles from the Sun. This interaction is believed to have played a significant <br>" 
            "role in stripping away much of Mars' early, potentially thicker atmosphere and contributing to the loss of liquid <br>" 
            "water on the surface."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * MARS_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Mars: {layer_info['name']}"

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

# Source: NASA MAVEN Mission; Mars Global Surveyor (crustal magnetic fields);
# Source+: Vignes et al. 2000, GRL 27 (MPB 1.29 R_M, bow shock 1.64 R_M)
# Cross-checked: Claude 2026-08-01 -- Vignes et al. (worksheet_claude_mars_visualization.md)
# Cross-checked: GPT 2026-08-01 -- Vignes et al. (track1_gpt_independent_worksheet_mars_visualization.md)
mars_magnetosphere_info = (
    "Unlike Earth, Mars lacks a global magnetic field generated by its core. Instead, it has:\n\n"
    "1. Induced Magnetosphere: Created by the interaction between the solar wind and Mars' ionosphere. "
    "It's much weaker and closer to the planet than Earth's magnetosphere, extending only about 1-2 Mars radii "
    "on the Sun-facing side.\n\n"
    "2. Bow Shock: Still forms where the solar wind first encounters Mars' atmosphere and ionosphere, "
    "but it's much closer to the planet (around 1.6 Mars radii).\n\n"
    "3. Crustal Magnetic Fields: Localized 'mini-magnetospheres' created by magnetized regions in Mars' crust, "
    "particularly in the southern hemisphere. These are remnants of Mars' ancient global magnetic field "
    "that existed billions of years ago."
)

def create_mars_magnetosphere_shell(center_position=(0, 0, 0), sun_position=(0, 0, 0)):
    """Creates Mars' induced magnetosphere and localized crustal magnetic fields."""
    traces = []
    
    # Parameters for Mars magnetosphere components (in Mars radii)
    params = {
        # Smaller, compressed sunward side
        'sunward_distance': 1.29,  # Source: Vignes et al. 2000, MGS -- MPB subsolar 1.29 R_M (Vignes pair with 1.64 shock)
        
        # Smaller equatorial and polar extensions
        'equatorial_radius': 2.0,
        'polar_radius': 1.7,
        
        # Shorter magnetotail
        'tail_length': 10.0,  # Much shorter than Earth's
        'tail_base_radius': 2.5,
        'tail_end_radius': 4.0,
    }
    
    # Scale everything by Mars's radius in AU
    for key in params:
        params[key] *= MARS_RADIUS_AU
    
    # Create magnetosphere main shape - reusing Earth's function but with Mars parameters
    x, y, z = create_magnetosphere_shape(params)
    
    # Unpack center position
    center_x, center_y, center_z = center_position
    
    # 1. Add the main induced magnetosphere structure
    # Rotate to actual sunward direction, then offset to center position
    x, y, z = np.array(x), np.array(y), np.array(z)
    x, y, z = rotate_to_sunward(x, y, z, center_position=center_position, sun_position=sun_position)
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    magnetosphere_text = [
                            "Unlike Earth, Mars lacks a global magnetic field generated by its core. Instead, it has:<br>"
                            "1. Induced Magnetosphere: Created by the interaction between the solar wind and Mars' ionosphere. <br>"
                            "   It's much weaker and closer to the planet than Earth's magnetosphere, extending only about 1-2 Mars radii <br>"
                            "   on the Sun-facing side.<br>"
                            "2. Bow Shock: Still forms where the solar wind first encounters Mars' atmosphere and ionosphere, <br>"
                            "   but it's much closer to the planet (around 1.6 Mars radii).<br>"
                            "3. Crustal Magnetic Fields: Localized 'mini-magnetospheres' created by magnetized regions in Mars' crust, <br>"
                            "   particularly in the southern hemisphere. These are remnants of Mars' ancient global magnetic field <br>"
                            "   that existed billions of years ago."
                 ]
    
    magnetosphere_customdata = ['Mars: Induced Magnetosphere']

    traces.append(
        go.Scatter3d(
            x=x, y=y, z=z,
            mode='markers',
            marker=dict(
                size=1.5,
                color='rgb(180, 180, 255)',
                opacity=0.2
            ),
            name='Mars: Induced Magnetosphere',
            legendgroup='Mars: Induced Magnetosphere',
            hoverinfo='skip',
            showlegend=True
        )
    )

    # Info marker at first point on magnetosphere structure.
    # Closes the C1 handoff TODO -- single info marker pattern applied
    # consistently with Mercury, Venus, etc.
    # Module updated: May 2026 with Anthropic's Claude Opus 4.7
    traces.append(create_info_marker(
        x[0], y[0], z[0],
        'rgb(180, 180, 255)',
        f"Mars: Induced Magnetosphere<br><br>{magnetosphere_text[0]}",
        'Mars: Induced Magnetosphere'
    ))

    # 2. Create and add bow shock
    bow_shock_standoff = 1.64 * MARS_RADIUS_AU  # Source: Vignes et al. 2000, MGS -- subsolar bow shock 1.64 R_M (Gemini Mode-7: 1.5 was too low; Vignes pair with MPB 1.29)
    bow_shock_width = 3.0 * MARS_RADIUS_AU  # legacy flank scale; ignored on conic path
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
    
    # Source: Vignes et al. 2000, GRL 27 (bow shock 1.64 R_M);
    # Source+: NASA Solar System Exploration (Earth comparison)
    # Cross-checked: Claude 2026-08-01 -- Vignes et al. (worksheet_claude_mars_visualization.md)
    # Cross-checked: GPT 2026-08-01 -- Vignes et al. (track1_gpt_independent_worksheet_mars_visualization.md)
    bow_shock_text = ["Mars Bow Shock: Forms where the supersonic solar wind first encounters<br>"
                "Mars' atmosphere and ionosphere. It's much closer to Mars (around 1.6 Mars radii)<br>"
                "compared to Earth's bow shock (around 15 Earth radii).<br>"
                "The Bow Shock points towards the Sun along the X-axis. The XY plane is the ecliptic."]
    
    bow_shock_customdata = ['Mars: Bow Shock']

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
            name='Mars: Bow Shock',
            legendgroup='Mars: Bow Shock',
            hoverinfo='skip',
            showlegend=True
        )
    )
    # Info marker at first point on bow shock structure
    traces.append(create_info_marker(
        bow_shock_x[0], bow_shock_y[0], bow_shock_z[0],
        'rgb(255, 200, 150)', f"Mars: Bow Shock<br><br>{bow_shock_text[0]}", 'Mars: Bow Shock'
    ))
    
    # 3. Create localized crustal magnetic fields (unique to Mars)
    # Focus on southern hemisphere where most are found
    
    # Parameters for crustal magnetic anomalies
    n_anomalies = 7  # Number of distinct magnetic anomalies to show
    max_field_radius = 0.3 * MARS_RADIUS_AU  # Maximum extent of crustal fields from surface
    
    crustal_field_text = ["Crustal Magnetic Fields: Localized 'mini-magnetospheres' created by magnetized<br>"
                  "regions in Mars' crust, particularly in the southern hemisphere. These are remnants<br>"
                  "of Mars' ancient global magnetic field that existed billions of years ago."]
    
    crustal_field_customdata = ['Mars: Crustal Magnetic Fields']
    
    # Generate random positions for the anomalies, mostly in southern hemisphere
    np.random.seed(42)  # For reproducibility
    
    # Create localized magnetic field lines for each anomaly
    for i in range(n_anomalies):
        # Mostly in southern hemisphere (negative z)
        theta = np.random.uniform(0, np.pi*2)
        phi = np.random.uniform(np.pi/2, np.pi)  # Southern hemisphere
        
        # Position on the surface
        surf_x = MARS_RADIUS_AU * np.sin(phi) * np.cos(theta)
        surf_y = MARS_RADIUS_AU * np.sin(phi) * np.sin(theta)
        surf_z = MARS_RADIUS_AU * np.cos(phi)
        
        # Create field lines emanating from this point
        n_lines = 15
        points_per_line = 10
        
        field_x = []
        field_y = []
        field_z = []
        
        for j in range(n_lines):
            # Random direction from the surface point
            line_theta = np.random.uniform(0, np.pi*2)
            line_phi = np.random.uniform(0, np.pi)
            
            # Create points along the field line
            for k in range(points_per_line):
                # Distance from surface increases along the line
                dist = (k / points_per_line) * max_field_radius
                
                # Field lines curve back toward surface (dipole-like)
                curve_factor = 1.0 - (k / points_per_line) ** 2
                
                # Adjusted direction accounting for curvature
                adj_phi = line_phi * curve_factor
                
                # Calculate position
                x = surf_x + dist * np.sin(adj_phi) * np.cos(line_theta)
                y = surf_y + dist * np.sin(adj_phi) * np.sin(line_theta)
                z = surf_z + dist * np.cos(adj_phi)
                
                field_x.append(x)
                field_y.append(y)
                field_z.append(z)
        
        # Apply center position offset
        field_x = np.array(field_x) + center_x
        field_y = np.array(field_y) + center_y
        field_z = np.array(field_z) + center_z
        
        traces.append(
            go.Scatter3d(
                x=field_x,
                y=field_y,
                z=field_z,
                mode='markers',
                marker=dict(
                    size=1.5,
                    color='rgb(255, 100, 255)',  # Distinct purple color for crustal fields
                    opacity=0.3
                ),
                name='Mars: Crustal Magnetic Fields',
                legendgroup='Mars: Crustal Magnetic Fields',
                hoverinfo='skip',
                showlegend=i==0  # Only show in legend once
            )
        )
        # Info marker only on first iteration
        if i == 0:
            traces.append(create_info_marker(
                field_x[0], field_y[0], field_z[0],
                'rgb(255, 100, 255)', f"Mars: Crustal Magnetic Fields<br><br>{crustal_field_text[0]}",
                'Mars: Crustal Magnetic Fields',
                border_color='white'  # crustal-field cross: white vs red border on magenta dots (May 29, 2026)
            ))

    return traces

# Source: Derived from NASA NSSDCA Mars Fact Sheet (a, GM_Mars)
# Source+: via standard Hill approximation, Claude Opus 5 2026-08-01
# Source+: Hill sphere varies with eccentricity (~0.98 Mkm perihelion to ~1.19 Mkm aphelion);
# Source+: ~1.084 Mkm / ~319.2 R_Mars is the semi-major axis average, using the
# Source+: project equatorial radius 3,396.2 km (Archinal et al. 2018).
# Corrected: 2026-08-05 -- the former ~324.5 R_Mars matched no published source
#         (1.5% high). The Aug-1 cross-check derived ~1.084 Mkm; that correction
#         reached this module but never reached shell_configs.py, and was then
#         reverted here by the Aug-4 consistency patch. Both copies now agree.
#         Note 319.8 appears in the worksheet: same 1.084 Mkm over the volumetric
#         mean radius 3,389.5 km. This project uses equatorial, so 319.2 is correct.
# Cross-checked: Claude 2026-08-01 -- NASA NSSDCA Mars Fact Sheet (worksheet_claude_mars_visualization.md)
# Cross-checked: GPT 2026-08-01 -- JPL SSD astrodynamic parameters (track1_gpt_independent_worksheet_mars_visualization.md)
mars_hill_sphere_info = (
            "Mars's Hill Sphere (extends to ~319.2 Mars radii or about 1.08 million km), which defines the region of its \n" 
            "gravitational influence and encompasses its two moons."
)

def create_mars_hill_sphere_shell(center_position=(0, 0, 0)):
    """Creates Mars's Hill sphere.

    DEAD CODE (L-254, 2026-09-01). Not on the render path: imported at
    planet_visualization.py and called nowhere. This body renders its
    sphere shells through SHELL_CONFIGS -> build_sphere_shell(). Edit
    that config, not this function -- a change here renders nothing.
    Retained pending the codebase-wide sweep in L-254.
    """
    # Define layer properties
    layer_info = {
        'radius_fraction': 319.2,  
        'color': 'rgb(0, 255, 0)',  # Green for Hill sphere
        'opacity': 0.15,
        'name': 'Hill Sphere',
        'description': (
                "Mars's Hill Sphere (extends to ~319.2 Mars radii or about 1.08 million km), which defines the region of its <br>" 
                "gravitational influence and encompasses its two moons.<br><br>" 
                "* Definition: The Hill sphere (sometimes called the Roche sphere or gravitational sphere of influence) of a <br>" 
                "  celestial body is the region around it where its own gravity is the dominant force attracting satellites. <br>" 
                "  Essentially, it's the space where a moon or spacecraft would primarily orbit that body rather than the larger <br>" 
                "  body it orbits (in Mars' case, the Sun).<br>" 
                "* Mars' Hill Sphere: The size of a planet's Hill sphere depends on its mass and its distance from the Sun. <br>" 
                "  Mars, being less massive than Earth and farther from the Sun, has a Hill sphere with a radius of approximately <br>" 
                "  1.1 million kilometers (about 0.007 AU).<br>" 
                "* Moons Within the Hill Sphere: Mars' two small moons, Phobos and Deimos, orbit well within Mars' Hill sphere, <br>" 
                "  which is why they are gravitationally bound to the planet and not the Sun.<br>" 
                "* Importance: The concept of the Hill sphere is crucial for understanding the stability of orbits around a planet. <br>" 
                "  Any object orbiting Mars within its Hill sphere is more likely to remain a satellite of Mars. If an object's <br>" 
                "  orbit extends beyond the Hill sphere, the Sun's gravity would become the dominant influence, potentially pulling <br>" 
                "the object into a heliocentric orbit.<br><br>"
                "The Hill sphere is the region around a where its own gravity is the dominant force in attracting satellites. For <br>" 
                "a planet orbiting a star, it's the region where the planet's gravity is stronger than the star's tidal forces.<br><br>" 
                "The Hill Sphere radius can be described in words as follows: it is equal to the planet's average distance from the <br>" 
                "Sun (its orbital semi-major axis) multiplied by the cube root of the ratio between the planet's mass and three times <br>" 
                "the Sun's mass. In other words, you take how far the planet orbits out from the Sun, then scale that distance by the <br>" 
                "cube root of (planet mass / [3 x solar mass]) to find the boundary within which the planet's gravity dominates over the Sun's."               
        )
    }

    # Hill sphere radius in Mars radii
    radius_fraction = 319.2  # 1,084,000 km / 3,396.2 km equatorial (Archinal 2018)
    
    # Calculate radius in AU
    radius_au = radius_fraction * MARS_RADIUS_AU
    
    # Create sphere points with fewer points for memory efficiency
    n_points = 30  # Reduced for large spheres
    x, y, z = create_sphere_points(radius_au, n_points=n_points)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    traces = [
        go.Scatter3d(
            x=x, y=y, z=z,
            mode='markers',
            marker=dict(
                size=1.0,
                color='rgb(0, 255, 0)',  # Green for Hill sphere
                opacity=0.25
            ),
            name=f"Mars: {layer_info['name']}",
            legendgroup=f"Mars: {layer_info['name']}",
            hoverinfo='skip',
            showlegend=True
        )
    ]
    r_info = radius_au * 1.05
    trace_name = f"Mars: {layer_info['name']}"
    # Phase 1 re-pipe (May 28, 2026): factory-routed for centralized styling.
    traces.append(create_info_marker(
        center_x, center_y, center_z + r_info,
        'rgb(0, 255, 0)',
        f"{trace_name}<br><br>{layer_info['description']}",
        trace_name
    ))
    

    return traces