"""
apsidal_markers.py - Perihelion, aphelion, perigee, and apogee marker generation.

Computes apsidal dates from current orbital positions and orbital elements,
then adds visual markers to Plotly 3D plots. Uses center-body-specific
terminology (Perihermion for Mercury, Pericytherion for Venus, etc.) and
decorates markers with hover text including distance-from-surface where
the central body radius is known.

Key functions:
    add_apsidal_markers(fig, object_name, center_body, ...) - primary entry
    calculate_apsidal_dates(elements, center_body) - date prediction
    find_closest_pairwise_approach(sc_positions, target_positions, ...) - encounter geometry

Consumed by: palomas_orrery.py, palomas_orrery_helpers.py

Part of Paloma's Orrery - Data Preservation is Climate Action

Module updated: April 17, 2026 with Anthropic's Claude Opus 4.7
(provenance audit; hardcoded AU-in-km values replaced with KM_PER_AU
import from constants_new.py; line endings normalized to LF)

Module updated: April 26, 2026 with Anthropic's Claude Opus 4.6
 
Module updated: May 2, 2026 with Anthropic's Claude Opus 4.6
(_wrap_hover_text: word-wrap long mission_info text in closest plotted
point hover labels to prevent overflow beyond plot boundaries)

Module updated: May 8, 2026 with Anthropic's Claude 4.6 and 4.7
- trace_qualifier parameter, deconflicted labels

Module updated: October 12, 2026 with Anthropic's Claude Opus 5.5
(L-431 build 2, with L-401's second slice. The markers' dates come from
the period JPL gave, through orbital_period's fallback order: the fetched
record, then the typed table, marked "typed value, not fetched from JPL",
then Kepler's law from the orbit's size, marked; a date stepped from a
period carries that period's error, stated where it is more than a day.
Every distance a marker prints goes through position_accuracy, the body
hover's formatter, so a marker and its body print the same digits; the
typed "Accuracy: +/-0.002 AU" notes, which no source stated, are gone,
replaced by the body hover's own sentence. calculate_keplerian_position
takes the period that belongs to the elements it is given.)
Module updated: November 29, 2026 with Anthropic's Claude Opus 5.5 (L-560,
the rule's build: a marker's distances print by the rule "a digit is
earned" through position_accuracy, in millions of kilometres with au
beside; the Difference line takes the place of the actual distance it
differs from, never four figures of the difference itself.)
Module updated: November 29, 2026, afternoon, with Anthropic's Claude Opus
5.5 (L-560, Tony's ruling of 14:12: a moon's Keplerian q and Q, their
surface lines, and the Keplerian distance on an actual apsis marker
print three figures, or fewer where the position error is coarser, with
the orbit's own sentence; the brief's ruling 7.)

Role: computation
Domain: orrery
"""

import numpy as np
import plotly.graph_objects as go
from constants_new import KNOWN_ORBITAL_PERIODS, color_map, CENTER_BODY_RADII, KM_PER_AU
from constants_new import D_PER_JULIAN_YEAR, S_PER_DAY
import position_accuracy as _pa       # L-401: the body hover's formatter
import orbital_period as _op          # L-431: the period's fallback order
from datetime import datetime, timedelta

# ADD THIS TO YOUR apsidal_markers.py FILE
# Place this section right after the imports, before any other function definitions

# ========== APSIDAL TERMINOLOGY SYSTEM ==========
# Maps central body to (periapsis_term, apoapsis_term)
APSIDAL_TERMINOLOGY = {
    'Sun': ('Perihelion', 'Aphelion'),
    '10': ('Perihelion', 'Aphelion'),  # Sun by ID
    'Mercury': ('Perihermion', 'Aphermion'),
    '199': ('Perihermion', 'Aphermion'),  # Mercury by ID
    'Venus': ('Pericytherion', 'Apocytherion'),
    '299': ('Pericytherion', 'Apocytherion'),  # Venus by ID
    'Earth': ('Perigee', 'Apogee'),
    '399': ('Perigee', 'Apogee'),  # Earth by ID
    'Moon': ('Periselene', 'Aposelene'),
    '301': ('Periselene', 'Aposelene'),  # Moon by ID
    'Mars': ('Periareion', 'Apoareion'),
    '499': ('Periareion', 'Apoareion'),  # Mars by ID
    'Jupiter': ('Perijove', 'Apojove'),
    '599': ('Perijove', 'Apojove'),  # Jupiter by ID
    'Saturn': ('Perisaturnium', 'Aposaturnium'),  # Also: Perichronon/Apochronon
    '699': ('Perisaturnium', 'Aposaturnium'),  # Saturn by ID
    'Uranus': ('Periuranion', 'Apouranion'),
    '799': ('Periuranion', 'Apouranion'),  # Uranus by ID
    'Neptune': ('Periposeidion', 'Apoposeidion'),
    '899': ('Periposeidion', 'Apoposeidion'),  # Neptune by ID
    'Pluto': ('Perihadion', 'Apohadion'),
    '999': ('Perihadion', 'Apohadion'),  # Pluto by ID
    'Bennu':      ('Peribennu', 'Apobennu'),
    'Ryugu':      ('Periryugu', 'Aporyugu'),
    'Arrokoth':   ('Periarrokoth', 'Apoarerokoth'),
    'Patroclus':  ('Peripatroclia', 'Apopatroclia'),
    'Apophis':    ('Periapophion', 'Apoapophion'),
    'Dinkinesh':  ('Peridinkinesh', 'Apodinkinesh'),    
}

def get_apsidal_terms(center_body):
    """
    Get appropriate apsidal terminology for a given central body.
    
    Parameters:
        center_body: Name or ID of the central body (str or int)
        
    Returns:
        tuple: (periapsis_term, apoapsis_term)
        
    Examples:
        >>> get_apsidal_terms('Sun')
        ('Perihelion', 'Aphelion')
        >>> get_apsidal_terms('Jupiter')
        ('Perijove', 'Apojove')
        >>> get_apsidal_terms('599')  # Jupiter by ID
        ('Perijove', 'Apojove')
        >>> get_apsidal_terms('Ceres')  # Unknown body
        ('Periapsis', 'Apoapsis')
    """
    # Convert to string if numeric ID
    center_key = str(center_body)
    
    # Try exact match first
    if center_key in APSIDAL_TERMINOLOGY:
        return APSIDAL_TERMINOLOGY[center_key]
    
    # Try case-insensitive match for names
    for key, value in APSIDAL_TERMINOLOGY.items():
        if key.lower() == center_key.lower():
            return value
    
    # Fallback to generic terms for unknown bodies
    return ('Periapsis', 'Apoapsis')

def calculate_orbital_angle_shift(ideal_pos, actual_pos):
    """
    Calculate the angular separation between Keplerian and actual positions.
    Both positions should be dictionaries with 'x', 'y', 'z' keys.
    """
    import numpy as np
    
    # Convert positions to vectors
    ideal_vec = np.array([ideal_pos['x'], ideal_pos['y'], ideal_pos['z']])
    actual_vec = np.array([actual_pos['x'], actual_pos['y'], actual_pos['z']])
    
    # Calculate magnitudes (should be similar for perihelion)
    ideal_r = np.linalg.norm(ideal_vec)
    actual_r = np.linalg.norm(actual_vec)
    
    # Calculate angle between vectors using dot product
    dot_product = np.dot(ideal_vec, actual_vec)
    cos_angle = dot_product / (ideal_r * actual_r)
    
    # Handle numerical errors
    cos_angle = np.clip(cos_angle, -1.0, 1.0)
    
    # Calculate angle in degrees
    angle_deg = np.degrees(np.arccos(cos_angle))
    
    # Calculate distance difference as well
    delta_r = abs(actual_r - ideal_r)
    
    return angle_deg, delta_r, ideal_r, actual_r

