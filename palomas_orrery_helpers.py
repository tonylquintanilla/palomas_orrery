"""
palomas_orrery_helpers.py - Support functions extracted from the main orrery monolith.

Trajectory fetching, orbit path backup/restore, URL button construction,
camera presets, Planet 9 analytical position calculation, and the _info
string imports for shell tooltip text. Originally created to reduce
palomas_orrery.py file size.

Key functions:
    fetch_trajectory() - Multi-segment Horizons trajectory fetch
    add_url_buttons() - Plotly updatemenus for JPL/NASA links
    get_default_camera() - Standard camera position dict

Role: utility
Domain: orrery

Module updated: April 2026 with Anthropic's Claude Opus 4.6
Module updated: October 12, 2026 with Anthropic's Claude Opus 5.5 (L-401,
build 1: fetch_trajectory marks a frame it interpolated, or copied from
another date, 'not_fetched_for_date', so the body hover states no
accuracy for it.)
Module updated: October 20, 2026 with Anthropic's Claude Opus 5.5 (L-410:
the two corona spheres' tooltip strings are no longer imported.)
Module updated: November 4, 2026 with Anthropic's Claude Opus 5.5 (L-512,
slice a, part A1): fetch_trajectory, and fetch_orbit_path (the special fetch), asks JPL fresh, cache=HORIZONS_CACHE from
utc_clock, so astroquery never answers it from the copy it keeps on
disk for a week.)
Module updated: November 4, 2026, evening, with Anthropic's Claude Opus
5.5 (L-512, slice a, part A2): fetch_trajectory fills an optional report
dict with what JPL answered -- found, unknown, ambiguous, unreachable,
other or not_asked (jpl_outcome.py) -- so a caller can tell "no such body"
from "JPL unreachable". Successful results and date padding unchanged.)
Module updated: December 10, 2026 with Anthropic's Claude Opus 5.5 (L-582:
fetch_trajectory leaves a date empty when JPL's x, y and z there are not
a position (jpl_outcome.not_a_position; JPL's Parker file of Dec 8 gave
0, 0, 0 around the Sun), and never fills it, nor fills another date
across it, from its neighbours; with no position at all its report says
no_position, so nothing is drawn in JPL's place.)
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    Half 1b: the giants' surface key is one_bar_level, Tony's word of
    Dec 16; it imports <giant>_one_bar_level_info.)
"""
#Paloma's Orrery - Solar System Visualization Tool

# Import necessary libraries
from astroquery.jplhorizons import Horizons
from utc_clock import HORIZONS_CACHE                        # L-512: JPL asked fresh
from jpl_outcome import (tell, outcome_of_exception, SAYS,  # L-512 A2: what JPL answered
                         FOUND, OTHER, NOT_ASKED, UNKNOWN, AMBIGUOUS, UNREACHABLE,
                         NO_POSITION, not_a_position, own_centre,   # L-582
                         no_position_line)
import numpy as np
from datetime import datetime, timedelta
import calendar
import plotly.graph_objs as go
import webbrowser
import os
import warnings
# from astropy.utils.exceptions import ErfaWarning
# ErfaWarning - for suppressing astronomy library warnings about "dubious" dates.
# Import path has changed across versions (astropy -> erfa -> erfa.core).
try:
    from erfa.core import ErfaWarning
except ImportError:
    from erfa import ErfaWarning

from astropy.time import Time
import traceback
import threading
import time  # Used here for simulation purposes
import subprocess
import sys
import math
import json
import orbit_data_manager
import shutil

from idealized_orbits import plot_idealized_orbits, planetary_params, parent_planets, planet_tilts, rotate_points 
from formatting_utils import format_maybe_float, format_km_float
from planet_visualization import (
    create_celestial_body_visualization,
    create_planet_shell_traces,
    create_sun_visualization,

    mercury_inner_core_info,
    mercury_outer_core_info,
    mercury_mantle_info,
    mercury_crust_info,
    mercury_atmosphere_info,
    mercury_sodium_tail_info,
    mercury_magnetosphere_info,
    mercury_hill_sphere_info,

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
    earth_magnetosphere_info,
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
    gravitational_influence_info,
    solar_wind_info,
    termination_shock_info,
    chromosphere_info,
    photosphere_info,
    radiative_zone_info,
    core_info
)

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

