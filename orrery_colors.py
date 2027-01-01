"""
orrery_colors.py - The orrery's colour for each body it draws, by the name
it shows.

A colour is a rendering setting: it says how a body is drawn, not what the
body is, so it lives in the drawing code and needs no source (Tony's ruling
of 2026-09-22, provenance-discipline's Three Kinds of Drawing Number:
"defined in the code not in constants new"). Until 2026-11-19 this table
sat in constants_new.py, the store of measured values, where the Constants
change check read each changed colour line as a value that moved (L-432).
The table is keyed by the name a body shows (its 'name' in
celestial_objects.py, or its 'color_key' where one is set); a name the
table does not hold is drawn in 'goldenrod'.

Key functions:
    color_map(name) - the colour for a body's name, or 'goldenrod'
    MEASURED_COLORS - {shell: its color, source and address}

Consumed by: constants_new.py re-exports it, so the six modules that
import it from there still work: palomas_orrery.py,
palomas_orrery_helpers.py, idealized_orbits.py, apsidal_markers.py,
orbital_param_viz.py and test_orbit_markers.py. celestial_objects.py's
build_objects_list() is handed it as color_map_func.
Picking a colour is Mode 5: Tony's eye on the bodies it is drawn beside.

A SECOND TABLE, MEASURED_COLORS, holds the other kind: a color worked out
from a measurement, which does claim to be the thing's own. Each entry has
its source beside it (Tony, 2026-12-23, L-588: "the orrery has the color
map ... The source can go there."). color_map() does not read it.

Domain: orrery

Module updated: November 19, 2026 with Anthropic's Claude Opus 5.5 (L-432: moved here
from constants_new.py whole; the eight Lagrange points keyed by the names
they show, the two L3 lines gone, as JPL has no L3, L-297.)
Module updated: November 20, 2026 with Anthropic's Claude Opus 5.5 (L-533,
the ESCAPADE reel: ESCAPADE-Blue turquoise, the website's too, by Tony's
ruling of 2026-11-20; ESCAPADE-Gold kept.)
Module updated: December 7, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Pluto's fold, ruling 3: the Pluto-Charon barycentre white, its own key; it
took Pluto's colour until now.)
Module updated: December 23, 2026 with Anthropic's Claude Opus 5.6 (L-588:
MEASURED_COLORS, a second small table: the photosphere's and the
chromosphere's colors, each with its source.)
Module updated: January 1, 2027 with Anthropic's Claude Opus 5.6 (L-603: Didymos,
Torifune, 1998 KY26, Gaspra and Ida, a first choice for Tony's look.)
"""