def create_enhanced_apsidal_hover_text(obj_name, marker_type, date, actual_pos, 
                                       ideal_pos=None, params=None, is_perihelion=True,
                                       center_body='Sun', acc=None):
    """
    Create informative hover text for apsidal markers with perturbation notes.

    acc is the accuracy of actual_pos, a position JPL gave for that date
    (position_accuracy.resolve_accuracy); every distance prints by it, as
    the body hover would print that position (L-401's second slice).
    """
    import numpy as np
    if acc is None:
        acc = _pa.accuracy_for(obj_name, str(center_body), actual_pos)
    
    # Base hover text
    actual_r = np.sqrt(actual_pos['x']**2 + actual_pos['y']**2 + actual_pos['z']**2)
    
    hover_text = f"<b>{obj_name} {marker_type}</b><br>"
    hover_text += f"Date: {date}<br>"        
    hover_text += f"Distance from center: {_pa.distance_text(acc, actual_r)}<br>"
        
    # Add distance from surface for perihelion if center body radius is known
    if is_perihelion:
        surf = _pa.surface_text(acc, actual_r, str(center_body))
        if surf:
            hover_text += f"Distance from surface: {surf}<br>"
    
    # DEBUG: Log all conditions for perturbation analysis

    print(f"[HOVER DEBUG] {obj_name} {marker_type}:", flush=True)
    print(f"  ideal_pos is not None: {ideal_pos is not None}", flush=True)
    print(f"  params is not None: {params is not None}", flush=True)
    if params:
        print(f"  'epoch' in params: {'epoch' in params}", flush=True)
        if 'epoch' in params:
            print(f"  epoch value: {params['epoch']}", flush=True)
    
    # Add perturbation analysis if we have ideal position
    if ideal_pos and params and 'epoch' in params:
        angle_deg, delta_r, ideal_r, actual_r = calculate_orbital_angle_shift(ideal_pos, actual_pos)
        print(f"  angle_deg: {angle_deg:.3f} deg", flush=True)
        
        # Determine if this is significant

        # Determine if this is significant
        epoch = params.get('epoch', 'unknown')
        
        if angle_deg > 0.5:  # Significant perturbation detected
            hover_text += "<br><b>Perturbation Analysis:</b><br>"
            hover_text += f"Keplerian orbit epoch: {epoch}<br>"
            
            # Add angular shift
            if angle_deg > 10:
                hover_text += f"<b>Angular shift: {angle_deg:.1f} deg</b> (high)<br>"
            elif angle_deg > 5:
                hover_text += f"Angular shift: {angle_deg:.1f} deg (moderate)<br>"
            else:
                hover_text += f"Angular shift: {angle_deg:.3f} deg (low)<br>"
            
            # Add distance comparison
            hover_text += f"Keplerian distance: {_pa.orbit_au_text(acc, ideal_r)}<br>"
            hover_text += f"Actual distance: {_pa.au_text(acc, actual_r)}<br>"
            hover_text += f"Difference: {_pa.au_text(acc, delta_r, of_au=actual_r)}<br>"
            
            # Add explanation based on time span
            if is_perihelion and 'TP' in params:
                from astropy.time import Time
                tp_time = Time(params['TP'], format='jd')
                years_from_epoch = (tp_time.datetime.year - int(epoch.split('-')[0]))
                
                if years_from_epoch > 20:
                    hover_text += f"<br><i>Note: {years_from_epoch} years of perturbations<br>"
                    hover_text += "from Jupiter/Saturn have shifted the orbit</i><br>"
                elif years_from_epoch > 5:
                    hover_text += f"<br><i>Note: {years_from_epoch} years of accumulated<br>"
                    hover_text += "perturbations since epoch</i><br>"
            
            # Special note for high eccentricity objects
            if params.get('e', 0) > 0.9:
                hover_text += "<br><i>High eccentricity makes this object<br>"
                hover_text += "particularly sensitive to perturbations</i><br>"
            
        else:  # Low deviation at this point
            hover_text += "<br><b>Perturbation Analysis:</b><br>"
            hover_text += f"Keplerian orbit epoch: {epoch}<br>"
            hover_text += f"Angular shift: {angle_deg:.3f} deg (low)<br>"
            hover_text += f"Keplerian distance: {_pa.orbit_au_text(acc, ideal_r)}<br>"
            hover_text += f"Actual distance: {_pa.au_text(acc, actual_r)}<br>"
            hover_text += f"Difference: {_pa.au_text(acc, delta_r, of_au=actual_r)}<br>"
            hover_text += "<i>Note: Low deviation expected near epoch.<br>"
            hover_text += "Osculating orbit is calibrated to match<br>"
            hover_text += "position & velocity at this moment.</i><br>"

    # The body hover's own sentence: which kind of figure these are (L-401)
    hover_text += '<br>'.join(_pa.accuracy_lines(acc))
    return hover_text

def add_actual_apsidal_markers_enhanced(fig, obj_name, params, date_range, positions_dict, 
                                       color_map, center_body='Sun', is_satellite=False,
                                       ideal_apsides=None, filter_by_date_range=True):
    """
    Enhanced version that compares actual vs Keplerian positions.
    Maintains all original parameters for backward compatibility.
    
    Parameters:
        fig: Plotly figure object
        obj_name: Name of the object
        params: Orbital parameters dictionary
        date_range: Tuple of (start_date, end_date) for filtering
        positions_dict: Dictionary of positions at apsidal dates
        color_map: Function to get color for object
        center_body: Name of central body (Sun, planet, etc.)
        is_satellite: Boolean indicating if this is a satellite
        ideal_apsides: Dictionary with 'periapsis' and 'apoapsis' Keplerian positions
        filter_by_date_range: If False, plot all apsidal dates in positions_dict
            regardless of date_range (useful for future apsides)
    """
    from datetime import datetime
    import plotly.graph_objects as go
      
    # Get parent-specific terminology (same as ideal markers)
#    near_term, far_term = get_apsidal_terms(center_body)
#    near_label = f"Actual {near_term}"
#    far_label = f"Actual {far_term}"

    # Get parent-specific terminology (same as ideal markers)
    near_term, far_term = get_apsidal_terms(center_body)
    
    # Add epoch to label if available
    epoch = params.get('epoch', '')
    if epoch:
        epoch_suffix = f" (Epoch: {epoch})"
    else:
        epoch_suffix = ""
    
    near_label = f"Keplerian {near_term}{epoch_suffix}"
    far_label = f"Keplerian {far_term}{epoch_suffix}"

    # Use same key names for ALL objects
    near_dates = params.get('perihelion_dates', [])
    far_dates = params.get('aphelion_dates', [])

    # Convert date strings to datetime objects for comparison
    near_dates_dt = []
    for d in near_dates:
        try:
            dt = datetime.strptime(d, '%Y-%m-%d %H:%M:%S')
        except ValueError:
            dt = datetime.strptime(d, '%Y-%m-%d')
        near_dates_dt.append(dt)
    
    far_dates_dt = []
    for d in far_dates:
        try:
            dt = datetime.strptime(d, '%Y-%m-%d %H:%M:%S')
        except ValueError:
            dt = datetime.strptime(d, '%Y-%m-%d')
        far_dates_dt.append(dt)
    
    # Filter dates if date_range is provided
#    if date_range:
    if date_range and filter_by_date_range:
        start_date, end_date = date_range
        near_dates_dt = [d for d in near_dates_dt if start_date <= d <= end_date]
        far_dates_dt = [d for d in far_dates_dt if start_date <= d <= end_date]
    
    # Add markers for near points (perihelion/perigee)
    for date in near_dates_dt:
        date_key = date.strftime('%Y-%m-%d')
        
        if date_key in positions_dict:
            actual_pos = positions_dict[date_key]
            
            # Get ideal position if available
            ideal_pos = ideal_apsides.get('periapsis') if ideal_apsides else None
            
            # Create enhanced hover text
            hover_text = create_enhanced_apsidal_hover_text(
                obj_name, 
                near_label,
                date.strftime('%Y-%m-%d %H:%M:%S'),
                actual_pos,
                ideal_pos,
                params,
                is_perihelion=True,
                center_body=center_body
            )
            
            fig.add_trace(go.Scatter3d(
                x=[actual_pos['x']],
                y=[actual_pos['y']],
                z=[actual_pos['z']],
                mode='markers',
                marker=dict(
                    size=8,
                    color='white',
                    symbol='square-open'
                ),
                name=f"{obj_name} {near_label}",
                text=[hover_text],
                customdata=[f"{obj_name} {near_label}"],  # Added
                hovertemplate='%{text}<extra></extra>',   # Fixed format
                showlegend=True
            ))
    
    # Add markers for far points (aphelion/apogee)
    for date in far_dates_dt:
        date_key = date.strftime('%Y-%m-%d')
        
        if date_key in positions_dict:
            actual_pos = positions_dict[date_key]
            
            # Get ideal position if available
            ideal_pos = ideal_apsides.get('apoapsis') if ideal_apsides else None
            
            hover_text = create_enhanced_apsidal_hover_text(
                obj_name,
                far_label, 
                date.strftime('%Y-%m-%d %H:%M:%S'),
                actual_pos,
                ideal_pos,
                params,
                is_perihelion=False,
                center_body=center_body
            )
            
            fig.add_trace(go.Scatter3d(
                x=[actual_pos['x']],
                y=[actual_pos['y']],
                z=[actual_pos['z']],
                mode='markers',
                marker=dict(
                    size=8,
                    color='white',
                    symbol='square-open'
                ),
                name=f"{obj_name} {far_label}",
                text=[hover_text],
                customdata=[f"{obj_name} {far_label}"],  # Added
                hovertemplate='%{text}<extra></extra>',   # Fixed format
                showlegend=True
            ))

