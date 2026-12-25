"""
pluto_visualization_shells.py - Pluto interior and atmosphere shell traces.

Sphere shells for Pluto: core, mantle, crust, haze layer, atmosphere,
and Hill sphere. Based on New Horizons (2015) data. All sphere-only --
fully archivable once shell_configs.py migration is complete.

Consumed by: planet_visualization.py (routing dispatcher)

Role: rendering/shells
Domain: orrery

Module updated: May 2026 with Anthropic's Claude Opus 4.7
    D3.1 sweep (May 2026): hovertext/legendgroup consolidation.
April 18, 2026: provenance audit source citations added, Gemini fact-check applied.
All 16 claims confirmed (Stern et al. 2015, Bierson et al. 2020, Gladstone et al. 2016,
NASA Pluto Fact Sheet, NASA SSD). No factual corrections needed.
Provenance audit identified by Anthropic's Claude Opus 4.7.
May 27, 2026: Stage 3 info-marker standard sweep (Opus 4.7). 4 info
    markers brought to red-border standard; 2 red-on-red exceptions
    preserved (core rgb(255, 56, 0) and mantle rgb(150, 0, 0)).
May 27, 2026 (Thread 1 cleanup, Opus 4.7): atmosphere + hill_sphere per-shell
    sun_direction calls removed -- duplicates of the unified dispatch's
    post-loop indicator. Dead import removed.
Module updated: October 27, 2026 with Anthropic's Claude Opus 5.5 (L-492:
    the stale "set manual scale" and "MB per frame" sentences removed
    from the hover and info text; the opening view frames every shell).
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    the surfaces: pluto_crust_info is the approved words of
    documentation/WORDS_L558_surfaces_rewrite_20261214.md in three parts,
    every figure printed from its row; the hover and the checkbox
    tooltip both show it. The dead create_pluto_crust_shell()
    reads the same string, where it held an older copy.)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-600:
    a comma in the surface's radius.)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-610:
a source for every sentence of the crust's box, PLUTO_CRUST_SOURCES).
"""
import numpy as np
import math
import plotly.graph_objs as go
from planet_visualization_utilities import (PLUTO_RADIUS_AU, create_sphere_points)
# L-558 (2026-12-16): the surface words print their figures from the store.
from planet_visualization_utilities import surface_box, give_or_take
from constants_rows import row_text

# Pluto Shell Creation Functions

# Source: Stern et al. (2015, Science); Bierson et al. (2020, Nature Geoscience);
# Source+: rocky core ~1,700 km diameter (~70% of total), radioactive heating (U, Th, K).
# Removed: former "core temp ~1,000 K". Bierson et al. 2020 supports a hot-start
#          formation history but states no specific present-day core temperature;
#          verified absent from the abstract. Removed rather than re-cited.
# Cross-checked: Claude 2026-08-03 -- Bierson et al. 2020 (worksheet_claude_batch1_tier2.md)
# Cross-checked: GPT 2026-08-03 -- Bierson et al. 2020 (batch1_tier2_cross_check_gpt.md)
pluto_core_info = (
            "Pluto core: Scientists believe Pluto has a dense, rocky core, likely composed of silicates and iron. The core's diameter \n" 
            "is hypothesized to be about 1700 km, which is approximately 70% of Pluto's total diameter. Heat generated from the decay \n" 
            "of radioactive elements within the core may still be present today."
)