def color_map(planet):
    colors = {
        'Sun': 'rgb(102, 187, 106)',      # chlorophyll green
    #    'Sun': 'rgb(255, 249, 240)',  # Slightly warm white to represent 6000K at the Sun's surface. The inner corona is 2M K.
        'Mercury': 'rgb(128, 128, 128)',   # Description: Dark Gray reflecting Mercury's rocky and heavily cratered surface.
        'Venus': 'rgb(255, 255, 224)',
        'Earth': 'rgb(0, 102, 204)',
        'Moon': 'rgb(211, 211, 211)',
        'Mars': 'rgb(188, 39, 50)',
        'Phobos': 'rgb(139, 0, 0)',
        'Deimos': 'rgb(105, 105, 105)',
        'Ceres': 'rgb(105, 105, 105)',

        'Jupiter': 'rgb(255, 165, 0)',
        'Io': 'rgb(255, 140, 0)',
        'Europa': 'rgb(173, 216, 230)',
        'Ganymede': 'rgb(150, 75, 0)',
        'Callisto': 'rgb(169, 169, 169)',
        'Metis': 'rgb(180, 120, 100)',    # Reddish-brown
        'Adrastea': 'rgb(190, 150, 130)',  # Light reddish-brown
        'Amalthea': 'rgb(200, 60, 50)',    # Red
        'Thebe': 'rgb(170, 110, 90)',       # Dark reddish-brown

        'Saturn': 'rgb(210, 180, 140)',
        'Titan': 'rgb(255, 215, 0)',
        'Enceladus': 'rgb(192, 192, 192)',
        'Rhea': 'rgb(211, 211, 211)',
        'Dione': 'rgb(255, 182, 193)',
        'Tethys': 'rgb(173, 216, 230)',
        'Mimas': 'rgb(105, 105, 105)',
        'Pan': 'rgb(180, 180, 180)',            # (Light Gray)
        'Daphnis': 'rgb(190, 190, 190)',        # (Slightly lighter gray)
        'Prometheus': 'rgb(170, 170, 170)',     # (Medium Gray)
        'Pandora': 'rgb(185, 185, 185)',        # (Light-Medium Gray)
        'Hyperion': 'rgb(160, 100, 80)',        # (Dark reddish-brown)
        'Iapetus': 'rgb(220, 220, 220)',        # Trailing Hemisphere: (220, 220, 220) (Light Gray/Whitish); 
                                                # Leading Hemisphere (Cassini Regio): (50, 50, 50) (Very dark gray/almost black) 
        'Phoebe': 'cyan',

        'Uranus': 'rgb(173, 216, 230)',
        'Titania': 'rgb(221, 160, 221)',         
        'Oberon': 'rgb(128, 0, 128)',
        'Umbriel': 'rgb(148, 0, 211)',    
        'Ariel': 'rgb(144, 238, 144)',
        'Miranda': 'rgb(0, 128, 0)',
        'Portia': 'rgb(150, 150, 150)',
        'Mab': 'rgb(100, 100, 120)',

        'Neptune': 'rgb(0, 0, 255)',
        'Triton': 'rgb(0, 255, 255)',
        'Despina': 'rgb(175, 175, 175)',
        'Galatea': 'rgb(175, 175, 175)',
        'Larissa': 'rgb(160, 160, 160)',   # L-558, Neptune's fold, Dec 6 2026
        'Proteus': 'rgb(120, 120, 130)',   # L-558
        'Nereid': 'rgb(200, 200, 215)',    # L-558

        'Pluto': 'rgb(205, 92, 92)',
        'Pluto-Charon Barycenter': 'white',   # L-558, Pluto's fold, ruling 3: an open white square, as the website draws it
        'Charon': 'rgb(169, 169, 169)',
        'Styx': 'rgb(180, 180, 180)',
        'Nix': 'rgb(200, 200, 200)',  
        'Kerberos': 'rgb(170, 170, 170)',      
        'Hydra': 'rgb(190, 190, 190)', 

        'Planet 9': 'grey',  # grey
       
        'Voyager 1': 'white',
        'Voyager 2': 'magenta',
        'Cassini': 'green',
        'New Horizons': 'cyan',
        'Arrokoth': 'red',
        'Juno': 'cyan',
        'Galileo': 'white',
        'Apollo 11 S-IVB': 'cyan', 
        'Artemis II': 'magenta',       
        'Pioneer 10': 'red',
        'Pioneer 11': 'green',
        'Clipper': 'red',
        'Psyche': 'green',
        'ESCAPADE-Blue': 'turquoise',   # Tony, 2026-11-20: teal, brighter than blue
        'ESCAPADE-Gold': 'gold',   # Tony, 2026-11-20: kept
        'JUICE': 'blue', 
        'OSIRIS': 'cyan',
        'Parker': 'white',
        'JWST': 'magenta',
        'Rosetta': 'white',
        'BepiColombo': 'red',
        'SolO': 'red',
        'SOHO': 'green',
        'Akatsuki': 'cyan',
        'MarsRover': 'white',

        'Earth-Moon L1': 'cyan',
        'Earth-Moon L2': 'white',
        'Earth-Moon L4': 'magenta',
        'Earth-Moon L5': 'red',
        'Earth-Sun L1': 'cyan',
        'Earth-Sun L2': 'white',
        'Earth-Sun L4': 'magenta',
        'Earth-Sun L5': 'red',

        'Kamo oalewa': 'cyan',
        '2025 PN7': 'magenta',        
        '2024 PT5': 'red',
        '2025 PY1': 'white',
        '2023 JF': 'white',
        '2024 DW': 'magenta',        
        '2024 YR4': 'green',

        '16 Psyche': 'magenta',
        'Apophis': 'red',
        'Vesta': 'cyan',
        'Bennu': 'white',
        'Lutetia': 'green',
        'Steins': 'red',  
        'Didymos': 'cyan',      # L-603, 2027-01-01: a first choice, these five
        'Torifune': 'green',
        '1998 KY26': 'pink',
        'Gaspra': 'pink',
        'Ida': 'white',

        '1I/Oumuamua': 'magenta',
        '3I/ATLAS': 'red',
        'Ikeya-Seki': 'green',
        'West': 'red',
        'Halley': 'cyan',
        'Hyakutake': 'white',
        'Hale-Bopp': 'magenta',
        'McNaught': 'green',
        'NEOWISE': 'red',
        'C/2025_K1': 'cyan',
        'C/2025_K1-B': 'rgb(0, 200, 220)',          # Teal - darker cyan variant
        'C/2025_K1-C': 'magenta',           # magenta - the near-parabolic piece
        'C/2025_K1-D': 'rgb(100, 180, 255)',          # Sky blue - cooler variant        
        'Borisov': 'green',        
        'Tsuchinshan': 'cyan',
        'ATLAS': 'white',
        'Churyumov': 'magenta',
        '2I/Borisov': 'red',
        'SWAN': 'magenta',
        'PANSTARRS': 'green',
        '6AC4721': 'cyan',
        'MAPS': 'cyan',
        'Lemmon': 'green',  
        'Wierzchos': 'cyan',
        'Schaumasse': 'magenta',
        'Howell': 'white',
        'Tempel 2': 'red',             

        'SOHO': 'white',
        'JamesWebb': 'magenta',
        'Ryugu': 'magenta',
        'Eros': 'green',
        'Dinkinesh': 'white',
        'Donaldjohanson': 'red',
        'Eurybates': 'green',
        'Patroclus': 'white',
        'Menoetius': 'red',
        'Leucus': 'magenta',
        'Polymele': 'cyan',
        'Orus': 'pink',
        'Itokawa': 'red',
        'MarsRover': 'white',
        'DART': 'magenta',
        'Lucy': 'green',
        'Gaia': 'red',
        'Hayabusa2': 'cyan',  
        'Quaoar': 'rgb(244, 164, 96)',
        'Dysnomia': 'white',
        'Xiangliu': 'rgb(210, 105, 30)',
        'Vanth': 'rgb(169, 169, 169)',
        'Weywot': 'rgb(205, 133, 63)',
        "Hi'iaka": 'rgb(200, 180, 220)',    # Light purple (Haumea family)
        'Namaka': 'rgb(180, 160, 200)',     # Slightly darker purple
        'MK2': 'rgb(80, 80, 80)',           # Very dark (low albedo)        
        'Chariklo': 'rgb(100, 50, 50)',
        'Orcus': 'rgb(0, 100, 0)',
        'Varuna': 'rgb(218, 165, 32)',
        'Ixion': 'rgb(218, 165, 32)',
        'GV9': 'rgb(128, 0, 128)',
        'Mani': 'rgb(255, 0, 0)',  
        'Gonggong': 'red',    
        'Haumea': 'rgb(128, 0, 128)',
        'Makemake': 'rgb(255, 192, 203)',
        'Eris': 'rgb(240, 240, 240)',
        'Ammonite': 'rgb(255, 0, 0)', 
        'Sedna': 'rgb(135, 206, 235)',
        'Leleakuhonua': 'cyan',
        '2017 OF201': 'rgb(150, 90, 60)',                       
    }
    return colors.get(planet, 'goldenrod')