from info_dictionary import INFO, note_text

from visualization_utils import (format_hover_text, add_hover_toggle_buttons, format_detailed_hover_text)

from save_utils import save_plot, show_and_save as _show_and_save_impl

from shutdown_handler import PlotlyShutdownHandler, create_monitored_thread, show_figure_safely


# Add these constants after existing constants
TEMP_CACHE_FILE = "orbit_paths_temp.json"
CLEANUP_TRACKING_FILE = ".last_orbit_cleanup"
temp_cache = {}  # In-memory temporary cache
remember_update_choice = None  # Session memory for dialog choice
update_choice_remembered = False  # Flag for remembering choice

def calculate_planet9_position_on_orbit(a=600, e=0.30, i=6, omega=150, Omega=90, theta=75):
    """
    Calculate position that lies exactly on the orbit defined by the parameters
    
    Parameters:
        a: Semi-major axis in AU
        e: Eccentricity
        i: Inclination in degrees
        omega: Argument of perihelion in degrees
        Omega: Longitude of ascending node in degrees
        theta: True anomaly in degrees - adjusted to place object on orbit
    
    Returns:
        (x, y, z) position in AU and range (distance from Sun)
    """
    # Convert angles to radians
    i_rad = math.radians(i)
    omega_rad = math.radians(omega)
    Omega_rad = math.radians(Omega)
    theta_rad = math.radians(theta)
    
    # Calculate distance from Sun at this point in the orbit
    r = a * (1 - e**2) / (1 + e * math.cos(theta_rad))
    
    # Calculate position in orbital plane
    x_orbit = r * math.cos(theta_rad)
    y_orbit = r * math.sin(theta_rad)
    
    # Rotate to account for orientation of orbit in 3D space
    # First, rotate by argument of perihelion
    x_perihelion = x_orbit * math.cos(omega_rad) - y_orbit * math.sin(omega_rad)
    y_perihelion = x_orbit * math.sin(omega_rad) + y_orbit * math.cos(omega_rad)
    
    # Then, rotate to account for inclination
    x_inclined = x_perihelion
    y_inclined = y_perihelion * math.cos(i_rad)
    z_inclined = y_perihelion * math.sin(i_rad)
    
    # Finally, rotate by longitude of ascending node
    x = x_inclined * math.cos(Omega_rad) - y_inclined * math.sin(Omega_rad)
    y = x_inclined * math.sin(Omega_rad) + y_inclined * math.cos(Omega_rad)
    z = z_inclined
    
    # Calculate range for consistency
    range_val = math.sqrt(x**2 + y**2 + z**2)
    
    return x, y, z, range_val

def rotate_points2(x, y, z, angle, axis='z'):
    """
    Rotates points (x,y,z) about the given axis by 'angle' radians.
    Returns (xr, yr, zr) as numpy arrays.
    
    Parameters:
        x (array-like): x coordinates
        y (array-like): y coordinates
        z (array-like): z coordinates
        angle (float): rotation angle in radians
        axis (str): axis of rotation ('x', 'y', or 'z')
        
    Returns:
        tuple: (xr, yr, zr) rotated coordinates
    """
    import numpy as np
    
    # Convert inputs to numpy arrays if they aren't already
    x = np.array(x, copy=True)
    y = np.array(y, copy=True)
    z = np.array(z, copy=True)

    # Initialize rotated coordinates
    xr = x.copy()
    yr = y.copy()
    zr = z.copy()

    # Perform rotation based on specified axis
    if axis == 'z':
        # Rotate about z-axis
        xr = x * np.cos(angle) - y * np.sin(angle)
        yr = x * np.sin(angle) + y * np.cos(angle)
        # zr remains the same
    elif axis == 'x':
        # Rotate about x-axis
        yr = y * np.cos(angle) - z * np.sin(angle)
        zr = y * np.sin(angle) + z * np.cos(angle)
        # xr remains the same
    elif axis == 'y':
        # Rotate about y-axis
        zr = z * np.cos(angle) - x * np.sin(angle)
        xr = z * np.sin(angle) + x * np.cos(angle)
        # yr remains the same
    else:
        raise ValueError(f"Unknown rotation axis: {axis}. Use 'x', 'y', or 'z'.")

    return xr, yr, zr