def calculate_exact_apsides(a, e, i, omega, Omega, rotate_points):
    """
    Calculate exact apsidal positions at theta=0 (periapsis) and theta=pi (apoapsis).
    Uses the mathematical fact that periapsis is always at true anomaly = 0
    and apoapsis is always at true anomaly = pi.
    
    Parameters:
        a: Semi-major axis (AU)
        e: Eccentricity
        i: Inclination (degrees)
        omega: Argument of periapsis (degrees)
        Omega: Longitude of ascending node (degrees)
        rotate_points: Function to rotate points in 3D space
        
    Returns:
        dict: {
            'periapsis': {'x': float, 'y': float, 'z': float, 'distance': float},
            'apoapsis': {'x': float, 'y': float, 'z': float, 'distance': float} or None
        }
    """
    import numpy as np
    
    # Convert angles to radians for rotations
    i_rad = np.radians(i)
    omega_rad = np.radians(omega)
    Omega_rad = np.radians(Omega)
    
    # ========== CALCULATE PERIAPSIS AT THETA=0 ==========
    theta_periapsis = 0.0
    
    # Calculate radius at periapsis
    if e < 1:  # Elliptical orbit
        # r = a(1-e^2)/(1+e*cos(theta)) at theta=0 becomes r = a(1-e^2)/(1+e) = a(1-e)
        r_periapsis = a * (1 - e)
    else:  # Hyperbolic orbit (e >= 1)
        # r = |a|(e^2-1)/(1+e*cos(theta)) at theta=0 becomes r = |a|(e^2-1)/(1+e) = |a|(e-1)
        r_periapsis = abs(a) * (e - 1)
    
    # Position in orbital plane at theta=0
    x_orbit_peri = r_periapsis  # r * cos(0) = r
    y_orbit_peri = 0.0          # r * sin(0) = 0
    z_orbit_peri = 0.0
    
    # Apply orbital element rotations to transform from orbital plane to 3D space
    # 1. Rotate by argument of periapsis (?) around z-axis
    x_temp, y_temp, z_temp = rotate_points([x_orbit_peri], [y_orbit_peri], [z_orbit_peri], omega_rad, 'z')
    # 2. Rotate by inclination (i) around x-axis
    x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
    # 3. Rotate by longitude of ascending node (Omega) around z-axis
    x_peri, y_peri, z_peri = rotate_points(x_temp, y_temp, z_temp, Omega_rad, 'z')
    
    # Extract single point (rotate_points returns arrays)
    peri_x = x_peri[0]
    peri_y = y_peri[0]
    peri_z = z_peri[0]
    peri_distance = np.sqrt(peri_x**2 + peri_y**2 + peri_z**2)
    
    # Create periapsis result
    periapsis_result = {
        'x': peri_x,
        'y': peri_y,
        'z': peri_z,
        'distance': peri_distance
    }
    
    # ========== CALCULATE APOAPSIS AT THETA=PI (for elliptical only) ==========
    apoapsis_result = None
    
    if e < 1:  # Only elliptical orbits have apoapsis
        theta_apoapsis = np.pi  # 180 degrees
        
        # Calculate radius at apoapsis
        # r = a(1-e^2)/(1+e*cos(theta)) at theta=? becomes r = a(1-e^2)/(1-e) = a(1+e)
        r_apoapsis = a * (1 + e)
        
        # Position in orbital plane at theta=pi
        x_orbit_apo = r_apoapsis * np.cos(theta_apoapsis)  # r * cos(?) = -r
        y_orbit_apo = r_apoapsis * np.sin(theta_apoapsis)  # r * sin(?) = 0
        z_orbit_apo = 0.0
        
        # Apply orbital element rotations
        # 1. Rotate by argument of periapsis (?) around z-axis
        x_temp, y_temp, z_temp = rotate_points([x_orbit_apo], [y_orbit_apo], [z_orbit_apo], omega_rad, 'z')
        # 2. Rotate by inclination (i) around x-axis
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        # 3. Rotate by longitude of ascending node (Omega) around z-axis
        x_apo, y_apo, z_apo = rotate_points(x_temp, y_temp, z_temp, Omega_rad, 'z')
        
        # Extract single point
        apo_x = x_apo[0]
        apo_y = y_apo[0]
        apo_z = z_apo[0]
        apo_distance = np.sqrt(apo_x**2 + apo_y**2 + apo_z**2)
        
        # Create apoapsis result
        apoapsis_result = {
            'x': apo_x,
            'y': apo_y,
            'z': apo_z,
            'distance': apo_distance
        }
    
    return {
        'periapsis': periapsis_result,
        'apoapsis': apoapsis_result
    }

#def add_apsidal_range_note(fig, obj_name, perihelion_date, aphelion_date, color_map):
def add_apsidal_range_note(fig, obj_name, perihelion_date, aphelion_date, color_map, fetch_failed=False):
    """
    Add legend entries explaining why actual apsidal markers aren't shown
    when dates are outside JPL Horizons' range.
    Now creates separate legend entries for perihelion and aphelion.

    Parameters:
        fetch_failed: If True, indicates the fetch failed even though dates may be
                     within general JPL range (e.g., satellite ephemeris ended earlier)    
    """
    from datetime import datetime
    import plotly.graph_objects as go
    
    # JPL Horizons data limit
    JPL_MAX_DATE = datetime(2199, 12, 29)
    JPL_MIN_DATE = datetime(1900, 1, 1)
    
    added_notes = False
              
    # Check and add perihelion note separately
    if perihelion_date:
        if perihelion_date > JPL_MAX_DATE:
            date_str = perihelion_date.strftime('%Y-%m-%d')
            note_text = f"{obj_name}: Next perihelion: {date_str} (beyond JPL limit)"
            
            # Add an invisible trace for perihelion
            fig.add_trace(
                go.Scatter3d(
                    x=[None],  # No actual points
                    y=[None],
                    z=[None],
                    mode='markers',
                    marker=dict(
                        size=6,
                        color=color_map(obj_name),
                        symbol='square-open'  # Open square for perihelion
                    ),
                    name=note_text,
                    showlegend=True,
                    hoverinfo='skip'  # Don't show hover for this invisible trace
                )
            )
            added_notes = True
        
        elif fetch_failed:
            # Fetch failed even though date is within general JPL range
            # (e.g., satellite ephemeris has shorter coverage)
            date_str = perihelion_date.strftime('%Y-%m-%d')
            note_text = f"{obj_name}: Perihelion: {date_str} (beyond ephemeris limit)"
            
            fig.add_trace(
                go.Scatter3d(
                    x=[None],
                    y=[None],
                    z=[None],
                    mode='markers',
                    marker=dict(
                        size=6,
                        color=color_map(obj_name),
                        symbol='square-open'
                    ),
                    name=note_text,
                    showlegend=True,
                    hoverinfo='skip'
                )
            )
            added_notes = True
            
        elif perihelion_date < JPL_MIN_DATE:

            date_str = perihelion_date.strftime('%Y-%m-%d')
            note_text = f"{obj_name}: Perihelion: {date_str} (before JPL limit)"
            
            fig.add_trace(
                go.Scatter3d(
                    x=[None],
                    y=[None],
                    z=[None],
                    mode='markers',
                    marker=dict(
                        size=6,
                        color=color_map(obj_name),
                        symbol='square-open'
                    ),
                    name=note_text,
                    showlegend=True,
                    hoverinfo='skip'
                )
            )
            added_notes = True
    
    # Check and add aphelion note separately
    if aphelion_date:
        if aphelion_date > JPL_MAX_DATE:
            date_str = aphelion_date.strftime('%Y-%m-%d')
            note_text = f"{obj_name}: Next aphelion: {date_str} (beyond JPL limit)"
            
            # Add an invisible trace for aphelion
            fig.add_trace(
                go.Scatter3d(
                    x=[None],  # No actual points
                    y=[None],
                    z=[None],
                    mode='markers',
                    marker=dict(
                        size=6,
                        color=color_map(obj_name),
                        symbol='square-open'  # Solid square for aphelion
                    ),
                    name=note_text,
                    showlegend=True,
                    hoverinfo='skip'  # Don't show hover for this invisible trace
                )
            )
            added_notes = True
            
        elif aphelion_date < JPL_MIN_DATE:
            date_str = aphelion_date.strftime('%Y-%m-%d')
            note_text = f"{obj_name}: Aphelion: {date_str} (before JPL limit)"
            
            fig.add_trace(
                go.Scatter3d(
                    x=[None],
                    y=[None],
                    z=[None],
                    mode='markers',
                    marker=dict(
                        size=6,
                        color=color_map(obj_name),
                        symbol='square-open'
                    ),
                    name=note_text,
                    showlegend=True,
                    hoverinfo='skip'
                )
            )
            added_notes = True
    
    return added_notes

def estimate_hyperbolic_perihelion_date(current_position, q, e, date):
    """
    Estimate perihelion date for hyperbolic orbits.
    """
    if not current_position or 'x' not in current_position or not date:
        return "Date unknown"
    
    try:
        current_dist = np.sqrt(
            current_position['x']**2 + 
            current_position['y']**2 + 
            current_position['z']**2
        )
        
        if current_dist > q:  # Still approaching perihelion
            distance_to_go = current_dist - q
            
            # Rough velocity estimate for hyperbolic orbit (AU/day)
            if e > 5:  # Very hyperbolic
                estimated_velocity = 0.1
            else:  # Near-parabolic
                estimated_velocity = 0.05
            
            days_to_perihelion = distance_to_go / estimated_velocity
            
            if days_to_perihelion < 365:
                perihelion_date = date + timedelta(days=days_to_perihelion)
                return perihelion_date.strftime('%Y-%m-%d') + " (est)"
            else:
                return "Approaching"
        else:
            return "Near/Past perihelion"
            
    except Exception as e:
        print(f"Error estimating hyperbolic perihelion: {e}", flush=True)
        return "Approaching"

def compute_apsidal_dates_from_tp(obj_name, params, current_date=None):
    """
    Get perihelion from TP and aphelion from Tapo.
    These are the actual apsidal dates from ephemeris/observations.
    """
    from astropy.time import Time
    
    next_perihelion = None
    next_aphelion = None
    
    # Handle perihelion from TP
    if 'TP' in params:
        tp_jd = params['TP']
        tp_time = Time(tp_jd, format='jd')
        next_perihelion = tp_time.datetime
        print(f"  {obj_name}: Using TP for perihelion: {next_perihelion.strftime('%Y-%m-%d %H:%M:%S')}", flush=True)
    
    # Handle aphelion from Tapo
    if 'Tapo' in params:
        tapo_jd = params['Tapo']
        tapo_time = Time(tapo_jd, format='jd')
        next_aphelion = tapo_time.datetime
        print(f"  {obj_name}: Using Tapo for aphelion: {next_aphelion.strftime('%Y-%m-%d %H:%M:%S')}", flush=True)
    elif params.get('e', 0) < 1:
        # Only print warning for elliptical orbits (which should have aphelion)
        print(f"  {obj_name}: No Tapo provided - actual aphelion marker will not be plotted", flush=True)
    
    return next_perihelion, next_aphelion