def create_pluto_core_shell(center_position=(0, 0, 0)):
    """Creates pluto's core shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 0.70,  
        'color': 'rgb(255, 56, 0)',  # This represents a color that is strongly biased towards red with very little green and no blue.
        'opacity': 1.0,
        'name': 'Core',
        # Source: Stern et al. (2015, Science); Bierson et al. (2020, Nature Geoscience);
        # Source+: core ~1,700 km / 70% diameter, radioactive isotopes (U-238, U-235, Th-232, K-40), ocean evidence.
        # Removed: former "~1,000 K" core temperature -- see module-level note above.
        # Cross-checked: Claude 2026-08-03 -- Bierson et al. 2020 (worksheet_claude_batch1_tier2.md)
        # Cross-checked: GPT 2026-08-03 -- Bierson et al. 2020 (batch1_tier2_cross_check_gpt.md)
        'description': (
            "Pluto core: Scientists believe Pluto has a dense, rocky core, likely composed of silicates and iron. The core's diameter <br>" 
            "is hypothesized to be about 1700 km, which is approximately 70% of Pluto's total diameter. Heat generated from the decay <br>" 
            "of radioactive elements within the core may still be present today.<br>" 
            "* Radioactive Isotopes: Based on theoretical models and our understanding of its composition and formation, scientists have made <br>" 
            "  estimations. Pluto's density suggests it differentiated early in its history, forming a rocky core and an icy mantle. <br>" 
            "  This differentiation process itself would have released heat. Like other rocky bodies in our solar system, Pluto's core <br>" 
            "  likely contains radioactive isotopes such as Uranium-238, Uranium-235, Thorium-232, and Potassium-40. The decay of these <br>" 
            "  elements over billions of years generates heat within the core. This is considered a primary source of its internal heat.<br>" 
            "* Initial Accretional Heat: The heat generated from the collisions of smaller bodies that accreted to form Pluto would have <br>" 
            "  also contributed to its initial core temperature. While much of this heat would have dissipated over time, some likely remains.<br>" 
            "* Subsurface Ocean Evidence: The potential presence of a subsurface liquid water ocean beneath Pluto's icy mantle suggests that <br>" 
            "  the core is warm enough to prevent this ocean from completely freezing. The heat flow from the core would be crucial for <br>" 
            "  maintaining this liquid layer.<br>" 
            "* Estimated Temperature: Bierson et al. (2020) support a hot-start formation history for Pluto, but no <br>" 
            "  published value fixes a present-day core temperature; models depend on the precise core composition <br>" 
            "  and on the efficiency of heat transfer through the icy mantle. In comparison, the surface temperature <br>" 
            "  of Pluto is extremely cold, approximately 37-39 K (Gladstone et al. 2016: 37 +/- 3 K; REX analysis: <br>" 
            "  38.9 +/- 2.1 K). The significant difference highlights the internal heating processes at work within <br>" 
            "  the dwarf planet. "
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * PLUTO_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Pluto: {layer_info['name']}"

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
    # NOTE: red-on-red exception preserved -- core color is
    # rgb(255, 56, 0) (strongly biased toward red), which would lose contrast against a red
    # border. Entire old inline pattern kept per v12 convention.
    info_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=6, color=layer_info['color'], opacity=0.9,  # exception
                    symbol='cross', line=dict(color='white', width=1)),
        name='',
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[trace_name],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    traces = [shell_trace, info_trace]
    
    return traces

# Source: NASA New Horizons Mission Press Kit; Stern et al. (2015, Science); Bierson et al. (2020, Nature Geoscience);
# Source+: water-ice mantle, subsurface ocean 100-180 km thick with ammonia antifreeze.
# Cross-checked: Claude 2026-08-03 -- Bierson et al. 2020 (worksheet_claude_batch1_tier2.md)
# Cross-checked: GPT 2026-08-03 -- Bierson et al. 2020 (batch1_tier2_cross_check_gpt.md)
pluto_mantle_info = (
            "Mantle: Surrounding the rocky core is a mantle made of water ice. There's a compelling theory that a subsurface ocean \n" 
            "of liquid water, possibly mixed with ammonia, exists at the boundary between the core and the ice mantle. This ocean \n" 
            "could be 100 to 180 km thick. The presence of this ocean is supported by geological features observed on Pluto's surface."
)

def create_pluto_mantle_shell(center_position=(0, 0, 0)):
    """Creates pluto's mantle shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 0.99,  
        'color': 'rgb(150, 0, 0)',  # These still represent red but with a lower intensity,  
        'opacity': 0.9,
        'name': 'mantle',
        # Source: NASA New Horizons Mission Press Kit; Stern et al. (2015); Bierson et al. (2020);
        # Source+: ocean 100-180 km thick; lithosphere at least 300 km thick in some models to support high mountains.
        # Cross-checked: Claude 2026-08-03 -- Bierson et al. 2020 (worksheet_claude_batch1_tier2.md)
        # Cross-checked: GPT 2026-08-03 -- Bierson et al. 2020 (batch1_tier2_cross_check_gpt.md)
        'description': (
            "mantle: Surrounding the rocky core is a mantle made of water ice. There's a compelling theory that a subsurface ocean <br>" 
            "of liquid water, possibly mixed with ammonia, exists at the boundary between the core and the ice mantle. This ocean <br>" 
            "could be 100 to 180 km thick. The presence of this ocean is supported by geological features observed on Pluto's surface.<br>" 
            "* This layer is primarily water ice. Within this icy mantle, there is strong evidence for a subsurface ocean of liquid <br>" 
            "  water, potentially mixed with ammonia, located above the rocky core.<br>" 
            "* Inner Icy Layer (if ocean exists): A layer of solid water ice may exist directly above the rocky core, potentially <br>" 
            "  forming the bottom of the ocean.<br>" 
            "* Subsurface Ocean: A layer of liquid water (possibly with dissolved substances). The thickness of this ocean is estimated <br>" 
            "  to be potentially 100 to 180 kilometers.<br>" 
            "* Outer Icy Layer (Lithosphere): A rigid outer shell of water ice above the potential ocean (or the main icy mantle if no <br>" 
            "  ocean is present). This layer is thought to be significant in thickness, potentially ranging from 45 to several hundred <br>" 
            "  kilometers."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * PLUTO_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=25)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Pluto: {layer_info['name']}"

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
    # NOTE: red-on-red exception preserved -- mantle color is
    # rgb(150, 0, 0) (red, lower intensity), which would lose contrast against a red
    # border. Entire old inline pattern kept per v12 convention.
    info_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=6, color=layer_info['color'], opacity=0.9,  # exception
                    symbol='cross', line=dict(color='white', width=1)),
        name='',
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[trace_name],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    traces = [shell_trace, info_trace]
    
    return traces