def calculate_axis_range(objects_to_plot):
    """Calculate appropriate axis range based on outermost planet"""
    # Find the maximum semi-major axis of selected planets
    max_orbit = max(planetary_params[obj['name']]['a'] 
                   for obj in objects_to_plot 
                   if obj['name'] in planetary_params)
    
    # Add 20% padding
    max_range = max_orbit * 1.2
    
    # Print debug info
    print(f"\nAxis range calculation:")
    print(f"Maximum orbit (AU): {max_orbit}")
    print(f"Range with padding:  deg+/-{max_range}")
    
    return [-max_range, max_range]
    
def fetch_trajectory(object_id, dates_list, center_id='Sun', id_type=None,
                     start_date=None, end_date=None, report=None):
    """
    Fetch trajectory data in batch for all dates, handling missing epochs through interpolation.
    Includes velocity calculations and additional orbital parameters for each point.
    
    Parameters:
        object_id (str): ID of the object to fetch
        dates_list (list): List of datetime objects
        center_id (str): ID of central body (default: 'Sun')
        id_type (str): Type of ID (e.g., None, 'smallbody')
        start_date (datetime): Optional ephemeris start boundary -- epochs before this return None
        end_date (datetime): Optional ephemeris end boundary -- epochs after this return None
        report (dict): Optional. Filled with what JPL answered: report['outcome']
            is found, unknown, ambiguous, unreachable, other or not_asked
            (jpl_outcome.py; L-512, ruling 1), report['detail'] the reason.
        
    Returns:
        list: List of position dictionaries with complete orbital data
    """
    # Debug output for BepiColombo
    if object_id == '-121':
        print(f"\nNOTE: BepiColombo trajectory has a known display bug.")
        print(f"      Position marker shows correctly; trajectory line may not appear.")
        print(f"      Debug: {len(dates_list)} dates requested from {dates_list[0].strftime('%Y-%m-%d')} to {dates_list[-1].strftime('%Y-%m-%d')}")      
    
    # Skip trajectory fetching for Planet 9
    if object_id == 'planet9_placeholder':
        tell(report, NOT_ASKED, 'Planet 9 is not asked of JPL')   # L-512 A2
        # Return a list of None values matching the length of dates_list
        return [None] * len(dates_list)

    # Skip trajectory fetching for exoplanets (not in JPL Horizons database)
    if id_type == 'exoplanet':
        # Exoplanets use separate orbital calculation system
        tell(report, NOT_ASKED, 'an exoplanet is not asked of JPL')   # L-512 A2
        return [None] * len(dates_list)

    # FIXED: clamp dates_list to object's valid ephemeris window
    # Horizons throws if any epoch is outside the window (e.g. Artemis II ends Apr 10 23:50)
    # Fetch only in-range dates; reconstruct full-length result with None for out-of-range
    original_dates = list(dates_list)
    if start_date or end_date:
        dates_list = [d for d in dates_list if
                      (start_date is None or d >= start_date) and
                      (end_date is None or d <= end_date)]
        clipped = len(original_dates) - len(dates_list)
        if clipped:
            print(f"[CLAMP] {object_id}: {clipped}/{len(original_dates)} epochs outside ephemeris window", flush=True)
        if not dates_list:
            print(f"[CLAMP] {object_id}: no valid epochs in window, skipping fetch", flush=True)
            tell(report, NOT_ASKED, 'no date inside its window')   # L-512 A2
            return [None] * len(original_dates)

    try:

        # Convert dates to Julian Date
        times = Time(dates_list)
        epochs = times.jd.tolist()
        
        # Query Horizons
        obj = Horizons(id=object_id, id_type=id_type, location='@' + center_id, epochs=epochs)
        vectors = obj.vectors(cache=HORIZONS_CACHE)   # L-512: asked fresh

        # Use a small tolerance when matching returned JD to requested epochs
        tolerance = 1e-3    # original 1e-5 does not work for spacecraft BepiColombo; loosening the tolerance
        positions = [None] * len(epochs)
        no_position = set()   # L-582: dates JPL gave no position for, never filled
        
        print(f"\nProcessing trajectory for {object_id}:")
        print(f"Requested epochs: {len(epochs)}")
        print(f"Returned vectors: {len(vectors)}")
        
        # First pass: Match direct positions using tolerance
        for vec in vectors:
            jd_returned = float(vec['datetime_jd'])
            # Find the closest epoch in our list
            differences = [abs(jd_returned - epoch) for epoch in epochs]
            idx = differences.index(min(differences))
            if differences[idx] < tolerance:
                # Extract position components
                x = float(vec['x']) if 'x' in vec.colnames else None
                y = float(vec['y']) if 'y' in vec.colnames else None
                z = float(vec['z']) if 'z' in vec.colnames else None
                # L-582: not a position (0, 0, 0 around another centre, or not
                # a number): the date stays empty.
                if not_a_position(x, y, z, own_centre=own_centre(object_id, '@' + str(center_id))):
                    no_position.add(idx)
                    continue
                
                # Extract velocity components
                vx = float(vec['vx']) if 'vx' in vec.colnames else None
                vy = float(vec['vy']) if 'vy' in vec.colnames else None
                vz = float(vec['vz']) if 'vz' in vec.colnames else None
                
                # Calculate velocity magnitude
                velocity = np.sqrt(vx**2 + vy**2 + vz**2) if (vx is not None and 
                                                             vy is not None and 
                                                             vz is not None) else 'N/A'
                
                # Extract range and range_rate
                range_ = float(vec['range']) if 'range' in vec.colnames else None
                range_rate = float(vec['range_rate']) if 'range_rate' in vec.colnames else None
                
                # Calculate distance in light-minutes and light-hours
                distance_km = range_ * KM_PER_AU if range_ is not None else 'N/A'
                distance_lm = range_ * LIGHT_MINUTES_PER_AU if range_ is not None else 'N/A'
                distance_lh = (distance_lm / 60) if isinstance(distance_lm, float) else 'N/A'
                
                # Store complete position data
                positions[idx] = {
                    'x': x,
                    'y': y,
                    'z': z,
                    'vx': vx,
                    'vy': vy,
                    'vz': vz,
                    'velocity': velocity,
                    'range': range_,
                    'range_rate': range_rate,
                    'distance_km': distance_km,
                    'distance_lm': distance_lm,
                    'distance_lh': distance_lh,
                    'date': dates_list[idx]
                }

        # Count how many direct matches we got
        direct_matches = sum(1 for pos in positions if pos is not None)
        print(f"Direct position matches: {direct_matches}")
        if no_position:
            bad = sorted(no_position)
            print(no_position_line(object_id, len(bad), len(epochs),
                                   dates_list[bad[0]], dates_list[bad[-1]]), flush=True)

        # Second pass: Fill in missing entries through interpolation
        interpolated_count = 0
        for i in range(len(positions)):
            if positions[i] is None and i not in no_position:   # L-582
                # Search backward for previous valid position
                prev_idx = i - 1
                while prev_idx >= 0 and positions[prev_idx] is None and prev_idx not in no_position:
                    prev_idx -= 1
                if prev_idx in no_position:   # L-582: never filled across a gap
                    prev_idx = -1
                    
                # Search forward for next valid position
                next_idx = i + 1
                while next_idx < len(positions) and positions[next_idx] is None and next_idx not in no_position:
                    next_idx += 1
                if next_idx in no_position:   # L-582
                    next_idx = len(positions)

                # Attempt interpolation if we have both bounds
                if prev_idx >= 0 and next_idx < len(positions):
                    # Calculate interpolation fraction based on timestamps
                    t0 = dates_list[prev_idx].timestamp()
                    t1 = dates_list[next_idx].timestamp()
                    t = dates_list[i].timestamp()
                    frac = (t - t0) / (t1 - t0)
                    
                    # Linear interpolation for position
                    interp_x = (1 - frac) * positions[prev_idx]['x'] + frac * positions[next_idx]['x']
                    interp_y = (1 - frac) * positions[prev_idx]['y'] + frac * positions[next_idx]['y']
                    interp_z = (1 - frac) * positions[prev_idx]['z'] + frac * positions[next_idx]['z']
                    
                    # Initialize interpolated values
                    interp_vx = None
                    interp_vy = None
                    interp_vz = None
                    interp_velocity = 'N/A'
                    interp_range = None
                    interp_range_rate = None
                    interp_distance_km = 'N/A'
                    interp_distance_lm = 'N/A'
                    interp_distance_lh = 'N/A'
                    
                    # Interpolate velocity components if available
                    if (isinstance(positions[prev_idx]['vx'], (int, float)) and 
                        isinstance(positions[next_idx]['vx'], (int, float))):
                        interp_vx = (1 - frac) * positions[prev_idx]['vx'] + frac * positions[next_idx]['vx']
                        interp_vy = (1 - frac) * positions[prev_idx]['vy'] + frac * positions[next_idx]['vy']
                        interp_vz = (1 - frac) * positions[prev_idx]['vz'] + frac * positions[next_idx]['vz']
                        interp_velocity = np.sqrt(interp_vx**2 + interp_vy**2 + interp_vz**2)
                    
                    # Interpolate range if available
                    if (isinstance(positions[prev_idx]['range'], (int, float)) and 
                        isinstance(positions[next_idx]['range'], (int, float))):
                        interp_range = (1 - frac) * positions[prev_idx]['range'] + frac * positions[next_idx]['range']
                        interp_distance_km = interp_range * KM_PER_AU
                        interp_distance_lm = interp_range * LIGHT_MINUTES_PER_AU
                        interp_distance_lh = interp_distance_lm / 60
                    
                    # Interpolate range_rate if available
                    if (isinstance(positions[prev_idx]['range_rate'], (int, float)) and 
                        isinstance(positions[next_idx]['range_rate'], (int, float))):
                        interp_range_rate = (1 - frac) * positions[prev_idx]['range_rate'] + frac * positions[next_idx]['range_rate']
                    
                    positions[i] = {
                        'x': interp_x,
                        'y': interp_y,
                        'z': interp_z,
                        'vx': interp_vx,
                        'vy': interp_vy,
                        'vz': interp_vz,
                        'velocity': interp_velocity,
                        'range': interp_range,
                        'range_rate': interp_range_rate,
                        'distance_km': interp_distance_km,
                        'distance_lm': interp_distance_lm,
                        'distance_lh': interp_distance_lh,
                        'date': dates_list[i],
                        # L-401: not JPL's position for this date, so the
                        # hover states no accuracy for it.
                        'not_fetched_for_date': True
                    }
                    interpolated_count += 1
                    
                # If we only have data on one side, use nearest neighbor
                elif prev_idx >= 0:
                    positions[i] = positions[prev_idx].copy()
                    positions[i]['date'] = dates_list[i]
                    positions[i]['not_fetched_for_date'] = True   # L-401
                    interpolated_count += 1
                elif next_idx < len(positions):
                    positions[i] = positions[next_idx].copy()
                    positions[i]['date'] = dates_list[i]
                    positions[i]['not_fetched_for_date'] = True   # L-401
                    interpolated_count += 1

        print(f"Interpolated positions: {interpolated_count}")
        print(f"Final coverage: {direct_matches + interpolated_count}/{len(epochs)} epochs")
        
        # If we have very low coverage, warn the user
        coverage_pct = (direct_matches + interpolated_count) / len(epochs) * 100
        if coverage_pct < 50:
            print(f"Warning: Low data coverage ({coverage_pct:.1f}%) for {object_id}")
        
        # L-512 A2: found when JPL gave at least one position; an empty
        # answer is not an outage.
        tell(report, FOUND if direct_matches else (NO_POSITION if no_position else OTHER),
             '' if direct_matches else ('JPL gave no position (0, 0, 0 or not a number)'
                                        if no_position else 'JPL returned no positions for these dates'))

        # Pad result back to original dates length if we clamped
        if len(original_dates) != len(dates_list):
            date_to_pos = {dates_list[i]: positions[i] for i in range(len(dates_list))}
            positions = [date_to_pos.get(d) for d in original_dates]
        return positions
        
    except Exception as e:
        # L-512 A2: no such body, more than one, and JPL out of reach are
        # told apart; everything else is "other", never an outage.
        outcome = tell(report, outcome_of_exception(e), e)
        if outcome in (UNKNOWN, AMBIGUOUS, UNREACHABLE):
            first_line = (str(e).splitlines() or [''])[0][:160]
            print(f"[JPL ANSWER] {object_id}: {SAYS[outcome]} "
                  f"({type(e).__name__}: {first_line})", flush=True)
            return [None] * len(original_dates)
        if "No ephemeris for target" in str(e):
            print(f"No ephemeris available for {object_id}")
            return [None] * len(original_dates)
        print(f"Error fetching trajectory for {object_id}: {e}")
        traceback.print_exc()
        return [None] * len(original_dates)
    