def add_actual_apsidal_markers(fig, obj_name, params, date_range, positions_dict, color_map, 
                             center_body='Sun', is_satellite=False):
    """
    Add markers for actual perihelion/aphelion (or perigee/apogee) dates.
    
    Parameters:
    -----------
    fig : plotly.graph_objects.Figure
        The figure to add markers to
    obj_name : str
        Name of the celestial object
    params : dict
        Orbital parameters including actual apsidal dates
    date_range : tuple
        (start_date, end_date) to filter which markers to show
    positions_dict : dict
        Dictionary mapping dates to positions {'YYYY-MM-DD': {'x': x, 'y': y, 'z': z}}
    color_map : function
        Function to get color for the object
    center_body : str
        Name of the central body
    is_satellite : bool
        True if object is a satellite (use perigee/apogee instead of perihelion/aphelion)
    """
    from datetime import datetime
    import numpy as np
    import plotly.graph_objects as go
    
    # Handle the case where date_range might be None
    if date_range:
        start_date, end_date = date_range
    else:
        # If no date range, we'll show all markers
        start_date = None
        end_date = None
    
    # Determine which date lists to use
    if is_satellite:
        near_dates = params.get('perigee_dates', [])
        far_dates = params.get('apogee_dates', [])
        near_label = 'Perigee'
        far_label = 'Apogee'
    else:
        near_dates = params.get('perihelion_dates', [])
        far_dates = params.get('aphelion_dates', [])
        near_label = 'Perihelion'
        far_label = 'Aphelion'
    
    # Convert string dates to datetime objects for processing
    # Handle both old format (%Y-%m-%d) and new format (%Y-%m-%d %H:%M:%S)

    near_dates_dt = []
    for d in near_dates:
        try:
            # Try full datetime format first
            dt = datetime.strptime(d, '%Y-%m-%d %H:%M:%S')
        except ValueError:
            # Fall back to date-only format
            dt = datetime.strptime(d, '%Y-%m-%d')
        near_dates_dt.append(dt)

    far_dates_dt = []
    for d in far_dates:
        try:
            # Try full datetime format first
            dt = datetime.strptime(d, '%Y-%m-%d %H:%M:%S')
        except ValueError:
            # Fall back to date-only format
            dt = datetime.strptime(d, '%Y-%m-%d')
        far_dates_dt.append(dt)

    # Add markers for near points (perihelion/perigee)
    for i, date in enumerate(near_dates_dt):
#        date_str = near_dates[i]  # Get the original string format
        
        # Extract just the date part for position lookup
        date_key = date.strftime('%Y-%m-%d')
        
        if date_key in positions_dict:
            pos = positions_dict[date_key]
            
            # Calculate distance from center
            distance_au = np.sqrt(pos['x']**2 + pos['y']**2 + pos['z']**2)
            
            # Display full datetime if available
            date_display = date.strftime('%Y-%m-%d %H:%M:%S')
            
            fig.add_trace(
                go.Scatter3d(
                    x=[pos['x']],
                    y=[pos['y']],
                    z=[pos['z']],
                    mode='markers',                    
                    marker=dict(
                        size=8,
                        color='white',                        
                        symbol='square-open',  
                    ),

                    name=f"{obj_name} Actual {near_label}",
                    text=[f"<b>{obj_name} at {near_label}</b><br>"
                        f"Date: {date_display} UTC<br>"
                #        f"Distance from {center_body}: {distance_au:.6f} AU"],
                        f"Distance from center: {distance_au:.9f} AU"],
                    customdata=[f"{obj_name} Actual {near_label}"],  
                    hovertemplate='%{text}<extra></extra>',
                    showlegend=True

                )
            )

    # Add markers for far points (aphelion/apogee)
    for i, date in enumerate(far_dates_dt):
        date_str = far_dates[i]  # Get the original string format
        
        # Extract just the date part for position lookup
        date_key = date.strftime('%Y-%m-%d')
        
        if date_key in positions_dict:
            pos = positions_dict[date_key]
            
            # Calculate distance from center
            distance_au = np.sqrt(pos['x']**2 + pos['y']**2 + pos['z']**2)
            
            # Display full datetime if available
            date_display = date.strftime('%Y-%m-%d %H:%M:%S')
            
            fig.add_trace(
                go.Scatter3d(
                    x=[pos['x']],
                    y=[pos['y']],
                    z=[pos['z']],
                    mode='markers',                    
                    marker=dict(
                        size=8,
                        color='white',                        
                        symbol='square-open',  # open square for actual
                    ),

                    name=f"{obj_name} Actual {far_label}",  # Fixed: far_label
                    text=[f"<b>{obj_name} at {far_label}</b><br>"  # Fixed: far_label
                        f"Date: {date_display} UTC<br>"
                #        f"Distance from {center_body}: {distance_au:.6f} AU"],
                        f"Distance from center: {distance_au:.9f} AU"],
                    customdata=[f"{obj_name} Actual {far_label}"],  # Fixed: far_label                    

                    hovertemplate='%{text}<extra></extra>',
                    showlegend=True

                )
            )

def fetch_positions_for_apsidal_dates(obj_id, params, date_range, center_id='Sun', 
                                    id_type=None, is_satellite=False, fetch_position=None):
    """
    Fetch actual positions for all apsidal dates within the date range.
    
    Returns:
        dict: Mapping of date strings to position dictionaries
    """
    from datetime import datetime

    if fetch_position is None:
        raise ValueError("fetch_position function must be provided")

    positions = {}

    # Remove the line that unpacks date_range since we're not using it
#    start_date, end_date = date_range
    
    # Get all apsidal dates
#    if is_satellite:
#        all_dates = params.get('perigee_dates', []) + params.get('apogee_dates', [])
#    else:
#        all_dates = params.get('perihelion_dates', []) + params.get('aphelion_dates', [])
    
    # Use perihelion/aphelion for all objects (satellites and planets)
    all_dates = params.get('perihelion_dates', []) + params.get('aphelion_dates', [])

    for date_str in all_dates:
        try:
            # Try to parse with time first, then fall back to date-only
            try:
                date_obj = datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S')
            except ValueError:
                date_obj = datetime.strptime(date_str, '%Y-%m-%d')
            
            # Always fetch, no date range check
            pos_data = fetch_position(obj_id, date_obj, center_id=center_id, id_type=id_type)
            if pos_data and 'x' in pos_data:
                # Store with date-only key for compatibility
                date_key = date_obj.strftime('%Y-%m-%d')
                positions[date_key] = pos_data
                print(f"    Fetched position for {date_str}", flush=True)

        except Exception as e:
            print(f"    Could not fetch position for {date_str}: {e}", flush=True)                
    
    return positions

def get_orbital_period(body_name, semi_major_axis_au=None, center_name=None):
    """
    The period to work a marker's date out from, by orbital_period's
    fallback order (L-431, build 2): the period fetched from JPL and saved
    in the orbit cache for this view's centre; then the typed table,
    marked; then, around the Sun only, Kepler's third law from the
    orbit's size, marked. A dict:
    {'days', 'err_days', 'kind', 'center', 'label', 'record'}.
    """
    # Kepler's law from the orbit's size is the last step only around the
    # Sun: with the Sun's mass it would be wrong for a moon, which gets no
    # date instead (the old code gave it one, unmarked).
    return _op.period_for_computation(body_name, center_name, a_au=semi_major_axis_au)


def get_orbital_period_days(body_name, semi_major_axis_au=None, center_name=None):
    """
    Get orbital period in Earth days for a given body.
    
    Parameters:
    -----------
    body_name : str
        Name of the celestial body
    semi_major_axis_au : float, optional
        Semi-major axis in AU (used for unknown bodies via Kepler's third law)
    center_name : str, optional
        The view's centre, so the period is the one fetched around it
    
    Returns:
    --------
    float
        Orbital period in Earth days, by get_orbital_period's fallback
        order (L-431, build 2; until then the typed table came first)
    """
    p = get_orbital_period(body_name, semi_major_axis_au, center_name)
    if p['days'] is None:
        raise ValueError(f"{body_name} has no defined orbital period (open orbit, or no period known)")
    return p['days']

def calculate_true_anomaly_from_position(x, y, z, a, e, i, omega, Omega):
    """
    Calculate the true anomaly from a position in 3D space.
    
    Parameters:
        x, y, z: Current position in heliocentric/planetocentric coordinates (AU or km)
        a: Semi-major axis (same units as position)
        e: Eccentricity
        i: Inclination (degrees)
        omega: Argument of periapsis (degrees)
        Omega: Longitude of ascending node (degrees)
    
    Returns:
        float: True anomaly in radians (0 to 2?)
    """
    # Convert angles to radians
    i_rad = np.radians(i)
    omega_rad = np.radians(omega)
    Omega_rad = np.radians(Omega)
    
    # Reverse rotation transformations to get back to orbital plane
    # First, reverse the Omega rotation (around z-axis)
    x1 = x * np.cos(-Omega_rad) - y * np.sin(-Omega_rad)
    y1 = x * np.sin(-Omega_rad) + y * np.cos(-Omega_rad)
    z1 = z
    
    # Then, reverse the inclination rotation (around x-axis)
    x2 = x1
    y2 = y1 * np.cos(-i_rad) - z1 * np.sin(-i_rad)
    z2 = y1 * np.sin(-i_rad) + z1 * np.cos(-i_rad)
    
    # Finally, reverse the omega rotation (around z-axis)
    x_orbital = x2 * np.cos(-omega_rad) - y2 * np.sin(-omega_rad)
    y_orbital = x2 * np.sin(-omega_rad) + y2 * np.cos(-omega_rad)
    
    # Calculate true anomaly
    true_anomaly = np.arctan2(y_orbital, x_orbital)
    
    # Ensure positive angle (0 to 2?)
    if true_anomaly < 0:
        true_anomaly += 2 * np.pi
    
    return true_anomaly