# L-558 (2026-12-16): Pluto's surface words, as Tony approved them
# (documentation/WORDS_L558_surfaces_rewrite_20261214.md, rows PL-1a to PL-5e, in
# that file's order), every figure printed from its row in constants_new.py.
# One store: the checkbox tooltip shows this text, and SHELL_CONFIGS'
# hover is made from it. The words it replaces, and their citations and
# cross-checks, went with them (the old composition, colors and Cthulhu lines).
# The box's sources, as data a panel can read (surface_box, source_problems):
# a source for every sentence (L-610, Dec 24, 2026).
PLUTO_CRUST_SOURCES = [
    {'text': 'NASA, "Pluto: Facts"',
     'url': 'https://science.nasa.gov/dwarf-planets/pluto/facts/',
     'see': (1, 2)},
    {'text': 'NASA, "NASA\'s New Horizons Discovers Frozen Plains in the '
             'Heart of Pluto\'s \'Heart\'", 2015',
     'url': 'https://www.nasa.gov/news-release/nasas-new-horizons-discovers-'
            'frozen-plains-in-the-heart-of-plutos-heart/',
     'see': (3,)},
    {'text': 'White, O. L. and others (2017), "Geological mapping of Sputnik '
             'Planitia on Pluto", Icarus 287',
     'url': 'https://www.boulder.swri.edu/~layoung/eprint/'
            'White+2017_Icarus_287_261.pdf',
     'see': (4,)},
    {'text': "Nature's summary of Bertrand, T. and Forget, F. (2016), "
             '"Observed glacier and volatile distribution on Pluto from '
             'atmosphere-topography processes", Nature 540',
     'url': 'https://www.nature.com/articles/nature19337',
     'see': (5,)},
    {'text': 'International Astronomical Union, "Pluto Features Given First '
             'Official Names", 2017',
     'url': 'https://www.iau.org/Iau/News/PR2017/pluto-features-first-'
            'official-names.aspx',
     'see': (6,)},
    {'text': 'Keane, J. T. and others (2016), "Reorientation and faulting of '
             'Pluto due to volatile loading within Sputnik Planitia", Nature '
             '540',
     'url': 'https://doi.org/10.1038/nature20120',
     'see': (7, 8), 'infer': (6, 7)},
    {'row': 'PLUTO_RADIUS_KM', 'measure': (1, 2, 3)},
    {'row': 'PLUTO_SP_MOUNTAIN_BLOCK_WIDTH_KM', 'measure': (4,)},
    {'row': 'PLUTO_SP_CELL_WIDTH_LOW_KM', 'measure': (5,), 'infer': (2, 3, 4)},
    {'row': 'PLUTO_SP_SURFACE_AGE_MAX_MYR', 'infer': (1,)},
    {'text': 'NASA Photojournal, "Pluto\'s Mysterious, Floating Hills"',
     'url': 'https://science.nasa.gov/photojournal/plutos-mysterious-'
            'floating-hills/',
     'infer': (5,)},
    {'row': 'PLUTO_SP_NO_OCEAN_NITROGEN_LAYER_KM', 'infer': (8, 9, 10, 11)},
]
pluto_crust_info = surface_box(
    see=[
        "Frosts of methane and nitrogen coat Pluto's surface.",
        "Its mountains are big blocks of water ice.",
        "In its heart-shaped region lies a vast plain with no craters.",
        "This plain is named Sputnik Planitia.",
        "Its name was formerly Sputnik Planum.",
        "The International Astronomical Union adopted the name Sputnik "
        "Planitia in 2017.",
        "The interior of Sputnik Planitia is a smooth plain with no craters.",
        "It lies three to four kilometers below the rugged uplands around it.",
    ],
    measure=[
        f"This ball is drawn at Pluto's mean radius: "
        f"{row_text('PLUTO_RADIUS_KM', grouping=True)} km, give or take "
        f"{give_or_take('PLUTO_RADIUS_KM')} km.",
        "The radius was measured on images the New Horizons spacecraft took "
        "on its approach.",
        "The measurement uses where the edge of Pluto's disk falls in each "
        "image.",
        f"Along the plain's west edge runs a broken chain of mountains: "
        f"angular blocks up to {row_text('PLUTO_SP_MOUNTAIN_BLOCK_WIDTH_KM')}"
        f" km across and {row_text('PLUTO_SP_MOUNTAIN_BLOCK_HEIGHT_KM')} km "
        f"high.",
        "The plain is a vast, deep basin filled with ices, mostly nitrogen "
        "ice.",
    ],
    infer=[
        f"A rough estimate puts the age of the plain's surface at less than "
        f"{row_text('PLUTO_SP_SURFACE_AGE_MAX_MYR')} million years.",
        f"The layer, dominated by nitrogen ice, is organized into cells, "
        f"typically about {row_text('PLUTO_SP_CELL_WIDTH_LOW_KM')} to "
        f"{row_text('PLUTO_SP_CELL_WIDTH_HIGH_KM')} kilometers across.",
        "The cells resemble the top of churning solid ice.",
        "A study shows by calculation that churning in a layer of solid "
        "nitrogen several kilometers thick can explain how wide the cells "
        "are.",
        "Scientists believe hills of water ice float in the nitrogen ice and "
        "move over time like icebergs.",
        "A 2016 study reports that ice gathered in the basin and turned the "
        "whole of Pluto.",
        "The study says this turning explains where Sputnik Planitia is.",
        "Another 2016 study argues that this turning implies an ocean under "
        "Pluto's surface.",
        "It argues that if an impact made the basin and Pluto has such an "
        "ocean, stronger gravity at the plain follows naturally.",
        f"Without an ocean, it finds, that stronger gravity needs a layer of "
        f"nitrogen more than {row_text('PLUTO_SP_NO_OCEAN_NITROGEN_LAYER_KM')}"
        f" km thick.",
        "It calls a layer that thick implausible.",
    ],
    sources=PLUTO_CRUST_SOURCES,
)