def fetch_orbit_path(obj_info, start_date, end_date, interval, center_id='@0', id_type=None):
    """
    Fetch orbit path data from JPL Horizons for the given object between start_date and end_date,
    using the specified time interval.
    Returns a dictionary with keys 'x', 'y', and 'z' or None on failure.
    
    Parameters:
        obj_info (dict): Object information dictionary
        start_date (datetime): Start date for the orbit path
        end_date (datetime): End date for the orbit path
        interval (str): Time interval (e.g., "1d", "12h")
        center_id (str): ID of the central body (default: '@0' for solar system barycenter)
        id_type (str): Type of ID for the object (None, 'id', 'smallbody', etc.)
    """
# def fetch_orbit_path(obj_info, start_date, end_date, interval):

    try:
        from astroquery.jplhorizons import Horizons
        # Use the object's id and id_type
        object_id = obj_info['id']
        id_type = obj_info.get('id_type', None)
        
        # Format the center_id appropriately
        location = center_id
        if not location.startswith('@'):
            location = '@' + location

#        location = "@0"  # This typically refers to the solar system barycenter
        
        # Format dates as required by Horizons
        epochs = {
            'start': start_date.strftime('%Y-%m-%d'),
            'stop': end_date.strftime('%Y-%m-%d'),
            'step': interval  # e.g. "1d" for one day, "12h" for 12 hours
        }

        # Create Horizons object and fetch vectors        
        obj = Horizons(id=object_id, id_type=id_type, location=location, epochs=epochs)
        eph = obj.vectors(cache=HORIZONS_CACHE)   # L-512: asked fresh
        
        # Process the ephemerides table to extract x, y, z coordinates
        x_coords = list(eph['x'])
        y_coords = list(eph['y'])
        z_coords = list(eph['z'])
        
        return {'x': x_coords, 'y': y_coords, 'z': z_coords}
    except Exception as e:
        print(f"Error fetching orbit path for {obj_info['name']}: {e}")
        return None
    