def true_to_eccentric_anomaly(true_anomaly, e):
    """
    Convert true anomaly to eccentric anomaly.
    
    Parameters:
        true_anomaly: True anomaly in radians
        e: Eccentricity
    
    Returns:
        float: Eccentric anomaly in radians (or hyperbolic eccentric anomaly for e > 1)
    """
    if e < 1:  # Elliptical orbit
        # For elliptical orbits
        cos_E = (e + np.cos(true_anomaly)) / (1 + e * np.cos(true_anomaly))
        sin_E = np.sqrt(1 - e**2) * np.sin(true_anomaly) / (1 + e * np.cos(true_anomaly))
        E = np.arctan2(sin_E, cos_E)
        
        # Ensure E is positive
        if E < 0:
            E += 2 * np.pi
            
        return E
        
    else:  # Hyperbolic orbit (e > 1)
        # For hyperbolic orbits, use hyperbolic eccentric anomaly
        if abs(true_anomaly) > np.arccos(-1/e):
            # True anomaly is beyond the asymptote - invalid for hyperbolic orbit
            return float('nan')
            
        cosh_F = (e + np.cos(true_anomaly)) / (1 + e * np.cos(true_anomaly))
        F = np.arccosh(cosh_F)
        
        # F should have the same sign as true anomaly
        if true_anomaly > np.pi:
            F = -F
            
        return F


def eccentric_to_mean_anomaly(E, e):
    """
    Convert eccentric anomaly to mean anomaly.
    Uses Kepler's equation.
    
    Parameters:
        E: Eccentric anomaly in radians (or hyperbolic eccentric anomaly)
        e: Eccentricity
    
    Returns:
        float: Mean anomaly in radians
    """
    if e < 1:  # Elliptical orbit
        M = E - e * np.sin(E)
    else:  # Hyperbolic orbit
        M = e * np.sinh(E) - E  # M = e*sinh(F) - F for hyperbolic
    return M


def calculate_time_to_anomaly(current_M, target_M, orbital_period_days):
    """
    Calculate time to reach a target mean anomaly from current mean anomaly.
    
    Parameters:
        current_M: Current mean anomaly (radians)
        target_M: Target mean anomaly (radians)
        orbital_period_days: Orbital period in days
    
    Returns:
        float: Days until target anomaly is reached
    """
    # Calculate angular distance (always forward in time)
    if target_M >= current_M:
        delta_M = target_M - current_M
    else:
        delta_M = (2 * np.pi) + target_M - current_M
    
    # Convert to time
    fraction_of_orbit = delta_M / (2 * np.pi)
    days_to_target = fraction_of_orbit * orbital_period_days
    
    return days_to_target


def calculate_apsidal_dates(date, current_x, current_y, current_z, a, e, i, omega, Omega, body_name="Object",
                            center_name=None, period_days=None):
    """
    Calculate dates for perihelion/apohelion (or perigee/apogee for satellites).
    
    Parameters:
        date: Current date (datetime object)
        current_x, current_y, current_z: Current position
        a: Semi-major axis
        e: Eccentricity
        i: Inclination (degrees)
        omega: Argument of periapsis (degrees)
        Omega: Longitude of ascending node (degrees)
        body_name: Name of the body (for error messages)
        center_name: The view's centre, so the period is the one fetched
            around it (L-431, build 2)
        period_days: the period belonging to these elements, when the
            caller has it (orbital_period.period_for_elements); then
            center_name is not used
    
    Returns:
        tuple: (perihelion_date, apohelion_date) or (None, None) if calculation fails
    """
    try:
        # Calculate current true anomaly
        current_theta = calculate_true_anomaly_from_position(
            current_x, current_y, current_z, a, e, i, omega, Omega
        )
        
        if e >= 1:  # Hyperbolic orbit
            # For hyperbolic orbits, apohelion doesn't exist
            # Check if we're approaching or past perihelion
            if current_theta < np.pi:
                # Approaching perihelion - estimate time
                if current_theta < 0.1:  # Very close
                    perihelion_date = date
                else:
                    # Rough estimate for hyperbolic approach
                    # This is simplified - proper calculation would be complex
                    days_estimate = 30 * (1 - current_theta/np.pi)
                    perihelion_date = date + timedelta(days=days_estimate)
            else:
                # Past perihelion
                perihelion_date = None
                
            return perihelion_date, None
                
        # For elliptical orbits
        # Get orbital period using the helper function
        try:
            if period_days:
                orbital_period_days = period_days
            else:
                orbital_period_days = get_orbital_period_days(body_name, a, center_name)
        except ValueError:
            if not _op._orbits_the_sun(body_name, center_name):
                # A moon with no period known: Kepler's law with the Sun's
                # mass would be wrong for it, so no date (L-431, build 2)
                print(f"Warning: no period known for {body_name} around {center_name}", flush=True)
                return None, None
            # If body not found and no semi-major axis, use default
            print(f"Warning: Using Kepler's law for unknown body {body_name}", flush=True)
            orbital_period_days = D_PER_JULIAN_YEAR * np.sqrt(abs(a)**3)

        # Convert current position to mean anomaly
        E_current = true_to_eccentric_anomaly(current_theta, e)
        M_current = eccentric_to_mean_anomaly(E_current, e)
        
        # Perihelion is at M = 0
        days_to_perihelion = calculate_time_to_anomaly(M_current, 0, orbital_period_days)
        perihelion_date = date + timedelta(days=days_to_perihelion)
        
        # Apohelion is at M = ?
        days_to_apohelion = calculate_time_to_anomaly(M_current, np.pi, orbital_period_days)
        apohelion_date = date + timedelta(days=days_to_apohelion)
        
        return perihelion_date, apohelion_date
        
    except Exception as ex:
        print(f"Warning: Could not calculate apsidal dates for {body_name}: {ex}", flush=True)
        return None, None


def _marker_date(obj_name, orbital_params, a, e, date, current_position, center_body,
                 near=True):
    """
    The date line for a Keplerian periapsis or apoapsis marker, worked out
    from the period by the fallback order (L-431, build 2), and the lines
    that say where that period came from and how uncertain the date is.
    Returns (date_line or None, note_lines, period).

    With TP the date is TP plus whole periods (and half of one for the
    apoapsis), so it carries that many periods' error; without TP it is
    worked out from the body's place on the orbit now, a fraction of one
    period away, and carries that fraction of the error.
    """
    from astropy.time import Time
    period = get_orbital_period(obj_name, orbital_params.get('a', a), center_body)
    if date is None or current_position is None or e >= 1 or not period['days']:
        return None, [], period
    peri_date, apo_date = calculate_apsidal_dates(
        date,
        current_position['x'], current_position['y'], current_position['z'],
        orbital_params.get('a', a), orbital_params.get('e', e),
        orbital_params.get('i', 0), orbital_params.get('omega', 0),
        orbital_params.get('Omega', 0), obj_name, center_name=center_body)
    est = peri_date if near else apo_date
    if est is None:
        return None, [], period
    p_days = period['days']
    if 'TP' in orbital_params and period['kind'] in (_op.KIND_FETCHED, _op.KIND_TYPED):
        precise = Time(orbital_params['TP'], format='jd').datetime
        steps = 0.0
        if not near:
            precise += timedelta(days=p_days / 2)
            steps = 0.5
        while precise < date:
            precise += timedelta(days=p_days)
            steps += 1.0
        line = f"Date: {precise.strftime('%Y-%m-%d %H:%M:%S')} UTC"
    else:
        steps = abs((est - date).total_seconds()) / S_PER_DAY / p_days
        line = f"Date: {est.strftime('%Y-%m-%d')}"
    return line, _op.date_note_lines(period, _op.carried_error_days(period, steps)), period


def add_perihelion_marker(fig, x, y, z, obj_name, a, e, date, current_position, 
                        orbital_params, color_map, q=None, center_body='Sun', acc=None):
    """
    Add a perihelion/perigee marker with accurate date calculation.
    Now handles full datetime precision from TP and uses proper apsidal terminology.
    
    Parameters:
        fig: Plotly figure object
        x, y, z: Position coordinates in AU
        obj_name: Name of the orbiting object
        a: Semi-major axis in AU
        e: Eccentricity
        date: Current date for calculation
        current_position: Dictionary with 'x', 'y', 'z' keys
        orbital_params: Full orbital parameters dictionary
        color_map: Function to get color for object
        q: Periapsis distance (calculated if None)
        center_body: Name or ID of central body (Sun, Earth, Jupiter, etc.)
        acc: the body's accuracy (position_accuracy.resolve_accuracy); when
            None it is worked out for the body and centre without a
            position record (L-401's second slice)
    """
    # Get proper apsidal terminology
    near_term, far_term = get_apsidal_terms(center_body)

    # Calculate perihelion distance if not provided
    if q is None:
        q = a * (1 - e)
    if acc is None:
        acc = _pa.accuracy_for(obj_name, str(center_body))

    # The date, from the period by the fallback order (L-431, build 2)
    date_line, note_lines, _period = _marker_date(
        obj_name, orbital_params, a, e, date, current_position, center_body, near=True)
    if date_line is None and 'TP' in orbital_params and e >= 1:
        # For hyperbolic orbits, use TP if available
        from astropy.time import Time
        tp_datetime = Time(orbital_params['TP'], format='jd').datetime
        date_line = f"Date: {tp_datetime.strftime('%Y-%m-%d %H:%M:%S')} UTC"
    elif date_line is None and date is not None and current_position is None:
        date_line = f"Date: {date.strftime('%Y-%m-%d')}"
    if date_line is None:
        date_line = "Date: Not calculated"
        print(f"WARNING: Could not calculate {near_term} date for {obj_name}", flush=True)
    
    # Use proper terminology for this central body
    label = f"Keplerian {near_term}"
    
    # Every distance by the body hover's rule and formatter (L-401). The
    # typed "Accuracy: +/-0.002 AU" notes that stood here had no source.
    lines = [f"<b>{obj_name} {label}</b>", date_line] + note_lines
    # A Keplerian near distance: three figures, or fewer where the
    # position error earns fewer (the brief's ruling 7; Tony, 2026-11-29).
    lines.append(f"q = {_pa.orbit_distance_text(acc, q)}")
    surf = _pa.orbit_surface_text(acc, q, str(center_body))
    if surf:
        lines.append(f"Distance from surface: {surf}")
    lines += _pa.orbit_accuracy_lines(acc, q)
    hover_text = '<br>'.join(lines)
    
    fig.add_trace(
        go.Scatter3d(
            x=[x],
            y=[y],
            z=[z],
            mode='markers',
            marker=dict(
                size=6,
                color=color_map(obj_name),
                symbol='square-open'
            ),
            name=f"{obj_name} {label}",
            text=[hover_text],
        #    customdata=[label],
            customdata=[f"{obj_name} {label}"],
            hovertemplate='%{text}<extra></extra>',
            showlegend=True
        )
    )


