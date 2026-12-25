"""
uranus_visualization_shells.py - Uranus interior, ring, and magnetosphere shell traces.

Sphere shells for Uranus interior (core, mantle, clouds). Custom geometry
for the ring system, radiation belts, tilted magnetosphere (~60 degrees
from rotation axis), and Hill sphere. Uranus rotates nearly on its side,
making its magnetosphere geometry unique.

Consumed by: planet_visualization.py (routing dispatcher)

Role: rendering/shells
Domain: orrery

Module updated: May 2026 with Anthropic's Claude Opus 4.7
    D3.1 sweep (May 2026): hovertext/legendgroup consolidation.
Source: NASA Uranus Fact Sheet; Ness et al. (1986) Science (magnetosphere/radiation belts);
Nettelmann et al. (2013) Icarus (interior model); Voyager 2 (1986) in-situ measurements.
May 27, 2026: Stage 3 info-marker standard sweep + ring marker geometry fix
    (Opus 4.7). 5 info markers brought to red-border standard; ring info
    markers fixed (Neptune 2C pattern -- degenerate two-rotation
    computation gave a radius-independent position).
June 2026: U3 with Anthropic's Claude Opus 4.8 -- retired the 105-deg belt/ring
    axial-tilt fudge; belts and rings now oriented by orient_to_planet_pole()
    (idealized_orbits.py) from the IAU pole vector. Render-validated.
Module updated: October 27, 2026 with Anthropic's Claude Opus 5.5 (L-492:
    the stale "set manual scale" and "MB per frame" sentences removed
    from the hover and info text; the opening view frames every shell).
Module updated: December 5, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    Uranus's fold, Part 3: two comments typed the pole's old figures; they
    now name the store, constants_new.planet_poles['Uranus'], corrected
    that day to the IAU's for Uranus itself. No code changed.)
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    the surfaces: uranus_cloud_layer_info is the approved words of
    documentation/WORDS_L558_surfaces_rewrite_20261214.md in three parts,
    every figure printed from its row; the hover and the checkbox
    tooltip both show it. The dead create_uranus_cloud_layer_shell()
    reads the same string, where it held an older copy.)
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    Half 1b: the giants' surface key is one_bar_level, Tony's word of
    Dec 16; the approved words are
    uranus_one_bar_level_info. The dead create_uranus_cloud_layer_shell()
    keeps its name, with a note where it is defined.)
Module updated: December 19, 2026 with Anthropic's Claude Opus 5.5 (L-597,
    after Tony's phone look: the short box's sentence numbers, short= beside uranus_one_bar_level_info)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-610:
a source for every sentence of the 1 bar level's box,
URANUS_ONE_BAR_LEVEL_SOURCES).
"""
import numpy as np
import math
import plotly.graph_objs as go
from planet_visualization_utilities import (URANUS_RADIUS_AU, KM_PER_AU, create_sphere_points, create_magnetosphere_shape, 
                                            rotate_points, create_bow_shock_shape)
# L-558 (2026-12-16): the surface words print their figures from the store.
from planet_visualization_utilities import (SHARED_SOURCES, give_or_take,
                                            surface_box)
from constants_rows import row_text
from orrery_rendering import create_ring_points, rotate_to_sunward, create_info_marker
from shared_utilities import create_sun_direction_indicator
from idealized_orbits import orient_to_planet_pole  # U3: pole-vector frame for belts/rings

# Uranus Shell Creation Functions

# Source: NASA Uranus Fact Sheet; Nettelmann et al. (2013) Icarus -- rocky core ~1 Earth mass, 5255 K estimate
uranus_core_info = (
            "Uranus core: Scientists believe Uranus has a relatively small, rocky core. This core is likely composed of silicate and <br>" 
            "metallic iron-nickel. It's estimated to have a mass roughly equivalent to that of Earth. Temperatures near the core can <br>" 
            "reach incredibly high values, around 4982 degC (5255 K) degrees Celsius."
)