def pad_trajectory(global_dates, object_start_date, object_end_date, object_id, center_id, id_type):
    """Fetch trajectory and pad with None before start_date and after end_date."""
    # Filter dates within the object's active period
    filtered_dates = [d for d in global_dates if object_start_date <= d <= object_end_date]
    # Fetch trajectory for active dates
    fetched_positions = fetch_trajectory(object_id, filtered_dates, center_id=center_id, id_type=id_type)
    
    # Calculate padding
    start_pad_count = 0
    end_pad_count = 0
    
    # Count dates before start_date
    for d in global_dates:
        if d < object_start_date:
            start_pad_count += 1
        else:
            break
    
    # Count dates after end_date
    for d in reversed(global_dates):
        if d > object_end_date:
            end_pad_count += 1
        else:
            break
    
    # Pad with None before and after
    padded_positions = (
        [None] * start_pad_count +
        fetched_positions +
        [None] * end_pad_count
    )
    
    return padded_positions


def add_url_buttons(fig, objects_to_plot, selected_objects):
    """
    Add URL buttons for missions and objects in solar system visualizations.
    Displays buttons in two rows if needed (max 14 per row).
    
    Parameters:
        fig: plotly figure object
        objects_to_plot: full list of available objects
        selected_objects: list of currently selected object names
        
    Returns:
        plotly.graph_objects.Figure: The modified figure with URL buttons added
    """
    import os
    
    # Collect objects with URLs that are currently selected
    url_objects = []
    for obj in objects_to_plot:
        if obj['var'].get() == 1 and ('mission_url' in obj or 'url' in obj):          # adds urls for any object   
            raw_url = obj.get('mission_url') or obj.get('url')
            
            # Handle local HTML files - convert to file:// URL
            if raw_url and raw_url.endswith('.html') and not raw_url.startswith('http'):
                # Get absolute path relative to the script location
                script_dir = os.path.dirname(os.path.abspath(__file__))
                local_path = os.path.join(script_dir, raw_url)
                url = 'file://' + os.path.realpath(local_path)
            else:
                url = raw_url
            
            url_objects.append({
                'name': obj['name'],
                'url': url,
        #        'is_earth': obj['name'].lower() == 'earth'  # <- NEW LINE ADDED FOR EARTH DATA VISUALIZATION
            })

    # Remove duplicates while preserving order
    seen = set()
    url_objects = [x for x in url_objects if x['name'] not in seen and not seen.add(x['name'])]
    
    if not url_objects:
        return fig

    # Get existing annotations and create new list
    annotations = list(fig.layout.annotations) if fig.layout.annotations else []
        
    # Dynamic button layout - sizes based on name length
    start_x = -0.05
    char_width = 0.0068  # paper units per character (monospace size 12)
    button_padding = 0.018  # gap between buttons
    min_button_width = 0.075
    max_row_x = 1.05  # right edge of paper

    # Add URL buttons with cumulative positioning
    current_x = start_x
    current_row = 0
    for idx, obj in enumerate(url_objects):
        padded_name = obj['name']
        # Calculate width needed for this name
        name_width = max(min_button_width, len(padded_name) * char_width + button_padding)
        # Wrap to next row if this button would exceed right edge
        if current_x + name_width > max_row_x and current_x > start_x:
            current_row += 1
            current_x = start_x
        button_x = current_x
        button_y = 0.07 - (current_row * 0.06)
        current_x += name_width

        # >>>>>>>>> NEW CONDITIONAL BLOCK ADDED FOR EARTH SYSTEM VISUALIZATION >>>>>>>>>
        # Earth gets special styling - professional double border with ocean blue
        if obj.get('is_earth', False):
            border_color = '#4AFF00'  # chlorophyll green
            border_width = 2          # Double border
            bg_color = 'rgba(46, 134, 171, 0.15)'  # Light blue tint
            text_color = '#2E86AB'
        else:
            # Standard styling for other objects
            border_color = '#1E90FF'
            border_width = 1
            bg_color = 'rgba(255, 255, 255, 0.1)'
            text_color = '#1E90FF'
        # <<<<<<<<< END NEW BLOCK <<<<<<<<<

        annotations.append(dict(
    #        text=f"<a href='{obj['url']}' target='_blank' style='color:#1E90FF; font-family:monospace;'>{padded_name}</a>",  # uniform
            text=f"<a href='{obj['url']}' target='_blank' style='color:{text_color}; font-family:monospace;'>{padded_name}</a>",  # uniform
            xref='paper',
            yref='paper',
            x=button_x,
            y=button_y,  
            showarrow=False,
    #        font=dict(size=12, color='#1E90FF'),
            font=dict(size=12, color=text_color),  # <- CHANGED
            align='left',
    #        bgcolor='rgba(255, 255, 255, 0.1)',
            bgcolor=bg_color,          # <- CHANGED (uses variable)
    #        bordercolor='#1E90FF',
            bordercolor=border_color,  # <- CHANGED (uses variable)
    #        borderwidth=1,
            borderwidth=border_width,  # <- CHANGED (uses variable - 2 for Earth!)
            borderpad=4,
            xanchor='left',
            yanchor='middle'
        ))

    # Update layout with new annotations using update_layout
    fig.update_layout(annotations=annotations)
    
    return fig