def add_apohelion_marker(fig, x, y, z, obj_name, a, e, date, current_position,
                        orbital_params, color_map, center_body='Sun', acc=None):
    """
    Add an apohelion/apogee marker to the plot with accurate date calculation.
    Now handles full datetime precision from TP and uses proper apsidal terminology.
    
    Parameters:
        fig: Plotly figure object
        x, y, z: Position coordinates in AU
        obj_name: Name of the orbiting object
        a: Semi-major axis in AU
        e: Eccentricity
        date: Current date for calculation
        current_position: Dictionary with 'x', 'y', 'z' keys
        orbital_params: Full orbital parameters dictionary
        color_map: Function to get color for object
        center_body: Name or ID of central body (Sun, Earth, Jupiter, etc.)
        acc: the body's accuracy, as for add_perihelion_marker
    """
    # Get proper apsidal terminology
    near_term, far_term = get_apsidal_terms(center_body)

    # Calculate aphelion distance
    if e < 1:
        Q = a * (1 + e)
    else:
        # No aphelion for hyperbolic orbits
        return
    if acc is None:
        acc = _pa.accuracy_for(obj_name, str(center_body))

    # The date, from the period by the fallback order (L-431, build 2)
    date_line, note_lines, _period = _marker_date(
        obj_name, orbital_params, a, e, date, current_position, center_body, near=False)
    if date_line is None and date is not None and current_position is None:
        date_line = f"Date: {date.strftime('%Y-%m-%d')}"
    if date_line is None:
        date_line = "Date: Not calculated"
        print(f"WARNING: Could not calculate {far_term} date for {obj_name}", flush=True)
    
    # Use proper terminology for this central body
    label = f"Keplerian {far_term}"

    # Every distance by the body hover's rule and formatter (L-401). The
    # typed "Accuracy: +/-0.002 AU" notes that stood here had no source.
    lines = [f"<b>{obj_name} {label}</b>", date_line] + note_lines
    # A Keplerian far distance: three figures (ruling 7), as q above.
    lines.append(f"Q = {_pa.orbit_distance_text(acc, Q)}")
    surf = _pa.orbit_surface_text(acc, Q, str(center_body))
    if surf:
        lines.append(f"Distance from surface: {surf}")
    lines += _pa.orbit_accuracy_lines(acc, Q)
    hover_text = '<br>'.join(lines)
   
    fig.add_trace(
        go.Scatter3d(
            x=[x],
            y=[y],
            z=[z],
            mode='markers',
            marker=dict(
                size=6,
                color=color_map(obj_name),
                symbol='square-open'
            ),
            name=f"{obj_name} {label}",
            text=[hover_text],
        #    customdata=[label],
            customdata=[f"{obj_name} {label}"],
            hovertemplate='%{text}<extra></extra>',
            showlegend=True
        )
    )


def _wrap_hover_text(text, width=55):
    """Word-wrap text for Plotly hover labels using <br> tags.

    Plotly hover labels have no CSS max-width; they grow to fit the
    content.  Long unbroken strings (like mission_info notes) create
    labels wider than the plot.  This inserts <br> at word boundaries
    to keep hover labels readable.
    """
    words = text.split()
    lines = []
    current_line = []
    current_len = 0
    for word in words:
        if current_len + len(word) + 1 > width and current_line:
            lines.append(' '.join(current_line))
            current_line = [word]
            current_len = len(word)
        else:
            current_line.append(word)
            current_len += len(word) + (1 if current_len else 0)
    if current_line:
        lines.append(' '.join(current_line))
    return '<br>'.join(lines)

def add_closest_approach_marker(fig, positions_dict, obj_name, center_body, color_map, date_range=None, marker_color=None, obj_info=None, trace_qualifier=None):

    """
    Find and mark the closest plotted approach point from trajectory data.
    
    Works for ANY object passing near ANY center body, regardless of whether
    the object orbits that center. Uses proper astronomical terminology.
    
    Parameters:
        fig: Plotly figure object
        positions_dict: Dictionary with date keys and position values {'x':, 'y':, 'z':}
        obj_name: Name of the object
        center_body: Name or ID of central body (for terminology)
        color_map: Function to get object color
        date_range: Optional tuple (start_date, end_date) to filter positions
    
    Returns:
        None (modifies fig in place)
        
    Examples:
        - Comet C/2025 V1 closest plotted point to Earth -> "Closest Plotted (Perigee)"
        - Asteroid flyby of Mars -> "Closest Plotted (Periareion)"
        - Spacecraft encounter with Jupiter -> "Closest Plotted (Perijove)"
    """
    import numpy as np
    from datetime import datetime
    
    if not positions_dict or len(positions_dict) == 0:
        print(f"No trajectory data for closest plotted of {obj_name}", flush=True)
        return
    
    # Get terminology for this center body
    near_term, far_term = get_apsidal_terms(center_body)
    
    # Calculate distances for all positions
    dates = []
    distances = []
    positions = []
    
    for date_str, pos in positions_dict.items():
        if date_range:
            # Filter by date range if provided
            try:
                date = datetime.fromisoformat(date_str)
                if not (date_range[0] <= date <= date_range[1]):
                    continue
            except:
                pass  # If date parsing fails, include the position
        
        dates.append(date_str)
        distance = np.sqrt(pos['x']**2 + pos['y']**2 + pos['z']**2)
        distances.append(distance)
        positions.append(pos)
    
    if len(distances) == 0:
        print(f"No positions in date range for {obj_name} closest plotted", flush=True)
        return
    
    # Find closest plotted point
    closest_idx = np.argmin(distances)
    closest_date = dates[closest_idx]
    closest_distance = distances[closest_idx]
    closest_pos = positions[closest_idx]
    
    # Format date nicely
    try:
        date_obj = datetime.fromisoformat(closest_date)
        date_str_formatted = date_obj.strftime('%Y-%m-%d %H:%M:%S UTC')
    except:
        date_str_formatted = closest_date
        
    # Create label using proper terminology
    if trace_qualifier:
        label = f"Closest {trace_qualifier} Point"
    else:
        label = f"Closest Plotted Point"

    # Create comprehensive hover text. L-401's second slice: the distances
    # print by the body hover's rule and formatter, from the plotted
    # position's own record (a trajectory point, which carries no small-body
    # uncertainty, so a small body says JPL's figure is not included here,
    # as its animation hover does). The widths chosen by scale are gone.
    acc = _pa.accuracy_for(obj_name, str(center_body), closest_pos)
    hover_text = (
        f"<b>{obj_name} {label}</b><br>"
        f"Date: {date_str_formatted}<br>"
        f"Distance from center: {_pa.distance_text(acc, closest_distance)}"
    )

    # Add center body radius and surface distance if known
    if center_body in CENTER_BODY_RADII:
        center_radius_km = CENTER_BODY_RADII[center_body]
        center_radius_au = center_radius_km / KM_PER_AU
        hover_text += (
            f"<br>{center_body} radius: {center_radius_km:,.0f} km"
            f" ({center_radius_au:.6f} AU)"
            f"<br>Distance from surface: {_pa.surface_text(acc, closest_distance, str(center_body))}"
        )
    hover_text += '<br>' + '<br>'.join(_pa.accuracy_lines(acc))

    # Append mission context if available (spacecraft encounter infrastructure)
    if obj_info:
        mission_info = obj_info.get('mission_info', '')
        if mission_info:
    #        hover_text += f"<br><br><i>{mission_info}</i>"

            # Word-wrap long text to prevent hover label overflow
            # (Plotly hover labels grow to fit; no CSS max-width)
            wrapped = _wrap_hover_text(mission_info, width=55)
            hover_text += f"<br><br><i>{wrapped}</i>"

    # Add marker to plot 
    fig.add_trace(
        go.Scatter3d(
            x=[closest_pos['x']],
            y=[closest_pos['y']],
            z=[closest_pos['z']],
            mode='markers',
            marker=dict(
                size=8,
        #        color=color_map(obj_name),
        #        color=marker_color if marker_color else color_map(obj_name),   
                color='white',                            
                symbol='square-open',  # keep apsidal markers (square-open)
            ),
            name=f"{obj_name} {label}",
            text=[hover_text],
            customdata=[f"{obj_name} {label}"],
            hovertemplate='%{text}<extra></extra>',
            showlegend=True
        )
    )
    
    print(f"-> Added closest plotted marker for {obj_name} to {center_body}: {closest_distance:.6f} AU on {date_str_formatted}", flush=True)

# ========== KEPLERIAN POSITION CALCULATION ==========