# Colors worked out from a measurement, by the shell drawn in it (L-588).
# Screen white is the standard daylight D65; CIE 1931 observer, sRGB, the
# brightest channel at 255.
#
# The photosphere: x 0.3234, y 0.3327, worked out from the measured solar
# spectrum above the atmosphere (ASTM G173). The University of Colorado page
# gives x 0.3233, y 0.3326 from the Solar Flux Atlas of 1984, the same screen
# color; Hollands and others (2026), section 2.4, give (255, 241, 236) for a
# model of the Sun, https://arxiv.org/pdf/2610.18966 . The whole disk's
# light; the dimmer edge is not shown.
#
# The chromosphere: ONE LINE'S COLOR, NOT A MEASURED MIX. x 0.7288, y 0.2712,
# hydrogen's H-alpha line at 656.28 nm, with white added until a screen can
# show it. The layer's other lines are left out. NASA Goddard calls the layer
# "red and pinkish" at an eclipse,
# https://science.gsfc.nasa.gov/attic/eclipse2017.gsfc.nasa.gov/chromosphere.html
# (both NASA pages read live, 2026-12-23).
MEASURED_COLORS = {
    'photosphere': {
        'color': 'rgb(255, 242, 239)',
        'source': ('University of Colorado, JILA, "What color is the Sun?": '
                   "the color of the Sun's light above the atmosphere, "
                   'as a screen shows it'),
        'url': 'https://jila.colorado.edu/%7Eajsh/colour/Tspectrum.html',
    },
    'chromosphere': {
        'color': 'rgb(255, 0, 82)',
        'source': ('NASA Marshall Space Flight Center, "The Chromosphere": '
                   'hydrogen gives off a reddish color (H-alpha emission). '
                   "The color drawn is that one line's, with white added "
                   'until a screen can show it; it is not a measured mix of '
                   "the layer's light"),
        'url': 'https://solarscience.msfc.nasa.gov/chromos.shtml',
    },
}