def get_default_camera():
    """Return the default orthographic camera settings for top-down view"""
    return {
        "projection": {
            "type": "orthographic"
        },
        # Looking straight down the z-axis
        "eye": {"x": 0, "y": 0, "z": 1},  # Position above the x-y plane
        "center": {"x": 0, "y": 0, "z": 0},  # Looking at origin
        "up": {"x": 0, "y": 1, "z": 0}  # "Up" direction aligned with y-axis
    }

def print_planet_positions(positions):
    """Print positions and distances for planets."""
    print("\nCurrent Object Positions:")
    print("=" * 50)
    for name, data in positions.items():
        if data is None:
            print(f"{name:15} No position data available")
            continue
            
        x = data.get('x', 'N/A')
        y = data.get('y', 'N/A')
        z = data.get('z', 'N/A')
        distance = data.get('range', 'N/A')
        
        # Format position information
        if isinstance(x, (int, float)) and isinstance(y, (int, float)) and isinstance(z, (int, float)):
            pos_str = f"({x:8.3f}, {y:8.3f}, {z:8.3f}) AU"
        else:
            pos_str = "Position data unavailable"
            
        # Format distance information
        if isinstance(distance, (int, float)):
            dist_str = f"{distance:8.3f} AU"
        else:
            dist_str = "Distance data unavailable"
        
        print(f"{name:15} Position: {pos_str:35} Distance from center: {dist_str}")
    print("=" * 50)