def create_uranus_core_shell(center_position=(0, 0, 0)):
    """Creates Uranus's core shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 0.2,  # Approximately 20% of Uranus's radius
        'color': 'rgb(255, 215, 0)',  # estimated black body color at about 4982 degC (5255 K)
        'opacity': 1.0,
        'name': 'Core',
        'description': (
            "Uranus core: Scientists believe Uranus has a relatively small, rocky core. This core is likely composed of silicate and <br>" 
            "metallic iron-nickel. It's estimated to have a mass roughly equivalent to that of Earth. Temperatures near the core can <br>" 
            "reach incredibly high values, around 4982 degC (5255 K) degrees Celsius."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * URANUS_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Uranus: {layer_info['name']}"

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

# Source: Nettelmann et al. (2013) -- interior model; ice/rock mantle 10-13 Earth masses
uranus_mantle_info = (
            "mantle: Surrounding the rocky core is a dense fluid layer often referred to as an \"icy mantle.\" This layer makes up the <br>" 
            "majority (80% or more) of the planet's mass. It's not ice in the traditional sense but rather a hot, dense fluid <br>" 
            "containing water, ammonia, and methane under immense pressure. These are sometimes referred to as \"ices\" by planetary <br>" 
            "scientists. This mantle is electrically conductive and is thought to be the region where Uranus' unusual magnetic field <br>" 
            "is generated."
)

def create_uranus_mantle_shell(center_position=(0, 0, 0)):
    """Creates Uranus's matel shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 0.7,  # Up to about 70% of Uranus's radius
        'color': 'rgb(255, 138, 18)',  # estimated black body color at about 2,000 K
        'opacity': 0.9,
        'name': 'mantle',
        'description': (
            "mantle: Surrounding the rocky core is a dense fluid layer often referred to as an \"icy mantle.\" This layer makes up the <br>" 
            "majority (80% or more) of the planet's mass. It's not ice in the traditional sense but rather a hot, dense fluid <br>" 
            "containing water, ammonia, and methane under immense pressure. These are sometimes referred to as \"ices\" by planetary <br>" 
            "scientists. This mantle is electrically conductive and is thought to be the region where Uranus' unusual magnetic field <br>" 
            "is generated.<br>" 
            "* It's estimated to extend out to roughly 60-70% of Uranus' total radius.<br>" 
            "* The temperature of Uranus' mantle is thought to range from around 2,000 K at its outer edge to about 5,000 K near <br>" 
            "the core.<br>" 
            "* The theoretical black body color of Uranus' mantle would transition from a deep orange-red in the outer regions to <br>" 
            "a pale yellow-white in the deeper regions near the core, if we could somehow observe its thermal radiation directly."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * URANUS_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Uranus: {layer_info['name']}"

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

# L-558 (2026-12-16): Uranus's surface words, as Tony approved them
# (documentation/WORDS_L558_surfaces_rewrite_20261214.md, rows GI-1a to UR-5c, in
# that file's order), every figure printed from its row in constants_new.py.
# One store: the checkbox tooltip shows this text, and SHELL_CONFIGS'
# hover is made from it. The words it replaces, and their citations and
# cross-checks, went with them (the cloud pressures and composition).
# The box's sources, as data a panel can read (surface_box, source_problems):
# a source for every sentence (L-610, Dec 24, 2026).
URANUS_ONE_BAR_LEVEL_SOURCES = [
    {'text': 'NASA, "Uranus: Facts"',
     'url': 'https://science.nasa.gov/uranus/facts/',
     'see': (1, 7)},
    {'row': 'GIANT_RADIUS_LEVEL_BAR', 'see': (2,)},
    {**SHARED_SOURCES['NIST_BAR'], 'see': (3,)},
    {**SHARED_SOURCES['CGPM_ATMOSPHERE'], 'see': (3,)},
    {**SHARED_SOURCES['NOAA_AIR_PRESSURE'], 'see': (3,), 'measure': (9,)},
    {'row': 'URANUS_1BAR_TEMPERATURE_K', 'see': (4,), 'measure': (8,)},
    {**SHARED_SOURCES['GUILLOT_GIANTS'], 'see': (5,)},
    {'row': 'URANUS_H2S_CLOUD_LOW_BAR', 'see': (6, 7, 8), 'infer': (5,)},
    {'row': 'URANUS_RADIUS_KM', 'measure': (1,)},
    {'row': 'URANUS_POLAR_RADIUS_KM', 'measure': (1,)},
    {**SHARED_SOURCES['JPL_OCCULTATION'], 'measure': (4, 5, 6, 7)},
    {'row': 'URANUS_TROPOPAUSE_PRESSURE_MBAR', 'measure': (3, 9, 10)},
    {'row': 'URANUS_METHANE_CLOUD_PRESSURE_BAR', 'infer': (1,)},
    {'row': 'URANUS_ORTON_MATCH_LOW_BAR', 'infer': (2, 3, 4)},
    {**SHARED_SOURCES['HELLED_ICE_GIANTS'], 'infer': (6,)},
]
uranus_one_bar_level_info = surface_box(
    see=[
        "Uranus has no true surface.",
        f"This ball marks the level where the pressure is "
        f"{row_text('GIANT_RADIUS_LEVEL_BAR')} bar.",
        "One bar is close to the pressure of the air at sea level on Earth.",
        "Where a giant planet's atmosphere ends and its interior begins is "
        "difficult to determine.",
        "By convention, its radius is given at this level.",
        "Images from the Voyager cameras showed a greenish-blue world with "
        "faint bands and very few distinct features.",
        "The color comes from methane, which absorbs red light.",
        "Observations from Voyager, from the ground and from space "
        "telescopes have revealed a delicately banded atmosphere, with "
        "storms, waves and dark vortices.",
    ],
    measure=[
        f"Uranus's equatorial radius at this level is "
        f"{row_text('URANUS_RADIUS_KM', grouping=True)} km, give or take "
        f"{give_or_take('URANUS_RADIUS_KM')} km, and its polar radius is "
        f"{row_text('URANUS_POLAR_RADIUS_KM', grouping=True)} km, give or take "
        f"{give_or_take('URANUS_POLAR_RADIUS_KM')} km.",
        "This ball is drawn at the equatorial radius.",
        "The equator's figure comes from Voyager 2's radio occultation.",
        "A radio occultation uses a signal that passes through an "
        "atmosphere.",
        "The atmosphere changes the signal.",
        "The way the signal is changed gives the temperature and the "
        "pressure in the atmosphere.",
        "The technique has been part of the exploration of Venus, Mars and "
        "the outer planets.",
        f"Voyager 2's radio measurements gave a temperature of "
        f"{row_text('URANUS_1BAR_TEMPERATURE_K')} kelvin at this level, give "
        f"or take {give_or_take('URANUS_1BAR_TEMPERATURE_K')} kelvin.",
        f"Higher up, near the level where the pressure is "
        f"{row_text('URANUS_TROPOPAUSE_PRESSURE_MBAR')} millibar, a tenth of "
        f"a bar, the temperature is "
        f"{row_text('URANUS_TROPOPAUSE_TEMPERATURE_K')} kelvin, give or take "
        f"{give_or_take('URANUS_TROPOPAUSE_TEMPERATURE_K')} kelvin.",
        "That level is called the tropopause.",
    ],
    infer=[
        f"Voyager 2's radio measurements are consistent with a layer of "
        f"methane cloud below this level, centered where the pressure is "
        f"{row_text('URANUS_METHANE_CLOUD_PRESSURE_BAR')} bar.",
        "A 2014 study found Uranus's average temperatures several degrees "
        "warmer than one set of temperatures worked out from Voyager 2's "
        "radio measurements.",
        f"Another set from the same measurements matches the 2014 study "
        f"where the pressure is between roughly "
        f"{row_text('URANUS_ORTON_MATCH_LOW_BAR')} and "
        f"{row_text('URANUS_ORTON_MATCH_HIGH_BAR')} bar.",
        f"It does not match higher up, where the pressure is between "
        f"{row_text('URANUS_ORTON_MISMATCH_BOTTOM_BAR')} bar and "
        f"{row_text('URANUS_ORTON_MISMATCH_TOP_MBAR')} millibar.",
        f"A 2021 paper concludes that hydrogen sulfide ice forms an "
        f"important cloud layer deeper down, near where the pressure is "
        f"{row_text('URANUS_H2S_CLOUD_LOW_BAR')} to "
        f"{row_text('URANUS_H2S_CLOUD_HIGH_BAR')} bar.",
        "A 2025 paper says that models of Uranus and Neptune suggest the "
        "planets do not consist of distinct layers.",
    ],
    sources=URANUS_ONE_BAR_LEVEL_SOURCES,
    shows={'measure': (2,)},
    # L-597 (Dec 19, 2026): the short box, as sentence numbers of the
    # parts above, counted from 1; the website's box shows only these,
    # its i panel every sentence. Tony's approval of the drafts, Dec 19
    # (21:32 and 21:51; the words stay here, never a second copy).
    short={'see': (1, 2, 3, 4, 5, 6, 7), 'measure': (1, 2, 3, 8), 'infer': (1, 5, 6)},
)

# L-558 Half 1b (Dec 16, 2026): the key is one_bar_level now; this dead
# builder keeps its old name (nothing calls it; SHELL_CONFIGS draws).
def create_uranus_cloud_layer_shell(center_position=(0, 0, 0)):
    """Creates Uranus's cloud layer shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.0,  # the top of the troposphere is actually 1.002
        'color': 'rgb(173, 216, 230)',  # optical
        'opacity': 1.0,
        'name': 'Cloud Layer',
        'description': uranus_one_bar_level_info,
    }
    
    # Calculate radius in AU
    radius = layer_info['radius_fraction'] * URANUS_RADIUS_AU
    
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
        name=f"Uranus: {layer_info['name']}",
        legendgroup=f"Uranus: {layer_info['name']}",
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
    trace_name = f"Uranus: {layer_info['name']}"

    hover_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=8, color=layer_info['color'], opacity=1.0,
                    symbol='cross', line=dict(color='red', width=2)),
        name=trace_name,
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[f"Uranus: {layer_info['name']}"],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    return [surface_trace, hover_trace]

# Source: NASA Uranus Fact Sheet; Lindal et al. (1987) JGR -- Voyager 2 radio occultation; atmospheric structure
uranus_upper_atmosphere_info = (
            "Atmosphere: Uranus has a thick atmosphere primarily composed of Hydrogen (H2): Making up about 83% of the atmosphere; <br>" 
            "Helium (He): Constituting around 15%; Methane (CH4): Present in smaller amounts, around 2.3%. This methane absorbs red <br>" 
            "light, giving Uranus its characteristic blue-green hue. Trace amounts: Water (H2O) and ammonia (NH3) are also present <br>" 
            "in small quantities. Other hydrocarbons like ethane, acetylene, and methyl acetylene exist in trace amounts, formed by <br>" 
            "the breakdown of methane by sunlight. The atmosphere lacks the prominent banding seen on Jupiter and Saturn but does <br>" 
            "experience extremely cold temperatures, reaching as low as 49 Kelvin (-224  degC), making it the coldest planetary <br>" 
            "atmosphere in our solar system. The atmosphere is layered into a troposphere, stratosphere, and thermosphere."
)

def create_uranus_upper_atmosphere_shell(center_position=(0, 0, 0)):
    """Creates Uranus's upper atmosphere shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.16,  
        'color': 'rgb(240, 245, 250)',  # optical pale blue
        'opacity': 0.5,
        'name': 'Upper Atmosphere',
        'description': (
            "Atmosphere: Uranus has a thick atmosphere primarily composed of Hydrogen (H2): Making up about 83% of the atmosphere; <br>" 
            "Helium (He): Constituting around 15%; Methane (CH4): Present in smaller amounts, around 2.3%. This methane absorbs red <br>" 
            "light, giving Uranus its characteristic blue-green hue. Trace amounts: Water (H2O) and ammonia (NH3) are also present <br>" 
            "in small quantities. Other hydrocarbons like ethane, acetylene, and methyl acetylene exist in trace amounts, formed by <br>" 
            "the breakdown of methane by sunlight. The atmosphere lacks the prominent banding seen on Jupiter and Saturn but does <br>" 
            "experience extremely cold temperatures, reaching as low as 49 Kelvin (-224  degC), making it the coldest planetary <br>" 
            "atmosphere in our solar system. The atmosphere is layered into a troposphere, stratosphere, and thermosphere.<br>" 
            "* The altitude of the top of Uranus' thermosphere is not as sharply defined as the tropopause. The thermosphere <br>" 
            "  gradually transitions into the exosphere. The stratosphere extends up to about 4,000 kilometers above the 1 bar <br>" 
            "  level. The thermosphere and exosphere then extend from this altitude outwards. Some sources suggest the thermosphere <br>" 
            "  can reach as high as two Uranus radii from the planet's center.<br>" 
            "* Top of Stratosphere (approximate lower bound of Thermosphere): Radius at 1 bar level: ~ 25,559 km; Altitude of <br>" 
            "  stratopause: ~ 4,000 km; Equivalent radius: 25,559 km + 4,000 km = 29,559 kilometers; Fraction of Uranus' radius <br>" 
            "  (at 1 bar): 29,559 km / 25,559 km ~ 1.157.<br>" 
            "* Outer Extent of Thermosphere/Exosphere (approximate upper bound): Radius at 1 bar level: ~ 25,559 km; Two Uranus radii <br>" 
            "  from the center: 2 * 25,559 km = 51,118 kilometers. Therefore, the equivalent radius at the top of the thermosphere <br>" 
            "  (or more accurately, the extended thermosphere/exosphere region) is estimated to range from approximately 1.16 to 2.0 <br>" 
            "  times the radius of Uranus as defined at the 1 bar pressure level. This indicates that the thermosphere of Uranus is a <br>" 
            "  very extended and diffuse region of its upper atmosphere."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * URANUS_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Uranus: {layer_info['name']}"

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

# Source: Ness et al. (1986) Science -- Voyager 2; magnetic axis ~60 deg offset; Herbert (2009) magnetosphere model
uranus_magnetosphere_info = (

            "Magnetic Field (Magnetosphere): Uranus possesses a unique and peculiar magnetic field. Unlike most planets, its <br>" 
            "magnetic axis is tilted at a dramatic angle of nearly 60 degrees relative to its rotational axis. Furthermore, the <br>" 
            "magnetic field is offset from the planet's center by about one-third of Uranus' radius. This unusual orientation <br>" 
            "leads to a magnetosphere that is highly distorted and asymmetric. The magnetic field is generated by the convective <br>" 
            "motions of electrically conductive materials (likely the icy mantle) within the planet. The strength of Uranus' <br>" 
            "dipole magnetic field is significant, about 50 times that of Earth's, although smaller than Jupiter's. The <br>" 
            "magnetosphere deflects the solar wind, creating a complex boundary called the magnetopause, which extends a <br>" 
            "considerable distance from the planet."                      
)

def create_uranus_magnetosphere(center_position=(0, 0, 0), sun_position=(0, 0, 0)):
    """Creates Uranus's main magnetosphere structure.

    Phase C4: rotated to face the actual Sun direction via
    rotate_to_sunward(). magnetic_tilt_deg=60 applies an additional
    rotation about the X axis (bow-shock-to-tail) to model Uranus's
    60-degree dipole-vs-rotation-axis offset.

    Note: source had no info marker (pre-existing omission, same
    pattern as Mars C1 item 14). C4 adds one via create_info_marker(),
    positioned at the first point of the rendered geometry (matching
    the radiation-belts and ring-system pattern in this module).

    Module updated: May 2026 with Anthropic's Claude Opus 4.7
    """
    # Parameters for magnetosphere components (in Uranus radii)
    params = {
        # Compressed sunward side
        'sunward_distance': 18,  # Source: Slavin et al. 1987, Voyager 2 -- subsolar magnetopause ~18 R_U (Gemini Mode-7: was 21, too close to 23.7 shock)
        
        # Equatorial extension (wider than polar)
        'equatorial_radius': 27.5,   # ranges from 25-30 Ru
        'polar_radius': 17.5,         # ranges from 15-20 Rs
        
        # Magnetotail parameters
        'tail_length': 300,  # Length of visible magnetotail, ranges from 200-500 Ru
        'tail_base_radius': 15,  # Radius at the base of the tail, ranges from 10-20 Ru
        'tail_end_radius': 75,  # Radius at the end of the tail, ranges from 50-100 Ru
    }
    
    # Scale everything by Uranus's radius in AU
    for key in params:
        params[key] *= URANUS_RADIUS_AU
    
    # Create magnetosphere main shape (generated with -X as sunward)
    x, y, z = create_magnetosphere_shape(params)

    x = np.array(x)
    y = np.array(y)
    z = np.array(z)

    # Phase C4: rotate to face actual Sun direction, with magnetic tilt
    # (X-axis rotation about the bow-shock-to-tail axis; see Section 3.1
    # for physics rationale)
    x, y, z = rotate_to_sunward(
        x, y, z,
        center_position=center_position,
        sun_position=sun_position,
        # U2 (display convention, verified 2026-06-01, Opus 4.8): the dipole LEAN SIGN is
        # conventional, not physical. The lean azimuth is set by Uranus's rotation phase, and no
        # object in the orrery models axial rotation, so the azimuth is undefined and the sign (+)
        # is a fixed display choice. The MAGNITUDE (~60 deg, one sig fig; U1) is sourced; see Source block
        # below. Reopen if/when per-object axial rotation is modeled. (N13 dipole sweep-cone is the
        # planned honest visualization of the envelope this sign arbitrarily fixes.)
        magnetic_tilt_deg=60,
    )

    # Apply center offset to rotated geometry
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z

    trace_name = 'Uranus: Magnetosphere'

    # Source: Ness et al. (1986) Science 233:85 -- Voyager 2 magnetometer.
    # Source+: Dipole-vs-rotation tilt reported as 60 deg. Display uses 60 (one sig fig):
    # Source+: a single flyby's tilt determination does not justify sub-degree precision,
    # Source+: so 60, ~59, and the often-cited 58.6 are the same measurement and 58.6 is
    # Source+: spurious digits. Not a 'refined value' question -- a significant-figures one.
    # Source+: Dipole offset 0.3 R_U (~1/3 radius). Axial tilt 97.77 deg (NASA Uranus fact
    # Source+: sheet). Sidereal rotation ~17.24 h (17h 14m).
    description = (
        "Uranus's Magnetosphere: tilted ~60 degrees from the rotation axis -- <br>"
        "itself tilted 97.77 degrees from the orbital plane. This produces a <br>"
        "magnetosphere geometry with no analog in the rest of the solar system: <br>"
        "the dipole axis sweeps a wide cone as Uranus rotates, modulating the <br>"
        "magnetosphere's solar-wind interaction on a ~17-hour cycle (see the <br>"
        "Dipole Cone for that sweep).<br><br>"
        "This envelope is a schematic shape, not a measured surface. Sourced to <br>"
        "Voyager 2: the subsolar magnetopause standoff (~18 R_U, Slavin et al. <br>"
        "1987) and the ~60 deg dipole tilt (Ness et al. 1986). Approximate and <br>"
        "generalized: the oblate cross-section and magnetotail dimensions are <br>"
        "representative values within Voyager-era literature ranges, and the <br>"
        "dipole's drawn roll direction is a fixed display choice (the rotation <br>"
        "phase is not modeled).<br><br>"
        "Source: Ness et al. (1986) Science -- Voyager 2 magnetometer."
    )

    geom_trace = go.Scatter3d(
        x=x, y=y, z=z,
        mode='markers',
        marker=dict(
            size=2.0,
            color='rgb(200, 200, 255)',
            opacity=0.3
        ),
        name=trace_name,
        legendgroup=trace_name,
        hoverinfo='skip',
        showlegend=True,
    )

    # Phase C4: add info marker at first point of rendered geometry
    # (pre-existing omission in source). Matches the source's
    # radiation-belt and ring-system info marker pattern.
    info_trace = create_info_marker(
        x[0], y[0], z[0],
        'rgb(200, 200, 255)', f"{trace_name}<br><br>{description}", trace_name
    )

    # ------------------------------------------------------------------
    # Bow shock (conic-section model via shared builder).
    # Module updated: June 2026 with Anthropic's Claude Opus 4.8.
    # ------------------------------------------------------------------
    bs_standoff = 23.7 * URANUS_RADIUS_AU  # Source: Ness et al. 1986, Voyager 2 (single flyby, single-epoch)
    bs_x, bs_y, bs_z = create_bow_shock_shape(
        bs_standoff, width=bs_standoff * 1.6, eccentricity=1.05
    )
    bs_x, bs_y, bs_z = np.array(bs_x), np.array(bs_y), np.array(bs_z)
    bs_x, bs_y, bs_z = rotate_to_sunward(
        bs_x, bs_y, bs_z, center_position=center_position, sun_position=sun_position
    )
    bs_x = bs_x + center_x
    bs_y = bs_y + center_y
    bs_z = bs_z + center_z
    bs_km = bs_standoff * KM_PER_AU
    bs_text = (
        "Uranus: Bow Shock<br><br>"
        "Subsolar standoff ~23.7 R_U "
        f"({bs_km:,.0f} km / {bs_standoff:.4f} AU).<br>"
        "Source: Ness et al. 1986, Voyager 2 (single flyby, single-epoch).<br>"
        "Conic-section MODEL: standoff distance is sourced; the flank shape is "
        "schematic (eccentricity 1.05, illustrative). In animations the shock "
        "is fixed at the animation start.<br>"
        "The Bow Shock points towards the Sun along the X-axis. The XY plane is the ecliptic."
    )
    bs_geom = go.Scatter3d(
        x=bs_x, y=bs_y, z=bs_z,
        mode='markers',
        marker=dict(size=1.5, color='rgb(255, 200, 150)', opacity=0.2),
        name='Uranus: Bow Shock',
        legendgroup='Uranus: Bow Shock',
        hoverinfo='skip',
        showlegend=True,
    )
    bs_info = create_info_marker(
        bs_x[0], bs_y[0], bs_z[0],
        'rgb(255, 200, 150)', bs_text, 'Uranus: Bow Shock'
    )

    return [geom_trace, info_trace, bs_geom, bs_info]

# Source: Ness et al. (1986) Science -- Voyager 2 magnetometer; 3-10 R_U belt extent; ~60-deg magnetic tilt
uranus_radiation_belts_info = (
            "Zones of trapped high-energy particles in uranus's magnetosphere"                     
)

def create_uranus_radiation_belts(center_position=(0, 0, 0)):
    """Creates Uranus's radiation belts."""
    # Source: NASA Voyager 2 Uranus Science Summary; Ness et al. (1986) Science -- 3-10 R_U extent,
    # Source+: asymmetry from ~60-deg magnetic tilt, Voyager 2 (1986) sole in-situ measurement
    belt_colors = ['rgb(255, 255, 100)', 'rgb(100, 255, 150)']
    belt_names = ['Inner Radiation Belt', 'Outer Radiation Belt']
    belt_texts = [
        "Radiation Belts: Regions in its magnetosphere where charged particles (mainly electrons and protons) are trapped and <br>" 
        "accelerated by the magnetic field. Voyager 2 data revealed that Uranus' electron radiation belts are surprisingly intense, <br>" 
        "comparable to Earth's and much stronger than Saturn's. The source of these energetic particles is primarily the planet's <br>" 
        "upper atmosphere.<br>" 
        "* Voyager 2 was the first and so far only spacecraft to directly observe them during its flyby in 1986.<br>" 
        "* Composition: The primary charged particles in Uranus' radiation belts are electrons and protons. There is also a minor <br>" 
        "  component of molecular hydrogen ions.<br>" 
        "* Intensity: The intensity of Uranus' electron radiation belts was surprisingly found to be similar to those of Earth and <br>" 
        "  significantly more intense than those of Saturn. However, the proton radiation belts were observed to be much weaker than <br>" 
        "  expected, about 100 times lower than predicted.<br>" 
        "* Effects: The intense radiation in the electron belts can cause rapid darkening (within about 100,000 years) of any methane <br>" 
        "  trapped in the icy surfaces of Uranus' inner moons and ring particles. This is a likely contributor to the uniformly dark <br>" 
        "  and gray appearance of these objects. Uranus' moons can also create gaps in the radiation belts by sweeping up charged <br>" 
        "  particles as they orbit the planet.<br>" 
        "* Distances from Uranus' Center: The precise boundaries of Uranus' radiation belts are not as sharply defined as Earth's <br>" 
        "  Van Allen belts, and their structure is influenced by Uranus' unusual, highly tilted, and offset magnetic field. However, <br>" 
        "  based on Voyager 2 data and subsequent modeling, we can provide approximate ranges:<br>" 
        "  * Inner Radiation Belt (primarily protons): This belt is thought to be relatively weak and located closer to the planet, <br>" 
        "    likely within a few Uranus radii. Estimates suggest it may extend from around 1 to 3 R. However, its intensity is much <br>" 
        "    lower than expected.<br>" 
        "  * Outer Radiation Belt (primarily electrons): This belt is surprisingly intense, comparable to Earth's and much stronger <br>" 
        "    than Saturn's. It is believed to extend further out, roughly from 3 to 10 R. Some models suggest it might even extend <br>" 
        "    beyond this range, but the most intense regions are within 10 R.<br>" 
        "  * Asymmetry: Due to the complex magnetic field, the radiation belts are likely asymmetric and their extent can vary with <br>" 
        "    latitude and longitude.<br>" 
        "  * Dynamic: The structure and intensity of the belts can be influenced by solar wind activity.<br>" 
        "  * Data Limitations: Our understanding is primarily based on a single flyby from Voyager 2. Future missions are needed for <br>" 
        "    a more comprehensive mapping of Uranus' radiation belts.<br>",

        "Radiation Belts: Regions in its magnetosphere where charged particles (mainly electrons and protons) are trapped and <br>" 
        "accelerated by the magnetic field. Voyager 2 data revealed that Uranus' electron radiation belts are surprisingly intense, <br>" 
        "comparable to Earth's and much stronger than Saturn's. The source of these energetic particles is primarily the planet's <br>" 
        "upper atmosphere.<br>" 
        "* Voyager 2 was the first and so far only spacecraft to directly observe them during its flyby in 1986.<br>" 
        "* Composition: The primary charged particles in Uranus' radiation belts are electrons and protons. There is also a minor <br>" 
        "  component of molecular hydrogen ions.<br>" 
        "* Intensity: The intensity of Uranus' electron radiation belts was surprisingly found to be similar to those of Earth and <br>" 
        "  significantly more intense than those of Saturn. However, the proton radiation belts were observed to be much weaker than <br>" 
        "  expected, about 100 times lower than predicted.<br>" 
        "* Effects: The intense radiation in the electron belts can cause rapid darkening (within about 100,000 years) of any methane <br>" 
        "  trapped in the icy surfaces of Uranus' inner moons and ring particles. This is a likely contributor to the uniformly dark <br>" 
        "  and gray appearance of these objects. Uranus' moons can also create gaps in the radiation belts by sweeping up charged <br>" 
        "  particles as they orbit the planet.<br>" 
        "* Distances from Uranus' Center: The precise boundaries of Uranus' radiation belts are not as sharply defined as Earth's <br>" 
        "  Van Allen belts, and their structure is influenced by Uranus' unusual, highly tilted, and offset magnetic field. However, <br>" 
        "  based on Voyager 2 data and subsequent modeling, we can provide approximate ranges:<br>" 
        "  * Inner Radiation Belt (primarily protons): This belt is thought to be relatively weak and located closer to the planet, <br>" 
        "    likely within a few Uranus radii. Estimates suggest it may extend from around 1 to 3 R. However, its intensity is much <br>" 
        "    lower than expected.<br>" 
        "  * Outer Radiation Belt (primarily electrons): This belt is surprisingly intense, comparable to Earth's and much stronger <br>" 
        "    than Saturn's. It is believed to extend further out, roughly from 3 to 10 R. Some models suggest it might even extend <br>" 
        "    beyond this range, but the most intense regions are within 10 R.<br>" 
        "  * Asymmetry: Due to the complex magnetic field, the radiation belts are likely asymmetric and their extent can vary with <br>" 
        "    latitude and longitude.<br>" 
        "  * Dynamic: The structure and intensity of the belts can be influenced by solar wind activity.<br>" 
        "  * Data Limitations: Our understanding is primarily based on a single flyby from Voyager 2. Future missions are needed for <br>" 
        "    a more comprehensive mapping of Uranus' radiation belts.<br>" 
    ]
    
    # Belt distances in Uranus radii from the planet's center
    belt_distances = [2, 6]
    belt_thickness = 0.5 * URANUS_RADIUS_AU
    
    # Scale distances by Uranus's radius in AU
    belt_distances = [d * URANUS_RADIUS_AU for d in belt_distances]
    
    # Unpack center position
    center_x, center_y, center_z = center_position

    # U3 (June 2026): 105-deg axial-tilt fudge retired. Belt is built in Uranus's
    # equatorial XY plane below, then oriented into the ecliptic by orient_to_planet_pole()
    # from the IAU pole vector (constants_new.planet_poles['Uranus']) -- no
    # hand-fitted angle.
    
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
                
                # Create a belt around Uranus's rotational axis
                x = belt_radius * np.cos(angle)
                y = belt_radius * np.sin(angle)
                
                # Add some z variation based on angle to create the shape of a belt
                # rather than a perfect torus (thinner near poles)
                z_scale = 0.2 * belt_radius  # Controls how flat the belts are
                z = z_scale * np.sin(2 * angle)
                
                belt_x.append(x)
                belt_y.append(y)
                belt_z.append(z)
        
        # Phase C4: Apply axial tilt (rotate around x-axis).
        # Dead code stripped: pre-tilt offset, no-op recast, dead Y-axis rotation.
        # The post-tilt offset at the end is the correct application.
        belt_x = np.array(belt_x)
        belt_y = np.array(belt_y)
        belt_z = np.array(belt_z)
        belt_x_tilted, belt_y_tilted, belt_z_tilted = orient_to_planet_pole(belt_x, belt_y, belt_z, 'Uranus')

        # Apply center position offset
        belt_x_final = belt_x_tilted + center_x
        belt_y_final = belt_y_tilted + center_y
        belt_z_final = belt_z_tilted + center_z

        traces.append(
            go.Scatter3d(
                x=belt_x_final,
                y=belt_y_final,
                z=belt_z_final,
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
            belt_x_final[0], belt_y_final[0], belt_z_final[0],
            belt_colors[i], f"{belt_names[i]}<br><br>{belt_texts[i]}", belt_names[i]
        ))

    return traces
    
# Source: Elliot et al. (1977) Nature -- Uranus rings discovery; Voyager 2 (1986) confirmed 13 rings; de Pater et al. (2006)
uranus_ring_system_info = (

                "Uranus has a system of 13 known rings. These rings are generally very narrow, dark (reflecting very little light, <br>" 
                "similar to charcoal), and composed of dust and larger particles that are icy and darkened by rock. The rings are <br>" 
                "grouped into two main systems:<br>" 
                "* Inner Rings: Nine narrow, dark rings.<br>" 
                "* Outer Rings: Two more distant rings, one of which is bluish and the other reddish.<br>" 
                "While the main rings of Uranus are narrow bands, there are also broader, more diffuse rings made of dust. These <br>" 
                "dusty rings could be considered to have a more toroidal (donut-like) distribution of material compared to the thin, <br>" 
                "distinct main rings. For example, the outermost rings (Nu and Mu) are quite broad and dusty.<br>" 
                "* There are nine main, narrow rings. These rings are relatively dense and have well-defined edges. They are composed <br>" 
                "  mostly of larger, darker particles, often described as being the color of charcoal. Examples of the main rings include <br>" 
                "  the Epsilon, Delta, Gamma, Eta, Beta, Alpha, and the numbered rings 4, 5, and 6. The Epsilon ring is the outermost and <br>" 
                "  widest of the main rings.<br>" 
                "* There are two outer rings: the Nu ring and the Mu ring. These rings are much fainter and more diffuse than the main <br>" 
                "  rings. They are composed of fine dust particles. The Mu ring is quite broad and has a more torus-like distribution of <br>" 
                "  material. It also has a distinct blue color, similar to Saturn's E ring. The Nu ring is reddish in color, similar to <br>" 
                "  dusty rings seen elsewhere in the solar system.<br>" 
                "* Composition: The main rings are primarily larger, dark particles, while the outer rings are predominantly fine dust.<br>" 
                "* Structure: The main rings are narrow and well-defined, whereas the outer rings are broad and diffuse, with the Mu <br>" 
                "  ring exhibiting a clear torus-like structure.<br>" 
                "* Origin and Evolution: The origins and the processes that shape these different sets of rings might vary. The dusty <br>" 
                "  outer rings are likely fed by dust kicked off Uranus' inner moons by micrometeoroid impacts.<br>" 
                "* Visual Characteristics: The main rings are dark and difficult to see, requiring specific observation techniques. The <br>" 
                "  outer rings are even fainter, with the Mu ring having a unique blue color.<br>" 
                "In summary, while all are part of Uranus' ring system, the significant differences in their composition, structure, and <br>" 
                "likely origin make it accurate and informative to distinguish between the narrow, dark main rings and the broad, dusty, <br>" 
                "and torus-like outer rings."                                           
)

# Source: Elliot et al. (1977) Nature -- ring discovery; Voyager 2 (1986) confirmed 13 rings;
# Source+: de Pater et al. (2006) Science -- ring properties, widths, colors; Showalter & Lissauer (2006)
def create_uranus_ring_system(center_position=(0, 0, 0)):
    """
    Creates a visualization of Uranus's ring system.
    
    Parameters:
        center_position (tuple): (x, y, z) position of Uranus's center
        
    Returns:
        list: A list of plotly traces representing the ring components

    Uranus Ring System Transformation:

    For proper alignment with satellite orbits, Uranus's ring system requires a specific 
    compound rotation approach due to the planet's extreme axial tilt (97.77 deg).

    The transformation uses these key elements:
    1. A pole-vector transform (orient_to_planet_pole) from Uranus's equatorial plane
    to the ecliptic, derived from the IAU pole (constants_new.planet_poles['Uranus']) --
    replaces the
    former empirical 105 deg compound X+Y rotation (U3, June 2026)
    2. Converting point coordinates to NumPy arrays before rotation
    3. Applying center position offset to the final coordinates after both rotations

    This approach ensures that all components of the Uranian system (rings, satellites, 
    radiation belts) share the same reference frame, correctly representing the planet's
    unique orientation in space.

    NOTE: The former 105 deg fudge (a hand-fit to mean-element satellite orbits that the
    osculating path has since replaced) is retired; the equatorial-to-ecliptic conversion
    is now derived from Uranus's IAU pole vector.
    
    """
    traces = []
    
    # Define Uranus's ring parameters in kilometers from Uranus's center
    # Then convert to Uranus radii, and finally to AU
    ring_params = {

        'ring_6': {
            'inner_radius_km': 41800,  # Inner edge (in km from Uranus's center)
            'outer_radius_km': 41802,  # Outer edge (in km from Uranus's center)
            'thickness_km': 2,         # Approximate thickness
            'color': 'rgb(60, 60, 60)',  
            'opacity': 0.4,
            'name': 'Ring 6',
            'description': (
                "Ring 6: Very narrow. Dark gray. 2 km thick. Very narrow, faint.<br>" 
                "* Dark, likely icy particles darkened by radiation<br>" 
                "* Relatively high density for its width.<br>" 
                "* Possibly fragments from small, disrupted moons or impacts on existing moons.<br>" 
                "* Narrow, relatively uniform width."
            )
        },

        'ring_5': {
            'inner_radius_km': 42200,  # Inner edge (in km from Uranus's center)
            'outer_radius_km': 42207,  # Outer edge (in km from Uranus's center)
            'thickness_km': 7,         # Approximate thickness, 2 to 7 km
            'color': 'rgb(65, 65, 65)',  
            'opacity': 0.4,
            'name': 'Ring 5',
            'description': (
                "Ring 5: Narrow. Dark gray. 2 to 7 km thick.<br>" 
                "* Narrow, slightly wider than Ring 6.<br>" 
                "* Dark, likely icy particles darkened by radiation.<br>" 
                "* Relatively high density for its width.<br>" 
                "* Possibly fragments from small, disrupted moons or impacts on existing moons.<br>" 
                "* Narrow, relatively uniform width."
            )
        },

        # Source: Elliot et al. (1977) Nature; Voyager 2 (1986); de Pater et al. (2006) Science
        'ring_4': {
            'inner_radius_km': 42600,  # Inner edge (in km from Uranus's center)
            'outer_radius_km': 42603,  # Outer edge (in km from Uranus's center)
            'thickness_km': 3,         # Approximate thickness 
            'color': 'rgb(60, 60, 60)',  
            'opacity': 0.4,
            'name': 'Ring 4',
            'description': (
                "Ring 4: Narrow. Dark gray. 3 km thick.<br>" 
                "* Narrow, very faint.<br>" 
                "* Dark, likely icy particles darkened by radiation.<br>" 
                "* Relatively high density for its width.<br>" 
                "* Possibly fragments from small, disrupted moons or impacts on existing moons.<br>" 
                "* Narrow, relatively uniform width."
            )
        },

        'alpha_ring': {
            'inner_radius_km': 44700,  # Inner edge (in km from Uranus's center)
            'outer_radius_km': 44710,  # Outer edge (in km from Uranus's center)
            'thickness_km': 10,         # Approximate thickness, 4 to 10 km
            'color': 'rgb(70, 70, 70)',  
            'opacity': 0.3,
            'name': 'Alpha Ring',
            'description': (
                "Alpha Ring: Relatively narrow. Dark gray. 4 to 10 km thick.<br>" 
                "* Relatively narrow, but wider than 4, 5, 6.<br>" 
                "* Shows some brightness variations.<br>" 
                "* Dark, likely icy particles darkened by radiation.<br>" 
                "* Moderate to high density for its width.<br>" 
                "* Possibly fragments from small, disrupted moons or impacts on existing moons, perhaps confined by shepherd moons.<br>" 
                "* Narrow, slight variations in width."
            )
        },

        'beta_ring': {
            'inner_radius_km': 45700,  # Inner edge (in km from Uranus's center)
            'outer_radius_km': 45711,  # Outer edge (in km from Uranus's center)
            'thickness_km': 11,         # Approximate thickness, 5 to 11 km
            'color': 'rgb(75, 75, 75)',  
            'opacity': 0.4,
            'name': 'Beta Ring',
            'description': (
                "Beta Ring: Relatively narrow, but can be brighter than Alpha. Dark gray, sometimes appears slightly lighter. <br>" 
                "5 to 11 km thick.<br>" 
                "* Relatively narrow, can be brighter than Alpha.<br>" 
                "* Shows some structure.<br>" 
                "* Dark, likely icy particles darkened by radiation.<br>" 
                "* Moderate to high density for its width.<br>" 
                "* Possibly fragments from small, disrupted moons or impacts on existing moons, perhaps confined by shepherd moons.<br>" 
                "* Narrow, slight variations in width."
            )
        },        

        'eta_ring': {
            'inner_radius_km': 47200,  # Inner edge (in km from Uranus's center)
            'outer_radius_km': 47202,  # Outer edge (in km from Uranus's center)
            'thickness_km': 2,         
            'color': 'rgb(80, 70, 70)',  
            'opacity': 0.2,
            'name': 'Eta Ring',
            'description': (
                "Eta Ring: Narrow, has a dusty component. Dark gray with a possible faint reddish tint due to associated dust. 2 km thick.<br>" 
                "* Narrow, has a faint, dusty component extending inwards and outwards.<br>" 
                "* Associated with the moon Mab's orbit.<br>" 
                "* Dark, likely icy particles mixed with fine dust.<br>" 
                "* Low to moderate density.<br>" 
                "* Likely generated by micrometeoroid impacts on small inner moons, with dustier regions.<br>" 
                "* Narrow core with broader, diffuse edges."
            )
        }, 

        'gamma_ring': {
            'inner_radius_km': 47600,  # Inner edge (in km from Uranus's center)
            'outer_radius_km': 47604,  # Outer edge (in km from Uranus's center)
            'thickness_km': 4,         # 1 to 4 km
            'color': 'rgb(70, 75, 70)',  
            'opacity': 0.4,
            'name': 'Gamma Ring',
            'description': (
                "Gamma Ring: Narrow, can appear brighter than Eta. Dark gray, sometimes appears slightly greenish in false-color <br>" 
                "images used to study composition. 1 to 4 km thick.<br>" 
                "* Narrow, can appear brighter than Eta.<br>" 
                "* Shows some evidence of structure.<br>" 
                "* Dark, likely icy particles darkened by radiation.<br>" 
                "* Relatively high density for its width.<br>" 
                "* Possibly fragments from small, disrupted moons or impacts on existing moons, perhaps confined by shepherd moons.<br>" 
                "* Narrow, relatively uniform width."
            )
        },

         # Source: Elliot et al. (1977) Nature; de Pater et al. (2006) Science -- ring widths, opacity, colors
         'delta_ring': {
            'inner_radius_km': 48300,  # Inner edge (in km from Uranus's center)
            'outer_radius_km': 48307,  # Outer edge (in km from Uranus's center)
            'thickness_km': 7,         # 3 to 7 km
            'color': 'rgb(70, 70, 75)',  
            'opacity': 0.3,
            'name': 'Delta Ring',
            'description': (
                "Delta Ring: Narrow, shows some variations in width and brightness. Dark gray, may show a subtle bluish tint in some <br>" 
                "enhanced images, but overall very dark. 3 to 7 km thick.<br>" 
                "* Narrow, shows significant variations in width and brightness along its circumference.<br>" 
                "* Has a faint, inner dusty component.<br>" 
                "* Dark, likely icy particles darkened by radiation mixed with some dust.<br>" 
                "* Moderate density.<br>" 
                "* Possibly fragments from small, disrupted moons or impacts, with confinement and dust generation mechanisms.<br>" 
                "* Narrow, with localized wider and fainter regions."
            )
        },    

         'epsilon_ring': {
            'inner_radius_km': 51100,  # Inner edge (in km from Uranus's center)
            'outer_radius_km': 51190,  # Outer edge (in km from Uranus's center)
            'thickness_km': 60,         # 20-100 km
            'color': 'rgb(70, 70, 70)',  
            'opacity': 0.3,
            'name': 'Epsilon Ring',
            'description': (
                "Epsilon Ring: Widest and most substantial of the main rings, density variations along it. Neutral dark gray. While <br>" 
                "the outer dusty Mu ring is bluish, the main Epsilon ring itself is generally considered neutral in color. 20-100 km thick.<br>" 
                "* Widest and most substantial of the main rings.<br>" 
                "* Shows significant density variations and kinks.<br>" 
                "* Confined by shepherd moons Cordelia and Ophelia.<br>" 
                "* Dark, likely icy particles darkened by radiation.<br>" 
                "* Variable density, generally moderate.<br>" 
                "* Likely fragments from a disrupted moon, with its sharp edges maintained by shepherd moons.<br>" 
                "* Relatively wide, with varying width and density."
            )
        },           

         'nu_gossamer_ring': {
            'inner_radius_km': 62000,  # Inner edge (in km from Uranus's center)
            'outer_radius_km': 97700,  # Outer edge (in km from Uranus's center)
            'thickness_km': 9500,         # 7000 to 12000 km
            'color': 'rgb(150, 100, 100)',  
            'opacity': 0.1,
            'name': 'Nu Gossamer Ring',
            'description': (
                "Nu Gossamer Ring: Broad, faint, and dusty outer ring. It's associated with the moon Portia. Faint reddish/dusty. <br>" 
                "7,000 to 12,000 km thick. These rings are much fainter and more diffuse than the main rings, composed primarily of <br>" 
                "fine dust particles. Their thicknesses are much greater than the main rings due to their diffuse nature. <br>" 
                "* The Mu ring's inner boundary (~86,000 km) is well within the Nu ring's outer boundary (~97,700 km). There is a <br>" 
                "  region between approximately 86,000 km and 97,700 km from Uranus' center where material from both rings can be <br>" 
                "  found. However, it's important to remember that these are broad, dusty rings. The density of particles within <br>" 
                "  them is likely quite low, and the overlap doesn't necessarily mean a dense collision zone like you might imagine <br>" 
                "  with solid rings. Instead, it's a region where the diffuse dust distributions of both rings coexist.<br>" 
                "* Faint and Diffuse: The Mu and Nu rings are indeed very faint and were discovered much later than the main rings, <br>" 
                "  requiring sensitive instruments like the Hubble Space Telescope and Voyager 2. Their low brightness indicates a low <br>" 
                "  density of particles.<br>" 
                "* Dust-Dominated: Observations confirm that these outer rings are primarily composed of fine dust particles. This is <br>" 
                "  evidenced by their colors (bluish for Mu, reddish for Nu), which are likely due to the way these small particles <br>" 
                "  scatter sunlight.<br>" 
                "* Source Moons: Both rings are strongly associated with small inner moons. Mu ring is linked to the moon Mab, which <br>" 
                "  orbits within it and is believed to be the primary source of its dust through micrometeoroid impacts. Nu ring is <br>" 
                "  associated with the moon Portia, although the exact mechanism of its dust generation is still being studied.<br>" 
                "* Broad Radial Extent: As the radius information shows, both the Mu and Nu rings are significantly broader than the <br>" 
                "  narrow main rings of Uranus.<br>"                
                "* Broad, faint, and dusty outer ring extending significantly outwards.<br>" 
                "* Fine dust.<br>" 
                "* Very low density.<br>"  
                "* Broad, diffuse, torus-like."
            )
        },

         'Mu__goassamer_ring': {
            'inner_radius_km': 86000,  # Inner edge (in km from Uranus's center)
            'outer_radius_km': 102000,  # Outer edge (in km from Uranus's center)
            'thickness_km': 16000,         # 15000 to 17000 km
            'color': 'rgb(100, 150, 200)',  
            'opacity': 0.1,
            'name': 'Mu Gossamer Ring',
            'description': (
                "Mu Gossamer Ring: Very broad, faint, and dusty outermost ring. It has a distinct bluish color and is associated with <br>" 
                "the moon Mab. Muted blue. 15,000 to 17,000 km thick. These rings are much fainter and more diffuse than the main <br>" 
                "rings, composed primarily of fine dust particles.<br>"
                "* The Mu ring's inner boundary (~86,000 km) is well within the Nu ring's outer boundary (~97,700 km). There is a <br>" 
                "  region between approximately 86,000 km and 97,700 km from Uranus' center where material from both rings can be <br>" 
                "  found. However, it's important to remember that these are broad, dusty rings. The density of particles within <br>" 
                "  them is likely quite low, and the overlap doesn't necessarily mean a dense collision zone like you might imagine <br>" 
                "  with solid rings. Instead, it's a region where the diffuse dust distributions of both rings coexist.<br>" 
                "* Faint and Diffuse: The Mu and Nu rings are indeed very faint and were discovered much later than the main rings, <br>" 
                "  requiring sensitive instruments like the Hubble Space Telescope and Voyager 2. Their low brightness indicates a low <br>" 
                "  density of particles.<br>" 
                "* Dust-Dominated: Observations confirm that these outer rings are primarily composed of fine dust particles. This is <br>" 
                "  evidenced by their colors (bluish for Mu, reddish for Nu), which are likely due to the way these small particles <br>" 
                "  scatter sunlight.<br>" 
                "* Source Moons: Both rings are strongly associated with small inner moons. Mu ring is linked to the moon Mab, which <br>" 
                "  orbits within it and is believed to be the primary source of its dust through micrometeoroid impacts. Nu ring is <br>" 
                "  associated with the moon Portia, although the exact mechanism of its dust generation is still being studied.<br>" 
                "* Broad Radial Extent: As the radius information shows, both the Mu and Nu rings are significantly broader than the <br>" 
                "  narrow main rings of Uranus.<br>"                 
                "* Very broad, faint, and dusty outermost ring with a distinct bluish color.<br>" 
                "* Strongly associated with the moon Mab, which orbits within it.<br>" 
                "* Fine dust (icy?)<br>" 
                "* Very low density.<br>" 
                "* Primarily generated by micrometeoroid impacts ejecting material from the surface of the small moon Mab.<br>" 
                "* Very broad, diffuse, torus-like, somewhat clumpy."                
            )
        },

    }
    
    # Unpack center position
    center_x, center_y, center_z = center_position
    
    # U3 (June 2026): 105-deg fudge retired; rings oriented via orient_to_planet_pole().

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
        x, y, z = create_ring_points(inner_radius_au, outer_radius_au, n_points, thickness_au)
        
        # Convert to numpy arrays BEFORE applying rotations
        x = np.array(x)
        y = np.array(y)
        z = np.array(z)           
            
        # Orient into the ecliptic via the IAU pole vector (replaces the compound 105-deg X+Y).
        x_final, y_final, z_final = orient_to_planet_pole(x, y, z, 'Uranus')

        # Apply center position offset to the FINAL coordinates
        x_final = x_final + center_x  # Use x_final from Y rotation
        y_final = y_final + center_y  # Use y_final from Y rotation
        z_final = z_final + center_z  # Use z_final from Y rotation
        
        # Create a text list for hover information
        
        # Add ring trace
        traces.append(
            go.Scatter3d(
    #            x=x, y=y, z=z,
                x=x_final,
                y=y_final,
                z=z_final,
                mode='markers',
                marker=dict(
                    size=1.5,  # Small markers for rings
                    color=ring_info['color'],
                    opacity=ring_info['opacity']
                ),
                name=f"Uranus: {ring_info['name']}",
                legendgroup=f"Uranus: {ring_info['name']}",
                hoverinfo='skip',
                showlegend=True
            )
        )
        # Ring marker placement -- use first point of already-rotated,
        # already-offset ring trace. The previous code did X-axis rotation
        # of (outer_radius, 0, 0) (no-op) followed by Y-axis rotation,
        # giving a position independent of ring radius variation.
        # Fix mirrors Neptune 2C and Saturn (May 2026).
        traces.append(create_info_marker(
            x_final[0], y_final[0], z_final[0],
            ring_info['color'], f"Uranus: {ring_info['name']}<br><br>{ring_info['description']}",
            f"Uranus: {ring_info['name']}"
        ))
    
    return traces

# Source: NASA Uranus Fact Sheet (nssdc.gsfc.nasa.gov); Hill sphere radius ~47 AU from planetary mass ratio
uranus_hill_sphere_info = (

            "The Hill sphere (also known as the Roche sphere) represents the region around a celestial body where its own gravity <br>" 
            "is the dominant force attracting satellites. Uranus has a Hill radius around 7.02x10^7 km, which corresponds to about <br>" 
            "2 770 Uranus radii (mean radius ~25 360 km). This means that any moon or other object orbiting Uranus within this <br>" 
            "sphere is primarily gravitationally bound to the planet. The major moons and rings of Uranus lie well within its Hill <br>" 
            "sphere."                     
)

def create_uranus_hill_sphere_shell(center_position=(0, 0, 0)):
    """Creates Uranus's Hill sphere shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 2770, 
        'color': 'rgb(0, 255, 0)',  # Green for Hill sphere
        'opacity': 0.25,
        'name': 'Hill Sphere',
        'description': (
    "The Hill sphere (also known as the Roche sphere) represents the region around a celestial body where its own gravity <br>" 
    "is the dominant force attracting satellites. Uranus has a Hill radius around 7.02x10^7 km, which corresponds to about <br>" 
    "2 770 Uranus radii (mean radius ~25 360 km). This means that any moon or other object orbiting Uranus within this <br>" 
    "sphere is primarily gravitationally bound to the planet. The major moons and rings of Uranus lie well within its Hill Sphere<br><br>" 
                "The Hill sphere is the region around a where its own gravity is the dominant force in attracting satellites. For <br>" 
                "a planet orbiting a star, it's the region where the planet's gravity is stronger than the star's tidal forces.<br><br>" 
                "The Hill Sphere radius can be described in words as follows: it is equal to the planet's average distance from the <br>" 
                "Sun (its orbital semi-major axis) multiplied by the cube root of the ratio between the planet's mass and three times <br>" 
                "the Sun's mass. In other words, you take how far the planet orbits out from the Sun, then scale that distance by the <br>" 
                "cube root of (planet mass / [3 x solar mass]) to find the boundary within which the planet's gravity dominates over the Sun's."
        )
    }
        
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * URANUS_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Uranus: {layer_info['name']}"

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