def create_pluto_crust_shell(center_position=(0, 0, 0)):
    """Creates pluto's cloud layer shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.0,  # the top of the troposphere is actually 1.002
        'color': 'rgb(83, 68, 55)',  # optical brownish
        'opacity': 1.0,
        'name': 'Crust',
        'description': pluto_crust_info,
    }
    
    # Calculate radius in AU
    radius = layer_info['radius_fraction'] * PLUTO_RADIUS_AU
    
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
        name=f"Pluto: {layer_info['name']}",
        legendgroup=f"Pluto: {layer_info['name']}",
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
    trace_name = f"Pluto: {layer_info['name']}"

    hover_trace = go.Scatter3d(
        x=[center_x], y=[center_y], z=[center_z + r_info],
        mode='markers',
        marker=dict(size=8, color=layer_info['color'], opacity=1.0,
                    symbol='cross', line=dict(color='red', width=2)),
        name=trace_name,
        legendgroup=trace_name,
        text=[f"{trace_name}<br><br>{layer_info['description']}"],
        customdata=[f"Pluto: {layer_info['name']}"],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    )

    return [surface_trace, hover_trace]

# Source: Stern et al. (2015, Science); Gladstone et al. (2016, Science);
# Source+: 20+ haze layers up to 200 km observed by New Horizons; temperature inversion.
# Cross-checked: Claude 2026-08-03 -- Gladstone et al. 2016 (worksheet_claude_batch1_tier2.md)
# Cross-checked: GPT 2026-08-03 -- Gladstone et al. 2016 (batch1_tier2_cross_check_gpt.md)
pluto_haze_layer_info = (
            "Atmosphere: Pluto has a very thin atmosphere, about 1/100,000th the surface pressure of Earth's. It's primarily composed \n" 
            "of nitrogen (N2), with smaller amounts of methane (CH4) and carbon monoxide (CO). This atmosphere is dynamic and changes \n" 
            "with Pluto's orbit around the Sun. As Pluto moves farther away, the atmosphere freezes and falls to the surface as ice. \n" 
            "When it's closer to the Sun, the surface ice sublimates, forming a gaseous atmosphere. The atmosphere contains layers of \n" 
            "haze, extending up to 200 km above the surface, likely formed from the interaction of the atmospheric gases with high-energy \n" 
            "radiation. Counterintuitively, Pluto's upper atmosphere is significantly warmer than its surface due to a temperature \n" 
            "inversion, possibly caused by the presence of methane."
)

def create_pluto_haze_layer_shell(center_position=(0, 0, 0)):
    """Creates pluto's haze layer shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 1.17,  
        'color': 'rgb(135, 206, 235)',  # optical pale blue
        'opacity': 0.5,
        'name': 'Haze Layer',
        # Source: Stern et al. (2015, Science); Gladstone et al. (2016, Science);
        # Source+: 20 distinct haze layers up to 200 km, tholin formation, blue backlit color.
        # Cross-checked: Claude 2026-08-03 -- Gladstone et al. 2016 (worksheet_claude_batch1_tier2.md)
        # Cross-checked: GPT 2026-08-03 -- Gladstone et al. 2016 (batch1_tier2_cross_check_gpt.md)
        'description': (
            "Haze Layer: Pluto has a very thin atmosphere, about 1/100,000th the surface pressure of Earth's. It's primarily composed <br>" 
            "of nitrogen (N2), with smaller amounts of methane (CH4) and carbon monoxide (CO). This atmosphere is dynamic and changes <br>" 
            "with Pluto's orbit around the Sun. As Pluto moves farther away, the atmosphere freezes and falls to the surface as ice. <br>" 
            "When it's closer to the Sun, the surface ice sublimates, forming a gaseous atmosphere. The atmosphere contains layers of <br>" 
            "haze, extending up to 200 km above the surface, likely formed from the interaction of the atmospheric gases with high-energy <br>" 
            "radiation. Counterintuitively, Pluto's upper atmosphere is significantly warmer than its surface due to a temperature <br>" 
            "inversion, possibly caused by the presence of methane.<br>" 
            "* Composition and Formation: Pluto's atmosphere is primarily nitrogen (N2) with smaller amounts of methane (CH4) and <br>" 
            "  carbon monoxide (CO). The haze is thought to form when ultraviolet sunlight and high-energy radiation (like cosmic <br>" 
            "  rays) break apart methane molecules in the upper atmosphere. This breakdown leads to the formation of more complex <br>" 
            "  hydrocarbon gases, such as acetylene (C2H2) and ethylene (C2H4), as well as heavier compounds called tholins. As these <br>" 
            "  hydrocarbons drift to the lower, colder parts of the atmosphere, they condense into tiny ice particles, forming the haze. <br>" 
            "  Continued exposure to ultraviolet sunlight then chemically converts these haze particles into the dark, reddish-brown tholins <br>" 
            "  that contribute to the color of Pluto's surface.<br>" 
            "* Structure and Extent: The New Horizons mission revealed a surprisingly complex, multi-layered haze extending up to 200 km or <br>" 
            "  more above Pluto's surface. Scientists have observed as many as 20 distinct layers of haze. These layers can extend <br>" 
            "  horizontally for hundreds of kilometers and are not always perfectly parallel to the surface. There can be variations in haze <br>" 
            "  density and layer structure with altitude and even geographic location on Pluto.<br>" 
            "* Color: The haze has a blue tint when viewed in backlit images (like those taken as New Horizons sped away). This blue color <br>" 
            "  arises because the small haze particles efficiently scatter blue light from the sun.<br>" 
            "* Particle Settling: The haze particles eventually settle out of the atmosphere and onto Pluto's surface, contributing to the <br>" 
            "  surface composition and color over time.<br>" 
            "* Condensation and Coagulation: As particles descend, they can grow through condensation of atmospheric gases onto them and by <br>" 
            "  sticking together (coagulation).<br>" 
            "* Temperature Regulation: By absorbing infrared light, the haze can influence the atmospheric temperature profile, potentially <br>" 
            "  keeping the upper atmosphere cooler than it otherwise would be.<br>" 
            "* Haze Layers: Within the lower atmosphere, haze layers extend up to about 200 km altitude. This is approximately: ~0.17 So, <br>" 
            "  the distinct haze layers reach about 0.17 Pluto radii above the surface." 
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * PLUTO_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Pluto: {layer_info['name']}"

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

# Source: Young et al. 2018, Icarus 300:174 -- Pluto exobase at ~1,710 km altitude
# Source+: (~2,900 km from center, ~2.43 Pluto radii). Supersedes Gladstone et al. 2016
# Source+: for exobase altitude.
# Source+: Stern et al. (2015, Science) -- surface pressure ~10 microbars (1/100,000th Earth's);
# Source+: 20+ haze layers.
# Corrected: the former "~1.43 Pluto radii" treated the 1,700 km ALTITUDE as if it
#            were a center distance. From center the exobase is ~2.43 R_Pluto.
# Cross-checked: Claude 2026-08-03 -- Young et al. 2018 (worksheet_claude_batch1_followup.md)
# Cross-checked: GPT 2026-08-03 -- Young et al. 2018 (batch1_tier2_followup_gpt.md)
pluto_atmosphere_info = (
            "Atmosphere: Pluto has a very thin atmosphere, about 1/100,000th the surface pressure of Earth's. It's primarily composed \n" 
            "of nitrogen (N2), with smaller amounts of methane (CH4) and carbon monoxide (CO). This atmosphere is dynamic and changes \n" 
            "with Pluto's orbit around the Sun. As Pluto moves farther away, the atmosphere freezes and falls to the surface as ice. \n" 
            "When it's closer to the Sun, the surface ice sublimates, forming a gaseous atmosphere. The atmosphere contains layers of \n" 
            "haze, extending up to 200 km above the surface, likely formed from the interaction of the atmospheric gases with high-energy \n" 
            "radiation. Counterintuitively, Pluto's upper atmosphere is significantly warmer than its surface due to a temperature \n" 
            "inversion, possibly caused by the presence of methane."
)

def create_pluto_atmosphere_shell(center_position=(0, 0, 0)):
    """Creates pluto's atmosphere shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 2.43,  # exobase FROM CENTER (1,710 km altitude + 1,188.3 km radius)
        'color': 'rgb(240, 245, 250)',  # optical pale blue
        'opacity': 0.3,
        'name': 'Atmosphere',
        # Source: Young et al. 2018, Icarus 300:174 -- exobase ~1,710 km altitude
        # Source+: (~2,900 km from center, ~2.43 R_Pluto). Supersedes Gladstone 2016.
        # Source+: Stern et al. (2015, Science) -- temperature inversion.
        # Corrected: former "~1.43 Pluto radii" treated the 1,700 km ALTITUDE as a
        #            center distance. From center the exobase is ~2.43 R_Pluto.
        # Cross-checked: Claude 2026-08-03 -- Young et al. 2018 (worksheet_claude_batch1_followup.md)
        # Cross-checked: GPT 2026-08-03 -- Young et al. 2018 (batch1_tier2_followup_gpt.md)
        'description': (
            "Atmosphere: Pluto has a very thin atmosphere, about 1/100,000th the surface pressure of Earth's. It's primarily composed <br>" 
            "of nitrogen (N2), with smaller amounts of methane (CH4) and carbon monoxide (CO). This atmosphere is dynamic and changes <br>" 
            "with Pluto's orbit around the Sun. As Pluto moves farther away, the atmosphere freezes and falls to the surface as ice. <br>" 
            "When it's closer to the Sun, the surface ice sublimates, forming a gaseous atmosphere. The atmosphere contains layers of <br>" 
            "haze, extending up to 200 km above the surface, likely formed from the interaction of the atmospheric gases with high-energy <br>" 
            "radiation. Counterintuitively, Pluto's upper atmosphere is significantly warmer than its surface due to a temperature <br>" 
            "inversion, possibly caused by the presence of methane.<br>" 
            "The extent of Pluto's atmosphere is surprisingly large relative to the dwarf planet itself. While it's very thin in terms <br>" 
            "of density compared to Earth's, it stretches far out into space. Here's a breakdown in terms of Pluto's radius <br>" 
            "(approximately 1188 km):<br>" 
            "* Significant Atmosphere: The atmosphere, composed primarily of nitrogen with traces of methane and carbon monoxide, has <br>" 
            "  been detected extending up to 1700 km above the surface (the exobase).<br>" 
            "* In Pluto radii: 1700 km of altitude is ~1.43 Pluto radii, i.e. ~2.43 Pluto radii measured from the center.<br>" 
            "* Outer Limits: Some research suggests that the outer, most tenuous parts of Pluto's atmosphere might extend even further, <br>" 
            "  perhaps to several times Pluto's radius, gradually merging with the vacuum of space. One New Horizons science brief even <br>" 
            "  mentioned an outer limit potentially as far as seven times Pluto's radius, although this is very ill-defined.<br>" 
            "* Haze Layers: Within the lower atmosphere, haze layers extend up to about 200 km altitude. This is approximately: ~0.17 So, <br>" 
            "  the distinct haze layers reach about 0.17 Pluto radii above the surface.<br>" 
            "In summary, while the bulk of Pluto's atmosphere is very thin, its outer reaches are quite extended. For a general extent, <br>" 
            "considering the exobase, the atmosphere reaches about 1.43 Pluto radii above the surface, or 2.43 Pluto radii from the center. <br>" 
            "If you consider the more diffuse outer limits, it could be even larger."
        )
    }
    
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * PLUTO_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Pluto: {layer_info['name']}"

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

# Source: Derived from JPL SSD GM values for the Pluto-Charon system
# Source+: (GM_Pluto 869.3 + GM_Charon 106.1 km^3/s^2) at perihelion 29.66 AU,
# Source+: via the standard Hill approximation, Claude Opus 5 2026-08-03.
# Source+: Result ~5.99 Mkm (0.04 AU) = 5041 Pluto radii.
# Source+: Barycenter binary: system mass is the correct input, not Pluto alone.
# Corrected: the former radius_fraction 4685 drew a ~5.57 Mkm shell while the text
#            claimed 5.99 Mkm -- geometry and text now agree.
# Cross-checked: GPT 2026-08-03 -- Pluto/Charon GM values (batch1_blind_source_lookup_gpt.md)
# Cross-checked: Claude 2026-08-03 -- derived Hill radius (worksheet_claude_batch1_tier2.md)
pluto_hill_sphere_info = (

            "Hill Sphere: Pluto's Hill sphere, or Roche sphere, is the region around it where its gravitational influence dominates \n" 
            "over the Sun's. The radius of Pluto's Hill sphere is quite large, approximately 5.99 million kilometers (0.04 AU). This is \n" 
            "significantly larger than Earth's Hill sphere in terms of volume. Any moon orbiting Pluto within this sphere is \n" 
            "gravitationally bound to it. Pluto has five known moons: Charon, Styx, Nix, Kerberos, and Hydra, all of which reside within \n" 
            "its Hill sphere."                     
)

def create_pluto_hill_sphere_shell(center_position=(0, 0, 0)):
    """Creates pluto's Hill sphere shell."""
    # Define layer properties
    layer_info = {
        'radius_fraction': 5041,  # ~5.99 Mkm at perihelion (Pluto-Charon system mass)
        'color': 'rgb(0, 255, 0)',  # Green for Hill sphere
        'opacity': 0.25,
        'name': 'Hill Sphere',
        # Source: Derived from JPL SSD Pluto-Charon system GM (869.3 + 106.1 km^3/s^2)
        # Source+: at perihelion 29.66 AU: ~5.99 Mkm (0.04 AU) = 5041 Pluto radii.
        # Source+: All 5 moons (Charon, Styx, Nix, Kerberos, Hydra) lie within.
        # Cross-checked: GPT 2026-08-03 -- Pluto/Charon GM (batch1_blind_source_lookup_gpt.md)
        # Cross-checked: Claude 2026-08-03 -- derived Hill radius (worksheet_claude_batch1_tier2.md)
        'description': (
            "Hill Sphere: Pluto's Hill sphere, or Roche sphere, is the region around it where its gravitational influence dominates <br>" 
            "over the Sun's. The radius of Pluto's Hill sphere is quite large, approximately 5.99 million kilometers (0.04 AU). This is <br>" 
            "significantly larger than Earth's Hill sphere in terms of volume. Any moon orbiting Pluto within this sphere is <br>" 
            "gravitationally bound to it. Pluto has five known moons: Charon, Styx, Nix, Kerberos, and Hydra, all of which reside within <br>" 
            "its Hill sphere."          
            )
    }
        
    # Calculate radius in AU
    layer_radius = layer_info['radius_fraction'] * PLUTO_RADIUS_AU
    
    # Create sphere points
    x, y, z = create_sphere_points(layer_radius, n_points=20)
    
    # Apply center position offset
    center_x, center_y, center_z = center_position
    x = x + center_x
    y = y + center_y
    z = z + center_z
    
    r_info = layer_radius * 1.05
    trace_name = f"Pluto: {layer_info['name']}"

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