def solve_kepler_equation(M, e, tolerance=1e-10, max_iterations=100):
    """
    Solve Kepler's equation M = E - e*sin(E) for eccentric anomaly E.
    Uses Newton-Raphson iteration.
    
    Parameters:
        M: Mean anomaly in radians
        e: Eccentricity (must be < 1 for elliptical orbits)
        tolerance: Convergence tolerance
        max_iterations: Maximum iterations before giving up
        
    Returns:
        E: Eccentric anomaly in radians
    """
    import numpy as np
    
    # Initial guess (good for small eccentricity)
    E = M if e < 0.8 else np.pi
    
    for _ in range(max_iterations):
        f = E - e * np.sin(E) - M
        f_prime = 1 - e * np.cos(E)
        delta = f / f_prime
        E = E - delta
        if abs(delta) < tolerance:
            break
    
    return E


def eccentric_to_true_anomaly(E, e):
    """
    Convert eccentric anomaly to true anomaly.
    
    Parameters:
        E: Eccentric anomaly in radians
        e: Eccentricity
        
    Returns:
        theta: True anomaly in radians
    """
    import numpy as np
    
    # Use the half-angle formula for numerical stability
    theta = 2 * np.arctan2(
        np.sqrt(1 + e) * np.sin(E / 2),
        np.sqrt(1 - e) * np.cos(E / 2)
    )
    
    return theta


def calculate_keplerian_position(orbital_params, current_datetime, rotate_points, period_days=None):
    """
    Calculate the Keplerian (analytical) position of an object at a given time.
    
    This uses the cached osculating elements (a, e, i, omega, Omega, MA, epoch)
    to compute where the object should be based purely on two-body orbital mechanics.
    
    Parameters:
        orbital_params: Dictionary containing:
            - a: Semi-major axis (AU)
            - e: Eccentricity
            - i: Inclination (degrees)
            - omega: Argument of periapsis (degrees)  
            - Omega: Longitude of ascending node (degrees)
            - MA: Mean anomaly at epoch (degrees)
            - epoch: Epoch date string (e.g., "2026-01-10 osc.")
        current_datetime: datetime object for the desired time
        rotate_points: Function to rotate points in 3D space
        period_days: the period that belongs to these elements, around the
            same centre (L-431, build 2: orbital_period.drawing_orbit gives
            it); when None, orbital_params['orbital_period_days'], then
            Kepler's third law from a, as before
        
    Returns:
        dict: {'x': float, 'y': float, 'z': float, 'distance': float, 
               'true_anomaly_deg': float, 'calculation_details': str}
        or None if calculation fails
    """
    import numpy as np
    from datetime import datetime
    from constants_new import KNOWN_ORBITAL_PERIODS
    
    try:
        # Extract orbital elements
        a = orbital_params.get('a')
        e = orbital_params.get('e')
        i = orbital_params.get('i', 0)
        omega = orbital_params.get('omega', 0)
        Omega = orbital_params.get('Omega', 0)
        MA_epoch_deg = orbital_params.get('MA')  # Mean anomaly at epoch in degrees
        epoch_str = orbital_params.get('epoch', '')
        
        # Validate required parameters
        if a is None or e is None or MA_epoch_deg is None:
            print(f"[KEPLERIAN POS] Missing required orbital elements (a={a}, e={e}, MA={MA_epoch_deg})", flush=True)
            return None
        
        if e >= 1:
            print(f"[KEPLERIAN POS] Hyperbolic orbit (e={e}) - position calculation not supported", flush=True)
            return None
        
        # Parse epoch date
        # Handle various epoch formats like "2026-01-10 osc." or "2026-01-10"
        epoch_date_str = epoch_str.replace(' osc.', '').strip()
        # (Phase 4 rider) Horizons osculating epochs arrive as
        # '2026-06-10 12:32 osc.' -- the chain previously lacked the
        # '%Y-%m-%d %H:%M' form, so HH:MM epochs failed on every run.
        epoch_datetime = None
        for _fmt in ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M', '%Y-%m-%d'):
            try:
                epoch_datetime = datetime.strptime(epoch_date_str, _fmt)
                break
            except ValueError:
                continue
        if epoch_datetime is None:
            print(f"[KEPLERIAN POS] Could not parse epoch date: {epoch_str}", flush=True)
            return None
        
        # Calculate time elapsed since epoch (in days)
        delta_t_days = (current_datetime - epoch_datetime).total_seconds() / S_PER_DAY
        
        # Get orbital period to calculate mean motion: the period that belongs
        # to these elements when the caller has it (L-431, build 2), then
        # from params, then Kepler's third law
        if period_days is None:
            period_days = orbital_params.get('orbital_period_days')
        if period_days is None:
            # Calculate from semi-major axis using Kepler's 3rd law
            # P^2 = a^3 (for heliocentric, P in years, a in AU)
            period_years = np.sqrt(a**3)
            period_days = period_years * D_PER_JULIAN_YEAR
        
        # Calculate mean motion (radians per day)
        n = 2 * np.pi / period_days
        
        # Calculate current mean anomaly
        MA_epoch_rad = np.radians(MA_epoch_deg)
        MA_current_rad = (MA_epoch_rad + n * delta_t_days) % (2 * np.pi)
        
        # Solve Kepler's equation to get eccentric anomaly
        E = solve_kepler_equation(MA_current_rad, e)
        
        # Convert to true anomaly
        theta = eccentric_to_true_anomaly(E, e)
        
        # Calculate radius at this true anomaly
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        # Position in orbital plane
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = 0.0
        
        # Convert angles to radians for rotation
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        
        # Apply orbital element rotations (same sequence as calculate_exact_apsides)
        # 1. Rotate by argument of periapsis (omega) around z-axis
        x_temp, y_temp, z_temp = rotate_points([x_orbit], [y_orbit], [z_orbit], omega_rad, 'z')
        # 2. Rotate by inclination (i) around x-axis
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        # 3. Rotate by longitude of ascending node (Omega) around z-axis
        x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, Omega_rad, 'z')
        
        # Extract single point
        x = x_final[0]
        y = y_final[0]
        z = z_final[0]
        distance = np.sqrt(x**2 + y**2 + z**2)
        
        # Build calculation details for hover text
        details = (f"Epoch: {epoch_str}<br>"
                   f"Days since epoch: {delta_t_days:.2f}<br>"
                   f"Mean Anomaly: {np.degrees(MA_current_rad):.2f} deg<br>"
                   f"True Anomaly: {np.degrees(theta):.2f} deg")
        
        return {
            'x': x,
            'y': y,
            'z': z,
            'distance': distance,
            'true_anomaly_deg': np.degrees(theta),
            'calculation_details': details
        }
        
    except Exception as ex:
        print(f"[KEPLERIAN POS] Error calculating position: {ex}", flush=True)
        return None


def add_keplerian_position_marker(fig, obj_name, orbital_params, current_datetime, 
                                   rotate_points, center_body='Sun', period_days=None,
                                   offset_au=(0.0, 0.0, 0.0), acc=None, centre_words=None):
    """
    Add a Keplerian (analytical) current position marker to the plot.
    
    This marker shows where the object should be based purely on two-body
    orbital mechanics, calculated from cached osculating elements.
    
    The marker is:
    - White color (to distinguish from object's actual color)
    - Standard circle symbol (consistent with other position markers)
    - Default visibility: legendonly (user can toggle on)
    - Label: "{Object} Keplerian Position"
    
    Parameters:
        fig: Plotly figure object
        obj_name: Name of the object
        orbital_params: Dictionary of orbital elements (from osculating cache)
        current_datetime: datetime for position calculation
        rotate_points: Function to rotate points in 3D space
        center_body: Name of central body (for terminology)
        period_days: the period belonging to orbital_params (L-431, build 2)
        offset_au: where the elements' centre sits in the plot, from the
            plot's centre (orbital_period.drawing_orbit); the marker is
            moved by it, as the drawn ellipse is
        acc: the body's accuracy, so the distance prints to the body's
            digits (L-401); worked out without a record when None
        centre_words: the centre the elements are around, named in the
            hover when it is not the plot's centre
        
    Returns:
        bool: True if marker was added, False otherwise
    """
    import plotly.graph_objects as go
    import numpy as np
    
    # Calculate the Keplerian position
    position = calculate_keplerian_position(orbital_params, current_datetime, rotate_points,
                                            period_days=period_days)
    
    if position is None:
        print(f"[KEPLERIAN POS] Could not calculate position for {obj_name}", flush=True)
        return False
    dx, dy, dz = offset_au
    position['x'] += dx
    position['y'] += dy
    position['z'] += dz
    position['distance'] = float(np.sqrt(position['x']**2 + position['y']**2 + position['z']**2))
    if acc is None:
        acc = _pa.accuracy_for(obj_name, str(center_body))
    
    # Get epoch for label
    epoch_str = orbital_params.get('epoch', 'unknown')
    
    # Format current datetime for hover
    current_str = current_datetime.strftime('%Y-%m-%d %H:%M:%S UTC')
    
    # Build comprehensive hover text
    hover_text = (
        f"<b>{obj_name} Keplerian Position</b><br>"
        f"<i>(Calculated from osculating elements)</i><br>"
        f"<br>"
        f"Current time: {current_str}<br>"
        f"Distance from center: {_pa.distance_text(acc, position['distance'])}<br>"
        + ''.join(line + '<br>' for line in _pa.accuracy_lines(acc))
        + (f"Orbit taken around {centre_words}.<br>" if centre_words else "")
        + f"<br>"
        f"<b>Calculation Details:</b><br>"
        f"{position['calculation_details']}<br>"
        f"<br>"
        f"<i>Note: This is the analytically calculated<br>"
        f"position assuming pure two-body motion.<br>"
        f"Compare with actual position to see<br>"
        f"perturbation effects.</i>"
    )
    
    # Create label
    label = f"Keplerian Position (Epoch: {epoch_str})"
    
    # Add marker to plot
    fig.add_trace(
        go.Scatter3d(
            x=[position['x']],
            y=[position['y']],
            z=[position['z']],
            mode='markers',
            marker=dict(
                size=8,
                color='white',  # White to distinguish from object color
                symbol='circle',  # Standard circle
                line=dict(color='gray', width=1)  # Subtle outline for visibility
            ),
            name=f"{obj_name} {label}",
            text=[hover_text],
            customdata=[f"{obj_name} {label}"],
            hovertemplate='%{text}<extra></extra>',
            showlegend=True,
            visible='legendonly'  # Hidden by default, user can toggle on
        )
    )
    
    print(f"[KEPLERIAN POS] Added marker for {obj_name} at distance {position['distance']:.6f} AU (TA={position['true_anomaly_deg']:.1f} deg)", flush=True)
    return True


