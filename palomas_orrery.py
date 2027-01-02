"""
palomas_orrery.py - Main GUI and plotting engine for Paloma's Orrery.

The central application: Tkinter GUI with object selection, date controls,
and two primary rendering pipelines -- plot_objects() for static 3D scenes
and animate_objects() for animated sequences. Integrates JPL Horizons
ephemeris data, osculating orbital elements, spacecraft encounters, comet
tails, shell visualizations, and the celestial sphere into interactive
Plotly figures.

At ~8,600 lines this is the project monolith. Key internal functions:
    plot_objects() - Static 3D solar system rendering (~line 3900)
    animate_objects() - Animated rendering with frames (~line 5744)
    fetch_position() - JPL Horizons position query (~line 1531)
    calculate_axis_range_from_orbits() - Scale-aware axis fitting (~line 602)

Role: gui
Domain: orrery

Module updated: June 10, 2026 with Anthropic's Claude Fable 5 (RIP), Sonnet 4.6 and Tony
Updated June 15, 2026 with Opus 4.8.
Updated June 15, 2026 with Opus 4.8: item 19.3 Phase A -- user-settable grid
spacing (dtick) GUI field threaded to the static plot (S1), free-camera
animation (S2), and the exoplanet static plot (S3, now routed through
build_scene for a readable auto/manual grid).
Module updated: September 23, 2026 with Anthropic's Claude Opus 5.5 (L-322
Stage D, patch D3: both pipelines tell earth_pole_of_date.py the plot's
date before building the center-body shells, so Earth's axis is drawn
for that date; the animation uses its first frame's date).
Module updated: September 23, 2026 with Anthropic's Claude Opus 5.5 (L-322
Stage D, patch D4: the Auto scale for a center body now fits every
feature the shell dispatch draws, not only the sphere shells, so a
rotation axis or dipole cone that reaches past the outermost shell is no
longer cut off with its hover marker, and the Sun direction arrow is
fitted inside the cube. Tony's ruling, 2026-09-23.)
Module updated: October 4, 2026 with Anthropic's Claude Opus 5.5 (L-371:
the manual-scale tooltip prints the Sun's distances from their rows at
their counts -- the termination shock at 94.01 AU, the heliopause at
121 AU where it typed 126, and the gravitational reach as the Sun's
Hill radius, 134,000 AU, where it printed every digit.)
Module updated: October 5, 2026 with Anthropic's Claude Opus 5.5 (L-413's
orrery patch: Earth's "-- Exosphere (Geocorona)" checkbox (L-292); the
two coordinate hovers and the Celestial Sphere tooltip say the celestial
equator is tilted by Earth's axial tilt instead of typing it (L-369).
Words approved by Tony, 2026-10-05.)
Module updated: October 6, 2026 with Anthropic's Claude Opus 5.5 (L-420:
both "Ecliptic Coordinates (J2000)" boxes name the galactic plane's
violet circle, and the Celestial Sphere, Star Background, Celestial Grid
and Labels tooltips name the galactic plane, its poles and Sagittarius
A*, which star_sphere_builder.py now draws. Words approved by Tony,
2026-10-06.)
Module updated: October 6, 2026 with Anthropic's Claude Opus 5.5 (L-027:
the panels' background is one name, PANEL_BG = 'gray90', in place of
the Windows-only SystemButtonFace at 23 sites, so the window opens on
Linux and macOS as well. Tony's colour of January 2026, restored.)
Module updated: October 6, 2026 with Anthropic's Claude Opus 5.5 (L-420,
after Tony's look: both "Ecliptic Coordinates (J2000)" boxes keep the
axes and drop the three circle lines, which move to a hover cross on
each circle in star_sphere_builder.py. Words approved by Tony,
2026-10-06.)
Module updated: October 10, 2026 with Anthropic's Claude Opus 5.5 (L-395:
an "Encke" checkbox under Halley's, for the list's new Encke entry,
record 90000091; its tooltip dates come from JPL's answers of
2026-10-07.)
Module updated: October 10, 2026 with Anthropic's Claude Opus 5.5 (L-421:
the Hills cloud checkbox reads "Hills Cloud (tilted disk)"; it is drawn
as dots along orbits following Nesvorny et al. (2025), no longer as a
torus.)
Module updated: October 11, 2026 with Anthropic's Claude Opus 5.5 (L-395:
Encke's checkbox moves to the top of the comet list, which runs in order
of first apparition, Tony 2026-10-10.)
Module updated: October 11, 2026 with Anthropic's Claude Opus 5.5 (L-431,
build 1: the precession note's orbit count and fetch_position's period
record read the period fetched from JPL first and the typed table last,
through orbital_period.py. Nothing drawn changes.)
Module updated: October 12, 2026 with Anthropic's Claude Opus 5.5 (L-401,
build 1: fetch_position asks for a small body's position with JPL's own
uncertainty for the date, VEC_TABLE='2xr', in the same query, through
position_accuracy.fetch_small_body_state; the hover prints by it.
fetch_radec_for_hover also returns the distance from Earth (quantity 20,
same query), which turns a spacecraft's data-sheet angle into km. The
animation's analytical positions are marked as such, so their hover
states no accuracy. Nothing drawn changes.)
Module updated: October 12, 2026 with Anthropic's Claude Opus 5.5 (L-431,
build 2: the static plot and the animation read the view's osculating
centre from orbital_period.VIEW_TO_OSCULATING_CENTRE, its one home, in
place of two copies of the block, the animation's lacking Orcus; each
body's position record travels with its position to the orbit drawing,
so an orbit's markers print the body's digits (L-401's second slice).)
Module updated: October 13, 2026 with Anthropic's Claude Opus 5.5 (L-431,
after build 2's look: calculate_axis_range_from_orbits sizes the frame
from each ellipse as drawn, so Sedna's, drawn around the solar system's
center of mass, frames to its 937 au far end, not the 1,004 au of its
Sun-centred elements. Both the static plot and the animation use it.)
Module updated: October 18, 2026 with Anthropic's Claude Fable 5.1 (L-191:
CreateToolTip shows a <br> in its text as a line break, so the 58 shell
tooltip strings written with Plotly's <br> read as lines in the window
until each body's strings are rewritten in the newline form.)
Module updated: October 19, 2026 with Anthropic's Claude Opus 5.5 (L-385:
the Auto view of a center body opens on its farthest shell drawn plus 20
percent, read from the dispatch's fig._body_shell_reach_au; the Sun's
asteroid belts count as shells drawn. Tony's rule, 2026-10-18. Then
every view, still and animated, opens on the farthest thing drawn, shell
or orbit, with that one margin at every scale; with nothing orbiting,
the shells alone size the view, not the 1 AU default, and the
animation's Sun arrow is clamped to that view. Tony, 2026-10-19.)
Module updated: October 20, 2026 with Anthropic's Claude Opus 5.5 (L-410
with L-131: one "-- Corona" checkbox, sun_corona_var, for the corona's
fade and its streamer belt, replacing Inner Corona, Streamer Belt and
Extended Corona; and "-- Zodiacal Dust Cloud (F-corona)",
sun_zodiacal_dust_var. The animation's static-only legend placeholders
are one per checkbox. Tony's approved words, 2026-10-19 and 2026-10-20.)
Module updated: October 22, 2026 with Anthropic's Claude Opus 5.5 (L-454,
the Sun's share: "-- Alfven Surface, usual range", sun_alfven_surface_range_var,
the Alfven surface's two dashed circles at the ends of its usual range,
with Tony's approved words of this day. And L-434: the three Oort cloud
spheres' checkboxes, Inner Limit of Oort Cloud, Inner Oort Cloud and
Outer Oort Cloud, are gone, Tony's ruling of this day.)
Module updated: October 22, 2026 with Anthropic's Claude Opus 5.5 (L-443:
the elements pre-fetch, static and animated, asks a body's elements of
its helio_id when the Sun is the centre, as the position fetch already
did, so a body's orbit and marker come from one record, the one the
website serves.)
Module updated: October 23, 2026 with Anthropic's Claude Opus 5.5 (L-470:
Gonggong comes off all six Horizons skip lists, the two pre-fetch lists,
the static trajectory list and the three analytical fallbacks. No failure
was on record; it went on in commit c60572d, 2026-02-04, with Weywot's
comment beside it. Tony's ruling of this day: "just take it off the skip
list and see if it fails", so the maintenance run is the test.)
Module updated: October 24, 2026 with Anthropic's Claude Opus 5.5 (L-470:
C/2025 K1's pieces' checkboxes say hyperbolic or near-parabolic, no more:
JPL's numbers cannot tell whether C's path is closed, and an open path
around the Sun is not by itself an escape from the solar system.
The close-approach and perihelion-orbit passes take id_type 'designation'
too, and _is_comet knows a comet by a name beginning C/, so C/2025 K1,
asked by its permanent number now, keeps both osculating orbits.)
Module updated: October 28, 2026 with Anthropic's Claude Opus 5.5 (L-501:
a checkbox for 2026 ED138 among the Kuiper Belt objects; its orbit is
fetched from JPL like any body's, with no typed elements or period.)
Module updated: October 28, 2026 with Anthropic's Claude Opus 5.5 (L-443:
2026 ED138's checkbox moved between Varuna and Haumea, where its fetched
semi-major axis puts it in the menu's order.)
Module updated: November 3, 2026 with Anthropic's Claude Opus 5.5 (L-476:
a planned path around the Sun -- a keyed spacecraft or a comet on an
open path -- is drawn by its path plan (path_drawing.py), solid to today
and dashed after, in the static plot's whole path and the animation's
full mission; around any other body as before. Every reader of a
planned entry's dates takes them from its plan, and the 25 planned
checkbox labels are written from it. create_dates_list_for_object is
not called from anywhere and was left as it is.)
Module updated: November 3, 2026, evening, with Anthropic's Claude Opus
5.5 (L-476 closed: create_dates_list_for_object marked DEPRECATED,
obsolete, by Tony's word; how obsolete code is treated is L-509.)
Module updated: November 4, 2026 with Anthropic's Claude Opus 5.5 (L-510,
part 1: a small body is drawn as a path or an orbit by its orbit
solution's e in JPL's Small-Body Database (drawn_object_type, through
path_or_orbit.py), at or above 1 a path; the typed object_type no longer
decides it, at the eight places it did in the static plot and the
animation.)
Module updated: November 4, 2026, afternoon, with Anthropic's Claude Opus
5.5 (L-512, part 1: when JPL's database has no record for a small body,
drawn_object_type falls back to the e of its typed elements in
orbital_elements.py and says so, so 6AC4721 is drawn as an orbit again
orbit instead of a single point.)
Module updated: November 4, 2026, evening, with Anthropic's Claude Opus 5.5
(L-512, slice a, part A1, ruling 0): data/orbit_paths.json is retired.
Startup no longer loads it or prints its health summary; the static plot's
"Update Orbit Data?" dialog and its writer call, the animation's writer
call, and the uncalled copy of the dialog (handle_update_dialog) are
removed. update_orbit_paths and plot_orbit_paths, uncalled, are marked
DEPRECATED.)
Module updated: November 4, 2026, evening, with Anthropic's Claude Opus
5.5 (L-512, slice a, part A2, Tony's ruling 1): fetch_position fills an
optional report dict with what JPL answered, on both its routes, and
fetch_trajectory's report reaches its callers. A body JPL answers it has
no record of, or more than one, never enters the fallback branches
(plot_actual_orbits, the static worker's two, the animation worker's):
jpl_outcome.holds_fallback says so on the console.)
Module updated: November 6, 2026 with Anthropic's Claude Opus 5.5 (L-476,
the ended missions' markers): when the date chosen is after an ended
mission's last day, the static worker's two marker loops ask JPL for that
day (path_drawing.marker_moment), and its hover gives that day, its sky
position and its distance from Earth on that day; the animation's
frames after that day hold the marker there (path_drawing.hold_last_day)
instead of hiding it. Pioneer 10's marker now sits at the end of its line
and Galileo has one.)
Module updated: November 6, 2026, afternoon, with Anthropic's Claude Opus
5.5 (L-476, after Tony's look): the animation's Auto scale counts a body
with no orbit -- a spacecraft -- by the farthest place its marker is drawn
(farthest_frame_positions), as the still plot counts its marker; and a
settings box that cannot be read is named, with what it holds, on the
console and in the status line, and the animation's progress bar stops,
where it used to stop silently.
Module updated: November 6, 2026, evening, with Anthropic's Claude Opus
5.5 (L-509, its second case, by Tony's ruling of that day): the legacy
Pluto-centred view of Pluto's moons is marked DEPRECATED where this file
serves it -- the centre menu that offers 'Pluto', the two element
pre-fetches' 'Pluto' half, and the animation's barycentre marker for that
view. Nothing this module does changed.
Module updated: December 7, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Pluto's fold, Part 3, ruling 13, Tony's "A, keep Pluto"): the two
pre-fetches' 'Pluto' half and the animation's barycentre mark for the
Pluto-centred view are removed; 'Pluto' stays in the centre menu, for its
shells and New Horizons' flyby, its moons' places drawn and their orbits
not (idealized_orbits.add_pluto_view_orbit_note).
Module updated: December 8, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Pluto's fold, the review of Part 3, Tony's look of Dec 7): the two
pre-fetches' 'Pluto' half is restored, the view's own records around
Pluto's centre, '@999', so centred on Pluto the moons' orbits are drawn
again, from JPL's elements; and a moon whose own record is already taken
around the view's centre renews that one record
(osculating_cache_manager.view_record_centre), so the barycentre view no
longer keeps a second copy of Charon to Hydra. The barycentre marks stay
removed: the barycentre is a body the user ticks.
Module updated: November 18, 2026 with Anthropic's Claude Opus 5.5 (L-297,
the Lagrange points): the checkboxes carry the names visitors see,
Earth-Moon L1 ... and Earth-Sun L1 ..., under "Earth-Sun Lagrange
Points:"; EM-L3 and L3 are gone, since JPL has no L3 record and those
two drew the asteroids 3013 Dobrovoleva and 33 Polyhymnia.
Module updated: November 22, 2026 with Anthropic's Claude Opus 5.5 (L-512's
two leftover asks, with L-539): the eight Lagrange points are on both
element pre-fetches' SKIP_HORIZONS_PREFETCH, with the failure JPL
answers named, and the close-approach extras pass over a point; a
point's position is still asked of JPL. What is drawn does not change.
Module updated: November 25, 2026 with Anthropic's Claude Opus 5.5 (L-554:
the static worker's two marker loops print PATH CUT, not ENDED MISSION,
for a craft still flying whose marker sits on its cut
(path_drawing.console_word); BepiColombo's is 17 November 2026.)
Module updated: December 10, 2026 with Anthropic's Claude Opus 5.5 (L-582:
fetch_position gives no position, outcome no_position, when JPL's x, y
and z are not a position (jpl_outcome.not_a_position: not finite, or
0, 0, 0 for a body that is not its own centre; JPL's Parker file of Dec
8); nothing is drawn in its place, and the two static marker loops tell
path_drawing, whose path hover then says no marker is shown that day.)

Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    Half 1b: the giants' surface key is one_bar_level, Tony's word of
    Dec 16; the giants' checkbox variables are
    <giant>_one_bar_level_var, their shell_vars entries '<giant>_one_bar_level',
    and their words <giant>_one_bar_level_info.)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-600:
    US spelling, "center", in the galactic center's tooltip.)
Module updated: December 25, 2026 with Anthropic's Claude Opus 5.6 (L-529,
    L-177: the variable behind Mercury's "-- Hill Sphere, largest size".)
Module updated: January 1, 2027 with Anthropic's Claude Opus 5.6 (L-547: the
    center list leaves out the bodies JPL cannot center on; a center JPL
    serves only between two dates shows them when it is picked, and a plot or
    an animation outside them says so and is not drawn.)
"""
#Paloma's Orrery - Solar System Visualization Tool
# annotated by Tony working with Claude 
# Import necessary libraries
import tkinter as tk                                        # Import whole library, give it a nickname; python's gui toolkit
from tkinter import ttk                                     # Import just ONE thing from a library; more sophisticated gui elements
from tkinter import messagebox                              # allows diaglog boxes
from tkinter import scrolledtext                            # allows text boxes that can be scrolled
from astroquery.jplhorizons import Horizons                 # we are importing from astroquery the subpackage jplhorizons and specifically the Horizons class
                                                            # that handles how we structure queries from JPL Horizons. Horizons is the same system used by NASA!
import numpy as np                                          # we are importing numpy using its standard nickname np; numbpy efficiently handles math function and arrays
from datetime import datetime, timedelta                    # from datetime we are importing two classes. datetime allows us to define a moment in time.
from utc_clock import utc_now, utc_today, utc_stamp, parse_stamp, HORIZONS_CACHE  # L-504: the clock read as UTC; JPL asked fresh
from jpl_outcome import (tell, outcome_of_exception, merge_routes, holds_fallback,  # L-512 A2: what JPL answered
                         SAYS, FOUND, OTHER, NOT_ASKED, NOT_A_BODY, UNREACHABLE,
                         NO_POSITION, not_a_position, own_centre)   # L-582
                                                            # timedelta allows us to define a time increment. these can be used in various functions with arguments. 
import calendar                                             # handles calendar functions 
import plotly.graph_objs as go                              # we are importing the MIT licensed plotly library and its subpackage graph_objs with the nickname go 
                                                            # we will use go with various classes to create graphical objects
import webbrowser                                           # opens urls in your default browser 
import os                                                   # Import whole library, no nickname. this is a key import that allows interaction with the user's 
                                                            # operating system and file structure. 
import warnings                                             # handles warnings to the user
# from astropy.utils.exceptions import ErfaWarning
# from erfa import ErfaWarning
# ErfaWarning - for suppressing astronomy library warnings about "dubious" dates.
# Import path has changed across versions (astropy -> erfa -> erfa.core).
try:
    from erfa.core import ErfaWarning
except ImportError:
    from erfa import ErfaWarning                            # deprecation warnings are internal to astropy/erfa; this is safe to ignore: 
                                                            # WARNING: AstropyDeprecationWarning: Importing ErfaWarning from astropy.utils.exceptions was 
                                                            # deprecated in version 6.1 and will stop working in a future version. Instead, please use 
                                                            # from erfa import ErfaWarning -- which we do

from astropy.time import Time                               # from the astropy library we are importing the Time class to handle conversion to julian dates for 
                                                            # Horizons queries
import traceback                                            # provides the user information about where the program errors occured without stopping the program
import threading                                            # this is an unused import that is a legacy import. threading allows processes to run in the background 
                                                            # for processing efficiency. however, threading is handled differently in different platforms such as 
                                                            # windows and macOS. now we use threading in a safe way in other modules such as shutdown_handler.py.
import time                                                 # this is an unused import. time allows time to be used in function where time intervals are needed, such
                                                            # as pausing to prevent a rate limiting error. time is used in other modules such as orbit_data_manager.py.
                                                            # time may have been used in debugging at some point and is a legacy import.
import subprocess                                           # this is an unused import. it allows python to call other programs. it is not used in this module, but it
                                                            # is used in other modules such as star_visualization.py, which was originally part of this main gui.
import sys                                                  # handles system specific functions 
import math                                                 # unused import. handles basic math functions and was likely used in early version before moving to numpy
import json                                                 # reads and writes json files 
import platform                                             # detects what operating system you are working in 
import orbit_data_manager                                   # Import YOUR OWN module (a .py file you wrote)
import path_drawing                                         # L-476: a planned path drawn by its plan, its dates read from it
import path_or_orbit                                        # L-510: a small body drawn as a path or an orbit by its database e


def drawn_object_type(obj, default=None):
    """L-510: the object_type a body is drawn by. A small body typed
    'orbital' or 'trajectory' is drawn as a path ('trajectory') when its
    orbit solution's e in JPL's Small-Body Database is at or above 1, as an
    orbit ('orbital') below it (path_or_orbit.py); the typed field no longer
    decides. With no record in the store, the e of the body's elements in
    orbital_elements.py decides, and the console says so (L-512, part 1:
    6AC4721). With neither, the failure is printed by name and None is
    returned, so the body is drawn by neither its plan nor an orbit. Every
    other entry keeps its typed object_type (default when it has none)."""
    if (obj.get('object_type') in ('orbital', 'trajectory')
            and path_or_orbit.is_small_body(obj)):
        return path_or_orbit.drawn_type_or_none(obj)
    return obj.get('object_type', default)
import shutil                                               # this is an unused import. it handles comples file operations but these function were split off to other
                                                            # modules such as orbit_data_manager.py and save_utils.py for better organization.
import copy                                                 # is is actually used even though greyed out. it allows copying of python objects. 
from celestial_objects import (                             # importing definitions and functions.  
    OBJECT_DEFINITIONS, build_objects_list, get_all_var_names,
    SHELL_DEFINITIONS, build_shell_checkboxes,  # Phase 2
    center_problem, center_dates_words  # L-547
)
from osculating_cache_manager import get_elements_with_prompt
from osculating_cache_manager import view_record_centre   # L-558: one record for one body and centre
from orbital_param_viz import create_orbital_transformation_viz, create_orbital_viz_window 
from palomas_orrery_helpers import (calculate_planet9_position_on_orbit, rotate_points2, calculate_axis_range,
                                    fetch_trajectory, fetch_orbit_path, pad_trajectory, add_url_buttons,
                                    get_default_camera, print_planet_positions, cleanup_old_orbits, 
                                    show_animation_safely)

from idealized_orbits import plot_idealized_orbits, planetary_params, parent_planets, planet_tilts, rotate_points, plot_hyperbolic_osculating_orbit, plot_perihelion_osculating_orbit
from close_approach_data import get_approach_within_date_range, add_cad_perigee_marker, fetch_position_at_approach

# Exoplanet system support
from exoplanet_systems import EXOPLANET_CATALOG, get_system, get_planets_in_hz
from exoplanet_orbits import (
    plot_exoplanet_orbits,
    plot_binary_host_stars,
    calculate_exoplanet_axis_range
)
from formatting_utils import format_maybe_float, format_km_float
from shared_utilities import create_sun_direction_indicator
from comet_visualization_shells import (
    create_complete_comet_visualization,
    HISTORICAL_TAIL_DATA,
    calculate_tail_activity_factor,
    add_comet_tails_to_figure,
    build_comet_tail_traces,           
    COMET_FEATURE_THRESHOLDS     
)
from planet_visualization import (              # the greyed out imports are created in runtime with celestial_objects.py
    create_celestial_body_visualization,
    auto_cube_half_width,   # L-322 Stage D, patch D4: one Auto-cube rule
    create_planet_shell_traces,

    mercury_inner_core_info,
    mercury_outer_core_info,
    mercury_mantle_info,
    mercury_crust_info,
    mercury_atmosphere_info,
    mercury_sodium_tail_info, 
    mercury_magnetosphere_info,
    mercury_hill_sphere_info,
    mercury_hill_sphere_largest_info,

    venus_core_info,
    venus_mantle_info,
    venus_crust_info,
    venus_atmosphere_info,
    venus_upper_atmosphere_info,
    venus_magnetosphere_info,
    venus_hill_sphere_info,

    earth_inner_core_info,
    earth_outer_core_info,
    earth_lower_mantle_info,
    earth_upper_mantle_info,
    earth_crust_info,
    earth_atmosphere_info,
    earth_upper_atmosphere_info,
    earth_leo_shell_info,
    earth_magnetosphere_info,
    earth_geostationary_belt_info,
    earth_hill_sphere_info,

    moon_inner_core_info,
    moon_outer_core_info,
    moon_mantle_info,
    moon_crust_info,
    moon_exosphere_info,
    moon_hill_sphere_info,

    mars_inner_core_info,
    mars_outer_core_info,
    mars_mantle_info,
    mars_crust_info,
    mars_atmosphere_info,
    mars_upper_atmosphere_info,
    mars_magnetosphere_info,
    mars_hill_sphere_info,

    jupiter_core_info,
    jupiter_metallic_hydrogen_info,
    jupiter_molecular_hydrogen_info,
    jupiter_one_bar_level_info,
    jupiter_upper_atmosphere_info,
    jupiter_ring_system_info,
    jupiter_radiation_belts_info,
    jupiter_io_plasma_torus_info,
    jupiter_magnetosphere_info,
    jupiter_hill_sphere_info,

    saturn_core_info,
    saturn_metallic_hydrogen_info,
    saturn_molecular_hydrogen_info,
    saturn_one_bar_level_info,
    saturn_upper_atmosphere_info,
    saturn_ring_system_info,
    saturn_radiation_belts_info,
    saturn_enceladus_plasma_torus_info,
    saturn_magnetosphere_info,
    saturn_hill_sphere_info,

    uranus_core_info,
    uranus_mantle_info,
    uranus_one_bar_level_info,
    uranus_upper_atmosphere_info,
    uranus_ring_system_info,
    uranus_radiation_belts_info,
    uranus_magnetosphere_info,
    uranus_hill_sphere_info, 

    neptune_core_info,
    neptune_mantle_info,
    neptune_one_bar_level_info,
    neptune_upper_atmosphere_info,
    neptune_ring_system_info,
    neptune_radiation_belts_info,
    neptune_magnetosphere_info,
    neptune_hill_sphere_info,

    pluto_core_info,
    pluto_mantle_info,
    pluto_crust_info,
    pluto_haze_layer_info,
    pluto_atmosphere_info,
    pluto_hill_sphere_info,

    eris_core_info,
    eris_mantle_info,
    eris_crust_info,
    eris_atmosphere_info,
    eris_hill_sphere_info, 

    planet9_surface_info,
    planet9_hill_sphere_info           
)

from solar_visualization_shells import (
    hover_text_sun,
    hover_text_sun_and_corona,  
    hover_text_sun_and_corona_tooltip,  
    gravitational_influence_info,
    galactic_tide_info,
    hills_cloud_torus_info,
    outer_oort_clumpy_info,


    solar_wind_info,
    termination_shock_info,
    corona_info,
    zodiacal_dust_info,
    roche_limit_info,
    alfven_surface_info,
    alfven_surface_range_info,
    chromosphere_info,
    photosphere_info,
    radiative_zone_info,
    core_info
)

from asteroid_belt_visualization_shells import (            # the greyed out imports are used in planet_visualization.py at runtime
    create_main_asteroid_belt,
    create_hilda_group,
    create_jupiter_trojans_greeks,
    create_jupiter_trojans_trojans,
    main_belt_info,
    hilda_group_info,
    jupiter_trojans_greeks_info,
    jupiter_trojans_trojans_info,
    get_jupiter_angle_from_data,
    calculate_body_angle,
    estimate_jupiter_angle_from_date
)

# L-292 (2026-10-05): the tooltip for Earth's exosphere checkbox.
from earth_visualization_shells import earth_geocorona_info

from constants_new import (
    DEFAULT_MARKER_SIZE,
    color_map,
    CENTER_BODY_RADII,
    KM_PER_AU, 
    LIGHT_MINUTES_PER_AU,
    KNOWN_ORBITAL_PERIODS,
    HORIZONS_MAX_DATE,
    CENTER_MARKER_SIZE,
    # Solar structure
    CORE_AU,
    RADIATIVE_ZONE_AU,
    SOLAR_RADIUS_AU,
    # Solar atmosphere
    INNER_CORONA_RADII,
    OUTER_CORONA_RADII,
    # Heliosphere
    TERMINATION_SHOCK_AU,
    HELIOPAUSE_RADII,
    # Oort Cloud
    INNER_LIMIT_OORT_CLOUD_AU,
    INNER_OORT_CLOUD_AU,
    OUTER_OORT_CLOUD_AU,
    GRAVITATIONAL_INFLUENCE_AU,
    # Spacecraft
    PARKER_CLOSEST_RADII
)

# L-371: the Sun's distances printed from their rows at their counts.
from constants_rows import row_text
from info_dictionary import INFO
from palomas_orrery_dashboard import PalomasOrreryDashboardFrame

# from visualization_utils import (format_hover_text, add_hover_toggle_buttons, add_camera_center_button, add_look_at_object_buttons, format_detailed_hover_text)
from visualization_utils import (format_hover_text, add_hover_toggle_buttons, add_camera_center_button, add_look_at_object_buttons, add_fly_to_object_buttons, format_detailed_hover_text, build_scene)

from save_utils import save_plot, set_last_save_directory, get_last_save_directory

from shutdown_handler import PlotlyShutdownHandler, create_monitored_thread, show_figure_safely

# Try to import Earth System Visualization
try:
    import earth_system_visualization_gui
    EARTH_VIZ_AVAILABLE = True
except ImportError:
    EARTH_VIZ_AVAILABLE = False
    print("Note: earth_system_visualization_gui.py not found", flush=True)    

# Fix Windows console encoding for Unicode symbols
# Without this fix, printing "Declination: 45 deg" would crash on Windows.
if sys.platform == 'win32':
    # Set console code page to UTF-8
    os.system('chcp 65001 > nul')
    # Ensure Python uses UTF-8 for stdout
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

# Always run from the script's directory
script_dir = os.path.dirname(os.path.abspath(__file__))                             # Get the directory where the script is located
os.chdir(script_dir)                                                                # Change working directory to script's location
print(f"Working directory set to: {os.getcwd()}", flush=True)                       # Print confirmation immediately (don't buffer)


# Celestial sphere data loader and renderer live in star_sphere_builder.py
from star_sphere_builder import add_celestial_sphere_traces


def get_fetch_interval_for_type(obj_type, obj_name, trajectory_interval, 
                                default_interval,                                   # removed eccentric_interval,
                                satellite_interval, planetary_params):
    """
    Get the appropriate fetch interval based on object type.
    Returns None for fixed objects that don't need trajectories.
    """
    if obj_type == 'trajectory':
        return trajectory_interval
    elif obj_type == 'satellite':
        return satellite_interval
    elif obj_type == 'orbital':
        return default_interval
    elif obj_type == 'lagrange_point':
        return default_interval
    elif obj_type == 'fixed':
        return None  # No trajectory needed
    else:
        print(f"Unknown object type '{obj_type}' for {obj_name}, using default", flush=True)
        return default_interval

# =============================================================================
# DEPRECATED: create_dates_list_for_object
# Obsolete since November 3, 2026 (L-476): called from nowhere. The live
# date lists are built in plot_objects' worker, and a planned path is drawn
# by path_drawing.py. Kept, marked, until L-509 (how obsolete code is
# treated) rules whether it goes.
# =============================================================================
def create_dates_list_for_object(obj, obj_type, date_obj, 
                                trajectory_points, orbital_points,
                                satellite_days, satellite_points,
                                start_date, end_date,
                                planetary_params, parent_planets,
                                center_object_name, max_date, settings):
    """
    DEPRECATED (obsolete, L-476): not called from anywhere; see the banner.
    Create a list of dates for plotting based on object type.
    """
        
    if obj_type == 'trajectory':
        # Time-bounded paths
        # Check if object has specific start/end dates, otherwise use GUI settings
        if 'start_date' in obj and 'end_date' in obj:
            # Use object-specific dates
            start_date = obj.get('start_date', date_obj)
            end_date = obj.get('end_date', date_obj)
        else:
            # Use GUI-provided date range for objects without specific dates
            start_date = settings['start_date']
            end_date = settings['end_date']
            
    #    total_days = (end_date - start_date).days
        # Use total_seconds() to preserve fractional days
        total_days = (end_date - start_date).total_seconds() / 86400
        
        if total_days <= 0:
            # If no valid range, use the requested days from GUI
            requested_days = settings['days_to_plot']
            end_date = start_date + timedelta(days=requested_days)
            total_days = requested_days
        
        num_points = int(trajectory_points) + 1
        return [start_date + timedelta(days=float(d)) 
                for d in np.linspace(0, total_days, num=num_points)]
                         
    elif obj_type == 'satellite' and obj['name'] in parent_planets.get(center_object_name, []):
        # Moons of the center object
        num_points = int(satellite_points) + 1
        return [date_obj + timedelta(days=float(d)) 
                for d in np.linspace(0, satellite_days, num=num_points)]
                
    elif obj_type == 'orbital' and obj['name'] in planetary_params:
        # Planets, dwarf planets, TNOs
        a = planetary_params[obj['name']]['a']
        
        if a > 0:  # Only for elliptical orbits
            orbital_period_years = np.sqrt(a ** 3)
            orbital_period_days = orbital_period_years * 365.25
        else:
            # Hyperbolic orbit - use a reasonable default span
            orbital_period_days = 365.25  # 1 year default for trajectories

        requested_days = settings['days_to_plot']  # Use the actual days to plot from GUI
    #    requested_days = requested_days_timedelta.days  # Convert timedelta to days (int)        
        plot_days = min(orbital_period_days, requested_days)
        
        # Apply system limits
        days_until_horizons = (max_date - date_obj).days
        capped_days = min(plot_days, days_until_horizons)
        
        num_points = int(orbital_points) + 1
        return [date_obj + timedelta(days=float(d)) 
                for d in np.linspace(0, capped_days, num=num_points)]
                
    elif obj_type == 'lagrange_point':
        # Co-orbital motion
    #    requested_days_timedelta = end_date - start_date
        requested_days = settings['days_to_plot']  # Use the actual days to plot from GUI
    #    requested_days = requested_days_timedelta.days  # Convert to integer days
        num_points = int(orbital_points) + 1
        return [date_obj + timedelta(days=float(d)) 
                for d in np.linspace(0, requested_days, num=num_points)]
                
    elif obj_type == 'fixed':
        # Single position only
        return [date_obj]
        
    else:
        print(f"WARNING: Unknown object type '{obj_type}' for {obj['name']}", flush=True)
        return [date_obj]

# ============= END HELPER FUNCTIONS =============

# ============= SHARED HELPER FUNCTIONS =============
# Place this section after imports but before GUI initialization

def get_interval_settings():
    """
    Get all interval settings from the GUI entries.
    Returns a dictionary with validated interval values.
    
    NOTE: This function reads DISPLAY settings (points to show).
    Fetch intervals (1d, 6h, etc.) are read separately.
    """
    try:
        # Force update of GUI to ensure we get current values
        root.update_idletasks()
        
        # Get values from GUI based on object types
        # L-476 (2026-11-06): a box that cannot be read is named, with what
        # it holds, instead of Python's "invalid literal for int()".
        def _read(entry, box, kind):
            text = entry.get()
            try:
                return kind(text)
            except ValueError:
                raise ValueError('the "%s" box holds "%s", which is not %s'
                                 % (box, text, "a whole number" if kind is int
                                    else "a number"))
        settings = {
            'trajectory_points': _read(trajectory_points_entry, "Trajectory objects", float),
            'orbital_points': _read(orbital_points_entry, "Orbital objects", float),
            'satellite_days': _read(satellite_days_entry, "Satellite cache span (days)", int),
            'satellite_points': _read(satellite_points_entry, "Satellite objects", float),
            'start_date': get_date_from_gui(),
            'end_date': get_end_date_from_gui(),
            'days_to_plot': _read(days_to_plot_entry, "Days", int)
        }
        
        # Debug output to verify
        print(f"[get_interval_settings] Read days_to_plot: {settings['days_to_plot']}", flush=True)
        
        # Validate and apply defaults
        if settings['trajectory_points'] <= 0: 
            settings['trajectory_points'] = 50
        if settings['orbital_points'] <= 0: 
            settings['orbital_points'] = 50
        if settings['satellite_days'] <= 0: 
            settings['satellite_days'] = 50
        if settings['satellite_points'] <= 0: 
            settings['satellite_points'] = 50
        if settings['days_to_plot'] <= 0: 
            settings['days_to_plot'] = 365
            
        # Validate date order
        if settings['end_date'] <= settings['start_date']:
            # Auto-correct by adding default days to start date
            settings['end_date'] = settings['start_date'] + timedelta(days=365)
            settings['days_to_plot'] = 365
            
        # Ensure dates are within Horizons limits
        if settings['start_date'] < datetime(1900, 1, 1):
            settings['start_date'] = datetime(1900, 1, 1)
        if settings['end_date'] > HORIZONS_MAX_DATE:
            settings['end_date'] = HORIZONS_MAX_DATE

        #    settings['days_to_plot'] = (settings['end_date'] - settings['start_date']).days
            # Use total_seconds() to preserve fractional days (e.g., 28 hours = 1.167 days, not 1 day)
        #    settings['days_to_plot'] = (settings['end_date'] - settings['start_date']).total_seconds() / 86400
        
        # Always recalculate days_to_plot from actual date range
        # Use total_seconds() to preserve fractional days (e.g., 28 hours = 1.167 days, not 1 day)
        settings['days_to_plot'] = (settings['end_date'] - settings['start_date']).total_seconds() / 86400

        return settings, None  # No error
        
    except (ValueError, TypeError) as e:
        # Return defaults with error message
        now = utc_now()
        defaults = {
            'trajectory_points': 50,
            'orbital_points': 50,
            'satellite_days': 50,
            'satellite_points': 50,
            'start_date': now,
            'end_date': now + timedelta(days=365),
            'days_to_plot': 365
        }
        return defaults, f"Invalid interval values, using defaults. Error: {str(e)}"
    
def get_date_from_gui():
    """
    Get the date from GUI entry fields.
    Returns a datetime object. Defaults empty fields to avoid crash.
    """
    now = utc_now()
    def safe_int(val, default):
        try:
            return int(val.get()) if val.get().strip() else default
        except (ValueError, tk.TclError):
            return default
    return datetime(
        safe_int(entry_year,   now.year),
        safe_int(entry_month,  now.month),
        safe_int(entry_day,    now.day),
        safe_int(entry_hour,   0),
        safe_int(entry_minute, 0)
    )

def create_animation_dates(current_date, step, N):
    """
    Create dates list specifically for animations.
    Handles special cases for month and year steps.
    """
    dates_list = []
    
    if step == 'month':
        # For months, properly handle month lengths
        for i in range(N):
            month_offset = current_date.month - 1 + i
            year = current_date.year + month_offset // 12
            month = month_offset % 12 + 1
            # Handle case where the day might not exist in the month
            day = min(current_date.day, calendar.monthrange(year, month)[1])
            date = datetime(year, month, day, current_date.hour, current_date.minute)
            dates_list.append(date)
    elif step == 'year':
        # For years, handle leap year issues
        for i in range(N):
            try:
                date = current_date.replace(year=current_date.year + i)
            except ValueError:
                # Handle Feb 29 in non-leap years
                date = current_date.replace(year=current_date.year + i, month=2, day=28)
            dates_list.append(date)
    else:
        # For days, hours, minutes, etc.
        for i in range(N):
            date = current_date + step * i
            dates_list.append(date)
    
    return dates_list


def calculate_axis_range_from_orbits(selected_objects, positions, planetary_params, 
                                    parent_planets, center_object_name,
                                    none_if_empty=False):
    """
    Calculate appropriate axis range based on orbital parameters.
    Uses semi-major axis data when available, falls back to position data.

    L-385 (Tony, 2026-10-19, "confirmed as recommended"): every view opens
    on the farthest thing drawn plus 20 percent, in the still plot and the
    animation alike. So the margin is one setting, view_margin, where it
    was 1.5, 1.3, 1.2 or 1.1 by scale, and 1.5 for a barycentre's
    children. With none_if_empty=True the function returns None when
    nothing orbits, so a caller with shells drawn sizes the view from the
    shells alone instead of from the 1 AU default.
    
    Parameters:
        selected_objects: List of selected object dictionaries
        positions: Dictionary of current object positions  
        planetary_params: Dictionary from idealized_orbits.py containing orbital parameters
        parent_planets: Dictionary mapping planets to their moons
        center_object_name: Name of the center object
    
    Returns:
        list: [min_range, max_range] for axis scaling, or None when
        none_if_empty is True and no orbit was found
    """
    # A rendering setting: it frames the drawing and moves nothing in it
    # (L-385). Written here because test_orbit_markers.py compiles this
    # function on its own.
    view_margin = 1.2

    # Special case: Pluto-Charon Barycenter centered view
    # Use fixed range appropriate for the binary planet system (~0.0005 AU scale)
#    if center_object_name == 'Pluto-Charon Barycenter':
        # Hydra (most distant) orbits at ~0.000436 AU
        # Add buffer for comfortable viewing
#        max_range = 0.00065  # ~1.5x Hydra's orbit
#        print(f"[SCALING] Pluto-Charon Barycenter mode: using fixed range +/-{max_range:.6f} AU", flush=True)
#        return [-max_range, max_range]

    # Special case: Orcus-Vanth Barycenter centered view
    # Use fixed range appropriate for the binary dwarf planet system (~0.00015 AU scale)
#    if center_object_name == 'Orcus-Vanth Barycenter':
        # Vanth orbits at ~0.0000601 AU from barycenter (~7,770 km from barycenter)
        # Add buffer for comfortable viewing - scale to see both orbits clearly
#        max_range = 0.00015  # ~2.5x Vanth's orbital radius from barycenter
#        print(f"[SCALING] Orcus-Vanth Barycenter mode: using fixed range +/-{max_range:.6f} AU", flush=True)
#        return [-max_range, max_range]

    # Special case: Patroclus-Menoetius Barycenter centered view
    # Binary Trojan asteroid system (Lucy target, March 2033)
#    if center_object_name == 'Patroclus-Menoetius Barycenter':
        # Binary separation ~692.5 km = 0.00000463 AU
        # Add buffer for comfortable viewing - scale to see both objects clearly
#        max_range = 0.000012  # ~2.5x binary separation
#        print(f"[SCALING] Patroclus-Menoetius Barycenter mode: using fixed range +/-{max_range:.6f} AU", flush=True)
#        return [-max_range, max_range]

    # Generic barycenter handling: if center is a barycenter in parent_planets,
    # use the children's orbital elements (which are barycentric, not heliocentric)
    # BUT only when ALL selected objects are children of this parent -- if non-child
    # objects are selected (e.g. Sun, Mercury, comets from Earth center), fall through
    # to the general scaling logic so those objects drive the range.
    if center_object_name in parent_planets:
        children = parent_planets[center_object_name]
        # Check if any selected object is NOT a child of the center (and not the center itself)
        selected_names = [obj['name'] for obj in selected_objects if obj['name'] != center_object_name]
        has_non_children = any(name not in children for name in selected_names)

        if not has_non_children:
            child_distances = []
            # L-385 (2026-10-19): only the children that are plotted. Every
            # child used to count, so Earth with only its crust ticked
            # opened on the Moon's orbit, which was not drawn.
            for child_name in [c for c in children if c in selected_names]:
                if child_name in planetary_params:
                    child_params = planetary_params[child_name]
                    child_a = child_params.get('a', 0)
                    child_e = child_params.get('e', 0)
                    if child_a > 0:
                        child_apoapsis = child_a * (1 + child_e)
                        child_distances.append(child_apoapsis)
                        print(f"[SCALING] {center_object_name} child '{child_name}': a={child_a:.6f} AU, apoapsis={child_apoapsis:.6f} AU", flush=True)
            
            if child_distances:
                max_range = max(child_distances) * view_margin  # L-385: was 1.5
                print(f"[SCALING] {center_object_name} mode: using range +/-{max_range:.6f} AU (based on children's orbits)", flush=True)
                return [-max_range, max_range]
        else:
            print(f"[SCALING] {center_object_name} is a parent body but non-child objects selected -- using general scaling", flush=True)

    max_distances = []
    
    # Get orbital distances for selected objects
    for obj in selected_objects:
        obj_name = obj['name']
        
        # Skip the center object itself
        if obj_name == center_object_name:
            continue
            
        # Check if we have orbital parameters for this object in idealized_orbits.py
        if obj_name in planetary_params:
            params = planetary_params[obj_name]      
            a = params.get('a', 0)  # Semi-major axis in AU
            e = params.get('e', 0)  # Eccentricity
            
            # Handle different orbit types
            if e >= 0.99 and e <= 1.01:  # Near-parabolic orbit (within 1% of parabolic)
                # For parabolic/near-parabolic orbits, use perihelion distance
                # q = a(1-e) for elliptical, but for near-parabolic with negative a:
                # Use the actual perihelion distance from the formula
                if a < 0:  # Hyperbolic with negative semi-major axis
                    q = abs(a) * (e - 1)  # Perihelion for hyperbolic orbit
                else:
                    q = a * (1 - e)  # Standard perihelion formula
                
                # For C/2025_K1, we know perihelion is ~0.33 AU
                # Use a reasonable multiple of perihelion distance for viewing
                if obj_name == 'C/2025_K1':
                    q = 0.33  # Known perihelion distance
                
                # Show enough to see the interesting part of the orbit
        #        max_distance = q * 15  # Show 15x perihelion distance
        #        max_distances.append(max_distance)
                
        #        print(f"{obj_name}: Near-parabolic orbit - e={e:.6f}, perihelion={q:.6f} AU, view range={max_distance:.6f} AU", flush=True)
                
                # Show enough to see the interesting part of the orbit
                max_distance = q * 15  # Show 15x perihelion distance
                
                # Also check current position - comet might be much farther out right now
                obj_data = positions.get(obj_name)
                if obj_data and obj_data.get('x') is not None:
                    current_distance = (obj_data['x']**2 + obj_data['y']**2 + obj_data['z']**2)**0.5
                    if current_distance > max_distance:
                        max_distance = current_distance * 1.3  # Use current position with buffer
                        print(f"{obj_name}: Near-parabolic orbit - using current position {current_distance:.6f} AU (> perihelion-based range)", flush=True)
                
                max_distances.append(max_distance)
                
                print(f"{obj_name}: Near-parabolic orbit - e={e:.6f}, perihelion={q:.6f} AU, view range={max_distance:.6f} AU", flush=True)

            elif e > 1.01:  # Clearly hyperbolic
                # For hyperbolic orbits with e > 1
                q = abs(a) * (e - 1)  # Perihelion distance
                max_distance = q * 10  # Show 10x perihelion distance
                max_distances.append(max_distance)
                
                print(f"{obj_name}: Hyperbolic orbit - a={a:.6f} AU, e={e:.4f}, perihelion={q:.6f} AU, view range={max_distance:.6f} AU", flush=True)
                
            else:  # Elliptical orbit (e < 0.99)
                # FIXED: when center is not the Sun, use distance from center body
                # not heliocentric aphelion -- avoids 1 AU scale dominating Moon/planet center plots
                if center_object_name != 'Sun':
                    obj_data = positions.get(obj_name)
                    if obj_data and obj_data.get('x') is not None:
                        distance = (obj_data['x']**2 + obj_data['y']**2 + obj_data['z']**2)**0.5
                        max_distances.append(distance)
                        print(f"{obj_name}: Elliptical orbit (non-Sun center) - distance from {center_object_name}={distance:.6f} AU", flush=True)
                    # fall through to aphelion if no position data
                    else:
                        aphelion = a * (1 + e)
                        max_distances.append(abs(aphelion))
                        print(f"{obj_name}: Elliptical orbit - a={a:.6f} AU, e={e:.4f}, aphelion={aphelion:.6f} AU", flush=True)
                else:
                    aphelion = a * (1 + e)
                    print(f"{obj_name}: Elliptical orbit - a={a:.6f} AU, e={e:.4f}, aphelion={aphelion:.6f} AU", flush=True)
                    # FIXED (L-431, after build 2's look): the frame is sized
                    # from the ellipse as DRAWN. Sedna is drawn around the
                    # solar system's center of mass, so its far end is 937 au
                    # from the Sun, not the 1,004 of the Sun-centred elements.
                    try:
                        from orbital_period import drawn_aphelion_distance
                        _drawn_far = drawn_aphelion_distance(obj_name, center_object_name, params)
                    except Exception as _ex:
                        print(f"[L-431 orbit] ERROR: could not size {obj_name} from its drawn "
                              f"orbit ({_ex}); using the fetched elements", flush=True)
                        _drawn_far = None
                    if _drawn_far is not None:
                        aphelion = _drawn_far
                        print(f"{obj_name}: drawn around another centre; its drawn aphelion is "
                              f"{aphelion:.6f} AU from the Sun", flush=True)
                    max_distances.append(abs(aphelion))  # Use abs to handle any edge cases
            
        else:
            # Fall back to current position data for objects without orbital parameters
            obj_data = positions.get(obj_name)
            if obj_data and obj_data.get('x') is not None:
                distance = (obj_data['x']**2 + obj_data['y']**2 + obj_data['z']**2)**0.5
                max_distances.append(distance)
                print(f"{obj_name}: Using position data - distance={distance:.6f} AU", flush=True)
    
    # Handle satellite systems when centered on a planet
    for obj in selected_objects:
        obj_name = obj['name']
        for parent_name, satellites in parent_planets.items():
            if obj_name in satellites and parent_name in planetary_params:
                # This is a satellite
                sat_params = planetary_params.get(obj_name, {})
                sat_a = sat_params.get('a', 0)
                sat_e = sat_params.get('e', 0)
                
                # Skip if no valid orbital data
                if sat_a == 0:
                    continue
                    
                sat_aphelion = sat_a * (1 + sat_e)
                
                if center_object_name == 'Sun':
                    # If viewing from Sun, add parent planet's distance
                    parent_params = planetary_params[parent_name]
                    parent_a = parent_params.get('a', 0)
                    parent_e = parent_params.get('e', 0)
                    parent_aphelion = parent_a * (1 + parent_e)
                    
                    total_distance = parent_aphelion + sat_aphelion
                    max_distances.append(total_distance)
                    print(f"{obj_name} around {parent_name}: parent={parent_aphelion:.6f} AU, satellite={sat_aphelion:.6f} AU, total={total_distance:.3f} AU", flush=True)
                
                elif center_object_name == parent_name:
                    # If viewing from the parent planet, just use satellite orbit
                    max_distances.append(sat_aphelion)
                    print(f"{obj_name} around {parent_name}: orbit={sat_aphelion:.6f} AU", flush=True)
    
    if max_distances:
        max_range = max(max_distances)
        
        # L-385: one margin at every scale. It was 1.5 below 0.1 AU, 1.3
        # below 10 AU, 1.2 below 100 AU and 1.1 beyond.
        buffer_factor = view_margin

        max_range_with_buffer = max_range * buffer_factor
        axis_range = [-max_range_with_buffer, max_range_with_buffer]
        
        print(f"\nAutomatic scaling calculation:", flush=True)
        print(f"  Maximum orbital distance: {max_range:.6f} AU", flush=True)
        print(f"  Buffer factor: {buffer_factor}", flush=True)
        print(f"  Final axis range: +/-{max_range_with_buffer:.6f} AU", flush=True)
        
        return axis_range
    else:
        # Fallback to default range if no orbital data available
        if none_if_empty:
            print("No orbital data available; the view is sized by what else is drawn", flush=True)
            return None
        print("No orbital data available, using default range", flush=True)
        return [-1, 1]

# Replace the existing auto-scaling section in plot_objects() with this:

def get_improved_axis_range(scale_var, custom_scale_entry, selected_objects, positions, 
                          planetary_params, parent_planets, center_object_name):
    """
    Get axis range using improved scaling logic.
    """
    if scale_var.get() == 'Auto':
        return calculate_axis_range_from_orbits(
            selected_objects, positions, planetary_params, 
            parent_planets, center_object_name
        )
    else:
        try:
            custom_scale = float(custom_scale_entry.get())
            return [-custom_scale, custom_scale]
        except ValueError:
            print("Invalid custom scale value, using default", flush=True)
            return [-1, 1]
        
def farthest_frame_positions(positions_over_time, planetary_params):
    """{name: the frame position farthest from the centre} for each body
    in an animation with no orbital elements in planetary_params -- a
    spacecraft, say, drawn from its positions. calculate_axis_range_from_orbits
    sizes such a body by its position, as the still plot does by its
    marker; a body with elements is sized by its orbit and is left out
    here, so its sizing does not change (L-476, 2026-11-06)."""
    out = {}
    for name, frames in (positions_over_time or {}).items():
        if name in planetary_params:
            continue
        best, best_r = None, -1.0
        for p in frames or []:
            if not p or p.get('x') is None:
                continue
            r = (p['x'] ** 2 + p['y'] ** 2 + p['z'] ** 2) ** 0.5
            if r > best_r:
                best, best_r = p, r
        if best is not None:
            out[name] = best
    return out
        
        
def get_animation_axis_range(scale_var, custom_scale_entry, objects, planetary_params, parent_planets, center_object_name,
                             none_if_empty=False, positions=None):
    """
    Get axis range for animations using the same logic as static plots.
    This ensures consistency between plot_objects() and animate_objects().
    none_if_empty (L-385): passed through; None when nothing orbits.
    positions (L-476, 2026-11-06): farthest_frame_positions, so a body
    with no orbit -- a spacecraft -- counts by the farthest place its
    marker is drawn. Before, {} was passed and a spacecraft never counted:
    Tony's animation of Pioneer 10 with Jupiter opened at 6.5 AU, Pioneer
    10 at 76 to 82 AU outside it.
    """
    if scale_var.get() == 'Auto':
        # Use the same orbital-based scaling as plot_objects()
        selected_objects = [obj for obj in objects if obj['var'].get() == 1]
        
        return calculate_axis_range_from_orbits(
            selected_objects, positions or {}, planetary_params,
            parent_planets, center_object_name,
            none_if_empty=none_if_empty
        )
    else:
        try:
            custom_scale = float(custom_scale_entry.get())
            return [-custom_scale, custom_scale]
        except ValueError:
            print("Invalid custom scale value, using default", flush=True)
            return [-1, 1]

def calculate_satellite_precession_info(selected_objects, start_date, end_date, center_object_name):
    """
    Calculate precession information for selected satellites based on date range.
    
    Returns:
        list: Information messages about precession for each satellite
    """
    info_messages = []
    
    # Precession rates in degrees per year for various satellites
    # Based on J2 perturbations and orbital mechanics
    satellite_precession_rates = {
        # Mars satellites (Mars has high J2 = 1.96e-3)
        'Phobos': 158.0,      # Very close, rapid precession
        'Deimos': 2.7,        # Further out, slower precession
        
        # Jupiter satellites (Jupiter J2 = 1.47e-2)
        'Metis': 28.0,        # Ring moon
        'Adrastea': 24.0,     # Ring moon
        'Amalthea': 7.0,      # Inner moon
        'Thebe': 2.5,         # Inner moon
        'Io': 0.7,            # Galilean
        'Europa': 0.04,       # Galilean
        'Ganymede': 0.002,    # Galilean
        'Callisto': 0.0001,   # Galilean
        
        # Saturn satellites (Saturn J2 = 1.63e-2)
        'Pan': 52.0,          # Ring moon
        'Daphnis': 48.0,      # Ring moon
        'Atlas': 44.0,        # Ring moon
        'Prometheus': 36.0,   # Ring moon
        'Pandora': 32.0,      # Ring moon
        'Mimas': 5.3,         # Inner major moon
        'Enceladus': 0.6,     # Major moon
        'Tethys': 0.05,       # Major moon
        'Dione': 0.009,       # Major moon
        'Rhea': 0.001,        # Major moon
        'Titan': 0.0001,      # Major moon
        
        # Uranus satellites (Uranus J2 = 3.34e-3)
        'Cordelia': 16.0,     # Inner moon
        'Ophelia': 12.0,      # Inner moon
        'Bianca': 8.0,        # Inner moon
        'Cressida': 4.0,      # Inner moon
        'Portia': 15.0,       # Inner moon
        'Mab': 8.0,           # Ring moon
        'Miranda': 0.8,       # Major moon
        'Ariel': 0.03,        # Major moon
        'Umbriel': 0.01,      # Major moon
        'Titania': 0.002,     # Major moon
        'Oberon': 0.001,      # Major moon
        
        # Neptune satellites (Neptune J2 = 3.41e-3)
        'Naiad': 24.0,        # Inner moon
        'Thalassa': 18.0,     # Inner moon
        'Despina': 14.0,      # Inner moon
        'Galatea': 8.0,       # Inner moon
        'Larissa': 2.0,       # Inner moon
        'Proteus': 0.5,       # Inner moon
        'Triton': 0.2,        # Major moon (retrograde)
        
        # Earth satellite
        'Moon': 0.004,        # Very minimal precession
        
        # Pluto satellites (minimal J2 effects)
        'Charon': 0.001,
        'Styx': 0.001,
        'Nix': 0.001,
        'Kerberos': 0.001,
        'Hydra': 0.001,
    }
    
    # Maximum acceptable precession (degrees)
    MAX_PRECESSION = 10.0  # Adjust this threshold as needed
    
    # Calculate days in the selected range
#    days_to_plot = (end_date - start_date).days
    # Use total_seconds() to preserve fractional days
    days_to_plot = (end_date - start_date).total_seconds() / 86400
    years_to_plot = days_to_plot / 365.25
    
    # Check each selected object
    for obj in selected_objects:
        obj_name = obj['name']
        
        # Skip if not a satellite of the center object
        if center_object_name not in parent_planets or obj_name not in parent_planets.get(center_object_name, []):
            continue
            
        # Check if we have precession data for this satellite
        if obj_name in satellite_precession_rates:
            precession_rate = satellite_precession_rates[obj_name]
            total_precession = precession_rate * years_to_plot
            
            # Calculate recommended maximum days for 10 deg precession
            max_years = MAX_PRECESSION / precession_rate
            max_days = int(max_years * 365.25)
            
            # Get orbital period for additional context
            # L-431: the period fetched from JPL first, the typed table last
            from orbital_period import resolve_display_period
            orbital_period_days = resolve_display_period(
                obj_name, center_object_name=center_object_name,
                typed_table=KNOWN_ORBITAL_PERIODS)['days'] or 1.0
            orbits_in_range = days_to_plot / orbital_period_days
            recommended_orbits = max_days / orbital_period_days
            
            # Create info message with all details
            if total_precession > MAX_PRECESSION:
                # Warning format (exceeds recommended)
                info_msg = (
                    f"WARNING: {obj_name}:\n"
                    f"  - Selected range: {days_to_plot} days = {orbits_in_range:.0f} orbits\n"
                    f"  - Precession: {total_precession:.1f} deg (EXCEEDS recommended {MAX_PRECESSION} deg)\n"
                    f"  - Recommended: <={max_days} days = {recommended_orbits:.0f} orbits for {MAX_PRECESSION} deg precession"
                )
            else:
                # Info format (within recommended)
                info_msg = (
                    f"WARNING: {obj_name}:\n"
                    f"  - Selected range: {days_to_plot} days = {orbits_in_range:.0f} orbits\n"
                    f"  - Precession: {total_precession:.1f} deg (within recommended {MAX_PRECESSION} deg)\n"
                    f"  - Maximum recommended: {max_days} days = {recommended_orbits:.0f} orbits for {MAX_PRECESSION} deg precession"
                )
            
            info_messages.append(info_msg)
    
    return info_messages

# Add these constants after existing constants
TEMP_CACHE_FILE = "orbit_paths_temp.json"
CLEANUP_TRACKING_FILE = ".last_orbit_cleanup"
temp_cache = {}  # In-memory temporary cache

print("Interpreter:", sys.executable, flush=True)
print("Working directory:", os.getcwd(), flush=True)

# File to persist orbit path data between sessions
# ORBIT_PATHS_FILE = "orbit_paths.json"

# Create a global shutdown handler instance
shutdown_handler = PlotlyShutdownHandler()

# ============================================================================
# MAIN WINDOW INITIALIZATION    
# ============================================================================

# Initialize the main window
root = tk.Tk()                                                                  # this creates the main window. everthing below to root.mainloop() is setup.
                                                                                # functions, widgets, and variable are defined but are not run until the mainloop
                                                                                # is started. 
root.title("Paloma's Orrery -- Updated: January 26, 2026")

# The background of the control panels, frames and buttons: one name
# for every site (L-027). gray90 is a colour name Tk knows on Windows,
# macOS and Linux alike. The Windows-only name SystemButtonFace stops
# Tk on Linux with "unknown color name", so the window never opens.
# gray90 was Tony's fix of 2026-01-09, tested then on all three
# systems; a test colour swap undid it on 2026-06-12, and L-027
# restored it here on 2026-10-06.
PANEL_BG = 'gray90'

# ============================================================================
# WINDOW GEOMETRY AND CONFIG MANAGEMENT
# ============================================================================

# Config file in application directory for easy access
CONFIG_FILE = os.path.join(os.getcwd(), 'window_config.json')
print(f"Window config file: {CONFIG_FILE}", flush=True)

def load_window_config():
    """Load saved window geometry and sash positions from config file."""
    try:
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, 'r') as f:
                return json.load(f)
    except Exception as e:
        print(f"Note: Could not load window config: {e}", flush=True)
    return None

def save_window_config():
    """Save current window geometry and sash positions to config file."""
    try:
        sash_positions = []
        try:
            for i in range(2):
                sash_positions.append(main_paned.sash_coord(i)[0])
        except:
            pass
        config = {
            'geometry': root.geometry(),
            'state': root.state(),
            'platform': platform.system(),
            'sash_positions': sash_positions,
            'last_save_directory': get_last_save_directory(),
        }
        with open(CONFIG_FILE, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"Window config saved to {CONFIG_FILE}", flush=True)
    except Exception as e:
        print(f"Note: Could not save window config: {e}", flush=True)

if platform.system() == 'Linux':
    DEFAULT_GEOMETRY = "1500x850"
    MIN_WIDTH, MIN_HEIGHT = 1200, 700
    DEFAULT_SASH = [480, 980]
elif platform.system() == 'Darwin':
    DEFAULT_GEOMETRY = "1450x830"
    MIN_WIDTH, MIN_HEIGHT = 1150, 680
    DEFAULT_SASH = [450, 930]
else:
    DEFAULT_GEOMETRY = "1400x800"
    MIN_WIDTH, MIN_HEIGHT = 1100, 650
    DEFAULT_SASH = [420, 880]

saved_config = load_window_config()
if saved_config and saved_config.get('platform') == platform.system():
    try:
        root.geometry(saved_config['geometry'])
        print(f"Restored window geometry: {saved_config['geometry']}", flush=True)
        # Restore maximized state if it was saved
        if saved_config.get('state') == 'zoomed':
            root.after(100, lambda: root.state('zoomed'))
            print("Window will be maximized", flush=True)
    except:
        root.geometry(DEFAULT_GEOMETRY)
else:
    root.geometry(DEFAULT_GEOMETRY)
    print(f"Using default geometry: {DEFAULT_GEOMETRY}", flush=True)

root.minsize(MIN_WIDTH, MIN_HEIGHT)
root.resizable(True, True)

# Restore last save directory from config
if saved_config:
    set_last_save_directory(saved_config.get('last_save_directory'))

# Note: on_closing defined later in file (includes cleanup + save_window_config)

# ============================================================================
# PANEDWINDOW LAYOUT - User-resizable columns
# ============================================================================

main_paned = tk.PanedWindow(root, orient=tk.HORIZONTAL, sashwidth=8,
                            sashrelief=tk.RAISED, bg='gray70')
main_paned.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)

# ============================================================================

today = utc_now()
STATIC_TODAY = today

# Middle column - Controls
controls_container = tk.Frame(main_paned, bg=PANEL_BG)
#controls_container.pack_propagate(False)
#controls_container.config(width=450, height=750)

controls_container.pack_propagate(True)  # Allow container to resize
# Remove the fixed width - let PanedWindow control it

# Create a canvas inside the container
controls_canvas = tk.Canvas(controls_container, bg=PANEL_BG)
# controls_scrollbar = tk.Scrollbar(controls_container, orient="vertical", command=controls_canvas.yview, width=16)
controls_scrollbar = ttk.Scrollbar(controls_container, orient="vertical", command=controls_canvas.yview)

# Configure the canvas
controls_canvas.configure(yscrollcommand=controls_scrollbar.set)
controls_canvas.pack(side="left", fill="both", expand=True)
controls_scrollbar.pack(side="right", fill="y")

# Create the frame that will contain all the controls
controls_frame = tk.Frame(controls_canvas, bg=PANEL_BG)

# Add these lines after controls_frame is created
controls_container.configure(bg=PANEL_BG)
controls_canvas.configure(bg=PANEL_BG)
controls_frame.configure(bg=PANEL_BG)

# Update the canvas window creation with explicit width
controls_window = controls_canvas.create_window(
    (0, 0),  # Position at top-left corner
    window=controls_frame,
    anchor="nw",
    width=controls_canvas.winfo_width(),  # Match canvas width
    tags="controls"  # Add a tag for easier reference
)

# ADD the scroll message as the FIRST element in controls_frame:
# Add a scroll down message at the top of the center frame
scroll_message = tk.Label(
    controls_frame,
    text="SCROLL DOWN TO SEE ALL PLOTTING OPTIONS",
    fg='red',
    bg=PANEL_BG,
    font=("Arial", 10, 
    #      "bold"
          )
)
scroll_message.pack(pady=(5, 10))  # Adjusted padding for top placement

# Function to fetch the position of a celestial object for a specific date
def fetch_position(object_id, date_obj, center_id='Sun', id_type=None, override_location=None, mission_url=None, mission_info=None,
                   report=None):
    # report (dict), optional: filled with what JPL answered -- found,
    # unknown, ambiguous, unreachable, other or not_asked (jpl_outcome.py;
    # L-512, ruling 1). Both routes are covered: the direct small-body
    # request first, then astroquery; a definite unknown or ambiguous from
    # the first is never overwritten by the second's outage.
 
    # Skip fetching for Planet 9 and use accurate position on orbit
    if object_id == 'planet9_placeholder':
        # Calculate position directly on the theoretical orbit
        tell(report, NOT_ASKED, 'Planet 9 is not asked of JPL')   # L-512 A2
        x, y, z, range_val = calculate_planet9_position_on_orbit()
        
        # Return a complete position object with all necessary fields
        return {
            'x': x,
            'y': y,
            'z': z,
            'range': range_val,   # Distance based on IRAS/AKARI study estimate
            'vx': 0,
            'vy': 0,
            'vz': 0,
            'velocity': 0,
            'distance_km': range_val * KM_PER_AU,
            'distance_lm': range_val * LIGHT_MINUTES_PER_AU,
            'distance_lh': (range_val * LIGHT_MINUTES_PER_AU) / 60,
            'mission_info': "Planet 9 candidate identified in 2025 IRAS/AKARI infrared data analysis."
        }
        
    first_outcome = None   # L-512 A2: the direct request's outcome, when it failed
    try:
        # Convert date to Julian Date
        times = Time([date_obj])
        epochs = times.jd.tolist()

        # Set location
        if override_location is not None:
            location = override_location
        else:
            location = '@' + str(center_id)

        # A small body's position comes with JPL's own uncertainty for this
        # date, from the same vector query (VEC_TABLE='2xr'), by a direct
        # call because astroquery cannot ask for it (L-401, build 1;
        # position_accuracy.py). No extra query. If that call fails, the
        # position is fetched as before and the hover says the uncertainty
        # is not included -- never a tiny invented one.
        from position_accuracy import fetch_small_body_state, is_small_body_fetch
        position_uncertainty = None
        direct_state = None
        if is_small_body_fetch(object_id, id_type):
            try:
                direct_state, position_uncertainty = fetch_small_body_state(
                    object_id, id_type, location, epochs[0])
            except Exception as ex:
                first_outcome = outcome_of_exception(ex)   # L-512 A2
                print(f"[L-401] {object_id}: the vector query with JPL's uncertainty "
                      f"failed ({ex}); fetching the position without it", flush=True)
                position_uncertainty = {
                    'missing': str(ex)[:200],
                    'key': {'body': str(object_id), 'center': str(location),
                            'jd': epochs[0]}}

        if direct_state is not None:
            x, y, z = direct_state['x'], direct_state['y'], direct_state['z']
            range_ = direct_state['range']            # AU, from the plot's centre
            range_rate = direct_state['range_rate']   # AU/day
            vx, vy, vz = direct_state['vx'], direct_state['vy'], direct_state['vz']
        else:
            # Query the Horizons system with coordinates relative to location
            obj = Horizons(id=object_id, id_type=id_type, location=location, epochs=epochs)
            vectors = obj.vectors(cache=HORIZONS_CACHE)

            if len(vectors) == 0:
                print(f"No data returned for object {object_id} on {date_obj}", flush=True)
                tell(report, merge_routes(first_outcome, OTHER), 'JPL returned no rows')   # L-512 A2
                return None

            # Extract desired fields with error handling
            x = float(vectors['x'][0]) if 'x' in vectors.colnames else None
            y = float(vectors['y'][0]) if 'y' in vectors.colnames else None
            z = float(vectors['z'][0]) if 'z' in vectors.colnames else None
            range_ = float(vectors['range'][0]) if 'range' in vectors.colnames else None  # Distance in AU from the Sun
            range_rate = float(vectors['range_rate'][0]) if 'range_rate' in vectors.colnames else None  # AU/day
            vx = float(vectors['vx'][0]) if 'vx' in vectors.colnames else None  # AU/day
            vy = float(vectors['vy'][0]) if 'vy' in vectors.colnames else None
            vz = float(vectors['vz'][0]) if 'vz' in vectors.colnames else None
        # L-582: JPL's answer is not a position (JPL's Parker file of Dec 8
        # put the craft at 0, 0, 0 around the Sun): nothing is drawn, and
        # nothing in its place (holds_fallback). A body asked around itself
        # is at 0, 0, 0 by right.
        if not_a_position(x, y, z, own_centre=own_centre(object_id, location)):
            print(f"[JPL ZEROS] {object_id} on {date_obj}: JPL gave no position "
                  f"({x}, {y}, {z}); no marker drawn (L-582)", flush=True)
            tell(report, NO_POSITION, 'JPL gave %s, %s, %s' % (x, y, z))
            return None
        velocity = np.sqrt(vx**2 + vy**2 + vz**2) if vx is not None and vy is not None and vz is not None else 'N/A'

        # Calculate distance in light-minutes and light-hours
        distance_km = range_ * KM_PER_AU if range_ is not None else 'N/A'
        distance_lm = range_ * LIGHT_MINUTES_PER_AU if range_ is not None else 'N/A'
        distance_lh = (distance_lm / 60) if isinstance(distance_lm, float) else 'N/A'

        # Find object name from id
        obj_name = next((obj['name'] for obj in objects if obj['id'] == object_id), None)
        
        # Initialize orbital period values
        calculated_orbital_period = 'N/A'
        known_orbital_period = 'N/A'
        orbital_period = 'N/A'  # Keep the original variable for backward compatibility
        
        # Find object name from id
        obj_name = next((obj['name'] for obj in objects if obj['id'] == object_id), None)
        
        # Check if it's a planetary satellite
        is_satellite = False
        for planet, satellites in parent_planets.items():
            if obj_name in satellites:
                is_satellite = True
                break

        # The orbital period (L-431): the period fetched from JPL and saved
        # with the elements first, the typed table only when none was.
        from orbital_period import resolve_display_period
        _period = (resolve_display_period(obj_name, typed_table=KNOWN_ORBITAL_PERIODS)
                   if obj_name else {'kind': 'none'})
        if _period['kind'] != 'none':
            known_value = _period['days']

            # Check if the value is None (hyperbolic objects)
            if known_value is None:
                # For hyperbolic objects, period is undefined
                known_orbital_period = {
                    'years': None,
                    'days': None,
                    'description': 'N/A (hyperbolic orbit)'
                }
                orbital_period = 'N/A (hyperbolic)'

            else:
                # ALL values are standardized as days
                known_orbital_period = {
                    'days': known_value,
                    'years': known_value / 365.25
                }
                orbital_period = known_value / 365.25       # Convert to years for display
                
        # Only calculate the orbital period for non-satellites
        if not is_satellite and obj_name and obj_name in planetary_params:
            a = planetary_params[obj_name]['a']  # Semi-major axis in AU
            if a > 0:  # Only for elliptical orbits (hyperbolic orbits have a < 0)
                orbital_period_years = np.sqrt(a ** 3)  # Period in Earth years
                calculated_orbital_period = {
                    'years': orbital_period_years,
                    'days': orbital_period_years * 365.25
                }
                # If no known period, use the calculated one
                if orbital_period == 'N/A':
                    orbital_period = orbital_period_years

        tell(report, FOUND)   # L-512 A2
        return {
            'x': x,
            'y': y,
            'z': z,
            'range': range_,
            'range_rate': range_rate,
            'vx': vx,
            'vy': vy,
            'vz': vz,
            'velocity': velocity,\
            'distance_km': distance_km,
            'distance_lm': distance_lm,
            'distance_lh': distance_lh,
            'mission_info': mission_info,  # Include mission info if available
            'position_uncertainty': position_uncertainty,  # L-401: a small body's 2xr record, or None
            'calculated_orbital_period': calculated_orbital_period,  # New: separated calculated period
            'known_orbital_period': known_orbital_period,  # New: added known period from reference data
            'orbital_period': orbital_period  # Original variable preserved for backward compatibility
        }
    except Exception as e:
        # L-512 A2: told apart, and the direct request's definite answer kept.
        outcome = tell(report, merge_routes(first_outcome, outcome_of_exception(e)), e)
        if outcome in NOT_A_BODY or outcome == UNREACHABLE:
            first_line = (str(e).splitlines() or [''])[0][:160]
            print(f"[JPL ANSWER] {object_id} on {date_obj}: {SAYS[outcome]} "
                  f"({type(e).__name__}: {first_line})", flush=True)
        else:
            print(f"Error fetching data for object {object_id} on {date_obj}: {e}", flush=True)
        return None

# ============================================================================
# CLOSE APPROACH EXTRAS: CAD Perigee Marker + Hyperbolic Osculating Orbit
# Capabilities B and C from the Apophis close approach infrastructure (March 2026).
# Called after plot_idealized_orbits when center is a major body (not Sun).
# ============================================================================

def _add_close_approach_extras(fig, selected_objects, objects, center_object_name,
                                 color_map, date_obj, settings, show_apsidal_markers,
                                 parent_window):
    """
    Add CAD perigee marker and hyperbolic osculating orbit for small body flybys.

    Called after plot_idealized_orbits for non-Sun center views.
    Handles Capability B (precision perigee marker) and Capability C (hyperbolic
    osculating orbit) from the Apophis close approach infrastructure.

    Parameters:
        fig:                    Plotly Figure object
        selected_objects:       List of selected object names (str)
        objects:                Full objects list (dicts)
        center_object_name:     Central body name e.g. 'Earth'
        color_map:              Color lookup function
        date_obj:               Plot start date (datetime)
        settings:               Settings dict (needs 'days_to_plot', 'start_date', 'end_date')
        show_apsidal_markers:   Bool -- only run if True
        parent_window:          Tkinter root window for dialogs
    """
    if not show_apsidal_markers:
        return

    # Only run for major body centers (Earth, Mars, Jupiter, etc.)
    MAJOR_BODY_CENTERS = {'Earth', 'Mars', 'Venus', 'Mercury', 'Jupiter',
                          'Saturn', 'Uranus', 'Neptune', 'Moon'}
    if center_object_name not in MAJOR_BODY_CENTERS:
        return

    # Determine plot date range for close approach window check
    from datetime import timedelta
    days_to_plot = settings.get('days_to_plot', 365)
    start_date = date_obj
    end_date = date_obj + timedelta(days=days_to_plot)

    # Center body -> Horizons ID mapping
    CENTER_TO_HORIZONS_ID = {
        'Earth':   '399',
        'Mars':    '499',
        'Jupiter': '599',
        'Saturn':  '699',
        'Uranus':  '799',
        'Neptune': '899',
        'Venus':   '299',
        'Mercury': '199',
        'Moon':    '301',
    }

    for obj_name in selected_objects:
        # Find object metadata
        obj_info = next((o for o in objects if o['name'] == obj_name), None)
        if obj_info is None:
            continue

        # Only process smallbody objects (asteroids, comets, not planets/moons)
    #    if obj_info.get('id_type') not in ('smallbody',):
        # 'designation' since 2026-10-24: C/2025 K1 is asked as DES=1004075;
        # and keeps its hyperbolic osculating orbit (L-470).
        if obj_info.get('id_type') not in ('smallbody', 'id', 'designation'):
            continue
        # L-512 and L-539, 2026-11-22: a Lagrange point has no close
        # approaches to ask for. Its id_type is 'id', so it passed the line
        # above, and JPL's close-approach service was asked by the point's
        # number, which names an asteroid there: des=3011 is the asteroid
        # 3011, not Earth-Moon L1. It answered no approaches on 2026-11-22
        # (and for 31, Earth-Sun L1). Its position is still asked, and
        # answers. There is no skip list here, so the kind is the test.
        if obj_info.get('object_type') == 'lagrange_point':
            continue

        designation = obj_info.get('id', obj_name)
        best_approach = None   # will be set by Capability B if found; passed to Capability C

        print(f"\n[CloseApp] Checking close approach for {obj_name} near {center_object_name}", flush=True)
        print(f"  Designation: {designation} | Date range: {start_date.date()} to {end_date.date()}", flush=True)

        # ---- Capability B: CAD Perigee Marker --------------------------------
        try:
            from close_approach_data import (get_approach_within_date_range,
                                              add_cad_perigee_marker,
                                              fetch_position_at_approach)

            approaches_in_window = get_approach_within_date_range(
                designation=designation,
                body=center_object_name,
                start_date=start_date,
                end_date=end_date,
            )

            if approaches_in_window:
                # Use the closest approach in the window
                best = min(approaches_in_window, key=lambda a: a['dist_au'])
                best_approach = best   # pass to Capability C for correct perigee epoch
                print(f"  [CAD] Close approach found: {best['date']} | "
                      f"{best['dist_km']:,.1f} km | {best['v_rel_kms']:.3f} km/s", flush=True)

                # Fetch precise position from Horizons at the CAD perigee epoch
                center_id_num = CENTER_TO_HORIZONS_ID.get(center_object_name, '399')
                position = fetch_position_at_approach(
                    approach=best,
                    designation=designation,
                    center_body_id=center_id_num,
                    id_type='smallbody',
                )

                if position:
                    add_cad_perigee_marker(
                        fig=fig,
                        approach=best,
                        position=position,
                        body=center_object_name,
                        obj_name=obj_name,
                        color_map=color_map,
                    )
                else:
                    print(f"  [CAD] Could not fetch Horizons position for marker -- skipping", flush=True)
            else:
                print(f"  [CAD] No close approach in plotted window for {obj_name}", flush=True)

        except Exception as e:
            print(f"  [CAD] Error in CAD perigee marker for {obj_name}: {e}", flush=True)
            import traceback
            traceback.print_exc()

        # ---- Capability C-pre: Spacecraft encounter epoch fallback -----------
        # CAD API returns 400 for spacecraft (no close-approach database entry).
        # If best_approach is still None and the object is a spacecraft with a
        # 'horizons' encounter for the current center body, derive the closest
        # approach time from Horizons trajectory data and synthesize an approach
        # dict (with 'jd' key) so Capability C uses the correct osculating epoch.
        if best_approach is None and obj_info.get('id_type') == 'id':
            try:
                from spacecraft_encounters import (
                    get_encounters_for_spacecraft, resolve_encounter_time
                )
                from astropy.time import Time as AstroTime

                sc_encounters = get_encounters_for_spacecraft(obj_name)
                # Find a 'horizons' encounter whose target matches the current center body
                horizons_enc = next(
                    (e for e in sc_encounters
                     if e.get('date_source') == 'horizons'
                     and e.get('target') == center_object_name),
                    None
                )
                if horizons_enc is not None:
                    sc_id = str(obj_info.get('id', ''))
                    obj_start, obj_end = path_drawing.entry_span(obj_info)   # L-476: a planned entry's span is its plan's
                    if sc_id and obj_start and obj_end:
                        resolved = resolve_encounter_time(
                            enc=horizons_enc,
                            sc_id=sc_id,
                            obj_start_date=obj_start,
                            obj_end_date=obj_end,
                            objects=objects,
                        )
                        if resolved:
                            # Convert date string to JD for the approach['jd'] key
                            # that plot_hyperbolic_osculating_orbit expects
                            from datetime import datetime as _dt
                            resolved_dt = _dt.strptime(resolved['date'], '%Y-%m-%d %H:%M:%S')
                            resolved_jd = AstroTime(resolved_dt).jd
                            best_approach = {
                                'jd':      resolved_jd,
                                'dist_au': resolved['dist_au'],
                                'dist_km': resolved['dist_km'],
                                'date':    resolved['date'],
                            }
                            print(f"  [HypOsc] Using spacecraft encounter epoch for {obj_name}: "
                                  f"{resolved['date']} (JD {resolved_jd:.5f}), "
                                  f"q={resolved['dist_km']:,.0f} km", flush=True)
                        else:
                            print(f"  [HypOsc] resolve_encounter_time returned None for {obj_name} -- "
                                  f"falling back to GUI epoch", flush=True)
            except Exception as e:
                print(f"  [HypOsc] Spacecraft encounter epoch fallback failed for {obj_name}: {e}",
                      flush=True)

        # ---- Capability C: Hyperbolic Osculating Orbit -----------------------
        # Only attempt if apsidal markers are on (same checkbox controls both)
        try:
            from idealized_orbits import plot_hyperbolic_osculating_orbit
            fig = plot_hyperbolic_osculating_orbit(
                fig=fig,
                obj_name=obj_name,
                obj_info=obj_info,
                center_id=center_object_name,
                color_map=color_map,
                date=date_obj,
                show_apsidal_markers=show_apsidal_markers,
                parent_window=parent_window,
                approach=best_approach,
            )
        except Exception as e:
            print(f"  [HypOsc] Error plotting hyperbolic osculating for {obj_name}: {e}", flush=True)
            import traceback
            traceback.print_exc()


# ============================================================================
# PERIHELION OSCULATING ORBIT: Sun-centered osculating conic at Tp
# Capability D from the close approach infrastructure (March 2026).
# Called after plot_idealized_orbits when center is Sun and apsidal markers on.
# ============================================================================

def _is_comet(obj_info):
    """
    Detect comets by Horizons ID pattern.
    
    Returns True for:
      - C/ designated comets (C/2025 N1, C/2023 A3, etc.)
      - Interstellar objects (1I/Oumuamua, 2I/Borisov, 3I/ATLAS)
      - Numeric record numbers for periodic comets (Halley = 90000030)
      - A/ designated objects (A/2017 U1 = 1I/Oumuamua's original ID)
    """
    obj_id = obj_info.get('id', '')
    name = obj_info.get('name', '')
    
    # C/ designation (most comets)
    if obj_id.startswith('C/'):
        return True
    
    # A/ designation (interstellar objects before reclassification)
    if obj_id.startswith('A/'):
        return True

    # A comet asked by JPL's permanent number, whose name is its
    # designation: C/2025 K1, id '1004075', since 2026-10-24 (L-470)
    if name.startswith('C/'):
        return True
    
    # Interstellar objects by name pattern (1I/, 2I/, 3I/, etc.)
    if len(name) >= 3 and name[0].isdigit() and name[1:3] == 'I/':
        return True
    
    # Numeric record numbers for periodic comets (90000000+)
    # Halley = 90000030, Encke = 90000091, etc.
    if obj_id.isdigit() and len(obj_id) >= 8:
        try:
            if int(obj_id) >= 90000000:
                return True
        except ValueError:
            pass
    
    return False


def _add_perihelion_osculating_orbit(fig, selected_objects, objects, color_map,
                                      date_obj, show_apsidal_markers, parent_window):
    """
    Add perihelion osculating orbit arcs for comets in Sun-centered views.

    Capability D: Sun-centered counterpart to Capabilities B/C.
    Called after plot_idealized_orbits when center is Sun.

    For each selected comet: resolves Tp (perihelion time), fetches osculating
    elements at that epoch centered on the Sun, and plots the instantaneous
    Keplerian conic (hyperbola for e>1, ellipse for e<=1) as a white dotted arc.

    Parameters:
        fig:                    Plotly Figure object
        selected_objects:       List of selected object names (str)
        objects:                Full objects list (dicts)
        color_map:              Color lookup function
        date_obj:               Plot start date (datetime)
        show_apsidal_markers:   Bool -- only run if True
        parent_window:          Tkinter root window for dialogs
    """
    if not show_apsidal_markers:
        return

    for obj_name in selected_objects:
        # Find object metadata
        obj_info = next((o for o in objects if o['name'] == obj_name), None)
        if obj_info is None:
            continue

        # Only process smallbody objects
    #    if obj_info.get('id_type') not in ('smallbody',):
        # 'designation' since 2026-10-24, for C/2025 K1 (L-470).
        if obj_info.get('id_type') not in ('smallbody', 'id', 'designation'):
            continue

        # Only process comets (detected by ID pattern)
        if not _is_comet(obj_info):
            continue

        print(f"\n[PeriOsc] Processing comet {obj_name} for perihelion osculating orbit", flush=True)

        try:
            from idealized_orbits import plot_perihelion_osculating_orbit
            fig = plot_perihelion_osculating_orbit(
                fig=fig,
                obj_name=obj_name,
                obj_info=obj_info,
                color_map=color_map,
                date=date_obj,
                show_apsidal_markers=show_apsidal_markers,
                parent_window=parent_window,
            )
        except Exception as e:
            print(f"  [PeriOsc] Error plotting perihelion osculating for {obj_name}: {e}", flush=True)
            import traceback
            traceback.print_exc()


# ============================================================================
# SPACECRAFT ENCOUNTER MARKERS: Pairwise encounter detection
# Step 4 of spacecraft encounter infrastructure (March 2026).
# Called alongside _add_close_approach_extras and _add_perihelion_osculating_orbit.
#
# Detects when a spacecraft trajectory passes near a non-center target body
# that is ALSO selected in the scene (Mode 2 from the handoff).
#
# Mode 1 (spacecraft -> center body) is already handled by add_closest_approach_marker
# which fires on the trajectory positions_dict (already center-relative).
# This function handles Mode 2 (spacecraft -> non-center target, both heliocentric).
# ============================================================================

def _add_spacecraft_encounter_markers(fig, selected_objects, objects, dates_lists,
                                        center_object_name, center_id, color_map,
                                        show_closest_approach, positions_cache=None):
    """
    Add tagged encounter markers for spacecraft missions.

    Replaces the original pairwise computation approach (which failed due to
    date grid mismatches between spacecraft and target). Now delegates to
    spacecraft_encounters.py which uses authoritative tagged encounter data
    from NASA/JPL mission documentation.

    Same signature as the original for drop-in replacement at both Pipeline
    call sites.
    """
    try:
        from spacecraft_encounters import add_tagged_encounter_markers
        add_tagged_encounter_markers(
            fig=fig,
            selected_objects=selected_objects,
            objects=objects,
            dates_lists=dates_lists,
            center_object_name=center_object_name,
            center_id=center_id,
            color_map=color_map,
            show_closest_approach=show_closest_approach,
            positions_cache=positions_cache,
        )
    except ImportError:
        print("[ENCOUNTER] spacecraft_encounters.py not found -- skipping tagged markers", flush=True)
    except Exception as e:
        print(f"[ENCOUNTER] Error adding tagged encounter markers: {e}", flush=True)


def calculate_analytical_position(obj_name, date_obj, center_id='Sun'):
    """
    Calculate position from analytical orbital elements when Horizons is unavailable.
    
    Uses the mean anomaly (MA) at epoch to propagate the position to any date.
    This is the fallback for newly discovered objects not yet in JPL Horizons.
    
    Parameters:
        obj_name: Name of the object (must be in planetary_params with 'MA')
        date_obj: datetime object for the desired position
        center_id: Center body (only 'Sun' supported for heliocentric objects)
        
    Returns:
        dict with x, y, z, range, velocity fields, or None if calculation fails
    """
    from apsidal_markers import calculate_keplerian_position
    from idealized_orbits import rotate_points
    
    if obj_name not in planetary_params:
        print(f"[ANALYTICAL POS] {obj_name} not in planetary_params", flush=True)
        return None
    
    params = planetary_params[obj_name]
    
    # Check for required elements including MA
    if 'MA' not in params:
        print(f"[ANALYTICAL POS] {obj_name} missing MA (mean anomaly) - cannot calculate position", flush=True)
        return None
    
    if 'epoch' not in params:
        print(f"[ANALYTICAL POS] {obj_name} missing epoch - cannot calculate position", flush=True)
        return None
    
    try:
        # Use the Keplerian position calculator from apsidal_markers
        position = calculate_keplerian_position(params, date_obj, rotate_points)
        
        if position is None:
            return None
        
        # Build return dict matching fetch_position() format
        x, y, z = position['x'], position['y'], position['z']
        distance = position['distance']
        
        # Calculate approximate velocity from orbital elements
        # v = sqrt(GM * (2/r - 1/a)) for vis-viva equation
        # Using GM_sun in AU^3/day^2 units
        a = params.get('a', 1.0)
        GM_sun_au3_day2 = 2.959122e-4  # GM in AU^3/day^2
        if a > 0 and distance > 0:
            v_au_day = np.sqrt(GM_sun_au3_day2 * (2/distance - 1/a))
            v_km_s = v_au_day * KM_PER_AU / 86400.0
        else:
            v_km_s = 0
        
        result = {
            'x': x,
            'y': y,
            'z': z,
            'range': distance,
            'range_rate': None,  # Not calculated
            'vx': None,  # Direction unknown without more computation
            'vy': None,
            'vz': None,
            'velocity': v_km_s,
            'distance_km': distance * KM_PER_AU,
            'distance_lm': distance * LIGHT_MINUTES_PER_AU,
            'distance_lh': (distance * LIGHT_MINUTES_PER_AU) / 60,
            'mission_info': f"Position calculated from analytical elements (Epoch: {params.get('epoch')})",
            'calculated_orbital_period': {'years': np.sqrt(a**3), 'days': np.sqrt(a**3) * 365.25} if a > 0 else None,
            'analytical_position': True,  # Flag this as analytical
            'calculation_details': position.get('calculation_details', '')
        }
        
        print(f"[ANALYTICAL POS] {obj_name}: x={x:.6f}, y={y:.6f}, z={z:.6f} AU (r={distance:.3f} AU)", flush=True)
        return result
        
    except Exception as e:
        print(f"[ANALYTICAL POS] Error calculating position for {obj_name}: {e}", flush=True)
        import traceback
        traceback.print_exc()
        return None

def fetch_radec_for_hover(object_id, date_obj, id_type=None):
    """
    Fetch RA/Dec and uncertainties for hover text, and the distance from
    Earth (L-401: a spacecraft's data-sheet uncertainty is an angle seen
    from Earth, converted at this distance; quantity 20, same query).
    
    Returns:
        tuple: (ra_deg, dec_deg, ra_3sigma, dec_3sigma, earth_distance_au)
    """
    try:
        if object_id == '399':  # Earth doesn't have Earth-centered coordinates
            return None, None, None, None, None
            
        times = Time([date_obj])
        epochs = times.jd.tolist()
        
        # Get Earth-centered ephemerides for apparent RA/Dec
        earth_obj = Horizons(id=object_id, id_type=id_type, location='@399', epochs=epochs)
        
        # Request ephemerides with extra precision columns
        # The quantities parameter requests specific columns including uncertainties
        try:
            ephemerides = earth_obj.ephemerides(quantities='1,2,20,36,37', cache=HORIZONS_CACHE)
            # 1 and 2 = RA/DEC, 36 and 37 = JPL's 3-sigma sky-position
            # uncertainties (as before); 20 = the distance from the observer,
            # astroquery's 'delta' in AU (L-401)
        except:
            # Fallback to basic ephemerides if enhanced request fails
            ephemerides = earth_obj.ephemerides(cache=HORIZONS_CACHE)
        
        if len(ephemerides) == 0:
            return None, None, None, None, None
            
        # Look for apparent coordinates
        ra_deg = None
        dec_deg = None
        ra_3sigma = None
        dec_3sigma = None
        
        if 'RA_app' in ephemerides.colnames:
            ra_deg = float(ephemerides['RA_app'][0])
        elif 'RA' in ephemerides.colnames:
            ra_deg = float(ephemerides['RA'][0])
            
        if 'DEC_app' in ephemerides.colnames:
            dec_deg = float(ephemerides['DEC_app'][0])
        elif 'DEC' in ephemerides.colnames:
            dec_deg = float(ephemerides['DEC'][0])
        
        # Extract uncertainties if available
        if 'RA_3sigma' in ephemerides.colnames:
            try:
                val = ephemerides['RA_3sigma'][0]
                # Check if it's 'n.a.' or similar non-numeric value
                if val != 'n.a.' and val is not None:
                    ra_3sigma = float(val)
            except:
                ra_3sigma = None
        
        if 'DEC_3sigma' in ephemerides.colnames:
            try:
                val = ephemerides['DEC_3sigma'][0]
                if val != 'n.a.' and val is not None:
                    dec_3sigma = float(val)
            except:
                dec_3sigma = None
            
        earth_distance_au = None
        if 'delta' in ephemerides.colnames:
            try:
                earth_distance_au = float(ephemerides['delta'][0])
            except Exception:
                earth_distance_au = None

        return ra_deg, dec_deg, ra_3sigma, dec_3sigma, earth_distance_au
        
    except Exception as e:
        print(f"Could not fetch RA/Dec for {object_id}: {e}", flush=True)
        return None, None, None, None, None
    

def add_celestial_object(fig, obj_data, name, color, symbol='circle', marker_size=DEFAULT_MARKER_SIZE, 
                         hover_data="Full Object Info", center_object_name=None,
                         params=None, show_legend=True):
    # (2a) params: orbital-parameter dict for hover formatting. Pass the
    # pipeline's active_planetary_params (osculating elements fetched at plot
    # time) where available; defaults to the module-level planetary_params
    # (mean/static elements) for backward compatibility.
    # show_legend: legend visibility (transparent center bodies pass False).
    
    # Skip if there's no data
    if obj_data is None or obj_data['x'] is None:
        return

    # Get the object's ID for RA/Dec fetching
    obj_info = next((obj for obj in objects if obj['name'] == name), None)

    if obj_info:
        # IMPORTANT: Add object_type to obj_data so it's available for precision calculation
        if 'object_type' not in obj_data:
            obj_data['object_type'] = obj_info.get('object_type', 'unknown')
        
        if hover_data == "Full Object Info":

            # Fetch RA/Dec and uncertainties - NOW RECEIVING 4 VALUES
            # L-476 (2026-11-06): asked for the day the marker shows, so an
            # ended mission's sky position and distance from Earth are its
            # last day's, as its marker is (path_drawing.marker_moment).
            ra_deg, dec_deg, ra_3sigma, dec_3sigma, earth_distance_au = fetch_radec_for_hover(
                obj_info['id'], 
                path_drawing.marker_moment(obj_info, get_date_from_gui())[0], 
                obj_info.get('id_type')
            )
            if earth_distance_au is not None:
                obj_data['earth_distance_au'] = earth_distance_au   # L-401
            
            if ra_deg is not None and dec_deg is not None:
                # Add RA/Dec and uncertainties to obj_data for hover text formatting
                obj_data['ra'] = ra_deg
                obj_data['dec'] = dec_deg
                obj_data['ra_3sigma'] = ra_3sigma  # Add uncertainties
                obj_data['dec_3sigma'] = dec_3sigma

    # Use the consolidated function for hover text
    full_hover_text, minimal_hover_text, satellite_note = format_detailed_hover_text(
        obj_data, 
        name, 
        center_object_name,
        objects,
        params if params is not None else planetary_params,
        parent_planets,
        CENTER_BODY_RADII,
        KM_PER_AU,
        LIGHT_MINUTES_PER_AU,
        KNOWN_ORBITAL_PERIODS
    )
    
    # Add satellite note if present
    if satellite_note:
        full_hover_text += satellite_note
    
    print(f"Full hover text: {full_hover_text}", flush=True)
    print(f"Minimal hover text: {minimal_hover_text}", flush=True)

    fig.add_trace(
        go.Scatter3d(
            x=[obj_data['x']],
            y=[obj_data['y']],
            z=[obj_data['z']],
            mode='markers',
            marker=dict(
                symbol=symbol,
                color=color,
                size=marker_size
            ),
            name=name,
            text=[full_hover_text],  # Important: Wrap in list
            customdata=[minimal_hover_text],  # Important: Wrap in list
            hovertemplate='%{text}<extra></extra>',
            showlegend=show_legend
        )
    )

# =============================================================================
# Scene-assembly helpers (21/51 Phase 2, June 2026)
# One implementation for the stages plot_objects() and animate_objects()
# previously duplicated. Static-pipeline behavior is the reference; the
# animate call sites pass their own position sources (frame-1 entries).
# =============================================================================

def get_planet_shell_vars_map():
    """(2d) Single source for the planet -> shell-vars mapping.

    Replaces three per-pipeline copies (planet_shells_config and
    planet_shell_vars in plot_objects; animation_shell_config in
    animate_objects). Add new shelled bodies HERE, once.

    Module updated: June 2026 with Anthropic's Claude Fable 5
    """
    return {
        'Mercury': mercury_shell_vars,
        'Venus': venus_shell_vars,
        'Earth': earth_shell_vars,
        'Moon': moon_shell_vars,
        'Mars': mars_shell_vars,
        'Jupiter': jupiter_shell_vars,
        'Saturn': saturn_shell_vars,
        'Uranus': uranus_shell_vars,
        'Neptune': neptune_shell_vars,
        'Pluto': pluto_shell_vars,
        'Eris': eris_shell_vars,
        'Planet 9': planet9_shell_vars
        # Add more planets here as shell systems are developed
    }


def resolve_shell_sun_position(center_object_name, sun_entry, plot_date, center_id):
    """(2b) Resolve the Sun position used to orient magnetosphere/bow-shock
    shells (D2 sun_position threading). One producer for both pipelines.

    Parameters:
        center_object_name (str): the plot's center body
        sun_entry (dict|None): the Sun's position entry ({'x','y','z'} in AU)
            from the caller's position source -- plot_objects passes
            positions.get('Sun'); animate_objects passes the FRAME-1 entry of
            positions_over_time['Sun']. None or an entry without 'x' falls
            through to a Horizons fetch.
        plot_date (datetime): date for the fallback fetch (static: plot date;
            animate: dates_list[0])
        center_id: Horizons center for the fallback fetch

    Returns:
        (x, y, z) tuple in AU. (0,0,0) when the center IS the Sun
        (heliocentric: shells orient from origin) or when every source
        fails (fallback: no rotation).
    """
    if center_object_name == 'Sun':
        return (0, 0, 0)
    if sun_entry is not None and 'x' in sun_entry:
        return (sun_entry['x'], sun_entry['y'], sun_entry['z'])
    # Sun not in the caller's position source (checkbox off) -- fetch it
    _sun_fetch = fetch_position('10', plot_date, center_id=center_id)
    if _sun_fetch and 'x' in _sun_fetch:
        return (_sun_fetch['x'], _sun_fetch['y'], _sun_fetch['z'])
    return (0, 0, 0)  # Fallback: no rotation


def add_center_body_marker(fig, center_object_name, params=None):
    """(2a) Canonical center-body marker -- the ONE mechanism, both pipelines.

    Routes through add_celestial_object (full format_detailed_hover_text
    hover, RA/Dec fetch, CENTER_MARKER_SIZE), identical to how the static
    object loop renders the center. Transparent center colors (barycenters)
    suppress the legend entry, preserving the old explicit-block behavior.

    History: the center marker used to have TWO mechanisms in plot_objects
    (object loop + an explicit block -> ledger N3 double marker) and ONE in
    animate_objects (explicit block only, guarded by center_shells_added ->
    no marker at all with shells on, observation O6a; bare hover, O5).
    plot_objects keeps its object-loop call; animate_objects calls this.

    Parameters:
        params (dict|None): orbital params for hover -- pass the pipeline's
            active_planetary_params (osculating); None falls back to the
            module-level planetary_params inside add_celestial_object.
    """
    center_object_info = next(
        (obj for obj in objects if obj['name'] == center_object_name), None)
    if center_object_info is None:
        return
    is_transparent = 'rgba(0,0,0,0)' in str(center_object_info['color']).replace(' ', '')
    add_celestial_object(
        fig,
        {'x': 0, 'y': 0, 'z': 0},
        center_object_name,
        center_object_info['color'],
        center_object_info['symbol'],
        marker_size=CENTER_MARKER_SIZE,
        center_object_name=center_object_name,
        params=params,
        show_legend=not is_transparent,
    )


def _auto_center_half_range(fig, body_name):
    """Half-width of the Auto cube for a center body, in AU (0.0 if unknown).

    L-385, 2026-10-19: the cube is the farthest shell drawn plus 20
    percent (Tony, 2026-10-18), read from fig._body_shell_reach_au, which
    the shell dispatch records; the rotation axis and dipole cone are
    drawn to end inside it. auto_cube_half_width() holds the rule. The
    D4 history below is kept for the record.

    Tony's ruling, 2026-09-23: Auto scale shows every rendered feature.
    Until then Auto sized the cube to twice the outermost SPHERE shell
    only, so anything drawn past it -- a rotation axis three body radii
    long, a dipole cone, a magnetotail -- ran out of the cube, and Plotly
    does not draw what falls outside the axis ranges. The hover markers at
    the axis and cone tips disappeared with them (Earth with only its crust
    shown: cube 0.000085 AU, tips at about 0.000117 AU).

    Now the cube is the larger of two sizes. Twice the outermost sphere
    shell, as before, so nothing that fitted gets smaller. And 1.2 times
    the farthest vertex of every feature the shell dispatch drew for this
    body, which create_celestial_body_visualization records in
    fig._body_feature_extent_au; 1.2 is Fly To's own margin. The Sun
    direction indicator is not counted: it only points, and it is clamped
    to whatever cube it is drawn in. Both factors are rendering settings:
    they set how much empty space frames the drawing, not where anything
    is.
    """
    reaches = getattr(fig, '_body_shell_reach_au', None) or {}
    extents = getattr(fig, '_body_feature_extent_au', None) or {}
    return auto_cube_half_width(reaches.get(body_name, 0.0),
                                extents.get(body_name, 0.0))


def add_center_body_shells(fig, center_object_name, sun_shell_vars_map,
                           planet_shell_vars_map, sun_position,
                           scale_value, axis_range, log_prefix='',
                           skip_elements=None, animate=False):
    """(2c) Center-body shell dispatch -- one implementation, both pipelines.

    Sun center: unified dispatch (create_celestial_body_visualization) plus
    the standalone asteroid-belt geometry. Planet center: the same unified
    dispatch, called directly (the create_planet_visualization wrapper was
    retired June 2026, Phase 2.5)
    with the threaded sun_position. Either branch applies the shell
    auto-scale when scale_value == 'Auto' (live in the static pipeline; the
    animate pipeline currently recomputes axis_range downstream and ignores
    the returned value -- pre-existing behavior, see ledger).

    Parameters:
        sun_shell_vars_map (dict): the Sun shell tk.IntVars
        planet_shell_vars_map (dict): from get_planet_shell_vars_map()
        sun_position (tuple): from resolve_shell_sun_position()
        scale_value (str): scale_var.get() -- 'Auto' enables shell auto-scale
        axis_range: current axis range (may be None in the animate pipeline,
            where the return value is unused)
        log_prefix (str): console tag for shell-add messages; '' silences
            (static), '[ANIMATION] ' matches the animate console protocol

    Returns:
        (fig, center_shells_added, axis_range)
    """
    center_shells_added = False

    if center_object_name == 'Sun' and any(var.get() == 1 for var in sun_shell_vars_map.values()):
        # L-385 (2026-10-19): the asteroid belts are built first, so their
        # reach counts as a shell drawn -- for the opening view and for the
        # Sun's axis length -- and added after the dispatch, as before.
        # Until now a belt alone opened at the Sun's axis, 0.29 AU, inside
        # the main belt's 2 AU.
        _belt_traces = []
        for _belt_key, _belt_fn in (
                ('main_belt', lambda: create_main_asteroid_belt()),
                ('hildas', lambda: create_hilda_group()),
                ('trojans_greeks', lambda: create_jupiter_trojans_greeks(jupiter_angle=0)),
                ('trojans_trojans', lambda: create_jupiter_trojans_trojans(jupiter_angle=0))):
            if sun_shell_vars_map.get(_belt_key) and sun_shell_vars_map[_belt_key].get() == 1:
                _belt_traces.extend(_belt_fn())
        from shared_utilities import traces_extent_from_center
        _belt_reach = traces_extent_from_center(_belt_traces, (0, 0, 0))
        fig = create_celestial_body_visualization(
            fig, 'Sun', sun_shell_vars_map,
            center_position=(0, 0, 0),
            object_type='Sun',
            center_object='Sun',
            skip_elements=skip_elements,
            animate=animate,
            extra_shell_reach_au=_belt_reach,
            # (Phase 4, O12) Clamp input for the indicator. Auto passes
            # None: the Auto range is widened to 2x shell extent AFTER
            # this dispatch runs, so clamping against the incoming
            # (pre-widening) range would over-clamp; with the widened
            # range the 1.15x-shell arrow always fits. Manual ranges are
            # final, so they clamp.
            axis_range=(None if scale_value == 'Auto' else axis_range),
        )
        center_shells_added = True
        # Auto-scale the cube to fit every rendered feature (same as the
        # planet path). L-322 Stage D, patch D4: was 2x the outermost
        # sphere shell only.
        # L-385 (2026-10-19): the larger of the shells and the orbits
        # already in axis_range, so a plotted planet stays in view.
        if scale_value == 'Auto':
            shell_r = _auto_center_half_range(fig, 'Sun')
            if shell_r > 0:
                if axis_range is not None:
                    shell_r = max(shell_r, abs(axis_range[1]))
                axis_range = [-shell_r, shell_r]
        # Asteroid belts: standalone geometry, not part of unified shell
        # dispatch; built above (L-385), added here in the same order.
        for t in _belt_traces:
            fig.add_trace(t)
        if log_prefix:
            print(f"{log_prefix}Added Sun shells ({len(fig.data)} static traces)", flush=True)

    elif center_object_name in planet_shell_vars_map:
        shell_vars = planet_shell_vars_map[center_object_name]
        if any(var.get() == 1 for var in shell_vars.values()):
            # (2.5) Unified dispatch direct (center body: center_object ==
            # body by construction -- identical to the retired wrapper).
            fig = create_celestial_body_visualization(
                fig, center_object_name, shell_vars,
                center_position=(0, 0, 0),
                sun_position=sun_position,
                object_type=center_object_name,
                center_object=center_object_name,
                skip_elements=skip_elements,
                animate=animate,
                # (Phase 4, O12) Same Auto-vs-Manual clamp rule as the
                # Sun branch above.
                axis_range=(None if scale_value == 'Auto' else axis_range),
            )
            center_shells_added = True
            if log_prefix:
                print(f"{log_prefix}Added {center_object_name} shells ({len(fig.data)} static traces)", flush=True)
            # Auto-scale the cube to fit every rendered feature for
            # migrated bodies. L-322 Stage D, patch D4: was 2x the
            # outermost sphere shell only, which cut off Earth's axis and
            # dipole cone with their hover markers.
            if scale_value == 'Auto':
                shell_r = _auto_center_half_range(fig, center_object_name)
                if shell_r > 0:
                    # L-385: the larger of the shells and the orbits.
                    if axis_range is not None:
                        shell_r = max(shell_r, abs(axis_range[1]))
                    axis_range = [-shell_r, shell_r]

    return fig, center_shells_added, axis_range


# =============================================================================
# Per-frame element engine (21/51 Phase 3 Session B, June 2026)
# Rebuild-as-universal: at each animation frame, call the SAME builders the
# static dispatch uses, at the body's current position. One mechanism, no
# translate path. Design authority: ANIMATION_ENGINE_DESIGN_v1.md.
# First customers: rotation axis, dipole cone, sun direction indicator.
# =============================================================================

import importlib as _importlib

# Per-frame sun-direction indicator radius: mirrors the unified dispatch's
# fallback (100x body radius) since non-center bodies render no shells whose
# outermost radius could size it.
PERFRAME_INDICATOR_RADIUS_FACTOR = 100.0


def _parse_osc_epoch(epoch_str):
    """(Phase 4 rider) Parse an osculating-elements epoch string. Horizons
    epochs arrive as '2026-06-10 12:32 osc.', '2026-01-10', or with
    seconds; the previous per-site chains lacked '%Y-%m-%d %H:%M', so
    HH:MM epochs fell through -- to a console error in apsidal_markers
    and, worse, to a SILENT J2000 fallback at four sites in this file (a
    wrong-position failure, not just noise). Returns datetime or None;
    callers print a loud note before applying any fallback.
    """
    _s = str(epoch_str).replace(' osc.', '').strip()
    for _fmt in ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M', '%Y-%m-%d'):
        try:
            return datetime.strptime(_s, _fmt)
        except ValueError:
            continue
    return None


# (Phase 4, ADDENDUM decision 3) Coordinate rounding at the engine
# chokepoint. Frame payloads are coordinate text: rounding x/y/z to 7
# decimals in AU (~15 km -- invisible at magnetosphere scale at any
# heliocentric distance) roughly halves the serialized bytes of every
# per-frame element. Measured June 12, 2026: Earth magnetosphere FULL
# 133->68 KB/frame; Jupiter FULL 79->43; Mercury sodium tail 46->31.
# DECIMAL places (not significant digits) are the scale-safe form: local
# geometry keeps the same absolute resolution at 19 AU as at 1 AU.
# Applied inside build_perframe_traces, so allocation, the max-probe, and
# every rebuild all see -- and the 150 KB/frame guardrail budgets --
# rounded bytes. Full-resolution geometry plus this rounding fits the
# per-body budget, which is why no density reduction ships with Phase 4.
PERFRAME_COORD_DECIMALS = 7


def _round_perframe_coords(traces):
    """Round per-frame trace coordinates in place (x/y/z and cone u/v/w
    when present). Integer mesh indices (i/j/k), text, and customdata are
    untouched. All-non-finite arrays (invisible dummy slots, x=[None])
    are skipped so dummies keep their exact None payload; None gap
    separators inside real line traces serialize as null either way."""
    for _t in traces:
        for _attr in ('x', 'y', 'z', 'u', 'v', 'w'):
            _val = getattr(_t, _attr, None)
            if _val is None or len(_val) == 0:
                continue
            try:
                _arr = np.asarray(_val, dtype=float)
            except (TypeError, ValueError):
                continue
            if not np.isfinite(_arr).any():
                continue
            setattr(_t, _attr, np.round(_arr, PERFRAME_COORD_DECIMALS))
    return traces


def _perframe_optin_active(entry):
    """(Phase 4) Entries tagged per_frame_opt_in (magnetospheres) animate
    only when the global 'Animate magnetospheres' checkbox is on; entries
    without the tag ride their existing triggers unchanged. Consumed by
    get_center_engine_elements, collect_perframe_elements, and the
    static-only legend placeholders -- all three per_frame consumers gate
    identically or they diverge (the parallel-pipeline lesson)."""
    if not (isinstance(entry, dict) and entry.get('per_frame_opt_in')):
        return True
    try:
        return animate_magnetospheres_var.get() == 1
    except Exception:
        return False


def _animate_axis_range_hint(center_object_name, center_shell_range=None):
    """(Phase 4, O12) The animation's axis range, computed from the same
    inputs the downstream computation uses (a pure function of GUI state
    and selections), so the sun-direction indicator can be clamped to the
    visible cube at allocation time -- the animate pipeline otherwise
    derives its range from ORBITAL extent, which can be smaller than the
    indicator's shell-scaled length (the O12 clip). None on any failure;
    the clamp is then simply skipped.

    L-385 (2026-10-19): the hint is the view the animation will open on,
    the larger of the orbits and the center body's shells
    (center_shell_range, from add_center_body_shells), so the arrow is
    clamped inside the view that is actually drawn. With nothing orbiting
    it was the 1 AU default, which let the arrow run past a shells-only
    view."""
    try:
        _orbit = get_animation_axis_range(scale_var, custom_scale_entry,
                                          objects, planetary_params,
                                          parent_planets, center_object_name,
                                          none_if_empty=True)
        if center_shell_range is not None:
            _half = abs(center_shell_range[1])
            if _orbit is not None:
                _half = max(_half, abs(_orbit[1]))
            return [-_half, _half]
        return _orbit if _orbit is not None else [-1, 1]
    except Exception:
        return None


def get_center_engine_elements(center_object_name):
    """(C6d fix) The set of CENTER-body element names the per-frame engine
    owns in animations -- the single source of truth consumed by BOTH the
    center dispatch (as skip_elements, so it does not render them) and
    collect_perframe_elements (which adds the matching center_fixed specs).
    One producer, two consumers: the skip set and the engine's coverage
    cannot diverge.

    Rule: sun-direction-dependent elements only. A centered body sits at the
    origin, but the SUN moves around it across frames -- its sun-direction
    indicator and anti-sunward tails must track that motion; a frame-1
    freeze there is a physics lie (the C6d Mercury-centered finding).
    Inertial elements (rotation axis, dipole cone) stay with the static
    dispatch: their orientation does not change, so frozen is CORRECT.
    Returns an empty set for a Sun-centered view (the Sun never moves
    relative to itself; the indicator is suppressed there by design).
    """
    from shell_configs import CUSTOM_SHELLS
    elements = set()
    if center_object_name == 'Sun':
        return elements
    shell_vars = get_planet_shell_vars_map().get(center_object_name)
    if not shell_vars or not any(v.get() == 1 for v in shell_vars.values()):
        return elements
    prefix = center_object_name.lower().replace(' ', '_') + '_'
    customs = CUSTOM_SHELLS.get(center_object_name, {})
    for element, entry in customs.items():
        if not (isinstance(entry, dict) and entry.get('per_frame')
                and entry.get('needs_sun_position')):
            continue
        # (Phase 4) Opt-in gate: with 'Animate magnetospheres' off, the
        # center's magnetosphere stays with the static dispatch (frozen
        # at frame 1), so it must NOT enter the skip set.
        if not _perframe_optin_active(entry):
            continue
        own_var = shell_vars.get(prefix + element) or shell_vars.get(element)
        if own_var is not None and own_var.get() != 1:
            continue
        elements.add(element)
    if center_object_name in CENTER_BODY_RADII:
        elements.add('sun_direction_indicator')
    return elements


def _perframe_dummy_trace():
    """(C2 fix) An explicitly-invisible placeholder for an engine frame
    slot. EXPLICIT visible=False matters: Plotly applies frame traces as a
    merge, so omitted properties inherit the slot's prior state."""
    return go.Scatter3d(x=[None], y=[None], z=[None], mode='markers',
                        visible=False, showlegend=False,
                        hoverinfo='skip', name='')


def _normalize_perframe_visibility(traces):
    """(C2 fix) Ensure every trace written into a frame slot carries an
    EXPLICIT visible value. Builders omit 'visible' (= default True), but a
    frame MERGE onto a slot last occupied by a visible=False dummy would
    inherit False -- the C2b/C2c mechanism: tails and the indicator
    vanished exactly when variable counts reshuffled them into previously
    dummied slots. Builder-set values ('legendonly', False) are preserved;
    only unset becomes explicit True. In-place."""
    for t in traces:
        if t.visible is None:
            t.visible = True


def collect_perframe_elements(center_object_name, candidate_body_names,
                              center_shell_radius_au=None,
                              center_shell_range=None):
    """(Phase 3) Element specs for engine-animatable primitives.

    A (body, element) pair activates when: the body is NOT the animation
    center; the body's shells-checked trigger holds (any of its shell
    checkboxes on -- the same condition that fires the center dispatch,
    per the GO Decision-1 note); and the element is either a
    per_frame-tagged CUSTOM_SHELLS entry (rotation_axis, dipole_cone) or
    the sun-direction-indicator builtin.

    Returns a list of spec dicts:
        {'body', 'element', 'callable', 'needs_planet_name',
         'needs_sun_position', 'indicator_kwargs' (builtin only)}
    """
    from shell_configs import CUSTOM_SHELLS
    specs = []
    # (Phase 4, O12) One range hint for every indicator spec this call
    # produces -- the clamp input for create_sun_direction_indicator.
    _range_hint = _animate_axis_range_hint(center_object_name,
                                           center_shell_range)  # L-385
    planet_map = get_planet_shell_vars_map()
    for body in candidate_body_names:
        if body == center_object_name:
            continue
        # Shells-checked trigger (mirrors the center-dispatch condition)
        if body == 'Sun':
            shell_vars = sun_shell_vars
        else:
            shell_vars = planet_map.get(body)
        if not shell_vars or not any(v.get() == 1 for v in shell_vars.values()):
            continue
        customs = CUSTOM_SHELLS.get(body, {})
        _body_prefix = body.lower().replace(' ', '_') + '_'
        for element, entry in customs.items():
            if not (isinstance(entry, dict) and entry.get('per_frame')):
                continue
            # (Phase 4) Opt-in gate: magnetosphere-class entries animate
            # only when the global 'Animate magnetospheres' box is checked.
            if not _perframe_optin_active(entry):
                continue
            # (Session C) Checkbox-gated elements: if this element has its
            # own checkbox in the body's shell vars (e.g. Mercury sodium
            # tail), it animates only when THAT box is checked. Elements
            # without a matching checkbox (rotation axis, dipole cone) ride
            # the any-shell-checked trigger, mirroring the center dispatch.
            _own_var = shell_vars.get(_body_prefix + element) or shell_vars.get(element)
            if _own_var is not None and _own_var.get() != 1:
                continue
            mod_path, fn_name = entry['builder'].rsplit('.', 1)
            builder = getattr(_importlib.import_module(mod_path), fn_name)
            specs.append({
                'body': body,
                'element': element,
                'callable': builder,
                'needs_planet_name': bool(entry.get('needs_planet_name')),
                'needs_sun_position': bool(entry.get('needs_sun_position')),
                'indicator_kwargs': None,
            })
        # Builtin: sun direction indicator (not a CUSTOM_SHELLS entry).
        # Suppression when the body IS the Sun is decided by the builder at
        # allocation (frame 1) and is constant across frames -- design rule
        # 2(b) in ANIMATION_ENGINE_DESIGN_v1.md.
        if body in CENTER_BODY_RADII:
            radius_au = (PERFRAME_INDICATOR_RADIUS_FACTOR
                         * CENTER_BODY_RADII[body] / KM_PER_AU)
            specs.append({
                'body': body,
                'element': 'sun_direction_indicator',
                'callable': create_sun_direction_indicator,
                'needs_planet_name': False,
                'needs_sun_position': True,
                'indicator_kwargs': {
                    'shell_radius': radius_au,
                    'object_type': body,
                    'center_object': center_object_name,
                    'body_name': body,
                    'axis_range': _range_hint,
                },
            })

    # (Session C) Comet tails as engine customers -- OPT-IN via the
    # animation-settings checkbox; default off (O1 decision). MAPS is
    # excluded (date-gated disintegration + fig-coupled ghost tail stay
    # frame-1 static). Variable-count: features cross distance thresholds,
    # so allocation probes all frames and pads to the maximum.
    try:
        _tails_on = animate_comet_tails_var.get() == 1
    except Exception:
        _tails_on = False
    if _tails_on:
        for obj in objects:
            name = obj.get('name')
            if name not in candidate_body_names or name == center_object_name:
                continue
            if name == 'MAPS':
                continue
            is_comet = (
                obj.get('object_type') in ['orbital', 'trajectory'] and
                obj.get('id_type') in ['smallbody', 'id'] and
                obj.get('symbol') == 'diamond' and
                obj.get('show_tails', True)
            )
            if not is_comet:
                continue
            specs.append({
                'body': name,
                'element': 'comet_tail',
                'callable': build_comet_tail_traces,
                'needs_planet_name': False,
                'needs_sun_position': True,
                'indicator_kwargs': None,
                'comet': True,
                'comet_center': center_object_name,
                'variable_count': True,
            })

    # (C6d fix) CENTER-body sun-direction elements: the center sits at the
    # origin, but the Sun moves around it -- indicator and anti-sunward
    # tails must track per frame. The center dispatch SKIPS exactly this
    # set (skip_elements), so engine and dispatch never double. The element
    # list comes from the same producer the dispatch consumes.
    for element in get_center_engine_elements(center_object_name):
        if element == 'sun_direction_indicator':
            if center_shell_radius_au is not None and center_shell_radius_au > 0:
                _radius = center_shell_radius_au
            elif center_object_name in CENTER_BODY_RADII:
                _radius = (PERFRAME_INDICATOR_RADIUS_FACTOR
                           * CENTER_BODY_RADII[center_object_name] / KM_PER_AU)
            else:
                continue
            specs.append({
                'body': center_object_name,
                'element': 'sun_direction_indicator',
                'callable': create_sun_direction_indicator,
                'needs_planet_name': False,
                'needs_sun_position': True,
                'indicator_kwargs': {
                    'shell_radius': _radius,
                    'object_type': center_object_name,
                    'center_object': center_object_name,
                    'body_name': center_object_name,
                    'axis_range': _range_hint,
                },
                'center_fixed': True,
            })
        else:
            entry = CUSTOM_SHELLS.get(center_object_name, {}).get(element)
            if not entry:
                continue
            mod_path, fn_name = entry['builder'].rsplit('.', 1)
            builder = getattr(_importlib.import_module(mod_path), fn_name)
            specs.append({
                'body': center_object_name,
                'element': element,
                'callable': builder,
                'needs_planet_name': bool(entry.get('needs_planet_name')),
                'needs_sun_position': True,
                'indicator_kwargs': None,
                'center_fixed': True,
            })
    return specs


def build_perframe_traces(spec, body_pos, sun_pos, frame_entry=None,
                          frame_date=None, quiet=False):
    """(Phase 3) The one rebuild mechanism: call the spec's builder at this
    frame's context. Returns the builder's trace list.

    quiet=True suppresses stdout for the duration of the builder call --
    per-builder console messages then print once at allocation, not once
    per frame (O13a console-spam fix). frame_entry is the body's raw
    position dict for this frame (comet builders consume it directly,
    velocity fields included); frame_date is the frame's datetime.
    """
    import contextlib, io

    def _call():
        if spec.get('comet'):
            _center = spec.get('comet_center', 'Sun')
            return spec['callable'](
                spec['body'], frame_entry,
                center_object_name=_center,
                current_date=frame_date,
                sun_position=None if _center == 'Sun' else sun_pos)
        if spec['indicator_kwargs'] is not None:
            return spec['callable'](center_position=body_pos,
                                    sun_position=sun_pos,
                                    **spec['indicator_kwargs'])
        kwargs = {}
        if spec['needs_planet_name']:
            kwargs['planet_name'] = spec['body']
        if spec['needs_sun_position']:
            kwargs['sun_position'] = sun_pos
        return spec['callable'](body_pos, **kwargs)

    if quiet:
        with contextlib.redirect_stdout(io.StringIO()):
            return _round_perframe_coords(_call())
    return _round_perframe_coords(_call())


def _pad_perframe_traces(traces, target_count, body, element, frame_i):
    """(Session C) Pad a variable-count element's rebuilt traces to its
    allocated slot count with invisible dummies. A rebuild EXCEEDING the
    allocation is a real stability violation (the allocation-time max probe
    missed a case) and fails loud."""
    if len(traces) > target_count:
        raise AssertionError(
            f"[ANIMATION] FATAL: {body}/{element} produced {len(traces)} "
            f"traces at frame {frame_i}, exceeding the allocated maximum "
            f"{target_count} -- max-probe missed a case")
    out = list(traces)
    while len(out) < target_count:
        out.append(go.Scatter3d(x=[None], y=[None], z=[None], mode='markers',
                                visible=False, showlegend=False,
                                hoverinfo='skip', name=''))
    return out


def allocate_perframe_elements(fig, specs, positions_over_time, engine_sun_traj,
                               dates_list):
    """(Phase 3) Frame-1 allocation: build each element once at its frame-1
    context, append the traces (this IS frame 1's content), and record the
    absolute trace indices. Returns (groups, total_kb_per_frame).

    engine_sun_traj (Session C, the B3-bonus barycenter fix): the RESOLVED
    Sun trajectory -- positions_over_time['Sun'] when the Sun checkbox is
    on, an engine-fetched trajectory when it is off, or None when the fetch
    failed. (0,0,0) is a rotation-skip sentinel for shell orientation; it is
    NEVER drawn toward. Sun-direction-dependent elements are SUPPRESSED
    (skipped with a console note) when engine_sun_traj is None -- no arrow
    is honest, a wrong arrow is not.

    Variable-count elements (comet tails): the allocation probes EVERY
    frame's trace count (quiet) and allocates the maximum, padding frame-1
    content with invisible dummies; the frame loop pads each rebuild the
    same way. Fixed-count elements keep the strict equality contract.
    """
    import plotly.io as _pio
    groups = []
    total_bytes = 0
    for spec in specs:
        if spec.get('center_fixed'):
            # (C6d) The center body sits at the origin every frame; no
            # positions_over_time entry exists or is needed.
            body_traj = None
            bpos0 = (0.0, 0.0, 0.0)
            entry0 = {'x': 0.0, 'y': 0.0, 'z': 0.0}
        else:
            body_traj = positions_over_time.get(spec['body'])
            if not body_traj or body_traj[0] is None or 'x' not in body_traj[0]:
                continue  # no frame-1 position; element skipped this animation
            bpos0 = (body_traj[0]['x'], body_traj[0]['y'], body_traj[0]['z'])
            entry0 = body_traj[0]
        if spec['needs_sun_position'] and engine_sun_traj is None:
            print(f"[ANIMATION] NOTE: {spec['body']}/{spec['element']} "
                  f"suppressed -- Sun position unresolvable (fetch failed); "
                  f"the engine never points at a placeholder position.",
                  flush=True)
            continue
        def _sun_at(_k):
            if engine_sun_traj and _k < len(engine_sun_traj) and \
                    engine_sun_traj[_k] is not None and 'x' in engine_sun_traj[_k]:
                _s = engine_sun_traj[_k]
                return (_s['x'], _s['y'], _s['z'])
            return (0, 0, 0)  # only reachable for non-sun-needing builders
        traces = build_perframe_traces(spec, bpos0, _sun_at(0),
                                       frame_entry=entry0,
                                       frame_date=dates_list[0])
        count = len(traces)
        if spec.get('variable_count'):
            # Max-probe across all frames (quiet) so every frame's rebuild
            # fits the allocated slots.
            for _k in range(1, len(dates_list)):
                _e = body_traj[_k] if body_traj and _k < len(body_traj) else None
                if _e is None or 'x' not in _e:
                    continue
                _n = len(build_perframe_traces(
                    spec, (_e['x'], _e['y'], _e['z']), _sun_at(_k),
                    frame_entry=_e, frame_date=dates_list[_k], quiet=True))
                count = max(count, _n)
            traces = _pad_perframe_traces(traces, count, spec['body'],
                                          spec['element'], 0)
            print(f"[ANIMATION] Per-frame comet tails: {spec['body']} "
                  f"allocated {count} slots (max over {len(dates_list)} "
                  f"frames)", flush=True)
        # (C2 fix) Explicit visibility from the start: frame merges must
        # never inherit a stale visible from any slot's history.
        _normalize_perframe_visibility(traces)
        start = len(fig.data)
        for t in traces:
            fig.add_trace(t)
            total_bytes += len(_pio.json.to_json_plotly(t))
        groups.append({
            'body': spec['body'],
            'element': spec['element'],
            'spec': spec,
            'indices': list(range(start, len(fig.data))),
            'count': count,
        })
    kb_per_frame = total_bytes / 1e3
    if groups:
        print(f"[ANIMATION] Per-frame engine: {len(groups)} element groups, "
              f"~{kb_per_frame:.1f} KB/frame", flush=True)
        if kb_per_frame > 150:
            print(f"[ANIMATION] WARNING: per-frame engine payload exceeds "
                  f"150 KB/frame -- consider unchecking shells on some "
                  f"bodies (budget guardrail).", flush=True)
    return groups, kb_per_frame


def add_static_only_legend_placeholders(fig, center_object_name):
    """(Phase 3) Greyed-out legend disclosure: every shell CHECKED for a body
    that the animate path will not render gets a dataless legend entry,
    visible='legendonly' (Plotly renders it in the muted toggled-off style),
    named '<Body>: <Shell> (static plots only)'. The user looking for a
    missing trace looks at the LEGEND; this answers them there. Supersedes
    the paper footnote; the O2/O3 console notices remain as developer
    diagnostics. legendrank sinks the block to the legend bottom.
    """
    def _display(key, body):
        k = key
        prefix = body.lower().replace(' ', '_') + '_'
        if k.startswith(prefix):
            k = k[len(prefix):]
        return k.replace('_', ' ').title()

    def _placeholder(body, key):
        fig.add_trace(go.Scatter3d(
            x=[None], y=[None], z=[None],
            mode='markers',
            name=f"{body}: {_display(key, body)} <i>(static plots only)</i>",
            visible='legendonly',
            legendrank=9999,
            hoverinfo='skip',
            showlegend=True,
        ))

    def _engine_animates(body, key):
        """(Session C) True when this checked shell IS engine-animated for
        this body -- its legend entry comes from the live element, so no
        static-only placeholder. Matches collect_perframe_elements' gating:
        per_frame-tagged CUSTOM_SHELLS element whose name equals the
        checkbox key (body prefix stripped)."""
        from shell_configs import CUSTOM_SHELLS
        if body == center_object_name:
            return False
        k = key
        prefix = body.lower().replace(' ', '_') + '_'
        if k.startswith(prefix):
            k = k[len(prefix):]
        entry = CUSTOM_SHELLS.get(body, {}).get(k)
        # (Phase 4) Mirror the opt-in gate: an entry the engine is gated
        # OFF from animating is NOT engine-animated, so its checked shell
        # still earns the '(static plots only)' placeholder. Without this,
        # a checked magnetosphere would vanish from legend AND render with
        # the box unchecked -- the exact silent-absence the placeholders
        # exist to prevent.
        return bool(isinstance(entry, dict) and entry.get('per_frame')
                    and _perframe_optin_active(entry))

    n_before = len(fig.data)
    if center_object_name != 'Sun':
        # L-410 (2026-10-19): the corona's two drawings share one checkbox
        # ('corona' and 'streamer_belt'), so one placeholder per checkbox.
        _seen_vars = set()
        for key, var in sun_shell_vars.items():
            if id(var) in _seen_vars:
                continue
            _seen_vars.add(id(var))
            if var.get() == 1 and not _engine_animates('Sun', key):
                _placeholder('Sun', key)
    for body, shell_vars in get_planet_shell_vars_map().items():
        if body == center_object_name:
            continue
        for key, var in shell_vars.items():
            if var.get() == 1 and not _engine_animates(body, key):
                _placeholder(body, key)
    return len(fig.data) - n_before


# Helper function for status display with history
status_history = []
def update_status_display(message, status_type='info'):
    """Update status display with color coding and history"""
    global status_history
    
    # Color mapping
    color_map = {
        'info': 'black',
        'success': 'green',
        'warning': 'orange',
        'error': 'red',
        'special': 'blue'
    }
    
    # Add timestamp
    timestamp = utc_now().strftime("%H:%M:%S UTC")
    status_entry = {
        'time': timestamp,
        'message': message,
        'color': color_map.get(status_type, 'black')
    }
    
    # Add to history (keep last 3)
    status_history.append(status_entry)
    if len(status_history) > 3:
        status_history.pop(0)
    
    # Update display if status_display exists
    if 'status_display' in globals() and status_display:
        display_text = ""
        for entry in status_history:
            display_text += f"[{entry['time']}] {entry['message']}\n"
        display_text += "Refer to terminal for more details"
        
        status_display.config(text=display_text)
        
        # Color the most recent line
        if status_history:
            status_display.config(fg=status_history[-1]['color'])

def configure_controls_canvas(event):
    # Update the scrollregion to encompass the inner frame
    controls_canvas.configure(scrollregion=controls_canvas.bbox("all"))
    
    # Set the canvas window width to match the canvas width
    controls_canvas.itemconfig(controls_window, width=controls_canvas.winfo_width())
    
    # Force a redraw of the canvas
    controls_canvas.update_idletasks()

controls_frame.bind("<Configure>", configure_controls_canvas)

# Bind mousewheel scrolling
#def _on_mousewheel(event):
#    controls_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

#controls_canvas.bind_all("<MouseWheel>", _on_mousewheel)

# Unbind the mousewheel when mouse leaves the canvas
#def _unbound_mousewheel(event):
#    controls_canvas.unbind_all("<MouseWheel>")

#def _bound_mousewheel(event):
#    controls_canvas.bind_all("<MouseWheel>", _on_mousewheel)

#controls_canvas.bind("<Enter>", _bound_mousewheel)
#controls_canvas.bind("<Leave>", _unbound_mousewheel)

# Bind mousewheel scrolling - cross-platform compatible
def _on_mousewheel(event):
    # macOS returns delta of 1/-1, Windows returns 120/-120
    if platform.system() == 'Darwin':  # macOS
        controls_canvas.yview_scroll(int(-1 * event.delta), "units")
    elif event.num == 4:  # Linux scroll up
        controls_canvas.yview_scroll(-1, "units")
    elif event.num == 5:  # Linux scroll down
        controls_canvas.yview_scroll(1, "units")
    else:  # Windows
        controls_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

# Unbind the mousewheel when mouse leaves the canvas
def _unbound_mousewheel(event):
    controls_canvas.unbind_all("<MouseWheel>")
    controls_canvas.unbind_all("<Button-4>")
    controls_canvas.unbind_all("<Button-5>")

def _bound_mousewheel(event):
    controls_canvas.bind_all("<MouseWheel>", _on_mousewheel)
    controls_canvas.bind_all("<Button-4>", _on_mousewheel)  # Linux scroll up
    controls_canvas.bind_all("<Button-5>", _on_mousewheel)  # Linux scroll down

controls_canvas.bind("<Enter>", _bound_mousewheel)
controls_canvas.bind("<Leave>", _unbound_mousewheel)

# Set the canvas size to match available space
# The container and pack(fill="both", expand=True) handle sizing
# controls_canvas.config(height=710)
# Set the canvas size to match available space (leave room for scrollbar)
controls_canvas.config(width=430, height=710)  # 450 container - 16 scrollbar - 4 padding

orbit_paths_over_time = None  # L-512: never loaded now; only the DEPRECATED update_orbit_paths names it

# After creating the status_display widget, initialize the orbit_data_manager
status_display = tk.Label(root, text="Data Fetching Status", font=("Arial", 10), bg=PANEL_BG, fg='black')

# orbit_paths_over_time = orbit_data_manager.initialize(status_display)  # removed because it is redundant

# OR alternatively, update the original status_label's text and have the display just show it:
#def update_status(text):
#    status_display.config(text=text)
#    status_display.config(text=text)

# Set inner planets selected by default

#   This creates a special integer that:
#   - Lives in both Python AND Tcl/Tk
#   - Can be read, for example: mercury_var.get() -> 0 or 1
#   - Can be set: mercury_var.set(1)
#   - Widgets can WATCH it for changes

# Celestial sphere toggle variables (default: off)
star_background_var = tk.IntVar(value=0)
star_names_var = tk.IntVar(value=0)
celestial_grid_var = tk.IntVar(value=0)
celestial_grid_labels_var = tk.IntVar(value=0)
constellation_names_var = tk.IntVar(value=0)

sun_var = tk.IntVar(value=0)  
sun_shells_var = tk.IntVar(value=0)  
sun_core_var = tk.IntVar(value=0)
sun_radiative_var = tk.IntVar(value=0)
sun_photosphere_var = tk.IntVar(value=0)
sun_chromosphere_var = tk.IntVar(value=0)
# L-410 (2026-10-19): one checkbox for the corona's fade and its streamer
# belt, which replaces Inner Corona, Extended Corona and Streamer Belt;
# and one for the zodiacal dust cloud (L-131).
sun_corona_var = tk.IntVar(value=0)
sun_zodiacal_dust_var = tk.IntVar(value=0)
sun_roche_limit_var    = tk.IntVar(value=0)
sun_alfven_surface_var = tk.IntVar(value=0)
# L-454 (2026-10-22): the Alfven surface's usual range, its own checkbox.
sun_alfven_surface_range_var = tk.IntVar(value=0)
sun_termination_shock_var = tk.IntVar(value=0)
sun_heliopause_var = tk.IntVar(value=0)

# L-434 (2026-10-22): the three Oort cloud spheres' checkboxes are gone;
# the clouds show the edges across their ranges (Tony's ruling).

sun_hills_cloud_torus_var = tk.IntVar(value=0)
sun_outer_oort_clumpy_var = tk.IntVar(value=0)
sun_galactic_tide_var = tk.IntVar(value=0)
sun_gravitational_var = tk.IntVar(value=0)

mercury_var = tk.IntVar(value=0) # default
# Mercury inner core shell
mercury_inner_core_var = tk.IntVar(value=0)
# mercury outer core shell
mercury_outer_core_var = tk.IntVar(value=0)
# mercury mantle shell
mercury_mantle_var = tk.IntVar(value=0) 
# mercury crust shell
mercury_crust_var = tk.IntVar(value=0)
# mercury atmosphere shell
mercury_atmosphere_var = tk.IntVar(value=0)
# mercury sodium tail shell
mercury_sodium_tail_var = tk.IntVar(value=0)
# mercury magnetosphere shell
mercury_magnetosphere_var = tk.IntVar(value=0)
# mercury hill sphere shell
mercury_hill_sphere_var = tk.IntVar(value=0)
# mercury hill sphere, largest size (L-454)
mercury_hill_sphere_largest_var = tk.IntVar(value=0)

venus_var = tk.IntVar(value=0) # default
# venus core shell
venus_core_var = tk.IntVar(value=0)
# venus mantle shell
venus_mantle_var = tk.IntVar(value=0)
# venus crust shell
venus_crust_var = tk.IntVar(value=0)
# venus atmosphere shell
venus_atmosphere_var = tk.IntVar(value=0)
# venus upper atmosphere shell
venus_upper_atmosphere_var = tk.IntVar(value=0)
# venus magnetosphere shell
venus_magnetosphere_var = tk.IntVar(value=0)
# venus hill sphere shell
venus_hill_sphere_var = tk.IntVar(value=0)

earth_var = tk.IntVar(value=0)   
# near Earth asteroids
kamooalewa_var = tk.IntVar(value=0)
pn7_var = tk.IntVar(value=0)
pt5_var = tk.IntVar(value=0)
py1_var = tk.IntVar(value=0)
asteroid2023jf_var = tk.IntVar(value=0)
asteroid_dw_var = tk.IntVar(value=0)
yr4_var = tk.IntVar(value=0)

# Lagrange Points
# Earth-Moon Lagrange Points (L-297: JPL has no L3, so there is
# none here)
eml1_var= tk.IntVar(value=0) 
eml2_var= tk.IntVar(value=0)
eml4_var= tk.IntVar(value=0)
eml5_var= tk.IntVar(value=0)
# Earth-Sun Lagrange Points (JPL's Sun & Earth-Moon Barycenter
# points, SEMB-L1 and so on; no L3, L-297)
l1_var= tk.IntVar(value=0) 
l2_var= tk.IntVar(value=0) 
l4_var= tk.IntVar(value=0) 
l5_var= tk.IntVar(value=0) 

# Earth shells
# Earth inner core shell
earth_inner_core_var = tk.IntVar(value=0)
# Earth outer core shell
earth_outer_core_var = tk.IntVar(value=0)
# Earth lower mantle shell
earth_lower_mantle_var = tk.IntVar(value=0)
# Earth upper mantle shell
earth_upper_mantle_var= tk.IntVar(value=0) 
# Earth crust shell
earth_crust_var = tk.IntVar(value=0)
# NEW - for Earth System Visualization
earth_system_viz_var = tk.IntVar(value=0)  
# Earth atmosphere shell
earth_atmosphere_var = tk.IntVar(value=0)
# Earth upper atmosphere shell
earth_upper_atmosphere_var = tk.IntVar(value=0)
# Earth exosphere / geocorona shell (L-292)
earth_geocorona_var = tk.IntVar(value=0)
# Earth LEO shell
earth_leo_var = tk.IntVar(value=0)
# Earth magnetosphere shell
earth_magnetosphere_var = tk.IntVar(value=0)
# Earth geostationary belt shell
earth_geostationary_belt_var = tk.IntVar(value=0)
# Earth hill sphere shell
earth_hill_sphere_var = tk.IntVar(value=0)

moon_var = tk.IntVar(value=0) 
# moon shells
# moon inner core shell
moon_inner_core_var = tk.IntVar(value=0)
# moon outer core shell
moon_outer_core_var = tk.IntVar(value=0)
# moon mantle shell
moon_mantle_var = tk.IntVar(value=0)
# moon crust shell
moon_crust_var = tk.IntVar(value=0)
# moon exosphere shell
moon_exosphere_var = tk.IntVar(value=0)
# moon hill sphere shell
moon_hill_sphere_var = tk.IntVar(value=0)

# Earth-Moon Barycenter
earth_moon_barycenter_var = tk.IntVar(value=0)   # Earth-Moon Barycenter

mars_var = tk.IntVar(value=0)  # Set Mars to 1 to preselect it by default
# Mars' Moons
phobos_var = tk.IntVar(value=0)
deimos_var = tk.IntVar(value=0)
# Mars shells
# Mars inner core shell
mars_inner_core_var = tk.IntVar(value=0)
# Mars outer core shell
mars_outer_core_var = tk.IntVar(value=0)
# Mars mantle shell
mars_mantle_var = tk.IntVar(value=0)
# Mars crust shell
mars_crust_var = tk.IntVar(value=0)
# Mars atmosphere shell
mars_atmosphere_var = tk.IntVar(value=0)
# Mars upper atmosphere shell
mars_upper_atmosphere_var = tk.IntVar(value=0)
# Mars magnetosphere shell
mars_magnetosphere_var = tk.IntVar(value=0)
# Mars hill sphere shell
mars_hill_sphere_var = tk.IntVar(value=0)

ceres_var = tk.IntVar(value=0)
psyche16_var = tk.IntVar(value=0)

# Asteroid belt shell variables
asteroid_belt_main_var = tk.IntVar(value=0)
asteroid_belt_hildas_var = tk.IntVar(value=0)
asteroid_belt_trojans_greeks_var = tk.IntVar(value=0)
asteroid_belt_trojans_trojans_var = tk.IntVar(value=0)

jupiter_var = tk.IntVar(value=0)
# Jupiter's Galilean Moons
io_var = tk.IntVar(value=0)
europa_var = tk.IntVar(value=0)
ganymede_var = tk.IntVar(value=0)
callisto_var = tk.IntVar(value=0)
# Jupiter's ring Moons
metis_var = tk.IntVar(value=0)
adrastea_var = tk.IntVar(value=0)
amalthea_var = tk.IntVar(value=0)
thebe_var = tk.IntVar(value=0)
# Jupiter shells
# Jupiter core shell
jupiter_core_var = tk.IntVar(value=0)
# Jupiter metallic hydrogen shell
jupiter_metallic_hydrogen_var = tk.IntVar(value=0)
# Jupiter molecular hydrogen shell
jupiter_molecular_hydrogen_var = tk.IntVar(value=0)
# Jupiter cloud layer shell
jupiter_one_bar_level_var = tk.IntVar(value=0)
# Jupiter upper atmosphere shell
jupiter_upper_atmosphere_var = tk.IntVar(value=0)
# Jupiter ring system shell
jupiter_ring_system_var = tk.IntVar(value=0)
# Jupiter magnetosphere shell
jupiter_magnetosphere_var = tk.IntVar(value=0)
# Jupiter Io torus shell
jupiter_io_plasma_torus_var = tk.IntVar(value=0)
# Jupiter Hill Sphere shell
jupiter_radiation_belts_var = tk.IntVar(value=0)
# Jupiter hill_sphere shell
jupiter_hill_sphere_var = tk.IntVar(value=0)

saturn_var = tk.IntVar(value=0)
# Saturn's Major and Ring Moons
pan_var = tk.IntVar(value=0)
daphnis_var = tk.IntVar(value=0)
prometheus_var = tk.IntVar(value=0)
pandora_var = tk.IntVar(value=0)
mimas_var = tk.IntVar(value=0)
enceladus_var = tk.IntVar(value=0)
tethys_var = tk.IntVar(value=0)
dione_var = tk.IntVar(value=0)
rhea_var = tk.IntVar(value=0)
titan_var = tk.IntVar(value=0)
hyperion_var = tk.IntVar(value=0)
iapetus_var = tk.IntVar(value=0)
phoebe_var = tk.IntVar(value=0)
# saturn core shell
saturn_core_var = tk.IntVar(value=0)
# saturn metallic hydrogen shell
saturn_metallic_hydrogen_var = tk.IntVar(value=0)
# saturn molecular hydrogen shell
saturn_molecular_hydrogen_var = tk.IntVar(value=0)
# saturn cloud layer shell
saturn_one_bar_level_var = tk.IntVar(value=0)
# saturn upper atmosphere shell
saturn_upper_atmosphere_var = tk.IntVar(value=0)
# saturn ring system shell
saturn_ring_system_var = tk.IntVar(value=0)
# saturn magnetosphere shell
saturn_magnetosphere_var = tk.IntVar(value=0)
# saturn Enceladus torus shell
saturn_enceladus_plasma_torus_var = tk.IntVar(value=0)
# saturn Hill Sphere shell
saturn_radiation_belts_var = tk.IntVar(value=0)
# saturn hill_sphere shell
saturn_hill_sphere_var = tk.IntVar(value=0)

uranus_var = tk.IntVar(value=0)
# Uranus's Major Moons
ariel_var = tk.IntVar(value=0)
umbriel_var = tk.IntVar(value=0)
titania_var = tk.IntVar(value=0)
oberon_var = tk.IntVar(value=0)
miranda_var = tk.IntVar(value=0)
portia_var = tk.IntVar(value=0)
mab_var = tk.IntVar(value=0)
# uranus core shell
uranus_core_var = tk.IntVar(value=0)
# uranus mantle shell
uranus_mantle_var = tk.IntVar(value=0)
# uranus cloud layer shell
uranus_one_bar_level_var = tk.IntVar(value=0)
# uranus upper atmosphere shell
uranus_upper_atmosphere_var = tk.IntVar(value=0)
# uranus ring system shell
uranus_ring_system_var = tk.IntVar(value=0)
# uranus magnetosphere shell
uranus_magnetosphere_var = tk.IntVar(value=0)
# uranus radiation shell
uranus_radiation_belts_var = tk.IntVar(value=0)
# uranus hill_sphere shell
uranus_hill_sphere_var = tk.IntVar(value=0)

neptune_var = tk.IntVar(value=0)
# neptune's Major Moons
triton_var = tk.IntVar(value=0)
despina_var = tk.IntVar(value=0)
galatea_var = tk.IntVar(value=0)
larissa_var = tk.IntVar(value=0)   # L-558, Dec 6 2026
proteus_var = tk.IntVar(value=0)   # L-558
nereid_var = tk.IntVar(value=0)    # L-558
# neptune core shell
neptune_core_var = tk.IntVar(value=0)
# neptune mantle shell
neptune_mantle_var = tk.IntVar(value=0)
# neptune cloud layer shell
neptune_one_bar_level_var = tk.IntVar(value=0)
# neptune upper atmosphere shell
neptune_upper_atmosphere_var = tk.IntVar(value=0)
# neptune ring system shell
neptune_ring_system_var = tk.IntVar(value=0)
# neptune magnetosphere shell
neptune_magnetosphere_var = tk.IntVar(value=0)
# neptune radiation shell
neptune_radiation_belts_var = tk.IntVar(value=0)
# neptune hill_sphere shell
neptune_hill_sphere_var = tk.IntVar(value=0)

pluto_var = tk.IntVar(value=0)
pluto_barycenter_var = tk.IntVar(value=0)   # Pluto-Charon Barycenter
# pluto's Major Moons
charon_var = tk.IntVar(value=0)
styx_var = tk.IntVar(value=0)
nix_var = tk.IntVar(value=0)
kerberos_var = tk.IntVar(value=0)
hydra_var = tk.IntVar(value=0)  
# pluto core shell
pluto_core_var = tk.IntVar(value=0)
# pluto mantle shell
pluto_mantle_var = tk.IntVar(value=0)
# pluto cloud layer shell
pluto_crust_var = tk.IntVar(value=0)
# pluto haze layer shell
pluto_haze_layer_var = tk.IntVar(value=0)
# pluto upper atmosphere shell
pluto_atmosphere_var = tk.IntVar(value=0)
# pluto hill_sphere shell
pluto_hill_sphere_var = tk.IntVar(value=0)

planet9_var = tk.IntVar(value=0)  # hypothetical
# planet9 surface shell
planet9_surface_var = tk.IntVar(value=0)
# planet9 hill_sphere shell
planet9_hill_sphere_var = tk.IntVar(value=0)

# haumea_barycenter_var = tk.IntVar(value=0)   # Haumea System Barycenter
haumea_var = tk.IntVar(value=0)
hiiaka_var = tk.IntVar(value=0)
namaka_var = tk.IntVar(value=0)

makemake_var = tk.IntVar(value=0)
mk2_var = tk.IntVar(value=0)

ammonite_var = tk.IntVar(value=0)

# eris_barycenter_var = tk.IntVar(value=0)   # Eris-Dysnomia Barycenter
eris_var = tk.IntVar(value=0)       
# eris2_var = tk.IntVar(value=0)      # for Eris-centered plots
# Eris's Moon
dysnomia_var = tk.IntVar(value=0)
# eris core shell
eris_core_var = tk.IntVar(value=0)
# eris mantle shell
eris_mantle_var = tk.IntVar(value=0)
# eris cloud layer shell
eris_crust_var = tk.IntVar(value=0)
# eris upper atmosphere shell
eris_atmosphere_var = tk.IntVar(value=0)
# eris hill_sphere shell
eris_hill_sphere_var = tk.IntVar(value=0)

voyager1_var = tk.IntVar(value=0)
voyager1h_var = tk.IntVar(value=0)

voyager2_var = tk.IntVar(value=0)

cassini_var = tk.IntVar(value=0)

new_horizons_var = tk.IntVar(value=0)

juno_var = tk.IntVar(value=0)

galileo_var = tk.IntVar(value=0)

apollo11sivb_var = tk.IntVar(value=0)

pioneer10_var = tk.IntVar(value=0)

pioneer11_var = tk.IntVar(value=0)

europa_clipper_var = tk.IntVar(value=0)

psyche_var = tk.IntVar(value=0)

escapade_blue_var = tk.IntVar(value=0)   # L-533
escapade_gold_var = tk.IntVar(value=0)   # L-533

osiris_rex_var = tk.IntVar(value=0)
osiris_apex_var = tk.IntVar(value=0)

parker_solar_probe_var = tk.IntVar(value=0)

jwst_var = tk.IntVar(value=0)

rosetta_var = tk.IntVar(value=0)

bepicolombo_var = tk.IntVar(value=0)

solarorbiter_var = tk.IntVar(value=0)

akatsuki_var = tk.IntVar(value=0)

juice_var = tk.IntVar(value=0)

artemis2_var = tk.IntVar(value=0)

comet_ikeya_seki_var = tk.IntVar(value=0)

comet_west_var = tk.IntVar(value=0)

comet_halley_var = tk.IntVar(value=0)

comet_encke_var = tk.IntVar(value=0)

comet_hyakutake_var = tk.IntVar(value=0)

comet_c2025r2_var = tk.IntVar(value=0)

comet_c2025r3_var = tk.IntVar(value=0)

comet_6ac4721_var = tk.IntVar(value=0)

comet_c2026a1_var = tk.IntVar(value=0)

comet_hale_bopp_var = tk.IntVar(value=0)

comet_mcnaught_var = tk.IntVar(value=0)

comet_neowise_var = tk.IntVar(value=0)

comet_2025k1_var = tk.IntVar(value=0)
comet_2025k1b_var = tk.IntVar(value=0)
comet_2025k1c_var = tk.IntVar(value=0)
comet_2025k1d_var = tk.IntVar(value=0)

comet_2025v1_var = tk.IntVar(value=0)

comet_tsuchinshan_atlas_var = tk.IntVar(value=0)

comet_Churyumov_Gerasimenko_var = tk.IntVar(value=0)

comet_borisov_var = tk.IntVar(value=0)

comet_atlas_var = tk.IntVar(value=0)

comet_lemmon_var = tk.IntVar(value=0)

comet_tempel2_var = tk.IntVar(value=0)

comet_schaumasse_var = tk.IntVar(value=0)

comet_howell_var = tk.IntVar(value=0)

comet_wierzchos_var = tk.IntVar(value=0)

oumuamua_var = tk.IntVar(value=0)

atlas3i_var = tk.IntVar(value=0)

apophis_var = tk.IntVar(value=0)

vesta_var = tk.IntVar(value=0)

bennu_var = tk.IntVar(value=0)  
# bennu2_var = tk.IntVar(value=0)  # Bennu as a center body; retired

steins_var = tk.IntVar(value=0)

donaldjohanson_var = tk.IntVar(value=0)

orus_var = tk.IntVar(value=0)

polymele_var = tk.IntVar(value=0)

eurybates_var = tk.IntVar(value=0)

patroclus_var = tk.IntVar(value=0)

menoetius_var = tk.IntVar(value=0)

patroclus_barycenter_var = tk.IntVar(value=0)   # Patroclus-Menoetius Barycenter

leucus_var = tk.IntVar(value=0)

lutetia_var = tk.IntVar(value=0) 

soho_var = tk.IntVar(value=0)

ryugu_var = tk.IntVar(value=0)

didymos_var = tk.IntVar(value=0)    # L-603: five asteroids missions visit

torifune_var = tk.IntVar(value=0)

ky26_var = tk.IntVar(value=0)       # 1998 KY26

gaspra_var = tk.IntVar(value=0)

ida_var = tk.IntVar(value=0)

eros_var = tk.IntVar(value=0)

dinkinesh_var = tk.IntVar(value=0)

itokawa_var = tk.IntVar(value=0)

perse_var = tk.IntVar(value=0)

dart_var = tk.IntVar(value=0)

lucy_var = tk.IntVar(value=0)

kbo_var = tk.IntVar(value=0)

gaia_var = tk.IntVar(value=0)

hayabusa2_var = tk.IntVar(value=0)  # 0 means unselected by default

# Define IntVar variables for Kuiper Belt Objects
# quaoar_barycenter_var = tk.IntVar(value=0)   # Quaoar-Weywot Barycenter
# quaoar_barycenter_var removed - Quaoar-Weywot Barycenter not visually meaningful (mass ratio ~0.004)
quaoar_var = tk.IntVar(value=0)
weywot_var = tk.IntVar(value=0)

sedna_var = tk.IntVar(value=0)

leleakuhonua_var = tk.IntVar(value=0)

of201_var = tk.IntVar(value=0)

ed138_var = tk.IntVar(value=0)    # 2026 ED138 (L-501)

chariklo_var = tk.IntVar(value=0)

orcus_var = tk.IntVar(value=0)    # 0 means unselected by default
vanth_var = tk.IntVar(value=0)
orcus_barycenter_var = tk.IntVar(value=0)   # Orcus-Vanth Barycenter

varuna_var = tk.IntVar(value=0)

gv9_var = tk.IntVar(value=0)

ms4_var = tk.IntVar(value=0)

dw_var = tk.IntVar(value=0)

# gonggong_barycenter_var = tk.IntVar(value=0)   # Gonggong-Xiangliu Barycenter removed (barycenter inside body)
gonggong_var = tk.IntVar(value=0)
xiangliu_var = tk.IntVar(value=0)

arrokoth_var = tk.IntVar(value=0)
arrokoth_new_horizons_var = tk.IntVar(value=0)

ixion_var = tk.IntVar(value=0)

# Create a mapping dictionary for Sun shell variables:

sun_shell_vars = {
    'gravitational': sun_gravitational_var,

    'outer_oort_clumpy': sun_outer_oort_clumpy_var,         # New
    'hills_cloud_torus': sun_hills_cloud_torus_var,        # New
    'galactic_tide': sun_galactic_tide_var,                 # New

    'heliopause': sun_heliopause_var,
    'termination_shock': sun_termination_shock_var,

    'hildas': asteroid_belt_hildas_var,
    'trojans_greeks': asteroid_belt_trojans_greeks_var,
    'trojans_trojans': asteroid_belt_trojans_trojans_var,

    'main_belt': asteroid_belt_main_var,

    'zodiacal_dust': sun_zodiacal_dust_var,
    # L-410: the corona's two drawings share one checkbox.
    'corona': sun_corona_var,
    'streamer_belt':  sun_corona_var,
    'roche_limit':    sun_roche_limit_var,
    'alfven_surface': sun_alfven_surface_var,    
    'alfven_surface_range': sun_alfven_surface_range_var,
    'chromosphere': sun_chromosphere_var,

    'photosphere': sun_photosphere_var,
    'radiative': sun_radiative_var,
    'core': sun_core_var
}

# Create mapping dictionaries for planet shell variables:

mercury_shell_vars = {
    'mercury_inner_core': mercury_inner_core_var,
    'mercury_outer_core': mercury_outer_core_var,
    'mercury_mantle': mercury_mantle_var,
    'mercury_crust': mercury_crust_var,
    'mercury_atmosphere': mercury_atmosphere_var,
    'mercury_sodium_tail': mercury_sodium_tail_var,
    'mercury_magnetosphere': mercury_magnetosphere_var,
    'mercury_hill_sphere': mercury_hill_sphere_var,
    'mercury_hill_sphere_largest': mercury_hill_sphere_largest_var
}

venus_shell_vars = {
    'venus_core': venus_core_var,
    'venus_mantle': venus_mantle_var,
    'venus_crust': venus_crust_var,
    'venus_atmosphere': venus_atmosphere_var,
    'venus_upper_atmosphere': venus_upper_atmosphere_var,
    'venus_magnetosphere': venus_magnetosphere_var,
    'venus_hill_sphere': venus_hill_sphere_var
}

earth_shell_vars = {
    'earth_inner_core': earth_inner_core_var,
    'earth_outer_core': earth_outer_core_var,
    'earth_lower_mantle': earth_lower_mantle_var,
    'earth_upper_mantle': earth_upper_mantle_var,
    'earth_crust': earth_crust_var,
    'earth_atmosphere': earth_atmosphere_var,
    'earth_upper_atmosphere': earth_upper_atmosphere_var,
    'earth_geocorona': earth_geocorona_var,
    'earth_leo': earth_leo_var,
    'earth_magnetosphere': earth_magnetosphere_var,
    'earth_geostationary_belt': earth_geostationary_belt_var,
    'earth_hill_sphere': earth_hill_sphere_var
}

moon_shell_vars = {
    'moon_inner_core': moon_inner_core_var,
    'moon_outer_core': moon_outer_core_var,
    'moon_mantle': moon_mantle_var,
    'moon_crust': moon_crust_var,
    'moon_exosphere': moon_exosphere_var,
    'moon_hill_sphere': moon_hill_sphere_var
}

mars_shell_vars = {
    'mars_inner_core': mars_inner_core_var,
    'mars_outer_core': mars_outer_core_var,
    'mars_mantle': mars_mantle_var,
    'mars_crust': mars_crust_var,
    'mars_atmosphere': mars_atmosphere_var,
    'mars_upper_atmosphere': mars_upper_atmosphere_var,
    'mars_magnetosphere': mars_magnetosphere_var,
    'mars_hill_sphere': mars_hill_sphere_var
}

jupiter_shell_vars = {
    'jupiter_core': jupiter_core_var,
    'jupiter_metallic_hydrogen': jupiter_metallic_hydrogen_var,
    'jupiter_molecular_hydrogen': jupiter_molecular_hydrogen_var,
    'jupiter_one_bar_level': jupiter_one_bar_level_var,
    'jupiter_upper_atmosphere': jupiter_upper_atmosphere_var,
    'jupiter_ring_system': jupiter_ring_system_var,
    'jupiter_radiation_belts': jupiter_radiation_belts_var,
    'jupiter_io_plasma_torus': jupiter_io_plasma_torus_var,
    'jupiter_magnetosphere': jupiter_magnetosphere_var,
    'jupiter_hill_sphere': jupiter_hill_sphere_var
}

saturn_shell_vars = {
    'saturn_core': saturn_core_var,
    'saturn_metallic_hydrogen': saturn_metallic_hydrogen_var,
    'saturn_molecular_hydrogen': saturn_molecular_hydrogen_var,
    'saturn_one_bar_level': saturn_one_bar_level_var,
    'saturn_upper_atmosphere': saturn_upper_atmosphere_var,
    'saturn_ring_system': saturn_ring_system_var,
    'saturn_radiation_belts': saturn_radiation_belts_var,
    'saturn_enceladus_plasma_torus': saturn_enceladus_plasma_torus_var,
    'saturn_magnetosphere': saturn_magnetosphere_var,
    'saturn_hill_sphere': saturn_hill_sphere_var
}

uranus_shell_vars = {
    'uranus_core': uranus_core_var,
    'uranus_mantle': uranus_mantle_var,
    'uranus_one_bar_level': uranus_one_bar_level_var,
    'uranus_upper_atmosphere': uranus_upper_atmosphere_var,
    'uranus_ring_system': uranus_ring_system_var,
    'uranus_radiation_belts': uranus_radiation_belts_var,
    'uranus_magnetosphere': uranus_magnetosphere_var,
    'uranus_hill_sphere': uranus_hill_sphere_var
}

neptune_shell_vars = {
    'neptune_core': neptune_core_var,
    'neptune_mantle': neptune_mantle_var,
    'neptune_one_bar_level': neptune_one_bar_level_var,
    'neptune_upper_atmosphere': neptune_upper_atmosphere_var,
    'neptune_ring_system': neptune_ring_system_var,
    'neptune_radiation_belts': neptune_radiation_belts_var,
    'neptune_magnetosphere': neptune_magnetosphere_var,
    'neptune_hill_sphere': neptune_hill_sphere_var
}

pluto_shell_vars = {
    'pluto_core': pluto_core_var,
    'pluto_mantle': pluto_mantle_var,
    'pluto_crust': pluto_crust_var,
    'pluto_haze_layer': pluto_haze_layer_var,
    'pluto_atmosphere': pluto_atmosphere_var,
    'pluto_hill_sphere': pluto_hill_sphere_var
}

eris_shell_vars = {
    'eris_core': eris_core_var,
    'eris_mantle': eris_mantle_var,
    'eris_crust': eris_crust_var,
    'eris_atmosphere': eris_atmosphere_var,
    'eris_hill_sphere': eris_hill_sphere_var
}

planet9_shell_vars = {
    'planet9_surface': planet9_surface_var,    
    'planet9_hill_sphere': planet9_hill_sphere_var
}

# ============== EXOPLANET TKINTER VARIABLES ==============
# TRAPPIST-1 system (40.5 light-years, 7 planets)
trappist1_star_var = tk.IntVar(value=0)
trappist1b_var = tk.IntVar(value=0)
trappist1c_var = tk.IntVar(value=0)
trappist1d_var = tk.IntVar(value=0)
trappist1e_var = tk.IntVar(value=0)
trappist1f_var = tk.IntVar(value=0)
trappist1g_var = tk.IntVar(value=0)
trappist1h_var = tk.IntVar(value=0)

# TOI-1338 binary system (1,292 light-years, 2 planets + 2 stars)
toi1338_barycenter_var = tk.IntVar(value=0)  

toi1338_starA_var = tk.IntVar(value=0)
toi1338_starB_var = tk.IntVar(value=0)
toi1338b_var = tk.IntVar(value=0)
toi1338c_var = tk.IntVar(value=0)

# Proxima Centauri system (4.24 light-years, 2 planets - NEAREST!)
proxima_star_var = tk.IntVar(value=0)
proximab_var = tk.IntVar(value=0)
proximad_var = tk.IntVar(value=0)


# Build vars_dict from all IntVar variables defined above
_var_names = get_all_var_names()
vars_dict = {name: globals()[name] for name in _var_names if name in globals()}

# Build objects list from definitions
objects = build_objects_list(OBJECT_DEFINITIONS, vars_dict, color_map)


class ScrollableFrame(tk.Frame):
    """
    A scrollable frame that can contain multiple widgets with a vertical scrollbar.
    """
    def __init__(self, container, *args, **kwargs):
        super().__init__(container, *args, **kwargs)

        # Canvas and Scrollbar
        self.canvas = tk.Canvas(self, bg=PANEL_BG)
        self.scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.scrollbar.set) 

        # Layout
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        # Scrollable Frame
        self.scrollable_frame = tk.Frame(self.canvas, bg=PANEL_BG)
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")

        # Bind mousewheel to the canvas
        self.canvas.bind("<Enter>", self._on_enter)
        self.canvas.bind("<Leave>", self._on_leave)

        # Update scroll region when the canvas size changes
        self.canvas.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

#    def _on_mousewheel(self, event):
#        if event.delta:
#            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
#        elif event.num == 4:
#            self.canvas.yview_scroll(-1, "units")
#        elif event.num == 5:
#            self.canvas.yview_scroll(1, "units")

    def _on_mousewheel(self, event):
        # Cross-platform mousewheel handling
        # macOS returns delta of 1/-1, Windows returns 120/-120
        if platform.system() == 'Darwin':  # macOS
            self.canvas.yview_scroll(int(-1 * event.delta), "units")
        elif event.num == 4:  # Linux scroll up
            self.canvas.yview_scroll(-1, "units")
        elif event.num == 5:  # Linux scroll down
            self.canvas.yview_scroll(1, "units")
        elif event.delta:  # Windows
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _on_enter(self, event):
        # Bind the mousewheel events
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind_all("<Button-4>", self._on_mousewheel)  # Linux
        self.canvas.bind_all("<Button-5>", self._on_mousewheel)  # Linux

    def _on_leave(self, event):
        # Unbind mousewheel events
        self.canvas.unbind_all("<MouseWheel>")
        self.canvas.unbind_all("<Button-4>")
        self.canvas.unbind_all("<Button-5>")   

    def _on_enter(self, event):
        # Bind the mouse wheel events when the cursor enters a widget
        event.widget.bind_all("<MouseWheel>", self._on_mousewheel)
        event.widget.bind_all("<Button-4>", self._on_mousewheel)
        event.widget.bind_all("<Button-5>", self._on_mousewheel)

    def _on_leave(self, event):
        # Unbind the mouse wheel events when the cursor leaves a widget
        event.widget.unbind_all("<MouseWheel>")
        event.widget.unbind_all("<Button-4>")
        event.widget.unbind_all("<Button-5>")

# Left column - Object selection
input_frame = tk.Frame(main_paned, bg=PANEL_BG)

# Configure grid weights within input_frame for proper spacing
input_frame.grid_rowconfigure(0, weight=0)  # Row for date inputs
input_frame.grid_rowconfigure(1, weight=1)  # Row for __frame
for col in range(0, 9):
    input_frame.grid_columnconfigure(col, weight=1)  # Allow columns to expand if needed

# Scrollable frame for celestial objects and missions
scrollable_frame = ScrollableFrame(input_frame, width=430, height=710)  # Adjust width and height as needed
scrollable_frame.grid(row=1, column=0, columnspan=9, pady=(10, 5), sticky='nsew')

# Prevent the ScrollableFrame from resizing based on its content
scrollable_frame.config(width=430, height=710)
scrollable_frame.pack_propagate(False)  # Disable automatic resizing

# Optionally, set the inner frame size slightly smaller
scrollable_frame.scrollable_frame.config(width=410, height=690)
scrollable_frame.scrollable_frame.pack_propagate(False)

# Scrollable frame for celestial objects and missions
scrollable_frame = ScrollableFrame(input_frame)
scrollable_frame.grid(row=1, column=0, columnspan=9, pady=(10, 5), sticky='nsew')

# Custom Tooltip Class

class CreateToolTip(object):
    """
    Create a tooltip for a given widget with intelligent positioning to prevent clipping.
    """

    def __init__(self, widget, text='widget info'):
        self.waittime = 500     # milliseconds
        self.wraplength = 1000   # Reduced wraplength
        self.widget = widget
        self.text = text
        self.widget.bind("<Enter>", self.enter)
        self.widget.bind("<Leave>", self.leave)
        self.id = None
        self.tw = None

    def enter(self, event=None):
        self.schedule()

    def leave(self, event=None):
        self.unschedule()
        self.hidetip()

    def schedule(self):
        self.unschedule()
        self.id = self.widget.after(self.waittime, self.showtip)

    def unschedule(self):
        id_ = self.id
        self.id = None
        if id_:
            self.widget.after_cancel(id_)

    def showtip(self, event=None):
        try:
            # Get screen dimensions and taskbar height (estimated)
            screen_width = self.widget.winfo_screenwidth()
            screen_height = self.widget.winfo_screenheight()
            taskbar_height = 40  # Estimated Windows taskbar height

            # Create the tooltip window
            self.tw = tk.Toplevel(self.widget)
            self.tw.wm_overrideredirect(True)
            
            # Calculate usable screen height
            usable_height = screen_height - taskbar_height

            # Create the tooltip label
            # L-191 (2026-10-18): the shell tooltip strings are written
            # with Plotly's <br>, and a Tk label prints what it is given.
            # Show each <br> as a line break here, at the Tk boundary, so
            # every tooltip reads as lines now. The canonical form is
            # still newlines (orrery-coding-conventions, Canonical Text
            # Format); this is the backstop until each body's strings
            # are rewritten that way in its own slice.
            label = tk.Label(
                self.tw,
                text=self.text.replace('<br>', '\n'),
                justify='left',
                background='yellow',
                relief='solid',
                borderwidth=1,
                wraplength=min(self.wraplength, screen_width - 100),
                font=("Arial", 10, "normal")
            )
            label.pack(ipadx=1, ipady=1)

            # Update the window to calculate its size
            self.tw.update_idletasks()
            tooltip_width = self.tw.winfo_width()
            tooltip_height = self.tw.winfo_height()

            # Initial x position - try positioning to the right of the widget first
            x = self.widget.winfo_rootx() + self.widget.winfo_width() + 5

            # If tooltip would extend beyond right edge, try positioning to the left of the widget
            if x + tooltip_width > screen_width:
                x = self.widget.winfo_rootx() - tooltip_width - 5

            # If that would push it off the left edge, position at left screen edge with padding
            if x < 0:
                x = 5

            # Calculate vertical position
            y = self.widget.winfo_rooty()

            # If tooltip is taller than available space, position at top of screen
            if tooltip_height > usable_height:
                y = 5  # Small padding from top
            else:
                # Center vertically relative to widget if space allows
                widget_center = y + (self.widget.winfo_height() / 2)
                y = widget_center - (tooltip_height / 2)
                
                # Ensure tooltip doesn't go below usable screen area
                if y + tooltip_height > usable_height:
                    y = usable_height - tooltip_height - 5

                # Ensure tooltip doesn't go above top of screen
                if y < 5:
                    y = 5

            # Position the tooltip
            self.tw.wm_geometry(f"+{int(x)}+{int(y)}")

        except Exception as e:
            print(f"Error showing tooltip: {e}", flush=True)
            traceback.print_exc()

    def hidetip(self):
        if self.tw:
            self.tw.destroy()
        self.tw = None

# L-512 (ruling 0, Tony, Nov 4, 2026): startup no longer loads
# data/orbit_paths.json (orbit_data_manager.initialize) or prints its health
# summary and restore points. The file is retired; Tony deletes it and its two
# backups by hand.

# CONSTANTS
BUTTON_FONT = ("Arial", 10, "normal")  # You can adjust the font as needed
BUTTON_WIDTH = 14  # Number of characters wide

# Add a pulsating effect to the progress bar during long operations
def pulse_progress_bar():
    """Create a pulsating effect for the progress bar"""
    progress_bar.step(2)  # Increase by 2%
    root.after(100, pulse_progress_bar)  # Call again after 100ms
    
# =============================================================================
# DEPRECATED: update_orbit_paths
# Obsolete since November 4, 2026 (L-512, ruling 0: data/orbit_paths.json
# is retired). Called from nowhere. It would stop at once, since nothing loads
# the file into orbit_paths_over_time any more; made to run, it would write
# data/orbit_paths.json through save_orbit_paths.
# Kept, marked, until L-509 (how obsolete code is treated) rules whether it
# goes.
# =============================================================================
def update_orbit_paths(center_object_name='Sun'):
    """
    DEPRECATED (obsolete, L-512): see the banner.
    For each object in the global 'objects' list that has an 'id', check if its orbit path is
    stored in orbit_paths_over_time. If not (or if refresh_all is True), fetch its orbit path
    from JPL Horizons and update the global dictionary.
    
    Parameters:
        center_object_name (str): Name of the central body (default: 'Sun')
    """
# def update_orbit_paths():

    import datetime
    global orbit_paths_over_time
    
    # Get center object info
    center_object_info = next((obj for obj in objects if obj['name'] == center_object_name), None)
    if center_object_info:
#        center_id = center_object_info['id']
        center_id = center_object_info.get('center_id', center_object_info['id'])
        center_id_type = center_object_info.get('id_type')
    else:
        center_id = 'Sun'
        center_id_type = None

    updated_count = 0
    total_objects = 0

    now = STATIC_TODAY
    start_date = now - datetime.timedelta(days=0)    # default start at now
    end_date = now + datetime.timedelta(days=365)      # default 1 year or 365 days
    
    # Iterate over all objects in the 'objects' list
    for obj in objects:
        if 'id' not in obj or obj['name'] == center_object_name:
#        if 'id' not in obj:
            continue
        total_objects += 1

        # Check if this is a satellite of the center object
        is_satellite_of_center = False
        if center_object_name in parent_planets and obj['name'] in parent_planets.get(center_object_name, []):
            is_satellite_of_center = True
            print(f"Identified {obj['name']} as a satellite of {center_object_name}", flush=True)

        # Generate a unique key for this object-center pair
        orbit_key = f"{obj['name']}_{center_object_name}"

        # If refresh_all is True or the object's orbit path is missing, fetch new data.
#        if refresh_all or (obj['name'] not in orbit_paths_over_time):
        if orbit_key not in orbit_paths_over_time:
            # Determine a suitable interval.
            # Use adaptive step sizing if available -- for example, for high eccentricity objects use "12h" instead of "1d".
            interval = "1d"  # default interval

            if obj['name'] in planetary_params:
                e = planetary_params[obj['name']].get('e', 0)
                if e > 0.5:  # example threshold for a highly elliptical orbit
                    interval = "12h"
            else:
                # For spacecraft, comets, and moons, use a finer interval
                # For comet Ikeya-Seki using 6h, then 2h for +/- 3 days, and 1h for +/- 1 day from perihelion 1965-10-21
                interval = "6h"
            
            # For satellites of the center object, use a much finer resolution
            if is_satellite_of_center:
                interval = "1h"  # Higher resolution for moons orbiting the center

            # Update the status in the GUI
            status_display.config(text=f"Fetching orbit path for {obj['name']} relative to {center_object_name}...")
    #        status_label.config(text=f"Fetching orbit path for {obj['name']}...")
            root.update()  # Force GUI to refresh the status
            
            path_data = fetch_orbit_path(
                obj, 
                start_date, 
                end_date, 
                interval, 
                center_id=center_id,
                id_type=obj.get('id_type')
            )           

            if path_data is not None:
                # Store with the unique key
                orbit_paths_over_time[orbit_key] = path_data
                updated_count += 1
                print(f"Updated orbit path for {obj['name']} relative to {center_object_name}", flush=True)
    
    status_display.config(text=f"Orbit paths updated for {updated_count}/{total_objects} objects relative to {center_object_name}.")
    # Save the updated orbit paths to the JSON file
    orbit_data_manager.save_orbit_paths(orbit_paths_over_time)

# Load the stored orbit paths at startup
# orbit_paths_over_time = orbit_data_manager.load_orbit_paths()  # removed because This line is redundant because initialize() already loads the cache and returns it.

# Now that 'objects' is defined, update orbit paths with Sun as center (default)
# update_orbit_paths('Sun')
# update_orbit_paths()

# =============================================================================
# DEPRECATED: plot_orbit_paths
# Obsolete since November 4, 2026 (L-512, ruling 0: data/orbit_paths.json
# is retired). Called from nowhere. Outside special fetch mode it reads only
# the in-memory paths initialize loaded, and nothing loads them now.
# Kept, marked, until L-509 (how obsolete code is treated) rules whether it
# goes.
# =============================================================================
def plot_orbit_paths(fig, objects_to_plot, center_object_name='Sun'):
    """DEPRECATED (obsolete, L-512): see the banner.
    Plot orbit paths using data from orbit_data_manager or temp cache."""
    # Check if we're in special fetch mode
    if special_fetch_var.get() == 1 and temp_cache:
        # Use temp cache data
        plot_data = {}
        print(f"[PLOT ORBIT PATHS] Using temp cache with {len(temp_cache)} orbits", flush=True)
        for obj in objects_to_plot:
            orbit_key = f"{obj['name']}_{center_object_name}"
            if orbit_key in temp_cache:
                plot_data[obj['name']] = temp_cache[orbit_key]
                print(f"[PLOT ORBIT PATHS] Found {obj['name']} in temp cache with {len(temp_cache[orbit_key]['x'])} points", flush=True)
    else:
        # Get orbit data in plot-ready format from main cache
        plot_data = orbit_data_manager.get_orbit_data_for_plotting(objects_to_plot, center_object_name)
        print(f"[PLOT ORBIT PATHS] Using main cache", flush=True)
    
    for name, path_data in plot_data.items():
        # Skip objects that are the center
        if name == center_object_name:
            continue
            
        # Check if this is a satellite of the center object
        is_satellite_of_center = center_object_name in parent_planets and name in parent_planets.get(center_object_name, [])
        
        # Create the hover text for info marker
        if is_satellite_of_center:
            hover_text = f"{name} Orbit around {center_object_name}"
            orbit_name = f"{name} Orbit around {center_object_name}"
        else:
            hover_text = f"{name} Orbit"
            orbit_name = f"{name} Orbit"

        print(f"Plotting orbit for {name} relative to {center_object_name} ({len(path_data['x'])} points)", flush=True)
      
        cache_legend_group = f"{name}_cached_orbit"
        fig.add_trace(
            go.Scatter3d(
                x=path_data['x'],
                y=path_data['y'],
                z=path_data['z'],
                mode='lines',
                line=dict(width=1, color=color_map(name)),
                name=orbit_name,
                hoverinfo='skip',
                legendgroup=cache_legend_group,
                showlegend=True
            )
        )

        # Single info marker for cached orbit path
        cache_info_idx = len(path_data['x']) // 2
        fig.add_trace(
            go.Scatter3d(
                x=[path_data['x'][cache_info_idx]],
                y=[path_data['y'][cache_info_idx]],
                z=[path_data['z'][cache_info_idx]],
                mode='markers',
                marker=dict(size=8, color=color_map(name), symbol='cross',
                            opacity=1.0, line=dict(color='white', width=2)),
                name='',
                text=[hover_text],
                customdata=[hover_text],
                hovertemplate='%{text}<extra></extra>',
                legendgroup=cache_legend_group,
                showlegend=False
            )
        )

# Suppress ErfaWarning messages
warnings.simplefilter('ignore', ErfaWarning)
        
# def plot_actual_orbits(fig, planets_to_plot, dates_lists, center_id='Sun', show_lines=True, center_object_name='Sun', show_closest_approach=False):
def plot_actual_orbits(fig, planets_to_plot, dates_lists, center_id='Sun', show_lines=True, center_object_name='Sun', show_closest_approach=False, trajectory_marker_color=None):

    """
    Plot actual orbit positions for selected objects.
    
    Parameters:
        fig: plotly figure object
        planets_to_plot: list of planet names to plot
        dates_lists: dictionary mapping planet names to lists of dates
        center_id: ID of central body (default: 'Sun')
        show_lines: whether to show lines connecting points (default: False)
        center_object_name: Name of the center object (default: 'Sun')
    """
    # Check if we're in special fetch mode and should use temp cache
    if special_fetch_var.get() == 1 and temp_cache:
        # For special fetch mode, use the temp cache data directly
        print("[SPECIAL FETCH MODE] Using temp cache for plot_actual_orbits", flush=True)
        
        for planet in planets_to_plot:
            orbit_key = f"{planet}_{center_object_name}"

            if orbit_key in temp_cache:
                path_data = temp_cache[orbit_key]
                x = path_data['x']
                y = path_data['y'] 
                z = path_data['z']
                
                if show_lines:
                    mode = 'lines'
                    line = dict(color=color_map(planet), width=2)
                    marker = None
                else:
                    mode = 'markers'
                    line = None
                    marker = dict(color=color_map(planet), size=2)

                # Create the hover text for the actual orbit
                hover_text = f"{planet} Orbit"

                special_legend_group = f"{planet}_actual_orbit"
                fig.add_trace(
                    go.Scatter3d(
                        x=x,
                        y=y,
                        z=z,
                        mode=mode,
                        line=line,
                        marker=marker,
                        name=f"{planet} Actual Orbit",
                        hoverinfo='skip',
                        legendgroup=special_legend_group,
                        showlegend=True
                    )
                )

                # Single info marker for actual orbit
                special_info_idx = len(x) // 2
                fig.add_trace(
                    go.Scatter3d(
                        x=[x[special_info_idx]],
                        y=[y[special_info_idx]],
                        z=[z[special_info_idx]],
                        mode='markers',
                        marker=dict(size=8, color=color_map(planet), symbol='cross',
                                    opacity=1.0, line=dict(color='white', width=2)),
                        name='',
                        text=[hover_text],
                        customdata=[hover_text],
                        hovertemplate='%{text}<extra></extra>',
                        legendgroup=special_legend_group,
                        showlegend=False
                    )
                )

            else:

# Add closest approach marker if enabled
                if show_closest_approach:
                    from apsidal_markers import add_closest_approach_marker
            #        from datetime import datetime
                    
                    # For special fetch, build positions_dict from temp cache data
                    # Note: temp_cache may not have dates, so we'll use indices
                    positions_dict = {}
                    for i in range(len(x)):
                        # Create synthetic date strings if needed
                        date_str = f"2025-01-01T00:00:00+{i:05d}"  # Placeholder
                        positions_dict[date_str] = {
                            'x': x[i],
                            'y': y[i],
                            'z': z[i]
                        }
                    
                    add_closest_approach_marker(
                        fig=fig,
                        positions_dict=positions_dict,
                        obj_name=planet,
                        center_body=center_object_name,
                        color_map=color_map
                    )

    else:
        # Normal mode - use dates_lists and fetch_trajectory
        print("[NORMAL MODE] Using dates_lists for plot_actual_orbits", flush=True)
        for planet in planets_to_plot:
            dates_list = dates_lists.get(planet, [])
            if not dates_list:
                print(f"No dates available for {planet}, skipping.", flush=True)
                continue
            print(f"[NORMAL MODE] {planet}: {len(dates_list)} dates from {dates_list[0]} to {dates_list[-1]}", flush=True)
            
            obj_info = next((obj for obj in objects if obj['name'] == planet), None)
            if not obj_info:
                continue

            # Skip exoplanet objects - they don't use JPL Horizons
            if obj_info.get('object_type') in ['exoplanet', 'exo_host_star', 'exo_binary_star', 'exo_barycenter']:    
                continue

            # L-476: a planned path around the Sun, as the static plot's whole path
            # (not the animation's Plotted Period), is drawn by its plan: solid to
            # today and dashed after, as the website draws it. Around any other body
            # it is drawn as before, its span read from the plan (Tony, 2026-11-03).
            plan = (path_drawing.plan_for(obj_info)
                    if (drawn_object_type(obj_info) == 'trajectory' and center_object_name == 'Sun'   # L-510
                        and not trajectory_marker_color) else None)
            if plan:
                plan_points = path_drawing.draw_plan(obj_info, plan)
                if plan_points:
                    for trace in path_drawing.plan_path_traces(
                            plan_points, color_map(planet), f"{planet} Full Mission",
                            f"{planet} Full Mission", f"{planet}_actual_orbit",
                            body=planet):   # L-582
                        fig.add_trace(trace)
                    if show_closest_approach:
                        from apsidal_markers import add_closest_approach_marker
                        add_closest_approach_marker(
                            fig=fig,
                            positions_dict={p['date'].isoformat(): {'x': p['x'], 'y': p['y'], 'z': p['z']}
                                            for p in plan_points},
                            obj_name=planet,
                            center_body=center_object_name,
                            color_map=color_map,
                            date_range=(plan_points[0]['date'], plan_points[-1]['date']),
                            marker_color=None,
                            trace_qualifier='Full Mission',
                        )
                continue

            # Use helio_id for Sun-centered plots if available (longer ephemeris coverage)
            # System barycenter IDs (e.g., 20136108) only have data to ~2030
            # Heliocentric IDs (e.g., 2003 EL61) have data to ~2500
            fetch_id = obj_info['id']
            fetch_id_type = obj_info.get('id_type')
            if center_object_name == 'Sun' and 'helio_id' in obj_info:
                fetch_id = obj_info['helio_id']
                fetch_id_type = 'smallbody'  # helio_ids are smallbody designations

            span_start, span_end = path_drawing.entry_span(obj_info)   # L-476: a planned entry's span is its plan's
            traj_report = {}   # L-512 A2: what JPL answered
            trajectory = fetch_trajectory(fetch_id, dates_list, center_id=center_id, id_type=fetch_id_type,
                                         start_date=span_start, end_date=span_end, report=traj_report)
            
            # ORCUS TRAJECTORY DERIVATION: JPL doesn't support 920090482 as query target
            # Derive Orcus trajectory from Vanth using mass ratio
            if planet == 'Orcus' and center_object_name == 'Orcus-Vanth Barycenter':
                traj_all_zeros = trajectory and all(
                    (pos is None or (pos.get('x', 0) == 0 and pos.get('y', 0) == 0 and pos.get('z', 0) == 0))
                    for pos in trajectory
                )
                if not trajectory or traj_all_zeros:
                    print(f"  - Deriving Orcus trajectory from Vanth (mass ratio method)...", flush=True)
                    vanth_trajectory = fetch_trajectory('120090482', dates_list, center_id=center_id, id_type=None)
                    if vanth_trajectory:
                        mass_ratio = 0.16
                        trajectory = []
                        for vanth_pos in vanth_trajectory:
                            if vanth_pos and vanth_pos.get('x') != 0:
                                trajectory.append({
                                    'x': -vanth_pos['x'] * mass_ratio,
                                    'y': -vanth_pos['y'] * mass_ratio,
                                    'z': -vanth_pos['z'] * mass_ratio
                                })
                            else:
                                trajectory.append({'x': 0, 'y': 0, 'z': 0})
                        print(f"  -> Derived {len(trajectory)} Orcus positions from Vanth", flush=True)

            # Now trajectory is a list of positions - extract valid positions

            # Now trajectory is a list of positions - extract valid positions
            x, y, z = [], [], []
            if trajectory:
                x = [pos['x'] for pos in trajectory if pos is not None]
                y = [pos['y'] for pos in trajectory if pos is not None]
                z = [pos['z'] for pos in trajectory if pos is not None]

            # Determine object type (needed for both JPL and analytical paths)
            obj_type = drawn_object_type(obj_info, 'orbital')   # L-510: a small body's by its database e
            
            # Only create trace if we have actual positions from JPL
            if x:
                # Determine trace color - use trajectory_marker_color for trajectory objects if set

                trace_color = trajectory_marker_color if (obj_type == 'trajectory' and trajectory_marker_color) else color_map(planet)
                
                if show_lines:                                                 # this code adds lines betwen the markers
                    mode = 'lines'
                    line = dict(color=trace_color, width=2)
                    marker = None
                else:
                    mode = 'markers'
                    line = None
                    marker = dict(color=trace_color, size=2)

                # Create the hover text and legend name for the actual orbit
                # For trajectory objects: "Plotted Period" if trajectory_marker_color is set (animate), "Full Mission" otherwise (static)
                if obj_type == 'trajectory':
                    if trajectory_marker_color:
                        hover_text = f"{planet} Plotted Period"
                        legend_name = f"{planet} Plotted Period"
                    else:
                        hover_text = f"{planet} Full Mission"
                        legend_name = f"{planet} Full Mission"
                
                else:
                    # Orcus-Vanth barycenter mode: explain derivation method
                    if planet == 'Orcus' and center_object_name == 'Orcus-Vanth Barycenter':
                        hover_text = (
                            f"<b>{planet} Orbit (Derived from Vanth)</b><br>"
                            f"<br>JPL Horizons cannot query Orcus (920090482) at barycenter.<br>"
                            f"Orbit derived from Vanth (120090482) positions:<br>"
                            f"Orcus position = -Vanth position x mass ratio (0.16)<br>"
                            f"<br>Assumes tidal lock: Orcus always 180 deg opposite Vanth.<br>"
                            f"Mass ratio: M_Vanth/M_Orcus = 0.16 +/- 0.02<br>"
                            f"(Highest known ratio - even higher than Charon/Pluto!)<br>"
                            f"<br>Data: JPL Horizons satellite solution"
                        )
                    elif planet == 'Vanth' and center_object_name == 'Orcus-Vanth Barycenter':
                        hover_text = (
                            f"<b>{planet} Orbit (JPL Horizons)</b><br>"
                            f"<br>Direct from JPL satellite solution (ID 120090482)<br>"
                            f"centered on Orcus-Vanth Barycenter (20090482).<br>"
                            f"<br>Vanth: 443 +/- 10 km diameter (nearly half of Orcus!)<br>"
                            f"Likely a largely-intact impactor from giant collision.<br>"
                            f"<br>Data: JPL Horizons satellite solution"
                        )
                    else:
                        hover_text = f"{planet} Orbit"
                    legend_name = f"{planet} Actual Orbit"

                actual_legend_group = f"{planet}_actual_orbit"
                fig.add_trace(
                    go.Scatter3d(
                        x=x,
                        y=y,
                        z=z,
                        mode=mode,
                        line=line,
                        marker=marker,
                        name=legend_name,
                        hoverinfo='skip',
                        legendgroup=actual_legend_group,
                        showlegend=True
                    )
                )

                # Single info marker for actual orbit
                actual_info_idx = len(x) // 2
                fig.add_trace(
                    go.Scatter3d(
                        x=[x[actual_info_idx]],
                        y=[y[actual_info_idx]],
                        z=[z[actual_info_idx]],
                        mode='markers',
                        marker=dict(size=8, color=trace_color, symbol='cross',
                                    opacity=1.0, line=dict(color='white', width=2)),
                        name='',
                        text=[hover_text],
                        customdata=[hover_text if len(hover_text) < 50 else legend_name],
                        hovertemplate='%{text}<extra></extra>',
                        legendgroup=actual_legend_group,
                        showlegend=False
                    )

            )
                print(f"[NORMAL MODE] Plotted {planet} orbit with {len(x)} points", flush=True)

                # Add closest approach marker if enabled
                if show_closest_approach:
                    from apsidal_markers import add_closest_approach_marker
                    
                    # Build positions_dict from trajectory data
                    positions_dict = {}
                    for i in range(len(x)):
                        if i < len(dates_list):
                            positions_dict[dates_list[i].isoformat()] = {
                                'x': x[i],
                                'y': y[i],
                                'z': z[i]
                            }
                    
                    # Add the marker - use trajectory_marker_color for trajectory objects
                    marker_color = trajectory_marker_color if obj_type == 'trajectory' else None
                    qualifier = None
                    if obj_type == 'trajectory':
                        qualifier = 'Plotted Period' if trajectory_marker_color else 'Full Mission'
                    add_closest_approach_marker(
                        fig=fig,
                        positions_dict=positions_dict,
                        obj_name=planet,
                        center_body=center_object_name,
                        color_map=color_map,
                        date_range=(dates_list[0], dates_list[-1]) if dates_list else None,
                        marker_color=marker_color,
                        trace_qualifier=qualifier,
                    )

            # ===================================================================
            # ANALYTICAL FALLBACK: For objects without JPL ephemeris
            # Creates "Analytical Orbit" trace from orbital elements
            # ===================================================================
            if not x:

            #    ANALYTICAL_POSITION_FALLBACK = ['MK2', 'Xiangliu', 'Vanth', 'Weywot', '6AC4721']
                ANALYTICAL_POSITION_FALLBACK = ['MK2', 'Xiangliu', 'Vanth', '6AC4721']  # Weywot removed - JPL data works at Quaoar; Gonggong removed 2026-10-23 (L-470): no failure on record; the maintenance run is the test
                if planet in ANALYTICAL_POSITION_FALLBACK and not holds_fallback(planet, traj_report):   # L-512 A2
                    from orbital_elements import planetary_params
                    if planet in planetary_params:
                        print(f"[ANALYTICAL ORBIT] Calculating analytical positions for {planet}...", flush=True)
                        elements = planetary_params[planet]
                        a = elements.get('a', 0)
                        e = elements.get('e', 0)
                        i_deg = elements.get('i', 0)
                        omega_deg = elements.get('omega', 0)
                        Omega_deg = elements.get('Omega', 0)
                        
                        # Get orbital period
                        if 'orbital_period_days' in elements:
                            orbital_period = elements['orbital_period_days']
                        elif a > 0:
                            orbital_period = np.sqrt(a**3) * 365.25
                        else:
                            orbital_period = 365.25
                        
                        # Reference epoch and mean anomaly
                        if 'MA' in elements and 'epoch' in elements:
                            MA_epoch = elements['MA']
                            ref_epoch = _parse_osc_epoch(elements['epoch'])
                            if ref_epoch is None:
                                print(f"[EPOCH] Could not parse epoch "
                                      f"{elements['epoch']!r}; using J2000 "
                                      f"fallback", flush=True)
                                ref_epoch = datetime(2000, 1, 1, 12, 0, 0)
                        else:
                            MA_epoch = 0.0
                            ref_epoch = datetime(2000, 1, 1, 12, 0, 0)
                        
                        # Pre-calculate rotation angles
                        i_rad = np.radians(i_deg)
                        omega_rad = np.radians(omega_deg)
                        Omega_rad = np.radians(Omega_deg)
                        n = 360.0 / orbital_period  # Mean motion
                        
                        # Calculate positions for all dates
                        x, y, z = [], [], []
                        for date_obj in dates_list:
                            delta_days = (date_obj - ref_epoch).total_seconds() / 86400.0
                            M_deg = (MA_epoch + n * delta_days) % 360.0
                            M_rad = np.radians(M_deg)
                            
                            # Solve Kepler's equation
                            if e > 0.01:
                                E = M_rad if e < 0.8 else np.pi
                                for _ in range(50):
                                    f = E - e * np.sin(E) - M_rad
                                    f_prime = 1 - e * np.cos(E)
                                    if abs(f_prime) < 1e-12:
                                        break
                                    E = E - f / f_prime
                                    if abs(f / f_prime) < 1e-10:
                                        break
                                true_anomaly = 2 * np.arctan2(
                                    np.sqrt(1 + e) * np.sin(E / 2),
                                    np.sqrt(1 - e) * np.cos(E / 2)
                                )
                            else:
                                true_anomaly = M_rad
                            
                            # Position in orbital plane
                            r = a * (1 - e**2) / (1 + e * np.cos(true_anomaly)) if e > 0 else a
                            x_orb = r * np.cos(true_anomaly)
                            y_orb = r * np.sin(true_anomaly)
                            
                            # Apply 3D rotations
                            x1 = x_orb * np.cos(omega_rad) - y_orb * np.sin(omega_rad)
                            y1 = x_orb * np.sin(omega_rad) + y_orb * np.cos(omega_rad)
                            x2 = x1
                            y2 = y1 * np.cos(i_rad)
                            z2 = y1 * np.sin(i_rad)
                            x_final = x2 * np.cos(Omega_rad) - y2 * np.sin(Omega_rad)
                            y_final = x2 * np.sin(Omega_rad) + y2 * np.cos(Omega_rad)
                            
                            x.append(x_final)
                            y.append(y_final)
                            z.append(z2)
                                                
                        # Skip orbit trace if satellite's orbit is already drawn by plot_tno_satellite_orbit
                        # (avoids duplicate "Analytical Orbit" in legend)
                        is_satellite_of_center = planet in parent_planets.get(center_object_name, [])
                        if not is_satellite_of_center:

                            # Create trace with same styling as Actual Orbit
                            obj_type = drawn_object_type(obj_info, 'orbital')   # L-510
                            trace_color = trajectory_marker_color if (obj_type == 'trajectory' and trajectory_marker_color) else color_map(planet)
                            
                            if show_lines:
                                mode = 'lines'
                                line = dict(color=trace_color, width=2)
                                marker = None
                            else:
                                mode = 'markers'
                                line = None
                                marker = dict(color=trace_color, size=2)
                            
                            hover_text = f"{planet} Analytical Orbit"
                            legend_name = f"{planet} Analytical Orbit"
                            
                            fig.add_trace(
                                go.Scatter3d(
                                    x=x,
                                    y=y,
                                    z=z,
                                    mode=mode,
                                    line=line,
                                    marker=marker,
                                    name=legend_name,
                                    legendgroup=legend_name,
                                    hoverinfo='skip',
                                    showlegend=True
                                )
                            )
                            # Info marker at midpoint of analytical orbit arc
                            info_idx = min(len(x) // 2, len(x) - 1)
                            fig.add_trace(
                                go.Scatter3d(
                                    x=[x[info_idx]], y=[y[info_idx]], z=[z[info_idx]],
                                    mode='markers',
                                    marker=dict(size=6, color=trace_color, opacity=0.9,
                                                symbol='cross', line=dict(color='white', width=1)),
                                    name='',
                                    legendgroup=legend_name,
                                    text=[hover_text],
                                    customdata=[legend_name],
                                    hovertemplate='%{text}<extra></extra>',
                                    showlegend=False
                                )
                            )

                            print(f"[ANALYTICAL ORBIT] Plotted {planet} analytical orbit with {len(x)} points", flush=True)
                        else:
                            print(f"[ANALYTICAL ORBIT] Skipped orbit trace for {planet} (drawn by plot_tno_satellite_orbit)", flush=True)                            

# Define dictionary mapping all celestial bodies to their shell variable dictionaries
body_shells_config = {
    'Sun': sun_shell_vars,
    'Mercury': mercury_shell_vars,
    'Venus': venus_shell_vars,
    'Earth': earth_shell_vars,
    'Moon': moon_shell_vars,
    'Mars': mars_shell_vars,
    'Jupiter': jupiter_shell_vars,
    'Saturn': saturn_shell_vars,
    'Uranus': uranus_shell_vars,
    'Neptune': neptune_shell_vars,
    'Pluto': pluto_shell_vars,
    'Eris': eris_shell_vars,
    'Planet 9': planet9_shell_vars
    # Add more celestial bodies here as shell systems are developed
}

# =========================================================================
# SOCIAL MEDIA EXPORT
# =========================================================================
# Module-level storage for the last plotted figure
_last_plotted_fig = [None]  # List wrapper for mutability in nested scope
_last_plot_name = ['']

# Encounter preset: override date for position markers
# When set, fetch_position uses this date instead of the GUI start date.
# Cleared after use in plot_objects so it only affects encounter-triggered plots.
_encounter_plot_date = [None]  # List wrapper for mutability in nested scope

def export_social_view():
    """Export the last plotted figure as a social media view."""
    if _last_plotted_fig[0] is None:
        import tkinter.messagebox as messagebox
        messagebox.showinfo("Social Media View",
            "No figure available.\n\n"
            "Plot or animate first, then export.")
        return

    from social_media_export import show_trace_selection_dialog, export_social_html

    # Show trace selection dialog
    selected = show_trace_selection_dialog(_last_plotted_fig[0], parent=root)
    if selected is None:
        print("[SOCIAL MEDIA] Export cancelled.", flush=True)
        return

    # Generate output path from last plot name
    output_name = _last_plot_name[0] + '_social.html' if _last_plot_name[0] else 'orrery_social_view.html'

    export_social_html(
        _last_plotted_fig[0],
    #    output_path=output_name,
        trace_names=selected
    )


def center_refused(what, step=None):
    """True when JPL cannot center on the chosen body for the chosen dates;
    the reason is then on the screen and nothing is drawn (L-547). Until
    January 1, 2027 such a plot opened with the center's own dot and nothing
    else, and the status line said "Plotting complete."

    what: 'plot' or 'animation'. step: the animation's, whose last frame can
    fall after the end date. Runs on the main thread, before any question is
    asked of JPL."""
    center = next((obj for obj in objects
                   if obj['name'] == center_object_var.get()), None)
    if center is None or not (center.get('center_refused')
                              or center.get('center_dates')):
        return False
    settings, error_msg = get_interval_settings()
    if error_msg:
        return False    # a box that cannot be read: the worker names it
    start, end = settings['start_date'], settings['end_date']
    if step is not None:
        try:
            end = max([end] + create_animation_dates(
                start, step, int(num_frames_entry.get())))
        except ValueError:
            return False    # as above
    problem = center_problem(center, start, end, what)
    if not problem:
        return False
    print(f"[CENTER] {problem}", flush=True)
    output_label.config(text=problem)
    messagebox.showwarning("The center you chose", problem, parent=root)
    return True


def plot_objects():
    if center_refused('plot'):   # L-547
        return

    # DEBUG: Heartbeat check - confirms button click works
    
    # =========================================================================
    # PRE-FETCH OSCULATING ELEMENTS ON MAIN THREAD
    # =========================================================================
    
    # Create working copy of planetary_params
    active_planetary_params = planetary_params.copy()
    
    # Get selected objects
    selected_objects_for_prefetch = [obj for obj in objects if obj['var'].get() == 1]
    center_object_name = center_object_var.get()
    
    # Determine center_body for osculating elements based on view
    # This affects which reference frame the elements use. The map has one
    # home, orbital_period.VIEW_TO_OSCULATING_CENTRE, which the animation
    # and the hover read too (L-431, build 2); None is the default
    # (heliocentric or auto-detect).
    from orbital_period import osculating_centre_for_view
    osculating_center_body = osculating_centre_for_view(center_object_name)

    # Get the plot date for osculating elements
    try:
        plot_date = get_date_from_gui()
    except Exception as e:
        print(f"[WARNING] Could not get plot date from GUI: {e}, using today", flush=True)
        plot_date = utc_now()

    # These TNO moons have no usable JPL parent-centered ephemeris
#    SKIP_HORIZONS_PREFETCH = ['MK2', 'Xiangliu', 'Vanth', 'Weywot']
    # L-512 and L-539, 2026-11-22: the eight Lagrange points. Asked for
    # elements, JPL answers "Required masses not defined, osculating elements
    # not available" (EM-L1, 3011, around Earth, and Earth-Sun L1, 31, around
    # the Sun, asked 2026-11-22; first seen by L-297 on 2026-11-18): a point
    # has no elements to ask for. Its position is still asked, and answers.
    SKIP_HORIZONS_PREFETCH = ['MK2', 'Xiangliu', 'Vanth',  # Weywot removed - JPL data works at Quaoar; Gonggong removed 2026-10-23 (L-470): no failure on record; the maintenance run is the test
                              'Earth-Moon L1', 'Earth-Moon L2', 'Earth-Moon L4', 'Earth-Moon L5',
                              'Earth-Sun L1', 'Earth-Sun L2', 'Earth-Sun L4', 'Earth-Sun L5']

    # Filter objects that need osculating elements
    pre_fetch_objects = [
        obj['name'] for obj in selected_objects_for_prefetch 
        if obj['name'] not in SKIP_HORIZONS_PREFETCH  # Add this filter
        if obj.get('object_type') in ['orbital', 'satellite', 'trajectory', 'lagrange_point']
        and obj['name'] != center_object_name
        and obj.get('object_type') not in ['exoplanet', 'exo_host_star', 'exo_binary_star', 'exo_barycenter']
        and not obj.get('is_mission', False)
    ]
    
    # Debug: Print the state of variables to console
    is_normal_mode = (special_fetch_var.get() == 0)

    if is_normal_mode and pre_fetch_objects:
        print(f"[PRE-FETCH] Checking osculating elements for {len(pre_fetch_objects)} objects...", flush=True)
                        
        for obj_name in pre_fetch_objects:
            try:
                # Find the object dictionary to get its Horizons ID
                obj_dict = next((obj for obj in selected_objects_for_prefetch 
                                if obj['name'] == obj_name), None)
                
                if obj_dict:
                    horizons_id = obj_dict.get('id', obj_name)
                    id_type = obj_dict.get('id_type', 'smallbody')
                    # FIXED 2026-10-22 (L-443): around the Sun, a body's
                    # elements are asked of its helio_id, as this file's
                    # position fetch already asks its position. Until now
                    # the orbit came from the body's own centre and the
                    # marker from its helio_id; the website serves the
                    # helio_id record, so both instruments agree.
                    if center_object_name == 'Sun' and 'helio_id' in obj_dict:
                        horizons_id = obj_dict['helio_id']
                        id_type = obj_dict.get('helio_id_type') or 'smallbody'
                    
                    # Determine if this object needs barycentric elements
                    # Pluto system objects need center_body when viewing from barycenter
                    obj_center_body = None

                    # RESTORED Dec 8, 2026 (L-558, Pluto's fold, the review of
                    # Part 3, point 2; Tony at his look: "removing the orbits
                    # from a pluto center is not correct because we draw
                    # "distorted" orbits for many centers that are not
                    # orbital centers"): the 'Pluto' half, the Pluto-centred
                    # view's fetch around '@999', the view's own records.
                    # Point 1: a moon whose own record is already taken
                    # around the view's centre (Charon to Hydra around '@9')
                    # renews that one record, never a second.
                    if center_object_name in ['Pluto-Charon Barycenter', 'Pluto']:
                        pluto_system_ids = ['999', '901', '902', '903', '904', '905']   # Pluto, Charon, Styx, Nix, Kerberos, Hydra
                        if str(horizons_id) in pluto_system_ids:
                            obj_center_body = view_record_centre(
                                horizons_id, osculating_center_body)
                    elif center_object_name in ['Orcus-Vanth Barycenter', 'Orcus']:
                        # Check if this is an Orcus system object (Orcus or Vanth)
                        orcus_system_ids = ['920090482', '120090482', '2004 DW']  # Orcus primary, Vanth, Orcus small body
                        if str(horizons_id) in orcus_system_ids:
                            obj_center_body = osculating_center_body
                    elif center_object_name == 'Patroclus-Menoetius Barycenter':
                        # Check if this is a Patroclus system object (Patroclus or Menoetius)
                        patroclus_system_ids = ['920000617', '120000617', 'A906 UL']  # Patroclus primary, Menoetius, smallbody
                        if str(horizons_id) in patroclus_system_ids:
                            obj_center_body = osculating_center_body       
                    elif center_object_name in ['Earth-Moon Barycenter', 'Earth']:
                        earth_moon_system_ids = ['399', '301']  # Earth, Moon
                        if str(horizons_id) in earth_moon_system_ids:
                            # FIXED Dec 8, 2026 (L-558, the review of Part 3;
                            # Tony: "Please fix the moon too."): one record for
                            # one body and centre. Centred on Earth the Moon's
                            # own record is already around Earth ('@399'), so it
                            # is renewed, never a 'Moon@399' beside it.
                            obj_center_body = view_record_centre(
                                horizons_id, osculating_center_body)

                    # Trigger the GUI prompt with proper Horizons ID and center

                    fresh_elements = get_elements_with_prompt(
                        obj_name, 
                        horizons_id=horizons_id,
                        id_type=id_type,
                        plot_date=plot_date,
                        parent_window=root,
                        center_body=obj_center_body
                    )

                else:
                    # Fallback to old behavior if object not found
                    print(f"[WARNING] Object dictionary not found for {obj_name}, using name as ID", flush=True)
            #        fresh_elements = get_elements_with_prompt(obj_name, plot_date=plot_date, parent_window=root)
                    fresh_elements = get_elements_with_prompt(obj_name, plot_date=plot_date, parent_window=root, center_body=osculating_center_body)
                
                # Update working copy
                active_planetary_params[obj_name] = fresh_elements
                
                # DEBUG: Validation
                if obj_name == 'Mercury':
                    ecc = fresh_elements.get('e', 0)
                    if ecc >= 0.7:
                        print(f"[WARNING] Mercury is using MANUAL FALLBACK data (e={ecc})", flush=True)
                        messagebox.showwarning("Fetch Failed", f"Could not fetch fresh data for {obj_name}.\nSystem is using manual fallback (e={ecc}).\nCheck internet connection or Horizons availability.")
                    else:
                        print(f"[SUCCESS] Mercury fetched fresh data (e={ecc})", flush=True)
                
                print(f"[PRE-FETCH] OK: {obj_name}: Updated", flush=True)
                    
            except Exception as e:
                print(f"[PRE-FETCH] ERROR: {obj_name}: {e}", flush=True)
                traceback.print_exc()
    # =========================================================================
        
    def worker():
        try:

            # Add explicit reference to avoid issues with nested scopes
            nonlocal active_planetary_params  # Access the pre-fetched orbital params

            exo_objects = [obj for obj in objects 
                        if obj['var'].get() == 1 and obj.get('object_type') == 'exoplanet']

            exo_host_stars = [obj for obj in objects
                    #   if obj['var'].get() == 1 and obj.get('object_type') == 'exo_host_star'] 
                        if obj['var'].get() == 1 and obj.get('object_type') in ['exo_host_star', 'exo_binary_star', 'exo_barycenter']]            

            # Detect if we're in exoplanet mode (for coordinate system legend)
            is_exoplanet_mode = bool(exo_objects or exo_host_stars)

            # Reset the global today or use a local today variable
            today = utc_now()

            # Create figure object at the start
            fig = go.Figure()

            # Add global sun direction indicator to the plot
    #        fig = add_global_sun_direction_indicator(fig)

            # Generate default name with timestamp
            current_date = STATIC_TODAY
            default_name = f"solar_system_{current_date.strftime('%Y%m%d_%H%M')}"
                       
            output_label.config(text="Fetching data, please wait...")
            progress_bar['mode'] = 'indeterminate'
            progress_bar.start(10)  # Start the progress bar with a slight delay
            root.update_idletasks()  # Force GUI to update

            # REPLACE the interval handling section with:
            settings, error_msg = get_interval_settings()
            if error_msg:
                print(f"[PLOT] {error_msg}", flush=True)   # L-476 (2026-11-06)
                output_label.config(text=error_msg)
            
            # CRITICAL FIX: Ensure we have the correct days_to_plot
            # Double-check by reading directly from GUI
        #    gui_days = int(days_to_plot_entry.get())
        #    if settings['days_to_plot'] != gui_days:
        #        print(f"[WARNING] Settings mismatch: settings={settings['days_to_plot']}, GUI={gui_days}", flush=True)
        #        settings['days_to_plot'] = gui_days

            # Debug check - don't override the precise calculated value from date range
            gui_days = int(days_to_plot_entry.get()) if days_to_plot_entry.get() else 0
            if int(settings['days_to_plot']) != gui_days:
                print(f"[INFO] days_to_plot: calculated={settings['days_to_plot']:.6f} days ({settings['days_to_plot']*24*60:.1f} min), GUI shows={gui_days} days", flush=True)
            # Note: Don't override - calculated value preserves sub-day precision for flybys     

            # Extract the values
            trajectory_points = settings['trajectory_points']
            orbital_points = settings['orbital_points']
            satellite_days = settings['satellite_days']
            satellite_points = settings['satellite_points']
            start_date = settings['start_date']
            end_date = settings['end_date']
            
            # Get the date
            date_obj = get_date_from_gui()
            
            # Override with encounter epoch if set by encounter preset
            # This places position markers at closest approach, not at window start
            if _encounter_plot_date[0] is not None:
                date_obj = _encounter_plot_date[0]
                print(f"[ENCOUNTER] Position marker date overridden to {date_obj}", flush=True)
                _encounter_plot_date[0] = None  # One-shot: clear after use

            # Define hover_data with a default value
            hover_data = "Full Object Info"  # Or "Object Names Only"

            # Determine center object
            center_object_name = center_object_var.get()
            center_object_info = next((obj for obj in objects if obj['name'] == center_object_name), None)

            # Capture center's system ID
            center_system_id = (center_object_info or {}).get('system_id', 'solar')
            print(f"[SYSTEM SCOPE] Center: {center_object_name}, System: {center_system_id}", flush=True)

            if center_object_info:
                if center_object_name == 'Sun':
                    center_id = 'Sun'
                    center_id_type = None
                else:
            #        center_id = center_object_info['id']
                    center_id = center_object_info.get('center_id', center_object_info['id'])
                    center_id_type = center_object_info.get('id_type')
            else:
                center_id = 'Sun'
                center_id_type = None

# Get selected objects
            selected_objects = [obj for obj in objects if obj['var'].get() == 1]
            
            if not selected_objects:
                output_label.config(text="No objects selected for plotting")
                progress_bar.stop()
                return

            # Check if we're in special fetch mode or normal mode
            if special_fetch_var.get() == 0:  # Normal mode

                # L-512 (ruling 0, Tony, Nov 4, 2026): data/orbit_paths.json, its
                # "Update Orbit Data?" dialog and its writer are retired. Nothing is
                # saved here; every path is asked of JPL fresh as it is drawn.
                pass

            else:  # Special fetch mode
                update_status_display("Special fetch mode: Fetching data (not cached)...", 'special')
                
                # In special fetch mode, determine interval based on object type
                for obj in selected_objects:
                    if obj['name'] != center_object_name:
                        orbit_key = f"{obj['name']}_{center_object_name}"
                        
                        # Get object type
                        obj_type = drawn_object_type(obj, 'unknown')   # L-510: a small body's by its database e
                        
                        # Determine interval based on object type
                        if obj_type == 'trajectory':
                            # Missions, interstellar objects, comets - use fine intervals
                            interval = trajectory_interval_entry.get()
                        elif obj_type == 'satellite':
                            # Moons need very fine resolution
                            interval = satellite_interval_entry.get()
                        elif obj_type == 'orbital':
                            # Planets, asteroids, TNOs - can use coarser intervals
                    #        if obj.get('e', 0) > 0.5:  # High eccentricity needs finer intervals
                    #            interval = eccentric_interval_entry.get()
                    #        else:
                            interval = default_interval_entry.get()
                        elif obj_type == 'lagrange_point':
                            # L-points move smoothly, medium resolution is fine
                            interval = default_interval_entry.get()
                        elif obj_type == 'fixed':
                            # Fixed objects don't need trajectories
                            continue  # Skip fetching - NOW INSIDE THE LOOP
                        else:
                            # Fallback
                            interval = default_interval_entry.get()
                            
                        # Calculate date range, clamped to object's valid ephemeris window
                        # FIXED: prevents Horizons errors for tight-window missions (e.g. Artemis II)
                        start_date = get_date_from_gui()
                        end_date = get_end_date_from_gui()
                        span_start, span_end = path_drawing.entry_span(obj)   # L-476: a planned entry's span is its plan's
                        if span_start and span_start > start_date:
                            start_date = span_start
                        if span_end and span_end < end_date:
                            end_date = span_end
                        
                        # Fetch without caching to main file
                        orbit_data = fetch_orbit_path(obj, start_date, end_date, interval,
                                                    center_id=center_id, id_type=obj.get('id_type'))
                        if orbit_data:
                            temp_cache[orbit_key] = orbit_data
                
                # Save temp cache
                with open(TEMP_CACHE_FILE, 'w') as f:
                    json.dump(temp_cache, f)
                
                update_status_display(f"Special fetch complete: {len(temp_cache)} orbits in temp cache", 'special')
            
            progress_bar.step(10)
            root.update_idletasks()

            # Define planets with shell visualizations
            planets_with_shells = {
                'Mercury': {
                    'position': None,  # Will be populated during animation
                    'shell_vars': mercury_shell_vars
                },
                'Venus': {
                    'position': None,  # Will be populated during animation
                    'shell_vars': venus_shell_vars
                },
                'Earth': {
                    'position': None,  # Will be populated during animation
                    'shell_vars': earth_shell_vars
                },
                'Moon': {
                    'position': None,  # Will be populated during animation
                    'shell_vars': moon_shell_vars
                },
                'Mars': {
                    'position': None,  # Will be populated during animation
                    'shell_vars': mars_shell_vars
                },
                'Jupiter': {
                    'position': None,  # Will be populated during animation
                    'shell_vars': jupiter_shell_vars
                },
                'Saturn': {
                    'position': None,  # Will be populated during animation
                    'shell_vars': saturn_shell_vars
                },
                'Uranus': {
                    'position': None,  # Will be populated during animation
                    'shell_vars': uranus_shell_vars
                },
                'Neptune': {
                    'position': None,  # Will be populated during animation
                    'shell_vars': neptune_shell_vars
                },
                'Pluto': {
                    'position': None,  # Will be populated during animation
                    'shell_vars': pluto_shell_vars
                },
                'Eris': {
                    'position': None,  # Will be populated during animation
                    'shell_vars': eris_shell_vars
                },
                'Planet 9': {
                    'position': None,  # Will be populated during animation
                    'shell_vars': planet9_shell_vars
                }
            }

            # Create date lists for each selected object
            dates_lists = {}
            for obj in objects:

                # For satellites specifically, even if they have orbital parameters, 
                # we should always fetch their actual position data
                if obj['var'].get() == 1 and obj['name'] != center_object_name:

                    # Check if this is a satellite of a planet
                    is_satellite = False
                    parent_planet = None
                    for planet, moons in parent_planets.items():
                        if obj['name'] in moons:
                            is_satellite = True
                            parent_planet = planet  # Use 'planet' to match the loop variable
                            break

                    is_parent = obj['name'] in parent_planets    
                    
                                        # Get object type (with fallback for backward compatibility)
                    obj_type = drawn_object_type(obj, None)   # L-510: a small body's by its database e
                            
                    if obj_type == 'trajectory':
                        # Time-bounded paths
                        # Check if object has specific start/end dates
                        # L-476: a planned entry's are its plan's span; around the Sun
                        # plot_actual_orbits draws it by the plan and not by these dates
                        span_start, span_end = path_drawing.entry_span(obj)
                        if span_start and span_end:
                            # Use object-specific dates
                            start_date, end_date = span_start, span_end
                        else:
                            # Use GUI settings for objects without specific dates (like 3I/ATLAS)
                            start_date = settings['start_date']
                            end_date = settings['end_date']
                            
                    #    total_days = (end_date - start_date).days
                        # Use total_seconds() to preserve fractional days
                        total_days = (end_date - start_date).total_seconds() / 86400
                        
                        if total_days <= 0:
                            # Use requested days from GUI
                            requested_days = settings['days_to_plot']
                            end_date = start_date + timedelta(days=requested_days)
                            total_days = requested_days
                            
                        num_points = int(trajectory_points) + 1
                        dates_list = [start_date + timedelta(days=float(d)) 
                                    for d in np.linspace(0, total_days, num=num_points)]
                        
                    # Check if this object is a satellite of the current center              
                    # (regardless of object_type - e.g., Pluto is 'orbital' but orbits the barycenter)
                    elif obj['name'] in parent_planets.get(center_object_name, []):
                        # Moons/orbiters of the center object - use satellite settings
                        num_points = int(satellite_points) + 1
                        actual_days_to_plot = settings['days_to_plot'] 
                        dates_list = [date_obj + timedelta(days=float(d)) 
                                    for d in np.linspace(0, actual_days_to_plot, num=num_points)]

            #        elif obj_type == 'orbital' and obj['name'] in planetary_params:
                    elif obj_type == 'orbital' and obj['name'] in active_planetary_params:      # uses osculating elements

                        # Get the raw days_to_plot value
                        raw_days = int(days_to_plot_entry.get())
                        settings_days = settings['days_to_plot']
                        
                        print(f"  Raw days_to_plot from entry: {raw_days}", flush=True)
                        print(f"  Settings days_to_plot: {settings_days}", flush=True)
                        # ==========================================
                        
                        # Planets, dwarf planets, TNOs
            #            a = planetary_params[obj['name']]['a']
                        a = active_planetary_params[obj['name']]['a']
                        
                        if a > 0:  # Only for elliptical orbits
                            orbital_period_years = np.sqrt(a ** 3)
                            orbital_period_days = orbital_period_years * 365.25
                        else:
                            # Hyperbolic orbit - use a reasonable default span
                            orbital_period_days = 365.25  # 1 year default for trajectories

                        # FIX: Use the actual requested days, don't limit by orbital period
                        requested_days = settings['days_to_plot']
                        # Remove the limitation - let user plot multiple orbits if desired
                        plot_days = requested_days  # NOT min(orbital_period_days, requested_days)
                        
                        # ============ MORE DEBUG #3 ============
                        print(f"  Orbital period: {orbital_period_days:.1f} days", flush=True)
                        print(f"  Requested days: {requested_days}", flush=True)
                        print(f"  Plot days (NO LIMIT): {plot_days}", flush=True)
                        # =======================================
                        
                        # Apply system limits
                        days_until_horizons = (HORIZONS_MAX_DATE - date_obj).days
                        capped_days = min(plot_days, days_until_horizons)
                        
                        # ============ MORE DEBUG #3 ============
                        print(f"  Final days for dates_list: {capped_days}", flush=True)
                        # =======================================
                        
                        num_points = int(settings['orbital_points']) + 1

                        dates_list = [date_obj + timedelta(days=float(d)) 
                                    for d in np.linspace(0, capped_days, num=num_points)]
                        
                        # ============ FINAL DEBUG #3 ============
                        print(f"  Dates list spans: {(dates_list[-1] - dates_list[0]).days} days", flush=True)
                        print(f"  First date: {dates_list[0]}", flush=True)
                        print(f"  Last date: {dates_list[-1]}", flush=True)
                        # ========================================

                    elif obj_type == 'fixed':
                        if obj['name'] == 'Sun':

                            if is_exoplanet_mode:
                                print(f"Skipping Sun in exoplanet animation mode", flush=True)
                                continue

                            if center_object_name != 'Sun':
                                # Sun needs trajectory when viewed from another center (e.g., Earth)
                                requested_days = settings['days_to_plot']
                                num_points = int(orbital_points) + 1
                                dates_list = [date_obj + timedelta(days=float(d)) 
                                            for d in np.linspace(0, requested_days, num=num_points)]
                                print(f"Sun needs trajectory relative to {center_object_name}", flush=True)
                            else:
                                # Sun at origin doesn't need trajectory
                                dates_list = [date_obj]
                        else:
                            # Other fixed objects only need single date
                            dates_list = [date_obj]
                            print(f"Fixed object {obj['name']}: single date point", flush=True)

                    elif obj_type == 'lagrange_point':
                        # Lagrange points need dates to show their co-orbital motion
                #        requested_days = int(get_end_date_from_gui()) - int(get_date_from_gui())
                        requested_days = settings['days_to_plot']  # Use settings instead of bad calculation
                        num_points = int(settings['orbital_points']) + 1  # Use settings
                        num_points = int(orbital_points) + 1  # Changed from planet_interval_divisor
                        dates_list = [date_obj + timedelta(days=float(d)) for d in np.linspace(0, requested_days, num=num_points)]

                    else:
                        print(f"ERROR: No handler for object type '{obj_type}' for {obj['name']}", flush=True)
                        dates_list = [date_obj]

                    # Store the dates list
                    dates_lists[obj['name']] = dates_list

                    # Debug output
                    if dates_list and len(dates_list) > 1:
                        print(f"{obj['name']} ({obj_type}): {len(dates_list)} dates from {dates_list[0]} to {dates_list[-1]} ({(dates_list[-1] - dates_list[0]).days} days)", flush=True)

            # Fetch positions for selected objects on the chosen date
            positions = {}
            for obj in objects:
        #        if obj['var'].get() == 1:

                if not obj['var'].get():
                    continue
                # System-scope: only same-system objects
                if obj['name'] != center_object_name and obj.get('system_id', 'solar') != center_system_id:
                    continue

                if obj['name'] == 'Planet 9' or obj['id'] == 'planet9_placeholder':
                        # Calculate Planet 9 position directly on its theoretical orbit
                        x, y, z, range_val = calculate_planet9_position_on_orbit()
                        # Create a complete position object
                        obj_data = {
                            'x': x,
                            'y': y,
                            'z': z,
                            'range': range_val,
                            'distance_km': range_val * KM_PER_AU,
                            'distance_lm': range_val * LIGHT_MINUTES_PER_AU,
                            'distance_lh': (range_val * LIGHT_MINUTES_PER_AU) / 60,
                            'vx': 0,
                            'vy': 0,
                            'vz': 0,
                            'velocity': 0,
                            'calculated_orbital_period': {
                                'years': np.sqrt(600**3),  # Semi-major axis^1.5
                                'days': np.sqrt(600**3) * 365.25
                            },
                            'known_orbital_period': {
                                'years': np.sqrt(600**3),
                                'days': np.sqrt(600**3) * 365.25
                            },
                            'orbital_period': np.sqrt(600**3)  # Orbital period in years
                        }
                elif obj['name'] == center_object_name:

                        obj_data = {'x': 0, 'y': 0, 'z': 0}
            #    else:
            #            obj_data = fetch_position(obj['id'], date_obj, center_id=center_id, id_type=obj.get('id_type', None))

                else:
                        # Use helio_id for Sun-centered plots if available
                        fetch_id = obj['id']
                        fetch_id_type = obj.get('id_type', None)
                        if center_object_name == 'Sun' and 'helio_id' in obj:
                            fetch_id = obj['helio_id']
                            fetch_id_type = 'smallbody'
                        # L-476 (2026-11-06): an ended mission's marker on its path's
                        # last day, where the website puts it, when the date chosen
                        # is after that day (path_drawing.marker_moment).
                        marker_date, ended = path_drawing.marker_moment(obj, date_obj)
                        if ended:
                            print(f"[{path_drawing.console_word(obj)}] {obj['name']}: marker on its last day, "
                                  f"{marker_date:%Y-%m-%d}", flush=True)
                        pos_report = {}   # L-512 A2: what JPL answered
                        obj_data = fetch_position(fetch_id, marker_date, center_id=center_id, id_type=fetch_id_type,
                                                  report=pos_report)
                        
                        # Thread position timestamp for hover text
                        if obj_data is not None:
                            obj_data['position_date'] = marker_date
                        # L-582: the path's hover says when JPL gave no position
                        path_drawing.no_marker(obj['name'], marker_date
                                               if pos_report.get('outcome') == NO_POSITION else None)

                        # Special case: Orcus at Orcus-Vanth Barycenter - derive from Vanth's position
                        # JPL doesn't have 920090482 as a valid target, but 120090482 (Vanth) works
                        # Orcus is on opposite side of barycenter at 1/mass_ratio of Vanth's distance

                        orcus_needs_derivation = (
                            obj['name'] == 'Orcus' and 
                            center_object_name == 'Orcus-Vanth Barycenter' and
                            (obj_data is None or (obj_data.get('x') == 0 and obj_data.get('y') == 0 and obj_data.get('z') == 0))
                        )
                        if orcus_needs_derivation:

                            print(f"  - Deriving Orcus position from Vanth (mass ratio method)...", flush=True)
                            # Fetch Vanth's position
                            vanth_data = fetch_position('120090482', date_obj, center_id=center_id, id_type=None)
                            if vanth_data and vanth_data.get('x') != 0:
                                # Mass ratio: M_Vanth/M_Orcus = 0.16
                                # Orcus is at -1/mass_ratio * Vanth's position relative to barycenter
                                mass_ratio = 0.16
                                x_orcus = -vanth_data['x'] * mass_ratio
                                y_orcus = -vanth_data['y'] * mass_ratio
                                z_orcus = -vanth_data['z'] * mass_ratio
                                r_orcus = np.sqrt(x_orcus**2 + y_orcus**2 + z_orcus**2)
                                # Velocity: same ratio, opposite direction
                                vx_orcus = -vanth_data.get('vx', 0) * mass_ratio
                                vy_orcus = -vanth_data.get('vy', 0) * mass_ratio
                                vz_orcus = -vanth_data.get('vz', 0) * mass_ratio
                                v_orcus = np.sqrt(vx_orcus**2 + vy_orcus**2 + vz_orcus**2)
                                
                                obj_data = {
                                    'x': x_orcus, 'y': y_orcus, 'z': z_orcus,
                                    'range': r_orcus,
                                    'vx': vx_orcus, 'vy': vy_orcus, 'vz': vz_orcus,
                                    'velocity': v_orcus,
                                    'distance_km': r_orcus * KM_PER_AU,
                                    'distance_lm': r_orcus * LIGHT_MINUTES_PER_AU,
                                    'distance_lh': (r_orcus * LIGHT_MINUTES_PER_AU) / 60,
                                    'derived_from_vanth': True
                                }
                                print(f"  -> Orcus position: ({x_orcus:.7f}, {y_orcus:.7f}, {z_orcus:.7f}) AU, r={r_orcus:.7f} AU (~{r_orcus * KM_PER_AU:.0f} km)", flush=True)

                            else:
                                print(f"  -> Could not fetch Vanth position to derive Orcus", flush=True)

                        # Fallback to analytical position for objects not in Horizons (e.g., 6AC4721)
                        if (obj_data is None and obj['name'] in active_planetary_params and 'MA' in active_planetary_params[obj['name']]
                                and not holds_fallback(obj['name'], pos_report)):   # L-512 A2
                            print(f"  - No JPL data for {obj['name']}, calculating analytical position from MA...", flush=True)
                            elements = active_planetary_params[obj['name']]
                            a = elements.get('a', 0)
                            e = elements.get('e', 0)
                            i_deg = elements.get('i', 0)
                            omega_deg = elements.get('omega', 0)
                            Omega_deg = elements.get('Omega', 0)
                            MA_epoch = elements.get('MA', 0)
                            
                            # Get orbital period
                            if 'orbital_period_days' in elements:
                                orbital_period = elements['orbital_period_days']
                            elif a > 0:
                                orbital_period = np.sqrt(a**3) * 365.25
                            else:
                                orbital_period = 365.25
                            
                            # Get reference epoch
                            if 'epoch' in elements:
                                ref_epoch = _parse_osc_epoch(elements['epoch'])
                                if ref_epoch is None:
                                    print(f"[EPOCH] Could not parse epoch "
                                          f"{elements['epoch']!r}; using J2000 "
                                          f"fallback", flush=True)
                                    ref_epoch = datetime(2000, 1, 1, 12, 0, 0)
                            else:
                                ref_epoch = datetime(2000, 1, 1, 12, 0, 0)
                            
                            # Calculate position
                            delta_days = (date_obj - ref_epoch).total_seconds() / 86400.0
                            n = 360.0 / orbital_period
                            M_deg = (MA_epoch + n * delta_days) % 360.0
                            M_rad = np.radians(M_deg)
                            
                            # Solve Kepler's equation
                            if e > 0.01:
                                E = M_rad if e < 0.8 else np.pi
                                for _ in range(50):
                                    f = E - e * np.sin(E) - M_rad
                                    f_prime = 1 - e * np.cos(E)
                                    if abs(f_prime) < 1e-12:
                                        break
                                    E = E - f / f_prime
                                    if abs(f / f_prime) < 1e-10:
                                        break
                                true_anomaly = 2 * np.arctan2(
                                    np.sqrt(1 + e) * np.sin(E / 2),
                                    np.sqrt(1 - e) * np.cos(E / 2)
                                )
                            else:
                                true_anomaly = M_rad
                            
                            # Position in orbital plane
                            r = a * (1 - e**2) / (1 + e * np.cos(true_anomaly)) if e > 0 else a
                            x_orb = r * np.cos(true_anomaly)
                            y_orb = r * np.sin(true_anomaly)
                            
                            # Rotation angles
                            i_rad = np.radians(i_deg)
                            omega_rad = np.radians(omega_deg)
                            Omega_rad = np.radians(Omega_deg)
                            
                            # Apply rotations
                            x1 = x_orb * np.cos(omega_rad) - y_orb * np.sin(omega_rad)
                            y1 = x_orb * np.sin(omega_rad) + y_orb * np.cos(omega_rad)
                            x2 = x1
                            y2 = y1 * np.cos(i_rad)
                            z2 = y1 * np.sin(i_rad)
                            x_final = x2 * np.cos(Omega_rad) - y2 * np.sin(Omega_rad)
                            y_final = x2 * np.sin(Omega_rad) + y2 * np.cos(Omega_rad)
                            z_final = z2
                            
                            # Velocity (vis-viva)
                            GM_sun = 2.959122e-4
                            v_au_day = np.sqrt(GM_sun * (2/r - 1/a)) if a > 0 else 0
                            
                            obj_data = {
                                'x': x_final, 'y': y_final, 'z': z_final,
                                'range': r,
                                'velocity': v_au_day,
                                'distance_km': r * KM_PER_AU,
                                'distance_lm': r * LIGHT_MINUTES_PER_AU,
                                'distance_lh': (r * LIGHT_MINUTES_PER_AU) / 60,
                                'analytical_position': True
                            }
                            print(f"  -> Analytical position: x={x_final:.4f}, y={y_final:.4f}, z={z_final:.4f} AU (r={r:.3f} AU)", flush=True)                        

                        # DEBUG: Check what obj_data contains before assignment
                        if obj['name'] == 'Orcus':
                            print(f"  [DEBUG] About to assign Orcus position: {obj_data}", flush=True)

                positions[obj['name']] = obj_data

                    # Store positions for planets with shells
                if obj['name'] in planets_with_shells and obj_data and 'x' in obj_data:
                        planets_with_shells[obj['name']]['position'] = (obj_data['x'], obj_data['y'], obj_data['z'])

            # Print planet positions in the console
            print_planet_positions(positions)

            if scale_var.get() == 'Auto':
                selected_objects = [obj for obj in objects if obj['var'].get() == 1]

                # L-385: None when nothing orbits, so the shells alone can
                # size the view; the 1 AU default is applied after them.
                axis_range = calculate_axis_range_from_orbits(
            #        selected_objects, positions, planetary_params, 
                    selected_objects, positions, active_planetary_params,

                    parent_planets, center_object_name, none_if_empty=True
    )

            else:
                try:
                    custom_scale = float(custom_scale_entry.get())
                    axis_range = [-custom_scale, custom_scale]
                except ValueError:
                    output_label.config(text="Invalid custom scale value.")
                    progress_bar.stop()
                    return

            # Manual grid spacing (dtick) override -- item 19.3. Blank/0 -> None
            # (auto_dtick handles it); a positive value overrides the grid on
            # the static plot (S1) and the exoplanet static plot (S3) below.
            # Applies under Auto and Manual scale alike (both yield a range).
            try:
                _cd = float(custom_dtick_entry.get().strip())
                custom_dtick = _cd if _cd > 0 else None
            except (ValueError, AttributeError):
                custom_dtick = None

            # Create Plotly figure
            fig = go.Figure()

            # Add hover toggle buttons
            fig = add_hover_toggle_buttons(fig)

            # (2b) Sun position for shell rendering (sun_position threading, D2).
            # One producer for both pipelines (resolve_shell_sun_position).
            # Must be available regardless of Sun checkbox state.
            # Reused later by comet tails section.
            _sun_pos_tuple = resolve_shell_sun_position(
                center_object_name, positions.get('Sun'), date_obj, center_id)
            # L-322 Stage D, patch D3: Earth's axis and tilt are drawn for
            # this date (earth_pole_of_date.py), set here for the shells.
            import earth_pole_of_date
            earth_pole_of_date.set_scene_date(date_obj)

            # (2c) Center-body shell dispatch -- one implementation for both
            # pipelines (add_center_body_shells). The returned axis_range
            # carries the shell auto-scale override (live in the static
            # pipeline; Auto scale fits the outermost shell).
            fig, center_shells_added, axis_range = add_center_body_shells(
                fig, center_object_name, sun_shell_vars,
                get_planet_shell_vars_map(), _sun_pos_tuple,
                scale_var.get(), axis_range)
            if axis_range is None:
                # L-385: nothing orbits and no shell is drawn.
                print("No orbit or shell to size the view; using default range", flush=True)
                axis_range = [-1, 1]

            # (2a) The explicit center-marker block that lived here was REMOVED.
            # It was the second of two center-marker mechanisms (ledger N3: two
            # origin markers when body checked + centered + no shells). The
            # canonical mechanism is the object loop below, which renders the
            # center body unconditionally via add_celestial_object (full hover,
            # CENTER_MARKER_SIZE) -- the render Mode-5 testing approved.

            # (2d) Shared planet -> shell-vars mapping (one source, both pipelines)
            planet_shell_vars = get_planet_shell_vars_map()

            # Add Sun direction indicator for non-center planets with shells
            for planet_name, planet_data in planets_with_shells.items():
                is_center = (center_object_name == planet_name)
                
                # Modified condition: allow shells for any planet, not just the center
                if planet_name in planet_shell_vars:
                    # For center planet, position at (0,0,0)
                    if is_center and not center_shells_added:
                        print(f"\nAdding shells for center planet {planet_name}", flush=True)
                        # (2.5) Unified dispatch direct (is_center here, so
                        # center_object == planet_name -- identical to the
                        # retired wrapper's hardcode).
                        fig = create_celestial_body_visualization(
                            fig,
                            planet_name,
                            planet_shell_vars[planet_name],
                            center_position=(0, 0, 0),
                            sun_position=_sun_pos_tuple,
                            object_type=planet_name,
                            center_object=center_object_name,
                        )
                    # For non-center planets, use their actual positions
                    elif not is_center and 'position' in planet_data and planet_data['position'] is not None:
                        # Check if any shell for this planet is selected
                        if any(var.get() == 1 for var in planet_shell_vars[planet_name].values()):
                            print(f"\nAdding shells for non-center planet {planet_name}", flush=True)
                            
                            # Always add the planet shells
                            # (2.5) Unified dispatch direct. center_object is
                            # now the TRUE plot center (the retired wrapper
                            # hardcoded center_object=planet_name) -- the
                            # Phase-D correction its own comment promised.
                            # Affects only sun-direction indicator suppression
                            # logic for non-center shells. [render-gated]
                            fig = create_celestial_body_visualization(
                                fig,
                                planet_name,
                                planet_shell_vars[planet_name],
                                center_position=planet_data['position'],
                                sun_position=_sun_pos_tuple,
                                object_type=planet_name,
                                center_object=center_object_name,
                            )

            # Add Sun shells when viewing from non-Sun center (unified dispatch)
            if center_object_name != 'Sun':
                if any(var.get() == 1 for var in sun_shell_vars.values()):
                    if 'Sun' in positions and positions['Sun'] is not None:
                        sun_pos_dict = positions['Sun']
                        sun_position = (sun_pos_dict['x'], sun_pos_dict['y'], sun_pos_dict['z'])
                        print(f"\nAdding Sun shells at offset position {sun_position}", flush=True)
                        fig = create_celestial_body_visualization(
                            fig, 'Sun', sun_shell_vars,
                            center_position=sun_position,
                            sun_position=(0, 0, 0),  # Sun points at itself = suppressed
                            object_type='Sun',
                            center_object=center_object_name,
                        )

            selected_planets = [
                obj['name'] for obj in objects
                if obj['var'].get() == 1
                and obj['name'] != center_object_name
                and obj.get('system_id', 'solar') == center_system_id
            ]

            # Pass center_object_name to plot_actual_orbits

            plot_actual_orbits(fig, selected_planets, dates_lists, center_id=center_id, show_lines=True, center_object_name=center_object_name, show_closest_approach=show_closest_approach_var.get())

            # ADD PLOTTED PERIOD OVERLAY FOR TRAJECTORY OBJECTS (yellow highlight)
            # This shows the GUI-selected date range overlaid on the full mission
            trajectory_objects = [obj for obj in selected_objects 
                                 if drawn_object_type(obj) == 'trajectory'   # L-510
                                 and obj['name'] != center_object_name]
            
            if trajectory_objects:
                print(f"\n[PLOTTED PERIOD] Adding yellow overlay for {len(trajectory_objects)} trajectory objects...", flush=True)
                
                for obj in trajectory_objects:
                    obj_name = obj['name']
                    
                    # Get mission bounds
                    span_start, span_end = path_drawing.entry_span(obj)   # L-476: a planned entry's span is its plan's
                    mission_start = span_start or settings['start_date']
                    mission_end = span_end or settings['end_date']
                    
                    # Calculate plotted period (GUI dates clipped to mission bounds)
                    plot_start = max(settings['start_date'], mission_start)
                    plot_end = min(settings['end_date'], mission_end)
                    
                    # Skip if plotted period doesn't overlap with mission
                    if plot_start >= plot_end:
                        print(f"[PLOTTED PERIOD] {obj_name}: No overlap with mission dates, skipping", flush=True)
                        continue
                    
                    # Calculate dates for plotted period
                    plot_days = (plot_end - plot_start).total_seconds() / 86400
                    num_points = int(trajectory_points) + 1
                    plotted_dates = [plot_start + timedelta(days=float(d)) 
                                    for d in np.linspace(0, plot_days, num=num_points)]
                    
                    # Use helio_id for Sun-centered plots if available
                    fetch_id = obj['id']
                    fetch_id_type = obj.get('id_type')
                    if center_object_name == 'Sun' and 'helio_id' in obj:
                        fetch_id = obj['helio_id']
                        fetch_id_type = 'smallbody'
                                        
                    # Fetch trajectory for plotted period
                    trajectory = fetch_trajectory(fetch_id, plotted_dates, center_id=center_id, id_type=fetch_id_type,
                                                 start_date=span_start, end_date=span_end)
                    
                    # ORCUS TRAJECTORY DERIVATION: JPL doesn't support 920090482 as query target
                    # Derive Orcus trajectory from Vanth using mass ratio
                    if obj_name == 'Orcus' and center_object_name == 'Orcus-Vanth Barycenter':
                        # Check if trajectory is all zeros (JPL returns zeros for invalid target)
                        traj_all_zeros = trajectory and all(
                            (pos is None or (pos.get('x', 0) == 0 and pos.get('y', 0) == 0 and pos.get('z', 0) == 0))
                            for pos in trajectory
                        )
                        if not trajectory or traj_all_zeros:
                            print(f"  - Deriving Orcus trajectory from Vanth (mass ratio method)...", flush=True)
                            # Fetch Vanth trajectory - ID 120090482 works correctly
                            vanth_trajectory = fetch_trajectory('120090482', plotted_dates, center_id=center_id, id_type=None)
                            if vanth_trajectory:
                                mass_ratio = 0.16  # Vanth/Orcus mass ratio
                                trajectory = []
                                for vanth_pos in vanth_trajectory:
                                    if vanth_pos and vanth_pos.get('x') != 0:
                                        # Orcus is opposite Vanth relative to barycenter, scaled by mass ratio
                                        trajectory.append({
                                            'x': -vanth_pos['x'] * mass_ratio,
                                            'y': -vanth_pos['y'] * mass_ratio,
                                            'z': -vanth_pos['z'] * mass_ratio
                                        })
                                    else:
                                        trajectory.append({'x': 0, 'y': 0, 'z': 0})
                                print(f"  -> Derived {len(trajectory)} Orcus positions from Vanth", flush=True)

                    if trajectory:
                        x = [pos['x'] for pos in trajectory if pos is not None]
                        y = [pos['y'] for pos in trajectory if pos is not None]
                        z = [pos['z'] for pos in trajectory if pos is not None]
                        
                        if x:
                            period_legend_group = f"{obj_name}_plotted_period"
                            fig.add_trace(
                                go.Scatter3d(
                                    x=x,
                                    y=y,
                                    z=z,
                                    mode='lines',
                                    line=dict(color='yellow', width=2),
                                    opacity=1.0,
                                    name=f"{obj_name} Plotted Period",
                                    hoverinfo='skip',
                                    legendgroup=period_legend_group,
                                    showlegend=True
                                )
                            )

                            # Single info marker for plotted period
                            period_info_idx = len(x) // 2
                            fig.add_trace(
                                go.Scatter3d(
                                    x=[x[period_info_idx]],
                                    y=[y[period_info_idx]],
                                    z=[z[period_info_idx]],
                                    mode='markers',
                                    marker=dict(size=8, color='yellow', symbol='cross',
                                                opacity=1.0, line=dict(color='white', width=2)),
                                    name='',
                                    text=[f"{obj_name} Plotted Period"],
                                    customdata=[f"{obj_name} Plotted Period"],
                                    hovertemplate='%{text}<extra></extra>',
                                    legendgroup=period_legend_group,
                                    showlegend=False
                                )
                            )

                            print(f"[PLOTTED PERIOD] {obj_name}: {len(x)} points from {plot_start.strftime('%Y-%m-%d')} to {plot_end.strftime('%Y-%m-%d')}", flush=True)
                            
                            # Add yellow closest approach marker for Plotted Period
                            if show_closest_approach_var.get():
                                from apsidal_markers import add_closest_approach_marker
                                
                                # Build positions_dict from trajectory data
                                positions_dict = {}
                                for i in range(len(x)):
                                    if i < len(plotted_dates):
                                        positions_dict[plotted_dates[i].isoformat()] = {
                                            'x': x[i],
                                            'y': y[i],
                                            'z': z[i]
                                        }
                                
                                add_closest_approach_marker(
                                    fig=fig,
                                    positions_dict=positions_dict,
                                    obj_name=obj_name,
                                    center_body=center_object_name,
                                    color_map=color_map,
                                    date_range=(plotted_dates[0], plotted_dates[-1]) if plotted_dates else None,
                                    marker_color='yellow',  # Yellow for Plotted Period
                                    obj_info=obj,
                                    trace_qualifier='Plotted Period',
                                )

            positions = {}

            for obj in objects:
                if not obj['var'].get():
                    continue
                # Only fetch positions for same-system objects
                if obj['name'] != center_object_name and obj.get('system_id', 'solar') != center_system_id:
                    continue
                
                if obj['name'] == center_object_name:
                    obj_data = {'x': 0, 'y': 0, 'z': 0}

        #        else:
        #            obj_data = fetch_position(obj['id'], date_obj, center_id=center_id, id_type=obj.get('id_type', None))
                
                else:
                    # Use helio_id for Sun-centered plots if available
                    fetch_id = obj['id']
                    fetch_id_type = obj.get('id_type', None)
                    if center_object_name == 'Sun' and 'helio_id' in obj:
                        fetch_id = obj['helio_id']
                        fetch_id_type = 'smallbody'
                    # L-476 (2026-11-06): an ended mission's marker on its path's
                    # last day, as in the loop above.
                    marker_date, ended = path_drawing.marker_moment(obj, date_obj)
                    if ended:
                        print(f"[{path_drawing.console_word(obj)}] {obj['name']}: marker on its last day, "
                              f"{marker_date:%Y-%m-%d}", flush=True)
                    pos_report = {}   # L-512 A2: what JPL answered
                    obj_data = fetch_position(fetch_id, marker_date, center_id=center_id, id_type=fetch_id_type,
                                              report=pos_report)

                    # Thread position timestamp for hover text
                    if obj_data is not None:
                        obj_data['position_date'] = marker_date
                    # L-582: the path's hover says when JPL gave no position
                    path_drawing.no_marker(obj['name'], marker_date
                                           if pos_report.get('outcome') == NO_POSITION else None)

                    # Special case: Orcus at Orcus-Vanth Barycenter - derive from Vanth's position
                    orcus_needs_derivation = (
                        obj['name'] == 'Orcus' and 
                        center_object_name == 'Orcus-Vanth Barycenter' and
                        (obj_data is None or (obj_data.get('x') == 0 and obj_data.get('y') == 0 and obj_data.get('z') == 0))
                    )
                    if orcus_needs_derivation:
                        print(f"  - Deriving Orcus position from Vanth (mass ratio method)...", flush=True)
                        vanth_data = fetch_position('120090482', date_obj, center_id=center_id, id_type=None)
                        if vanth_data and vanth_data.get('x') != 0:
                            mass_ratio = 0.16
                            x_orcus = -vanth_data['x'] * mass_ratio
                            y_orcus = -vanth_data['y'] * mass_ratio
                            z_orcus = -vanth_data['z'] * mass_ratio
                            r_orcus = np.sqrt(x_orcus**2 + y_orcus**2 + z_orcus**2)
                            vx_orcus = -vanth_data.get('vx', 0) * mass_ratio
                            vy_orcus = -vanth_data.get('vy', 0) * mass_ratio
                            vz_orcus = -vanth_data.get('vz', 0) * mass_ratio
                            v_orcus = np.sqrt(vx_orcus**2 + vy_orcus**2 + vz_orcus**2)
                            obj_data = {
                                'x': x_orcus, 'y': y_orcus, 'z': z_orcus,
                                'range': r_orcus,
                                'vx': vx_orcus, 'vy': vy_orcus, 'vz': vz_orcus,
                                'velocity': v_orcus,
                                'distance_km': r_orcus * KM_PER_AU,
                                'distance_lm': r_orcus * LIGHT_MINUTES_PER_AU,
                                'distance_lh': (r_orcus * LIGHT_MINUTES_PER_AU) / 60,
                                'derived_from_vanth': True
                            }
                            print(f"  -> Orcus: r={r_orcus:.7f} AU (~{r_orcus * KM_PER_AU:.0f} km)", flush=True)

                # Fallback for objects without JPL ephemeris (e.g., MK2, 6AC4721)
            #    ANALYTICAL_POSITION_FALLBACK = ['MK2', 'Xiangliu', 'Vanth', 'Weywot', '6AC4721']
                ANALYTICAL_POSITION_FALLBACK = ['MK2', 'Xiangliu', 'Vanth', '6AC4721']  # Weywot removed - JPL data works at Quaoar; Gonggong removed 2026-10-23 (L-470): no failure on record; the maintenance run is the test
                # L-512 A2: obj_data is None only after the fetch above, so pos_report is this body's.
                if obj_data is None and obj['name'] in ANALYTICAL_POSITION_FALLBACK and not holds_fallback(obj['name'], pos_report):
                    from orbital_elements import planetary_params
                    if obj['name'] in planetary_params:
                        elements = planetary_params[obj['name']]
                        a = elements.get('a', 0)
                        e = elements.get('e', 0)
                        i_deg = elements.get('i', 0)
                        omega_deg = elements.get('omega', 0)
                        Omega_deg = elements.get('Omega', 0)
                        
                        # Get orbital period - calculate from a if not provided
                        if 'orbital_period_days' in elements:
                            orbital_period = elements['orbital_period_days']
                        elif a > 0:
                            orbital_period = np.sqrt(a**3) * 365.25
                        else:
                            orbital_period = 12.4  # Default fallback
                        
                        # Reference epoch and mean anomaly
                        # Use object's values if available, else J2000 with MA=0
                        if 'MA' in elements and 'epoch' in elements:
                            MA_epoch = elements['MA']
                            ref_epoch = _parse_osc_epoch(elements['epoch'])
                            if ref_epoch is None:
                                print(f"[EPOCH] Could not parse epoch "
                                      f"{elements['epoch']!r}; using J2000 "
                                      f"fallback", flush=True)
                                ref_epoch = datetime(2000, 1, 1, 12, 0, 0)
                        else:
                            MA_epoch = 0.0
                            ref_epoch = datetime(2000, 1, 1, 12, 0, 0)
                        
                        delta_days = (date_obj - ref_epoch).total_seconds() / 86400.0
                        
                        # Mean motion and current mean anomaly
                        n = 360.0 / orbital_period
                        M_deg = (MA_epoch + n * delta_days) % 360.0
                        M_rad = np.radians(M_deg)
                        
                        # Solve Kepler's equation if e > 0.01
                        if e > 0.01:
                            E = M_rad if e < 0.8 else np.pi
                            for _ in range(50):
                                f = E - e * np.sin(E) - M_rad
                                f_prime = 1 - e * np.cos(E)
                                if abs(f_prime) < 1e-12:
                                    break
                                E = E - f / f_prime
                                if abs(f / f_prime) < 1e-10:
                                    break
                            true_anomaly = 2 * np.arctan2(
                                np.sqrt(1 + e) * np.sin(E / 2),
                                np.sqrt(1 - e) * np.cos(E / 2)
                            )
                        else:
                            true_anomaly = M_rad
                        
                        # Position in orbital plane
                        r = a if e == 0 else a * (1 - e**2) / (1 + e * np.cos(true_anomaly))
                        x_orb = r * np.cos(true_anomaly)
                        y_orb = r * np.sin(true_anomaly)
                        
                        # Apply 3D rotations
                        i_rad = np.radians(i_deg)
                        omega_rad = np.radians(omega_deg)
                        Omega_rad = np.radians(Omega_deg)
                        
                        x1 = x_orb * np.cos(omega_rad) - y_orb * np.sin(omega_rad)
                        y1 = x_orb * np.sin(omega_rad) + y_orb * np.cos(omega_rad)
                        x2 = x1
                        y2 = y1 * np.cos(i_rad)
                        z2 = y1 * np.sin(i_rad)
                        x_final = x2 * np.cos(Omega_rad) - y2 * np.sin(Omega_rad)
                        y_final = x2 * np.sin(Omega_rad) + y2 * np.cos(Omega_rad)
                        
                        obj_data = {'x': x_final, 'y': y_final, 'z': z2}
                        print(f"  [ANALYTICAL] Calculated position for {obj['name']}: ({x_final:.6f}, {y_final:.6f}, {z2:.6f}) AU", flush=True)
                
                positions[obj['name']] = obj_data

            # ADD THIS: Convert positions to the format needed by idealized_orbits
            # L-431 build 2 / L-401: 'record' carries the whole position
            # record, with its uncertainty for the date, so an orbit's markers
            # print their distances to the same digits as the body's hover.
            current_positions = {}
            for obj_name, pos_data in positions.items():
                if pos_data and 'x' in pos_data:
                    current_positions[obj_name] = {
                        'x': pos_data['x'],
                        'y': pos_data['y'],
                        'z': pos_data['z'],
                        'record': pos_data,
                    }

            for obj in objects:
                # Check system membership
                same_system = obj.get('system_id', 'solar') == center_system_id
                
                # Only plot center or same-system checked objects
                # Skip exoplanet objects - they're handled in dedicated exoplanet block
                if obj.get('object_type') in ['exoplanet', 'exo_host_star', 'exo_binary_star', 'exo_barycenter']:
                    continue

                if obj['name'] == center_object_name or (obj['var'].get() == 1 and same_system):

                    obj_data = positions.get(obj['name'])
                    if not obj_data:
                        continue

                    obj_data = positions.get(obj['name'])
                    if obj_data:
                        marker_size = DEFAULT_MARKER_SIZE
                        if obj['name'] == center_object_name:
                            marker_size = CENTER_MARKER_SIZE
                        elif obj['name'] == 'Moon' and center_object_name == 'Earth':
                            marker_size = DEFAULT_MARKER_SIZE
                        add_celestial_object(fig, 
                                             obj_data, 
                                             obj['name'], 
                                             obj['color'], 
                                             obj['symbol'], 
                                             marker_size=marker_size, 
                                             hover_data=hover_data,
                                             center_object_name=center_object_name,
                                             params=active_planetary_params
                                             )  

            # =================================================================
            # CELESTIAL SPHERE: Star background and grid traces
            # =================================================================
            # Stars and grid are added AFTER all solar system traces but BEFORE
            # the trace reordering step that puts the center marker on top.
            # Sphere radius = current axis_range magnitude.
 
            # Celestial sphere: star background + coordinate grid
            if (star_background_var.get() or celestial_grid_var.get()
                    or constellation_names_var.get() ):
                add_celestial_sphere_traces(
                    fig, axis_range,
                    show_stars=star_background_var.get(),
                    show_names=star_names_var.get(),
                    show_grid=celestial_grid_var.get(),
                    show_labels=celestial_grid_labels_var.get(),
                    show_constellation_names=constellation_names_var.get()
                )
                
            # Rearrange traces to ensure the center marker is on top
            center_trace_name = center_object_name  # This should match the 'name' parameter of your center marker trace

            # Extract center traces
            center_traces = [trace for trace in fig.data if trace.name == center_trace_name]

            # Extract all other traces
            other_traces = [trace for trace in fig.data if trace.name != center_trace_name]

            # Reassign fig.data with center traces at the end
            fig.data = tuple(other_traces + center_traces)

            # Find the section in plot_objects() where the figure layout is updated
            # Replace the existing title line with this enhanced version:

            # Calculate the end date for the title based on orbit data range
            try:

                # Get the dates directly
                start_date = get_date_from_gui()
                end_date = get_end_date_from_gui()

                days_to_plot = int(days_to_plot_entry.get())
                
                # Format the title with date range
                if days_to_plot == 0:
                    # If no days to plot, just show the single date
                    title_text = f"Paloma's Orrery for {start_date.strftime('%B %d, %Y %H:%M')} UTC"
                else:
                    # Show date range for orbit data
                    title_text = f"Paloma's Orrery for {start_date.strftime('%B %d, %Y %H:%M')} through {end_date.strftime('%B %d, %Y %H:%M')} UTC"
            except ValueError:
                # Fallback to original format if end_date is invalid
                title_text = f"Paloma's Orrery for {date_obj.strftime('%B %d, %Y %H:%M')} UTC"

            # Update the figure layout section to use the new title:
            fig.update_layout(

                scene=build_scene(
                    axis_range,
                    camera=get_default_camera(),
                    domain=dict(x=[0.2, 1.0], y=[0.0, 1.0]),
                    auto_dtick=True,
                    autorange=False,
                    dtick=custom_dtick,   # item 19.3 manual override (None -> auto)
                ),

                paper_bgcolor='black',
                plot_bgcolor='black',
                title_font_color='white',
                font_color='white',
                title=title_text,  # Use the calculated title with date range
                showlegend=True,
                legend=dict(
                    font=dict(color='white'),
                    x=1,
                    y=1,
                    xanchor='left',
                    yanchor='top'
                ),

                margin=dict(l=75, r=50, t=80, b=50),

                annotations=[

                    # NEW: Coordinate System explanation box
                    dict(

                        text=(
                            "<b>Ecliptic Coordinates (J2000):</b><br><br>"

                            "<b>+X:</b> Vernal equinox (VE marker, RA=0h)<br><br>"

                            + "<b>+Z:</b> Ecliptic North (NEP)<br>"
                            + ("<i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(For exoplanets: line of sight from star to Earth)</i><br><br>" 
                            if is_exoplanet_mode else "<br>")

                            + "<b>XY plane:</b> Ecliptic<br>"
                            + ("<i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(For exoplanets: sky plane, perpendicular to line of sight)</i><br><br>" 
                            if is_exoplanet_mode else "<br>")

                            # L-420: the circles' own lines moved to a hover cross on
                            # each circle (star_sphere_builder.py). Tony, 2026-10-06.
                            + "<i>Enable Celestial Grid to see the coordinate circles;<br>hover the + on each circle to see what it is</i>"
                        ),                       

                        xref='paper',
                        yref='paper',
                        x=-0.04,
                        y=0.80,  
                        showarrow=False,
                        font=dict(size=11, color='white'),
                        align='left',
                        xanchor='left',
                        yanchor='top',
                        bgcolor='rgba(0, 0, 0, 0.3)',
                        bordercolor='white',
                        borderwidth=1,
                        borderpad=4
                    ),

                    dict(
                        text="<a href='https://tonylquintanilla.github.io/palomas_orrery/'>Paloma's Orrery GitHub Page</a>",
                        xref='paper',
                        yref='paper',
                        x=0,
                        y=0.4,
                        showarrow=False,
                        font=dict(size=12, color='white'),
                        align='left',
                        xanchor='left',
                        yanchor='top'
                    ),                    
                    dict(
                        text="<a href='https://sites.google.com/view/tony-quintanilla/home'>Paloma's Orrery Web Site</a>",
                        xref='paper',
                        yref='paper',
                        x=0,
                        y=0.45,
                        showarrow=False,
                        font=dict(size=12, color='white'),
                        align='left',
                        xanchor='left',
                        yanchor='top'
                    ),                    
                    dict(
                        text="<a href='https://ssd.jpl.nasa.gov/horizons/app.html#/' target='_blank'>JPL Horizons</a>",
                        xref='paper',
                        yref='paper',
                        x=0,
                        y=0.35,
                        showarrow=False,
                        font=dict(size=12, color='white'),
                        align='left',
                        xanchor='left',
                        yanchor='top'
                    ),
                    dict(
                        text="<a href='https://www.nasa.gov/' target='_blank'>NASA</a>",
                        xref='paper',
                        yref='paper',
                        x=0,
                        y=0.3,
                        showarrow=False,
                        font=dict(size=12, color='white'),
                        align='left',
                        xanchor='left',
                        yanchor='top'
                    ),
                    dict(
                        text="Click on the legend items to<br>"
                            "toggle them off and back on.",
                        xref='paper',
                        yref='paper',
                        x=0.95,
                        y=1.08,
                        showarrow=False,
                        font=dict(size=12, color='white'),
                        align='left',
                        xanchor='left',
                        yanchor='top'
                    ),
                ]
            )

            # 5. Collect user-checked objects for orbits
            selected_objects = [obj['name'] for obj in objects if obj['var'].get() == 1]
            
            # 6. Plot idealized orbits using your new logic
            plot_idealized_orbits(fig, selected_objects, center_id=center_object_name, 
                                    objects=objects, 
                                    planetary_params=active_planetary_params,  # <--- Use the updated params
                                    parent_planets=parent_planets, color_map=color_map, 
                                    date=date_obj, days_to_plot=settings['days_to_plot'],
                                    current_positions=current_positions, 
                                    fetch_position=fetch_position,
                                    show_apsidal_markers=show_apsidal_markers_var.get(),
                                    parent_window=root
                                    )

            # ---- Capability B: CAD perigee marker (precision close approach) ----
            # ---- Capability C: Hyperbolic osculating orbit ----------------------
            # Called when center is a major body (not Sun) and apsidal markers enabled
            if center_object_name != 'Sun' and show_apsidal_markers_var.get():
                _add_close_approach_extras(
                    fig=fig,
                    selected_objects=selected_objects,
                    objects=objects,
                    center_object_name=center_object_name,
                    color_map=color_map,
                    date_obj=date_obj,
                    settings=settings,
                    show_apsidal_markers=show_apsidal_markers_var.get(),
                    parent_window=root,
                )

            # ---- Capability D: Perihelion osculating orbit (Sun-centered) --------
            if center_object_name == 'Sun' and show_apsidal_markers_var.get():
                _add_perihelion_osculating_orbit(
                    fig=fig,
                    selected_objects=selected_objects,
                    objects=objects,
                    color_map=color_map,
                    date_obj=date_obj,
                    show_apsidal_markers=show_apsidal_markers_var.get(),
                    parent_window=root,
                )

            # ---- Spacecraft Encounter Markers (Mode 2: pairwise detection) --------
            # Only fires for Sun-centered plots where both objects are heliocentric
        #    if center_object_name == 'Sun' and show_closest_approach_var.get():
            # ---- Spacecraft Encounter Markers (tagged encounter data) --------
            if show_closest_approach_var.get():                
                _add_spacecraft_encounter_markers(
                    fig=fig,
                    selected_objects=selected_objects,
                    objects=objects,
                    dates_lists=dates_lists,
                    center_object_name=center_object_name,
                    center_id=center_id,
                    color_map=color_map,
                    show_closest_approach=show_closest_approach_var.get(),
                )

        # ============ EXOPLANET ORBITS ============
            # Plot exoplanet systems if any exoplanet objects are selected           
            
            if exo_objects or exo_host_stars:
                # Override center object for exoplanet systems
                exo_systems = set()
                for obj in exo_objects + exo_host_stars:
                    system_id = obj.get('system_id')
                    if system_id:
                        exo_systems.add(system_id)
                
                # Override center to host star -- using explict star as center object selection instead
            #    if exo_systems:
            #        first_system_id = list(exo_systems)[0]
            #        system = get_system(first_system_id)
            #        if system:
            #            center_object_name = system['host_star']['name']
            #            print(f"\n[EXOPLANET MODE] Center: {center_object_name}")
                
                try:
                    # Determine which system(s) are selected
                    exo_systems = set()

                    for obj in exo_objects + exo_host_stars:
                        system_id = obj.get('system_id')
                        if system_id:
                            exo_systems.add(system_id)
                    
                    # Plot each system
                    for system_id in exo_systems:
                        system = get_system(system_id)
                        if not system:
                            continue
                        
                        # Get objects for this system
                #        system_planets = [obj for obj in exo_objects 
                #                        if obj.get('system_id') == system_id]
                        
                        # Get objects for this system - use full catalog data
                        system_planets = []
                        for obj in exo_objects:
                            if obj.get('system_id') == system_id:
                                # Get the full planet data from the catalog
                                planet_id = obj.get('id')
                                if planet_id:
                                    # Find this planet in the system's planets list
                                    for catalog_planet in system['planets']:
                                        if catalog_planet.get('planet_id') == planet_id:
                                            # Add the GUI metadata to the catalog data
                                            full_planet = catalog_planet.copy()
                                            full_planet['var'] = obj['var']
                                            full_planet['name'] = obj['name']
                                            full_planet['color'] = obj.get('color', 'lightblue')
                                            system_planets.append(full_planet)
                                            break


                        system_stars = [obj for obj in exo_host_stars 
                                    if obj.get('system_id') == system_id]
                        
                        # Plot host star(s)
                        # Check if barycenter is selected
                        barycenter_obj = next((obj for obj in exo_host_stars 
                                             if obj.get('id_type') == 'barycenter' 
                                             and obj.get('system_id') == system_id 
                                             and obj['var'].get() == 1), None)
                        

                        # Plot host star(s) - works for both binary and single star systems
                        if system_stars or barycenter_obj or not system['host_star'].get('is_binary'):
                            # Call plot_binary_host_stars - it handles both binary AND single stars

                            fig = plot_binary_host_stars(fig, system['host_star'], date_obj, show_orbits=True, system_data=system)

                        # Plot planets
                        if system_planets:
                            fig = plot_exoplanet_orbits(
                                fig, system_planets, system, date_obj,
                                show_orbits=True, show_markers=True
                            )


                        # Set axis range for exoplanet system
                        if system_planets:
                            exo_axis_range = calculate_exoplanet_axis_range(system_planets)
                            # item 19.3: route the exoplanet static scene through
                            # build_scene (S3) so it gets a readable auto/manual
                            # grid, matching S1/S2. update_layout merges, so the
                            # camera/domain/theme set above are preserved; only
                            # range + dtick change. build_scene sets the same
                            # 'X/Y/Z (AU)' titles. custom_dtick overrides when > 0.
                            fig.update_layout(
                                scene=build_scene(
                                    [-exo_axis_range, exo_axis_range],
                                    camera=get_default_camera(),
                                    domain=dict(x=[0.2, 1.0], y=[0.0, 1.0]),
                                    auto_dtick=True,
                                    autorange=False,
                                    dtick=custom_dtick,
                                )
                            )
                            
                            # Add note about coordinate system
                            print(f"\nExoplanet system '{system['system_name']}' uses independent local frame:", flush=True)
                            print(f"  Origin: Host star at (0, 0, 0)", flush=True)
                            print(f"  XY plane: Sky plane (perpendicular to Earth)", flush=True)
                            print(f"  Z axis: Toward Earth", flush=True)
                            print(f"  Axis range: +/-{exo_axis_range:.4f} AU\n", flush=True)
                
                except Exception as e:
                    print(f"Error plotting exoplanet systems: {e}", flush=True)
            #        import traceback
                    traceback.print_exc()


            # Add URL buttons before showing/saving
            fig = add_url_buttons(fig, objects, selected_objects)

            # Add camera view buttons with dropdown for different target objects
            fig = add_look_at_object_buttons(fig, positions, center_object_name)            
           
            fig = add_fly_to_object_buttons(fig, positions, center_object_name,
                                            target_extents=getattr(fig, '_body_element_extent_au', None))  # NEW

            # ============ ADD COMET TAILS INTEGRATION ============
            # Conservative comet tail integration
        #    for obj in objects:
        #        if obj['var'].get() == 1:

            # ============ ADD COMET TAILS INTEGRATION ============
            # Conservative comet tail integration
            # _sun_pos_tuple already computed above (D2 shell rendering)

            for obj in objects:
                if obj['var'].get() == 1:

                    # Check if this is a comet by its properties                    
                    is_comet = (
                        obj.get('object_type') in ['orbital', 'trajectory'] and  # Allow both types
                        obj.get('id_type') in ['smallbody', 'id'] and  # Numeric IDs for ambiguous comets
                        obj.get('symbol') == 'diamond' and
                        obj.get('show_tails', True)  # Fragments: show_tails=False suppresses tail viz
                    )

            #        if is_comet and obj['name'] in positions:
            #            print(f"Processing comet tails for {obj['name']}...", flush=True)
            #            fig = add_comet_tails_to_figure(
            #                fig,
            #                obj['name'],
            #                positions[obj['name']],
            #                center_object_name,
            #                current_date=date_obj
            #            )
            # ============ END COMET TAILS INTEGRATION ============

                    if is_comet and obj['name'] in positions:
                        print(f"Processing comet tails for {obj['name']}...", flush=True)
                        fig = add_comet_tails_to_figure(
                            fig,
                            obj['name'],
                            positions[obj['name']],
                            center_object_name,
                            current_date=date_obj,
                            sun_position=_sun_pos_tuple
                        )
            # ============ END COMET TAILS INTEGRATION ============


            # Generate default name with timestamp
#            current_date = utc_now()
            current_date = STATIC_TODAY
            default_name = f"solar_system_{date_obj.strftime('%Y%m%d_%H%M')}"

            # Use show_figure_safely to handle both display and save options
            show_figure_safely(fig, default_name)

            # Store fig for social media export
            _last_plotted_fig[0] = fig
            _last_plot_name[0] = default_name

            # Schedule GUI updates on main thread (required for macOS)
            root.after(0, lambda: output_label.config(text="Plotting complete."))
            root.after(0, lambda: progress_bar.stop())

        except Exception as e:
            # Schedule GUI updates on main thread (required for macOS)
            root.after(0, lambda msg=str(e): output_label.config(text=f"Error during plotting: {msg}"))
            print(f"Error during plotting: {e}", flush=True)
            traceback.print_exc()
            root.after(0, lambda: progress_bar.stop())
            
    # Instead of threading.Thread(...).start(), use create_monitored_thread
    plot_thread = create_monitored_thread(shutdown_handler, worker)
    plot_thread.start()

# Fix for the animate_objects function in palomas_orrery.py
# This patch fixes the UnboundLocalError: cannot access local variable 'trace_indices' where it is not associated with a value

# The issue is that trace_indices is being used before it's defined. 
# The code structure needs to be reorganized so that:
# 1. Initial traces are created first
# 2. trace_indices dictionary is populated
# 3. Then frames are created

# Here's the corrected section of the animate_objects function:
# Replace the problematic section (around line 4200-4600) with:

def animate_objects(step, label):
    if center_refused('animation', step):   # L-547
        return

    # =========================================================================
    # PRE-FETCH OSCULATING ELEMENTS ON MAIN THREAD (Threading Fix)
    # =========================================================================
    # Create working copy of planetary_params with fresh data (same as plot_objects)
    active_planetary_params = planetary_params.copy()
    
    # Get selected objects that need orbital elements
    selected_objects_for_prefetch = [obj for obj in objects if obj['var'].get() == 1]
    center_object_name = center_object_var.get()
    
    # Determine center_body for osculating elements based on view
    # This affects which reference frame the elements use. The map has one
    # home, orbital_period.VIEW_TO_OSCULATING_CENTRE, which the static plot
    # and the hover read too (L-431, build 2); this copy used to lack
    # Orcus. None is the default
    # (heliocentric or auto-detect).
    from orbital_period import osculating_centre_for_view
    osculating_center_body = osculating_centre_for_view(center_object_name)

    # Get the animation start date for osculating elements
    try:
        plot_date = get_date_from_gui()
    except Exception as e:
        print(f"[ANIMATION PRE-FETCH] Could not get start date: {e}, using today", flush=True)
        plot_date = utc_now()

    # These TNO moons have no usable JPL parent-centered ephemeris
#    SKIP_HORIZONS_PREFETCH = ['MK2', 'Xiangliu', 'Vanth', 'Weywot']
    # L-512 and L-539, 2026-11-22: the eight Lagrange points. Asked for
    # elements, JPL answers "Required masses not defined, osculating elements
    # not available" (EM-L1, 3011, around Earth, and Earth-Sun L1, 31, around
    # the Sun, asked 2026-11-22; first seen by L-297 on 2026-11-18): a point
    # has no elements to ask for. Its position is still asked, and answers.
    SKIP_HORIZONS_PREFETCH = ['MK2', 'Xiangliu', 'Vanth',  # Gonggong removed 2026-10-23 (L-470): no failure on record; the maintenance run is the test
                              'Earth-Moon L1', 'Earth-Moon L2', 'Earth-Moon L4', 'Earth-Moon L5',
                              'Earth-Sun L1', 'Earth-Sun L2', 'Earth-Sun L4', 'Earth-Sun L5']

    pre_fetch_objects = [
        obj['name'] for obj in selected_objects_for_prefetch 
        if obj['name'] not in SKIP_HORIZONS_PREFETCH
        if obj.get('object_type') in ['orbital', 'satellite', 'trajectory', 'lagrange_point']
        and obj['name'] != center_object_name
        and obj.get('object_type') not in ['exoplanet', 'exo_host_star', 'exo_binary_star', 'exo_barycenter']
        and not obj.get('is_mission', False)
    ]
    
    # Only pre-fetch in normal mode (not special fetch mode)
    if special_fetch_var.get() == 0 and pre_fetch_objects:
        print(f"\n[ANIMATION PRE-FETCH] Checking osculating elements for {len(pre_fetch_objects)} objects...", flush=True)
        for obj_name in pre_fetch_objects:
            try:
                # Find the object dictionary to get its Horizons ID
                obj_dict = next((obj for obj in selected_objects_for_prefetch 
                                if obj['name'] == obj_name), None)
                
                if obj_dict:
                    horizons_id = obj_dict.get('id', obj_name)
                    id_type = obj_dict.get('id_type', 'smallbody')
                    # FIXED 2026-10-22 (L-443): around the Sun, a body's
                    # elements are asked of its helio_id, as this file's
                    # position fetch already asks its position. Until now
                    # the orbit came from the body's own centre and the
                    # marker from its helio_id; the website serves the
                    # helio_id record, so both instruments agree.
                    if center_object_name == 'Sun' and 'helio_id' in obj_dict:
                        horizons_id = obj_dict['helio_id']
                        id_type = obj_dict.get('helio_id_type') or 'smallbody'
                    
                    print(f"[ANIMATION PRE-FETCH] Using Horizons ID: {horizons_id} (type: {id_type})", flush=True)
                    
                    # Determine if this object needs barycentric elements
                    # Pluto system objects need center_body when viewing from barycenter
                    obj_center_body = None
                    # RESTORED Dec 8, 2026 (L-558, Pluto's fold, the review of
                    # Part 3, point 2; Tony at his look: "removing the orbits
                    # from a pluto center is not correct because we draw
                    # "distorted" orbits for many centers that are not
                    # orbital centers"): the 'Pluto' half, the Pluto-centred
                    # view's fetch around '@999', the view's own records.
                    # Point 1: a moon whose own record is already taken
                    # around the view's centre (Charon to Hydra around '@9')
                    # renews that one record, never a second.
                    if center_object_name in ['Pluto-Charon Barycenter', 'Pluto']:
                        # Check if this is a Pluto system object (Pluto, Charon, or outer moons)
                        pluto_system_ids = ['999', '901', '902', '903', '904', '905']  # Pluto, Charon, Nix, Hydra, Kerberos, Styx
                        if str(horizons_id) in pluto_system_ids:
                            obj_center_body = view_record_centre(
                                horizons_id, osculating_center_body)
                    elif center_object_name == 'Orcus-Vanth Barycenter':
                        orcus_system_ids = ['920090482', '120090482', '2004 DW']
                        if str(horizons_id) in orcus_system_ids:
                            obj_center_body = osculating_center_body
                    elif center_object_name == 'Patroclus-Menoetius Barycenter':
                        patroclus_system_ids = ['920000617', '120000617', 'A906 UL']
                        if str(horizons_id) in patroclus_system_ids:
                            obj_center_body = osculating_center_body                    
                    elif center_object_name in ['Earth-Moon Barycenter', 'Earth']:
                        # Check if this is an Earth-Moon system object (Earth or Moon)
                        earth_moon_system_ids = ['399', '301']  # Earth, Moon
                        if str(horizons_id) in earth_moon_system_ids:
                            # FIXED Dec 8, 2026 (L-558, the review of Part 3;
                            # Tony: "Please fix the moon too."): one record for
                            # one body and centre. Centred on Earth the Moon's
                            # own record is already around Earth ('@399'), so it
                            # is renewed, never a 'Moon@399' beside it.
                            obj_center_body = view_record_centre(
                                horizons_id, osculating_center_body)

                    # Get elements with proper Horizons ID and center body
                    fresh_elements = get_elements_with_prompt(
                        obj_name, 
                        horizons_id=horizons_id,
                        id_type=id_type,
                        plot_date=plot_date,
                        parent_window=root,
                        center_body=obj_center_body
                    )

                else:
                    # Fallback to old behavior
                    print(f"[ANIMATION PRE-FETCH] ? Object dictionary not found for {obj_name}, using name as ID", flush=True)
            #        fresh_elements = get_elements_with_prompt(obj_name, plot_date=plot_date, parent_window=root)
                    fresh_elements = get_elements_with_prompt(obj_name, plot_date=plot_date, parent_window=root, center_body=osculating_center_body)
                
                active_planetary_params[obj_name] = fresh_elements
                print(f"[ANIMATION PRE-FETCH] OK: {obj_name}: Updated", flush=True)
            except Exception as e:
                print(f"[ANIMATION PRE-FETCH] ERROR: {obj_name}: {e}", flush=True)

    # =========================================================================
    
    def animation_worker():
        try:
            # Global references
            nonlocal active_planetary_params  # Access the pre-fetched orbital params

            # Initialize frames list at the beginning
            frames = []

            # Display status message at the beginning of animation
            output_label.config(text=f"Creating {label} animation. Please be patient as data is being fetched...")
            progress_bar['mode'] = 'indeterminate'
            progress_bar.start(10)  # Start the progress bar
            root.update_idletasks()  # Force GUI to update

            # Detect exoplanet objects (same as in plot_objects)
            exo_objects = [obj for obj in objects 
                        if obj['var'].get() == 1 and obj.get('object_type') == 'exoplanet']

            exo_host_stars = [obj for obj in objects
                        if obj['var'].get() == 1 and obj.get('object_type') in ['exo_host_star', 'exo_binary_star', 'exo_barycenter']]

            # Detect if we're in exoplanet mode
            is_exoplanet_mode = bool(exo_objects or exo_host_stars)

            if is_exoplanet_mode:
                print(f"\n[EXOPLANET ANIMATION MODE] Detected {len(exo_objects)} exoplanets and {len(exo_host_stars)} host stars", flush=True)            

            # Original setup code remains unchanged
            center_object_name = center_object_var.get()
            center_object_info = next((obj for obj in objects if obj['name'] == center_object_name), None)
            if center_object_info:
                if center_object_name == 'Sun':
                    center_id = 'Sun'
                    center_id_type = None
                else:
            #        center_id = center_object_info['id']
                    center_id = center_object_info.get('center_id', center_object_info['id'])
                    center_id_type = center_object_info.get('id_type')
            else:
                center_id = 'Sun'
                center_id_type = None

            # Get frames number and validate
            N_str = num_frames_entry.get()
            if not N_str.strip():
                output_label.config(text="Please enter a valid number of frames.")
                root.after(0, lambda: progress_bar.stop())   # L-476 (2026-11-06)
                return
            # L-476 (2026-11-06): the box is named on the console and in the
            # status line, and the progress bar stops, so a box that cannot
            # be read no longer looks like a hang.
            try:
                N = int(N_str)
            except ValueError:
                _msg = ('The number of steps to animate holds "%s", which is not '
                        'a whole number.' % N_str)
                print(f"[ANIMATION] Not started: {_msg}", flush=True)
                output_label.config(text=_msg)
                root.after(0, lambda: progress_bar.stop())
                return
            if N <= 0:
                output_label.config(text="Number of frames must be positive.")
                return

            # Get interval settings
            settings, error_msg = get_interval_settings()
            if error_msg:
                # L-476 (2026-11-06): it stopped here silently, the progress
                # bar still running; Tony's run of Nov 6 looked hung.
                print(f"[ANIMATION] Not started: {error_msg}", flush=True)
                output_label.config(text=error_msg)
                root.after(0, lambda: progress_bar.stop())
                return
            
            # Apply fix for days_to_plot
        #    gui_days = int(days_to_plot_entry.get())
        #    if settings['days_to_plot'] != gui_days:
        #        print(f"[ANIMATION WARNING] Settings mismatch: settings={settings['days_to_plot']}, GUI={gui_days}", flush=True)
        #        settings['days_to_plot'] = gui_days

            # Debug check - don't override the precise calculated value from date range
            gui_days = int(days_to_plot_entry.get()) if days_to_plot_entry.get() else 0
            if int(settings['days_to_plot']) != gui_days:
                print(f"[INFO] Animation days_to_plot: calculated={settings['days_to_plot']:.6f} days ({settings['days_to_plot']*24*60:.1f} min), GUI shows={gui_days} days", flush=True)
            # Note: Don't override - calculated value preserves sub-day precision for flybys       

            # Debug output
            print(f"Days to Plot: {settings['days_to_plot']}", flush=True)
            print(f"Number of Frames: {N}", flush=True)
            print(f"Animation Step: {label}", flush=True)
            print("=" * 50, flush=True)

            # Extract the values needed for animation
            trajectory_points = settings['trajectory_points']
            orbital_points = settings['orbital_points']
            satellite_days = settings['satellite_days']
            satellite_points = settings['satellite_points']
            end_date = settings['end_date']
            start_date = settings['start_date']
            
            # Get the current date
            current_date = get_date_from_gui()
            
            # Generate animation frame dates
            dates_list = create_animation_dates(current_date, step, N)


            # L-512 (ruling 0, Tony, Nov 4, 2026): data/orbit_paths.json and its
            # writer are retired, so the animation no longer updates a saved file
            # before it draws; every path is asked of JPL as the frames are built.
            selected_objects = [obj for obj in objects if obj['var'].get() == 1]
            selected_object_names = [obj['name'] for obj in selected_objects]  # Add this for plot_idealized_orbits

            if is_exoplanet_mode:
                output_label.config(text="Exoplanet mode: Using Keplerian orbits. Creating animation...")
            else:
                output_label.config(text="Creating animation...")
            root.update_idletasks()


            # Define planets with shell visualizations
            planets_with_shells = {
                'Mercury': {'positions': [], 'shell_vars': mercury_shell_vars},
                'Venus': {'positions': [], 'shell_vars': venus_shell_vars},
                'Earth': {'positions': [], 'shell_vars': earth_shell_vars},
                'Moon': {'positions': [], 'shell_vars': moon_shell_vars},
                'Mars': {'positions': [], 'shell_vars': mars_shell_vars},
                'Jupiter': {'positions': [], 'shell_vars': jupiter_shell_vars},
                'Saturn': {'positions': [], 'shell_vars': saturn_shell_vars},
                'Uranus': {'positions': [], 'shell_vars': uranus_shell_vars},
                'Neptune': {'positions': [], 'shell_vars': neptune_shell_vars},
                'Pluto': {'positions': [], 'shell_vars': pluto_shell_vars},
                'Eris': {'positions': [], 'shell_vars': eris_shell_vars},
                'Planet 9': {'positions': [], 'shell_vars': planet9_shell_vars}
            }
            
            # Handle exoplanet objects separately using Keplerian orbits
            exoplanet_positions_over_time = {}
            binary_star_positions_over_time = {} 
            if is_exoplanet_mode:
                from exoplanet_orbits import calculate_planet_position
                from exoplanet_systems import get_system
                
                # Get unique exoplanet systems
                exo_systems = set()
                for obj in exo_objects + exo_host_stars:
                    system_id = obj.get('system_id')
                    if system_id:
                        exo_systems.add(system_id)
                
                print(f"[EXOPLANET ANIMATION] Processing {len(exo_systems)} exoplanet systems", flush=True)
                
                # Calculate positions for each exoplanet at each animation date
                for obj in exo_objects:
                    obj_name = obj['name']
                    system_id = obj.get('system_id')
                    
                    if system_id:
                        system = get_system(system_id)
                        if system:
                            # Find this planet in the catalog
                            planet_id = obj.get('id')
                            planet_data = None
                            for catalog_planet in system['planets']:
                                if catalog_planet.get('planet_id') == planet_id:
                                    planet_data = catalog_planet
                                    break
                            
                            if planet_data:
                                # Extract orbital parameters
                                a = planet_data['semi_major_axis_au']
                                e = planet_data.get('eccentricity', 0.0)
                                i = planet_data.get('inclination_deg', 90.0)
                                omega = planet_data.get('omega_deg', 0.0)
                                Omega = planet_data.get('Omega_deg', 0.0)
                                period = planet_data['period_days']
                                epoch = planet_data['epoch']
                                
                                # Calculate position at each animation date
                                positions = []
                                for date in dates_list:
                                    x_pos, y_pos, z_pos = calculate_planet_position(
                                        a, e, i, omega, Omega, period, epoch, date
                                    )
                                    positions.append({
                                        'x': x_pos,
                                        'y': y_pos,
                                        'z': z_pos,
                                        'date': date
                                    })
                                
                                exoplanet_positions_over_time[obj_name] = positions
                                print(f"[EXOPLANET ANIMATION] Generated {len(positions)} positions for {obj_name}", flush=True)

# Calculate binary star positions over time if needed
            #    binary_star_positions_over_time = {}
                                
                # Process each exoplanet system that has planets or barycenter selected
                processed_systems = set()
                for obj in exo_objects + exo_host_stars:
                    if obj['var'].get() == 1:
                        system_id = obj.get('system_id')
                        
                        # Skip if we've already processed this system
                        if system_id in processed_systems or not system_id:
                            continue
                            
                        system = get_system(system_id)
                        if system and system['host_star'].get('is_binary'):
                                print(f"[BINARY ANIMATION] Detected binary system: {system['system_name']}", flush=True)

                                from exoplanet_orbits import calculate_binary_star_orbits, calculate_binary_star_position
                                
                                host_star_system = system['host_star']
                                star_A = host_star_system['star_A']
                                star_B = host_star_system['star_B']
                                
                                # Calculate binary orbital parameters
                                binary_params = calculate_binary_star_orbits(
                                    star_A['mass_solar'],
                                    star_B['mass_solar'],
                                    host_star_system['binary_separation_au'],
                                    host_star_system['binary_period_days'],
                                    host_star_system.get('binary_eccentricity', 0.0)
                                )
                                
                                epoch = host_star_system['epoch']
                                binary_i = host_star_system.get('binary_inclination_deg', 0.0)
                                binary_Omega = host_star_system.get('binary_Omega_deg', 0.0)
                                
                                # Calculate Star A positions
                                star_A_positions = []
                                for date in dates_list:
                                    x_A, y_A, z_A = calculate_binary_star_position(
                                        binary_params['star_A'], date, epoch, binary_i, binary_Omega
                                    )
                                    star_A_positions.append({'x': x_A, 'y': y_A, 'z': z_A, 'date': date})
                                
                                binary_star_positions_over_time[star_A['name']] = star_A_positions
                                print(f"[BINARY ANIMATION] Generated {len(star_A_positions)} positions for {star_A['name']}", flush=True)
                                
                                # Calculate Star B positions
                                star_B_positions = []
                                for date in dates_list:
                                    x_B, y_B, z_B = calculate_binary_star_position(
                                        binary_params['star_B'], date, epoch, binary_i, binary_Omega
                                    )
                                    star_B_positions.append({'x': x_B, 'y': y_B, 'z': z_B, 'date': date})
                                
                                binary_star_positions_over_time[star_B['name']] = star_B_positions
                                print(f"[BINARY ANIMATION] Generated {len(star_B_positions)} positions for {star_B['name']}", flush=True)
                                
                                # Mark this system as processed
                                processed_systems.add(system_id)


            # Create dates_lists for each object
            dates_lists = {}

            for obj in objects:
                obj_type = obj.get('object_type', 'orbital')

                # Skip exoplanet objects - they're handled separately
                if obj_type == 'exoplanet':
                    continue

                if obj['var'].get() == 1 and obj['name'] != center_object_name:
                    obj_type = drawn_object_type(obj, 'orbital')   # L-510: a small body's by its database e, asked only of a ticked body

                    # For animations, we need to handle each type appropriately
                    if obj_type == 'trajectory':
                        # Time-bounded paths
                        span_start, span_end = path_drawing.entry_span(obj)   # L-476: a planned entry's span is its plan's
                        start_date = span_start or dates_list[0]
                        end_date = span_end or dates_list[-1]
                        filtered_dates = [d for d in dates_list if start_date <= d <= end_date]
                        dates_lists[obj['name']] = filtered_dates if filtered_dates else [start_date]
                        
                    elif obj_type == 'satellite' and obj['name'] in parent_planets.get(center_object_name, []):
                        # Satellites of the center object use animation dates
                        dates_lists[obj['name']] = dates_list
                        
            #        elif obj_type == 'orbital' and obj['name'] in planetary_params:
                    elif obj_type == 'orbital' and obj['name'] in active_planetary_params:      # uses osculating elements

                        # Planets, dwarf planets, TNOs use animation dates
                        dates_lists[obj['name']] = dates_list
                        
                    elif obj_type == 'lagrange_point':
                        # Lagrange points use animation dates
                        dates_lists[obj['name']] = dates_list
                        
                    elif obj_type == 'fixed':
                        if obj['name'] == 'Sun':

                            if is_exoplanet_mode:
                                print(f"Skipping Sun in exoplanet animation mode", flush=True)
                                continue

                            if center_object_name != 'Sun':
                                # Sun needs trajectory when viewed from another center
                                # Use the animation dates_list that was already created
                                dates_lists[obj['name']] = dates_list  # dates_list should be defined by now
                                print(f"Sun will be animated relative to {center_object_name}", flush=True)
                            else:
                                # Sun at center doesn't need animation
                                # But still needs a dates list for frame generation
                                dates_lists[obj['name']] = [dates_list[0]] if dates_list else [current_date]
                        else:
                            # Other fixed objects
                            # Use single date repeated for each frame, or full dates_list
                            dates_lists[obj['name']] = dates_list if dates_list else [current_date]
                            print(f"Fixed object {obj['name']} using animation dates", flush=True)

                    else:
                        # Default: use animation dates
                        print(f"WARNING: Unknown object type '{obj_type}' for {obj['name']}", flush=True)
                        dates_lists[obj['name']] = dates_list

            # Debug: Print what we're animating
            for name, dates in dates_lists.items():
                print(f"  {name}: {len(dates)} dates", flush=True)

            # Fetch trajectory data for all selected objects
            positions_over_time = {}
            for obj in objects:
                if obj['var'].get() == 1 and obj['name'] != center_object_name:
                    # Use the dates from dates_lists
                    obj_dates = dates_lists.get(obj['name'], dates_list)
                    
                    
                    # Handle objects with date ranges
                    span_start, span_end = path_drawing.entry_span(obj)   # L-476: a planned entry's span is its plan's
                    if span_start or span_end:
                        # Get start/end dates with fallbacks
                        obj_start = span_start or dates_list[0]
                        obj_end = span_end or dates_list[-1]

                        # Use helio_id for Sun-centered plots if available
                        fetch_id = obj['id']
                        fetch_id_type = obj.get('id_type')
                        if center_object_name == 'Sun' and 'helio_id' in obj:
                            fetch_id = obj['helio_id']
                            fetch_id_type = 'smallbody'
                        
                        positions_over_time[obj['name']] = pad_trajectory(
                            dates_list, 
                            obj_start,
                            obj_end,
                            fetch_id, 
                            center_id, 
                            fetch_id_type
                        )
                        # L-476 (2026-11-06): the frames after an ended mission's
                        # last day hold its marker there, instead of hiding it.
                        positions_over_time[obj['name']] = path_drawing.hold_last_day(
                            obj, dates_list, positions_over_time[obj['name']],
                            lambda moment: fetch_position(fetch_id, moment, center_id=center_id,
                                                          id_type=fetch_id_type))
                    
                    else:
                        # Fetch positions for the animation dates
                        # Use helio_id for Sun-centered plots if available (longer ephemeris coverage)
                        # System barycenter IDs (e.g., 20136108) only have data to ~2030
                        # Heliocentric IDs (e.g., 2003 EL61) have data to ~2500
                        fetch_id = obj['id']
                        fetch_id_type = obj.get('id_type')
                        if center_object_name == 'Sun' and 'helio_id' in obj:
                            fetch_id = obj['helio_id']
                            fetch_id_type = 'smallbody'  # helio_ids are smallbody designations
                        
                        traj_report = {}   # L-512 A2: what JPL answered
                        positions_over_time[obj['name']] = fetch_trajectory(
                            fetch_id, 
                            obj_dates, 
                            center_id=center_id, 
                            id_type=fetch_id_type,
                            report=traj_report
                        )
                        
                        # ORCUS TRAJECTORY DERIVATION: JPL doesn't support 920090482 as query target
                        if obj['name'] == 'Orcus' and center_object_name == 'Orcus-Vanth Barycenter':
                            traj = positions_over_time.get('Orcus')
                            traj_all_zeros = traj and all(
                                (pos is None or (pos.get('x', 0) == 0 and pos.get('y', 0) == 0 and pos.get('z', 0) == 0))
                                for pos in traj
                            )
                            if not traj or traj_all_zeros:
                                print(f"  - Deriving Orcus trajectory from Vanth (mass ratio method)...", flush=True)
                                vanth_trajectory = fetch_trajectory('120090482', obj_dates, center_id=center_id, id_type=None)
                                if vanth_trajectory:
                                    mass_ratio = 0.16
                                    derived_traj = []
                                    for vanth_pos in vanth_trajectory:
                                        if vanth_pos and vanth_pos.get('x') != 0:
                                            derived_traj.append({
                                                'x': -vanth_pos['x'] * mass_ratio,
                                                'y': -vanth_pos['y'] * mass_ratio,
                                                'z': -vanth_pos['z'] * mass_ratio
                                            })
                                        else:
                                            derived_traj.append({'x': 0, 'y': 0, 'z': 0})
                                    positions_over_time['Orcus'] = derived_traj
                                    print(f"  -> Derived {len(derived_traj)} Orcus positions from Vanth", flush=True)


                        # Fallback for objects without JPL ephemeris
                        # ===================================================================
                        # Handles two cases:
                        #   1. TNO moons (circular orbits): Uses J2000 epoch, MA=0
                        #   2. Objects with MA in elements: Uses object's epoch and MA,
                        #      solves Kepler's equation for eccentric orbits
                        # ===================================================================

                #        ANALYTICAL_ANIMATION_FALLBACK = ['MK2', 'Xiangliu', 'Vanth', 'Weywot', '6AC4721']  # Objects without usable JPL ephemeris
                        ANALYTICAL_ANIMATION_FALLBACK = ['MK2', 'Xiangliu', 'Vanth', '6AC4721']  # Weywot removed - JPL data works at Quaoar; Gonggong removed 2026-10-23 (L-470): no failure on record; the maintenance run is the test

                        if obj['name'] in ANALYTICAL_ANIMATION_FALLBACK and not holds_fallback(obj['name'], traj_report):   # L-512 A2
                            # Check if fetch_trajectory returned empty/None
                            traj = positions_over_time.get(obj['name'])
                            if not traj or all(p is None for p in traj):
                                print(f"  - No JPL data for {obj['name']}, calculating analytical positions...", flush=True)
                                
                                from orbital_elements import planetary_params
                                if obj['name'] in planetary_params:
                                    elements = planetary_params[obj['name']]
                                    a = elements.get('a', 0)
                                    e = elements.get('e', 0)
                                    i = elements.get('i', 0)
                                    omega = elements.get('omega', 0)
                                    Omega = elements.get('Omega', 0)
                                    
                                    # Get orbital period - calculate from a if not provided
                                    if 'orbital_period_days' in elements:
                                        orbital_period = elements['orbital_period_days']
                                    elif a > 0:
                                        # Kepler's 3rd law: P^2 = a^3 (P in years, a in AU)
                                        orbital_period = np.sqrt(a**3) * 365.25
                                    else:
                                        orbital_period = 18.023  # Default fallback
                                    
                                    # Pre-calculate rotation angles (convert to radians)
                                    i_rad = np.radians(i)
                                    omega_rad = np.radians(omega)
                                    Omega_rad = np.radians(Omega)
                                    
                                    # Reference epoch and mean anomaly at epoch
                                    # Use object's values if available, else J2000 with MA=0
                                    if 'MA' in elements and 'epoch' in elements:
                                        MA_epoch = elements['MA']
                                        ref_epoch = _parse_osc_epoch(elements['epoch'])
                                        if ref_epoch is None:
                                            print(f"[EPOCH] Could not parse epoch "
                                                  f"{elements['epoch']!r}; using J2000 "
                                                  f"fallback", flush=True)
                                            ref_epoch = datetime(2000, 1, 1, 12, 0, 0)
                                    else:
                                        MA_epoch = 0.0
                                        ref_epoch = datetime(2000, 1, 1, 12, 0, 0)
                                    
                                    # Mean motion (degrees per day)
                                    n = 360.0 / orbital_period
                                    
                                    # GM of Sun in AU^3/day^2 for velocity calculation
                                    GM_sun = 2.959122e-4
                                    
                                    # Calculate position for each animation date
                                    analytical_positions = []
                                    for anim_date in obj_dates:
                                        # Days since reference epoch
                                        delta_days = (anim_date - ref_epoch).total_seconds() / 86400.0
                                        
                                        # Current mean anomaly
                                        M_deg = (MA_epoch + n * delta_days) % 360.0
                                        M_rad = np.radians(M_deg)
                                        
                                        # Solve Kepler's equation if e > 0.01
                                        if e > 0.01:
                                            # Newton-Raphson iteration
                                            E = M_rad if e < 0.8 else np.pi
                                            for _ in range(50):
                                                f = E - e * np.sin(E) - M_rad
                                                f_prime = 1 - e * np.cos(E)
                                                if abs(f_prime) < 1e-12:
                                                    break
                                                delta = f / f_prime
                                                E = E - delta
                                                if abs(delta) < 1e-10:
                                                    break
                                            
                                            # Convert eccentric anomaly to true anomaly
                                            true_anomaly = 2 * np.arctan2(
                                                np.sqrt(1 + e) * np.sin(E / 2),
                                                np.sqrt(1 - e) * np.cos(E / 2)
                                            )
                                        else:
                                            # For near-circular orbits, mean anomaly ~ true anomaly
                                            true_anomaly = M_rad
                                        
                                        # Position in orbital plane
                                        r = a * (1 - e**2) / (1 + e * np.cos(true_anomaly)) if e > 0 else a
                                        x_orb = r * np.cos(true_anomaly)
                                        y_orb = r * np.sin(true_anomaly)
                                        z_orb = 0.0
                                        
                                        # Apply 3D rotations
                                        # Rotation 1: omega around z
                                        x1 = x_orb * np.cos(omega_rad) - y_orb * np.sin(omega_rad)
                                        y1 = x_orb * np.sin(omega_rad) + y_orb * np.cos(omega_rad)
                                        z1 = z_orb
                                        
                                        # Rotation 2: i around x
                                        x2 = x1
                                        y2 = y1 * np.cos(i_rad) - z1 * np.sin(i_rad)
                                        z2 = y1 * np.sin(i_rad) + z1 * np.cos(i_rad)
                                        
                                        # Rotation 3: Omega around z
                                        x_final = x2 * np.cos(Omega_rad) - y2 * np.sin(Omega_rad)
                                        y_final = x2 * np.sin(Omega_rad) + y2 * np.cos(Omega_rad)
                                        z_final = z2
                                        
                                        # Calculate velocity (vis-viva for elliptical, circular approx for e~0)
                                        if e > 0.01 and a > 0:
                                            v_au_day = np.sqrt(GM_sun * (2/r - 1/a))
                                        else:
                                            v_au_day = 2 * np.pi * a / orbital_period
                                        
                                        analytical_positions.append({
                                            'x': x_final,
                                            'y': y_final,
                                            'z': z_final,
                                            'velocity': v_au_day,  # AU/day - expected by hover text
                                            'range': r,
                                            'date': anim_date,
                                            'analytical_position': True,  # L-401: not JPL's; no accuracy stated
                                        })

                                    positions_over_time[obj['name']] = analytical_positions
                                    print(f"  -> Generated {len(analytical_positions)} analytical positions for {obj['name']} (e={e:.5f})", flush=True)

            # Extract initial positions for idealized orbits
            initial_positions = {}
            for obj_name, trajectory in positions_over_time.items():
                if trajectory and len(trajectory) > 0 and trajectory[0] is not None:
                    initial_pos = trajectory[0]
                    if 'x' in initial_pos and 'y' in initial_pos and 'z' in initial_pos:
                        initial_positions[obj_name] = {
                            'x': initial_pos['x'],
                            'y': initial_pos['y'],
                            'z': initial_pos['z'],
                            # L-431 build 2 / L-401: the frame's record, so
                            # the markers print by the same error as its hover
                            'record': initial_pos,
                        }
            
            # Add center object position
            initial_positions[center_object_name] = {'x': 0, 'y': 0, 'z': 0}
            

            # Add position data for center planet if it has shells
            if center_object_name in planets_with_shells:
                # Create a list of positions at (0,0,0) for all frames
                center_positions = []
                for i in range(N):
                    center_positions.append({
                        'x': 0, 'y': 0, 'z': 0,
                        'date': dates_list[i]
                    })
                positions_over_time[center_object_name] = center_positions
            

            # Initialize figure
            fig = go.Figure()

            # =================================================================
            # STATIC CENTER SHELLS - Added once, not duplicated in frames
            # This enables shell visualizations in animations without memory explosion
            # =================================================================
            # (2d) The planet -> shell-vars mapping now comes from the shared
            # get_planet_shell_vars_map() (one source for both pipelines).

            # Flag to track if shells have been added for center object
            center_shells_added = False

            # (2b) Sun position for shell rendering at animation start.
            # One producer for both pipelines (resolve_shell_sun_position);
            # animate passes the FRAME-1 Sun entry. Orientation is FROZEN at
            # the first animation frame; hover disclosure of that freeze is
            # tracked with the bow-shock sourced-vs-schematic disclosure
            # remainder (ledger, Movement track).
            _sun_traj = positions_over_time.get('Sun')
            _sun_entry = _sun_traj[0] if _sun_traj and len(_sun_traj) > 0 else None
            _sun_pos_tuple = resolve_shell_sun_position(
                center_object_name, _sun_entry, dates_list[0], center_id)
            # L-322 Stage D, patch D3: the animation draws Earth's axis and
            # tilt for its first frame's date; the hover names that date.
            import earth_pole_of_date
            earth_pole_of_date.set_scene_date(dates_list[0])

            # (2c) Center-body shell dispatch -- one implementation for both
            # pipelines (add_center_body_shells). The returned
            # _shell_axis_range is consumed AFTER get_animation_axis_range
            # below: under Auto, the final cube is the LARGER of the orbital
            # and shell extents (Session C one-line auto-scale; closes the
            # section-G dead-auto-scale question).
            # (C6d fix) Center-body sun-direction elements (indicator, sodium
            # tail) must track the MOVING Sun across frames even though the
            # center sits at the origin -- a frame-1 freeze there is a physics
            # lie. The engine now owns them (collect_perframe_elements adds
            # center_fixed specs); the dispatch SKIPS exactly that set so the
            # two never double. get_center_engine_elements is the single
            # source of truth for both sides. Static pipeline: unaffected
            # (skip_elements defaults to None).
            _center_engine_elements = get_center_engine_elements(
                center_object_name)
            fig, center_shells_added, _shell_axis_range = add_center_body_shells(
                fig, center_object_name, sun_shell_vars,
                get_planet_shell_vars_map(), _sun_pos_tuple,
                scale_var.get(), None, log_prefix='[ANIMATION] ',
                skip_elements=_center_engine_elements,
                animate=True)

            # (2a) Canonical center-body marker -- unconditional, placed BEFORE
            # the fence so it counts as a static (constant) trace. Renders with
            # or without shells, matching the static pipeline (closes O6a), with
            # the full add_celestial_object hover (closes O5). Not registered in
            # trace_indices, so frames never carry it.
            add_center_body_marker(fig, center_object_name,
                                   params=active_planetary_params)

            # (3a) Honest no-op notices (O2/O3): shells checked for bodies the
            # animate path cannot yet render. They DO render in static plots
            # and in body-centered animations. Per-frame/non-center rendering
            # is Phase 3 scope; until then, say so instead of silence.
            if center_object_name != 'Sun' and any(var.get() == 1 for var in sun_shell_vars.values()):
                print(f"[ANIMATION] NOTE: Sun shells are checked but not yet rendered in "
                      f"{center_object_name}-centered animations (Phase 3 scope). "
                      f"They render in static plots and Sun-centered animations.", flush=True)
            _pm_map = get_planet_shell_vars_map()
            _skipped_shell_bodies = [
                p for p, vs in _pm_map.items()
                if p != center_object_name and any(v.get() == 1 for v in vs.values())
            ]
            if _skipped_shell_bodies:
                print(f"[ANIMATION] NOTE: shells checked for non-center bodies "
                      f"({', '.join(_skipped_shell_bodies)}) are not yet rendered in "
                      f"animations (Phase 3 scope). They render in static plots or "
                      f"when that body is the animation center.", flush=True)

            # (Phase 3 Session B) Greyed-out legend disclosure: the user-facing
            # answer to "where did my trace go?" -- every checked-but-unrendered
            # shell gets a muted legend entry naming itself "(static plots
            # only)". The console notices above remain as developer
            # diagnostics. Static traces (visible='legendonly', no data).
            _n_placeholders = add_static_only_legend_placeholders(
                fig, center_object_name)
            if _n_placeholders:
                print(f"[ANIMATION] Added {_n_placeholders} static-only legend "
                      f"disclosure entries.", flush=True)

            # Track where static traces end - frames will only update traces after this point
            static_trace_count = len(fig.data)

            # Also update the orbit path creation for animations to match plot_objects:
            # For animations, calculate the actual span from animation dates, not days_to_plot
        #    animation_span_days = (dates_list[-1] - dates_list[0]).days if len(dates_list) > 1 else settings['days_to_plot']
            # Use total_seconds() to preserve fractional days (e.g., 27 hours = 1.125 days, not 1 day)
            animation_span_days = (dates_list[-1] - dates_list[0]).total_seconds() / 86400 if len(dates_list) > 1 else settings['days_to_plot']
            
            orbit_dates_lists = {}
            # NEW: Separate dict for trajectory context layers (full mission)
            trajectory_context_dates = {}
            
            for obj in objects:
                if obj['var'].get() == 1 and obj['name'] != center_object_name:
                    obj_type = drawn_object_type(obj, 'orbital')   # L-510: a small body's by its database e
                    
        #            if obj_type == 'orbital' and obj['name'] in planetary_params:
                    if obj_type == 'orbital' and obj['name'] in active_planetary_params:    
                        # Use the full animation span for orbit display (not days_to_plot)
                        requested_days = animation_span_days

                        num_points = int(settings['orbital_points']) + 1
                        orbit_dates = [current_date + timedelta(days=float(d)) 
                                    for d in np.linspace(0, requested_days, num=num_points)]
                        orbit_dates_lists[obj['name']] = orbit_dates

                    elif obj_type == 'satellite' and obj['name'] in parent_planets.get(center_object_name, []):
                        # For satellites, use full animation span
                        requested_days = animation_span_days

                        num_points = int(settings['satellite_points']) + 1
                        orbit_dates = [current_date + timedelta(days=float(d)) 
                                    for d in np.linspace(0, requested_days, num=num_points)]
                        orbit_dates_lists[obj['name']] = orbit_dates
                    elif obj_type == 'trajectory':
                        # TWO-LAYER TRAJECTORY SYSTEM:
                        # Context layer: Full mission (faded background)
                        # Detail layer: Plotted Period only (solid, for fine resolution)
                        
                        span_start, span_end = path_drawing.entry_span(obj)   # L-476: a planned entry's span is its plan's
                        mission_start = span_start or current_date
                        mission_end = span_end or current_date + timedelta(days=settings['days_to_plot'])
                        mission_days = (mission_end - mission_start).total_seconds() / 86400
                        
                        num_points = int(settings['trajectory_points']) + 1
                        
                        # CONTEXT: Full mission trajectory (for background/context)
                        if mission_days > 0:
                            context_dates = [mission_start + timedelta(days=float(d)) 
                                           for d in np.linspace(0, mission_days, num=num_points)]
                            trajectory_context_dates[obj['name']] = context_dates
                            print(f"[TRAJECTORY] {obj['name']} context: {num_points} points over {mission_days:.1f} days (full mission)", flush=True)
                        
                        # DETAIL: Plotted Period only (for fine resolution)
                        # Clip to mission bounds
                        detail_start = max(current_date, mission_start)
                        animation_end = current_date + timedelta(days=animation_span_days)
                        detail_end = min(animation_end, mission_end)
                        detail_days = (detail_end - detail_start).total_seconds() / 86400
                        
                        if detail_days > 0:
                            detail_dates = [detail_start + timedelta(days=float(d)) 
                                          for d in np.linspace(0, detail_days, num=num_points)]
                            orbit_dates_lists[obj['name']] = detail_dates
                            print(f"[TRAJECTORY] {obj['name']} detail: {num_points} points over {detail_days:.1f} days (plotted period)", flush=True)
                        else:
                            # Plotted Period doesn't overlap with mission - use mission dates
                            orbit_dates_lists[obj['name']] = trajectory_context_dates.get(obj['name'], [current_date])
                    else:
                        # Use appropriate dates for other object types
                        orbit_dates_lists[obj['name']] = dates_lists.get(obj['name'], dates_list)

            # PLOT TRAJECTORY CONTEXT LAYERS (Full Mission - faded background)
            # This provides mission context while detail layer shows plotted period
            if trajectory_context_dates:
                print(f"\n[TRAJECTORY CONTEXT] Plotting {len(trajectory_context_dates)} full mission trajectories...", flush=True)
                for obj_name, context_dates in trajectory_context_dates.items():
                    obj_info = next((obj for obj in objects if obj['name'] == obj_name), None)
                    if not obj_info or not context_dates:
                        continue
                    
                    # Get fetch ID (use helio_id for Sun-centered if available)
                    fetch_id = obj_info['id']
                    fetch_id_type = obj_info.get('id_type')
                    if center_object_name == 'Sun' and 'helio_id' in obj_info:
                        fetch_id = obj_info['helio_id']
                        fetch_id_type = 'smallbody'
                    
                    # L-476: a planned path around the Sun is drawn by its plan,
                    # solid to today and dashed after, as the website draws it
                    plan = (path_drawing.plan_for(obj_info)
                            if center_object_name == 'Sun' else None)
                    if plan:
                        plan_points = path_drawing.draw_plan(obj_info, plan)
                        if plan_points:
                            for trace in path_drawing.plan_path_traces(
                                    plan_points, color_map(obj_name),
                                    f"{obj_name} Full Mission",
                                    f"{obj_name} Full Mission Trajectory",
                                    f"{obj_name}_full_mission"):
                                fig.add_trace(trace)
                            if show_closest_approach_var.get():
                                from apsidal_markers import add_closest_approach_marker
                                add_closest_approach_marker(
                                    fig=fig,
                                    positions_dict={p['date'].isoformat(): {'x': p['x'], 'y': p['y'], 'z': p['z']}
                                                    for p in plan_points},
                                    obj_name=obj_name,
                                    center_body=center_object_name,
                                    color_map=color_map,
                                    date_range=(plan_points[0]['date'], plan_points[-1]['date']),
                                    marker_color=color_map(obj_name),
                                    obj_info=obj_info,
                                    trace_qualifier='Full Mission',
                                )
                        continue

                    # Fetch trajectory for context layer
                    context_trajectory = fetch_trajectory(fetch_id, context_dates, center_id=center_id, id_type=fetch_id_type)

                    if context_trajectory:
                        x = [pos['x'] for pos in context_trajectory if pos is not None]
                        y = [pos['y'] for pos in context_trajectory if pos is not None]
                        z = [pos['z'] for pos in context_trajectory if pos is not None]
                        
                        if x:  # Only plot if we have data
                            # Get base color and create faded version
                            base_color = color_map(obj_name)
                            
                            mission_legend_group = f"{obj_name}_full_mission"
                            fig.add_trace(
                                go.Scatter3d(
                                    x=x,
                                    y=y,
                                    z=z,
                                    mode='lines',
                                    line=dict(
                                        color=base_color,
                                        width=2,  # Thinner than detail
                                #        dash='dot'  # Dotted line for context
                                    ),
                                #    opacity=0.5,  # Faded
                                    opacity=1.0,  
                                    name=f"{obj_name} Full Mission",
                                    hoverinfo='skip',
                                    legendgroup=mission_legend_group,
                                    showlegend=True
                                )
                            )

                            # Single info marker for mission trajectory
                            mission_info_idx = len(x) // 2
                            fig.add_trace(
                                go.Scatter3d(
                                    x=[x[mission_info_idx]],
                                    y=[y[mission_info_idx]],
                                    z=[z[mission_info_idx]],
                                    mode='markers',
                                    marker=dict(size=8, color=base_color, symbol='cross',
                                                opacity=1.0, line=dict(color='white', width=2)),
                                    name='',
                                    text=[f"{obj_name} Full Mission Trajectory"],
                                    customdata=[f"{obj_name} Full Mission Trajectory"],
                                    hovertemplate='%{text}<extra></extra>',
                                    legendgroup=mission_legend_group,
                                    showlegend=False
                                )
                            )

                            print(f"[TRAJECTORY CONTEXT] Plotted {obj_name} full mission: {len(x)} points", flush=True)
                            
                            # Add closest approach marker for Full Mission (base color)
                            if show_closest_approach_var.get():
                                from apsidal_markers import add_closest_approach_marker
                                
                                # Build positions_dict from context trajectory data
                                positions_dict = {}
                                for i in range(len(x)):
                                    if i < len(context_dates):
                                        positions_dict[context_dates[i].isoformat()] = {
                                            'x': x[i],
                                            'y': y[i],
                                            'z': z[i]
                                        }
                                
                                add_closest_approach_marker(
                                    fig=fig,
                                    positions_dict=positions_dict,
                                    obj_name=obj_name,
                                    center_body=center_object_name,
                                    color_map=color_map,
                                    date_range=(context_dates[0], context_dates[-1]) if context_dates else None,
                                    marker_color=base_color,  # Use base color for Full Mission
                                    obj_info=obj_info,
                                    trace_qualifier='Full Mission',
                                )

            # Plot actual orbits using the orbit_dates_lists (DETAIL layer for trajectories)

            selected_planets = [obj['name'] for obj in objects if obj['var'].get() == 1 and obj['name'] != center_object_name]
            # FIXED: Added center_object_name - was defaulting to 'Sun' causing wrong hover text
            # Pass yellow marker color for trajectory Plotted Period traces
            plot_actual_orbits(fig, selected_planets, orbit_dates_lists, center_id=center_id, show_lines=True, center_object_name=center_object_name, show_closest_approach=show_closest_approach_var.get(), trajectory_marker_color='yellow')
    
            for i, trace in enumerate(fig.data):
                trace_type = type(trace).__name__
                trace_mode = getattr(trace, 'mode', 'N/A')  # Mesh3d has no mode
                print(f"  Trace {i}: {trace.name} ({trace_type}, mode: {trace_mode})", flush=True)

            # ADD THIS SECTION - Plot idealized orbits
            selected_object_names = [obj['name'] for obj in selected_objects]  # Convert to names list
            plot_idealized_orbits(
                fig, 
                selected_object_names,  # Use the names list
                center_id=center_object_name,
                objects=objects,
                planetary_params=active_planetary_params,
                parent_planets=parent_planets,
                color_map=color_map,
                date=dates_list[0] if dates_list else utc_now(),
                days_to_plot=settings['days_to_plot'],
                current_positions=initial_positions,
                fetch_position=fetch_position,
                show_apsidal_markers=show_apsidal_markers_var.get(),
                parent_window=root  
            )

            # ---- Capability B: CAD perigee marker (precision close approach) ----
            # ---- Capability C: Hyperbolic osculating orbit ----------------------
            if center_object_name != 'Sun' and show_apsidal_markers_var.get():
                _add_close_approach_extras(
                    fig=fig,
                    selected_objects=selected_object_names,
                    objects=objects,
                    center_object_name=center_object_name,
                    color_map=color_map,
                    date_obj=dates_list[0] if dates_list else utc_now(),
                    settings=settings,
                    show_apsidal_markers=show_apsidal_markers_var.get(),
                    parent_window=root,
                )

            # ---- Capability D: Perihelion osculating orbit (Sun-centered) --------
            if center_object_name == 'Sun' and show_apsidal_markers_var.get():
                _add_perihelion_osculating_orbit(
                    fig=fig,
                    selected_objects=selected_object_names,
                    objects=objects,
                    color_map=color_map,
                    date_obj=dates_list[0] if dates_list else utc_now(),
                    show_apsidal_markers=show_apsidal_markers_var.get(),
                    parent_window=root,
                )

            # ---- Spacecraft Encounter Markers (Mode 2: pairwise detection) --------
        #    if center_object_name == 'Sun' and show_closest_approach_var.get():
            # ---- Spacecraft Encounter Markers (tagged encounter data) --------
            if show_closest_approach_var.get():                
                _add_spacecraft_encounter_markers(
                    fig=fig,
                    selected_objects=selected_object_names,
                    objects=objects,
                    dates_lists=dates_lists,
                    center_object_name=center_object_name,
                    center_id=center_id,
                    color_map=color_map,
                    show_closest_approach=show_closest_approach_var.get(),
                    positions_cache=positions_over_time,
                )

            for i, trace in enumerate(fig.data):
                print(f"  Trace {i}: {trace.name}", flush=True)      

            # Initialize trace_indices BEFORE trying to use it
            trace_indices = {}
            
            # Find and track the Pluto-Charon Barycenter trace if it exists
            # This trace is added by idealized_orbits.py for Pluto-centered views
            for idx, trace in enumerate(fig.data):
                if trace.name == 'Pluto-Charon Barycenter':
                    trace_indices['Pluto-Charon Barycenter'] = idx
                    break

            # Find and track the Earth-Moon Barycenter trace if it exists
            for idx, trace in enumerate(fig.data):
                if trace.name == 'Earth-Moon Barycenter':
                    trace_indices['Earth-Moon Barycenter'] = idx
                    break

            # Add exoplanet traces if in exoplanet mode
            if is_exoplanet_mode:
                from exoplanet_orbits import plot_exoplanet_orbits, plot_binary_host_stars, calculate_exoplanet_axis_range
                from exoplanet_systems import get_system
                
                # Get unique systems
                exo_systems = set()
                for obj in exo_objects + exo_host_stars:
                    system_id = obj.get('system_id')
                    if system_id:
                        exo_systems.add(system_id)
                
                # Plot each system (orbits and host stars)
                for system_id in exo_systems:
                    system = get_system(system_id)
                    if not system:
                        continue
                    
                    # Get objects for this system
                    system_planets = []
                    for obj in exo_objects:
                        if obj.get('system_id') == system_id:
                            planet_id = obj.get('id')
                            if planet_id:
                                for catalog_planet in system['planets']:
                                    if catalog_planet.get('planet_id') == planet_id:
                                        full_planet = catalog_planet.copy()
                                        full_planet['var'] = obj['var']
                                        full_planet['name'] = obj['name']
                                        full_planet['color'] = obj.get('color', 'lightblue')
                                        system_planets.append(full_planet)
                                        break
                    
                    system_stars = [obj for obj in exo_host_stars 
                                if obj.get('system_id') == system_id]
                    
                    # Plot host star(s)
                    barycenter_obj = next((obj for obj in exo_host_stars 
                                        if obj.get('id_type') == 'barycenter' 
                                        and obj.get('system_id') == system_id 
                                        and obj['var'].get() == 1), None)
                    
                    if system_stars or barycenter_obj or not system['host_star'].get('is_binary'):
                        fig = plot_binary_host_stars(fig, system['host_star'], dates_list[0], 
                                                    show_orbits=True, show_markers=False, system_data=system)
                    
                    # Plot planet orbits (static orbits for the animation)
                    if system_planets:
                        fig = plot_exoplanet_orbits(
                            fig, system_planets, system, dates_list[0],
                            show_orbits=True, show_markers=False  # Markers will be animated
                        )
                
                # Add initial position markers for exoplanets
                for obj in exo_objects:
                    obj_name = obj['name']
                    if obj_name in exoplanet_positions_over_time:
                        positions = exoplanet_positions_over_time[obj_name]
                        if positions and len(positions) > 0:
                            first_pos = positions[0]
                            
                            # Get planet data for hover text
                            system_id = obj.get('system_id')
                            system = get_system(system_id)
                            planet_data = None
                            if system:
                                planet_id = obj.get('id')
                                for catalog_planet in system['planets']:
                                    if catalog_planet.get('planet_id') == planet_id:
                                        planet_data = catalog_planet
                                        break
                            
                            hover_text = f"<b>{obj_name}</b><br>"
                            if planet_data:
                                from formatting_utils import format_maybe_float
                                hover_text += f"Period: {planet_data['period_days']:.2f} days<br>"
                                hover_text += f"Semi-major axis: {planet_data['semi_major_axis_au']:.4f} AU<br>"
                                hover_text += f"Mass: {format_maybe_float(planet_data.get('mass_earth'))} Mearth<br>"
                                if planet_data.get('in_habitable_zone'):
                                    hover_text += "<br><b>* IN HABITABLE ZONE *</b>"
                            
                            trace = go.Scatter3d(
                                x=[first_pos['x']],
                                y=[first_pos['y']],
                                z=[first_pos['z']],
                                mode='markers',
                                marker=dict(
                                    symbol='circle',
                                    color=obj.get('color', 'lightblue'),
                                    size=8 if planet_data and planet_data.get('in_habitable_zone') else 6
                                ),
                                name=obj_name,
                                text=[hover_text],
                                hoverinfo='text',
                                showlegend=True
                            )
                            fig.add_trace(trace)
                            trace_indices[obj_name] = len(fig.data) - 1
                
                print(f"[EXOPLANET ANIMATION] Added {len([k for k in trace_indices if k in exoplanet_positions_over_time])} exoplanet traces", flush=True)

                # Add initial traces for binary stars
                if binary_star_positions_over_time:
                    # Get the system data to access star properties
                    for star_name, positions in binary_star_positions_over_time.items():
                        if positions and len(positions) > 0:
                            first_pos = positions[0]
                            
                            # Find which system this star belongs to and get its properties
                            star_data = None
                            for obj in exo_objects + exo_host_stars:
                                if obj['var'].get() == 1:
                                    sys_id = obj.get('system_id')
                                    if sys_id:
                                        sys = get_system(sys_id)
                                        if sys and sys['host_star'].get('is_binary'):
                                            # Check if this is Star A or Star B
                                            if star_name == sys['host_star']['star_A']['name']:
                                                star_data = sys['host_star']['star_A']
                                                break
                                            elif star_name == sys['host_star']['star_B']['name']:
                                                star_data = sys['host_star']['star_B']
                                                break
                            
                            if star_data:
                                # Calculate temperature-based color and size
                                from exoplanet_stellar_properties import get_temperature_color, calculate_marker_size
                                
                                teff = star_data.get('teff_k', 5778)
                                star_color = get_temperature_color(teff)
                                luminosity = star_data.get('luminosity_solar', 1.0)
                                marker_size = calculate_marker_size(luminosity, base_size=10)
                                
                                hover_text = f"<b>{star_name}</b><br>"
                                hover_text += f"Spectral Type: {star_data.get('spectral_type', 'Unknown')}<br>"
                                hover_text += f"Temperature: {teff} K<br>"
                                hover_text += f"Mass: {star_data.get('mass_solar', 1.0):.2f} Mearth<br>"
                                hover_text += f"Luminosity: {luminosity:.3f} Lsun"
                                
                                trace = go.Scatter3d(
                                    x=[first_pos['x']],
                                    y=[first_pos['y']],
                                    z=[first_pos['z']],
                                    mode='markers',
                                    marker=dict(
                                        symbol='circle',
                                        color=star_color,
                                        size=marker_size
                                    ),
                                    name=star_name,
                                    text=[hover_text],
                                    hoverinfo='text',
                                    showlegend=True
                                )
                                fig.add_trace(trace)
                                trace_indices[star_name] = len(fig.data) - 1
                    
                    print(f"[BINARY ANIMATION] Added {len(binary_star_positions_over_time)} binary star traces", flush=True)

            # Create initial traces for moving objects and store their indices
            for obj in objects:

                # Skip exoplanet objects - already handled above
                if obj.get('object_type') == 'exoplanet':
                    continue

                if obj['var'].get() == 1 and obj['name'] != center_object_name:
                    obj_name = obj['name']
                    obj_positions = positions_over_time.get(obj_name)
                    
                    if obj_positions and len(obj_positions) > 0 and obj_positions[0] is not None and 'x' in obj_positions[0]:
                        obj_data = obj_positions[0]
                        
                        # Use format_detailed_hover_text
                        full_hover_text, minimal_hover_text, satellite_note = format_detailed_hover_text(
                            obj_data, 
                            obj_name, 
                            center_object_name,
                            objects,
                    #        planetary_params,
                            active_planetary_params,
                            parent_planets,
                            CENTER_BODY_RADII,
                            KM_PER_AU,
                            LIGHT_MINUTES_PER_AU,
                            KNOWN_ORBITAL_PERIODS
                        )
                        
                        # Add satellite note if present
                        if satellite_note:
                            full_hover_text += satellite_note

                        trace = go.Scatter3d(
                            x=[obj_data['x']],
                            y=[obj_data['y']],
                            z=[obj_data['z']],
                            mode='markers',
                            marker=dict(symbol=obj['symbol'], color=obj['color'], size=6),
                            name=obj_name,
                            text=[full_hover_text],
                            customdata=[minimal_hover_text],
                            hovertemplate='%{text}<extra></extra>',
                            showlegend=True
                        )
                        fig.add_trace(trace)
                        trace_indices[obj_name] = len(fig.data) - 1
                    else:
                        # If no initial position, still create a trace for the legend
                        trace = go.Scatter3d(
                            x=[None], y=[None], z=[None],
                            mode='markers',
                            marker=dict(symbol=obj['symbol'], color=obj['color'], size=6),
                            name=obj_name,
                            text=[obj_name],
                            customdata=[obj_name],
                            hovertemplate='%{text}<extra></extra>',
                            showlegend=True
                        )
                        fig.add_trace(trace)
                        trace_indices[obj_name] = len(fig.data) - 1

            
            # ============ ADD COMET TAILS INTEGRATION ============
            # Conservative comet tail integration for first frame
            # Note: For animations, we only add tails to the initial figure state
            # as recalculating them every frame would be too expensive
        #    if len(dates_list) > 0:
        #        first_frame_date = dates_list[0]
        #        print(f"\n[COMET TAILS] Adding comet tails for animation initial state (date: {first_frame_date})", flush=True)
                
        #        for obj in objects:

            if len(dates_list) > 0:
                first_frame_date = dates_list[0]
                print(f"\n[COMET TAILS] Adding comet tails for animation initial state (date: {first_frame_date})", flush=True)
                
                # Sun position for correct tail direction when center != Sun
                _sun_positions = positions_over_time.get('Sun')
                if _sun_positions and len(_sun_positions) > 0 and _sun_positions[0] is not None:
                    _sp = _sun_positions[0]
                    _sun_pos_tuple = (_sp.get('x', 0), _sp.get('y', 0), _sp.get('z', 0))
                else:
                    _sun_pos_tuple = (0, 0, 0)

                for obj in objects:

                    if obj['var'].get() == 1:
                        # Check if this is a comet by its properties

                        is_comet = (
                            obj.get('object_type') in ['orbital', 'trajectory'] and
                            obj.get('id_type') in ['smallbody', 'id'] and  # Numeric IDs for ambiguous comets
                            obj.get('symbol') == 'diamond' and
                            obj.get('show_tails', True)  # Fragments: show_tails=False suppresses tail viz
                        )

                        obj_name = obj['name']
                        if is_comet and obj_name in positions_over_time:
                            # (C2a fix) When per-frame comet tails are ON, the
                            # engine OWNS this comet's tails: its allocation IS
                            # the frame-1 content. Adding the static frame-1
                            # tails too doubled every trace (nucleus and Sun
                            # Direction appeared twice; the originals sat
                            # frozen beneath the animated copies). MAPS stays
                            # frame-1 here (excluded from per-frame mode).
                            try:
                                _tails_engine_owned = (
                                    animate_comet_tails_var.get() == 1
                                    and obj_name != 'MAPS')
                            except Exception:
                                _tails_engine_owned = False
                            if _tails_engine_owned:
                                print(f"[ANIMATION] {obj_name}: per-frame "
                                      f"comet tails ON -- frame-1 static "
                                      f"tails skipped (engine owns them).",
                                      flush=True)
                                continue
                            # Get position for first frame
                            obj_positions = positions_over_time.get(obj_name)
                            if obj_positions and len(obj_positions) > 0 and obj_positions[0] is not None:
                                first_position = obj_positions[0]
                                print(f"Processing comet tails for {obj_name} in animation...", flush=True)
                        #        fig = add_comet_tails_to_figure(
                        #            fig,
                        #            obj_name,
                        #            first_position,
                        #            center_object_name,
                            #        current_date=date_obj
                        #            current_date=first_frame_date
                        #        )

                                fig = add_comet_tails_to_figure(
                                    fig,
                                    obj_name,
                                    first_position,
                                    center_object_name,
                            #        current_date=date_obj
                                    current_date=first_frame_date,
                                    sun_position=_sun_pos_tuple
                                )

            # ============ END COMET TAILS INTEGRATION ============

            # NOW create frames - after trace_indices has been defined
            # =================================================================
            # OPTIMIZATION: frames carry ONLY the traces the frame loop updates
            # (single-point object/barycenter markers registered in
            # trace_indices, plus Phase-3 per-frame engine element groups). Orbit paths, idealized orbits, trajectory layers,
            # comet tails, and the center marker added after static_trace_count
            # never change across frames -- leaving them out of go.Frame keeps
            # their initial data live in the figure while removing them from
            # every frame's payload. Previously frames deep-copied EVERY trace
            # after the static fence: N_frames copies of every orbit line were
            # serialized into the saved HTML without ever being modified.
            # Fix: 21/51 Phase 1 (June 2026).
            # =================================================================
            # (Phase 3 Session B/C) Per-frame engine allocation. Session C
            # adds the engine Sun-trajectory contract (the B3-bonus
            # barycenter fix): sun-direction elements need the REAL Sun.
            # Resolution: positions_over_time['Sun'] (checkbox on) -> engine
            # fetch of the full Sun trajectory (checkbox off; one Horizons
            # call per frame, the cost of one extra checked object) -> None
            # (fetch failed; sun-direction elements suppressed at allocation).
            _engine_specs = collect_perframe_elements(
                center_object_name, list(positions_over_time.keys()),
                center_shell_radius_au=getattr(
                    fig, '_shell_outermost_radius_au', None),
                center_shell_range=_shell_axis_range)  # L-385
            _engine_sun_traj = positions_over_time.get('Sun')
            if (_engine_sun_traj is None
                    and any(s['needs_sun_position'] for s in _engine_specs)
                    and center_object_name != 'Sun'):
                print("[ANIMATION] Sun checkbox off -- fetching Sun trajectory "
                      "for sun-direction elements "
                      f"({len(dates_list)} frames)...", flush=True)
                _fetched = []
                for _d in dates_list:
                    _sf = fetch_position('10', _d, center_id=center_id)
                    if not _sf or 'x' not in _sf:
                        _fetched = None
                        break
                    _fetched.append(_sf)
                _engine_sun_traj = _fetched
            elif _engine_sun_traj is None and center_object_name == 'Sun':
                # Heliocentric: the Sun IS the origin at every frame.
                _engine_sun_traj = [{'x': 0.0, 'y': 0.0, 'z': 0.0}
                                    for _ in dates_list]

            def _engine_sun_pos_at(_k):
                """Per-frame Sun position for engine rebuilds. Guaranteed
                real whenever a sun-needing group exists (suppression at
                allocation otherwise); (0,0,0) is returned only for
                builders that ignore it."""
                if (_engine_sun_traj and _k < len(_engine_sun_traj)
                        and _engine_sun_traj[_k] is not None
                        and 'x' in _engine_sun_traj[_k]):
                    _s = _engine_sun_traj[_k]
                    return (_s['x'], _s['y'], _s['z'])
                return (0, 0, 0)

            perframe_groups, _engine_kb = allocate_perframe_elements(
                fig, _engine_specs, positions_over_time, _engine_sun_traj,
                dates_list)
            _perframe_indices = set()
            _perframe_missing_noted = set()
            for _grp in perframe_groups:
                _perframe_indices.update(_grp['indices'])

            # (Phase 4 render-gate, Tony's call) Per-body extent of the
            # allocated frame-1 elements, measured from each body's center.
            # The largest active element (sodium tail >> magnetosphere) sets
            # the size, so the tracking window and the Fly To dropdown frame
            # whatever is actually on, instead of a body-radius multiple that
            # frames one element and cuts off another. One measurement, two
            # consumers (camera tracking + Fly To).
            from shared_utilities import traces_extent_from_center as _extent_fn
            _perframe_body_extent = {}
            for _grp in perframe_groups:
                _b = _grp['body']
                if _grp['spec'].get('center_fixed'):
                    _bc = (0.0, 0.0, 0.0)
                else:
                    _bt = positions_over_time.get(_b)
                    if not _bt or _bt[0] is None or 'x' not in _bt[0]:
                        continue
                    _bc = (_bt[0]['x'], _bt[0]['y'], _bt[0]['z'])
                _gt = [fig.data[_ix] for _ix in _grp['indices']
                       if _ix < len(fig.data)]
                _ge = _extent_fn(_gt, _bc)
                if _ge > _perframe_body_extent.get(_b, 0.0):
                    _perframe_body_extent[_b] = _ge

            dynamic_trace_indices = sorted(set(
                idx for idx in trace_indices.values()
                if static_trace_count <= idx < len(fig.data)
            ).union(_perframe_indices))
            _frame_pos_by_trace_idx = {abs_idx: i for i, abs_idx in enumerate(dynamic_trace_indices)}
            _frames_excluded = (len(fig.data) - static_trace_count) - len(dynamic_trace_indices)
            print(f"[ANIMATION] Static shell traces (before fence): {static_trace_count}", flush=True)
            print(f"[ANIMATION] Frame-updated traces: {len(dynamic_trace_indices)}; "
                  f"constant traces excluded from frames: {_frames_excluded}", flush=True)
            
            # Helper function to convert absolute trace index to frame_data index
            def to_frame_idx(absolute_idx):
                """Convert absolute fig.data index to its position in frame_data.
                Returns None if this trace is not carried in frames (static
                shells before the fence, or constant traces such as orbit
                paths that frames never modify)."""
                return _frame_pos_by_trace_idx.get(absolute_idx)
            
            # (Phase 4) Camera tracking setup: when a tracked body is
            # selected, each frame's layout will carry scene axis ranges
            # centered on the body's position at that frame -- the view
            # window translates with the body while the CAMERA stays free
            # (the user can still orbit during playback; range-tracking,
            # unlike frame-driven camera eyes, does not fight the mouse).
            # House pattern: the Fly To buttons zoom by moving ranges, not
            # by flying the camera inside an AU-scale cube, which keeps
            # this precision- and clipping-safe at any heliocentric
            # distance. Requires redraw=True in the animate args (already
            # set) for frame layouts to apply.
            _track_body = None
            _track_radius = None
            try:
                _tc = track_camera_var.get()
            except Exception:
                _tc = 'None (free camera)'
            if _tc and not _tc.startswith('None'):
                _ttraj = positions_over_time.get(_tc)
                if _ttraj and any(_p is not None and 'x' in _p for _p in _ttraj):
                    _track_body = _tc
                    # (Phase 4 render-gate, Tony's call) Size the window to
                    # the LARGEST ACTIVE element's measured extent: the
                    # sodium tail (~1400 body radii) opens it to hold the
                    # whole tail; magnetosphere-only collapses it back tight;
                    # a bare body with no per-frame elements falls back to
                    # the orbital-distance formula. 1.2x margin; a small
                    # absolute floor prevents a tiny element from over-zooming
                    # the body marker to fill the view.
                    _elem_extent = _perframe_body_extent.get(_tc, 0.0)
                    if _elem_extent > 0:
                        _track_radius = max(_elem_extent * 1.2, 0.0005)
                        _track_size_note = 'element-sized'
                    else:
                        _t_first = next(_p for _p in _ttraj
                                        if _p is not None and 'x' in _p)
                        _t_dist = (_t_first['x']**2 + _t_first['y']**2
                                   + _t_first['z']**2) ** 0.5
                        _track_radius = 0.1 + _t_dist * 0.05
                        _track_size_note = 'orbital-distance'
                    print(f"[ANIMATION] Camera tracking: {_track_body}, "
                          f"view half-width {_track_radius:.5f} AU "
                          f"({_track_radius * KM_PER_AU:,.0f} km) "
                          f"[{_track_size_note}]", flush=True)
                else:
                    print(f"[ANIMATION] NOTE: camera tracking requested for "
                          f"{_tc!r} but it has no animated positions -- "
                          f"tracking disabled for this run.", flush=True)

            # (Phase 4 render-gate fix) One dtick for the tracked window,
            # computed once and emitted on EVERY frame layout below. The
            # grid flicker (grid present at the initial view and the final
            # frame, absent mid-animation) was a layout-merge inheritance
            # hazard: a range-ONLY frame left dtick, aspectmode, and the
            # grid styling to inheritance, which Plotly did not reliably
            # reapply to a 3D scene per frame. Same discipline as the C2
            # trace-visibility fix, one layer up -- every frame carries the
            # COMPLETE axis spec, nothing inherited.
            _track_dtick = None
            if _track_radius is not None:
                from visualization_utils import _calculate_grid_dtick
                _track_dtick = _calculate_grid_dtick(_track_radius * 2)

            # (Phase 4 render-gate fix) JS relayout data for camera tracking.
            # The frame.layout path below works for a large window but Plotly
            # silently drops a per-frame 3D scene range when the window is
            # tiny relative to the body's offset from origin (sodium-tail-off
            # case), and the body-centered INITIAL view did not take effect
            # either. A post_script (save_utils._inject_camera_tracking)
            # applies the window with Plotly.relayout on load (centers the
            # body) and on every plotly_animatingframe (holds the window) --
            # the documented-reliable path for driving a 3D scene during
            # animation. Keyed by frame name (the date string) so the slider
            # and Play both hit it. frame.layout is kept as the no-JS
            # fallback; the relayout runs after the frame and wins.
            if _track_body is not None and _track_dtick is not None:
                _track_traj = positions_over_time.get(_track_body) or []
                _track_by_name = {}
                _track_first = None
                for _ti, _tp in enumerate(_track_traj):
                    if _tp is None or 'x' not in _tp or _ti >= len(dates_list):
                        continue
                    _xyz = [_tp['x'], _tp['y'], _tp['z']]
                    _track_by_name[dates_list[_ti].strftime('%Y-%m-%d %H:%M')] = _xyz
                    if _track_first is None:
                        _track_first = _xyz
                fig._track_relayout_data = {
                    'hw': _track_radius,
                    'dtick': _track_dtick,
                    'first': _track_first,
                    'byName': _track_by_name,
                }

            def _track_axis(_c):
                # Complete per-axis spec: range + explicit autorange-off +
                # dtick + grid styling. Nothing left to inheritance.
                return dict(
                    range=[_c - _track_radius, _c + _track_radius],
                    autorange=False,
                    dtick=_track_dtick,
                    showgrid=True, gridcolor='gray',
                    showbackground=True, backgroundcolor='black')

            def _track_frame_layout(_i):
                """Per-frame scene window centered on the tracked body,
                carrying the COMPLETE axis spec every frame (range, dtick,
                aspectmode, grid styling) -- never range alone. Plotly
                applies a frame's layout as a MERGE, so any omitted axis
                property inherits whatever the previous frame left, which
                redrew the 3D grid inconsistently. Returns None when
                tracking is off or the body's position is missing at this
                frame (the view then holds its last window)."""
                if _track_body is None:
                    return None
                _tp = positions_over_time.get(_track_body)
                _e = _tp[_i] if _tp and _i < len(_tp) else None
                if _e is None or 'x' not in _e:
                    return None
                return go.Layout(scene=dict(
                    xaxis=_track_axis(_e['x']),
                    yaxis=_track_axis(_e['y']),
                    zaxis=_track_axis(_e['z']),
                    aspectmode='cube',
                    aspectratio=dict(x=1, y=1, z=1)))

            for i in range(N):
                # Copy only frame-updated traces (static shells and constant
                # traces like orbit paths are not carried in frames)
                frame_data = [copy.deepcopy(fig.data[idx]) for idx in dynamic_trace_indices]
                current_date = dates_list[i]
                
                # Update position traces for selected objects
                # First, update exoplanet positions
                for obj_name in exoplanet_positions_over_time:
                    if obj_name in trace_indices:
                        trace_idx = trace_indices[obj_name]
                        frame_idx = to_frame_idx(trace_idx)
                        if frame_idx is None:
                            continue  # Skip static traces
                        positions = exoplanet_positions_over_time[obj_name]
                        
                        if i < len(positions):
                            pos = positions[i]
                            frame_data[frame_idx].x = [pos['x']]
                            frame_data[frame_idx].y = [pos['y']]
                            frame_data[frame_idx].z = [pos['z']]
                            frame_data[frame_idx].visible = True
                        else:
                            frame_data[frame_idx].visible = False
                
                # Update binary star positions
                for star_name in binary_star_positions_over_time:
                    if star_name in trace_indices:
                        trace_idx = trace_indices[star_name]
                        frame_idx = to_frame_idx(trace_idx)
                        if frame_idx is None:
                            continue  # Skip static traces
                        positions = binary_star_positions_over_time[star_name]
                        
                        if i < len(positions):
                            pos = positions[i]
                            frame_data[frame_idx].x = [pos['x']]
                            frame_data[frame_idx].y = [pos['y']]
                            frame_data[frame_idx].z = [pos['z']]
                            frame_data[frame_idx].visible = True
                        else:
                            frame_data[frame_idx].visible = False

                # REMOVED Dec 7, 2026 (L-558, Pluto's fold, ruling 13): the
                # Pluto-centred view's barycentre mark, placed by a typed
                # 0.0000137 AU along the line to Charon (L-509). JPL's own
                # place of the barycentre is the one drawn.

                # Update Earth-Moon Barycenter position (derived from Moon)
                if 'Earth-Moon Barycenter' in trace_indices and center_object_name == 'Earth':
                    trace_idx = trace_indices['Earth-Moon Barycenter']
                    frame_idx = to_frame_idx(trace_idx)
                    moon_positions = positions_over_time.get('Moon')
                    
                    if frame_idx is not None and moon_positions and i < len(moon_positions) and moon_positions[i] is not None:
                        moon_pos = moon_positions[i]
                        if 'x' in moon_pos:
                            EMB_DIST_AU = 0.0000312  # ~4,670 km
                            mx, my, mz = moon_pos['x'], moon_pos['y'], moon_pos['z']
                            moon_dist = (mx**2 + my**2 + mz**2)**0.5
                            if moon_dist > 0:
                                bary_x = EMB_DIST_AU * (mx / moon_dist)
                                bary_y = EMB_DIST_AU * (my / moon_dist)
                                bary_z = EMB_DIST_AU * (mz / moon_dist)
                                frame_data[frame_idx].x = [bary_x]
                                frame_data[frame_idx].y = [bary_y]
                                frame_data[frame_idx].z = [bary_z]
                                frame_data[frame_idx].visible = True

                # Then update regular solar system objects
                for obj in objects:
                        if obj['var'].get() == 1 and obj['name'] != center_object_name:
                            obj_name = obj['name']
                                        
                            # Skip exoplanets - already handled above
                            if obj.get('object_type') == 'exoplanet':
                                continue
                                        
                            if obj_name in positions_over_time and obj_name in trace_indices:
                                trace_idx = trace_indices[obj_name]
                                frame_idx = to_frame_idx(trace_idx)
                                if frame_idx is None:
                                    continue  # Skip static traces
                                obj_positions = positions_over_time[obj_name]
                                            
                                if i < len(obj_positions) and obj_positions[i] is not None and 'x' in obj_positions[i]:
                                    obj_data = obj_positions[i]

                                    # Use format_detailed_hover_text
                                    full_hover_text, minimal_hover_text, satellite_note = format_detailed_hover_text(
                                        obj_data, 
                                        obj_name, 
                                        center_object_name,
                                        objects,
                                #        planetary_params,
                                        active_planetary_params,
                                        parent_planets,
                                        CENTER_BODY_RADII,
                                        KM_PER_AU,
                                        LIGHT_MINUTES_PER_AU,
                                        KNOWN_ORBITAL_PERIODS
                                    )
                                                
                                    # Add satellite note if present
                                    if satellite_note:
                                        full_hover_text += satellite_note

                                    # Update the trace with new position data
                                    frame_data[frame_idx].x = [obj_data['x']]
                                    frame_data[frame_idx].y = [obj_data['y']]
                                    frame_data[frame_idx].z = [obj_data['z']]
                                    frame_data[frame_idx].text = [full_hover_text]
                                    frame_data[frame_idx].customdata = [minimal_hover_text]
                                    frame_data[frame_idx].visible = True
                                else:
                                    # If position is missing for this frame, make the object invisible
                                    frame_data[frame_idx].visible = False

                # (Phase 3 Session B/C) Per-frame engine: rebuild each element
                # group at this frame's body (and Sun) position by calling
                # the same builder the static dispatch uses. Rebuilds run
                # QUIET (stdout suppressed) so per-builder console messages
                # print once at allocation, not once per frame (O13a).
                # Variable-count elements (comet tails) are padded to their
                # allocated slot count; fixed elements assert exact count.
                # (C2-fix) EVERY trace written into a frame slot carries an
                # EXPLICIT visible value: Plotly applies frame traces as a
                # MERGE onto current state, so an omitted 'visible' inherits
                # whatever the slot last held -- a slot once dummied to
                # visible=False would otherwise never reappear (the C2b
                # vanishing-tail / C2c vanishing-indicator mechanism).
                for _grp in perframe_groups:
                    if _grp['spec'].get('center_fixed'):
                        _bp = {'x': 0.0, 'y': 0.0, 'z': 0.0}
                    else:
                        _btraj = positions_over_time.get(_grp['body'])
                        _bp = _btraj[i] if _btraj and i < len(_btraj) else None
                    if _bp is None or 'x' not in _bp:
                        # Full replacement with explicit invisible dummies --
                        # never mutate copies (merge semantics), never blank
                        # silently (one diagnostic note per body).
                        if _grp['body'] not in _perframe_missing_noted:
                            _perframe_missing_noted.add(_grp['body'])
                            print(f"[ANIMATION] NOTE: {_grp['body']} position "
                                  f"missing at frame {i}; its per-frame "
                                  f"elements are hidden for such frames.",
                                  flush=True)
                        for _abs in _grp['indices']:
                            _fi = to_frame_idx(_abs)
                            if _fi is not None:
                                frame_data[_fi] = _perframe_dummy_trace()
                        continue
                    _spos = _engine_sun_pos_at(i)
                    _rebuilt = build_perframe_traces(
                        _grp['spec'], (_bp['x'], _bp['y'], _bp['z']), _spos,
                        frame_entry=_bp, frame_date=dates_list[i], quiet=True)
                    if _grp['spec'].get('variable_count'):
                        _rebuilt = _pad_perframe_traces(_rebuilt, _grp['count'],
                                                        _grp['body'],
                                                        _grp['element'], i)
                    assert len(_rebuilt) == _grp['count'], (
                        f"[ANIMATION] FATAL: per-frame builder for "
                        f"{_grp['body']}/{_grp['element']} returned "
                        f"{len(_rebuilt)} traces at frame {i}, allocated "
                        f"{_grp['count']} -- trace-count stability violated "
                        f"(see ANIMATION_ENGINE_DESIGN_v1.md sec 2)")
                    _normalize_perframe_visibility(_rebuilt)
                    for _k, _abs in enumerate(_grp['indices']):
                        _fi = to_frame_idx(_abs)
                        if _fi is not None:
                            frame_data[_fi] = _rebuilt[_k]

                # Create frame with selective trace update
                # The traces parameter tells Plotly which fig.data indices this frame updates
                _frame_kwargs = dict(
                    data=frame_data,
                    traces=dynamic_trace_indices,  # Only update dynamic traces, not static shells
                    name=str(dates_list[i].strftime('%Y-%m-%d %H:%M')))
                # (Phase 4) Camera tracking: this frame's layout carries the
                # scene ranges centered on the tracked body (None = tracking
                # off, or the body's position is missing at this frame --
                # the view then simply holds its last window).
                # NOTE (June 13): the Item-1 experiment that dropped this
                # per-frame layout was RENDER-FALSIFIED -- frames-data-only
                # did not make the cube uniform (the JS relayout is overridden
                # by Plotly per-frame autorange), and removing frame.layout
                # cost the large-window partial-hold and the no-JS fallback.
                # Reverted. The real fix (autorange suppression) is a
                # dedicated-session item; see the camera-tracking residual in
                # LEDGER_orrery_consolidated.md.
                _tl = _track_frame_layout(i)
                if _tl is not None:
                    _frame_kwargs['layout'] = _tl
                frames.append(go.Frame(**_frame_kwargs))


            # Get axis range using orbital parameters (same as static plots)
            if is_exoplanet_mode and exo_objects:
                # Use exoplanet-specific axis range calculation
                from exoplanet_orbits import calculate_exoplanet_axis_range
                from exoplanet_systems import get_system
                
                # Get all selected exoplanet systems
                all_exo_planets = []
                for obj in exo_objects:
                    system_id = obj.get('system_id')
                    if system_id:
                        system = get_system(system_id)
                        if system:
                            planet_id = obj.get('id')
                            for catalog_planet in system['planets']:
                                if catalog_planet.get('planet_id') == planet_id:
                                    all_exo_planets.append(catalog_planet)
                                    break
                
                if all_exo_planets:
                    axis_range = calculate_exoplanet_axis_range(all_exo_planets)
                    # Convert to list for Plotly
                    axis_range = [-axis_range, axis_range]
                    print(f"[EXOPLANET ANIMATION] Using exoplanet axis range: +/-{axis_range[1]:.4f} AU", flush=True)
                else:
                    axis_range = get_animation_axis_range(
            #            scale_var, custom_scale_entry, objects, planetary_params, 
                        scale_var, custom_scale_entry, objects, active_planetary_params,
                        parent_planets, center_object_name, none_if_empty=True,
                        positions=farthest_frame_positions(positions_over_time,
                                                           active_planetary_params)
                    )
            else:
                axis_range = get_animation_axis_range(
            #        scale_var, custom_scale_entry, objects, planetary_params, 
                    scale_var, custom_scale_entry, objects, active_planetary_params,
                    parent_planets, center_object_name, none_if_empty=True,
                    positions=farthest_frame_positions(positions_over_time,
                                                       active_planetary_params)
                )

            # (Session C) Auto scale honors center-shell extent: the cube must
            # hold BOTH the orbital extent and the shells -- the larger of the
            # two, never shell extent alone (that is the Finding-1 photosphere
            # collapse). _shell_axis_range is non-None only under Auto with
            # center shells rendered (add_center_body_shells); manual scale is
            # therefore never overridden here.
            if _shell_axis_range is not None and axis_range is not None:
                _half = max(abs(axis_range[1]), abs(_shell_axis_range[1]))
                axis_range = [-_half, _half]
            elif axis_range is None:
                # L-385 (2026-10-19): nothing orbits. The shells alone size
                # the view, where the 1 AU default used to win; with no
                # shells either, the default stays.
                axis_range = (list(_shell_axis_range) if _shell_axis_range is not None
                              else [-1, 1])

            # Manual grid spacing (dtick) override -- item 19.3. Blank/0 -> None
            # (auto_dtick handles it); a positive value overrides the grid on
            # the free-camera animation (S2), under Auto and Manual scale alike;
            # camera-tracked frames build their own grid (track_camera_var).
            try:
                _cd = float(custom_dtick_entry.get().strip())
                custom_dtick = _cd if _cd > 0 else None
            except (ValueError, AttributeError):
                custom_dtick = None

                        
            # Celestial sphere: star background + coordinate grid (static backdrop)
            if (star_background_var.get() or celestial_grid_var.get()
                    or constellation_names_var.get() ):
                add_celestial_sphere_traces(
                    fig, axis_range,
                    show_stars=star_background_var.get(),
                    show_names=star_names_var.get(),
                    show_grid=celestial_grid_var.get(),
                    show_labels=celestial_grid_labels_var.get(),
                    show_constellation_names=constellation_names_var.get()
                )

            # Update layout with dynamic scaling
            fig.update_layout(

                scene=build_scene(
                    axis_range,
                    camera=get_default_camera(),
                    domain=dict(x=[0.2, 1.0], y=[0.0, 1.0]),
                    auto_dtick=True,
                    autorange=False,
                    dtick=custom_dtick,   # item 19.3 manual override (None -> auto)
                ),

                paper_bgcolor='black',
                plot_bgcolor='black',
                title_font_color='white',
                font_color='white',
                title="Paloma's Orrery - Animation Over Below Dates",
                showlegend=True,
                legend=dict(
                    font=dict(color='white'),
                    x=1,
                    y=1,
                    xanchor='left',
                    yanchor='top'
                ),

        #        margin=dict(l=75, r=50, t=100, b=100),
                margin=dict(l=75, r=50, t=80, b=50),

                annotations=[

                    # NEW: Coordinate System explanation box
                    dict(

                        text="<b>Ecliptic Coordinates (J2000):</b><br><br>"
                            "<b>+X:</b> Vernal equinox (VE marker, RA=0h)<br><br>"
                            "<b>+Z:</b> Ecliptic North (NEP)<br><br>"
                            "<b>XY plane:</b> Ecliptic<br><br>"
                            "<i>Enable Celestial Grid to see the coordinate circles;<br>hover the + on each circle to see what it is</i>" if not is_exoplanet_mode
                            else "<b>Coordinate System (Exoplanet):</b><br><br>"
                            "<b>Origin:</b> Host star at (0, 0, 0)<br><br>"
                            "<b>XY plane:</b> Sky plane (perpendicular to Earth)<br><br>"
                            "<b>+Z:</b> Toward Earth (line of sight)<br><br>"
                            "<i>Local system independent of solar system</i>",

                        xref='paper',
                        yref='paper',
                        x=-0.04,
                        y=0.7,  
                        showarrow=False,
                        font=dict(size=11, color='white'),
                        align='left',
                        xanchor='left',
                        yanchor='top',
                        bgcolor='rgba(0, 0, 0, 0.3)',
                        bordercolor='white',
                        borderwidth=1,
                        borderpad=4
                    ),

                    dict(
                        text="Search: <a href='https://www.nasa.gov/' target='_blank'>NASA</a>",
                        xref='paper',
                        yref='paper',
                        x=0,
                        y=0.35,
                        showarrow=False,
                        font=dict(size=12, color='white'),
                        align='left',
                        xanchor='left',
                        yanchor='top'
                    ),
                    dict(
                        text="Data source: <a href='https://ssd.jpl.nasa.gov/horizons/app.html#/' target='_blank'>JPL Horizons</a>",
                        xref='paper',
                        yref='paper',
                        x=0,
                        y=0.3,
                        showarrow=False,
                        font=dict(size=12, color='white'),
                        align='left',
                        xanchor='left',
                        yanchor='top'
                    ),
                    dict(
                        text="Click on the legend items <br>to toggle them off or back on:",
                        xref='paper',
                        yref='paper',
                        x=0.95,
                        y=1.07,
                        showarrow=False,
                        font=dict(size=12, color='white'),
                        align='left',
                        xanchor='left',
                        yanchor='top'
                    ),
                ],
                updatemenus=[
                    dict(
                        type='buttons',
                        showactive=False,
                        buttons=[
                            dict(label='Play  ',
                                method='animate',
                                args=[None, {'frame': {'duration': 500, 'redraw': True},
                                        'fromcurrent': True,
                                        'transition': {'duration': 0}}]),
                            dict(label='Pause',
                                method='animate',
                                args=[[None], {'frame': {'duration': 0},
                                                'mode': 'immediate',
                                                'transition': {'duration': 0}}])
                        ],
                        x=0.1,
                        y=0.85
                    )
                ]
            )

            # Add sliders for date navigation
            sliders = [dict(
                active=0,
                steps=[dict(method='animate',
                            args=[[str(dates_list[k].strftime('%Y-%m-%d %H:%M'))],
                                {'frame': {'duration': 500, 'redraw': True},
                                'mode': 'immediate'}],
                            label=dates_list[k].strftime('%Y-%m-%d %H:%M')) for k in range(N)],
                transition=dict(duration=0),
                x=0,
                y=0,
                currentvalue=dict(font=dict(size=14), prefix='Date: ', visible=True, xanchor='center'),
                len=1.0
            )]

            # First, assign frames to the figure
            fig.frames = frames


            # Then update layout with sliders
            fig.update_layout(sliders=sliders)

            # Now set the initial slider position (outside try/except)
            fig.layout.sliders[0].active = 0

            # Explicitly sync the displayed data with the first frame's data
            # Note: frames carry ONLY frame-updated traces (sparse), so the
            # absolute trace index must map through to_frame_idx -- plain
            # subtraction of static_trace_count would misalign now that
            # constant traces (orbit paths etc.) are excluded from frames.
            # Fix: 21/51 Phase 1 (June 2026).
            for obj_name, trace_idx in trace_indices.items():
                frame_idx = to_frame_idx(trace_idx)  # None if not carried in frames
                if (frame_idx is not None and
                    trace_idx < len(fig.data) and 
                    len(frames) > 0 and 
                    frame_idx < len(frames[0].data)):
                    fig.data[trace_idx].x = frames[0].data[frame_idx].x
                    fig.data[trace_idx].y = frames[0].data[frame_idx].y
                    fig.data[trace_idx].z = frames[0].data[frame_idx].z
                    fig.data[trace_idx].text = frames[0].data[frame_idx].text
                    fig.data[trace_idx].customdata = frames[0].data[frame_idx].customdata
                    fig.data[trace_idx].visible = frames[0].data[frame_idx].visible

            # Add hover toggle buttons
            fig = add_hover_toggle_buttons(fig)

            # Add camera view buttons with dropdown for different target objects
            fig = add_look_at_object_buttons(fig, initial_positions, center_object_name,
                                             show_target_marker=(_track_body is None))            
          
            fig = add_fly_to_object_buttons(fig, initial_positions, center_object_name,
                                            target_extents=_perframe_body_extent)  # NEW

            # (Phase 4) Camera tracking: start at the frame-1 tracked window
            # with a grid sized to it; the per-frame layouts then carry the
            # window along. Placed after the main layout/buttons so nothing
            # downstream overrides the initial ranges.
            if _track_body is not None and _track_dtick is not None:
                _tl0 = _track_frame_layout(0)
                if _tl0 is not None:
                    # Same complete spec as the frames; merges onto the main
                    # layout, preserving camera, domain, and axis titles.
                    fig.update_layout(scene=_tl0.scene)
                    print(f"[ANIMATION] Camera tracking: initial view at "
                          f"{_track_body}'s frame-1 window, grid "
                          f"{_track_dtick:.6f} AU", flush=True)

            # Add URL buttons before showing/saving
            fig = add_url_buttons(fig, objects, selected_objects)            

            # Generate default name with timestamp
            current_date = STATIC_TODAY
            default_name = f"{center_object_name}_system_animation_{current_date.strftime('%Y%m%d_%H%M')}"

            show_animation_safely(fig, default_name)

            # Store fig for social media export
            _last_plotted_fig[0] = fig
            _last_plot_name[0] = default_name

            # Update output_label with instructions (schedule on main thread for macOS)

            root.after(0, lambda: output_label.config(
                text=f"Animation of objects around {center_object_name} opened in browser."
            ))
            root.after(0, lambda: progress_bar.stop())

        except Exception as e:
            root.after(0, lambda msg=str(e): output_label.config(text=f"Error during animation: {msg}"))
            print(f"Error during animation: {e}", flush=True)
            traceback.print_exc()
            root.after(0, lambda: progress_bar.stop())        

    # Create and start monitored thread
    animation_thread = create_monitored_thread(shutdown_handler, animation_worker)
    animation_thread.start()

def on_closing():
    """Handle cleanup when the main window is closed."""
    try:
        # Save window geometry and sash positions
        save_window_config()
        
        # Clean up temp cache
        if os.path.exists(TEMP_CACHE_FILE):
            os.remove(TEMP_CACHE_FILE)
            print("[CLEANUP] Temporary cache file removed", flush=True)
        
        # Existing cleanup code...
        temp_files = ["palomas_orrery.html", "palomas_orrery_animation.html"]
        for temp_file in temp_files:
            try:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
            except:
                pass
    finally:
        root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)

# FIXED: periodic config save -- on_closing doesn't fire when terminal is killed in VS Code
def periodic_config_save():
    save_window_config()
    root.after(300000, periodic_config_save)  # save every 5 minutes

root.after(300000, periodic_config_save)

# Function to set Paloma's Birthday
def set_palomas_birthday():
    update_date_fields(datetime(2005, 2, 4, 1))

# Function to update date fields
def update_date_fields(new_date):
    entry_year.delete(0, tk.END)
    entry_year.insert(0, new_date.year)
    entry_month.delete(0, tk.END)
    entry_month.insert(0, new_date.month)
    entry_day.delete(0, tk.END)
    entry_day.insert(0, new_date.day)
    entry_hour.delete(0, tk.END)
    entry_hour.insert(0, new_date.hour)
    entry_minute.delete(0, tk.END)
    entry_minute.insert(0, new_date.minute)

# NOW define fill_now AFTER update_date_fields
def fill_now():
    now = utc_now()
    update_date_fields(now)
    sync_end_date_from_days()

    # Also ensure event bindings are set up
    if not hasattr(fill_now, 'initialized'):

        # Bind events for synchronization
        # When start date or days change, update end date
        entry_year.bind('<FocusOut>', lambda e: sync_end_date_from_days())
        entry_month.bind('<FocusOut>', lambda e: sync_end_date_from_days())
        entry_day.bind('<FocusOut>', lambda e: sync_end_date_from_days())
        entry_hour.bind('<FocusOut>', lambda e: sync_end_date_from_days())
        entry_minute.bind('<FocusOut>', lambda e: sync_end_date_from_days())
        days_to_plot_entry.bind('<FocusOut>', lambda e: sync_end_date_from_days())
        days_to_plot_entry.bind('<Return>', lambda e: sync_end_date_from_days())  # <-- ADD HERE

        # When end date changes, update days
        end_entry_year.bind('<FocusOut>', lambda e: sync_days_from_dates())
        end_entry_month.bind('<FocusOut>', lambda e: sync_days_from_dates())
        end_entry_day.bind('<FocusOut>', lambda e: sync_days_from_dates())
        end_entry_hour.bind('<FocusOut>', lambda e: sync_days_from_dates())
        end_entry_minute.bind('<FocusOut>', lambda e: sync_days_from_dates())

        fill_now.initialized = True

def reset_all_selections():
    """Return the GUI to its STARTUP state, behind a confirm dialog.

    Date -> now; every checkbutton cleared (bodies, shells, celestial, comets,
    spacecraft); center -> Sun; scale -> Auto; plot scalars -> startup values.

    Completeness is the one real care (a partial reset that clears bodies but
    leaves shells looks clean but is wrong). It is made provably total here by:
      1. a per-object loop clearing the 182 body/spacecraft/comet vars,
      2. restoring the handful of named display/option toggles to their DECLARED
         defaults (two markers default ON -> restored to 1, not 0),
      3. a complement-set sweep that zeroes EVERY remaining module tk.IntVar.
    The sweep reaches all 113 shell/belt vars -- which have no single registry
    that cleanly covers them -- plus a few dead stragglers, and is drift-proof:
    a future checkbox family is cleared automatically. Runtime-proven safe: the
    117 swept vars all have declared default 0; the only default-1 vars (the two
    markers) are handled explicitly in step 2. Guarded against the LIVE handler
    by test_reset_completeness.py.

    Module updated: June 2026 with Anthropic's Claude Opus 4.8. Added GUI Reset
    button + handler (objects loop + named-default restore + IntVar sweep).
    """
    if not messagebox.askyesno("Reset",
                               "Clear all selections and reset to defaults?"):
        return

    # --- Family 1: object selection vars (bodies, moons, comets, spacecraft) ---
    # Suppress the per-object center-dropdown 'write' trace during the loop;
    # without this it rebuilds the OptionMenu once per object (~180 redundant
    # rebuilds, all the noisy "Dynamic centers: Sun + ['Sun']" lines). One
    # explicit rebuild runs at the end of this handler.
    global _reset_in_progress
    _reset_in_progress = True
    try:
        for obj in objects:
            obj['var'].set(0)
    finally:
        _reset_in_progress = False

    # --- Families 3 & 4: named display/option toggles -> DECLARED defaults ---
    # The two marker toggles default ON (value=1); restore to 1, not 0. (Their
    # inline "NOT showing" comments at declaration are stale -- value is 1.)
    star_background_var.set(0)
    star_names_var.set(0)
    celestial_grid_var.set(0)
    celestial_grid_labels_var.set(0)
    constellation_names_var.set(0)
    show_apsidal_markers_var.set(1)       # declared default = 1
    show_closest_approach_var.set(1)      # declared default = 1
    animate_comet_tails_var.set(0)
    animate_magnetospheres_var.set(0)
    special_fetch_var.set(0)

    # --- Family 2: shell/belt sub-toggles (113) + any other stray IntVar ---
    # Complement-set sweep: zero every module IntVar NOT handled above. This is
    # the mechanism that makes the reset provably total without hardcoding 113
    # shell names or relying on a registry that does not cover all of them.
    # add new checkbox families here: a new family that needs a NON-zero startup
    # default must be restored explicitly above, or the sweep will zero it.
    _handled_ids = {id(obj['var']) for obj in objects}
    _handled_ids.update(id(v) for v in (
        star_background_var, star_names_var, celestial_grid_var,
        celestial_grid_labels_var, constellation_names_var,
        show_apsidal_markers_var, show_closest_approach_var,
        animate_comet_tails_var, animate_magnetospheres_var, special_fetch_var,
    ))
    for _v in list(globals().values()):
        if isinstance(_v, tk.IntVar) and id(_v) not in _handled_ids:
            _v.set(0)

    # --- Family 5: scalar selector StringVars -> startup defaults ---
    scale_var.set('Auto')
    center_object_var.set('Sun')
    track_camera_var.set('None (free camera)')

    # --- Family 6: scalar entry widgets -> startup defaults (delete + insert) ---
    def _set_entry(entry, value):
        entry.delete(0, tk.END)
        entry.insert(0, value)
    # days_to_plot must be reset BEFORE fill_now() so the end date recomputes.
    _set_entry(days_to_plot_entry, '28')
    _set_entry(custom_scale_entry, '10')
    _set_entry(custom_dtick_entry, '')   # item 19.3: blank -> auto grid
    _set_entry(orbital_points_entry, '50')
    _set_entry(trajectory_points_entry, '50')
    _set_entry(satellite_days_entry, '50')
    _set_entry(satellite_points_entry, '50')
    _set_entry(num_frames_entry, '29')
    _set_entry(default_interval_entry, '1d')
    _set_entry(trajectory_interval_entry, '6h')
    _set_entry(satellite_interval_entry, '1h')

    # --- Date fields -> now (reuse the startup helper; recomputes end date) ---
    fill_now()

    # Single center-dropdown rebuild now that all objects are cleared and the
    # center is back to Sun: the dropdown lands on Sun-only, matching startup.
    # (During the objects loop above the trace was suppressed; this is the one
    # rebuild, and it also clears any previously-selected center from the menu.)
    update_center_dropdown()

def calculate_next_vernal_equinox(from_date):
    """
    Calculate the next vernal equinox (March equinox) from a given date.
    Uses a simple astronomical approximation.
    
    The vernal equinox occurs around March 19-21 each year when the Sun 
    crosses the celestial equator moving northward.
    """
    year = from_date.year
    
    # Check if we've already passed this year's vernal equinox
    # Vernal equinox is typically March 19-21
    # We'll use March 20 as an approximation
    approx_equinox = datetime(year, 3, 20, 0, 0, 0)
    
    # If the current date is after this year's approximate equinox,
    # calculate next year's equinox
    if from_date >= approx_equinox:
        year += 1
    
    # More accurate calculation using astronomical formula
    # This gives the approximate time of vernal equinox
    # Based on Jean Meeus's astronomical algorithms
    
    # For years 2000-2100, use this approximation
    if 2000 <= year <= 2100:
        # March equinox approximation for year Y
        Y = year
        # JDE = Julian Ephemeris Day of the equinox
        # Simplified formula for March equinox
        JDE0 = 2451623.80984 + 365242.37404 * (Y - 2000) / 1000.0 + \
               0.05169 * ((Y - 2000) / 1000.0) ** 2
        
        # Convert JDE to Gregorian calendar
        # This is a simplified conversion
        JD = JDE0
        
        # Convert Julian Day to datetime
        # JD 0 corresponds to January 1, 4713 BC at 12:00 GMT
        a = int(JD + 0.5)
        if a < 2299161:
            c = a + 1524
        else:
            b = int((a - 1867216.25) / 36524.25)
            c = a + b - int(b / 4) + 1525
        
        d = int((c - 122.1) / 365.25)
        e = int(365.25 * d)
        f = int((c - e) / 30.6001)
        
        day_frac = c - e - int(30.6001 * f) + (JD + 0.5 - a)
        day = int(day_frac)
        
        month = f - 1 if f < 14 else f - 13
        year_calc = d - 4716 if month > 2 else d - 4715
        
        # Calculate hour and minute from fractional day
        frac = day_frac - day
        hour = int(frac * 24)
        minute = int((frac * 24 - hour) * 60)
        
        equinox_date = datetime(year_calc, month, day, hour, minute)
    else:
        # For years outside 2000-2100, use simple approximation
        # March 20 at 00:00 UTC
        equinox_date = datetime(year, 3, 20, 0, 0, 0)
    
    return equinox_date


def fill_next_vernal_equinox():
    """Fill the date fields with the next vernal equinox from the current date."""
    try:
        current_date = get_date_from_gui()
    except:
        current_date = utc_now()
    
    next_equinox = calculate_next_vernal_equinox(current_date)
    update_date_fields(next_equinox)
    sync_end_date_from_days()

def toggle_all_shells():
    """Toggle all sun shell checkboxes based on the main shell checkbox."""
    state = sun_shells_var.get()
    sun_core_var.set(state)
    sun_radiative_var.set(state)
    sun_photosphere_var.set(state)
    sun_chromosphere_var.set(state)
    sun_corona_var.set(state)
    sun_zodiacal_dust_var.set(state)
    sun_roche_limit_var.set(state)
    sun_alfven_surface_var.set(state)    
    sun_alfven_surface_range_var.set(state)

    # Asteroid belt shells
    asteroid_belt_main_var.set(state)
    asteroid_belt_hildas_var.set(state)
    asteroid_belt_trojans_greeks_var.set(state)
    asteroid_belt_trojans_trojans_var.set(state)

    sun_termination_shock_var.set(state)
    sun_heliopause_var.set(state)


    sun_hills_cloud_torus_var.set(state) 
    sun_outer_oort_clumpy_var.set(state)           
    sun_galactic_tide_var.set(state)              
    sun_gravitational_var.set(state)

# Function to handle mission selection (no longer adjusts date)
def handle_mission_selection():
    # Function no longer adjusts the date based on mission selection
    pass

# Animation Functions

def animate_one_minute():
    # Update status before calling animate_objects
    output_label.config(text="Preparing minute-by-minute animation. Please wait...")
    root.update_idletasks()  # Force GUI to update
    animate_objects(timedelta(minutes=1), "Minute") 

def animate_one_hour():
    output_label.config(text="Preparing hour-by-hour animation. Please wait...")
    root.update_idletasks()
    animate_objects(timedelta(hours=1), "Hour") 

def animate_one_day():
    output_label.config(text="Preparing day-by-day animation. Please wait...")
    root.update_idletasks()
    animate_objects(timedelta(days=1), "Day") 

 # Add the new animate_one_week function
def animate_one_week():
    output_label.config(text="Preparing week-by-week animation. Please wait...")
    root.update_idletasks()
    animate_objects(timedelta(weeks=1), "Week")            

def animate_one_month():
    output_label.config(text="Preparing month-by-month animation. Please wait...")
    root.update_idletasks()
    animate_objects('month', "Month")

def animate_one_year():
    output_label.config(text="Preparing year-by-year animation. Please wait...")
    root.update_idletasks()
    animate_objects('year', "Year")

def animate_palomas_birthday():
    # Set Paloma's birthday in the date fields
    set_palomas_birthday()
    
    # Define Paloma's birth date
    paloma_birthday = datetime(2005, 2, 4, 1, 0, 0)  # February 4, 2005 at 01:00
    
    # Get the current date
    current_date = utc_now()
    
    # Calculate Paloma's age
    age = current_date.year - paloma_birthday.year - ((current_date.month, current_date.day) < (paloma_birthday.month, paloma_birthday.day))
    
    # Set the number of frames to Paloma's age plus one
    num_frames = age + 1
    num_frames_entry.delete(0, tk.END)  # Clear existing value
    num_frames_entry.insert(0, str(num_frames))  # Insert new value
    
    # Optionally, update the hour to 0 for consistency
    entry_hour.delete(0, tk.END)
    entry_hour.insert(0, '0')
    
    # Call the animate_objects function with 'year' step
    animate_objects('year', "Year")  

# Get the script's saved date for version control
script_saved_date = utc_now().strftime("%Y-%m-%d")

# Exception handling for Tkinter
# def report_callback_exception(self, exc, val, tb):
def report_callback_exception(self, exc_type, exc_value, exc_traceback):
    print('Exception in Tkinter callback', flush=True)
    traceback.print_exception(exc_type, exc_value, exc_traceback)

root.report_callback_exception = report_callback_exception

# Grid weights no longer needed - using PanedWindow layout

# Enhanced date frame with start date, end date, and days to plot
date_frame = tk.Frame(input_frame)
date_frame.grid(row=0, column=0, columnspan=9, padx=(0, 0), pady=2, sticky='w')

def sync_end_date_from_days():
    """Calculate end date from start date + days to plot"""
    try:
        start = get_date_from_gui()
        days = int(days_to_plot_entry.get())
        end = start + timedelta(days=days)
        
        # Check Horizons limits
        if end > HORIZONS_MAX_DATE:
            end = HORIZONS_MAX_DATE
            days = (end - start).days
            days_to_plot_entry.delete(0, tk.END)
            days_to_plot_entry.insert(0, str(days))
            horizons_warning.config(text="WARNING: End date capped at Horizons limit!", fg='red')
        else:
            horizons_warning.config(text="WARNING: JPL Horizons limits for actual position plots: Jan 1900 - Dec 2199", fg='red')
        
        # Update end date fields
        end_entry_year.delete(0, tk.END)
        end_entry_year.insert(0, end.year)
        end_entry_month.delete(0, tk.END)
        end_entry_month.insert(0, end.month)
        end_entry_day.delete(0, tk.END)
        end_entry_day.insert(0, end.day)
        end_entry_hour.delete(0, tk.END)
        end_entry_hour.insert(0, end.hour)
        end_entry_minute.delete(0, tk.END)
        end_entry_minute.insert(0, end.minute)
    except ValueError:
        pass

def sync_days_from_dates():
    """Calculate days to plot from start and end dates"""
    try:
        start = get_date_from_gui()
        end = get_end_date_from_gui()
        days = (end - start).days
        
        days_to_plot_entry.delete(0, tk.END)
        days_to_plot_entry.insert(0, str(days))
    except ValueError:
        pass

def sync_days_from_dates():
    """Calculate days to plot from start and end dates"""
    try:
        start = get_date_from_gui()
        end = get_end_date_from_gui()
        days = (end - start).days
        
        if days < 0:
            horizons_warning.config(text="WARNING: End date must be after start date!", fg='red')
            days = 0
        
        days_to_plot_entry.delete(0, tk.END)
        days_to_plot_entry.insert(0, str(days))
    except ValueError:
        pass

# ============================================================================
# COMPACT DATE ENTRY LAYOUT - ISO format style (YYYY-MM-DD HH:MM)
# ============================================================================

# START DATE ROW (Row 0)
tk.Label(date_frame, text="Start (UTC):").grid(row=0, column=0, padx=(0, 5), pady=2, sticky='e')

entry_year = tk.Entry(date_frame, width=5)
entry_year.grid(row=0, column=1, padx=(0, 0), pady=2, sticky='w')
entry_year.insert(0, today.year)

tk.Label(date_frame, text="-").grid(row=0, column=2, padx=0, pady=2)

entry_month = tk.Entry(date_frame, width=3)
entry_month.grid(row=0, column=3, padx=(0, 0), pady=2, sticky='w')
entry_month.insert(0, today.month)

tk.Label(date_frame, text="-").grid(row=0, column=4, padx=0, pady=2)

entry_day = tk.Entry(date_frame, width=3)
entry_day.grid(row=0, column=5, padx=(0, 5), pady=2, sticky='w')
entry_day.insert(0, today.day)

entry_hour = tk.Entry(date_frame, width=3)
entry_hour.grid(row=0, column=6, padx=(0, 0), pady=2, sticky='w')
entry_hour.insert(0, '0')

tk.Label(date_frame, text=":").grid(row=0, column=7, padx=0, pady=2)

entry_minute = tk.Entry(date_frame, width=3)
entry_minute.grid(row=0, column=8, padx=(0, 5), pady=2, sticky='w')
entry_minute.insert(0, '0')

now_button = tk.Button(date_frame, text="Now", command=fill_now, width=4)
now_button.grid(row=0, column=9, padx=(5, 5), pady=2, sticky='w')
CreateToolTip(now_button, "Fill the current date and time in UTC.\n"
              "In the evening in the Americas, UTC is already tomorrow's date.")

vernal_equinox_button = tk.Button(date_frame, text="Vernal Eq", command=fill_next_vernal_equinox, width=8)
vernal_equinox_button.grid(row=0, column=10, padx=(0, 0), pady=2, sticky='w')
CreateToolTip(vernal_equinox_button, "Fill the next vernal equinox (March equinox) date and time")

reset_button = tk.Button(date_frame, text="Reset", command=reset_all_selections, width=5)
reset_button.grid(row=0, column=11, padx=(5, 0), pady=2, sticky='w')
CreateToolTip(reset_button, "Clear all selections and reset the GUI to its startup state (date->now, center Sun, scale Auto)")

# END DATE ROW (Row 1)
tk.Label(date_frame, text="End (UTC):").grid(row=1, column=0, sticky='e', padx=(0, 5), pady=2)

end_entry_year = tk.Entry(date_frame, width=5)
end_entry_year.grid(row=1, column=1, padx=(0, 0), pady=2)

tk.Label(date_frame, text="-").grid(row=1, column=2, padx=0, pady=2)

end_entry_month = tk.Entry(date_frame, width=3)
end_entry_month.grid(row=1, column=3, padx=(0, 0), pady=2)

tk.Label(date_frame, text="-").grid(row=1, column=4, padx=0, pady=2)

end_entry_day = tk.Entry(date_frame, width=3)
end_entry_day.grid(row=1, column=5, padx=(0, 5), pady=2)

end_entry_hour = tk.Entry(date_frame, width=3)
end_entry_hour.grid(row=1, column=6, padx=(0, 0), pady=2)

tk.Label(date_frame, text=":").grid(row=1, column=7, padx=0, pady=2)

end_entry_minute = tk.Entry(date_frame, width=3)
end_entry_minute.grid(row=1, column=8, padx=(0, 5), pady=2)

tk.Label(date_frame, text="Days:").grid(row=1, column=9, sticky='e', padx=(5, 2), pady=2)

days_to_plot_entry = tk.Entry(date_frame, width=5)
days_to_plot_entry.grid(row=1, column=10, padx=(0, 0), pady=2, sticky='w')
days_to_plot_entry.insert(0, '28')

# Horizons limit warning (Row 2)
horizons_warning = tk.Label(date_frame, 
    text="JPL Horizons limits: Jan 1900 - Dec 2199",
    fg='red', font=("Arial", 8, "italic"))
horizons_warning.grid(row=2, column=0, columnspan=11, pady=(2, 0), sticky='w')

# Initialize the date fields with current values
fill_now()  # This will set start date to now and calculate end date

def sync_end_date_from_days():
    """Calculate end date from start date + days to plot"""
    try:
        start = get_date_from_gui()
        days = int(days_to_plot_entry.get())
        end = start + timedelta(days=days)
        
        # Check Horizons limits
        if end > HORIZONS_MAX_DATE:
            end = HORIZONS_MAX_DATE
            # Recalculate days
            days = (end - start).days
            days_to_plot_entry.delete(0, tk.END)
            days_to_plot_entry.insert(0, str(days))
            horizons_warning.config(text="WARNING: End date capped at Horizons limit!", fg='red')
        else:
            horizons_warning.config(text="WARNING: JPL Horizons limits: Jan 1900 - Dec 2199", fg='orange')
        
        # Update end date fields
        end_entry_year.delete(0, tk.END)
        end_entry_year.insert(0, end.year)
        end_entry_month.delete(0, tk.END)
        end_entry_month.insert(0, end.month)
        end_entry_day.delete(0, tk.END)
        end_entry_day.insert(0, end.day)
        end_entry_hour.delete(0, tk.END)
        end_entry_hour.insert(0, end.hour)
        end_entry_minute.delete(0, tk.END)
        end_entry_minute.insert(0, end.minute)
    except ValueError:
        pass

def sync_days_from_dates():
    """Calculate days to plot from start and end dates"""
    try:
        start = get_date_from_gui()
        end = get_end_date_from_gui()
        days = (end - start).days
        
        days_to_plot_entry.delete(0, tk.END)
        days_to_plot_entry.insert(0, str(days))
    except ValueError:
        pass

def get_end_date_from_gui():
    """Get end date from GUI fields. Defaults empty fields to avoid crash."""
    now = utc_now()
    def safe_int(val, default):
        try:
            return int(val.get()) if val.get().strip() else default
        except (ValueError, tk.TclError):
            return default
    return datetime(
        safe_int(end_entry_year,   now.year),
        safe_int(end_entry_month,  now.month),
        safe_int(end_entry_day,    now.day),
        safe_int(end_entry_hour,   0),
        safe_int(end_entry_minute, 0)
    )

# Tooltip for scrollable frame
CreateToolTip(scrollable_frame.scrollable_frame, "Use the scrollbar to see all objects. Categories include:\n" 
              "- Planets and Dwarf Planets;\n- Moons, Asteroids, and Trans-Neptunian Objects;\n- Space Missions;\n" 
              "- Comets and Interstellar Objects!\n"
              "Select a start date for plotting. The default start date is \'Now\', in UTC.")

# Define selection variables for each object
celestial_frame = tk.LabelFrame(scrollable_frame.scrollable_frame, 
                                text="Select Solar System Objects, and Solar and Planetary Structures, to Plot")
celestial_frame.pack(pady=(10, 5), fill='x')
CreateToolTip(celestial_frame, "Select celestial bodies for plotting. Selected objects will be plotted on the entered date, as well " 
              "as actual and Keplerian orbits. Selected objects will be animated only over the fetched dates, and will plot both actual and " 
              "Keplerian orbits. Bolded objects can be used as coordinate centers in JPL Horizons.")

# Build center options - only objects with numeric IDs can be Horizons centers
# Objects with center_id field can also be centers (uses numeric ID when centering)
def can_be_horizons_center(obj):
    """Check if object can be used as Horizons coordinate center."""
    obj_name = obj.get('name', 'UNKNOWN')  # ADD THIS
    
    excluded_object_types = {'hypothetical', 'exoplanet', 'exo_host_star', 'exo_binary_star', 'trajectory'}
    if obj.get('object_type') in excluded_object_types:
        return False
    
    # L-547: JPL was asked and cannot center on it; the entry says why and when.
    # A number for its own id, or a center_id, does not make it a center.
    if obj.get('center_refused'):
        return False

    # Exclude missions (spacecraft can't be Horizons centers)
    if obj.get('is_mission'):
        return False

    # Explicitly exclude binary system components (use barycenter instead)
#    excluded_names = {'Patroclus', 'Menoetius'}
    excluded_names = {}
    if obj.get('name') in excluded_names:
        print(f"[DEBUG] Excluding binary component: {obj_name}", flush=True)  # ADD THIS
        return False

    # Has explicit center_id? Can be centered
    if obj.get('center_id'):
        print(f"[DEBUG] {obj_name} can be center (has center_id)", flush=True)  # ADD THIS
        return True
    
    # Otherwise check if main ID is numeric (negative allowed for spacecraft)
    obj_id = str(obj.get('id', ''))
    id_to_check = obj_id.lstrip('-')
    result = id_to_check.isdigit()
    if result:
        print(f"[DEBUG] {obj_name} can be center (numeric ID: {obj_id})", flush=True)  # ADD THIS
    return result

# Track the order checkboxes are created (for center dropdown sorting)
checkbox_creation_order = []

    
# --- Celestial Sphere Options ---
# Star background and celestial grid checkboxes
# These are top-level options in the object selection menu
 
celestial_sphere_frame = tk.LabelFrame(celestial_frame, text="Celestial Sphere")
celestial_sphere_frame.pack(pady=(5, 5), fill='x', padx=(5, 5))
CreateToolTip(celestial_sphere_frame,
    "Add a star background and/or celestial coordinate grid behind the solar system.\n"
    "Stars are shown as uniform dots at their real sky directions.\n"
    "The grid shows the ecliptic (planet orbital plane) with zodiac labels,\n"
    "the celestial equator (tilted by Earth's axial tilt), the galactic plane\n"
    "(the disk of the Milky Way), and coordinate poles.\n\n"
    "These are cosmetic overlays -- solar system objects are unchanged.")
 
star_bg_checkbutton = tk.Checkbutton(celestial_sphere_frame,
    text="Star Background", variable=star_background_var)
star_bg_checkbutton.pack(anchor='w')
CreateToolTip(star_bg_checkbutton,
    "Show ~288 stars brighter than magnitude 3.5 as uniform dots\n"
    "on a sphere scaled to the current axis range.\n"
    "Stars are at their real RA/Dec sky positions (ecliptic frame).\n"
    "Also marks Sagittarius A* (Sgr A*), the black hole at the\n"
    "center of our galaxy.")
 
# Star names sub-checkbox (indented, only meaningful when stars are on)
star_names_checkbutton = tk.Checkbutton(celestial_sphere_frame,
    text="  Star Names", variable=star_names_var)
star_names_checkbutton.pack(anchor='w', padx=(20, 0))
CreateToolTip(star_names_checkbutton,
    "Show star designations (e.g. '* alf Ori') on hover.\n"
    "Requires Star Background to be enabled.")

# Constellation names sub-checkbox (indented)
constellation_names_checkbutton = tk.Checkbutton(celestial_sphere_frame,
    text="  Constellation Names", variable=constellation_names_var)
constellation_names_checkbutton.pack(anchor='w', padx=(20, 0))
CreateToolTip(constellation_names_checkbutton,
    "Show IAU constellation names as persistent labels at\n"
    "brightness-weighted centroids of each constellation.\n"
    "Names shown for all constellations with at least one\n"
    "star brighter than magnitude 3.5.\n"
    "Requires Star Background to be enabled.")


celestial_grid_checkbutton = tk.Checkbutton(celestial_sphere_frame,
    text="Celestial Grid", variable=celestial_grid_var)
celestial_grid_checkbutton.pack(anchor='w')
CreateToolTip(celestial_grid_checkbutton,
    "Show celestial coordinate grid:\n"
    "- Ecliptic plane (amber) with tick marks every 30 deg\n"
    "- Celestial equator (teal) with RA tick marks every 2h\n"
    "- Prime meridian (gray) with Dec tick marks every 30 deg\n"
    "- Galactic plane (violet), the disk of the Milky Way\n"
    "- Celestial, ecliptic and galactic poles, vernal equinox marker\n\n"
    "The ecliptic is the XY plane in the orrery's coordinate system --\n"
    "the plane in which the planets orbit.")

# Labels sub-checkbox (indented, only meaningful when grid is on)
celestial_grid_labels_checkbutton = tk.Checkbutton(celestial_sphere_frame,
    text="  Labels", variable=celestial_grid_labels_var)
celestial_grid_labels_checkbutton.pack(anchor='w', padx=(20, 0))
CreateToolTip(celestial_grid_labels_checkbutton,
    "Show dense coordinate labels on hover:\n"
    "- 12 zodiac constellation names along the ecliptic\n"
    "- Right ascension labels (0h-22h) on the celestial equator\n"
    "- Declination labels (0 deg to +/-90 deg) on the prime meridian\n"
    "- Full pole names (North/South Celestial/Ecliptic/Galactic Pole)\n\n"
    "Requires Celestial Grid to be enabled.")


def create_celestial_checkbutton(name, variable):
    # Bold objects that can be used as centers (determined dynamically)
    # Strip leading hyphens/spaces used for visual hierarchy (e.g., "- Orcus" -> "Orcus")
    lookup_name = name.lstrip('- ')
    obj_def = next((obj for obj in objects if obj.get('name') == lookup_name), None)
    is_centerable = obj_def and can_be_horizons_center(obj_def)

    # Also bold exoplanet host stars/barycenters
    if obj_def and obj_def.get('object_type') in ['exo_host_star', 'exo_barycenter']:
        is_centerable = True
        
    if is_centerable:

        # Create frame to hold checkbox and label
        frame = tk.Frame(celestial_frame)
        frame.pack(anchor='w')
        
        # Create checkbox without text
        checkbutton = tk.Checkbutton(frame, text='', variable=variable)
        checkbutton.pack(side='left')
        
        # Create bold label
        label = tk.Label(frame, text=name, font=("Arial", 10, "bold"))
        label.pack(side='left')
        
        # Add tooltip to the frame
        info_text = INFO.get(name.strip('- '), "No information available")
        CreateToolTip(frame, info_text)

        # Track creation order for center dropdown
        checkbox_creation_order.append(name)

    else:
        # Regular checkbutton for other objects
        checkbutton = tk.Checkbutton(celestial_frame, text=name, variable=variable)
        checkbutton.pack(anchor='w')
        info_text = INFO.get(name.strip('- '), "No information available")
        CreateToolTip(checkbutton, info_text)

        # Track creation order for center dropdown
        checkbox_creation_order.append(name)

    # Target-side encounter Go buttons: if any spacecraft encountered this body,
    # show "Go: {Spacecraft} {Type}" buttons under the checkbox (cross-reference).
    # Mirrors the spacecraft-side buttons in create_mission_checkbutton().
    try:
        from spacecraft_encounters import get_encounters_for_target, _calculate_encounter_resolution
        target_encounters = get_encounters_for_target(lookup_name)
        if target_encounters:
            tgt_enc_frame = tk.Frame(celestial_frame)
            tgt_enc_frame.pack(anchor='w', padx=(25, 0))
            btn_col = 0
            btn_row = 0
            for sc_name, enc_idx, enc in target_encounters:
                # Label from target perspective: "Go: New Horizons Gravity Assist"
                enc_type = enc.get('label', 'Encounter')
                # Replace target name with spacecraft name in the label
                # e.g., "Jupiter Gravity Assist" -> "New Horizons Gravity Assist"
                target = enc.get('target', '')
                if enc_type.startswith(target):
                    btn_label = sc_name + enc_type[len(target):]
                else:
                    btn_label = f"{sc_name} {enc_type}"
                def make_tgt_cmd(sc=sc_name, ei=enc_idx):
                    return lambda: _apply_mission_preset(sc, 'encounter', ei)
                tb = tk.Button(tgt_enc_frame, text=f"Go: {btn_label}",
                               command=make_tgt_cmd(), font=('TkDefaultFont', 8))
                tb.grid(row=btn_row, column=btn_col, padx=(0, 4), pady=1, sticky='w')
                # Tooltip with encounter details
                dist_au = enc.get('dist_au', 0)
                dist_km = enc.get('dist_km', 0)
                center_tip = enc.get('center_closeup') or enc.get('center', 'Sun')
                tip = (f"{sc_name} {enc_type}: {enc.get('date','')}\n"
                       f"Distance: {dist_au:.7f} AU ({dist_km:,.0f} km)\n"
                       f"Center: {center_tip}, Type: {enc.get('type','')}")
                try:
                    res = _calculate_encounter_resolution(enc)
                    if res:
                        w_sec = (res['end_dt'] - res['start_dt']).total_seconds()
                        if w_sec > 86400:
                            w_str = f"{w_sec/86400:.1f} days"
                        elif w_sec > 3600:
                            w_str = f"{w_sec/3600:.1f} hrs"
                        else:
                            w_str = f"{w_sec/60:.0f} min"
                        tip += f"\nResolution: {res['fetch_step']} step, {w_str} window"
                except Exception:
                    pass
                CreateToolTip(tb, tip)
                btn_col += 1
                if btn_col >= 3:
                    btn_col = 0
                    btn_row += 1
    except ImportError:
        pass


# Existing celestial checkbuttons
create_celestial_checkbutton("Sun", sun_var)

# After the "- Solar Shells" checkbutton
# First, modify the existing Solar Shells checkbutton to call toggle_all_shells
sun_shells_checkbutton = tk.Checkbutton(celestial_frame, text="- Solar System Structures:", variable=sun_shells_var, command=toggle_all_shells)
sun_shells_checkbutton.pack(anchor='w')
# CreateToolTip(sun_shells_checkbutton, hover_text_sun_and_corona)
CreateToolTip(sun_shells_checkbutton, hover_text_sun_and_corona_tooltip)

# Create a Frame specifically for the shell options (indented)
shell_options_frame = tk.Frame(celestial_frame)
shell_options_frame.pack(padx=(20, 0), anchor='w')  # Indent by 20 pixels

# Add a separator or heading for asteroid belts (optional but recommended)
sun_structure_label = tk.Label(shell_options_frame, text="-- Sun Structures:", font=("Arial", 9, "bold"))
sun_structure_label.pack(anchor='w', pady=(5, 0))

# Add individual shell checkbuttons in the indented frame
sun_core_checkbutton = tk.Checkbutton(shell_options_frame, text="-- Core", variable=sun_core_var)
sun_core_checkbutton.pack(anchor='w')
CreateToolTip(sun_core_checkbutton, core_info)

sun_radiative_checkbutton = tk.Checkbutton(shell_options_frame, text="-- Radiative Zone", variable=sun_radiative_var)
sun_radiative_checkbutton.pack(anchor='w')
CreateToolTip(sun_radiative_checkbutton, radiative_zone_info)

sun_photosphere_checkbutton = tk.Checkbutton(shell_options_frame, text="-- Photosphere", variable=sun_photosphere_var)
sun_photosphere_checkbutton.pack(anchor='w')
CreateToolTip(sun_photosphere_checkbutton, photosphere_info)


# Add a separator or heading for asteroid belts (optional but recommended)
solar_atmosphere_label = tk.Label(shell_options_frame, text="-- Solar Atmosphere Structures:", font=("Arial", 9, "bold"))
solar_atmosphere_label.pack(anchor='w', pady=(5, 0))

sun_chromosphere_checkbutton = tk.Checkbutton(shell_options_frame, text="-- Chromosphere", variable=sun_chromosphere_var)
sun_chromosphere_checkbutton.pack(anchor='w')
CreateToolTip(sun_chromosphere_checkbutton, chromosphere_info)

sun_corona_checkbutton = tk.Checkbutton(shell_options_frame, text="-- Corona", variable=sun_corona_var)
sun_corona_checkbutton.pack(anchor='w')
CreateToolTip(sun_corona_checkbutton, corona_info)

sun_roche_limit_checkbutton = tk.Checkbutton(shell_options_frame,
    text="-- Roche Limit (Comets)", variable=sun_roche_limit_var)
sun_roche_limit_checkbutton.pack(anchor='w')
CreateToolTip(sun_roche_limit_checkbutton, roche_limit_info)

sun_alfven_surface_checkbutton = tk.Checkbutton(shell_options_frame,
    text="-- Alfven Surface", variable=sun_alfven_surface_var)
sun_alfven_surface_checkbutton.pack(anchor='w')
CreateToolTip(sun_alfven_surface_checkbutton, alfven_surface_info)

# L-454 (2026-10-22): two dashed circles at the ends of the Alfven surface's
# usual range, on their own checkbox (Tony's ruling of 2026-10-21).
sun_alfven_surface_range_checkbutton = tk.Checkbutton(shell_options_frame,
    text="-- Alfven Surface, usual range", variable=sun_alfven_surface_range_var)
sun_alfven_surface_range_checkbutton.pack(anchor='w')
CreateToolTip(sun_alfven_surface_range_checkbutton, alfven_surface_range_info)

sun_zodiacal_dust_checkbutton = tk.Checkbutton(shell_options_frame, text="-- Zodiacal Dust Cloud (F-corona)", variable=sun_zodiacal_dust_var)
sun_zodiacal_dust_checkbutton.pack(anchor='w')
CreateToolTip(sun_zodiacal_dust_checkbutton, zodiacal_dust_info)

asteroid_belt_label = tk.Label(shell_options_frame, text="-- Asteroid Belt Structure:", font=("Arial", 9, "bold"))
asteroid_belt_label.pack(anchor='w', pady=(5, 0))

# Main Asteroid Belt
asteroid_belt_main_checkbutton = tk.Checkbutton(shell_options_frame, text="---- Main Asteroid Belt", variable=asteroid_belt_main_var)
asteroid_belt_main_checkbutton.pack(anchor='w')
CreateToolTip(asteroid_belt_main_checkbutton, main_belt_info)

jupiter_trojans_label = tk.Label(shell_options_frame, text="-- Jupiter Trojans Structures:", font=("Arial", 9, "bold"))
jupiter_trojans_label.pack(anchor='w', pady=(5, 0))

# Hilda Family
asteroid_belt_hildas_checkbutton = tk.Checkbutton(shell_options_frame, text="---- Hilda Family", variable=asteroid_belt_hildas_var)
asteroid_belt_hildas_checkbutton.pack(anchor='w')
CreateToolTip(asteroid_belt_hildas_checkbutton, hilda_group_info)

# Jupiter Trojans (Greeks - L4)
asteroid_belt_trojans_greeks_checkbutton = tk.Checkbutton(shell_options_frame, text="---- Jupiter Trojans (Greeks - L4)", variable=asteroid_belt_trojans_greeks_var)
asteroid_belt_trojans_greeks_checkbutton.pack(anchor='w')
CreateToolTip(asteroid_belt_trojans_greeks_checkbutton, jupiter_trojans_greeks_info)

# Jupiter Trojans (Trojans - L5)
asteroid_belt_trojans_trojans_checkbutton = tk.Checkbutton(shell_options_frame, text="---- Jupiter Trojans (Trojans - L5)", variable=asteroid_belt_trojans_trojans_var)
asteroid_belt_trojans_trojans_checkbutton.pack(anchor='w')
CreateToolTip(asteroid_belt_trojans_trojans_checkbutton, jupiter_trojans_trojans_info)


solar_wind_label = tk.Label(shell_options_frame, text="-- Solar Wind Structures:", font=("Arial", 9, "bold"))
solar_wind_label.pack(anchor='w', pady=(5, 0))

sun_termination_shock_checkbutton = tk.Checkbutton(shell_options_frame, text="-- Termination Shock", variable=sun_termination_shock_var)
sun_termination_shock_checkbutton.pack(anchor='w')
CreateToolTip(sun_termination_shock_checkbutton, termination_shock_info)

sun_heliopause_checkbutton = tk.Checkbutton(shell_options_frame, text="-- Heliopause", variable=sun_heliopause_var)
sun_heliopause_checkbutton.pack(anchor='w')
CreateToolTip(sun_heliopause_checkbutton, solar_wind_info)


oort_cloud_label = tk.Label(shell_options_frame, text="-- Oort Cloud Structures:", font=("Arial", 9, "bold"))
oort_cloud_label.pack(anchor='w', pady=(5, 0))

sun_hills_cloud_torus_checkbutton = tk.Checkbutton(shell_options_frame, text="-- Hills Cloud (tilted disk)", variable=sun_hills_cloud_torus_var)  # L-421: no longer drawn as a torus
sun_hills_cloud_torus_checkbutton.pack(anchor='w')
CreateToolTip(sun_hills_cloud_torus_checkbutton, hills_cloud_torus_info)

sun_outer_oort_clumpy_checkbutton = tk.Checkbutton(shell_options_frame, text="-- Clumpy Oort Cloud", variable=sun_outer_oort_clumpy_var)
sun_outer_oort_clumpy_checkbutton.pack(anchor='w')
CreateToolTip(sun_outer_oort_clumpy_checkbutton, outer_oort_clumpy_info)

sun_galactic_tide_checkbutton = tk.Checkbutton(shell_options_frame, text="-- Galactic Tide Influence Oort", variable=sun_galactic_tide_var)
sun_galactic_tide_checkbutton.pack(anchor='w')
CreateToolTip(sun_galactic_tide_checkbutton, galactic_tide_info)



hill_sphere_label = tk.Label(shell_options_frame, text="-- Hill Sphere Structure:", font=("Arial", 9, "bold"))
hill_sphere_label.pack(anchor='w', pady=(5, 0))

sun_gravitational_checkbutton = tk.Checkbutton(shell_options_frame, text="-- Gravitational Influence", variable=sun_gravitational_var)
sun_gravitational_checkbutton.pack(anchor='w')
CreateToolTip(sun_gravitational_checkbutton, gravitational_influence_info)


# inner planets
create_celestial_checkbutton("Mercury", mercury_var)    # params
build_shell_checkboxes('Mercury', celestial_frame, globals(), globals(), tk, CreateToolTip)

create_celestial_checkbutton("Venus", venus_var)    # params
build_shell_checkboxes('Venus', celestial_frame, globals(), globals(), tk, CreateToolTip)

# Aten-type Near-Earth Asteroids (orbit inside Earth)
aten_nea_label = tk.Label(celestial_frame, text="Near-Earth Asteroids (Aten-type, a < 1.0 AU AND Q > 0.983 AU):", font=("Arial", 9, "bold"))
aten_nea_label.pack(anchor='w', pady=(5, 0))
create_celestial_checkbutton("Apophis", apophis_var)    # params

create_celestial_checkbutton("Earth", earth_var)    # params
# Create a Frame specifically for the Earth shell options (indented)
earth_shell_options_frame = tk.Frame(celestial_frame)
earth_shell_options_frame.pack(padx=(20, 0), anchor='w')  # Indent by 20 pixels
# Earth inner core shell
earth_inner_core_checkbutton = tk.Checkbutton(earth_shell_options_frame, text="-- Inner Core", variable=earth_inner_core_var)
earth_inner_core_checkbutton.pack(anchor='w')
CreateToolTip(earth_inner_core_checkbutton, earth_inner_core_info)
# Earth outer core shell
earth_outer_core_checkbutton = tk.Checkbutton(earth_shell_options_frame, text="-- Outer Core", variable=earth_outer_core_var)
earth_outer_core_checkbutton.pack(anchor='w')
CreateToolTip(earth_outer_core_checkbutton, earth_outer_core_info)
# Earth lower mantle shell
earth_lower_mantle_checkbutton = tk.Checkbutton(earth_shell_options_frame, text="-- Lower Mantle", variable=earth_lower_mantle_var)
earth_lower_mantle_checkbutton.pack(anchor='w')
CreateToolTip(earth_lower_mantle_checkbutton, earth_lower_mantle_info)
# Earth upper mantle shell
earth_upper_mantle_checkbutton = tk.Checkbutton(earth_shell_options_frame, text="-- Upper Mantle", variable=earth_upper_mantle_var)
earth_upper_mantle_checkbutton.pack(anchor='w')
CreateToolTip(earth_upper_mantle_checkbutton, earth_upper_mantle_info)
# Earth crust shell
earth_crust_checkbutton = tk.Checkbutton(earth_shell_options_frame, text="-- Crust", variable=earth_crust_var)
earth_crust_checkbutton.pack(anchor='w')
CreateToolTip(earth_crust_checkbutton, earth_crust_info)

# NEW - Earth System Visualization
earth_system_viz_checkbutton = tk.Checkbutton(
    earth_shell_options_frame, 
#    text="-- Earth System Visualization", 
    text="-- Earth System Visualization",  # Earth emoji
    variable=earth_system_viz_var,
    font=('Arial', 9, 
    #      'bold'
          ),  # Make it bold
#    fg='#2E86AB',   # Ocean blue color
    fg='#198649',   # Behr's CHLOROPHYLL 460B-6:
    command=lambda: earth_system_visualization_gui.open_earth_system_gui() 
#    command=lambda: earth_system_visualization_gui.create_earth_system_hub()
                   if earth_system_viz_var.get() == 1 and EARTH_VIZ_AVAILABLE
                   else None
)
earth_system_viz_checkbutton.pack(anchor='w')
CreateToolTip(
    earth_system_viz_checkbutton,
    "***CLICK ONCE -- NO NEED TO PLOT***\n\n" 
    "Open Earth System Visualization hub showing climate data visualizations.\n"
    "Currently includes the Keeling Curve (Mauna Loa CO2 1958-2025).\n"
    "\"Data preservation is climate action.\""
)

# Earth atmosphere shell
earth_atmosphere_checkbutton = tk.Checkbutton(earth_shell_options_frame, text="-- Atmosphere", variable=earth_atmosphere_var)
earth_atmosphere_checkbutton.pack(anchor='w')
CreateToolTip(earth_atmosphere_checkbutton, earth_atmosphere_info)

# Earth upper atmosphere shell
earth_upper_atmosphere_checkbutton = tk.Checkbutton(earth_shell_options_frame, text="-- Upper Atmosphere", variable=earth_upper_atmosphere_var)
earth_upper_atmosphere_checkbutton.pack(anchor='w')
CreateToolTip(earth_upper_atmosphere_checkbutton, earth_upper_atmosphere_info)

# Earth exosphere / geocorona shell (L-292, 2026-10-05)
earth_geocorona_checkbutton = tk.Checkbutton(earth_shell_options_frame, text="-- Exosphere (Geocorona)", variable=earth_geocorona_var)
earth_geocorona_checkbutton.pack(anchor='w')
CreateToolTip(earth_geocorona_checkbutton, earth_geocorona_info)

# Earth LEO shell
earth_leo_checkbutton = tk.Checkbutton(earth_shell_options_frame, text="-- Low Earth Orbit (LEO)", variable=earth_leo_var)
earth_leo_checkbutton.pack(anchor='w')
CreateToolTip(earth_leo_checkbutton, earth_leo_shell_info)

# Earth magnetosphere shell
earth_magnetosphere_checkbutton = tk.Checkbutton(earth_shell_options_frame, text="-- Magnetosphere", variable=earth_magnetosphere_var)
earth_magnetosphere_checkbutton.pack(anchor='w')
CreateToolTip(earth_magnetosphere_checkbutton, earth_magnetosphere_info)

# Earth geostationary belt shell
earth_geostationary_belt_checkbutton = tk.Checkbutton(earth_shell_options_frame, text="-- Geostationary Belt (GEO)", variable=earth_geostationary_belt_var)
earth_geostationary_belt_checkbutton.pack(anchor='w')
CreateToolTip(earth_geostationary_belt_checkbutton, earth_geostationary_belt_info)

# Earth hill sphere shell
earth_hill_sphere_checkbutton = tk.Checkbutton(earth_shell_options_frame, text="-- Hill Sphere", variable=earth_hill_sphere_var)
earth_hill_sphere_checkbutton.pack(anchor='w')
CreateToolTip(earth_hill_sphere_checkbutton, earth_hill_sphere_info)

create_celestial_checkbutton("Moon", moon_var)  # params
build_shell_checkboxes('Moon', celestial_frame, globals(), globals(), tk, CreateToolTip)

# Earth-Moon Barycenter - binary system mode
create_celestial_checkbutton("Earth-Moon Barycenter", earth_moon_barycenter_var)

# Apollo/Amor-type Near-Earth Asteroids (orbit crosses or outside Earth)
earth_moon_lagrange_label = tk.Label(celestial_frame, text="Earth-Moon Lagrange Points:", font=("Arial", 9, "bold"))
earth_moon_lagrange_label.pack(anchor='w', pady=(5, 0))

# Earth-Moon Lagrange points, by the names visitors see (L-297)
create_celestial_checkbutton("Earth-Moon L1", eml1_var)
create_celestial_checkbutton("Earth-Moon L2", eml2_var)
create_celestial_checkbutton("Earth-Moon L4", eml4_var)
create_celestial_checkbutton("Earth-Moon L5", eml5_var)

sun_earth_moon_lagrange_label = tk.Label(celestial_frame, text="Earth-Sun Lagrange Points:", font=("Arial", 9, "bold"))
sun_earth_moon_lagrange_label.pack(anchor='w', pady=(5, 0))

# Earth-Sun Lagrange points, by the names visitors see (L-297)
create_celestial_checkbutton("Earth-Sun L1", l1_var)
create_celestial_checkbutton("Earth-Sun L2", l2_var)
create_celestial_checkbutton("Earth-Sun L4", l4_var)
create_celestial_checkbutton("Earth-Sun L5", l5_var)

# Near Earth asteroids
apollo_nea_label = tk.Label(celestial_frame, text="Near-Earth Asteroids (Apollo-type, a > 1.0 AU AND q < 1.017 AU):", font=("Arial", 9, "bold"))
apollo_nea_label.pack(anchor='w', pady=(5, 0))

# The Apollo group runs by perihelion, nearest the Sun first. The three from
# L-603 (2027-01-01) have no typed elements; JPL's perihelia that day were
# Torifune 0.806, 1998 KY26 0.983 and Didymos 1.013 AU.
create_celestial_checkbutton("2024 DW", asteroid_dw_var)  # params
create_celestial_checkbutton("Torifune", torifune_var)    # L-603
create_celestial_checkbutton("2025 PY1", py1_var) # params
create_celestial_checkbutton("2024 YR4", yr4_var) # params
create_celestial_checkbutton("2025 PN7", pn7_var) # params
create_celestial_checkbutton("Bennu", bennu_var)    # params
create_celestial_checkbutton("Kamo oalewa", kamooalewa_var)   # params
create_celestial_checkbutton("Itokawa", itokawa_var)    # params
create_celestial_checkbutton("Ryugu", ryugu_var)    # params
create_celestial_checkbutton("1998 KY26", ky26_var)    # L-603
create_celestial_checkbutton("2024 PT5", pt5_var) # params
create_celestial_checkbutton("2023 JF", asteroid2023jf_var)   # params
create_celestial_checkbutton("Didymos", didymos_var)    # L-603

apollo_nea_label = tk.Label(celestial_frame, text="Near-Earth Asteroids (Amor-type, a > 1.0 AU AND 1.017 AU < q < 1.3 AU):", font=("Arial", 9, "bold"))
apollo_nea_label.pack(anchor='w', pady=(5, 0))

create_celestial_checkbutton("Eros", eros_var)  # params

create_celestial_checkbutton("Mars", mars_var)  # params
build_shell_checkboxes('Mars', celestial_frame, globals(), globals(), tk, CreateToolTip)
create_celestial_checkbutton("- Phobos", phobos_var)    # params
create_celestial_checkbutton("- Deimos", deimos_var)    # params

asteroids_label = tk.Label(celestial_frame, text="Main Belt Asteroids, q > 1.3 AU for the inner edge:", font=("Arial", 9, "bold"))
asteroids_label.pack(anchor='w', pady=(5, 0))

# asteroids
# The main belt runs by semi-major axis. L-603's two (JPL, 2027-01-01):
# Gaspra 2.209 and Ida 2.861 AU.
create_celestial_checkbutton("Dinkinesh", dinkinesh_var)    # params
create_celestial_checkbutton("Gaspra", gaspra_var)    # L-603
create_celestial_checkbutton("Vesta", vesta_var)    # params
create_celestial_checkbutton("Steins", steins_var)  # params
create_celestial_checkbutton("Donaldjohanson", donaldjohanson_var)  # params
create_celestial_checkbutton("Lutetia", lutetia_var)    # params
create_celestial_checkbutton("Ceres", ceres_var)    # params
create_celestial_checkbutton("Ida", ida_var)    # L-603
create_celestial_checkbutton("16 Psyche", psyche16_var)    # params

trojans_label = tk.Label(celestial_frame, text="Trojan Asteroids -- following Jupiter", font=("Arial", 9, "bold"))
trojans_label.pack(anchor='w', pady=(5, 0))

create_celestial_checkbutton("Orus", orus_var)  # params
create_celestial_checkbutton("Polymele", polymele_var)  # params
create_celestial_checkbutton("Eurybates", eurybates_var)    # params

create_celestial_checkbutton("Patroclus-Menoetius Barycenter", patroclus_barycenter_var)
create_celestial_checkbutton("- Patroclus", patroclus_var)    # params
create_celestial_checkbutton("- Menoetius", menoetius_var)    # params

create_celestial_checkbutton("Leucus", leucus_var)  # params

# outer planets
create_celestial_checkbutton("Jupiter", jupiter_var)    # params
build_shell_checkboxes('Jupiter', celestial_frame, globals(), globals(), tk, CreateToolTip)

create_celestial_checkbutton("- Metis", metis_var)      # params; 1.79 Jupiter radii, 128,000 km
create_celestial_checkbutton("- Adrastea", adrastea_var)  # params; 1.81 Jupiter radii, 129,000 km
create_celestial_checkbutton("- Amalthea", amalthea_var)  # params; 2.54 Jupiter radii, 182,000 km
create_celestial_checkbutton("- Thebe", thebe_var)        # params; 3.11 Jupiter radii, 226,000 km
create_celestial_checkbutton("- Io", io_var)              # params; 5.90 Jupiter radii, 422,000 km
create_celestial_checkbutton("- Europa", europa_var)      # params; 9.40 Jupiter radii, 671,000 km
create_celestial_checkbutton("- Ganymede", ganymede_var)  # params; 14.99 Jupiter radii, 1,070,000 km
create_celestial_checkbutton("- Callisto", callisto_var)  # params; 26.37 Jupiter radii, 1,883,000 km

create_celestial_checkbutton("Saturn", saturn_var)  # params
build_shell_checkboxes('Saturn', celestial_frame, globals(), globals(), tk, CreateToolTip)

create_celestial_checkbutton("- Pan", pan_var)  # params
create_celestial_checkbutton("- Daphnis", daphnis_var)  # params
create_celestial_checkbutton("- Prometheus", prometheus_var)    # params
create_celestial_checkbutton("- Pandora", pandora_var)  # params
create_celestial_checkbutton("- Mimas", mimas_var)  # params
create_celestial_checkbutton("- Enceladus", enceladus_var)  # params
create_celestial_checkbutton("- Tethys", tethys_var)    # params
create_celestial_checkbutton("- Dione", dione_var)  # params
create_celestial_checkbutton("- Rhea", rhea_var)    # params
create_celestial_checkbutton("- Titan", titan_var)  # params
create_celestial_checkbutton("- Hyperion", hyperion_var)    # params
create_celestial_checkbutton("- Iapetus", iapetus_var)  # params
create_celestial_checkbutton("- Phoebe", phoebe_var)    # params

centaurs_label = tk.Label(celestial_frame, text="Centaurs:", font=("Arial", 9, "bold"))
centaurs_label.pack(anchor='w', pady=(5, 0))

create_celestial_checkbutton("Chariklo", chariklo_var) # params

create_celestial_checkbutton("Uranus", uranus_var)  # params
build_shell_checkboxes('Uranus', celestial_frame, globals(), globals(), tk, CreateToolTip)

# Uranus moons
create_celestial_checkbutton("- Ariel", ariel_var)  # params
create_celestial_checkbutton("- Umbriel", umbriel_var)  # params
create_celestial_checkbutton("- Titania", titania_var)  # params
create_celestial_checkbutton("- Oberon", oberon_var)    # params
create_celestial_checkbutton("- Miranda", miranda_var)  # params
create_celestial_checkbutton("- Portia", portia_var)    # params
create_celestial_checkbutton("- Mab", mab_var)  # params

create_celestial_checkbutton("Neptune", neptune_var)    # params
build_shell_checkboxes('Neptune', celestial_frame, globals(), globals(), tk, CreateToolTip)
# L-558, Neptune's fold (Dec 6 2026): nearest Neptune first; Larissa,
# Proteus and Nereid new.
create_celestial_checkbutton("- Despina", despina_var)  # params
create_celestial_checkbutton("- Galatea", galatea_var)  # params
create_celestial_checkbutton("- Larissa", larissa_var)  # params
create_celestial_checkbutton("- Proteus", proteus_var)  # params
create_celestial_checkbutton("- Triton", triton_var)    # params
create_celestial_checkbutton("- Nereid", nereid_var)    # params

create_celestial_checkbutton("Pluto-Charon Barycenter", pluto_barycenter_var)
create_celestial_checkbutton("- Pluto", pluto_var)    # params
build_shell_checkboxes('Pluto', celestial_frame, globals(), globals(), tk, CreateToolTip)
create_celestial_checkbutton("- Charon", charon_var)    # params
create_celestial_checkbutton("-- Styx", styx_var)    # params
create_celestial_checkbutton("-- Nix", nix_var)  # params
create_celestial_checkbutton("-- Kerberos", kerberos_var)    # params
create_celestial_checkbutton("-- Hydra", hydra_var)  # params

kuiper_belt_label = tk.Label(celestial_frame, text="Trans-Neptunian Objects (TNOs):", font=("Arial", 9, "bold"))
kuiper_belt_label.pack(anchor='w', pady=(5, 0))

# Kuiper Belt Objects
create_celestial_checkbutton("Orcus-Vanth Barycenter", orcus_barycenter_var)
create_celestial_checkbutton("- Orcus", orcus_var)            # params
create_celestial_checkbutton("- Vanth", vanth_var)           

create_celestial_checkbutton("Ixion", ixion_var)            # params
create_celestial_checkbutton("Mani", ms4_var)               # params
create_celestial_checkbutton("GV9", gv9_var)                # params
create_celestial_checkbutton("Varuna", varuna_var)          # params

# L-501, slot set 2026-10-28 (L-443): the KBOs run by semi-major axis,
# Planet 9 last. 2026 ED138 has no typed a; its fetched a, 42.97 AU around
# the Sun and 43.09 AU around the solar system's barycentre (JPL,
# 2026-10-28), both fall between Varuna's 42.947 and Haumea's 43.13.
create_celestial_checkbutton("2026 ED138", ed138_var)       # L-501: elements fetched from JPL, none typed

# create_celestial_checkbutton("Haumea System Barycenter", haumea_barycenter_var)
create_celestial_checkbutton("Haumea", haumea_var)          # params
create_celestial_checkbutton("- Hi'iaka", hiiaka_var)       # Haumea moon
create_celestial_checkbutton("- Namaka", namaka_var)        # Haumea moon

# create_celestial_checkbutton("Quaoar-Weywot Barycenter", quaoar_barycenter_var)
# Quaoar-Weywot Barycenter checkbox removed - barycenter offset ~7 km inside 1090 km body
create_celestial_checkbutton("Quaoar", quaoar_var)          # params
create_celestial_checkbutton("- Weywot", weywot_var)           

create_celestial_checkbutton("Arrokoth", arrokoth_var)      # params

create_celestial_checkbutton("Makemake", makemake_var)      # params
create_celestial_checkbutton("- MK2", mk2_var)              # Makemake moon

# create_celestial_checkbutton("Gonggong-Xiangliu Barycenter", gonggong_barycenter_var)  # Removed: barycenter inside body
create_celestial_checkbutton("Gonggong", gonggong_var)      # params
create_celestial_checkbutton("- Xiangliu", xiangliu_var)    # Gonggong moon

# create_celestial_checkbutton("Eris-Dysnomia Barycenter", eris_barycenter_var)
create_celestial_checkbutton("Eris", eris_var)  # params
build_shell_checkboxes('Eris', celestial_frame, globals(), globals(), tk, CreateToolTip)
create_celestial_checkbutton("- Dysnomia", dysnomia_var)    # params

create_celestial_checkbutton("Ammonite", ammonite_var)  # params

create_celestial_checkbutton("Sedna", sedna_var)    # params

create_celestial_checkbutton("2017 OF201", of201_var)   # params

create_celestial_checkbutton("Leleakuhonua", leleakuhonua_var)  # params

create_celestial_checkbutton("Planet 9", planet9_var)   # params
build_shell_checkboxes('Planet 9', celestial_frame, globals(), globals(), tk, CreateToolTip)

# Checkbuttons for missions
mission_frame = tk.LabelFrame(scrollable_frame.scrollable_frame, text="Select Space Missions")
mission_frame.pack(pady=(10, 5), fill='x')
CreateToolTip(mission_frame, "Select space missions for plotting. Selected objects will be plotted on the entered date, as well as Keplerian " 
              "orbits. Selected objects will be animated only over the fetched dates and only if within their defined date ranges, and will " 
              "plot both actual and Keplerian orbits.")

def create_mission_checkbutton(name, variable, dates):
    checkbutton = tk.Checkbutton(mission_frame, text=f"{name} {dates}", variable=variable, command=handle_mission_selection)
    checkbutton.pack(anchor='w')

    info_text = INFO.get(name, "No information available")
    tooltip_text = f"{info_text}\nMission duration: {dates}"
    if 'mission_url' in INFO:
        tooltip_text += f"\nMore Info: {INFO['mission_url']}"

    CreateToolTip(checkbutton, tooltip_text)

    # Stage B: Encounter preset "Go" buttons (always visible, educational)
    try:
        from spacecraft_encounters import (get_encounters_for_spacecraft,
                                           get_full_mission_preset,
                                           get_encounter_preset)
        
        encounters = get_encounters_for_spacecraft(name)
        full_preset = get_full_mission_preset(name)
        if encounters or full_preset:
            enc_frame = tk.Frame(mission_frame)
            enc_frame.pack(anchor='w', padx=(25, 0))
            btn_col = 0
            btn_row = 0
            if full_preset:
                def make_full_cmd(sc=name):
                    return lambda: _apply_mission_preset(sc, 'full_mission')
                fb = tk.Button(enc_frame, text="Go: Full Mission",
                               command=make_full_cmd(), font=('TkDefaultFont', 8))
                fb.grid(row=btn_row, column=btn_col, padx=(0, 4), pady=1, sticky='w')
                also_names = ', '.join(full_preset.get('select_also', []))
                CreateToolTip(fb, f"Full mission overview: {full_preset.get('start_date','')} to {full_preset.get('end_date','')}\nCenter: {full_preset.get('center','Sun')}, Scale: Auto\nObjects: {also_names}")
                btn_col += 1
                if btn_col >= 3:
                    btn_col = 0
                    btn_row += 1
            for idx, enc in enumerate(encounters):
                enc_label = enc.get('label', f'Encounter {idx}')
                def make_enc_cmd(sc=name, ei=idx):
                    return lambda: _apply_mission_preset(sc, 'encounter', ei)
                eb = tk.Button(enc_frame, text=f"Go: {enc_label}",
                               command=make_enc_cmd(), font=('TkDefaultFont', 8))
                eb.grid(row=btn_row, column=btn_col, padx=(0, 4), pady=1, sticky='w')
                # Build informative tooltip
                dist_au = enc.get('dist_au', 0)
                dist_km = enc.get('dist_km', 0)
                center_tip = enc.get('center_closeup') or enc.get('center', 'Sun')
                tip = (f"{enc_label}: {enc.get('date','')}\n"
                       f"Target: {enc.get('target','')}, "
                       f"Distance: {dist_au:.7f} AU ({dist_km:,.0f} km)\n"
                       f"Center: {center_tip}, Type: {enc.get('type','')}")
                # Add adaptive resolution info if available
                try:
                    from spacecraft_encounters import _calculate_encounter_resolution
                    res = _calculate_encounter_resolution(enc)
                    if res:
                        w_sec = (res['end_dt'] - res['start_dt']).total_seconds()
                        if w_sec > 86400:
                            w_str = f"{w_sec/86400:.1f} days"
                        elif w_sec > 3600:
                            w_str = f"{w_sec/3600:.1f} hrs"
                        else:
                            w_str = f"{w_sec/60:.0f} min"
                        tip += f"\nResolution: {res['fetch_step']} step, {w_str} window"
                except ImportError:
                    pass
                CreateToolTip(eb, tip)
                btn_col += 1
                if btn_col >= 3:
                    btn_col = 0
                    btn_row += 1

    except ImportError:
        pass

def _apply_mission_preset(spacecraft_name, preset_type='encounter', encounter_index=0):
    """Apply a mission preset: set center, dates, scale, check objects, then plot."""
    try:
        from spacecraft_encounters import get_full_mission_preset, get_encounter_preset
        preset = get_full_mission_preset(spacecraft_name) if preset_type == 'full_mission' else get_encounter_preset(spacecraft_name, encounter_index)
        if not preset:
            print(f"[ENCOUNTER PRESET] No preset for {spacecraft_name}", flush=True)
            return
        
        label = preset.get('label', 'Preset')
        print(f"[ENCOUNTER PRESET] Applying: {spacecraft_name} {label}", flush=True)

        # Additive preset: ensure preset objects are checked, but preserve
        # any additional objects the user has already selected (satellites, etc.)

        # Check spacecraft + select_also

        sc_obj = next((obj for obj in objects if obj['name'] == spacecraft_name), None)
        if sc_obj and sc_obj.get('var'):
            sc_obj['var'].set(1)
        for also_name in preset.get('select_also', []):
            also_obj = next((obj for obj in objects if obj['name'] == also_name), None)
            if also_obj and also_obj.get('var'):
                also_obj['var'].set(1)

        center = preset.get('center', 'Sun')
        update_center_dropdown()
        center_object_var.set(center)

        for date_str, (yr, mo, dy, hr, mn) in [
            (preset.get('start_date'), (entry_year, entry_month, entry_day, entry_hour, entry_minute)),
            (preset.get('end_date'), (end_entry_year, end_entry_month, end_entry_day, end_entry_hour, end_entry_minute)),
        ]:
            if date_str:
                # Parse datetime string -- supports both '%Y-%m-%d' and '%Y-%m-%d %H:%M:%S'
                try:
                    from datetime import datetime as dt_cls
                    if ' ' in date_str:
                        dt_parsed = dt_cls.strptime(date_str, '%Y-%m-%d %H:%M:%S')
                    else:
                        dt_parsed = dt_cls.strptime(date_str, '%Y-%m-%d')
                    for widget, val in [
                        (yr, str(dt_parsed.year)),
                        (mo, str(dt_parsed.month)),
                        (dy, str(dt_parsed.day)),
                        (hr, str(dt_parsed.hour)),
                        (mn, str(dt_parsed.minute)),
                    ]:
                        widget.delete(0, tk.END)
                        widget.insert(0, val)
                except (ValueError, TypeError) as parse_err:
                    print(f"[ENCOUNTER PRESET] Date parse error: {date_str} -> {parse_err}", flush=True)
        if preset.get('start_date') and preset.get('end_date'):
            try:
                from datetime import datetime as dt_cls
                fmt = '%Y-%m-%d %H:%M:%S' if ' ' in preset['start_date'] else '%Y-%m-%d'
                s = dt_cls.strptime(preset['start_date'], fmt)
                fmt_e = '%Y-%m-%d %H:%M:%S' if ' ' in preset['end_date'] else '%Y-%m-%d'
                e = dt_cls.strptime(preset['end_date'], fmt_e)
                total_days = max(1, int((e - s).total_seconds() / 86400))
                days_to_plot_entry.delete(0, tk.END)
                days_to_plot_entry.insert(0, str(total_days))
            except ValueError:
                pass
        # Set trajectory fetch step if preset provides one (adaptive resolution)
        fetch_step = preset.get('fetch_step')
        if fetch_step:
            trajectory_interval_entry.delete(0, tk.END)
            trajectory_interval_entry.insert(0, fetch_step)
            print(f"[ENCOUNTER PRESET] Trajectory interval set to {fetch_step}", flush=True)

        # Store encounter epoch for position marker override
        enc_date_str = preset.get('encounter_date')
        if enc_date_str and preset_type == 'encounter':
            try:
                from datetime import datetime as dt_cls
                if ' ' in enc_date_str:
                    _encounter_plot_date[0] = dt_cls.strptime(enc_date_str, '%Y-%m-%d %H:%M:%S')
                else:
                    _encounter_plot_date[0] = dt_cls.strptime(enc_date_str, '%Y-%m-%d')
                print(f"[ENCOUNTER PRESET] Position marker date set to {_encounter_plot_date[0]}", flush=True)
            except (ValueError, TypeError) as e:
                print(f"[ENCOUNTER PRESET] Could not parse encounter date: {e}", flush=True)
                _encounter_plot_date[0] = None

        plot_scale = preset.get('plot_scale_au')

        """
        for date_str, (yr, mo, dy, hr, mn) in [
            (preset.get('start_date'), (entry_year, entry_month, entry_day, entry_hour, entry_minute)),
            (preset.get('end_date'), (end_entry_year, end_entry_month, end_entry_day, end_entry_hour, end_entry_minute)),
        ]:
            if date_str:
                parts = date_str.split('-')
                if len(parts) == 3:
                    for widget, val in [(yr, parts[0]), (mo, str(int(parts[1]))), (dy, str(int(parts[2]))), (hr, '0'), (mn, '0')]:
                        widget.delete(0, tk.END)
                        widget.insert(0, val)
        if preset.get('start_date') and preset.get('end_date'):
            try:
                from datetime import datetime as dt_cls
                s = dt_cls.strptime(preset['start_date'], '%Y-%m-%d')
                e = dt_cls.strptime(preset['end_date'], '%Y-%m-%d')
                days_to_plot_entry.delete(0, tk.END)
                days_to_plot_entry.insert(0, str((e - s).days))
            except ValueError:
                pass
        plot_scale = preset.get('plot_scale_au')
        """

        if plot_scale is None:
            scale_var.set('Auto')
        else:
            scale_var.set('Manual')

            custom_scale_entry.delete(0, tk.END)
            # Format readably: avoid scientific notation for small values
            if plot_scale < 0.001:
                custom_scale_entry.insert(0, f'{plot_scale:.7f}')
            elif plot_scale < 1:
                custom_scale_entry.insert(0, f'{plot_scale:.5f}')
            else:
                custom_scale_entry.insert(0, str(plot_scale))

    #    print(f"[ENCOUNTER PRESET] Center={center}, Scale={'Auto' if plot_scale is None else f'{plot_scale} AU'}", flush=True)
        print(f"[ENCOUNTER PRESET] Center={center}, Scale={'Auto' if plot_scale is None else f'{plot_scale:.7f} AU'}"
              f"{f', Step={fetch_step}' if fetch_step else ''}", flush=True)        
        root.after(100, plot_objects)
    except ImportError:
        print("[ENCOUNTER PRESET] spacecraft_encounters.py not found", flush=True)
    except Exception as e:
        print(f"[ENCOUNTER PRESET] Error: {e}", flush=True)
        import traceback
        traceback.print_exc()


def _apply_comet_perihelion_preset(comet_name):
    """Apply a perihelion preset for a comet: set center=Sun, dates around Tp, scale, apsidal on, then plot."""
    try:
        from spacecraft_encounters import get_comet_perihelion_preset

        # Find obj_info for this comet (needed for horizons_id on Path C fetch)
        obj_info = next((obj for obj in objects if obj['name'] == comet_name), None)
        preset = get_comet_perihelion_preset(comet_name, obj_info)
        if not preset:
            print(f"[COMET PRESET] No preset available for {comet_name}", flush=True)
            return

        label = preset.get('label', 'Perihelion')
        print(f"[COMET PRESET] Applying: {label}", flush=True)

        # Additive preset: ensure comet + Sun are checked, preserve other selections

        # Check the comet

        comet_obj = next((obj for obj in objects if obj['name'] == comet_name), None)
        if comet_obj and comet_obj.get('var'):
            comet_obj['var'].set(1)

        # Check Sun + any select_also
        for also_name in preset.get('select_also', []):
            also_obj = next((obj for obj in objects if obj['name'] == also_name), None)
            if also_obj and also_obj.get('var'):
                also_obj['var'].set(1)

        # Set center to Sun
        center = preset.get('center', 'Sun')
        update_center_dropdown()
        center_object_var.set(center)

        # Turn on apsidal markers so Capability D fires
        show_apsidal_markers_var.set(1)

        # Set date range
        for date_str, (yr, mo, dy, hr, mn) in [
            (preset.get('start_date'), (entry_year, entry_month, entry_day, entry_hour, entry_minute)),
            (preset.get('end_date'), (end_entry_year, end_entry_month, end_entry_day, end_entry_hour, end_entry_minute)),
        ]:
            if date_str:
                try:
                    from datetime import datetime as dt_cls
                    if ' ' in date_str:
                        dt_parsed = dt_cls.strptime(date_str, '%Y-%m-%d %H:%M:%S')
                    else:
                        dt_parsed = dt_cls.strptime(date_str, '%Y-%m-%d')
                    for widget, val in [
                        (yr, str(dt_parsed.year)),
                        (mo, str(dt_parsed.month)),
                        (dy, str(dt_parsed.day)),
                        (hr, str(dt_parsed.hour)),
                        (mn, str(dt_parsed.minute)),
                    ]:
                        widget.delete(0, tk.END)
                        widget.insert(0, val)
                except (ValueError, TypeError) as parse_err:
                    print(f"[COMET PRESET] Date parse error: {date_str} -> {parse_err}", flush=True)

        # Set days to plot from date range
        if preset.get('start_date') and preset.get('end_date'):
            try:
                from datetime import datetime as dt_cls
                fmt = '%Y-%m-%d %H:%M:%S' if ' ' in preset['start_date'] else '%Y-%m-%d'
                s = dt_cls.strptime(preset['start_date'], fmt)
                fmt_e = '%Y-%m-%d %H:%M:%S' if ' ' in preset['end_date'] else '%Y-%m-%d'
                e = dt_cls.strptime(preset['end_date'], fmt_e)
                total_days = max(1, int((e - s).total_seconds() / 86400))
                days_to_plot_entry.delete(0, tk.END)
                days_to_plot_entry.insert(0, str(total_days))
            except ValueError:
                pass

        # Set scale
        plot_scale = preset.get('plot_scale_au')
        if plot_scale is None:
            scale_var.set('Auto')
        else:
            scale_var.set('Manual')
            custom_scale_entry.delete(0, tk.END)
            if plot_scale < 0.001:
                custom_scale_entry.insert(0, f'{plot_scale:.7f}')
            elif plot_scale < 1:
                custom_scale_entry.insert(0, f'{plot_scale:.5f}')
            else:
                custom_scale_entry.insert(0, str(plot_scale))

# Store perihelion epoch for position marker override (same mechanism as spacecraft)
        tp_date_str = preset.get('tp_date')
        if tp_date_str:
            try:
                from datetime import datetime as dt_cls
                if ' ' in tp_date_str:
                    _encounter_plot_date[0] = dt_cls.strptime(tp_date_str, '%Y-%m-%d %H:%M:%S')
                else:
                    _encounter_plot_date[0] = dt_cls.strptime(tp_date_str, '%Y-%m-%d')
                print(f"[COMET PRESET] Position marker date set to {_encounter_plot_date[0]}", flush=True)
            except (ValueError, TypeError) as e:
                print(f"[COMET PRESET] Could not parse Tp date: {e}", flush=True)
                _encounter_plot_date[0] = None

        print(f"[COMET PRESET] Center={center}, Scale={'Auto' if plot_scale is None else f'{plot_scale:.7f} AU'}", flush=True)

        # Set position marker to perihelion time (not window start)
        if 'tp_jd' in preset:
            try:
                from astropy.time import Time as AstroTime
                tp_dt = AstroTime(preset['tp_jd'], format='jd').datetime
                _encounter_plot_date[0] = tp_dt
                print(f"[COMET PRESET] Position marker date set to {tp_dt.strftime('%Y-%m-%d %H:%M:%S')}", flush=True)
            except Exception as tp_err:
                print(f"[COMET PRESET] Could not set position date: {tp_err}", flush=True)

        root.after(100, plot_objects)

    except ImportError:
        print("[COMET PRESET] spacecraft_encounters.py not found", flush=True)
    except Exception as e:
        print(f"[COMET PRESET] Error: {e}", flush=True)
        import traceback
        traceback.print_exc()

def _apply_comet_disintegration_preset(comet_name):
    """
    Apply the MAPS disintegration preset: fixed 4-day window centered on
    April 4, 2026 08:15 UTC, tight 0.023 AU scale, position marker at
    the disintegration moment (not perihelion).
    """
    try:
        from spacecraft_encounters import get_comet_disintegration_preset
        preset = get_comet_disintegration_preset(comet_name)
        if not preset:
            print(f"[DISINT PRESET] No disintegration preset for {comet_name}", flush=True)
            return
        print(f"[DISINT PRESET] Applying: {preset['label']}", flush=True)

        # Check the comet + Sun

        comet_obj = next((obj for obj in objects if obj['name'] == comet_name), None)
        if comet_obj and comet_obj.get('var'):
            comet_obj['var'].set(1)
        for also_name in preset.get('select_also', []):
            also_obj = next((obj for obj in objects if obj['name'] == also_name), None)
            if also_obj and also_obj.get('var'):
                also_obj['var'].set(1)

        # Set center
        update_center_dropdown()
        center_object_var.set(preset.get('center', 'Sun'))

        # Apsidal markers on so Capability D (osculating orbit) fires
        show_apsidal_markers_var.set(1)

        # Set date range
        for date_str, (yr, mo, dy, hr, mn) in [
            (preset.get('start_date'), (entry_year, entry_month, entry_day,
                                        entry_hour, entry_minute)),
            (preset.get('end_date'),   (end_entry_year, end_entry_month, end_entry_day,
                                        end_entry_hour, end_entry_minute)),
        ]:
            if date_str:
                from datetime import datetime as dt_cls
                dt_parsed = dt_cls.strptime(date_str, '%Y-%m-%d %H:%M:%S')
                for widget, val in [
                    (yr, str(dt_parsed.year)),  (mo, str(dt_parsed.month)),
                    (dy, str(dt_parsed.day)),   (hr, str(dt_parsed.hour)),
                    (mn, str(dt_parsed.minute)),
                ]:
                    widget.delete(0, tk.END)
                    widget.insert(0, val)

        # Days to plot
        days_to_plot_entry.delete(0, tk.END)
        days_to_plot_entry.insert(0, '4')

        # Scale
        scale_var.set('Manual')
        custom_scale_entry.delete(0, tk.END)
        custom_scale_entry.insert(0, f"{preset['plot_scale_au']:.6f}")

        # Position marker at disintegration time (not perihelion)
        tp_date_str = preset.get('tp_date')
        if tp_date_str:
            from datetime import datetime as dt_cls
            _encounter_plot_date[0] = dt_cls.strptime(tp_date_str, '%Y-%m-%d %H:%M:%S')
            print(f"[DISINT PRESET] Position marker set to {_encounter_plot_date[0]}", flush=True)

        root.after(100, plot_objects)

    except Exception as ex:
        print(f"[DISINT PRESET] Error: {ex}", flush=True)
        import traceback
        traceback.print_exc()

# Start dates are the day after launch to avoid missing Horizons data.
# L-476: a planned path's dates are read from its plan (path_drawing.span_label),
# never typed here; the website serves the same span.
create_mission_checkbutton("Apollo 11 S-IVB", apollo11sivb_var, "(1969-07-16:17 to 1969-07-28:00)")     # Time Specification: Start=1969-07-16 17 UT , Stop=1969-07-28 00, Step=1 (hours)
create_mission_checkbutton("Pioneer 10", pioneer10_var, "(1972-03-04 to 2002-03-03)")
create_mission_checkbutton("Pioneer 11", pioneer11_var, "(1973-04-07 to 1995-09-29)")
create_mission_checkbutton("Voyager 2", voyager2_var, path_drawing.span_label('voyager_2'))
create_mission_checkbutton("Voyager 1", voyager1_var, path_drawing.span_label('voyager_1'))
create_mission_checkbutton("Galileo", galileo_var, path_drawing.span_label('galileo'))
create_mission_checkbutton("SOHO Solar Observatory", soho_var, "(1995-12-3 to 2025-9-28)")
create_mission_checkbutton("Cassini", cassini_var, path_drawing.span_label('cassini'))
create_mission_checkbutton("Rosetta", rosetta_var, "(2004-03-03 to 2016-10-04)")
create_mission_checkbutton("New Horizons", new_horizons_var, path_drawing.span_label('new_horizons'))
create_mission_checkbutton("Akatsuki", akatsuki_var, "(2010-05-22 to 2025-08-22)")
create_mission_checkbutton("Juno", juno_var, path_drawing.span_label('juno'))
create_mission_checkbutton("Gaia", gaia_var, "(2013-12-20 to 2025-03-28)")
create_mission_checkbutton("Hayabusa 2", hayabusa2_var, "(2014-12-04 to 2025-10-29)")
create_mission_checkbutton("OSIRIS REx", osiris_rex_var, "(2016-09-9 to 2023-09-24)")
create_mission_checkbutton("Parker Solar Probe", parker_solar_probe_var, path_drawing.span_label('parker_solar_probe'))
create_mission_checkbutton("BepiColombo", bepicolombo_var, path_drawing.span_label('bepicolombo'))
create_mission_checkbutton("Solar Orbiter", solarorbiter_var, path_drawing.span_label('solar_orbiter'))
create_mission_checkbutton("Perseverance Mars Rover", perse_var, "(2020-07-31 to 2026-2-19)")
create_mission_checkbutton("Lucy", lucy_var, path_drawing.span_label('lucy'))
create_mission_checkbutton("DART", dart_var, "(2021-11-25 to 2022-09-26)")
create_mission_checkbutton("James Webb Space Telescope", jwst_var, "(2021-12-26 to 2030-08-18)")
create_mission_checkbutton("JUICE", juice_var, path_drawing.span_label('juice'))
create_mission_checkbutton("OSIRIS APEX", osiris_apex_var, path_drawing.span_label('osiris_apex'))
create_mission_checkbutton("Psyche", psyche_var, path_drawing.span_label('psyche_spacecraft'))
create_mission_checkbutton("Europa-Clipper", europa_clipper_var, path_drawing.span_label('europa_clipper'))
create_mission_checkbutton("ESCAPADE-Blue", escapade_blue_var, path_drawing.span_label('escapade_blue'))
create_mission_checkbutton("ESCAPADE-Gold", escapade_gold_var, path_drawing.span_label('escapade_gold'))
create_mission_checkbutton("Artemis II", artemis2_var, "(2026-04-02 2:00 to 2026-04-11)")

# Checkbuttons for comets
comet_frame = tk.LabelFrame(scrollable_frame.scrollable_frame, text="Select Comets")
comet_frame.pack(pady=(10, 5), fill='x')
CreateToolTip(comet_frame, "Select comets for plotting. Selected objects will be plotted on the entered date, as well as Keplerian " 
              "orbits. Selected objects will be animated only over the fetched dates only if within their defined date ranges, and will " 
              "plot both actual and Keplerian orbits.")


def create_comet_checkbutton(name, variable, dates, perihelion):
    """
    Creates a checkbutton for a comet with a tooltip containing its description,
    perihelion date, and a "Go: Perihelion" preset button.

    Parameters:
    - name (str): The name of the comet.
    - variable (tk.IntVar): The Tkinter variable linked to the checkbutton.
    - dates (str): The mission duration or observation period.
    - perihelion (str): The date of perihelion passage.
    """
    checkbutton = tk.Checkbutton(
        comet_frame,
        text=f"{name} {dates}",
        variable=variable,
        command=handle_mission_selection
    )
    checkbutton.pack(anchor='w')

    # Fetch the description from INFO
    info_text = INFO.get(name, "No information available.")

    # Create the tooltip with description and perihelion
    tooltip_text = f"{info_text}\nPerihelion: {perihelion}"
    CreateToolTip(checkbutton, tooltip_text)

    # Go: Perihelion button (same pattern as spacecraft encounter Go buttons)
    btn_frame = tk.Frame(comet_frame)
    btn_frame.pack(anchor='w', padx=(25, 0))
    def make_perihelion_cmd(comet=name):
        return lambda: _apply_comet_perihelion_preset(comet)
    pb = tk.Button(btn_frame, text="Go: Perihelion",
                   command=make_perihelion_cmd(), font=('TkDefaultFont', 8))
    pb.grid(row=0, column=0, padx=(0, 4), pady=1, sticky='w')
    CreateToolTip(pb, f"Preset view: {name} at perihelion ({perihelion})\n"
                      f"Center: Sun, Apsidal markers: On\n"
                      f"Scale and date range auto-calculated from orbital elements")
    

# Comets in order of first apparition, by the date in each label (Tony,
# 2026-10-10): Encke first, from 1786 (L-395).
create_comet_checkbutton("Encke", comet_encke_var, "(1786-present, periodic)",
                         # 1786: the epoch-year of the first of JPL's 61 records for 2P (L-395, answer G4)
                         "October 22, 2023")    # TP of record 90000091, 2023-Oct-22.53 (L-395, answer G3)

create_comet_checkbutton("Tempel 2", comet_tempel2_var, "(1873-present, periodic)",
                         "August 2, 2026")  # 10P, 5.37-year period, Deep Space 1 flyby 2001

create_comet_checkbutton("Halley", comet_halley_var, "(1900-1-1 to 1994-1-11)",      
                         # data arc: 1835-08-21 to 1994-01-11
                         "February 8, 1986")    # 1986-Feb-08.1983372075

create_comet_checkbutton("Schaumasse", comet_schaumasse_var, "(1911-present, periodic)",
                         "January 8, 2026")  # 24P, 8.25-year period

create_comet_checkbutton("Ikeya-Seki", comet_ikeya_seki_var, "(1965-09-21 to 1966-01-14)", 
                         "October 21, 1965")    # params 

create_comet_checkbutton("Howell", comet_howell_var, "(1981-present, periodic)",
                         "March 18, 2026")  # 88P, 5.5-year period

create_comet_checkbutton("Hyakutake", comet_hyakutake_var, "(1996-01-02 to 1996-11-01)", 
                         "May 1, 1996") # data arc: 1996-01-01 to 1996-11-02

create_comet_checkbutton("Hale-Bopp", comet_hale_bopp_var, "(1993-04-27 to 2022-07-09)", 
                         "March 30, 1997")
                        # data arc: 1993-04-27 to 2022-07-09; TP= 1997-Mar-29.6349071441

create_comet_checkbutton("67P/Churyumov-Gerasimenko", comet_Churyumov_Gerasimenko_var, "(2008-6-2 to 2023-4-25)", 
                        "August 13, 2015")  # params
# datetime(1962, 1, 20), 'end_date': datetime(2025, 12, 31) replacing datetime (2002, 11, 22), 'end_date': datetime(2021, 5, 1)
# there are also params for "halley geocentric"

create_comet_checkbutton("NEOWISE", comet_neowise_var, "(2020-03-27 to 2021-06-01)", 
                         "July 3, 2020")    # params

create_comet_checkbutton("Lemmon", comet_lemmon_var, "(2024-11-12 to 2029-12-31)", 
                         "November 8, 2025") # data arc: data arc: 2024-11-12 to 2025-10-03

create_comet_checkbutton("SWAN", comet_c2025r2_var, "(2025-08-14 to 2025-09-14)", 
                         "September 12, 2025") # data arc: 2025-08-13 to 2025-09-14

create_comet_checkbutton("6AC4721", comet_6ac4721_var, "(2026-01-13 to 2026-01-19)", 
                         "April 4, 2026") 

# MAPS gets two preset buttons: perihelion prediction + disintegration event
checkbutton = tk.Checkbutton(
    comet_frame,
    text="MAPS (2026-01-13 to 2026-04-07)",
    variable=comet_c2026a1_var,
    command=handle_mission_selection
)
checkbutton.pack(anchor='w')
info_text = INFO.get('MAPS', "No information available.")
CreateToolTip(checkbutton, f"{info_text}\nPerihelion: April 4, 2026 ~14:22 UTC")

btn_frame = tk.Frame(comet_frame)
btn_frame.pack(anchor='w', padx=(25, 0))

pb1 = tk.Button(btn_frame, text="Go: Perihelion Prediction",
                command=lambda: _apply_comet_perihelion_preset('MAPS'),
                font=('TkDefaultFont', 8))
pb1.grid(row=0, column=0, padx=(0, 4), pady=1, sticky='w')
CreateToolTip(pb1, "MAPS at perihelion: April 4, 2026 ~14:22 UTC\n"
                   "Comet intact (pre-disintegration view).\n"
                   "Center: Sun | Scale: ~0.023 AU | Apsidal markers: On")

pb2 = tk.Button(btn_frame, text="Go: Disintegration",
                command=lambda: _apply_comet_disintegration_preset('MAPS'),
                font=('TkDefaultFont', 8))
pb2.grid(row=0, column=1, padx=(0, 4), pady=1, sticky='w')
CreateToolTip(pb2, "MAPS disintegration: April 4, 2026 ~08:15 UTC\n"
                   "Window: April 3-7 | Scale: 0.06 AU\n"
                   "Position marker at disintegration (8.33 R_sun, 0.039 AU).\n"
                   "Ghost tail arc and all solar shells visible.")

# Checkbuttons for interstellar objects
interstellar_frame = tk.LabelFrame(scrollable_frame.scrollable_frame, text="Select Hyperbolic Comets and Interstellar, I, Objects")
interstellar_frame.pack(pady=(10, 5), fill='x')
CreateToolTip(interstellar_frame, "Select hyperbolic objects for plotting. Selected objects will be plotted on the entered date, as well as Keplerian " 
              "orbits. Selected objects will be animated only over the fetched dates only if within their defined date ranges, and will " 
              "plot both actual and Keplerian orbits.")


def create_interstellar_checkbutton(name, variable, dates, perihelion):
    """
    Creates a checkbutton for an interstellar/hyperbolic object with a tooltip
    containing its description, perihelion date, and a "Go: Perihelion" preset button.

    Parameters:
    - name (str): The name of the interstellar object.
    - variable (tk.IntVar): The Tkinter variable linked to the checkbutton.
    - dates (str): The mission duration or observation period.
    - perihelion (str): The date of perihelion passage.
    """
    checkbutton = tk.Checkbutton(
        interstellar_frame,
        text=f"{name} {dates}",
        variable=variable,
        command=handle_mission_selection
    )
    checkbutton.pack(anchor='w')

    # Fetch the description from INFO
    info_text = INFO.get(name, "No information available.")

    # Create the tooltip with description and perihelion
    tooltip_text = f"{info_text}\nPerihelion: {perihelion}"
    CreateToolTip(checkbutton, tooltip_text)

    # Go: Perihelion button (same pattern as spacecraft encounter Go buttons)
    btn_frame = tk.Frame(interstellar_frame)
    btn_frame.pack(anchor='w', padx=(25, 0))
    def make_perihelion_cmd(comet=name):
        return lambda: _apply_comet_perihelion_preset(comet)
    pb = tk.Button(btn_frame, text="Go: Perihelion",
                   command=make_perihelion_cmd(), font=('TkDefaultFont', 8))
    pb.grid(row=0, column=0, padx=(0, 4), pady=1, sticky='w')
    CreateToolTip(pb, f"Preset view: {name} at perihelion ({perihelion})\n"
                      f"Center: Sun, Apsidal markers: On\n"
                      f"Scale and date range auto-calculated from orbital elements")
    

create_interstellar_checkbutton("West", comet_west_var, path_drawing.span_label('west'), 
                         "February 25, 1976")

create_interstellar_checkbutton("McNaught", comet_mcnaught_var, path_drawing.span_label('mcnaught'), 
                         "January 12, 2007")        # data arc: 2006-08-07 to 2007-07-11

create_interstellar_checkbutton("Tsuchinshan", comet_tsuchinshan_atlas_var, path_drawing.span_label('tsuchinshan_atlas'),
# data arc: 2022-04-09 to 2025-10-02 PREDICTS-> 2025-DEC-29
                         "September 28, 2024")

create_interstellar_checkbutton("Wierzchos", comet_wierzchos_var, path_drawing.span_label('wierzchos'),
                         "January 20, 2026")  # C/2024 E1, CO2-driven Oort Cloud comet

create_interstellar_checkbutton("ATLAS", comet_atlas_var, path_drawing.span_label('atlas_2024_g3'), 
# PREDICTS-> 2025-DEC-29    data arc: 2024-04-05 to 2025-01-01  Horizons accepts all dates                         
                         "January 13, 2025")

create_interstellar_checkbutton("C/2025_K1", comet_2025k1_var, path_drawing.span_label('c2025_k1'), 
                         "October 8, 2025") # params

# C/2025 K1 fragment checkboxes (indented under parent)
for frag_name, frag_var, frag_label in [
    ("C/2025_K1-B", comet_2025k1b_var, "Fragment B (hyperbolic)"),
    ("C/2025_K1-C", comet_2025k1c_var, "Fragment C (near-parabolic)"),
    ("C/2025_K1-D", comet_2025k1d_var, "Fragment D (hyperbolic)"),
]:
    cb = tk.Checkbutton(
        interstellar_frame,
        text=f"  -- {frag_name}",
        variable=frag_var,
        command=handle_mission_selection
    )
    cb.pack(anchor='w', padx=(20, 0))
    CreateToolTip(cb, f"{frag_label}\n{INFO.get(frag_name, 'No information available.')}")


create_interstellar_checkbutton("PANSTARRS", comet_c2025r3_var, path_drawing.span_label('panstarrs_2025_r3'), 
                         "April 19, 2026 at 21:31 UTC") # data arc: 2025-09-07 to 2026-01-11

create_interstellar_checkbutton("Borisov", comet_2025v1_var, path_drawing.span_label('borisov_2025_v1'), 
                         "November 16, 2025") # params

create_interstellar_checkbutton("1I/Oumuamua", oumuamua_var, path_drawing.span_label('oumuamua'), 
    "September 9, 2017")    # hyperbolic trajectory

create_interstellar_checkbutton("2I/Borisov", comet_borisov_var, path_drawing.span_label('borisov_2i'), 
    "December 8, 2019") # data arc: 2019-02-24 to 2020-09-30; TP= 2019-Dec-08.5528459060; hyperbolic trajectory

create_interstellar_checkbutton("3I/ATLAS", atlas3i_var, path_drawing.span_label('atlas_3i'),     
    # soln ref.= JPL#26, data arc: 2025-05-15 to 2025-08-27
    "October 29, 2025")     # params; predicted; this is a hyperbolic trajectory

# These functions should be defined AFTER the GUI widgets exist

# =============================================================================
# DEPRECATED: toggle_special_fetch_mode
# No longer needed with two-layer trajectory system. Commented out Dec 2024.
# =============================================================================
def toggle_special_fetch_mode():
    """DEPRECATED: Special fetch mode removed - two-layer trajectories provide automatic detail"""
    pass  # Function kept as stub for compatibility but does nothing


# ============== EXOPLANETARY SYSTEMS GUI ==============
exoplanet_frame = tk.LabelFrame(scrollable_frame.scrollable_frame, 
                                text="Exoplanetary Systems")
exoplanet_frame.pack(pady=(10, 5), fill='x')
CreateToolTip(exoplanet_frame, 
              "***IMPORTANT: RE-SET THE CENTER OBJECT FROM \"Sun\" TO THE EXO-PLANET SYSTEM\n" 
              "IN THE \"Select Center Object for Your Plot\" DROP DOWN MENU***\n"
              "Explore confirmed exoplanet systems! Select host stars and planets to visualize.\n"
              "Systems have independent coordinate frames (not connected to Solar System ecliptic).\n"
              "Green planets are in habitable zones.")

def create_exoplanet_checkbutton(name, variable, is_star=False):
    """Create checkbutton for exoplanet objects"""
    if is_star:
        # Stars get bold labels (same style as main planets)
        frame = tk.Frame(exoplanet_frame)
        frame.pack(anchor='w')
        checkbutton = tk.Checkbutton(frame, text='', variable=variable)
        checkbutton.pack(side='left')
        label = tk.Label(frame, text=name, font=("Arial", 10, "bold"))
        label.pack(side='left')
        info_text = INFO.get(name.strip('- '), "Exoplanet host star\n"
        "***IMPORTANT: RE-SET THE CENTER OBJECT FROM \"Sun\" TO THE EXO-PLANET SYSTEM\n" 
              "IN THE \"Select Center Object for Your Plot\" DROP DOWN MENU***")
        CreateToolTip(frame, info_text)
    else:
        # Planets get regular checkbuttons
        checkbutton = tk.Checkbutton(exoplanet_frame, text=name, variable=variable)
        checkbutton.pack(anchor='w')
        info_text = INFO.get(name.strip('- '), "Exoplanet")
        CreateToolTip(checkbutton, info_text)

def open_star_visualization():
    """Inform user about standalone Star Visualization executable."""
    # Platform-aware executable name
    if platform.system() == 'Darwin':  # macOS
        exe_name = "star_visualization.app (or run star_visualization_gui.py)"
    elif platform.system() == 'Windows':
        exe_name = "star_visualization.exe"
    else:  # Linux
        exe_name = "star_visualization_gui.py"
    
    message = f"""Star Visualization is available as a separate application.

Please run '{exe_name}' from the same folder as this application.

The Star Visualization provides:
- 2D and 3D stellar neighborhood plots
- HR diagrams by distance or magnitude
- Star search and property lookup
- Data for 123,000+ stars"""
    
    messagebox.showinfo("Star Visualization", message)

# TRAPPIST-1 System (40.5 light-years)
create_exoplanet_checkbutton("TRAPPIST-1 System (40.5 ly)", trappist1_star_var, is_star=True)
#create_exoplanet_checkbutton("  - TRAPPIST-1 (star)", trappist1_star_var)
create_exoplanet_checkbutton("  - TRAPPIST-1 b (1.5d)", trappist1b_var)
create_exoplanet_checkbutton("  - TRAPPIST-1 c (2.4d)", trappist1c_var)
create_exoplanet_checkbutton("  - TRAPPIST-1 d (4.0d) [HZ]", trappist1d_var)
create_exoplanet_checkbutton("  - TRAPPIST-1 e (6.1d) [HZ] *", trappist1e_var)
create_exoplanet_checkbutton("  - TRAPPIST-1 f (9.2d) [HZ]", trappist1f_var)
create_exoplanet_checkbutton("  - TRAPPIST-1 g (12.4d) [HZ]", trappist1g_var)
create_exoplanet_checkbutton("  - TRAPPIST-1 h (18.8d)", trappist1h_var)

tk.Label(exoplanet_frame, text="").pack()  # Spacer

# TOI-1338 Binary System (1,292 light-years)
create_exoplanet_checkbutton("TOI-1338 Binary (1,292 ly)", toi1338_barycenter_var, is_star=True)
create_exoplanet_checkbutton("  - TOI-1338 A/B (Barycenter)", toi1338_barycenter_var)
create_exoplanet_checkbutton("  - TOI-1338 A (G-type)", toi1338_starA_var)
create_exoplanet_checkbutton("  - TOI-1338 B (M-type)", toi1338_starB_var)
create_exoplanet_checkbutton("  - TOI-1338 b (95d)", toi1338b_var)
create_exoplanet_checkbutton("  - TOI-1338 c (216d)", toi1338c_var)

tk.Label(exoplanet_frame, text="").pack()  # Spacer

# Proxima Centauri System (4.24 light-years - NEAREST!)
create_exoplanet_checkbutton("Proxima Centauri (4.24 ly) NEAREST!", proxima_star_var, is_star=True)
#create_exoplanet_checkbutton("  - Proxima Centauri (star)", proxima_star_var)
create_exoplanet_checkbutton("  - Proxima b (11.2d) [HZ] *", proximab_var)
create_exoplanet_checkbutton("  - Proxima d (5.1d)", proximad_var)

# --- START OF CODE TO INSERT ---

#tk.Label(exoplanet_frame, text="").pack()  # Spacer
#tk.Label(exoplanet_frame, text="--- Beyond Exoplanets ---", 
#         font=("Arial", 9, "italic")).pack()

# ============== GALACTIC CENTER (Sgr A*) ==============
galactic_frame = tk.LabelFrame(scrollable_frame.scrollable_frame, 
                               text="Galactic Center: Sagittarius A*")
galactic_frame.pack(pady=(10, 5), fill='x')

CreateToolTip(galactic_frame, 
    "Explore the S-stars orbiting the supermassive black hole at the center of the Milky Way!\n\n"
    "Sagittarius A* is a 4 million solar mass black hole. The S-stars orbit so close that they:\n"
    "  - Reach speeds up to 8% the speed of light\n"
    "  - Exhibit measurable General Relativistic effects (precession)\n"
    "  - Proved Einstein right in 2018 and 2020\n\n"
    "Features two visualization modes:\n"
    "  - Orbital Dynamics: Watch the Keplerian 'whoosh' animation\n"
    "  - Einstein's Laboratory: See the relativistic rosette pattern\n\n"
    "Opens in your web browser as an interactive 3D visualization.")

def launch_galactic_center():
    """Launch the Sagittarius A* Grand Tour visualization.

    Generates the figure every time and hands it to show_and_save --
    the same path sgr_a_grand_tour.py's own __main__ takes. Nothing is
    read from or written to a permanent file in the repo root.

    Until 2026-08-25 this opened a saved HTML of the same name in the
    repo root if one existed, and generated only when it did not -- so
    the first click wrote that file and every click after served it
    unchanged. The copy Tony was reading on that date had been written
    in January 2026 and had survived every constant change since,
    silently (L-251).
    """
    try:
        # Imported here rather than at module scope: this is the one
        # place that needs them, and a missing dependency should show
        # as a dialog on the click, not a failure to start the orrery.
        import sgr_a_grand_tour as sgr
        from save_utils import show_and_save

        print("[GALACTIC CENTER] Generating from current data...", flush=True)
        fig = sgr.create_grand_tour_dashboard()
        # Opens a temp copy in the browser, then offers the save
        # dialog. Declining the dialog is a normal outcome.
        show_and_save(fig, "sgr_a_grand_tour")
        print("[GALACTIC CENTER] Opened in browser", flush=True)
    except ImportError as e:
        print(f"[GALACTIC CENTER] ERROR: Missing module - {e}", flush=True)
        print("Please ensure sgr_a_grand_tour.py and dependencies are in the same folder.", flush=True)
        # Show error dialog
        import tkinter.messagebox as messagebox
        messagebox.showerror("Galactic Center", 
            f"Could not launch visualization.\n\n"
            f"Missing module: {e}\n\n"
            f"Please ensure these files are in the same folder:\n"
            f"- sgr_a_star_data.py\n"
            f"- sgr_a_visualization_core.py\n"
            f"- sgr_a_grand_tour.py\n"
            f"- save_utils.py")
    except Exception as e:
        print(f"[GALACTIC CENTER] ERROR: {e}", flush=True)
        import tkinter.messagebox as messagebox
        messagebox.showerror("Galactic Center", f"Error launching visualization:\n{e}")

# Info label
sgr_info_label = tk.Label(galactic_frame, 
    text="S-Stars: Stars orbiting the supermassive black hole (4M solar masses)",
    font=("Arial", 9), fg="black")
sgr_info_label.pack(anchor='w', padx=5)

# Star list (informational)
star_info = tk.Label(galactic_frame,
    text="  S2: 16yr orbit, 2.5% c  |  S62: 9.9yr, 6.8% c\n"
         "  S4711: 7.6yr (fastest)  |  S4714: 12yr, 8% c (speed demon)",
    font=("Arial", 8), fg="black", justify='left')
star_info.pack(anchor='w', padx=10)

# Launch button
launch_button = tk.Button(galactic_frame, 
    text="Launch Galactic Center Visualization",
    command=launch_galactic_center,
    bg='#1a1a2e', fg='white',  # Dark space-like colors
    activebackground='#16213e',
    font=("Arial", 10, "bold"),
    cursor="hand2")
launch_button.pack(pady=10, padx=20, fill='x')

CreateToolTip(launch_button,
    "Opens an interactive 3D visualization in your web browser.\n\n"
    "Controls:\n"
    "  - Dropdown (top-left): Switch between Animation and Rosette views\n"
    "  - Play/Pause: Animate orbital motion\n"
    "  - Zoom dropdown: Jump to periapsis regions\n"
    "  - Drag to rotate, scroll to zoom\n\n"
    "Based on observations from GRAVITY Collaboration and Peissker et al.")

# --- END OF CODE TO INSERT ---

# ============== STELLAR NEIGHBORHOOD ==============
stellar_frame = tk.LabelFrame(scrollable_frame.scrollable_frame, 
                              text="Stellar Neighborhood Visualization")
stellar_frame.pack(pady=(10, 5), fill='x')

CreateToolTip(stellar_frame,
    "***Run the star_visualization program separately***\n\n"       
    "Explore the stellar neighborhood surrounding our Solar System!\n"
    "The Star Visualization provides:\n"
    "  - 2D and 3D plots of nearby stars (up to 100+ light-years)\n"
    "  - HR diagrams showing stellar evolution\n"
    "  - Star search and property lookup\n"
    "  - Data for 123,000+ stars from Hipparcos and Gaia catalogs\n\n"
    "Runs as a separate program alongside this application.")

# Info label
stellar_info_label = tk.Label(stellar_frame, 
    text="Stellar data from Hipparcos and Gaia missions (123,000+ stars)",
    font=("Arial", 9), fg="black")
stellar_info_label.pack(anchor='w', padx=5)

# Launch button
#stellar_launch_button = tk.Button(stellar_frame, 
#    text="Launch Star Visualization",
#    command=open_star_visualization,
#    bg='blue', fg='white',
#    activebackground='#16213e',
#    font=("Arial", 10, "bold"),
#    cursor="hand2")
#stellar_launch_button.pack(pady=10, padx=20, fill='x')

#CreateToolTip(stellar_launch_button,
#    "Opens the Star Visualization application.\n\n"
#    "Please run star_visualization.exe from the same folder.")

# --- END OF BEYOND EXOPLANETS SECTION ---

# Controls in controls_frame (Scale Options and beyond)

# Scale Options
scale_frame = tk.LabelFrame(controls_frame, text="Scale Options for Solar System Plots")
scale_frame.pack(pady=(5, 5), fill='x')

scale_var = tk.StringVar(value='Auto')

auto_scale_radio = tk.Radiobutton(scale_frame, text="Automatic scaling of your plot", variable=scale_var, value='Auto')
auto_scale_radio.pack(anchor='w')
CreateToolTip(auto_scale_radio, "Automatically adjust scale based on selected objects")

#manual_scale_radio = tk.Radiobutton(scale_frame, text="Or manually enter scale of your plot in AU. See hovertext for suggestions.", 
#variable=scale_var, value='Manual')

manual_scale_radio = tk.Radiobutton(scale_frame, text="Or manually enter scale of your plot in AU. See hovertext for suggestions.", 
variable=scale_var, value='Manual', wraplength=350, justify='left')

manual_scale_radio.pack(anchor='w')

CreateToolTip(manual_scale_radio, "Some key mean distances for custom scaling: \n* Mercury: 0.39 AU\n* Venus: 0.72 AU\n* Earth: 1 AU\n"
"* Mars: 1.52 AU\n* Asteroid Belt: between 2.2 and 3.2 AU\n* Jupiter: 5.2 AU\n* Jupiter System: 0.5 AU\n* Saturn: 9.5 AU\n* Uranus: 19.2 AU\n* Neptune: 30.1 AU\n"
"* Dwarf Planet Pluto: between 30 and 49 AU.\n* Kuiper Belt: from roughly 30 to 50 AU\n* Dwarf Planet Sedna: currently at about 83.3 AU, ranging from 74 AU to 936 AU, " 
f"with a mean distance of 526 AU\n* Planet 9, use 360 AU for full orbit\n* Solar Wind Termination Shock: {row_text('TERMINATION_SHOCK_AU')} AU\n* Heliopause (edge of the Sun's influence): {row_text('HELIOPAUSE_AU')} AU\n* Voyager 1: currently over 165 AU\n" 
"* Hypothetical \"Planet Nine\" orbit: 600 AU\n"
f"* Inner Limit of Oort Cloud: {row_text('INNER_LIMIT_OORT_CLOUD_AU', grouping=True)} AU\n* Outer Limit of Oort Cloud: {row_text('OUTER_OORT_CLOUD_AU', grouping=True)} AU\n"
# Source: GRAVITATIONAL_INFLUENCE_AU in constants_new.py, imported above.
# Source+: Interpolated rather than typed: this site carried a stale 126,000
# Source+: literal with no link to the store until 2026-08-07 (L-179).
# Source+: Since 2026-10-04 (L-371) the row is the Sun's Hill radius in
# Source+: parsecs, GRAVITATIONAL_INFLUENCE_PC, printed here in AU at its count.
f"* Extent of Solar Gravitational Influence (Hill Sphere): "
f"{row_text('GRAVITATIONAL_INFLUENCE_PC', 'au', grouping=True)} AU\n* Proxima Centauri: 268,585 AU")

custom_scale_entry = tk.Entry(scale_frame, width=10)
custom_scale_entry.pack(anchor='w')
custom_scale_entry.insert(0, '10')  # Default scale value

# --- Manual grid spacing (dtick) override -- item 19.3 ---
# Leave blank for an automatic grid (auto_dtick derives spacing from the axis
# span). A positive value overrides the grid spacing on the static plot (S1),
# the free-camera animation (S2), and the exoplanet static plot (S3). Works
# under both Auto and Manual scale -- Auto produces a concrete fit cube the
# grid attaches to. Camera-tracked animations compute their own grid and
# ignore this field.
dtick_label = tk.Label(scale_frame,
    text="Optional grid spacing (dtick) in AU -- blank for auto:")
dtick_label.pack(anchor='w')
custom_dtick_entry = tk.Entry(scale_frame, width=10)
custom_dtick_entry.pack(anchor='w')
CreateToolTip(custom_dtick_entry,
    "Optional grid line spacing in AU. Leave blank (or 0) for automatic.\n"
    "Refines the grid on whatever cube the plot uses -- Auto-fit or Manual.\n"
    "Handy for close-approach/flyby plots far below the default AU grid.\n"
    "Examples (AU spacing -> km):\n"
    "* 0.01 AU   ~ 1,495,979 km\n"
    "* 0.001 AU  ~ 149,598 km\n"
    "* 0.0001 AU ~ 14,960 km\n"
    "* 0.00005 AU ~ 7,480 km\n"
    "* 0.00002 AU ~ 2,992 km")

# Create a frame for the center object selection
center_frame = tk.LabelFrame(controls_frame, text="Select Center Object for Your Plot")
center_frame.pack(pady=(5, 5), fill='x')

center_object_var = tk.StringVar(value='Sun')


# =============================================================================
# DYNAMIC CENTER DROPDOWN - Updates based on selected objects
# =============================================================================
# Instead of a fixed list of all possible centers, the dropdown shows:
#   1. Sun (always first, always available as default)
#   2. Selected objects that CAN be centers (in object list order)
# This makes finding the right center much easier!

# Set True only inside reset_all_selections() while the object vars are cleared,
# so the per-object 'write' trace does not rebuild the dropdown once per object.
# reset_all_selections() does one explicit rebuild afterward.
_reset_in_progress = False

def update_center_dropdown(*args):
    """
    Update the center dropdown to show only Sun + selected centerable objects.
    Called whenever any object checkbox changes state.
    """
    if _reset_in_progress:
        return
    # Get currently selected objects that can be centers

    # Also include the current center (it may be shadowed/unchecked but should stay in dropdown)
    selected_centerable = []
    current_center = center_object_var.get()
    
    for obj in objects:
        obj_name = obj['name']
        
        # Check if object is selected OR if it's the current center (shadowed)
        is_selected = obj.get('var') and obj['var'].get() == 1
        is_current_center = (obj_name == current_center)
        
        if is_selected or is_current_center:
            # Check if it can be a center (solar system object)
            if can_be_horizons_center(obj):
                if obj_name not in selected_centerable:
                    selected_centerable.append(obj_name)
            # Also check for exoplanet host stars
            elif obj.get('object_type') in ['exo_host_star', 'exo_barycenter']:
                if obj_name not in selected_centerable:
                    selected_centerable.append(obj_name)
    
    # Build new options: Sun first, then selected objects in checkbox creation order
    ordered_centers = []
    for name in checkbox_creation_order:
        if name in selected_centerable:
            ordered_centers.append(name)
    # Add any barycenters that aren't in checkbox_creation_order (auto-added ones)
    for name in selected_centerable:
        if name not in ordered_centers:
            ordered_centers.append(name)
    
    # 'Sun' is prepended unconditionally; it also qualifies as a centerable
    # object and is the default center, so it can land in ordered_centers too.
    # Filter it out here so it is not listed twice.
    # FIXED: double 'Sun' in the center-object dropdown (every selection).
    new_options = ['Sun'] + [name for name in ordered_centers if name != 'Sun']
    # 'Pluto', when it is offered here, stays (L-558, Pluto's fold, ruling
    # 13, Tony's "A, keep Pluto", Dec 7, 2026), for Pluto's shells and New
    # Horizons' flyby; centred on it, the moons' orbits are drawn as seen
    # from Pluto's centre (Tony's look, Dec 7), their true shape in the
    # 'Pluto-Charon Barycenter' view.

    # Update the dropdown values
    center_menu['values'] = new_options
    
    # If current selection is no longer valid, revert to Sun
    if current_center not in new_options:
        center_object_var.set('Sun')
        print(f"[CENTER MENU] '{current_center}' deselected, reverting to Sun", flush=True)
    
    # Debug output (can be removed later)
    if len(selected_centerable) > 0:
        print(f"[CENTER MENU] Dynamic centers: Sun + {selected_centerable}", flush=True)

# Create the center dropdown with initial value of just Sun
# It will be populated dynamically as objects are selected
center_menu = ttk.Combobox(center_frame, textvariable=center_object_var, 
                          values=['Sun'], width=25)

center_menu.pack(padx=10, pady=5, anchor='w')
CreateToolTip(center_menu, "Select the center object. Only shows Sun + currently selected objects that can be centers.")

# L-547: for a center JPL serves only between two dates, the dates, as soon as
# it is picked. Empty for every other center.
center_dates_label = tk.Label(center_frame, text='', fg='red', bg=PANEL_BG,
                              wraplength=300, justify='left', anchor='w')
center_dates_label.pack(padx=10, anchor='w')

# Add trace to all object variables to update center dropdown when selection changes
# This is done after all checkboxes are created, so we do it via the objects list
def setup_center_dropdown_traces():
    """Add traces to all object IntVars to update center dropdown on selection change."""
    trace_count = 0
    for obj in objects:
        if obj.get('var'):
            obj['var'].trace_add('write', update_center_dropdown)
            trace_count += 1
    print(f"[CENTER MENU] Added traces to {trace_count} object variables", flush=True)

# Call setup after a brief delay to ensure all widgets are created
# Using after() ensures the main loop is running
root.after(100, setup_center_dropdown_traces)

print(f"[CENTER MENU] Dynamic center dropdown initialized (starts with Sun only)", flush=True)

def on_center_change(*args):
    """Update frame title and status when the center object is changed.

    Previously this function also shadowed the center body's checkbox
    (set its var to 0) to prevent a perceived duplicate legend entry.
    The shadow had three problems:
      (a) it hid the user's plotting intent -- the box they checked
          went to 0 with no warning,
      (b) it suppressed the body's full hover text. The position-fetch
          loop near line 4263 skips bodies with var=0, so the shadowed
          center never got into the positions dict, and add_celestial_object
          never ran for it. The center body lost its rich hover marker
          and was left with the truncated "(center body)" line or, when
          shells were rendered, nothing at all,
      (c) it didn't prevent the only real duplicate, which is between
          the no-shells center marker block (~lines 4558-4617) and the
          add_celestial_object call in the main render loop. That
          duplicate survives when the user checks Sun + selects Sun as
          center, because Sun was exempt from the shadow logic.
    Removed in D3.1 follow-through (May 2026, Anthropic's Claude Opus 4.7).
    """
    center_object = center_object_var.get()

    # Just update the frame title, don't fetch any data
    orbit_path_frame.config(text=f"Standard Orbit Path Fetching Controls for JSON Cache (Center: {center_object})")

    # L-547: the dates JPL can center on it, where it has only some
    center_dates_label.config(text=center_dates_words(
        next((obj for obj in objects if obj['name'] == center_object), {})))

    # Update status to show current center
    update_status_display(f"Center changed to: {center_object}", 'info')

    # DO NOT call update_orbit_paths or update_orbit_paths_incrementally here!
    # Data will be fetched when actually plotting with selected objects

# Bind the center_object_var to the on_center_change function
center_object_var.trace_add("write", on_center_change)

show_apsidal_markers_var = tk.IntVar(value=1)  # Default to NOT showing markers (avoid clutter)

show_closest_approach_var = tk.IntVar(value=1)  # Default to NOT showing closest approach markers

# Create a LabelFrame for the apsidal checkbox (matches the style of interval_frame)
apsidal_frame = tk.LabelFrame(controls_frame, text="Orbital Markers")
apsidal_frame.pack(fill='x', pady=(5, 5))

# Now create the checkbox inside this frame
apsidal_checkbox = tk.Checkbutton(
    apsidal_frame,
    text="Show apsidal markers (perihelion/aphelion)",
    variable=show_apsidal_markers_var,
#    font=('Arial', 10)
)
apsidal_checkbox.pack(anchor='w', padx=10, pady=5)

# Add tooltip for apsidal markers
CreateToolTip(apsidal_checkbox,
    "APSIDAL MARKERS (for objects orbiting the center)\n\n"
    "Shows perihelion/aphelion (or perigee/apogee, perijove/apojove, etc.)\n"
    "calculated from orbital elements.\n\n"
    "- Uses proper terminology for each central body\n"
    "- Independent of plot date range\n"
    "- Shows true orbital apsides whenever they occur\n"
    "- Best for: Planets, moons, satellites in bound orbits\n\n"
    "Two types:\n"
    "  Keplerian: Calculated from Keplerian elements (geometric)\n"
    "  Actual: From JPL ephemeris with perturbations (when available)")

# Add closest approach marker checkbox
closest_approach_checkbox = tk.Checkbutton(
    apsidal_frame,
    text="Show closest plotted point markers (any object)",
    variable=show_closest_approach_var,
#    font=('Arial', 10)
)
closest_approach_checkbox.pack(anchor='w', padx=10, pady=5)

# Add tooltip for closest approach markers
CreateToolTip(closest_approach_checkbox,
    "CLOSEST APPROACH MARKERS (for flybys and encounters)\n\n"
    "Shows the minimum distance point within the plotted trajectory.\n\n"
    "- Uses proper terminology for each central body\n"
    "- Based on actual JPL ephemeris positions\n"
    "- NOTE: LIMITED TO PLOTTED DATE RANGE\n"
    "- Updates automatically as JPL refines orbits\n\n"
    "Best for:\n"
    "  - Comets/asteroids passing near planets\n"
    "  - Spacecraft encounters and flybys\n"
    "  - Near-Earth object tracking\n\n"
    "Note: For bound orbits (planets, moons), use apsidal markers instead\n"
    "as they find true perihelion/aphelion independent of date range.")

# Create a frame for the display resolution settings
interval_frame = tk.LabelFrame(controls_frame, text="Display Resolution (10-100 points recommended)")
interval_frame.pack(pady=(5, 5), fill='x')
CreateToolTip(interval_frame, 
    "DISPLAY RESOLUTION - Number of points to fetch and display\n\n"
    "These settings control trajectory detail level:\n"
    "- Higher numbers = smoother curves but slower rendering\n"
    "- Lower numbers = faster rendering but angular orbits\n\n"
    "RECOMMENDED RANGE: 10-100 points\n"
    "- Default: 50 points (good balance)\n"
    "- Minimum: 10 points (fast, coarse)\n"
    "- Maximum: 100 points (detailed, slower)\n\n"
    "OBJECT TYPES:\n"
    "- Orbital: Planets, dwarf planets, TNOs\n"
    "- Trajectory: Missions, comets, interstellar objects\n"
    "- Satellite: Moons orbiting the center body\n\n"
    "NOTE: Trajectory objects now use a TWO-LAYER system:\n"
    "- Full Mission layer (dotted) shows complete trajectory\n"
    "- Plotted Period layer (solid) shows viewed dates in detail"
)

# Orbital objects (planets, dwarf planets, TNOs)
orbital_interval_label = tk.Label(interval_frame, text="Orbital objects (10-100):")
orbital_interval_label.grid(row=0, column=0, padx=(5, 5), pady=(2, 2), sticky='w')
orbital_points_entry = tk.Entry(interval_frame, width=5)  # Renamed from planet_interval_entry
orbital_points_entry.grid(row=0, column=1, padx=(0, 5), pady=(2, 2), sticky='w')
orbital_points_entry.insert(0, '50')  # Default value
CreateToolTip(orbital_interval_label, 
    "Points to fetch for planets, dwarf planets, and TNOs.\n"
    "Higher value = more points = smoother orbit curves.\n"
    "Recommended: 50 for normal use, up to 100 for detailed views.")

# Trajectory objects (combines comets, asteroids, missions, interstellar)
trajectory_interval_label = tk.Label(interval_frame, text="Trajectory objects (10-100):")
trajectory_interval_label.grid(row=2, column=0, padx=(5, 5), pady=(5, 2), sticky='w')
trajectory_points_entry = tk.Entry(interval_frame, width=5)  # This replaces both comet and mission entries
trajectory_points_entry.grid(row=2, column=1, padx=(0, 5), pady=(5, 2), sticky='w')
trajectory_points_entry.insert(0, '50')  # Default value
CreateToolTip(trajectory_interval_label, 
    "Points to fetch for missions, comets, and interstellar objects.\n\n"
    "TWO-LAYER SYSTEM:\n"
    "- Full Mission layer uses these points spread across entire trajectory\n"
    "- Plotted Period layer uses these points for just the viewed dates\n"
    "This gives you both context AND fine detail automatically.")

# Satellite settings remain the same but with clearer labels
satellite_days_label = tk.Label(interval_frame, text="Satellite cache span (days):")
satellite_days_label.grid(row=3, column=0, padx=(5, 5), pady=(2, 2), sticky='w')
satellite_days_entry = tk.Entry(interval_frame, width=5)  # Renamed from sat_days_entry
satellite_days_entry.grid(row=3, column=1, padx=(0, 5), pady=(2, 2), sticky='w')
satellite_days_entry.insert(0, '50')  # Default value
CreateToolTip(satellite_days_label, 
    "CACHE SETTINGS - Days of satellite orbit data to store in cache\n\n"
    "This controls how much satellite trajectory data is fetched and cached:\n"
    "- Recommended: 30-90 days for good coverage\n"
    "- Longer spans = more complete orbits in cache\n"
    "- Does NOT affect display range (use 'Days to Plot' for that)\n\n"
    "Example: Set to 50 to cache ~2 lunar orbits worth of data")

satellite_points_label = tk.Label(interval_frame, text="Satellite objects (10-100):")
satellite_points_label.grid(row=4, column=0, padx=(5, 5), pady=(2, 5), sticky='w')
satellite_points_entry = tk.Entry(interval_frame, width=5)  # Renamed from sat_period_entry
satellite_points_entry.grid(row=4, column=1, padx=(0, 5), pady=(2, 5), sticky='w')
satellite_points_entry.insert(0, '50')  # Default value (changed from '1' to match divisor pattern)
CreateToolTip(satellite_points_label, 
    "Points to fetch for moons orbiting the center body.\n"
    "Higher value = more points = smoother orbit curves.\n"
    "Recommended: 50 for normal use, up to 100 for detailed views.")

# Create a frame for animation settings
animation_frame = tk.LabelFrame(controls_frame, text="Animation Settings")
animation_frame.pack(pady=(5, 5), fill='x')

#num_frames_label = tk.Label(animation_frame, text="Enter Hours, Days, Weeks, Months or Years to Animate starting with \"Now\":")
num_frames_label = tk.Label(animation_frame, text="Enter Hours, Days, Weeks, Months or Years to Animate starting with \"Now\":", wraplength=350, justify='left')
num_frames_label.pack(padx=10, pady=(5, 2), anchor='w')
num_frames_entry = tk.Entry(animation_frame, width=5)
num_frames_entry.pack(padx=10, pady=(2, 5), anchor='w')
num_frames_entry.insert(0, '29')  # Default number of frames
CreateToolTip(num_frames_entry, "Do not exceed 130 to avoid timing out JPL Horizons' data fetch.")

# (Phase 4, ADDENDUM decision 2) Per-frame elements group: one labeled home
# for the opt-in toggles the engine consumes, so Feature N+1 lands here
# instead of accreting loose checkboxes. Comet tails moved in unchanged
# (same variable name, same default); magnetospheres and camera tracking
# are new.
perframe_frame = tk.LabelFrame(animation_frame,
                               text="Per-frame elements (rebuild each frame)")
perframe_frame.pack(padx=10, pady=(0, 5), fill='x')

# (21/51 Phase 3 Session C) Opt-in: rebuild comet tails each animation frame.
# Default OFF per the O1 decision (frame-1 freeze acceptable; multi-frame is
# opt-in, not default). MAPS is excluded from per-frame mode regardless.
animate_comet_tails_var = tk.IntVar(value=0)
animate_comet_tails_check = tk.Checkbutton(
    perframe_frame,
    text="Animate comet tails",
    variable=animate_comet_tails_var)
animate_comet_tails_check.pack(padx=10, pady=(2, 0), anchor='w')
CreateToolTip(animate_comet_tails_check,
              "When checked, comet nucleus/coma/tails are rebuilt at each "
              "animation frame so the tail swings anti-sunward as the comet "
              "moves (e.g. through perihelion). Adds roughly the comet's "
              "trace payload per frame to the saved HTML. Off: tails are "
              "drawn once at the first frame (smaller files). MAPS uses "
              "first-frame mode regardless (date-gated disintegration).")

# (Phase 4) Opt-in: rebuild magnetospheres each animation frame. Default OFF
# (file size); coordinates are rounded to ~15 km at the engine chokepoint,
# which roughly halves the per-frame payload (measured June 2026).
animate_magnetospheres_var = tk.IntVar(value=0)
animate_magnetospheres_check = tk.Checkbutton(
    perframe_frame,
    text="Animate magnetospheres",
    variable=animate_magnetospheres_var)
animate_magnetospheres_check.pack(padx=10, pady=(2, 0), anchor='w')
CreateToolTip(animate_magnetospheres_check,
              "When checked, magnetospheres (with their bow shocks and "
              "radiation belts) are rebuilt at each animation frame so the "
              "magnetotail swings to stay anti-sunward as the body orbits "
              "the Sun -- orientations that respond to the Sun, not just "
              "positions. Applies to any body whose magnetosphere checkbox "
              "is on (center or not). Adds roughly 40-80 KB per frame per "
              "body. Off: the center body's magnetosphere renders frozen "
              "at its frame-1 orientation; non-center magnetospheres are "
              "not rendered in animations.")

# (Phase 4) Camera tracking: per-frame scene ranges centered on the tracked
# body. The view window translates with the body while the camera stays
# free -- the user can still orbit during playback, because range-tracking
# (the same mechanism as the Fly To buttons) does not touch the camera eye.
track_camera_var = tk.StringVar(value='None (free camera)')
track_camera_label = tk.Label(perframe_frame,
                              text="Camera: track body across frames:")
track_camera_label.pack(padx=10, pady=(4, 0), anchor='w')
track_camera_combo = ttk.Combobox(
    perframe_frame, textvariable=track_camera_var, width=28,
    values=['None (free camera)'] + [o['name'] for o in objects])
track_camera_combo.pack(padx=10, pady=(0, 4), anchor='w')
CreateToolTip(track_camera_combo,
              "Follow a body through its orbit: each animation frame "
              "re-centers the view window on the body (like pressing its "
              "Fly To button every frame). When the body's shells are "
              "checked, the window is sized to frame the magnetosphere. "
              "You can still rotate the view with the mouse during "
              "playback. 'None' leaves the view fixed (current behavior).")

"""
# Create a new frame for orbit path fetching controls
orbit_path_frame = tk.LabelFrame(controls_frame, text="Orbit Path Fetching Controls")
orbit_path_frame.pack(pady=(5, 5), fill='x')
"""

# Create a frame for the display resolution settings
orbit_path_frame = tk.LabelFrame(controls_frame, text="Display Resolution Settings")
orbit_path_frame.pack(pady=(5, 5), fill='x')
CreateToolTip(orbit_path_frame,
    "DISPLAY RESOLUTION - Controls number of points fetched and displayed\n\n"
    "These settings determine trajectory detail level:\n"
    "- Higher values = smoother curves but slower rendering\n"
    "- Lower values = faster but less detail\n\n"
    "RECOMMENDED RANGE: 10-100 points\n"
    "- Default: 51 points (good balance)\n"
    "- Minimum: 10 points (fast, coarse)\n"
    "- Maximum: 100 points (detailed, slower)\n\n"
    "NOTE: For trajectory objects (missions, comets), the system\n"
    "automatically creates TWO layers:\n"
    "- Full Mission: dotted line showing complete trajectory\n"
    "- Plotted Period: solid line with fine detail for viewed dates\n\n"
    "This provides both context and detail without manual tuning."
)

# After orbit_path_frame, where you want to position the status frame:
status_frame = tk.LabelFrame(controls_frame, text="Data Fetching Status and Output Messages", padx=10, pady=10, bg=PANEL_BG, fg='black')
status_frame.pack(pady=(5, 5), fill='x')

# NOW create the output_label inside the status_frame
output_label = tk.Label(
    status_frame,
    text="Will fetch live data from NASA's Jet Propulsion Laboratory at Caltech. Please be patient ...",
    fg='red',
    bg=PANEL_BG,  # Match the background of the LabelFrame
    wraplength=300,  # Increased wraplength for better readability
    justify='left',
    anchor='w'
)
output_label.pack()

# Create a Progress Bar inside the status_frame
progress_bar = ttk.Progressbar(status_frame, orient='horizontal', mode='indeterminate', length=300)
progress_bar.pack(pady=(5, 0))

# If status_display was already created earlier, recreate it in the frame
status_display.destroy()  # Remove the old label

# Create a NEW label in the status_frame
status_display = tk.Label(
    status_frame, 
    text="Data Fetching Status", 
#    font=("Arial", 10), 
    bg=PANEL_BG, 
    fg='green'
)
status_display.pack(anchor='w', padx=5, pady=5)

# =============================================================================
# DEPRECATED: Special Fetch Mode and Interval Settings
# The two-layer trajectory system provides automatic detail resolution,
# making manual interval control unnecessary. Commented out Dec 2024.
# =============================================================================
# Add special fetch checkbox INSIDE the orbit_path_frame at the top
special_fetch_var = tk.IntVar(value=0)  # Keep variable but always disabled
# special_fetch_check = tk.Checkbutton(
#     orbit_path_frame,  # Now inside the frame
#     text="Use updated intervals below to fetch data (will not be cached):",
#     variable=special_fetch_var,
#     command=toggle_special_fetch_mode,
#     font=("Arial", 9, 
#     #      "bold"
#           ),
# #    fg='darkblue',
#     wraplength=350
# )
# special_fetch_check.grid(row=0, column=0, columnspan=2, padx=5, pady=(5, 5), sticky='w')
# CreateToolTip(special_fetch_check,
#     "SPECIAL FETCH MODE - For temporary custom data needs\n\n"
#     "When checked:\n"
#     "- Uses the intervals below instead of standard cached data\n"
#     "- Perfect for testing different resolutions\n"
#     "- Data is NOT saved to permanent cache\n"
#     "- Useful for detailed analysis of specific time periods\n\n"
#     "WHEN TO USE:\n"
#     "- Studying satellite orbits with precession\n"
#     "- Analyzing spacecraft encounters needing fine detail\n"
#     "- Investigating comet behavior near perihelion\n"
#     "- Testing optimal intervals before updating main cache\n\n"
#     "EXAMPLES:\n"
#     "- Phobos with '15m' intervals to see orbital precession\n"
#     "- Parker Solar Probe with '1h' during close approach\n"
#     "- Comet with '30m' intervals during outburst\n\n"
#     "NOTE: Uncheck between uses to clear temporary cache"
# )

# Add a separator line after the checkbox
#ttk.Separator(orbit_path_frame, orient='horizontal').grid(
#    row=1, column=0, columnspan=2, sticky='ew', padx=5, pady=(0, 5)
#)

# DEPRECATED: Interval entries - no longer needed with two-layer trajectory system
# Default interval for orbital objects (row 2)
# default_interval_label = tk.Label(orbit_path_frame, text="Orbital objects interval (planets, asteroids, TNOs):")
# default_interval_label.grid(row=1, column=0, padx=(5, 5), pady=(2, 2), sticky='w')
default_interval_entry = tk.Entry(orbit_path_frame, width=5)  # Keep for code compatibility
# default_interval_entry.grid(row=1, column=1, padx=(0, 5), pady=(2, 2), sticky='w')
default_interval_entry.insert(0, '1d')
# CreateToolTip(default_interval_label, 
#     "Interval for fetching orbital objects (planets, asteroids, TNOs).\n"
#     "Examples: '1d' = daily, '12h' = twice daily, '6h' = 4x daily")

# Trajectory interval (row 3)
# trajectory_interval_label = tk.Label(orbit_path_frame, text="Trajectory objects interval (missions, comets, interstellar):")
# trajectory_interval_label.grid(row=2, column=0, padx=(5, 5), pady=(2, 2), sticky='w')
trajectory_interval_entry = tk.Entry(orbit_path_frame, width=5)  # Keep for code compatibility
# trajectory_interval_entry.grid(row=2, column=1, padx=(0, 5), pady=(2, 2), sticky='w')
trajectory_interval_entry.insert(0, '6h')
# CreateToolTip(trajectory_interval_label,
#     "Interval for time-bounded trajectories.\n"
#     "Includes spacecraft missions, comets during apparitions,\n"
#     "and interstellar objects passing through.")

# Satellite interval (row 4)
# satellite_interval_label = tk.Label(orbit_path_frame, text="Satellite objects interval (moons):")
# satellite_interval_label.grid(row=3, column=0, padx=(5, 5), pady=(2, 2), sticky='w')
satellite_interval_entry = tk.Entry(orbit_path_frame, width=5)  # Keep for code compatibility
# satellite_interval_entry.grid(row=3, column=1, padx=(0, 5), pady=(2, 5), sticky='w')
satellite_interval_entry.insert(0, '1h')
# CreateToolTip(satellite_interval_label,
#     "Interval for moon orbits around planets.\n"
#     "Very fine resolution needed for fast-moving moons.")
# =============================================================================
# END DEPRECATED SECTION
# =============================================================================

# Paloma's Birthday button and its animation
paloma_buttons_frame = tk.Frame(controls_frame)
paloma_buttons_frame.pack(pady=(5, 0), fill='x')

# "Single Time Plot" Button 
plot_button = tk.Button(
    paloma_buttons_frame, 
    text="Plot Entered Date", 
    command=plot_objects, 
    width=BUTTON_WIDTH, 
    font=BUTTON_FONT, 
    bg=PANEL_BG, 
    fg='blue'
)
plot_button.pack(side='left', padx=(0, 5), pady=(5, 0))
CreateToolTip(plot_button, "Plot the positions of selected objects on the selected date.")

# Social Media Export button
social_export_button = tk.Button(
    paloma_buttons_frame,
    text="Social View",
    command=export_social_view,
    width=BUTTON_WIDTH,
    font=BUTTON_FONT,
    bg=PANEL_BG,
    fg='blue'
)
social_export_button.pack(side='left', padx=(0, 5), pady=(5, 0))
CreateToolTip(social_export_button,
    "SOCIAL MEDIA VIEW\n\n"
    "Export the last plotted figure as a 9:16 portrait HTML\n"
    "optimized for screen recording Instagram Reels and\n"
    "YouTube Shorts.\n\n"
    "- Opens a trace selection dialog\n"
    "- Bottom panel displays full hovertext\n"
    "- Hover or click objects to update the panel\n\n"
    "Requires: Plot first, then export.")

#paloma_birthday_button = tk.Button(
#    paloma_buttons_frame, 
#    text="Paloma's Birthday", 
#    command=set_palomas_birthday, 
#    bg='pink', 
#    fg='blue',
#    width=BUTTON_WIDTH,      # Set uniform width
#    font=BUTTON_FONT         # Set uniform font   
#)
# Pack the button to the left with right padding
#paloma_birthday_button.pack(side='left', padx=(0, 5), pady=(5, 0))
#CreateToolTip(
#    paloma_birthday_button, 
#    "Set the date to Paloma's Birthday (2005-02-04)"
#)

#animate_paloma_button = tk.Button(
#    paloma_buttons_frame, 
#    text="Animate", 
#    command=animate_palomas_birthday, 
#    bg='pink', 
#    fg='blue',
#    width=BUTTON_WIDTH,      # Set uniform width
#    font=BUTTON_FONT         # Set uniform font
#)
# Pack the button to the left with left padding
#animate_paloma_button.pack(side='left', padx=(0, 5), pady=(5, 0))
#CreateToolTip(
#    animate_paloma_button, 
#    "Animate from Paloma's Birthday over years."
#)

# Advance Buttons
advance_buttons_frame = tk.Frame(controls_frame)
advance_buttons_frame.pack(pady=(5, 0), fill='x')

# "Animate Minutes" button
animate_minute_button = tk.Button(
    advance_buttons_frame, 
    text="Animate Minutes", 
#    command=lambda: animate_objects(timedelta(minutes=1), "Minute"),
    command=animate_one_minute,
    width=BUTTON_WIDTH, 
    font=BUTTON_FONT, 
    bg=PANEL_BG, 
    fg='blue'
)
animate_minute_button.grid(row=0, column=0, padx=(0, 5), pady=(5, 0))
CreateToolTip(animate_minute_button, "Animate the motion over minutes. Shows position every minute using the minutes entry field.")

# "Animate Hours" button
animate_hour_button = tk.Button(
    advance_buttons_frame, 
    text="Animate Hours", 
#    command=lambda: animate_objects(timedelta(hours=1), "Hour"),
    command=animate_one_hour,
    width=BUTTON_WIDTH, 
    font=BUTTON_FONT, 
    bg=PANEL_BG, 
    fg='blue'
)
animate_hour_button.grid(row=0, column=1, padx=(0, 5), pady=(5, 0))
CreateToolTip(animate_hour_button, "Animate the motion over hours. Shows position every hour.")

# First Row of Animate Buttons: "Animate Days" and "Animate Weeks"
animate_day_button = tk.Button(advance_buttons_frame, text="Animate Days", command=animate_one_day, width=BUTTON_WIDTH, font=BUTTON_FONT, bg=PANEL_BG, fg='blue')
animate_day_button.grid(row=1, column=0, padx=(0, 5), pady=(5, 0))
CreateToolTip(animate_day_button, "Animate the motion over days. This may take a while due to the large number of positions fetched.")

animate_week_button = tk.Button(advance_buttons_frame, text="Animate Weeks", command=animate_one_week, width=BUTTON_WIDTH, font=BUTTON_FONT, bg=PANEL_BG, fg='blue')
animate_week_button.grid(row=1, column=1, padx=(5, 0), pady=(5, 0))
CreateToolTip(animate_week_button, "Animate the motion over weeks. This may take a while due to the large number of positions fetched.")

# Second Row of Animate Buttons: "Animate Months" and "Animate Years"
animate_month_button = tk.Button(advance_buttons_frame, text="Animate Months", command=animate_one_month, width=BUTTON_WIDTH, font=BUTTON_FONT, bg=PANEL_BG, fg='blue')
animate_month_button.grid(row=2, column=0, padx=(0, 5), pady=(5, 0))
CreateToolTip(animate_month_button, "Animate the motion over months. This may take a while due to the large number of positions fetched.")

animate_year_button = tk.Button(advance_buttons_frame, text="Animate Years", command=animate_one_year, width=BUTTON_WIDTH, font=BUTTON_FONT, bg=PANEL_BG, fg='blue')
animate_year_button.grid(row=2, column=1, padx=(5, 0), pady=(5, 0))
CreateToolTip(animate_year_button, "Animate the motion over years. This may take a while due to the large number of positions fetched.")

# Integration code for orbital parameter visualization in Paloma's Orrery

def open_orbital_param_visualization():
    """
    Opens the orbital parameter visualization window by calling the
    dedicated function in orbital_param_viz.py.
    """
    # Access global variables
    global date_entry, center_object_var, objects
    
    # Collect current positions from the latest data
    current_positions = {}
    
    # Get the current date being displayed
    current_date = None
    try:
#        current_date = datetime.strptime(date_entry.get(), '%Y-%m-%d')
        current_date = get_date_from_gui()
    except:
        current_date = utc_now()
    
    # Get the current center object
    center = center_object_var.get() if center_object_var else 'Sun'
    center_id = None
    
    # Find center object ID
    for obj in objects:
        if obj['name'] == center:
            center_id = obj['id']
            break
    
    if center_id is None:
        center_id = 0  # Sun
    
    print(f"Fetching positions for orbital parameter visualization...", flush=True)
    print(f"  Date: {current_date.strftime('%Y-%m-%d')}", flush=True)
    print(f"  Center: {center} (ID: {center_id})", flush=True)
    
    # Debug: Show all objects and their selection status
    print(f"  Total objects: {len(objects)}", flush=True)
    selected_count = 0
    
    for obj in objects:
        is_selected = obj['var'].get() == 1
        if is_selected:
            selected_count += 1
            print(f"  Selected: {obj['name']} (ID: {obj['id']}, type: {obj.get('id_type', 'None')})", flush=True)
            
            if obj['name'] != center:  # Don't fetch position for center object
                try:
                    # Use fetch_trajectory to get just one position
                    dates_list = [current_date.strftime('%Y-%m-%d')]
                    print(f"    Fetching trajectory for dates: {dates_list}", flush=True)
                    
                    trajectory = fetch_trajectory(
                        obj['id'], 
                        dates_list,
                        center_id=center_id,
                        id_type=obj.get('id_type', None)
                    )
                    
                    print(f"    Trajectory result: {trajectory}", flush=True)
                    
                    if trajectory and len(trajectory) > 0 and trajectory[0] is not None:
                        position = trajectory[0]
                        if 'x' in position:
                            current_positions[obj['name']] = position
                            print(f"    Success: {obj['name']}: ({position['x']:.3f}, {position['y']:.3f}, {position['z']:.3f})", flush=True)
                        else:
                            print(f"    No position data in trajectory for {obj['name']}", flush=True)
                    else:
                        print(f"    Empty trajectory for {obj['name']}", flush=True)
                except Exception as e:
                    print(f"    Error fetching position for {obj['name']}: {e}", flush=True)
                    import traceback
                    traceback.print_exc()
    
    print(f"  Total selected objects: {selected_count}", flush=True)
    print(f"Passing {len(current_positions)} object positions to orbital viz", flush=True)
    
    # Call the visualization window with current positions
    create_orbital_viz_window(root, objects, planetary_params, parent_planets,
                            current_positions=current_positions,
                            current_date=current_date)


#def open_star_visualization():
#    """Inform user about standalone Star Visualization executable."""
#    message = """Star Visualization is available as a separate executable.

#Please run 'star_visualization.exe' from the same folder as this application.

#The Star Visualization provides:
#- 2D and 3D stellar neighborhood plots
#- HR diagrams by distance or magnitude
#- Star search and property lookup
#- Data for 123,000+ stars"""
    
#    messagebox.showinfo("Star Visualization", message)

# Add Orbital Parameter Visualization button
orbital_viz_button = tk.Button(
    advance_buttons_frame,
    text="Orbital Parameter Visualization",
    command=open_orbital_param_visualization,
    width=BUTTON_WIDTH*2 + 5,  # Make it span two columns
    font=BUTTON_FONT,
    bg='cyan', 
    fg='black'
)
orbital_viz_button.grid(row=3, column=0, columnspan=2, padx=(0, 0), pady=(5, 0))
CreateToolTip(orbital_viz_button, "Open an interactive visualization of orbital parameter transformations.")

# Right column - Dashboard (imported from palomas_orrery_dashboard.py)
note_frame = tk.Frame(main_paned, bg=PANEL_BG)

dashboard_panel = PalomasOrreryDashboardFrame(note_frame, status_position="bottom")
dashboard_panel.pack(expand=True, fill='both')

# ============================================================================
# ADD PANES TO PANEDWINDOW AND RESTORE SASH POSITIONS
# ============================================================================

main_paned.add(input_frame, minsize=300, sticky='nsew')
main_paned.add(controls_container, minsize=350, sticky='nsew')
main_paned.add(note_frame, minsize=250, sticky='nsew')

def restore_sash_positions():
    try:
        positions = None
        if saved_config and saved_config.get('platform') == platform.system():
            positions = saved_config.get('sash_positions')
        if positions and len(positions) >= 2:
            main_paned.sash_place(0, positions[0], 0)
            main_paned.sash_place(1, positions[1], 0)
            print(f"Restored sash positions: {positions}", flush=True)
        else:
            main_paned.sash_place(0, DEFAULT_SASH[0], 0)
            main_paned.sash_place(1, DEFAULT_SASH[1], 0)
            print(f"Using default sash positions: {DEFAULT_SASH}", flush=True)
    except Exception as e:
        print(f"Note: Could not restore sash positions: {e}", flush=True)

root.after(100, restore_sash_positions)

# ============================================================================

# Run the Tkinter main loop. Continues until the window is closed. There can be nothing written after this or the program will exit immediately.
root.mainloop()