# =============================================================================
# DEPRECATED: cleanup_old_orbits
# Obsolete since November 4, 2026 (L-512, ruling 0: data/orbit_paths.json is
# retired). Its one call in palomas_orrery.py is commented out. Run on
# purpose, it still reads data/orbit_paths.json and rewrites it without the
# entries it judges old. Kept, marked, until L-509 (how obsolete code is
# treated) rules whether it goes.
# =============================================================================
def cleanup_old_orbits():
    """DEPRECATED (obsolete, L-512): see the banner.
    Remove orbit data older than 30 days"""
    try:
        # Check if it's been 7 days since last cleanup
        should_cleanup = True
        if os.path.exists(CLEANUP_TRACKING_FILE):
            with open(CLEANUP_TRACKING_FILE, 'r') as f:
                last_cleanup = float(f.read())
                days_since = (time.time() - last_cleanup) / (24 * 60 * 60)
                should_cleanup = days_since >= 7
        
        if not should_cleanup:
            return None, None
        
        # Load orbit data
    #    if not os.path.exists('orbit_paths.json'):
        if not os.path.exists('data/orbit_paths.json'):
            return None, None
            
    #    with open('orbit_paths.json', 'r') as f:
        with open('data/orbit_paths.json', 'r') as f:
            orbit_data = json.load(f)
        
        initial_count = len(orbit_data)
        cutoff_time = time.time() - (30 * 24 * 60 * 60)  # 30 days ago
        cleaned_data = {}
        
        # Keep only recent data
        for key, data in orbit_data.items():
            # Add timestamp to old data if missing
            if isinstance(data, dict) and 'last_accessed' not in data:
                data['last_accessed'] = time.time()
            
            # Check age
            if isinstance(data, dict) and 'last_accessed' in data:
                if data['last_accessed'] > cutoff_time:
                    cleaned_data[key] = data
            else:
                # Keep data without timestamp but add one
                if isinstance(data, dict):
                    data['last_accessed'] = time.time()
                cleaned_data[key] = data
        
        removed_count = initial_count - len(cleaned_data)
        
        if removed_count > 0:
            # Save cleaned data
    #        with open('orbit_paths.json', 'w') as f:
            with open('data/orbit_paths.json', 'w') as f:
                json.dump(cleaned_data, f)
            
            message = f"Cleanup: Removed {removed_count} orbits older than 30 days"
            print(f"[CLEANUP] {message}")
            print(f"[CLEANUP] Remaining orbits: {len(cleaned_data)}")
            
            # Update tracking file
            with open(CLEANUP_TRACKING_FILE, 'w') as f:
                f.write(str(time.time()))
                
            return message, 'success'
        
        # Update tracking file even if nothing removed
        with open(CLEANUP_TRACKING_FILE, 'w') as f:
            f.write(str(time.time()))
            
        return None, None
            
    except Exception as e:
        error_msg = f"Cleanup error: {e}"
        print(f"[ERROR] {error_msg}")
        return error_msg, 'error'
    
def show_animation_safely(fig, default_name):
    """
    Show and optionally save an animation.
    
    This function now delegates to the consolidated save_utils module
    while maintaining backward compatibility.
    
    Parameters:
        fig: Plotly figure object with animation
        default_name: Default filename without extension
    
    Returns:
        str or None: Path to saved file, or None if not saved
    """
    return _show_and_save_impl(fig, default_name)