# ========== SPACECRAFT ENCOUNTER DETECTION ==========
# Step 3: Pairwise encounter detection for spacecraft approaching any target.
# Append this to the END of apsidal_markers.py (after line 1756).
#
# The existing add_closest_approach_marker finds closest approach to the
# coordinate center (origin). This function finds closest approach between
# TWO objects that are both plotted -- e.g. New Horizons relative to Pluto
# when both have heliocentric positions.

# Source: Jupiter Hill sphere ~0.35 AU (m_J/3m_sun)^(1/3) * a_J; threshold set
# Source+: generously at 0.5 AU to capture all close approaches. Engineering choice, not
# Source+: a physical constant -- see compute_pairwise_encounter() for usage context.
# Encounter threshold: maximum relative distance (AU) to qualify as encounter.
# Jupiter's Hill sphere is ~0.35 AU. Start generous.
ENCOUNTER_THRESHOLD_AU = 0.5


def compute_pairwise_encounter(sc_positions, target_positions, sc_dates, target_dates):
    """
    Find the closest approach between two objects from their position time series.
    
    Both position lists must be in the same coordinate frame (typically heliocentric).
    Dates must be aligned -- same length, same time steps. If not aligned, the function
    uses the intersection of available dates.
    
    Parameters:
        sc_positions:      list of dicts {'x','y','z','vx','vy','vz',...} or None entries
        target_positions:  list of dicts {'x','y','z','vx','vy','vz',...} or None entries
        sc_dates:          list of datetime objects for spacecraft
        target_dates:      list of datetime objects for target
    
    Returns:
        dict or None:
            {
                'date':           datetime at closest approach,
                'date_str':       formatted date string,
                'dist_au':        minimum relative distance in AU,
                'dist_km':        minimum relative distance in km,
                'rel_x':          relative position x (AU) -- spacecraft minus target,
                'rel_y':          relative position y (AU),
                'rel_z':          relative position z (AU),
                'sc_pos':         spacecraft position dict at encounter,
                'target_pos':     target position dict at encounter,
                'v_rel_kms':      relative velocity at encounter (km/s) or None,
                'sc_idx':         index into sc_positions,
                'target_idx':     index into target_positions,
            }
        Returns None if no valid pairwise point found.
    """
    import numpy as np
    from datetime import datetime
    
    AU_PER_DAY_TO_KM_PER_S = KM_PER_AU / 86400.0
    
    if not sc_positions or not target_positions:
        return None
    
    # Build date-indexed lookup for target positions
    # This handles cases where date lists are different lengths or offsets
    target_by_date = {}
    for i, (dt, pos) in enumerate(zip(target_dates, target_positions)):
        if pos is not None and dt is not None:
            # Key by date string (ISO) for matching
            key = dt.isoformat() if hasattr(dt, 'isoformat') else str(dt)
            target_by_date[key] = (i, pos)
    
    if not target_by_date:
        return None
    
    # Find minimum relative distance across all matching dates
    best_dist = float('inf')
    best_result = None
    
    for sc_idx, (sc_dt, sc_pos) in enumerate(zip(sc_dates, sc_positions)):
        if sc_pos is None or sc_dt is None:
            continue
        if sc_pos.get('x') is None:
            continue
        
        # Find matching target date
        sc_key = sc_dt.isoformat() if hasattr(sc_dt, 'isoformat') else str(sc_dt)
        if sc_key not in target_by_date:
            continue
        
        tgt_idx, tgt_pos = target_by_date[sc_key]
        if tgt_pos.get('x') is None:
            continue
        
        # Compute relative distance
        dx = sc_pos['x'] - tgt_pos['x']
        dy = sc_pos['y'] - tgt_pos['y']
        dz = sc_pos['z'] - tgt_pos['z']
        dist = np.sqrt(dx**2 + dy**2 + dz**2)
        
        if dist < best_dist:
            best_dist = dist
            
            # Compute relative velocity if velocity components available
            v_rel = None
            sc_vx = sc_pos.get('vx')
            sc_vy = sc_pos.get('vy')
            sc_vz = sc_pos.get('vz')
            tgt_vx = tgt_pos.get('vx')
            tgt_vy = tgt_pos.get('vy')
            tgt_vz = tgt_pos.get('vz')
            
            if all(v is not None for v in [sc_vx, sc_vy, sc_vz, tgt_vx, tgt_vy, tgt_vz]):
                dvx = sc_vx - tgt_vx
                dvy = sc_vy - tgt_vy
                dvz = sc_vz - tgt_vz
                # Horizons velocities are in AU/day -- convert to km/s
                v_rel = np.sqrt(dvx**2 + dvy**2 + dvz**2) * AU_PER_DAY_TO_KM_PER_S
            
            # Format date
            try:
                date_str = sc_dt.strftime('%Y-%m-%d %H:%M:%S UTC')
            except:
                date_str = str(sc_dt)
            
            best_result = {
                'date': sc_dt,
                'date_str': date_str,
                'dist_au': best_dist,
                'dist_km': best_dist * KM_PER_AU,
                'rel_x': dx,
                'rel_y': dy,
                'rel_z': dz,
                'sc_pos': sc_pos,
                'target_pos': tgt_pos,
                'v_rel_kms': v_rel,
                'sc_idx': sc_idx,
                'target_idx': tgt_idx,
            }
    
    return best_result


def add_encounter_marker(fig, encounter, sc_name, target_name, color_map, obj_info=None):
    """
    Add an encounter marker to a 3D Plotly figure.
    
    Places a white diamond-open marker at the spacecraft position at closest
    approach to the target. Hover text includes distance, velocity, date,
    and mission context if available.
    
    Parameters:
        fig:          Plotly Figure
        encounter:    dict from compute_pairwise_encounter()
        sc_name:      Spacecraft display name (str)
        target_name:  Target body display name (str)
        color_map:    Color lookup function
        obj_info:     Optional spacecraft obj_info dict (for mission_info)
    
    Returns:
        None (modifies fig in place)
    """
    import plotly.graph_objects as go
    
    if encounter is None:
        return
    
    near_term, _ = get_apsidal_terms(target_name)
    
    # Format distance with appropriate precision
    dist_au = encounter['dist_au']
    dist_km = encounter['dist_km']
    
    if dist_au < 0.0001:
        au_str = f"{dist_au:.2e} AU"
    elif dist_au < 0.001:
        au_str = f"{dist_au:.8f} AU"
    else:
        au_str = f"{dist_au:.6f} AU"
    
    if dist_km < 10:
        km_str = f"{dist_km:.2f} km"
    elif dist_km < 1000:
        km_str = f"{dist_km:.1f} km"
    else:
        km_str = f"{dist_km:,.0f} km"
    
    # Build hover text
    lines = [
        f"<b>{sc_name} Encounter with {target_name}</b>",
        f"Closest approach ({near_term})",
        f"Date: {encounter['date_str']}",
        f"Distance: {au_str}",
        f"Distance: {km_str}",
    ]
    
    # Add relative velocity if computed
    v_rel = encounter.get('v_rel_kms')
    if v_rel is not None:
        lines.append(f"Relative velocity: {v_rel:.3f} km/s")
    
    # Add mission context
    if obj_info:
        mission_info = obj_info.get('mission_info', '')
        if mission_info:
            lines.append('')
    #        lines.append(f"<i>{mission_info}</i>")
    
            wrapped = _wrap_hover_text(mission_info, width=55)
            lines.append(f"<i>{wrapped}</i>")

    lines.append('')
    lines.append('<i>Note: Closest sampled point from trajectory data.</i>')
    lines.append('<i>Precision depends on time step resolution.</i>')
    
    hover_text = '<br>'.join(lines)
    
    # Place marker at spacecraft position at encounter
    sc_pos = encounter['sc_pos']
    trace_name = f"{sc_name} {near_term} ({target_name})"
    
    fig.add_trace(
        go.Scatter3d(
            x=[sc_pos['x']],
            y=[sc_pos['y']],
            z=[sc_pos['z']],
            mode='markers',
            marker=dict(
                size=8,
                color='white',
                symbol='diamond-open',  # Distinct from apsidal (square-open) and CAD (square-open white)
                line=dict(color='white', width=2),
            ),
            name=trace_name,
            text=[hover_text],
            customdata=[trace_name],
            hovertemplate='%{text}<extra></extra>',
            showlegend=True,
        )
    )
    
    print(f"[ENCOUNTER] {sc_name} -> {target_name}: {dist_km:,.0f} km "
          f"({au_str}) on {encounter['date_str']}"
          f"{f' at {v_rel:.1f} km/s' if v_rel else ''}", flush=True)
