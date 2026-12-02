"""
idealized_orbits.py - Keplerian orbit ellipse construction and satellite orbit models.
Computes and plots idealized (Keplerian) orbit paths from orbital elements,
with osculating element support for high-accuracy visualization. Handles
elliptical, parabolic, and hyperbolic orbits. Includes specialized models
for planetary satellite systems (Mars, Jupiter, Saturn, Uranus, Neptune)
with proper parent-body-relative coordinate transforms.
The largest computation module (~6,100 lines). Consumed by palomas_orrery.py
for both plot_objects and animate_objects orbit rendering.
Key functions:
    plot_idealized_orbits() - Master orbit renderer for all object types
    add_mean_orbit_trace() - Simple Keplerian ellipse from mean elements
    calculate_*_satellite_elements() - Per-system satellite orbit models
Module updated: June 2026 with Anthropic's Claude Sonnet 4.6
(osculating vs mean element labeling correction in Keplerian orbit hover text)
Module updated: May 2026 with Anthropic's Claude Opus 4.7
(provenance audit; 45 hardcoded AU-in-km values replaced with KM_PER_AU
import from constants_new.py)
Module updated: September 23, 2026 with Anthropic's Claude Opus 5.5
(L-322 Stage D: planet_poles moved to constants_new.py and imported
here; the rotation of a pole into the ecliptic frame reads
EARTH_OBLIQUITY_J2000_DEG, the frame's defining angle, where it typed
23.439291 labelled IAU 2006)
Module updated: September 23, 2026 with Anthropic's Claude Opus 5.5
(L-322 Stage D, patch D3: create_planet_transformation_matrix('Earth')
draws Earth's pole of the plot's date from earth_pole_of_date.py, and
the frame's year-2000 axis when Horizons cannot be reached)
Module updated: October 2, 2026 with Anthropic's Claude Opus 5.5
(L-406: the pole-to-ecliptic matrix is create_pole_transformation_matrix
(ra_deg, dec_deg), so a pole that is not a body's -- the galactic pole
the galactic tide is drawn about -- uses the same construction.
create_planet_transformation_matrix finds the body's pole and calls it;
the arithmetic did not change)
Module updated: October 10, 2026 with Anthropic's Claude Opus 5.5
(L-421: create_pole_transformation_matrix moved unchanged to
pole_frames.py and imported here, so the Hills cloud's orbit sampler can
use it without Plotly or Tk)
Module updated: October 12, 2026 with Anthropic's Claude Opus 5.5
(L-431 build 2, with L-401's second slice. A Sun-centred body's ellipse
is drawn around the same centre as its period, through
orbital_period.drawing_orbit: Sedna's around the solar system's
barycentre, moved so its focus sits there; its markers move with it and
take their dates from the period of the drawn elements, the aphelion's
with that period's error where it is more than a day. The Moon's and the
satellites' periods follow the same fallback order; the typed 27.321661
default is gone. Every orbit hover prints the elements it repeats from
Horizons as given, and every distance or speed it computes by the body
hover's rule and formatter (position_accuracy).)
Module updated: October 13, 2026 with Anthropic's Claude Opus 5.5 (L-431,
after build 2's look: the perihelion osculating orbit's hover carries the
accuracy sentence under its distances, as every other marker's does; and
where the drawn orbit is around another centre (Sedna), the perturbation
block says it compares the Sun-centred elements with the mean ones and
prints them, so its Delta-a is not read against the drawn a.)
Module updated: October 13, 2026 with Anthropic's Claude Opus 5.5 (L-431,
Tony's ruling of the same day: an orbit drawn around another centre than
the Sun gets no osculating-vs-mean comparison, only a sentence saying
why; the "both around the Sun" label is gone.)
Module updated: November 4, 2026 with Anthropic's Claude Opus 5.5 (L-510:
a small body whose database e and the elements to be drawn sit on two
sides of 1 is named, FAILED, and no orbit is drawn for it.)
Module updated: November 4, 2026, afternoon, with Anthropic's Claude Opus
5.5 (L-512, part 1: that side check falls back to the e of the body's
typed elements in orbital_elements.py when JPL's database has no record,
so 6AC4721's orbit is drawn again.)
Module updated: November 6, 2026 with Anthropic's Claude Opus 5.5 (L-509,
its second case, by Tony's ruling of that day: the Pluto-centred view of
Pluto's moons, which draws their orbits distorted, is marked DEPRECATED
at each of its places here -- Mode 2 of the dispatch, the center_id='Pluto'
mode of plot_pluto_barycenter_orbit, add_pluto_barycenter_marker, and the
Pluto branch of plot_satellite_orbit. Nothing this module does changed.)
Module updated: November 29, 2026 with Anthropic's Claude Opus 5.5 (L-560,
the rule's build: every distance an orbit hover computes prints by the rule
"a digit is earned" through position_accuracy; Delta-a and Delta-q take the
place of the distance they differ from; the Moon's analytical orbit, not
taken from JPL, prints four figures with its own sentence.)
Module updated: November 29, 2026, afternoon, with Anthropic's Claude Opus
5.5 (L-560, Tony's ruling of 14:12: a mean orbit's q prints three figures,
the brief's ruling 7; and his of 15:14, every Keplerian q and Q: the
periapsis and apoapsis markers, Xiangliu's, the hyperbolic paths', and
the osculating orbits', with the markers' sentence.)
Module updated: December 1, 2026 with Anthropic's Claude Opus 5.5 (L-536,
Tony's word of that evening: the hovers of Earth's and the Moon's orbits
around their centre of mass print the Moon's measured period with
sentence P through orbital_period's one formatter, where they printed
BINARY_PARAMS's typed 27.321582 as "27.32"; that figure's label,
"Sidereal orbital period", corrected: it is the tropical month.)

Role: computation
Domain: orrery
"""
# idealized_orbits.py
import numpy as np
import math
import plotly.graph_objs as go
import traceback  # Add this import
from datetime import datetime, timedelta
from osculating_cache_manager import get_elements_with_prompt
import position_accuracy as _pa   # L-401: the body hover's formatter
import orbital_period as _op      # L-431: the period's centre and fallback order
import path_or_orbit as _poo      # L-510: no orbit drawn from elements on the wrong side of 1
from constants_new import color_map, KNOWN_ORBITAL_PERIODS, KM_PER_AU, EARTH_OBLIQUITY_J2000_DEG
from constants_new import D_PER_JULIAN_YEAR
from orbital_elements import planetary_params as ORIGINAL_planetary_params
from apsidal_markers import (
    add_perihelion_marker,
    add_apohelion_marker,
    add_actual_apsidal_markers,
    fetch_positions_for_apsidal_dates,
    estimate_hyperbolic_perihelion_date,  # NEW
    compute_apsidal_dates_from_tp,  # NEW 
    add_apsidal_range_note, 
    add_actual_apsidal_markers_enhanced,  # Add this
    calculate_orbital_angle_shift,  # Add this
    create_enhanced_apsidal_hover_text,  # Add this
)
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
# Import orbital element dictionaries from standalone module (no dependencies)
from orbital_elements import planetary_params, parent_planets, planet_tilts
# Planet pole directions (ICRF right ascension and declination, degrees).
# L-322 Stage D (2026-09-23): the dict moved to constants_new.py, which is
# its citation home, and is imported here under the same name. Earth's
# entry there is the frame's own axis, drawn only when the pole of the
# scene's date cannot be fetched.
from constants_new import planet_poles
import numpy as np
from datetime import datetime, timedelta
from utc_clock import utc_now, utc_today, utc_stamp, parse_stamp, HORIZONS_CACHE  # L-504: the clock read as UTC; JPL asked fresh
JUPITER_MOONS = ['Metis', 'Adrastea', 'Amalthea', 'Thebe', 
                 'Io', 'Europa', 'Ganymede', 'Callisto']
# Saturn moons for osculating-only dual orbit system
# Note: Phoebe included - has special Laplace plane transformation in plot_saturn_moon_osculating_orbit()
SATURN_MOONS = ['Pan', 'Daphnis', 'Prometheus', 'Pandora', 'Mimas', 'Enceladus', 
                'Tethys', 'Dione', 'Rhea', 'Titan', 'Hyperion', 'Iapetus', 'Phoebe']
URANUS_MOONS = ['Miranda', 'Ariel', 'Umbriel', 'Titania', 'Oberon', 'Portia', 'Mab'] 
# Neptune moons for osculating-only dual orbit system
# Note: Triton is retrograde (i~157 deg), Nereid highly eccentric (e~0.75) - both work with standard Keplerian
NEPTUNE_MOONS = ['Triton', 'Nereid', 'Naiad', 'Thalassa', 'Despina', 'Galatea', 'Larissa', 'Proteus']
# Pluto moons - osculating-only display (pole RA=132.99 deg far from ecliptic ~270 deg)
# Note: When "Pluto-Charon Barycenter" is center, Charon and Pluto both orbit the barycenter
PLUTO_MOONS = ['Charon', 'Styx', 'Nix', 'Kerberos', 'Hydra']
# For barycenter mode: objects that orbit the Pluto system barycenter
PLUTO_BARYCENTER_ORBITERS = ['Pluto', 'Charon', 'Styx', 'Nix', 'Kerberos', 'Hydra']
# Orcus-Vanth binary system
# Note: When "Orcus-Vanth Barycenter" is center, both Orcus and Vanth orbit the barycenter
# Orcus-Vanth has the HIGHEST mass ratio (16%) of any known planet/dwarf planet system!
ORCUS_BARYCENTER_ORBITERS = ['Orcus', 'Vanth']
# TNO (Trans-Neptunian Object) satellite systems - osculating only
# These use JPL satellite ephemeris solutions (not small body solutions)
PATROCLUS_BARYCENTER_ORBITERS = ['Patroclus', 'Menoetius']
ERIS_MOONS = ['Dysnomia']
GONGGONG_MOONS = ['Xiangliu']
ORCUS_MOONS = ['Vanth']
QUAOAR_MOONS = ['Weywot']
HAUMEA_MOONS = ["Hi'iaka", 'Namaka']
MAKEMAKE_MOONS = ['MK2']
TNO_MOONS = ERIS_MOONS + HAUMEA_MOONS + MAKEMAKE_MOONS + GONGGONG_MOONS + ORCUS_MOONS + QUAOAR_MOONS
def get_planet_perturbation_note(obj_name, orbit_source="Keplerian"):
    """
    Get appropriate perturbation note for planet's Keplerian orbit hover text.
    
    Parameters:
        obj_name (str): Name of the planet/object
        orbit_source (str): Either "Keplerian" or "osculating"
    
    Returns:
        str: HTML-formatted perturbation note
    """
    if orbit_source == "osculating":
        # For osculating orbits - generic perturbation note
        return (
            "<br><br><i>Osculating orbit 'kisses' actual position at epoch,<br>"
            "then diverges as perturbations accumulate from:<br>"
            "* Gravitational tugs from other planets<br>"
            "* Solar oblateness (equatorial bulge effect)<br>"
            "<br>It fits only the present position, not past or future positions.</i>"
        )
    
    # For Keplerian orbits - planet-specific perturbations
    perturbation_notes = {
        'Mercury': (
            "<br><br><i>Keplerian orbit uses osculating (instantaneous) elements at epoch.<br>"
            "Major perturbations from:<br>"
            "* Venus and Jupiter gravitational tugs<br>"
            "* Relativistic precession (+43 arcsec/century)<br>"
            "  - Einstein's General Relativity effect<br>"
            "* High eccentricity amplifies perturbations</i>"
        ),
        'Venus': (
            "<br><br><i>Keplerian orbit uses osculating (instantaneous) elements at epoch.<br>"
            "Major perturbations from:<br>"
            "* Earth and Jupiter gravitational tugs<br>"
            "* Nearly circular orbit (e ~ 0.007)<br>"
            "* Most stable inner planet orbit</i>"
        ),
        'Earth': (
            "<br><br><i>Keplerian orbit uses osculating (instantaneous) elements at epoch.<br>"
            "Major perturbations from:<br>"
            "* Moon's gravitational influence<br>"
            "* Jupiter and Venus gravitational tugs<br>"
            "* Axial precession (25,772 year cycle)</i>"
        ),
        'Mars': (
            "<br><br><i>Keplerian orbit uses osculating (instantaneous) elements at epoch.<br>"
            "Major perturbations from:<br>"
            "* Jupiter gravitational tugs (largest)<br>"
            "* Earth and Venus effects<br>"
            "* Eccentricity varies 0.000-0.140 over ~2 Myr</i>"
        ),
        'Jupiter': (
            "<br><br><i>Keplerian orbit uses osculating (instantaneous) elements at epoch.<br>"
            "Major perturbations from:<br>"
            "* Saturn gravitational interaction<br>"
            "* Great Inequality (900-year cycle)<br>"
            "* Dominates inner solar system dynamics</i>"
        ),
        'Saturn': (
            "<br><br><i>Keplerian orbit uses osculating (instantaneous) elements at epoch.<br>"
            "Major perturbations from:<br>"
            "* Jupiter gravitational interaction<br>"
            "* Great Inequality (900-year cycle)<br>"
            "* 5:2 resonance with Jupiter</i>"
        ),
        'Uranus': (
            "<br><br><i>Keplerian orbit uses osculating (instantaneous) elements at epoch.<br>"
            "Major perturbations from:<br>"
            "* Jupiter and Saturn gravitational tugs<br>"
            "* Neptune interaction<br>"
            "* Extreme axial tilt (98 deg)</i>"
        ),
        'Neptune': (
            "<br><br><i>Keplerian orbit uses osculating (instantaneous) elements at epoch.<br>"
            "Major perturbations from:<br>"
            "* Jupiter and Saturn gravitational tugs<br>"
            "* Uranus interaction<br>"
            "* 3:2 resonance captures Pluto</i>"
        ),
        'Pluto': (
            "<br><br><i>Keplerian orbit uses osculating (instantaneous) elements at epoch.<br>"
            "Major perturbations from:<br>"
            "* Neptune 3:2 mean motion resonance<br>"
            "* High eccentricity (e ~ 0.25)<br>"
            "* High inclination (i ~ 17 deg)</i>"
        ),
    }
    
    # Default for other objects (asteroids, comets, etc.)
    default_note = (
        "<br><br><i>Keplerian orbit uses osculating (instantaneous) elements at epoch.<br>"
        "Subject to gravitational perturbations from planets.</i>"
    )
    
    return perturbation_notes.get(obj_name, default_note)
def get_mean_vs_osculating_assessment(obj_name, osc_params, mean_params, acc=None,
                                      drawn_around=None):
    """
    Compare osculating vs mean orbital elements and return perturbation assessment HTML.
    
    The difference between osculating (instantaneous) and mean (long-term average)
    elements reveals how much an object's orbit is being perturbed right now.
    For most planets, the difference is tiny (stable orbits). For comets near
    Jupiter or the Moon under solar perturbation, the difference can be dramatic.
    
    Parameters:
        obj_name (str): Object name
        osc_params (dict): Current osculating parameters (a, e, i, omega, Omega)
        mean_params (dict): Mean parameters from orbital_elements.py
        drawn_around (str): the centre's words, given when the drawn orbit
            is around another centre than the Sun (Sedna, around the solar
            system's center of mass). No comparison is printed then, only
            a sentence saying why (Tony's ruling, 2026-10-13). The stored
            "mean" elements are JPL's elements around the Sun at its orbit
            solution's epoch (Sedna's, 2018); around the Sun such a body's
            elements move with the Sun's own wobble about the center of
            mass, which the planets cause by pulling on the Sun, so the
            difference would mostly show that, not a change in the body's
            path.
    
    Returns:
        str: HTML-formatted perturbation assessment, or empty string if not available
    """
    if not mean_params:
        return ""
    # FIXED (L-431, Tony's ruling of 2026-10-13): an orbit drawn around the
    # solar system's center of mass gets no osculating-vs-mean comparison.
    # The first fix (patch_L431_7) labelled the comparison "both around
    # the Sun"; that made it clearer but not true, so it is removed.
    if drawn_around:
        return ("<br><br><b>Perturbation (osculating vs mean):</b> not shown."
                f"<br>This orbit is drawn around {drawn_around}."
                "<br>Compared around the Sun, the difference would mostly show"
                "<br>the Sun's own wobble, not a change in this body's path.")
    
    osc_e = osc_params.get('e', 0)
    mean_e = mean_params.get('e', 0)
    osc_a = osc_params.get('a', 0)
    mean_a = mean_params.get('a', 0)
    osc_i = osc_params.get('i', 0)
    mean_i = mean_params.get('i', 0)
    
    # Calculate deltas
    delta_e = osc_e - mean_e
    delta_i = osc_i - mean_i
    
    # Eccentricity assessment (use absolute difference since e can cross 1.0)
    if mean_e != 0:
        pct_e = abs(delta_e / mean_e * 100)
    else:
        pct_e = abs(delta_e) * 100  # Fallback for circular orbits
    
    if pct_e < 1:
        qual_e = "minimal perturbation"
    elif pct_e < 5:
        qual_e = "moderate perturbation"
    elif pct_e < 20:
        qual_e = "strong perturbation"
    else:
        qual_e = "extreme perturbation"
    
    # Semi-major axis assessment
    delta_a_text = ""
    if mean_a != 0 and osc_a != 0:
        # For hyperbolic orbits (negative a), compare magnitudes
        if mean_a < 0 or osc_a < 0:
            # Near-parabolic: a can swing wildly, report q (perihelion distance) instead
            osc_q = abs(osc_a) * abs(osc_e - 1)
            mean_q = abs(mean_a) * abs(mean_e - 1)
            delta_q = osc_q - mean_q
            delta_a_text = f"<br>Delta-q: {'+' if delta_q >= 0 else ''}{_pa.au_text(acc, delta_q, of_au=mean_q)}"
        else:
            delta_a = osc_a - mean_a
            pct_a = abs(delta_a / mean_a * 100)
            delta_a_text = f"<br>Delta-a: {'+' if delta_a >= 0 else ''}{_pa.au_text(acc, delta_a, of_au=mean_a)} ({pct_a:.1f}%)"
    
    epoch_str = mean_params.get('epoch', 'N/A')
    
    assessment = (
        f"<br><br><b>Perturbation (osculating vs mean):</b>"
        f"<br>Delta-e: {delta_e:+.8f} ({qual_e})"
        f"{delta_a_text}"
        f"<br>Delta-i: {delta_i:+.4f} deg"
        f"<br>Mean epoch: {epoch_str}"
    )
    
    return assessment
def add_mean_orbit_trace(fig, obj_name, mean_params, color_func):
    """
    Add a mean orbit trace from orbital_elements.py (JPL epoch solution).
    
    Mean elements represent the long-term average orbit, smoothing out
    short-period perturbations from planetary encounters. Comparing the
    mean orbit to the osculating (instantaneous) orbit visually reveals
    perturbation effects:
    
    - Planets: mean and osculating nearly overlap (orbital stability)
    - Comets near perihelion: can differ dramatically (Jupiter perturbations)  
    - Moon: significant variation (solar perturbations on lunar orbit)
    - Near-parabolic objects: osculating e oscillates around mean e,
      sometimes elliptical, sometimes hyperbolic -- same object, different story
    
    Parameters:
        fig: Plotly figure
        obj_name (str): Object name
        mean_params (dict): Mean parameters from ORIGINAL_planetary_params
        color_func: Color mapping function
    
    Returns:
        bool: True if trace was added, False if skipped
    """
    if not mean_params:
        return False
    
    mean_a = mean_params.get('a', 0)
    mean_e = mean_params.get('e', 0)
    mean_i = mean_params.get('i', 0)
    mean_omega = mean_params.get('omega', 0)
    mean_Omega = mean_params.get('Omega', 0)
    epoch_str = mean_params.get('epoch', 'N/A')
    
    if mean_a == 0:
        return False
    
    try:
        if mean_e > 1:
            # Hyperbolic mean orbit
            x_mean, y_mean, z_mean, q_mean = generate_hyperbolic_orbit_points(
                mean_a, mean_e, mean_i, mean_omega, mean_Omega, rotate_points
            )
            orbit_type = "Hyperbolic"
            # A mean orbit's q: three figures (the brief's ruling 7; Tony,
            # 2026-11-29, 14:12).
            orbit_info = f"q={_pa.orbit_au_text(_pa.accuracy_for(obj_name, 'Sun'), q_mean)}"
        elif mean_e >= 0:
            # Elliptical mean orbit
            if mean_e > 0.99:
                theta_first = np.linspace(0, np.pi, 181)
                theta_second = np.linspace(np.pi, 2*np.pi, 181)[1:]
                theta = np.concatenate([theta_first, theta_second])
            else:
                theta = np.linspace(0, 2*np.pi, 360)
            
            r = mean_a * (1 - mean_e**2) / (1 + mean_e * np.cos(theta))
            x_orbit = r * np.cos(theta)
            y_orbit = r * np.sin(theta)
            z_orbit = np.zeros_like(theta)
            
            i_rad = np.radians(mean_i)
            omega_rad = np.radians(mean_omega)
            Omega_rad = np.radians(mean_Omega)
            
            x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, omega_rad, 'z')
            x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
            x_mean, y_mean, z_mean = rotate_points(x_temp, y_temp, z_temp, Omega_rad, 'z')
            
            orbit_type = "Elliptical"
            orbit_info = f"a={_pa.as_given(mean_a)} AU"
        else:
            return False
        
        # Build hover text
        hover_text = (
            f"{obj_name} Mean Orbit (Epoch: {epoch_str})"
            f"<br>{orbit_type}: e={_pa.as_given(mean_e)}, {orbit_info}"
            f"<br>i={mean_i:.2f} deg"
            f"<br><br><i>Mean elements = JPL long-term solution."
            f"<br>Compare with osculating orbit to see perturbation effects.</i>"
        )
                
        mean_legend_group = f"{obj_name}_mean_orbit"
        fig.add_trace(
            go.Scatter3d(
                x=x_mean,
                y=y_mean,
                z=z_mean,
                mode='lines',
                line=dict(dash='longdash', width=1.5, color='white'),
                name=f"{obj_name} Mean Orbit (Epoch: {epoch_str})",
                hoverinfo='skip',
                legendgroup=mean_legend_group,
                visible='legendonly',
                showlegend=True
            )
        )
        # Single info marker for mean orbit (opposite perihelion for clarity)
        mean_info_idx = 3 * len(x_mean) // 4  # 270 deg, opposite Keplerian info marker
        fig.add_trace(
            go.Scatter3d(
                x=[x_mean[mean_info_idx]],
                y=[y_mean[mean_info_idx]],
                z=[z_mean[mean_info_idx]],
                mode='markers',
                marker=dict(size=8, color='white', symbol='cross',
                            opacity=1.0, line=dict(color='white', width=2)),
                name='',
                text=[hover_text],
                customdata=[f"{obj_name} Mean Orbit"],
                hovertemplate='%{text}<extra></extra>',
                legendgroup=mean_legend_group,
                visible='legendonly',
                showlegend=False
            )
        )
        print(f"  Added mean orbit trace for {obj_name} (e={mean_e:.6f}, {orbit_type}, epoch={epoch_str})", flush=True)
        return True
        
    except Exception as err:
        print(f"  [WARN] Could not add mean orbit for {obj_name}: {err}", flush=True)
        return False
# this function adjusts the orbital elements for phobos and deimos based on perturbations
def calculate_mars_satellite_elements(date, satellite_name):
    """
    Calculate time-varying orbital elements for Mars satellites
    Similar to your Moon implementation but with Mars-specific perturbations
    """
    # Calculate days since revision date of ephemeris for Phobos and Deimos
    base_epoch = datetime(2025, 6, 2, 0, 0, 0)
    # Calculate days since the base epoch (NOT J2000!)
    d = (date - base_epoch).days
    
    # Base elements
    if satellite_name == 'Phobos':
        a_base = 0.000062682  # AU
        e_base = 0.0151
        i_base = 1.082
        omega_base = 216.3
        Omega_base = 169.2
        
        # Mars equatorial bulge-induced precession rates (much faster than Moon)
        omega_rate = 27.0 / 365.25  # degrees/day (apsidal precession)
        Omega_rate = -158.0 / 365.25  # degrees/day (node regression)
        
        # Tidal acceleration (Phobos spiraling inward)
        # Semi-major axis decreases by ~1.8 cm/year
        a_secular = -1.8e-5 / KM_PER_AU / 365.25 * d  # AU change
        
    elif satellite_name == 'Deimos':
        a_base = 0.0001568
        e_base = 0.00033
        i_base = 1.791
        omega_base = 0.0
        Omega_base = 54.4
        
        # Slower precession rates for more distant Deimos
        omega_rate = 0.84 / 365.25  # degrees/day
        Omega_rate = -7.6 / 365.25  # degrees/day
        
        # Minimal tidal effects
        a_secular = 0
    
    # Apply secular changes
    omega = (omega_base + omega_rate * d) % 360.0
    Omega = (Omega_base + Omega_rate * d) % 360.0
    a = a_base + a_secular
    
    # Could add periodic perturbations like you do for Moon
    # Solar perturbations, Mars librations, etc.
    
    return {
        'a': a,
        'e': e_base,  # Could add eccentricity variations
        'i': i_base,  # Could add inclination oscillations
        'omega': omega,
        'Omega': Omega
    }
    
def calculate_jupiter_satellite_elements(date, satellite_name):
    """
    Calculate time-varying orbital elements for Jupiter satellites.
    
    Base elements are in Jupiter equatorial frame.
    Follows same pattern as Mars satellites.
    
    Parameters:
        date: datetime object for calculation epoch
        satellite_name: Name of Jupiter moon
        
    Returns:
        dict: Orbital elements with time-varying Omega and omega
    """
    from datetime import datetime
    
    base_epoch = datetime(2025, 11, 22, 0, 0, 0)
    d = (date - base_epoch).days
    
    # Base elements in Jupiter equatorial frame
    if satellite_name == 'Io':
        a_base, e_base, i_base = 0.002819, 0.0041, 0.05
        omega_base, Omega_base = 49.1, 0.0
    elif satellite_name == 'Europa':
        a_base, e_base, i_base = 0.004486, 0.0094, 0.47
        omega_base, Omega_base = 85.2, 0.0
    elif satellite_name == 'Ganymede':
        a_base, e_base, i_base = 0.007155, 0.0013, 0.18
        omega_base, Omega_base = 192.4, 0.0
    elif satellite_name == 'Callisto':
        a_base, e_base, i_base = 0.012585, 0.0074, 0.19
        omega_base, Omega_base = 52.6, 0.0
    elif satellite_name == 'Metis':
        a_base, e_base, i_base = 0.000856, 0.0002, 0.06
        omega_base, Omega_base = 0.0, 0.0
    elif satellite_name == 'Adrastea':
        a_base, e_base, i_base = 0.000864, 0.0015, 0.03
        omega_base, Omega_base = 0.0, 0.0
    elif satellite_name == 'Amalthea':
        a_base, e_base, i_base = 0.001217, 0.0032, 0.37
        omega_base, Omega_base = 0.0, 0.0
    elif satellite_name == 'Thebe':
        a_base, e_base, i_base = 0.001486, 0.0175, 1.08
        omega_base, Omega_base = 0.0, 0.0
    else:
        print(f"Warning: No base elements defined for {satellite_name}", flush=True)
        return None
    
    # Precession rates (placeholders - can be refined later)
    omega_rate = 0.0 / 365.25
    Omega_rate = 0.0 / 365.25
    
    omega = (omega_base + omega_rate * d) % 360.0
    Omega = (Omega_base + Omega_rate * d) % 360.0
    
    return {'a': a_base, 'e': e_base, 'i': i_base, 'omega': omega, 'Omega': Omega}
def calculate_saturn_satellite_elements(date, satellite_name):
    """
    Calculate time-varying orbital elements for Saturn satellites.
    
    Base elements are in Saturn equatorial frame.
    Follows same pattern as Jupiter satellites.
    """
    from datetime import datetime
    
    base_epoch = datetime(2025, 11, 23, 0, 0, 0)
    d = (date - base_epoch).days
    
    # Base elements from orbital_elements.py (JPL Horizons derived)
    if satellite_name == 'Mimas':
        a_base, e_base, i_base = 0.001242, 0.0196, 1.572
        omega_base, Omega_base = 160.4, 66.2
    elif satellite_name == 'Enceladus':
        a_base, e_base, i_base = 0.001587, 0.0047, 0.009
        omega_base, Omega_base = 119.5, 0.0
    elif satellite_name == 'Tethys':
        a_base, e_base, i_base = 0.001970, 0.001, 1.091
        omega_base, Omega_base = 335.3, 273.0
    elif satellite_name == 'Dione':
        a_base, e_base, i_base = 0.002525, 0.0022, 0.0
        omega_base, Omega_base = 116.0, 0.0
    elif satellite_name == 'Rhea':
        a_base, e_base, i_base = 0.003524, 0.0010, 0.333
        omega_base, Omega_base = 44.3, 133.7
    elif satellite_name == 'Titan':
        a_base, e_base, i_base = 0.008168, 0.0288, 0.306
        omega_base, Omega_base = 78.3, 78.6
    elif satellite_name == 'Hyperion':
        a_base, e_base, i_base = 0.010033, 0.0232, 0.615
        omega_base, Omega_base = 214.0, 87.1
    elif satellite_name == 'Iapetus':
        a_base, e_base, i_base = 0.02380, 0.0283, 7.489
        omega_base, Omega_base = 254.5, 86.5
    else:
        print(f"Warning: No base elements defined for {satellite_name}", flush=True)
        return None
    
    omega_rate = 0.0 / 365.25
    Omega_rate = 0.0 / 365.25
    
    omega = (omega_base + omega_rate * d) % 360.0
    Omega = (Omega_base + Omega_rate * d) % 360.0
    
    return {'a': a_base, 'e': e_base, 'i': i_base, 'omega': omega, 'Omega': Omega}
def test_mars_rotations(satellite_name, planetary_params, color, fig=None):     # test function only
    """Test multiple rotation combinations to find the best alignment"""
    if fig is None:
        fig = go.Figure()
    
    try:
        # Get orbital parameters
        if satellite_name not in planetary_params:
            print(f"Error: No orbital parameters found for {satellite_name}", flush=True)
            return fig
            
        orbital_params = planetary_params[satellite_name]
        
        # Extract orbital elements
        a = orbital_params.get('a', 0)
        e = orbital_params.get('e', 0)
        i = orbital_params.get('i', 0)
        omega = orbital_params.get('omega', 0)
        Omega = orbital_params.get('Omega', 0)
        
        # Generate ellipse in orbital plane
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        # Convert angles to radians
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        # Test several different rotation combinations
        rotations = [
            {"name": "Basic", "z1": Omega_rad, "x": i_rad, "z2": omega_rad, "extra": None},
            {"name": "Mars Tilt +", "z1": Omega_rad, "x": i_rad, "z2": omega_rad, 
             "extra": {"axis": 'x', "angle": np.radians(25.19)}},
            {"name": "Mars Tilt -", "z1": Omega_rad, "x": i_rad, "z2": omega_rad, 
             "extra": {"axis": 'x', "angle": np.radians(-25.19)}},
            {"name": "Mars Y", "z1": Omega_rad, "x": i_rad, "z2": omega_rad, 
             "extra": {"axis": 'y', "angle": np.radians(35.4)}},
            {"name": "Mars Z", "z1": Omega_rad, "x": i_rad, "z2": omega_rad, 
             "extra": {"axis": 'z', "angle": np.radians(49.58)}},
            {"name": "Y+Z", "z1": Omega_rad, "x": i_rad, "z2": omega_rad, 
             "extra": [{"axis": 'y', "angle": np.radians(35.4)}, 
                     {"axis": 'z', "angle": np.radians(49.58)}]},
            {"name": "Z+X", "z1": Omega_rad, "x": i_rad, "z2": omega_rad, 
             "extra": [{"axis": 'z', "angle": np.radians(49.58)}, 
                     {"axis": 'x', "angle": np.radians(25.19)}]},
        ]
        
        # Define line styles for each rotation
        styles = ["solid", "dash", "dot", "dashdot", "longdash", "longdashdot", "longdashdotdot"]
        
        # Apply each rotation combination
        for idx, rot in enumerate(rotations):
            # Apply standard orbital element rotations
            x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, rot["z1"], 'z')
            x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, rot["x"], 'x')
            x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, rot["z2"], 'z')
            
            # Apply extra rotations if specified
            if rot["extra"]:
                if isinstance(rot["extra"], list):
                    # Apply multiple extra rotations
                    for extra_rot in rot["extra"]:
                        x_temp, y_temp, z_temp = rotate_points(
                            x_temp, y_temp, z_temp, 
                            extra_rot["angle"], extra_rot["axis"]
                        )
                else:
                    # Apply single extra rotation
                    x_temp, y_temp, z_temp = rotate_points(
                        x_temp, y_temp, z_temp, 
                        rot["extra"]["angle"], rot["extra"]["axis"]
                    )
            
            # Add trace to figure
            line_style = styles[idx % len(styles)]
            
            fig.add_trace(
                go.Scatter3d(
                    x=x_temp,
                    y=y_temp,
                    z=z_temp,
                    mode='lines',
                    line=dict(dash=line_style, width=1, color=color),
                    name=f"{satellite_name} {rot['name']}",
                    legendgroup=f"{satellite_name} {rot['name']}",
                    hoverinfo='skip',
                    showlegend=True
                )
            )
            # Info marker at midpoint of arc
            info_idx = min(len(x_temp) // 2, len(x_temp) - 1)
            fig.add_trace(go.Scatter3d(
                x=[x_temp[info_idx]], y=[y_temp[info_idx]], z=[z_temp[info_idx]],
                mode='markers',
                marker=dict(size=6, color=color, opacity=0.9,
                            symbol='cross', line=dict(color='white', width=1)),
                name='',
                legendgroup=f"{satellite_name} {rot['name']}",
                text=[f"{satellite_name} {rot['name']}"],
                customdata=[f"{satellite_name} {rot['name']}"],
                hovertemplate='%{text}<extra></extra>',
                showlegend=False
            ))
        
        return fig
    
    except Exception as e:
        print(f"Error testing Mars rotations for {satellite_name}: {e}", flush=True)
        return fig
def test_uranus_equatorial_transformations(satellite_name, planetary_params, color, fig=None):
    # DEAD CODE -- Uranus equatorial->ecliptic pole-vector experiment (this is the L683-718 transform the
    #              v21 handoff mistook for the live producer). The LIVE Uranus moon path is
    #              plot_uranus_moon_osculating_orbit (ecliptic Horizons elements, NO pole transform). 0 live callers (verified 2026-06-01, Opus 4.8). Retained for reference, not removed.
    """Test transformations assuming orbital elements are in Uranus's equatorial plane"""
    if fig is None:
        fig = go.Figure()
    
    try:
        # Get orbital parameters
        if satellite_name not in planetary_params:
            print(f"Error: No orbital parameters found for {satellite_name}", flush=True)
            return fig
            
        orbital_params = planetary_params[satellite_name]
        
        # Extract orbital elements
        a = orbital_params.get('a', 0)
        e = orbital_params.get('e', 0)
        i = orbital_params.get('i', 0)
        omega = orbital_params.get('omega', 0)
        Omega = orbital_params.get('Omega', 0)
        
        # Generate ellipse in orbital plane
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        # Convert angles to radians
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        
        # Standard orbital element rotation sequence - this gives us the orbit in Uranus's equatorial plane
        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, Omega_rad, 'z')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, omega_rad, 'z')
        
        # Now transform from Uranus's equatorial frame to ecliptic frame
        # Get Uranus's pole orientation
        uranus_pole = planet_poles['Uranus']
        ra_pole = np.radians(uranus_pole['ra'])
        dec_pole = np.radians(uranus_pole['dec'])
        
        # Calculate pole vector
        sin_dec = np.sin(dec_pole)
        cos_dec = np.cos(dec_pole)
        sin_ra = np.sin(ra_pole)
        cos_ra = np.cos(ra_pole)
        
        # Pole vector
        x_pole = cos_dec * cos_ra
        y_pole = cos_dec * sin_ra
        z_pole = sin_dec
        
        # Normalize the pole vector
        pole_norm = np.sqrt(x_pole**2 + y_pole**2 + z_pole**2)
        x_pole /= pole_norm
        y_pole /= pole_norm
        z_pole /= pole_norm
        
        print(f"Uranus pole vector: [{x_pole:.4f}, {y_pole:.4f}, {z_pole:.4f}]", flush=True)
        
        # Transform from equatorial to ecliptic
        # Step 1: First rotation to get the pole's projection onto the XY plane aligned with the X-axis
        phi = np.arctan2(y_pole, x_pole)
        x_rot1, y_rot1, z_rot1 = rotate_points(x_temp, y_temp, z_temp, -phi, 'z')  # Note the negative sign
        
        # Step 2: Second rotation to align the pole with the Z-axis
        theta = np.arccos(z_pole)
        x_rot2, y_rot2, z_rot2 = rotate_points(x_rot1, y_rot1, z_rot1, -theta, 'y')  # Note the negative sign
        
        # Step 3: Third rotation to fix the orientation
        x_final, y_final, z_final = rotate_points(x_rot2, y_rot2, z_rot2, phi, 'z')
        
        # Add trace to figure
        fig.add_trace(
            go.Scatter3d(
                x=x_final,
                y=y_final,
                z=z_final,
                mode='lines',
                line=dict(dash='solid', width=2, color=color),
                name=f"{satellite_name} Equatorial Transform",
                legendgroup=f"{satellite_name} Equatorial Transform",
                hoverinfo='skip',
                showlegend=True
            )
        )
        # Info marker at midpoint of arc
        info_idx = min(len(x_final) // 2, len(x_final) - 1)
        fig.add_trace(go.Scatter3d(
            x=[x_final[info_idx]], y=[y_final[info_idx]], z=[z_final[info_idx]],
            mode='markers',
            marker=dict(size=6, color=color, opacity=0.9,
                        symbol='cross', line=dict(color='white', width=1)),
            name='',
            legendgroup=f"{satellite_name} Equatorial Transform",
            text=[f"{satellite_name} Equatorial Transform"],
            customdata=[f"{satellite_name} Equatorial Transform"],
            hovertemplate='%{text}<extra></extra>',
            showlegend=False
        ))
        
        return fig
        
    except Exception as e:
        print(f"Error in test_uranus_equatorial_transformations: {e}", flush=True)
        traceback.print_exc()
        return fig
def test_uranus_rotation_combinations(satellite_name, planetary_params, color, fig=None):
    # DEAD CODE -- Uranus rotation-combination experiment; superseded by the osculating-ecliptic moon path.
    #              0 live callers (verified 2026-06-01, Opus 4.8). Retained for reference, not removed.
    """Test multiple rotation combinations for Uranus satellites systematically"""
    if fig is None:
        fig = go.Figure()
    
    try:
        # Get orbital parameters
        if satellite_name not in planetary_params:
            print(f"Error: No orbital parameters found for {satellite_name}", flush=True)
            return fig
            
        orbital_params = planetary_params[satellite_name]
        
        # Extract orbital elements
        a = orbital_params.get('a', 0)
        e = orbital_params.get('e', 0)
        i = orbital_params.get('i', 0)
        omega = orbital_params.get('omega', 0)
        Omega = orbital_params.get('Omega', 0)
        
        # Generate ellipse in orbital plane
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        # Convert angles to radians
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        
        # Standard orbital element rotation sequence
        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, Omega_rad, 'z')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, omega_rad, 'z')
        
        # Styles for different combinations
        styles = ["solid", "dash", "dot", "dashdot", "longdash", "longdashdot"]
        
        # Uranus's axial tilt value
        tilt = planet_tilts['Uranus']  # 97.77 degrees
        tilt_rad = np.radians(tilt)
        neg_tilt_rad = np.radians(-tilt)
        
        # Test combinations
        combinations = [
            {"name": "X+", "axis": 'x', "angle": tilt_rad},
            {"name": "X-", "axis": 'x', "angle": neg_tilt_rad},
            {"name": "Y+", "axis": 'y', "angle": tilt_rad},
            {"name": "Y-", "axis": 'y', "angle": neg_tilt_rad},
            {"name": "Z+", "axis": 'z', "angle": tilt_rad},
            {"name": "Z-", "axis": 'z', "angle": neg_tilt_rad},
            # Try some composite rotations
            {"name": "X+Y+", "rotations": [
                {"axis": 'x', "angle": tilt_rad},
                {"axis": 'y', "angle": tilt_rad}
            ]},
            {"name": "X+Z+", "rotations": [
                {"axis": 'x', "angle": tilt_rad},
                {"axis": 'z', "angle": tilt_rad}
            ]},
            {"name": "90X", "axis": 'x', "angle": np.radians(90)},
            {"name": "90Y", "axis": 'y', "angle": np.radians(90)}
        ]
        
        # Plot each combination
        for idx, combo in enumerate(combinations):
            x_rotated, y_rotated, z_rotated = x_temp.copy(), y_temp.copy(), z_temp.copy()
            
            if "rotations" in combo:
                # Apply multiple rotations in sequence
                for rot in combo["rotations"]:
                    x_rotated, y_rotated, z_rotated = rotate_points(
                        x_rotated, y_rotated, z_rotated, 
                        rot["angle"], rot["axis"]
                    )
            else:
                # Apply single rotation
                x_rotated, y_rotated, z_rotated = rotate_points(
                    x_rotated, y_rotated, z_rotated, 
                    combo["angle"], combo["axis"]
                )
            
            # Add trace to figure
            style = styles[idx % len(styles)]
            
            fig.add_trace(
                go.Scatter3d(
                    x=x_rotated,
                    y=y_rotated,
                    z=z_rotated,
                    mode='lines',
                    line=dict(dash=style, width=1, color=color),
                    name=f"{satellite_name} {combo['name']}",
                    legendgroup=f"{satellite_name} {combo['name']}",
                    hoverinfo='skip',
                    showlegend=True
                )
            )
            # Info marker at midpoint of arc
            info_idx = min(len(x_rotated) // 2, len(x_rotated) - 1)
            fig.add_trace(go.Scatter3d(
                x=[x_rotated[info_idx]], y=[y_rotated[info_idx]], z=[z_rotated[info_idx]],
                mode='markers',
                marker=dict(size=6, color=color, opacity=0.9,
                            symbol='cross', line=dict(color='white', width=1)),
                name='',
                legendgroup=f"{satellite_name} {combo['name']}",
                text=[f"{satellite_name} {combo['name']}"],
                customdata=[f"{satellite_name} {combo['name']}"],
                hovertemplate='%{text}<extra></extra>',
                showlegend=False
            ))
        
        return fig
        
    except Exception as e:
        print(f"Error in test_uranus_rotation_combinations: {e}", flush=True)
        traceback.print_exc()
        return fig
def debug_planet_transformation(planet_name):
    # DEAD CODE -- Debug printer. Reachable ONLY via the dead debug chain
    #              (debug_satellite_systems -> debug_mars_moons -> here). Dead by chain; 0 live callers (verified 2026-06-01, Opus 4.8). Retained for reference, not removed.
    """Print detailed information about the transformation for a specific planet"""
    print(f"\n==== DEBUG: {planet_name} Transformation ====", flush=True)
    
    # Get the planet's axial tilt
    tilt = planet_tilts.get(planet_name, 0)
    print(f"Axial tilt: {tilt} degrees", flush=True)
    
    # Simple tilt matrix
    tilt_rad = np.radians(tilt)
    simple_matrix = np.array([
        [1, 0, 0],
        [0, np.cos(tilt_rad), -np.sin(tilt_rad)],
        [0, np.sin(tilt_rad), np.cos(tilt_rad)]
    ])
    print("\nSimple tilt matrix:", flush=True)
    print(simple_matrix, flush=True)
    
    # If we have pole data, calculate the complex matrix
    if planet_name in planet_poles:
        pole = planet_poles[planet_name]
        ra_pole = np.radians(pole['ra'])
        dec_pole = np.radians(pole['dec'])
        
        print(f"\nPole direction: RA = {pole['ra']} deg, Dec = {pole['dec']} deg", flush=True)
        
        # Calculate pole vector
        sin_dec = np.sin(dec_pole)
        cos_dec = np.cos(dec_pole)
        sin_ra = np.sin(ra_pole)
        cos_ra = np.cos(ra_pole)
        
        x_pole = cos_dec * cos_ra
        y_pole = cos_dec * sin_ra
        z_pole = sin_dec
        
        print(f"Pole vector: [{x_pole:.4f}, {y_pole:.4f}, {z_pole:.4f}]", flush=True)
        
        # Calculate node vector
        node_denom = np.sqrt(x_pole**2 + y_pole**2)
        if node_denom > 0:
            x_node = -y_pole / node_denom
            y_node = x_pole / node_denom
            z_node = 0
            
            print(f"Node vector: [{x_node:.4f}, {y_node:.4f}, {z_node:.4f}]", flush=True)
            
            # Create basis vectors
            z_basis = np.array([x_pole, y_pole, z_pole])
            x_basis = np.array([x_node, y_node, z_node])
            y_basis = np.cross(z_basis, x_basis)
            
            print(f"X basis: [{x_basis[0]:.4f}, {x_basis[1]:.4f}, {x_basis[2]:.4f}]", flush=True)
            print(f"Y basis: [{y_basis[0]:.4f}, {y_basis[1]:.4f}, {y_basis[2]:.4f}]", flush=True)
            print(f"Z basis: [{z_basis[0]:.4f}, {z_basis[1]:.4f}, {z_basis[2]:.4f}]", flush=True)
            
            # Construct transformation matrix
            complex_matrix = np.vstack((x_basis, y_basis, z_basis)).T
            print("\nComplex transformation matrix:", flush=True)
            print(complex_matrix, flush=True)
            
            # Calculate the angle between simple and complex transformations
            # by comparing the transformed z-axis
            z_axis = np.array([0, 0, 1])
            simple_z = np.dot(simple_matrix, z_axis)
            complex_z = np.dot(complex_matrix, z_axis)
            
            dot_product = np.dot(simple_z, complex_z)
            angle = np.arccos(min(1, max(-1, dot_product))) * 180 / np.pi
            
            print(f"\nAngle between simple and complex transformations: {angle:.2f} deg", flush=True)
        else:
            print("Cannot calculate node vector (pole is directly aligned with Z-axis)", flush=True)
def debug_mars_moons(satellites_data, parent_planets):
    # DEAD CODE -- Mars-system debug. Reachable ONLY from dead root debug_satellite_systems; also calls
    #              debug_planet_transformation. Dead by chain; 0 live callers (verified 2026-06-01, Opus 4.8). Retained for reference, not removed.          # test function only
    """Special debug function for Mars and its moons"""
    print("\n==== MARS SYSTEM DEBUG ====", flush=True)
    
    # Print Mars' axial tilt and pole direction
    debug_planet_transformation('Mars')
    
    # Print orbital elements for Mars' moons
    mars_moons = parent_planets.get('Mars', [])
    for moon in mars_moons:
        if moon in satellites_data:
            params = satellites_data[moon]
            print(f"\n{moon} orbital elements:", flush=True)
            for key, value in params.items():
                print(f"  {key}: {value}")
    
    # Test if the moons' inclinations are relative to:
    # 1. Mars' equator
    # 2. Mars' orbital plane
    # 3. The ecliptic
    print("\nInclination references analysis:", flush=True)
    
    # Mars' axial tilt to the ecliptic
    mars_tilt = np.radians(planet_tilts['Mars'])
    
    for moon in mars_moons:
        if moon in satellites_data:
            params = satellites_data[moon]
            i = params.get('i', 0)
            i_rad = np.radians(i)
            
            # If inclination is relative to Mars' equator,
            # then the true inclination to the ecliptic would be:
            i_to_ecliptic = np.arccos(np.cos(i_rad) * np.cos(mars_tilt) - 
                                       np.sin(i_rad) * np.sin(mars_tilt)) * 180/np.pi
            
            # If inclination is relative to the ecliptic,
            # then the true inclination to Mars' equator would be:
            i_to_equator = np.arccos(np.cos(i_rad) * np.cos(mars_tilt) + 
                                      np.sin(i_rad) * np.sin(mars_tilt)) * 180/np.pi
            
            print(f"\n{moon}:", flush=True)
            print(f"  Stated inclination: {i} deg", flush=True)
            print(f"  If relative to Mars' equator, inclination to ecliptic would be ~{i_to_ecliptic:.2f} deg", flush=True)
            print(f"  If relative to ecliptic, inclination to Mars' equator would be ~{i_to_equator:.2f} deg", flush=True)
def compare_transformation_methods(fig, satellites_data, parent_planets):       # test function only
    """Plot orbits with different transformation methods for comparison"""
    
    # Plot Mars moons with all transformation methods
    for moon in parent_planets.get('Mars', []):
        if moon in satellites_data:
            for method in ["none", "simple", "complex"]:
                plot_satellite_orbit(
                    moon, 
                    satellites_data[moon],
                    'Mars',
                    color_map('Mars'),  # Call the function with planet name
                    fig,
                    debug=True,
                    transform_method=method
                )
    
    # Plot Jupiter moons with all transformation methods
    for moon in ['Io', 'Europa', 'Ganymede', 'Callisto']:  # Just the main moons
        if moon in satellites_data:
            for method in ["none", "simple", "complex"]:
                plot_satellite_orbit(
                    moon, 
                    satellites_data[moon],
                    'Jupiter',
                    color_map('Jupiter'),  # Changed brackets [] to parentheses ()
                    fig,
                    debug=True,
                    transform_method=method
                )
    
    return fig
def test_mars_negative_tilt(fig, satellites_data):          # test function only
    """Test hypothesis that Mars needs a negative tilt application"""
    
    # Mars moons
    for moon in ['Phobos', 'Deimos']:
        if moon in satellites_data:
            # Extract orbital elements
            params = satellites_data[moon]
            a = params.get('a', 0)
            e = params.get('e', 0)
            i = params.get('i', 0)
            omega = params.get('omega', 0)
            Omega = params.get('Omega', 0)
            
            # Standard orbital transformation
            theta = np.linspace(0, 2*np.pi, 360)
            r = a * (1 - e**2) / (1 + e * np.cos(theta))
            
            x_orbit = r * np.cos(theta)
            y_orbit = r * np.sin(theta)
            z_orbit = np.zeros_like(theta)
            
            i_rad = np.radians(i)
            omega_rad = np.radians(omega)
            Omega_rad = np.radians(Omega)
            
            # Standard rotation sequence
            x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, Omega_rad, 'z')
            x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
            x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, omega_rad, 'z')
            
            # Try NEGATIVE tilt for Mars
            tilt_rad = np.radians(-planet_tilts['Mars'])
            x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, tilt_rad, 'x')
            
            # Add to figure
            fig.add_trace(
                go.Scatter3d(
                    x=x_final,
                    y=y_final,
                    z=z_final,
                    mode='lines',
                    line=dict(dash='solid', width=2, color='purple'),
                    name=f"{moon} (Negative Tilt Test)",
                    legendgroup=f"{moon} (Negative Tilt Test)",
                    hoverinfo='skip',
                    showlegend=True
                )
            )
            # Info marker at midpoint of arc
            info_idx = min(len(x_final) // 2, len(x_final) - 1)
            fig.add_trace(go.Scatter3d(
                x=[x_final[info_idx]], y=[y_final[info_idx]], z=[z_final[info_idx]],
                mode='markers',
                marker=dict(size=6, color=color, opacity=0.9,
                            symbol='cross', line=dict(color='white', width=1)),
                name='',
                legendgroup=f"{moon} (Negative Tilt Test)",
                text=[f"{moon} (Negative Tilt Test)"],
                customdata=[f"{moon} (Negative Tilt Test)"],
                hovertemplate='%{text}<extra></extra>',
                showlegend=False
            ))
    
    return fig
def debug_satellite_systems():
    # DEAD CODE -- DEAD ROOT of the debug chain: no callers and no __main__ block in this module. Calls
    #              debug_mars_moons + debug_planet_transformation (both dead by chain). 0 live callers (verified 2026-06-01, Opus 4.8). Retained for reference, not removed.
    fig = go.Figure()
    
    # Print transformation matrices
    debug_planet_transformation('Mars')
    debug_planet_transformation('Jupiter')
    
    # Special debug for Mars
    debug_mars_moons(planetary_params, parent_planets)
    
    # Compare transformation methods
    fig = compare_transformation_methods(fig, planetary_params, parent_planets)
    
    # Test negative tilt for Mars
    fig = test_mars_negative_tilt(fig, planetary_params)
    
    # Configure the layout
    fig.update_layout(
        title="Satellite System Transformation Debug",
        scene=dict(
            aspectmode='data'
        )
    )
    
    fig.show()
def _shift_apsides(apsides, off):
    """
    Apsides moved by off, the place of the orbit's own centre in the plot
    (orbital_period.drawing_orbit; L-431 build 2), so the markers sit on
    the drawn ellipse. Each keeps 'q_or_Q', its distance from that centre,
    and 'distance' is left as it was.
    """
    for key in ('periapsis', 'apoapsis'):
        p = (apsides or {}).get(key)
        if p:
            p['q_or_Q'] = p['distance']
            p['x'] = p['x'] + off[0]
            p['y'] = p['y'] + off[1]
            p['z'] = p['z'] + off[2]
    return apsides


def _plotted_r(p):
    """A marker's distance from the plot's centre, where it is drawn."""
    return math.sqrt(p['x'] ** 2 + p['y'] ** 2 + p['z'] ** 2)


def _around_line(orbit, symbol):
    """One line naming the centre q or Q is measured from, when that is not
    the plot's centre (L-431 build 2); empty otherwise."""
    if orbit and any(orbit.get('offset_au') or ()) and orbit.get('label'):
        return f"<br>{symbol} is measured from {orbit['label']}."
    return ""


def _accuracy_tail(acc):
    """The body hover's sentence under a marker's distances (L-401)."""
    return ''.join('<br>' + line for line in _pa.accuracy_lines(acc))


def _orbit_tail(acc, distance_au):
    """The markers' sentence under a Keplerian q or Q, three figures (the
    brief's ruling 7; Tony, 2026-11-29, 14:12 and 15:14)."""
    return ''.join('<br>' + line for line in _pa.orbit_accuracy_lines(acc, distance_au))


def rotate_points(x, y, z, angle, axis='z'):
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
def plot_jupiter_moon_osculating_orbit(fig, satellite_name, date, color, show_apsidal_markers=False):
    """
    Plot osculating orbit for Jupiter satellites.
    
    CRITICAL: Jupiter moon osculating elements are in ECLIPTIC frame (J2000.0)
    This is DIFFERENT from analytical elements which are in Jupiter equatorial frame.
    
    Pattern follows Mars moons:
    - Analytical: Parent equatorial [OK] ecliptic (needs rotation)
    - Osculating: Already in ecliptic (NO rotation!)
    
    Special case: Thebe shows anomalous behavior (i_osc ~ i_analytical)
    
    Parameters:
        fig: Plotly figure to add trace to
        satellite_name: Name of Jupiter moon ('Io', 'Europa', etc.)
        date: Date for osculating elements
        color: Orbit color
        show_apsidal_markers: Whether to show apsides (not implemented yet)
        
    Returns:
        Updated figure with osculating orbit trace
    """
    # Jupiter moon Horizons IDs
    JUPITER_MOON_IDS = {
        'Metis': '516',
        'Adrastea': '515',
        'Amalthea': '505',
        'Thebe': '514',
        'Io': '501',
        'Europa': '502',
        'Ganymede': '503',
        'Callisto': '504'
    }
    
    horizons_id = JUPITER_MOON_IDS.get(satellite_name)
    if not horizons_id:
        print(f"Warning: No Horizons ID for {satellite_name}", flush=True)
        return fig
    
    try:
        # Load from cache (pre-fetch already prompted user, so just use cache)
        # This matches Mars moons pattern - don't fetch again!
        from osculating_cache_manager import load_cache
        
        print(f"\n[OSCULATING] Loading cached elements for {satellite_name}...", flush=True)
        
        cache = load_cache()
        
        # Check if we have cached elements
        if satellite_name in cache:
            elements = cache[satellite_name]['elements']
            epoch = elements.get('epoch', f"{date.strftime('%Y-%m-%d')}")
            print(f"  [OK] Using cached osculating elements (epoch: {epoch})", flush=True)
        elif satellite_name in planetary_params:
            # Fallback to hardcoded analytical elements
            elements = planetary_params[satellite_name]
            epoch = 'analytical'
            print(f"  [WARN] Using fallback analytical elements from planetary_params", flush=True)
        else:
            print(f"  [WARN] No elements available for {satellite_name}, skipping orbit plot", flush=True)
            return fig
        # Extract elements
        a = elements.get('a', 0)  # AU
        e = elements.get('e', 0)
        i = elements.get('i', 0)  # degrees - ECLIPTIC FRAME!
        omega = elements.get('omega', 0)  # degrees
        Omega = elements.get('Omega', 0)  # degrees
        epoch = elements.get('epoch', 'unknown')
       
        print(f"\nPlotting osculating orbit for {satellite_name}", flush=True)
        print(f"  Inclination: {i:.4f} deg (ecliptic frame)", flush=True)
        print(f"  Epoch: {epoch}", flush=True)
        
        # Generate orbit points
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        
        # Convert to radians
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        
        # CRITICAL: Osculating elements rotation sequence
        # Different from analytical! (omega, i, Omega vs Omega, i, omega)
        # This is the "inside-out" sequence
        
        # 1. Argument of periapsis (omega) around z-axis
        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, omega_rad, 'z')
        
        # 2. Inclination (i) around x-axis
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        
        # 3. Longitude of ascending node (Omega) around z-axis
        x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, Omega_rad, 'z')
        
        # CRITICAL: NO Jupiter rotation!
        # Osculating elements already in ecliptic frame
        # (Except possibly Thebe - see special handling below)
        
        # Special case for Thebe (anomalous behavior)
        if satellite_name == 'Thebe':
            # Thebe's osculating i ~ 1.18 deg suggests Jupiter equatorial frame
            # Apply Jupiter rotation like analytical orbit
            jupiter_tilt = np.radians(3.13)
            # x_final, y_final, z_final = rotate_points(x_final, y_final, z_final, jupiter_tilt, 'y')
            # Commented out for now - test both ways
            print(f"  Note: Thebe shows anomalous reference frame behavior", flush=True)
        
        # Create educational hover text
        osculating_note = (
            "<br><br><i>Osculating orbit uses instantaneous elements<br>"
            "from JPL Horizons at specific epoch.<br>"
            "Shows exact orbital state at epoch time.<br>"
            "<br>Incorporates all physical effects:<br>"
            "* Jupiter equatorial bulge gravitational field (largest effect)<br>"
            "* Solar perturbations<br>"
            "* Other Galilean moon perturbations<br>"
            "* Tidal effects<br>"
            "<br>Reference frame: Ecliptic J2000.0<br>"
            "No Jupiter rotation applied</i>"
        )
        
        hover_text_osc = (
            f"<b>{satellite_name} Osculating Orbit</b><br>"
            f"JPL Horizons snapshot<br>"
            f"Epoch: {epoch}<br>"
            f"a={_pa.as_given(a)} AU<br>"
            f"e={_pa.as_given(e)}<br>"
            f"i={_pa.as_given(i)} deg (ecliptic)"
            f"{osculating_note}"
        )
        
        # Add dashed line to plot
        fig.add_trace(go.Scatter3d(
            x=x_final,
            y=y_final,
            z=z_final,
            mode='lines',
            line=dict(color=color, width=2, dash='dash'),
            name=f'{satellite_name} Osculating Orbit (Epoch: {epoch})',
            legendgroup=f'{satellite_name} Osculating Orbit (Epoch: {epoch})',
            hoverinfo='skip',
            showlegend=True
        ))
        # Info marker at midpoint of arc
        info_idx = min(len(x_final) // 2, len(x_final) - 1)
        fig.add_trace(go.Scatter3d(
            x=[x_final[info_idx]], y=[y_final[info_idx]], z=[z_final[info_idx]],
            mode='markers',
            marker=dict(size=6, color=color, opacity=0.9,
                        symbol='cross', line=dict(color='white', width=1)),
            name='',
            legendgroup=f'{satellite_name} Osculating Orbit (Epoch: {epoch})',
            text=[hover_text_osc],
            customdata=[f'{satellite_name} Osculating Orbit (Epoch: {epoch})'],
            hovertemplate='%{text}<extra></extra>',
            showlegend=False
        ))
        
        print(f"  [OK] Osculating orbit plotted (ecliptic frame, no Jupiter rotation)", flush=True)
        
        return fig
        
    except Exception as e:
        print(f"Error plotting osculating orbit for {satellite_name}: {e}", flush=True)
        import traceback
        traceback.print_exc()
        return fig
def plot_saturn_moon_osculating_orbit(fig, satellite_name, date, color, show_apsidal_markers=False):
    """
    Plot osculating orbit for Saturn satellites.
    
    CRITICAL: Saturn moon osculating elements are in ECLIPTIC frame (J2000.0)
    This is DIFFERENT from analytical elements which are in Saturn equatorial frame.
    NO Saturn rotation applied to osculating orbits!
    """
    
    SATURN_MOON_IDS = {
        'Pan': '618',
        'Daphnis': '635',
        'Prometheus': '616',
        'Pandora': '617',
        'Mimas': '601',
        'Enceladus': '602',
        'Tethys': '603',
        'Dione': '604',
        'Rhea': '605',
        'Titan': '606',
        'Hyperion': '607',
        'Iapetus': '608',
        'Phoebe': '609'  # Retrograde irregular - has special Laplace plane transformation
    }
    horizons_id = SATURN_MOON_IDS.get(satellite_name)
    if not horizons_id:
        print(f"Warning: No Horizons ID for {satellite_name}", flush=True)
        return fig
    
    try:
        from osculating_cache_manager import load_cache
        
        print(f"\n[OSCULATING] Loading cached elements for {satellite_name}...", flush=True)
        cache = load_cache()
        
        if satellite_name in cache:
            elements = cache[satellite_name]['elements']
            print(f"  [OK] Using cached osculating elements", flush=True)
        elif satellite_name == 'Daphnis':
            # Daphnis special case - no ephemeris after 2018-01-17
            print(f"  [WARN] Daphnis: JPL ephemeris ends 2018-01-17 (Cassini mission end)", flush=True)
            print(f"  [WARN] No current osculating elements available", flush=True)
            
            # Add informational marker at approximate Keeler Gap location
            daphnis_a = 0.0009124  # Approximate semi-major axis in AU
            
            # Create informational hover text
            daphnis_info = (
                f"<b>Daphnis (S/2005 S1)</b><br>"
                f"Keeler Gap moon - ~8 km diameter<br>"
                f"a ~ 136,500 km (0.000912 AU)<br>"
                f"Period: ~0.594 days<br>"
                f"<br><i>[WARN] JPL ephemeris limited to 2018-01-17<br>"
                f"(Cassini mission end). Current orbital<br>"
                f"elements unavailable. Discovered 2005.</i>"
            )
            
            # Add a single point marker at approximate location (not a full orbit)
            # This is informational only - shows where Daphnis should be
            fig.add_trace(go.Scatter3d(
                x=[daphnis_a], y=[0], z=[0],
                mode='markers',
                marker=dict(size=4, color=color, symbol='x'),
                name=f'Daphnis (no current ephemeris)',
                text=[daphnis_info],
                hovertemplate='%{text}<extra></extra>',
                showlegend=True
            ))
            print(f"  [OK] Added Daphnis informational marker", flush=True)
            return fig
        else:
            print(f"  Warning: No osculating elements in cache for {satellite_name}", flush=True)
            return fig
        
        a = elements.get('a', 0)
        e = elements.get('e', 0)
        i = elements.get('i', 0)
        omega = elements.get('omega', 0)
        Omega = elements.get('Omega', 0)
        epoch = elements.get('epoch', 'unknown')
       
        print(f"  Plotting osculating: i={i:.4f} deg (ecliptic), epoch={epoch}", flush=True)
        
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        
        # Rotation sequence: omega, i, Omega (inside-out for osculating)
        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, omega_rad, 'z')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, Omega_rad, 'z')
        
        # NO Saturn rotation - osculating already in ecliptic!
        # (Saturn analytical orbits not shown due to reference frame complexity)        
        if satellite_name == 'Phoebe':
            hover_text_osc = (
                f"<b>{satellite_name} Osculating Orbit</b><br>"
                f"Epoch: {epoch}<br>"
                f"a={_pa.as_given(a)} AU, e={_pa.as_given(e)}<br>"
                f"i={_pa.as_given(i)} deg (retrograde, J2000 ecliptic)<br>"
                f"omega={_pa.as_given(omega)} deg, Omega={_pa.as_given(Omega)} deg<br>"
                f"<br><i>Phoebe: Irregular retrograde satellite<br>"
                f"Period: ~550 days | Discovered: 1899<br>"
                f"Osculating elements from JPL Horizons.</i>"
            )
        else:
            hover_text_osc = (
                f"<b>{satellite_name} Osculating Orbit</b><br>"
                f"Epoch: {epoch}<br>"
                f"a={_pa.as_given(a)} AU, e={_pa.as_given(e)}<br>"
                f"i={_pa.as_given(i)} deg (J2000 ecliptic)<br>"
                f"omega={_pa.as_given(omega)} deg, Omega={_pa.as_given(Omega)} deg<br>"
                f"<br><i>Osculating = instantaneous Keplerian fit<br>"
                f"from JPL Horizons orbital elements.<br>"
                f"Saturn analytical orbits not shown due to<br>"
                f"reference frame complexity (pole RA=40.58 deg).</i>"
            )
        fig.add_trace(go.Scatter3d(
            x=x_final, y=y_final, z=z_final,
            mode='lines',
            line=dict(color=color, width=2, dash='dash'),
            name=f'{satellite_name} Osculating Orbit (Epoch: {epoch})',
            legendgroup=f'{satellite_name} Osculating Orbit (Epoch: {epoch})',
            hoverinfo='skip',
            showlegend=True
        ))
        # Info marker at midpoint of arc
        info_idx = min(len(x_final) // 2, len(x_final) - 1)
        fig.add_trace(go.Scatter3d(
            x=[x_final[info_idx]], y=[y_final[info_idx]], z=[z_final[info_idx]],
            mode='markers',
            marker=dict(size=6, color=color, opacity=0.9,
                        symbol='cross', line=dict(color='white', width=1)),
            name='',
            legendgroup=f'{satellite_name} Osculating Orbit (Epoch: {epoch})',
            text=[hover_text_osc],
            customdata=[f'{satellite_name} Osculating Orbit (Epoch: {epoch})'],
            hovertemplate='%{text}<extra></extra>',
            showlegend=False
        ))
        
        print(f"  [OK] Osculating orbit plotted (ecliptic frame)", flush=True)
        return fig
        
    except Exception as e:
        print(f"Error plotting osculating orbit for {satellite_name}: {e}", flush=True)
        import traceback
        traceback.print_exc()
        return fig
def plot_uranus_moon_osculating_orbit(fig, satellite_name, date, color, show_apsidal_markers=False):
    """
    Plot osculating orbit for Uranus satellites.
    
    CRITICAL: Uranus moon osculating elements are in ECLIPTIC frame (J2000.0)
    No planet-specific rotation needed - standard Keplerian sequence only.
    
    Uranus's extreme axial tilt (97.77 deg) and pole RA (257.43 deg) make analytical
    reference frame transformations extremely complex. Osculating elements from
    JPL Horizons are already in ecliptic frame and provide excellent alignment.
    
    Following Saturn pattern: osculating-only approach.
    """
    
    URANUS_MOON_IDS = {
        'Miranda': '705',
        'Ariel': '701',
        'Umbriel': '702',
        'Titania': '703',
        'Oberon': '704',
        'Portia': '712',
        'Mab': '726'
    }
    horizons_id = URANUS_MOON_IDS.get(satellite_name)
    if not horizons_id:
        print(f"Warning: No Horizons ID for {satellite_name}", flush=True)
        return fig
    
    try:
        from osculating_cache_manager import load_cache
        
        print(f"\n[OSCULATING] Loading cached elements for {satellite_name}...", flush=True)
        cache = load_cache()
        
        if satellite_name in cache:
            elements = cache[satellite_name]['elements']
            print(f"  [OK] Using cached osculating elements", flush=True)
        else:
            print(f"  Warning: No osculating elements in cache for {satellite_name}", flush=True)
            print(f"  Hint: Use osculating cache manager to fetch from JPL Horizons (ID: {horizons_id})", flush=True)
            return fig
        
        a = elements.get('a', 0)
        e = elements.get('e', 0)
        i = elements.get('i', 0)
        omega = elements.get('omega', 0)
        Omega = elements.get('Omega', 0)
        epoch = elements.get('epoch', 'unknown')
       
        print(f"  Plotting osculating: i={i:.4f} deg (ecliptic), epoch={epoch}", flush=True)
        
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        
        # Standard Keplerian rotation sequence: omega, i, Omega
        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, omega_rad, 'z')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, Omega_rad, 'z')
        
        # NO Uranus rotation - osculating already in ecliptic!
        # (Uranus analytical orbits not shown due to extreme 98 deg tilt complexity)
        
        hover_text_osc = (
            f"<b>{satellite_name} Osculating Orbit</b><br>"
            f"Epoch: {epoch}<br>"
            f"a={_pa.as_given(a)} AU, e={_pa.as_given(e)}<br>"
            f"i={_pa.as_given(i)} deg (J2000 ecliptic)<br>"
            f"omega={_pa.as_given(omega)} deg, Omega={_pa.as_given(Omega)} deg<br>"
            f"<br><i>Osculating = instantaneous Keplerian fit<br>"
            f"from JPL Horizons orbital elements.<br>"
            f"Uranus analytical orbits not shown due to<br>"
            f"extreme axial tilt (97.77 deg) complexity.</i>"
        )
        fig.add_trace(go.Scatter3d(
            x=x_final, y=y_final, z=z_final,
            mode='lines',
            line=dict(color=color, width=2, dash='dash'),
            name=f'{satellite_name} Osculating Orbit (Epoch: {epoch})',
            legendgroup=f'{satellite_name} Osculating Orbit (Epoch: {epoch})',
            hoverinfo='skip',
            showlegend=True
        ))
        # Info marker at midpoint of arc
        info_idx = min(len(x_final) // 2, len(x_final) - 1)
        fig.add_trace(go.Scatter3d(
            x=[x_final[info_idx]], y=[y_final[info_idx]], z=[z_final[info_idx]],
            mode='markers',
            marker=dict(size=6, color=color, opacity=0.9,
                        symbol='cross', line=dict(color='white', width=1)),
            name='',
            legendgroup=f'{satellite_name} Osculating Orbit (Epoch: {epoch})',
            text=[hover_text_osc],
            customdata=[f'{satellite_name} Osculating Orbit (Epoch: {epoch})'],
            hovertemplate='%{text}<extra></extra>',
            showlegend=False
        ))
        
        print(f"  [OK] Osculating orbit plotted (ecliptic frame)", flush=True)
        return fig
        
    except Exception as e:
        print(f"Error plotting osculating orbit for {satellite_name}: {e}", flush=True)
        import traceback
        traceback.print_exc()
        return fig
def plot_neptune_moon_osculating_orbit(fig, satellite_name, date, color, show_apsidal_markers=False):
    """
    Plot osculating orbit for Neptune satellites.
    
    CRITICAL: Neptune moon osculating elements are in ECLIPTIC frame (J2000.0)
    No planet-specific rotation needed - standard Keplerian sequence only.
    
    Neptune's pole RA (299.36 deg) is ~29 deg from ecliptic pole, and Triton's retrograde
    orbit makes analytical transformations complex. Osculating elements from JPL
    Horizons are already in ecliptic frame and handle retrograde orbits automatically.
    
    Following Saturn/Uranus pattern: osculating-only approach.
    
    Special moons:
    - Triton: Retrograde (i~157 deg) - largest, doomed to break up in ~3.6 billion years
    - Nereid: Highly eccentric (e~0.75) - captured object
    """
    
    NEPTUNE_MOON_IDS = {
        'Triton': '801',
        'Nereid': '802',
        'Naiad': '803',
        'Thalassa': '804',
        'Despina': '805',
        'Galatea': '806',
        'Larissa': '807',
        'Proteus': '808'
    }
    horizons_id = NEPTUNE_MOON_IDS.get(satellite_name)
    if not horizons_id:
        print(f"Warning: No Horizons ID for {satellite_name}", flush=True)
        return fig
    
    try:
        from osculating_cache_manager import load_cache
        
        print(f"\n[OSCULATING] Loading cached elements for {satellite_name}...", flush=True)
        cache = load_cache()
        
        if satellite_name in cache:
            elements = cache[satellite_name]['elements']
            print(f"  [OK] Using cached osculating elements", flush=True)
        else:
            print(f"  Warning: No osculating elements in cache for {satellite_name}", flush=True)
            print(f"  Hint: Use osculating cache manager to fetch from JPL Horizons (ID: {horizons_id})", flush=True)
            return fig
        
        a = elements.get('a', 0)
        e = elements.get('e', 0)
        i = elements.get('i', 0)
        omega = elements.get('omega', 0)
        Omega = elements.get('Omega', 0)
        epoch = elements.get('epoch', 'unknown')
       
        print(f"  Plotting osculating: i={i:.4f} deg (ecliptic), epoch={epoch}", flush=True)
        
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        
        # Standard Keplerian rotation sequence: omega, i, Omega
        # Retrograde orbits (i > 90 deg) handled automatically
        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, omega_rad, 'z')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, Omega_rad, 'z')
        
        # NO Neptune rotation - osculating already in ecliptic!
        
        # Special hover text for Triton and Nereid
        if satellite_name == 'Triton':
            hover_text_osc = (
                f"<b>{satellite_name} Osculating Orbit</b><br>"
                f"Epoch: {epoch}<br>"
                f"a={_pa.as_given(a)} AU, e={_pa.as_given(e)}<br>"
                f"i={_pa.as_given(i)} deg (retrograde, J2000 ecliptic)<br>"
                f"omega={_pa.as_given(omega)} deg, Omega={_pa.as_given(Omega)} deg<br>"
                f"<br><i>Triton: Neptune's largest moon<br>"
                f"Retrograde orbit - likely captured Kuiper Belt object<br>"
                f"Spiraling inward, will break up in ~3.6 billion years<br>"
                f"(Like Phobos around Mars!)</i>"
            )
        elif satellite_name == 'Nereid':
            hover_text_osc = (
                f"<b>{satellite_name} Osculating Orbit</b><br>"
                f"Epoch: {epoch}<br>"
                f"a={_pa.as_given(a)} AU, e={_pa.as_given(e)}<br>"
                f"i={_pa.as_given(i)} deg (J2000 ecliptic)<br>"
                f"omega={_pa.as_given(omega)} deg, Omega={_pa.as_given(Omega)} deg<br>"
                f"<br><i>Nereid: Highly eccentric orbit (e~0.75)<br>"
                f"Most eccentric known moon in solar system<br>"
                f"Likely perturbed by Triton's capture</i>"
            )
        else:
            hover_text_osc = (
                f"<b>{satellite_name} Osculating Orbit</b><br>"
                f"Epoch: {epoch}<br>"
                f"a={_pa.as_given(a)} AU, e={_pa.as_given(e)}<br>"
                f"i={_pa.as_given(i)} deg (J2000 ecliptic)<br>"
                f"omega={_pa.as_given(omega)} deg, Omega={_pa.as_given(Omega)} deg<br>"
                f"<br><i>Osculating = instantaneous Keplerian fit<br>"
                f"from JPL Horizons orbital elements.<br>"
                f"Neptune analytical orbits not shown due to<br>"
                f"pole orientation and Triton complexity.</i>"
            )
        fig.add_trace(go.Scatter3d(
            x=x_final, y=y_final, z=z_final,
            mode='lines',
            line=dict(color=color, width=2, dash='dash'),
            name=f'{satellite_name} Osculating Orbit (Epoch: {epoch})',
            legendgroup=f'{satellite_name} Osculating Orbit (Epoch: {epoch})',
            hoverinfo='skip',
            showlegend=True
        ))
        # Info marker at midpoint of arc
        info_idx = min(len(x_final) // 2, len(x_final) - 1)
        fig.add_trace(go.Scatter3d(
            x=[x_final[info_idx]], y=[y_final[info_idx]], z=[z_final[info_idx]],
            mode='markers',
            marker=dict(size=6, color=color, opacity=0.9,
                        symbol='cross', line=dict(color='white', width=1)),
            name='',
            legendgroup=f'{satellite_name} Osculating Orbit (Epoch: {epoch})',
            text=[hover_text_osc],
            customdata=[f'{satellite_name} Osculating Orbit (Epoch: {epoch})'],
            hovertemplate='%{text}<extra></extra>',
            showlegend=False
        ))
        
        print(f"  [OK] Osculating orbit plotted (ecliptic frame)", flush=True)
        return fig
        
    except Exception as e:
        print(f"Error plotting osculating orbit for {satellite_name}: {e}", flush=True)
        import traceback
        traceback.print_exc()
        return fig
def plot_pluto_barycenter_orbit(fig, object_name, date, color, show_apsidal_markers=False, center_id='Pluto'):
    """
    Plot osculating orbit for objects in Pluto binary system.
    
    Supports TWO center modes:
    1. center_id='Pluto' - Traditional view, moons orbit Pluto.
       DEPRECATED (L-509, obsolete code, its second case; Tony's ruling
       of 2026-11-06): it draws the moons' orbits distorted. Unchanged,
       marked; removed when the Pluto room is built or L-509's talk
       rules. Mode 2 is the one kept.
    2. center_id='Pluto-Charon Barycenter' - Binary view, ALL objects orbit barycenter
    
    When "Pluto-Charon Barycenter" is the center:
    - Pluto orbits the barycenter (tiny orbit ~0.0000137 AU)
    - Charon orbits the barycenter (larger orbit ~0.000117 AU, same period)
    - Other moons orbit the barycenter (wider orbits)
    
    All osculating elements from JPL Horizons are in ECLIPTIC frame (J2000.0).
    
    Binary System Parameters (from New Horizons):
    - Total separation: 19,596 km = 0.000131 AU
    - Period: 6.387 days (both tidally locked)
    - Mass ratio: M_Charon/M_Pluto = 0.122
    - Barycenter: 2,035 km from Pluto center (OUTSIDE Pluto's 1,188 km radius!)
    - System inclination to ecliptic: ~119.6 deg (retrograde)
    """
    
    # Horizons IDs for Pluto system objects
    PLUTO_SYSTEM_IDS = {
        'Pluto': '999',    # Body center (orbits barycenter in Mode 3)
        'Charon': '901',   # Largest moon (binary partner)
        'Styx': '905',     # Tiny irregular
        'Nix': '902',      # Elongated
        'Kerberos': '904', # Dark surface
        'Hydra': '903'     # Most distant
    }
    
    # Binary system physical parameters (from New Horizons mission)
    BINARY_PARAMS = {
        'separation_au': 0.000131,        # 19,596 km total separation
        'period_days': 6.387,             # Orbital period
        'mass_ratio': 0.122,              # M_Charon / M_Pluto
        'eccentricity': 0.0002,           # Nearly circular
        # Fallback angular elements (only used if cache unavailable)
        'inclination_ecliptic': 119.6,    # To J2000 ecliptic (retrograde)
        'Omega_ecliptic': 223.0,          # Longitude of ascending node (approximate)
        'omega': 0.0,                     # Argument of periapsis (circular orbit)
    }
    
    mass_ratio = BINARY_PARAMS['mass_ratio']
    separation = BINARY_PARAMS['separation_au']
    horizons_id = PLUTO_SYSTEM_IDS.get(object_name)
    if not horizons_id:
        print(f"Warning: No Horizons ID for {object_name}", flush=True)
        return fig
    
    is_barycenter_mode = (center_id == 'Pluto-Charon Barycenter')
    
    try:
        # Always load cache - we need it for angular elements even in barycenter mode
    #    from osculating_cache_manager import load_cache
    #    cache = load_cache()
        
        from osculating_cache_manager import load_cache, get_cache_key
        cache = load_cache()
        
        # Determine cache key suffix based on view mode
        if is_barycenter_mode:
            center_suffix = '@9'  # Barycentric view
        else:
            # DEPRECATED (L-509): the Pluto-centred view; see the docstring.
            center_suffix = '@999'  # Pluto-centered view (or None for default)
        # Determine which orbital elements to use
        """
        if is_barycenter_mode and object_name in ['Pluto', 'Charon']:
            # BARYCENTER MODE for Pluto/Charon:
            # - Semi-major axis: CALCULATED from mass ratio (different from Pluto-centered)
            # - Angular elements (i, omega, Omega): FROM CACHE (same orbital plane regardless of center)
            
            # Calculate semi-major axis from mass ratio
            if object_name == 'Pluto':
                a = separation * mass_ratio / (1 + mass_ratio)  # ~0.0000142 AU
            else:  # Charon
                a = separation * 1.0 / (1 + mass_ratio)  # ~0.000117 AU
            
            e = BINARY_PARAMS['eccentricity']  # Nearly circular
            
            # Get angular elements from Charon's cache (defines the orbital plane)
            # Both Pluto and Charon share the same orbital plane
            if 'Charon' in cache:
                cached_elements = cache['Charon']['elements']
                i = cached_elements.get('i', BINARY_PARAMS['inclination_ecliptic'])
                omega = cached_elements.get('omega', BINARY_PARAMS['omega'])
                Omega = cached_elements.get('Omega', BINARY_PARAMS['Omega_ecliptic'])
                epoch = cached_elements.get('epoch', f"{date.strftime('%Y-%m-%d')}")
                print(f"\n[BARYCENTER MODE] {object_name}: using Charon's cached angular elements", flush=True)
            else:
                # Fallback to approximations if no cache
                i = BINARY_PARAMS['inclination_ecliptic']
                omega = BINARY_PARAMS['omega']
                Omega = BINARY_PARAMS['Omega_ecliptic']
                epoch = f"{date.strftime('%Y-%m-%d')} (approx)"
                print(f"\n[BARYCENTER MODE] {object_name}: using fallback angular elements (no cache)", flush=True)
            
            print(f"  a={a:.7f} AU ({a * KM_PER_AU:.1f} km from barycenter)", flush=True)
            print(f"  i={i:.2f} deg, Omega={Omega:.2f} deg, omega={omega:.2f} deg (from cache)", flush=True)
            """
        
        if is_barycenter_mode and object_name in ['Pluto', 'Charon']:
            # BARYCENTER MODE for Pluto/Charon:
            # Try to use barycentric osculating elements from cache first
            # Fall back to calculated values if not available
            
            cache_key = get_cache_key(object_name, '@9')  # e.g., 'Pluto@9', 'Charon@9'
            
            if cache_key in cache:
                # USE ACTUAL BARYCENTRIC OSCULATING ELEMENTS
                elements = cache[cache_key]['elements']
                a = elements.get('a', 0)
                e = elements.get('e', BINARY_PARAMS['eccentricity'])
                i = elements.get('i', BINARY_PARAMS['inclination_ecliptic'])
                omega = elements.get('omega', BINARY_PARAMS['omega'])
                Omega = elements.get('Omega', BINARY_PARAMS['Omega_ecliptic'])
                epoch = elements.get('epoch', f"{date.strftime('%Y-%m-%d')}")
                print(f"\n[BARYCENTER MODE] {object_name}: using barycentric osculating elements ({cache_key})", flush=True)
                print(f"  a={a:.7f} AU ({a * KM_PER_AU:.1f} km from barycenter)", flush=True)
                print(f"  e={e:.6f}, i={i:.2f} deg, Omega={Omega:.2f} deg, omega={omega:.2f} deg", flush=True)
            else:
                # FALLBACK: Calculate from mass ratio + angular elements from Pluto-centered cache
                print(f"\n[BARYCENTER MODE] {object_name}: no barycentric cache ({cache_key}), using calculated values", flush=True)
                
                # Calculate semi-major axis from mass ratio
                if object_name == 'Pluto':
                    a = separation * mass_ratio / (1 + mass_ratio)  # ~0.0000142 AU
                else:  # Charon
                    a = separation * 1.0 / (1 + mass_ratio)  # ~0.000117 AU
                
                e = BINARY_PARAMS['eccentricity']  # Nearly circular
                
                # Get angular elements from Charon's Pluto-centered cache (defines the orbital plane)
                if 'Charon' in cache:
                    cached_elements = cache['Charon']['elements']
                    i = cached_elements.get('i', BINARY_PARAMS['inclination_ecliptic'])
                    omega = cached_elements.get('omega', BINARY_PARAMS['omega'])
                    Omega = cached_elements.get('Omega', BINARY_PARAMS['Omega_ecliptic'])
                    epoch = cached_elements.get('epoch', f"{date.strftime('%Y-%m-%d')}")
                    print(f"  Using Charon's Pluto-centered angular elements as fallback", flush=True)
                else:
                    # Final fallback to approximations
                    i = BINARY_PARAMS['inclination_ecliptic']
                    omega = BINARY_PARAMS['omega']
                    Omega = BINARY_PARAMS['Omega_ecliptic']
                    epoch = f"{date.strftime('%Y-%m-%d')} (approx)"
                    print(f"  Using fallback angular elements (no cache)", flush=True)
                
                print(f"  a={a:.7f} AU ({a * KM_PER_AU:.1f} km from barycenter)", flush=True)
                print(f"  i={i:.2f} deg, Omega={Omega:.2f} deg, omega={omega:.2f} deg (from cache)", flush=True)
        else:
            # PLUTO-CENTERED MODE or outer moons:
            # Use cached osculating elements with appropriate center
            
            # Determine the correct cache key based on view
            if is_barycenter_mode:
                cache_key = get_cache_key(object_name, '@9')  # e.g., 'Styx@9'
                fallback_key = object_name  # Fall back to Pluto-centered if barycentric not available
            else:
                cache_key = object_name  # Pluto-centered (default)
                fallback_key = None
            
            print(f"\n[OSCULATING] Loading cached elements for {object_name}...", flush=True)
            
            if cache_key in cache:
                elements = cache[cache_key]['elements']
                print(f"  [OK] Using cached osculating elements ({cache_key})", flush=True)
            elif fallback_key and fallback_key in cache:
                elements = cache[fallback_key]['elements']
                print(f"  [WARN] Using fallback cache key ({fallback_key}) - barycentric elements not cached", flush=True)
            else:
                # Try fetching from planetary_params for moons
                if object_name in planetary_params:
                    elements = planetary_params[object_name]
                    print(f"  [OK] Using analytical elements from planetary_params", flush=True)
                else:
                    print(f"  Warning: No osculating elements in cache for {object_name}", flush=True)
                    return fig
            
            a = elements.get('a', 0)
            e = elements.get('e', 0)
            i = elements.get('i', 0)
            omega = elements.get('omega', 0)
            Omega = elements.get('Omega', 0)
            epoch = elements.get('epoch', 'analytical')
        
        # Skip if no valid semi-major axis
        if a == 0:
            print(f"  Warning: Zero semi-major axis for {object_name}", flush=True)
            return fig
        
        print(f"  Plotting: a={a:.7f} AU, i={i:.4f} deg (ecliptic), epoch={epoch}", flush=True)
        
        # Generate orbital path
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        
        # Standard Keplerian rotation sequence
        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, omega_rad, 'z')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, Omega_rad, 'z')
        
        # Build hover text based on mode and object
        if is_barycenter_mode:
            hover_text_osc = _build_barycenter_mode_hover_text(object_name, a, e, i, epoch, BINARY_PARAMS)
        else:
            hover_text_osc = _build_pluto_centered_hover_text(object_name, a, e, i, epoch)
        
        # Determine line style
        if is_barycenter_mode and object_name in ['Pluto', 'Charon']:
            # Dashed lines for osculating orbits (to distinguish from actual orbits)
            line_style = dict(color=color, width=2, dash='dash')
            orbit_label = f'{object_name} Osculating Orbit (Epoch: {epoch})'
        else:
            # Dashed for osculating orbits
            line_style = dict(color=color, width=2, dash='dash')
            orbit_label = f'{object_name} Osculating Orbit (Epoch: {epoch})'
        
        fig.add_trace(go.Scatter3d(
            x=x_final, y=y_final, z=z_final,
            mode='lines',
            line=line_style,
            name=orbit_label,
            legendgroup=orbit_label,
            hoverinfo='skip',
            showlegend=True
        ))
        # Info marker at midpoint of arc
        info_idx = min(len(x_final) // 2, len(x_final) - 1)
        fig.add_trace(go.Scatter3d(
            x=[x_final[info_idx]], y=[y_final[info_idx]], z=[z_final[info_idx]],
            mode='markers',
            marker=dict(size=6, color=color, opacity=0.9,
                        symbol='cross', line=dict(color='white', width=1)),
            name='',
            legendgroup=orbit_label,
            text=[hover_text_osc],
            customdata=[orbit_label],
            hovertemplate='%{text}<extra></extra>',
            showlegend=False
        ))
        
#        print(f"  [OK] Orbit plotted (ecliptic frame)", flush=True)
#        return fig
        # Add apsidal markers using standard method
        if show_apsidal_markers and e > 0.001:  # Skip for nearly circular orbits
            from apsidal_markers import add_perihelion_marker, add_apohelion_marker
            
            # Find periapsis and apoapsis indices
            periapsis_idx = np.argmin(r)
            apoapsis_idx = np.argmax(r)
            
            # Build orbital parameters dict for apsidal marker functions
            orbital_params = {
                'a': a,
                'e': e,
                'i': i,
                'omega': omega,
                'Omega': Omega
            }
            
            # Determine center body for proper terminology
            center_body = center_id if center_id != 'Pluto-Charon Barycenter' else 'Pluto-Charon Barycenter'
            
            # Add periapsis marker
            add_perihelion_marker(
                fig,
                x_final[periapsis_idx],
                y_final[periapsis_idx],
                z_final[periapsis_idx],
                object_name,
                a,
                e,
                date if date else utc_now(),
                {'x': x_final[periapsis_idx], 'y': y_final[periapsis_idx], 'z': z_final[periapsis_idx]},
                orbital_params,
                lambda x: color,
                q=r[periapsis_idx],
                center_body=center_body
            )
            
            # Add apoapsis marker
            add_apohelion_marker(
                fig,
                x_final[apoapsis_idx],
                y_final[apoapsis_idx],
                z_final[apoapsis_idx],
                object_name,
                a,
                e,
                date if date else utc_now(),
                {'x': x_final[apoapsis_idx], 'y': y_final[apoapsis_idx], 'z': z_final[apoapsis_idx]},
                orbital_params,
                lambda x: color,
                center_body=center_body
            )
        
        print(f"  [OK] Orbit plotted (ecliptic frame)", flush=True)
        return fig
    except Exception as e:
        print(f"Error plotting orbit for {object_name}: {e}", flush=True)
        import traceback
        traceback.print_exc()
        return fig
def plot_tno_satellite_orbit(fig, satellite_name, parent_name, date, color, show_apsidal_markers=False):
    """
    Plot osculating orbit for TNO (Trans-Neptunian Object) satellites.
    
    Handles satellites of:
    - Eris (Dysnomia)
    - Gonggong (Xiangliu)
    - Orcus (Vanth)
    - Quaoar (Weywot)
    - Haumea (Hi'iaka, Namaka)
    - Makemake (MK2)
    
    All use JPL satellite ephemeris solutions with barycenter-relative positioning.
    Osculating elements from JPL Horizons are in ECLIPTIC frame (J2000.0).
    
    Unlike major planet moons, TNO satellites have no reliable analytical elements,
    so we display osculating orbits ONLY (no dual-orbit comparison).
    """
    
    # JPL Horizons IDs for TNO satellites (satellite ephemeris solutions)
    TNO_SATELLITE_IDS = {
        # Eris system (barycenter: 20136199)
        'Dysnomia': '120136199',
        # Gonggong system (barycenter: 20137863)
        'Xiangliu': '92250881',
        # Orcus system (barycenter: 20137111)
        'Vanth': '120090482',
        # Quaoar system (barycenter: 20136826)
        'Weywot': '120050000',
        # Haumea system (barycenter: 20136108)
        "Hi'iaka": '120136108',
        'Namaka': '220136108',
        # Makemake system (barycenter: 20136472)
        'MK2': '120136472',
    }
    
    horizons_id = TNO_SATELLITE_IDS.get(satellite_name)
    if not horizons_id:
        print(f"Warning: No Horizons ID for TNO satellite {satellite_name}", flush=True)
        return fig
    
    try:
        # Load osculating cache
        from osculating_cache_manager import load_cache
        cache = load_cache()
        
        print(f"\n[TNO SATELLITE] Loading cached elements for {satellite_name}...", flush=True)
        
        # These TNO moons have no usable JPL parent-centered ephemeris
        # Horizons returns heliocentric data which is wrong for satellite visualization
    #    ANALYTICAL_ONLY_SATELLITES = ['MK2', 'Xiangliu', 'Vanth', 'Weywot']
        ANALYTICAL_ONLY_SATELLITES = ['MK2', 'Xiangliu', 'Vanth']  
        if satellite_name in ANALYTICAL_ONLY_SATELLITES and satellite_name in planetary_params:
            # Force analytical path - skip cache even if present
            elements = planetary_params[satellite_name]
            epoch = "analytical (J2000, theta=0)"
            orbit_type = "Analytical"
            if satellite_name == 'MK2':
                orbit_source = ("Analytical orbit from Hubble observations<br>"
                               "(Bamberger 2025, arXiv:2509.05880)<br>"
                               "No JPL ephemeris available<br>"
                               "<i>Orientation unconstrained</i>")
            elif satellite_name == 'Xiangliu':
                orbit_source = ("Analytical orbit from Hubble observations<br>"
                               "(Kiss et al. 2017)<br>"
                               "No JPL ephemeris available<br>"
                               "<i>Orientation unconstrained</i>")
            elif satellite_name == 'Vanth':
                orbit_source = ("Analytical orbit from Hubble observations<br>"
                               "(Brown et al. 2010)<br>"
                               "Heliocentric JPL ephemeris not useful<br>"
                               "<i>Orientation unconstrained</i>")
            elif satellite_name == 'Weywot':
                orbit_source = ("Analytical orbit from occultation data<br>"
                               "(Fraser et al. 2013, updated 2019)<br>"
                               "Heliocentric JPL ephemeris not useful<br>"
                               "<i>Orientation unconstrained</i>")
            else:
                orbit_source = ("Analytical orbit from idealized elements<br>"
                               "(No JPL ephemeris available)<br>"
                               "<i>Orientation unconstrained</i>")
            print(f"  [WARN] Using analytical elements for {satellite_name} (no usable JPL ephemeris)", flush=True)
            
            a = elements.get('a', 0)
            e = elements.get('e', 0)
            i = elements.get('i', 0)
            omega = elements.get('omega', 0)
            Omega = elements.get('Omega', 0)
        elif satellite_name in cache:
            elements = cache[satellite_name]['elements']
            epoch = elements.get('epoch', f"{date.strftime('%Y-%m-%d')}")
            orbit_type = "Osculating"
            orbit_source = "Osculating orbit from JPL Horizons<br>satellite ephemeris solution"            
            print(f"  [OK] Using cached osculating elements (epoch: {epoch})", flush=True)
            
            a = elements.get('a', 0)
            e = elements.get('e', 0)
            i = elements.get('i', 0)
            omega = elements.get('omega', 0)
            Omega = elements.get('Omega', 0)
            
    #    else:
    #        print(f"  [WARN] No cached elements for {satellite_name}, skipping orbit plot", flush=True)
    #        return fig
        
        elif satellite_name in planetary_params:
            # Fallback to idealized elements when osculating cache is empty
            elements = planetary_params[satellite_name]
            epoch = "analytical (J2000, theta=0)"
            orbit_type = "Analytical"
            if satellite_name == 'MK2':
                orbit_source = ("Analytical orbit from Hubble observations<br>"
                               "(Bamberger 2025, arXiv:2509.05880)<br>"
                               "No JPL ephemeris available<br>"
                               "<i>Orientation unconstrained</i>")
            elif satellite_name == 'Xiangliu':
                orbit_source = ("Analytical orbit from Hubble observations<br>"
                               "(Kiss et al. 2017)<br>"
                               "No JPL ephemeris available<br>"
                               "<i>Orientation unconstrained</i>")
            elif satellite_name == 'Vanth':
                orbit_source = ("Analytical orbit from Hubble observations<br>"
                               "(Brown et al. 2010)<br>"
                               "Heliocentric JPL ephemeris not useful<br>"
                               "<i>Orientation unconstrained</i>")
            elif satellite_name == 'Weywot':
                orbit_source = ("Analytical orbit from occultation data<br>"
                               "(Fraser et al. 2013, updated 2019)<br>"
                               "Heliocentric JPL ephemeris not useful<br>"
                               "<i>Orientation unconstrained</i>")
            else:
                orbit_source = ("Analytical orbit from idealized elements<br>"
                               "(No JPL ephemeris available)<br>"
                               "<i>Orientation unconstrained</i>")
            print(f"  [WARN] No cached osculating elements for {satellite_name}, using fallback idealized elements", flush=True)
            
            a = elements.get('a', 0)
            e = elements.get('e', 0)
            i = elements.get('i', 0)
            omega = elements.get('omega', 0)
            Omega = elements.get('Omega', 0)
            
        else:
            print(f"  [WARN] No elements for {satellite_name}, skipping orbit plot", flush=True)
            return fig
        print(f"  Elements: a={a:.6f} AU, e={e:.4f}, i={i:.2f} deg, omega={omega:.2f} deg, Omega={Omega:.2f} deg", flush=True)
        
        # Generate orbit points
    #    theta = np.linspace(0, 2*np.pi, 360)
                
        # For eccentric orbits (e > 0.1), ensure theta=pi is included for accurate apoapsis
        if e > 0.1:
            theta_first_half = np.linspace(0, np.pi, 181)
            theta_second_half = np.linspace(np.pi, 2*np.pi, 181)[1:]
            theta = np.concatenate([theta_first_half, theta_second_half])
        else:
            theta = np.linspace(0, 2*np.pi, 360)
        # Skip if semi-major axis is invalid
        if a <= 0:
            print(f"  [WARN] Invalid semi-major axis for {satellite_name}", flush=True)
            return fig
            
        # Calculate orbit in orbital plane
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        
        # Convert angles to radians
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        
        # Apply 3D rotation (standard Keplerian to ecliptic transformation)
        # Rotation 1: Around z-axis by argument of periapsis (omega)
        x1 = x_orbit * np.cos(omega_rad) - y_orbit * np.sin(omega_rad)
        y1 = x_orbit * np.sin(omega_rad) + y_orbit * np.cos(omega_rad)
        z1 = z_orbit
        
        # Rotation 2: Around x-axis by inclination (i)
        x2 = x1
        y2 = y1 * np.cos(i_rad) - z1 * np.sin(i_rad)
        z2 = y1 * np.sin(i_rad) + z1 * np.cos(i_rad)
        
        # Rotation 3: Around z-axis by longitude of ascending node (Omega)
        x_final = x2 * np.cos(Omega_rad) - y2 * np.sin(Omega_rad)
        y_final = x2 * np.sin(Omega_rad) + y2 * np.cos(Omega_rad)
        z_final = z2
        
        # Create hover text
        hover_text = (
            f"<b>{satellite_name} {orbit_type} Orbit</b><br>"
            f"Parent: {parent_name}<br>"
            f"Epoch: {epoch}<br>"
            f"<br>"
            f"<b>Orbital Elements:</b><br>"
            f"a = {_pa.as_given(a)} AU ({_pa.km_text(_pa.accuracy_for(satellite_name, parent_name), a * KM_PER_AU)})<br>"
            f"e = {_pa.as_given(e)}<br>"
            f"i = {_pa.as_given(i)} deg<br>"
            f"omega = {_pa.as_given(omega)} deg<br>"
            f"Omega = {_pa.as_given(Omega)} deg<br>"
            f"<br>"
            f"<i>{orbit_source}</i>"
        )
        
        # Add orbit trace
        fig.add_trace(go.Scatter3d(
            x=x_final.tolist(),
            y=y_final.tolist(),
            z=z_final.tolist(),
            mode='lines',
            line=dict(color=color, width=2, dash='dash'),
            name=f"{satellite_name} {orbit_type} Orbit",
            legendgroup=f"{satellite_name} {orbit_type} Orbit",
            hoverinfo='skip',
            showlegend=True
        ))
        # Info marker at midpoint of arc
        info_idx = min(len(x_final) // 2, len(x_final) - 1)
        fig.add_trace(go.Scatter3d(
            x=[x_final[info_idx]], y=[y_final[info_idx]], z=[z_final[info_idx]],
            mode='markers',
            marker=dict(size=6, color=color, opacity=0.9,
                        symbol='cross', line=dict(color='white', width=1)),
            name='',
            legendgroup=f"{satellite_name} {orbit_type} Orbit",
            text=[hover_text],
            customdata=[f"{satellite_name} {orbit_type} Orbit"],
            hovertemplate='%{text}<extra></extra>',
            showlegend=False
        ))
        
        print(f"  [OK] Plotted {satellite_name} {orbit_type.lower()} orbit", flush=True)
        # Add apsidal markers using standard method
        if show_apsidal_markers and e > 0.001:  # Skip for nearly circular orbits            
            from apsidal_markers import add_perihelion_marker, add_apohelion_marker
            
            # Find periapsis and apoapsis indices
            periapsis_idx = np.argmin(r)
            apoapsis_idx = np.argmax(r)
            
            # Build orbital parameters dict for apsidal marker functions
            orbital_params = {
                'a': a,
                'e': e,
                'i': i,
                'omega': omega,
                'Omega': Omega
            }
            
            # Add periapsis marker
            add_perihelion_marker(
                fig,
                x_final[periapsis_idx],
                y_final[periapsis_idx],
                z_final[periapsis_idx],
                satellite_name,
                a,
                e,
                date if date else utc_now(),
                {'x': x_final[periapsis_idx], 'y': y_final[periapsis_idx], 'z': z_final[periapsis_idx]},
                orbital_params,
                lambda x: color,
                q=r[periapsis_idx],
                center_body=parent_name
            )
            
            # Add apoapsis marker
            add_apohelion_marker(
                fig,
                x_final[apoapsis_idx],
                y_final[apoapsis_idx],
                z_final[apoapsis_idx],
                satellite_name,
                a,
                e,
                date if date else utc_now(),
                {'x': x_final[apoapsis_idx], 'y': y_final[apoapsis_idx], 'z': z_final[apoapsis_idx]},
                orbital_params,
                lambda x: color,
                center_body=parent_name
            )
        
        return fig        
        
    except Exception as e:
        print(f"Error plotting TNO satellite orbit for {satellite_name}: {e}", flush=True)
        import traceback
        traceback.print_exc()
        return fig
def _build_barycenter_mode_hover_text(object_name, a, e, i, epoch, binary_params):
    """Build hover text for barycenter-centered view."""
    # L-401's second slice: a computed distance by the body hover's rule
    _acc_o = _pa.accuracy_for(object_name, 'Pluto-Charon Barycenter')
    
    if object_name == 'Pluto':
        return (
            f"<b>Pluto's Osculating Orbit around Barycenter</b><br>"
            f"<i>The smaller orbit of the binary pair</i><br><br>"
            f"<b>Orbital Elements (Epoch: {epoch}):</b><br>"
            f"a = {_pa.distance_text(_acc_o, a)} <i>[calculated]</i><br>"
            f"e = {_pa.as_given(e)} (nearly circular)<br>"
            f"i = {_pa.as_given(i)} deg to ecliptic <i>[osculating]</i><br>"
            f"Period: {binary_params['period_days']:.3f} days<br><br>"
            f"<b>Why Pluto's orbit is smaller:</b><br>"
            f"<i>Pluto is ~8x more massive than Charon,<br>"
            f"so it orbits closer to the barycenter.<br>"
            f"Like a heavy adult on a see-saw sitting<br>"
            f"closer to the pivot point!</i><br><br>"
            f"<b>The barycenter is OUTSIDE Pluto!</b><br>"
            f"<i>2,035 km from Pluto's center,<br>"
            f"but Pluto's radius is only 1,188 km.<br>"
            f"This makes Pluto-Charon a true binary.</i><br><br>"
            f"<b>Note:</b> <i>Semi-major axis calculated from<br>"
            f"mass ratio; angles from Charon's osculating<br>"
            f"elements (same orbital plane).</i>"
        )
    
    elif object_name == 'Charon':
        return (
            f"<b>Charon's Osculating Orbit around Barycenter</b><br>"
            f"<i>The larger orbit of the binary pair</i><br><br>"
            f"<b>Orbital Elements (Epoch: {epoch}):</b><br>"
            f"a = {_pa.distance_text(_acc_o, a)} <i>[calculated]</i><br>"
            f"e = {_pa.as_given(e)} (nearly circular)<br>"
            f"i = {_pa.as_given(i)} deg to ecliptic <i>[osculating]</i><br>"
            f"Period: {binary_params['period_days']:.3f} days<br><br>"
            f"<b>Why Charon's orbit is larger:</b><br>"
            f"<i>Charon is only 12% of Pluto's mass,<br>"
            f"so it orbits farther from the barycenter.<br>"
            f"Like a child on a see-saw sitting<br>"
            f"farther from the pivot point!</i><br><br>"
            f"<b>The Dance:</b><br>"
            f"<i>Watch Pluto and Charon orbit together,<br>"
            f"always on opposite sides of their<br>"
            f"mutual center of mass. Tidally locked,<br>"
            f"they always show the same face to each other.</i><br><br>"
            f"<b>Note:</b> <i>Semi-major axis calculated from<br>"
            f"mass ratio; angles from osculating elements<br>"
            f"(same orbital plane as Pluto).</i>"
        )
    
    else:
        # Outer moons (Styx, Nix, Kerberos, Hydra) - unchanged
        return (
            f"<b>{object_name} Orbit</b><br>"
            f"<i>(around Pluto-Charon barycenter)</i><br><br>"
            f"a = {_pa.as_given(a)} AU ({_pa.km_text(_acc_o, a * KM_PER_AU)})<br>"
            f"e = {_pa.as_given(e)}<br>"
            f"i = {_pa.as_given(i)} deg to ecliptic<br><br>"
            f"<b>Orbital Resonance:</b><br>"
            f"<i>The outer moons orbit in near-resonance<br>"
            f"with Charon's 6.387-day period:<br>"
            f"* Styx: ~3:1 (~20.2 days)<br>"
            f"* Nix: ~4:1 (~24.9 days)<br>"
            f"* Kerberos: ~5:1 (~32.2 days)<br>"
            f"* Hydra: ~6:1 (~38.2 days)</i><br><br>"
            f"<b>Why orbits diverge:</b><br>"
            f"<i>Osculating orbit 'kisses' actual position<br>"
            f"at epoch. Perturbations from Pluto-Charon<br>"
            f"binary cause deviations over time.</i>"
        )
def _build_pluto_centered_hover_text(object_name, a, e, i, epoch):
    """Build hover text for traditional Pluto-centered view."""
    
    if object_name == 'Charon':
        return (
            f"<b>Charon Osculating Orbit</b><br>"
            f"<i>(around Pluto center)</i><br><br>"
            f"Epoch: {epoch}<br>"
            f"a = {_pa.as_given(a)} AU, e = {_pa.as_given(e)}<br>"
            f"i = {_pa.as_given(i)} deg (J2000 ecliptic)<br>"
            f"Period: 6.387 days (tidally locked)<br><br>"
            f"<b>Why orbit appears non-circular:</b><br>"
            f"<i>Charon's orbit is nearly circular (e~0.0002),<br>"
            f"but we're viewing from Pluto's CENTER,<br>"
            f"not the barycenter. Pluto itself moves<br>"
            f"in a small counter-orbit, making Charon's<br>"
            f"path appear to wobble slightly.</i>"
        )
    else:
        return (
            f"<b>{object_name} Osculating Orbit</b><br>"
            f"<i>(around Pluto center)</i><br><br>"
            f"Epoch: {epoch}<br>"
            f"a = {_pa.as_given(a)} AU, e = {_pa.as_given(e)}<br>"
            f"i = {_pa.as_given(i)} deg (J2000 ecliptic)<br><br>"
            f"<b>Why orbits diverge:</b><br>"
            f"<i>'Osculating' means 'kissing' - this ellipse<br>"
            f"matches position & velocity at epoch only.<br>"
            f"Real orbits deviate due to:<br>"
            f"* Charon's gravity (11.7% of Pluto's mass)<br>"
            f"* Orbital resonances between moons<br>"
            f"* The Pluto-Charon binary 'wobble'<br>"
            f"The divergence you see IS the perturbation!</i>"
        )
# =============================================================================
# DEPRECATED: add_pluto_barycenter_marker
# Obsolete by Tony's ruling of 2026-11-06 (L-509, its second case): it
# serves only the Pluto-centred view of Pluto's moons (Mode 2 of the
# dispatch in plot_idealized_orbits), which draws their orbits distorted.
# Kept, marked, until the Pluto room is built or L-509's talk rules.
# =============================================================================
def add_pluto_barycenter_marker(fig, date, charon_position=None):
    """
    DEPRECATED (obsolete, L-509): the Pluto-centred view only; see the
    banner.
    Add the Pluto-Charon barycenter marker to Pluto-centered view.
    
    The barycenter is ~2,035 km from Pluto's center toward Charon.
    This is OUTSIDE Pluto's surface (radius ~1,188 km)!
    
    Parameters:
        fig: Plotly figure
        date: Current date for position calculation
        charon_position: Dict with Charon's x, y, z position (if available)
    """
    # Barycenter distance from Pluto center in AU
    # Calculation: separation x (m_charon / (m_pluto + m_charon))
    # Calculation+: = 19,596 km x (0.122 / 1.122) ~ 2,131 km ~ 0.0000142 AU
    BARYCENTER_DIST_AU = 0.0000142
    
    if charon_position and charon_position.get('x') is not None:
        # Calculate unit vector from Pluto toward Charon
        cx, cy, cz = charon_position['x'], charon_position['y'], charon_position['z']
        charon_dist = (cx**2 + cy**2 + cz**2)**0.5
        
        if charon_dist > 0:
            # Barycenter is along the Pluto-Charon line
            bary_x = BARYCENTER_DIST_AU * (cx / charon_dist)
            bary_y = BARYCENTER_DIST_AU * (cy / charon_dist)
            bary_z = BARYCENTER_DIST_AU * (cz / charon_dist)
        else:
            bary_x, bary_y, bary_z = BARYCENTER_DIST_AU, 0, 0
    else:
        # Fallback: place on +X axis
        bary_x, bary_y, bary_z = BARYCENTER_DIST_AU, 0, 0
    
    hover_text = (
        f"<b>Pluto-Charon Barycenter</b><br>"
        f"<i>Center of mass of the binary system</i><br><br>"
        f"Distance from Pluto center: ~2,035 km<br>"
        f"Distance from Pluto surface: ~847 km<br>"
        f"<br><b>Why this matters:</b><br>"
        f"<i>The barycenter is OUTSIDE Pluto!<br>"
        f"Both Pluto and Charon orbit this point.<br>"
        f"This makes Pluto-Charon a true binary<br>"
        f"system - unique in our solar system.<br><br>"
        f"For comparison, Earth-Moon barycenter<br>"
        f"is 4,671 km from Earth's center -<br>"
        f"still inside Earth (radius 6,371 km).</i>"
    )
    
    fig.add_trace(go.Scatter3d(
        x=[bary_x], y=[bary_y], z=[bary_z],
        mode='markers',
        marker=dict(
            size=8,
    #        color='yellow',
            color=color_map('Pluto'),
            symbol='square-open',
    #        line=dict(color='yellow', width=2)
        ),
        name='Pluto-Charon Barycenter',
        text=[hover_text],
        hovertemplate='%{text}<extra></extra>',
        showlegend=True
    ))
    
    print(f"  [OK] Added barycenter marker at ({bary_x:.7f}, {bary_y:.7f}, {bary_z:.7f}) AU", flush=True)
    
    return fig
def plot_orcus_barycenter_orbit(fig, object_name, date, color, show_apsidal_markers=False, center_id='Orcus'):
    """
    Plot osculating orbit for objects in the Orcus-Vanth binary system.
    
    Supports TWO center modes:
    1. center_id='Orcus' - Traditional view, Vanth orbits Orcus
    2. center_id='Orcus-Vanth Barycenter' - Binary view, BOTH objects orbit barycenter
    
    Orcus-Vanth has the HIGHEST mass ratio (16%) of any known planet/dwarf planet system!
    
    Binary System Parameters (from ALMA 2016 & Brown et al. 2010):
    - Total separation: 9,000 km = 0.0000601 AU
    - Period: 9.54 days (both likely tidally locked)
    - Mass ratio: M_Vanth/M_Orcus = 0.16 (highest known!)
    - Barycenter: ~1,230 km from Orcus center (OUTSIDE Orcus's ~455 km radius!)
    - Vanth from barycenter: ~7,770 km
    - System inclination to ecliptic: ~90 deg (face-on from Earth)
    """
    # Horizons IDs for Orcus system objects  
    # NOTE: JPL Horizons has specific IDs for Orcus system:
    #   '90482;' or '20090482' = satellite solution barycenter (use this as center!)
    #   '920090482' = primary body (Orcus)
    #   '120090482' = Vanth satellite
    ORCUS_SYSTEM_IDS = {
        'Orcus': '920090482',    # PRIMARY body ID (not small body designation)
        'Vanth': '120090482',    # Satellite ephemeris solution
    }
    
    # Binary system physical parameters (from ALMA 2016 and Brown et al. 2010)
    BINARY_PARAMS = {
        'separation_au': 0.0000601,       # 9,000 km total separation
        'period_days': 9.54,              # Orbital period
        'mass_ratio': 0.16,               # M_Vanth / M_Orcus (HIGHEST KNOWN!)
        'eccentricity': 0.007,            # Nearly circular
        # Angular elements derived from JPL Vanth positions to match orbit plane
        # Fitted to ensure JPL position vectors lie in the drawn orbit plane
        'inclination_ecliptic': 83.0,     # Fitted to JPL positions (Jan 2026)
        'Omega_ecliptic': 216.0,          # Fitted to JPL positions
    #    'omega': 0.0,                     # Argument of periapsis (circular orbit)
        'omega': 65.0,                    # Fitted to align orbit with JPL positions
    }
    mass_ratio = BINARY_PARAMS['mass_ratio']
    separation = BINARY_PARAMS['separation_au']
    
    horizons_id = ORCUS_SYSTEM_IDS.get(object_name)
    if not horizons_id:
        print(f"Warning: No Horizons ID for {object_name}", flush=True)
        return fig
    
    is_barycenter_mode = (center_id == 'Orcus-Vanth Barycenter')
    
    try:
        from osculating_cache_manager import load_cache, get_cache_key
        cache = load_cache()
        
        if is_barycenter_mode and object_name in ['Orcus', 'Vanth']:
            # BARYCENTER MODE: JPL Actual Orbit traces now handle this
            # ALMA orbit circles removed - JPL data is the real orbit
            # (ALMA orbit was a workaround before we could derive barycentric positions)
            print(f"\n[ORCUS BARYCENTER MODE] {object_name}: using JPL Actual Orbit (ALMA orbit removed)", flush=True)
            return fig
                    
            if object_name == 'Orcus':
                # Orcus orbits closer to barycenter
                a = separation * mass_ratio / (1 + mass_ratio)  # ~0.00000822 AU (~1,230 km)
            else:  # Vanth
                # Vanth orbits farther from barycenter
                a = separation * 1.0 / (1 + mass_ratio)  # ~0.0000518 AU (~7,770 km)
            
            e = BINARY_PARAMS['eccentricity']
            
            # IMPORTANT: For barycenter mode, ALWAYS use analytical binary orbit elements!
            # The cached elements are for Vanth's orbit relative to Orcus in heliocentric frame,
            # NOT the binary orbit plane orientation. The binary orbit is face-on (i=90 deg).
            i = BINARY_PARAMS['inclination_ecliptic']
            omega = BINARY_PARAMS['omega']
            Omega = BINARY_PARAMS['Omega_ecliptic']
            epoch = f"{date.strftime('%Y-%m-%d')} (binary orbit)"
            print(f"\n[ORCUS BARYCENTER MODE] {object_name}: using analytical binary orbit elements", flush=True)
    #        print(f"  (NOTE: Binary orbit is face-on from Earth, i=90 deg to ecliptic)", flush=True)
            print(f"  (NOTE: Binary orbit i={i:.1f} deg, Omega={Omega:.1f} deg to ecliptic)", flush=True)
            
            print(f"  a={a:.7f} AU ({a * KM_PER_AU:.1f} km from barycenter)", flush=True)
    #        print(f"  i={i:.2f} deg (face-on!), Omega={Omega:.2f} deg, omega={omega:.2f} deg", flush=True)
            print(f"  i={i:.2f} deg, Omega={Omega:.2f} deg, omega={omega:.2f} deg", flush=True)
        
        else:
            # ORCUS-CENTERED MODE or non-barycenter lookup
            # Use cached osculating elements or analytical fallback
            
            print(f"\n[OSCULATING] Loading cached elements for {object_name}...", flush=True)
            
            if object_name in cache:
                elements = cache[object_name]['elements']
                print(f"  [OK] Using cached osculating elements", flush=True)
            elif object_name in planetary_params:
                elements = planetary_params[object_name]
                print(f"  [OK] Using analytical elements from planetary_params", flush=True)
            else:
                print(f"  Warning: No elements found for {object_name}", flush=True)
                return fig
            
            a = elements.get('a', 0)
            e = elements.get('e', 0)
            i = elements.get('i', BINARY_PARAMS['inclination_ecliptic'])
            omega = elements.get('omega', 0)
            Omega = elements.get('Omega', 0)
            epoch = elements.get('epoch', 'analytical')
        
        # Skip if no valid semi-major axis
        if a == 0:
            print(f"  Warning: Zero semi-major axis for {object_name}", flush=True)
            return fig
        
        print(f"  Plotting: a={a:.7f} AU, i={i:.4f} deg (ecliptic), epoch={epoch}", flush=True)
        
        # Generate orbital path
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        
        # Standard Keplerian rotation sequence
        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, omega_rad, 'z')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, Omega_rad, 'z')
        
        # Build hover text based on mode
        if is_barycenter_mode:
            if object_name == 'Orcus':
                hover_text_osc = (
                    f"<b>{object_name} ALMA Orbit (Brown & Butler 2023)</b><br>"
                    f"<br>Orbital radius: {_pa.distance_text(_pa.accuracy_for(object_name, center_id), a)}<br>"
                    f"Period: {BINARY_PARAMS['period_days']:.2f} days<br>"
                    f"Eccentricity: ~0.007 (nearly circular)<br>"
                    f"Inclination: {_pa.as_given(i)} deg, Omega: {_pa.as_given(Omega)} deg<br>"
                    f"<br><b>Binary System - Highest Mass Ratio Known!</b><br>"
                    f"Mass ratio (Vanth/Orcus): 0.16 +/- 0.02<br>"
                    f"(Charon/Pluto is only 0.12)<br>"
                    f"Orcus orbits 13.7% of separation from barycenter<br>"
                    f"Barycenter is OUTSIDE Orcus surface (~455 km radius)!<br>"
                    f"<br><b>Position: Derived from Vanth</b><br>"
                    f"<i>Vanth position from JPL Horizons (ID 120090482).<br>"
                    f"Orcus derived assuming tidal lock (180 deg opposite).<br>"
                    f"Positions projected onto ALMA orbit radii.</i><br>"
                    f"<br><b>Orbit Plane:</b><br>"
                    f"<i>i, Omega fitted to JPL Vanth positions (Jan 2026)<br>"
                    f"to ensure markers lie on drawn orbit circles.</i><br>"
                    f"<br><b>Data Sources:</b><br>"
                    f"Orbit radii: Brown & Butler 2023, PSJ 4:193<br>"
                    f"Orbit plane: Fitted to JPL satellite solution<br>"
                    f"Positions: JPL Horizons ID 120090482"
                )
            else:  # Vanth
                hover_text_osc = (
                    f"<b>{object_name} ALMA Orbit (Brown & Butler 2023)</b><br>"
                    f"<br>Orbital radius: {_pa.distance_text(_pa.accuracy_for(object_name, center_id), a)}<br>"
                    f"Period: {BINARY_PARAMS['period_days']:.2f} days<br>"
                    f"Eccentricity: ~0.007 (nearly circular)<br>"
                    f"Inclination: {_pa.as_given(i)} deg, Omega: {_pa.as_given(Omega)} deg<br>"
                    f"<br><b>Binary System - Highest Mass Ratio Known!</b><br>"
                    f"Mass ratio (Vanth/Orcus): 0.16 +/- 0.02<br>"
                    f"(Charon/Pluto is only 0.12)<br>"
                    f"Vanth orbits 86.3% of separation from barycenter<br>"
                    f"Diameter: 443 +/- 10 km (nearly half of Orcus!)<br>"
                    f"Likely a largely-intact impactor from giant collision<br>"
                    f"<br><b>Position: From JPL Horizons</b><br>"
                    f"<i>Vanth position from JPL satellite solution (ID 120090482)<br>"
                    f"projected onto ALMA orbit radius.</i><br>"
                    f"<br><b>Orbit Plane:</b><br>"
                    f"<i>i, Omega fitted to JPL Vanth positions (Jan 2026)<br>"
                    f"to ensure markers lie on drawn orbit circles.</i><br>"
                    f"<br><b>Data Sources:</b><br>"
                    f"Orbit radii: Brown & Butler 2023, PSJ 4:193<br>"
                    f"Orbit plane: Fitted to JPL satellite solution<br>"
                    f"Positions: JPL Horizons ID 120090482"
                )
        else:
            hover_text_osc = (
                f"<b>{object_name} Osculating Orbit</b><br>"
                f"Epoch: {epoch}<br>"
                f"<br>a={_pa.as_given(a)} AU ({_pa.km_text(_pa.accuracy_for(object_name, center_id), a * KM_PER_AU)})<br>"
                f"e={_pa.as_given(e)}<br>"
                f"i={_pa.as_given(i)} deg"
            )
                
        # Determine line style
        if is_barycenter_mode:
            line_style = dict(color=color, width=2, dash='dash')
            orbit_label = f'{object_name} ALMA Orbit (Brown & Butler 2023)'
        else:
            line_style = dict(color=color, width=1, dash='dash')
            orbit_label = f'{object_name} Osculating Orbit (Epoch: {epoch})'
        # Add orbit trace
        fig.add_trace(go.Scatter3d(
            x=x_final, y=y_final, z=z_final,
            mode='lines',
            line=line_style,
            name=orbit_label,
            legendgroup=orbit_label,
            hoverinfo='skip',
            showlegend=True
        ))
        # Info marker at midpoint of arc
        info_idx = min(len(x_final) // 2, len(x_final) - 1)
        fig.add_trace(go.Scatter3d(
            x=[x_final[info_idx]], y=[y_final[info_idx]], z=[z_final[info_idx]],
            mode='markers',
            marker=dict(size=6, color=color, opacity=0.9,
                        symbol='cross', line=dict(color='white', width=1)),
            name='',
            legendgroup=orbit_label,
            text=[hover_text_osc],
            customdata=[orbit_label],
            hovertemplate='%{text}<extra></extra>',
            showlegend=False
        ))
        
        print(f"  [OK] Added {object_name} orbit (center: {center_id})", flush=True)
        return fig
        
    except Exception as e:
        print(f"Error plotting {object_name} orbit: {e}", flush=True)
        traceback.print_exc()
        return fig
def add_orcus_barycenter_marker(fig, date, vanth_position=None):
    """
    Add the Orcus-Vanth barycenter marker to Orcus-centered view.
    
    The barycenter is ~1,230 km from Orcus's center toward Vanth.
    This is OUTSIDE Orcus's surface (radius ~455 km)!
    
    Parameters:
        fig: Plotly figure
        date: Current date for position calculation
        vanth_position: Dict with Vanth's x, y, z position (if available)
    """
    # Barycenter distance from Orcus center in AU
    # Calculation: separation x (m_vanth / (m_orcus + m_vanth))
    # Calculation+: = 9,000 km x (0.16 / 1.16) ~ 1,241 km ~ 0.0000083 AU
    BARYCENTER_DIST_AU = 0.0000083
    
    if vanth_position and vanth_position.get('x') is not None:
        # Calculate unit vector from Orcus toward Vanth
        vx, vy, vz = vanth_position['x'], vanth_position['y'], vanth_position['z']
        vanth_dist = (vx**2 + vy**2 + vz**2)**0.5
        
        if vanth_dist > 0:
            # Barycenter is along the Orcus-Vanth line
            bary_x = BARYCENTER_DIST_AU * (vx / vanth_dist)
            bary_y = BARYCENTER_DIST_AU * (vy / vanth_dist)
            bary_z = BARYCENTER_DIST_AU * (vz / vanth_dist)
        else:
            bary_x, bary_y, bary_z = BARYCENTER_DIST_AU, 0, 0
    else:
        # Fallback: place on +X axis
        bary_x, bary_y, bary_z = BARYCENTER_DIST_AU, 0, 0
    
    hover_text = (
        f"<b>Orcus-Vanth Barycenter</b><br>"
        f"<i>Center of mass - HIGHEST mass ratio binary!</i><br><br>"
        f"Distance from Orcus center: ~1,230 km<br>"
        f"Distance from Orcus surface: ~775 km<br>"
        f"<br><b>Why this matters:</b><br>"
        f"<i>The barycenter is OUTSIDE Orcus!<br>"
        f"Both Orcus and Vanth orbit this point.<br>"
        f"Mass ratio: 16% (higher than Pluto-Charon!)<br><br>"
        f"ALMA 2016 directly resolved this<br>"
        f"barycentric wobble for the first time.<br><br>"
        f"Vanth is likely an intact impactor<br>"
        f"from a giant collision early in<br>"
        f"solar system history.</i>"
    )
    
    fig.add_trace(go.Scatter3d(
        x=[bary_x], y=[bary_y], z=[bary_z],
        mode='markers',
        marker=dict(
            size=8,
            color=color_map('Orcus'),
            symbol='square-open',
        ),
        name='Orcus-Vanth Barycenter',
        text=[hover_text],
        hovertemplate='%{text}<extra></extra>',
        showlegend=True
    ))
    
    print(f"  [OK] Added Orcus-Vanth barycenter marker at ({bary_x:.7f}, {bary_y:.7f}, {bary_z:.7f}) AU", flush=True)
    
    return fig
def plot_gonggong_xiangliu_orbit(fig, object_name, date, color, show_apsidal_markers=False, center_id='Gonggong'):
    """
    Plot analytical orbit for Xiangliu around Gonggong.
    
    Gonggong-centered only (barycenter mode removed - mass ratio ~0.013 means
    barycenter is only ~312 km from Gonggong center, inside the ~615 km body).
    
    Binary System Parameters (from Kiss et al. 2017, 2019; Astronoo):
    - Total separation: 24,021 km = 0.0001606 AU
    - Period: 25.22 days (Xiangliu likely tidally locked)
    - Mass ratio: M_Xiangliu/M_Gonggong = 0.013
    - Eccentricity: 0.29 (highly eccentric - unusual for TNO binaries)
    - Inclination to ecliptic: ~83 deg (nearly pole-on from Earth)
    
    NOTE: Neither 920225088 (primary) nor 120225088 (secondary) work at JPL Horizons.
    Only the barycenter (20225088) has ephemeris. All component orbits are analytical.
    """
    
    # Binary system physical parameters
    BINARY_PARAMS = {
        'separation_km': 24021,                # Total separation (Kiss et al. 2017)
        'separation_au': 0.0001606,            # = 24,021 km in AU
        'period_days': 25.22,                  # Orbital period
        'eccentricity': 0.29,                  # Highly eccentric (Kiss et al. 2017)
        'inclination_ecliptic': 83.0,          # Inclination to ecliptic (degrees)
        'Omega_ecliptic': 0.0,                 # LAN unknown - assume 0
        'omega': 0.0,                          # Arg of periapsis unknown - assume 0
    }
    
    if object_name != 'Xiangliu':
        print(f"Warning: plot_gonggong_xiangliu_orbit only handles Xiangliu, got {object_name}", flush=True)
        return fig
    
    try:
        # Xiangliu orbits Gonggong at full separation
        a = BINARY_PARAMS['separation_au']  # 0.0001606 AU
        e = BINARY_PARAMS['eccentricity']
        i = BINARY_PARAMS['inclination_ecliptic']
        omega = BINARY_PARAMS['omega']
        Omega = BINARY_PARAMS['Omega_ecliptic']
        period = BINARY_PARAMS['period_days']
        
        epoch_str = f"{date.strftime('%Y-%m-%d')} osc."
        
        print(f"\n[GONGGONG-CENTERED] Xiangliu: using Kiss et al. 2017/2019 analytical orbit", flush=True)
        print(f"  a = {a:.10f} AU ({a * KM_PER_AU:.1f} km from Gonggong)", flush=True)
        print(f"  e = {e:.4f}, i = {i:.1f} deg, Omega = {Omega:.1f} deg", flush=True)
        
        # Generate ellipse points
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        # Orbital plane coordinates
        x_orb = r * np.cos(theta)
        y_orb = r * np.sin(theta)
        z_orb = np.zeros_like(theta)
        
        # Rotate to ecliptic frame
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        
        x_ecl, y_ecl, z_ecl = [], [], []
        for x0, y0, z0 in zip(x_orb, y_orb, z_orb):
            # Rotation by argument of periapsis (omega)
            x1 = x0 * np.cos(omega_rad) - y0 * np.sin(omega_rad)
            y1 = x0 * np.sin(omega_rad) + y0 * np.cos(omega_rad)
            z1 = z0
            
            # Rotation by inclination (i)
            x2 = x1
            y2 = y1 * np.cos(i_rad) - z1 * np.sin(i_rad)
            z2 = y1 * np.sin(i_rad) + z1 * np.cos(i_rad)
            
            # Rotation by longitude of ascending node (Omega)
            x3 = x2 * np.cos(Omega_rad) - y2 * np.sin(Omega_rad)
            y3 = x2 * np.sin(Omega_rad) + y2 * np.cos(Omega_rad)
            z3 = z2
            
            x_ecl.append(x3)
            y_ecl.append(y3)
            z_ecl.append(z3)
        
        # Create hover text
        hover_text = (
            f"<b>Xiangliu Analytical Orbit</b><br>"
            f"Orbit around Gonggong<br>"
            f"<br>a = {_pa.km_text(_pa.accuracy_for('Xiangliu', 'Gonggong'), a*KM_PER_AU)} ({_pa.as_given(a)} AU)<br>"
            f"P = {period:.2f} days<br>"
            f"e = {_pa.as_given(e)} (highly eccentric - unusual for TNO binaries)<br>"
            f"i = {_pa.as_given(i)} deg (to ecliptic, nearly pole-on)<br>"
            f"<br><b>Xiangliu</b><br>"
            f"Diameter: ~100 km (upper limit from tidal evolution)<br>"
            f"Nine-headed serpent minister of water god Gonggong<br>"
            f"<br><b>Data Sources:</b><br>"
            f"Orbit: Kiss et al. 2017, 2019 (ApJ Letters, Icarus)"
        )
        
        # Plot the orbit
        fig.add_trace(
            go.Scatter3d(
                x=x_ecl,
                y=y_ecl,
                z=z_ecl,
                mode='lines',
                line=dict(color=color, width=2, dash='dash'),
                name=f"Xiangliu Analytical Orbit (Epoch: {epoch_str})",
                legendgroup=f"Xiangliu Analytical Orbit (Epoch: {epoch_str})",
                hoverinfo='skip',
                showlegend=True
            )
        )
        # Info marker at midpoint of arc
        info_idx = min(len(x_ecl) // 2, len(x_ecl) - 1)
        fig.add_trace(go.Scatter3d(
            x=[x_ecl[info_idx]], y=[y_ecl[info_idx]], z=[z_ecl[info_idx]],
            mode='markers',
            marker=dict(size=6, color=color, opacity=0.9,
                        symbol='cross', line=dict(color='white', width=1)),
            name='',
            legendgroup=f"Xiangliu Analytical Orbit (Epoch: {epoch_str})",
            text=[hover_text],
            customdata=[f"Xiangliu Analytical Orbit (Epoch: {epoch_str})"],
            hovertemplate='%{text}<extra></extra>',
            showlegend=False
        ))
        
        print(f"  [OK] Plotted Xiangliu analytical orbit ({len(x_ecl)} points)", flush=True)
        
        # Apsidal markers for eccentric orbit (e=0.29, so meaningful)
        if show_apsidal_markers and e > 0.001:
            # Periapsis (closest approach)
            peri_r = a * (1 - e)
            peri_x_orb = peri_r  # Along x-axis in orbital plane
            
            # Rotate periapsis to ecliptic
            x1 = peri_x_orb * np.cos(omega_rad)
            y1 = peri_x_orb * np.sin(omega_rad)
            z1 = 0.0
            x2 = x1
            y2 = y1 * np.cos(i_rad)
            z2 = y1 * np.sin(i_rad)
            peri_x = x2 * np.cos(Omega_rad) - y2 * np.sin(Omega_rad)
            peri_y = x2 * np.sin(Omega_rad) + y2 * np.cos(Omega_rad)
            peri_z = z2
            
            peri_hover = (
                f"<b>Xiangliu Keplerian Periapsis</b><br>"
                f"q = {_pa.orbit_distance_text(_pa.accuracy_for('Xiangliu', 'Gonggong'), peri_r)}<br>"
                f"e = {_pa.as_given(e)}"
                + _orbit_tail(_pa.accuracy_for('Xiangliu', 'Gonggong'), peri_r)
            )
            
            fig.add_trace(go.Scatter3d(
                x=[peri_x], y=[peri_y], z=[peri_z],
                mode='markers',
                marker=dict(color=color, size=6, symbol='square-open'),
                name=f"Xiangliu Keplerian Periapsis",
                text=[peri_hover],
                hovertemplate='%{text}<extra></extra>',
                showlegend=True
            ))
            
            # Apoapsis (farthest point)
            apo_r = a * (1 + e)
            apo_x_orb = -apo_r  # Opposite direction in orbital plane
            
            # Rotate apoapsis to ecliptic
            x1 = apo_x_orb * np.cos(omega_rad)
            y1 = apo_x_orb * np.sin(omega_rad)
            z1 = 0.0
            x2 = x1
            y2 = y1 * np.cos(i_rad)
            z2 = y1 * np.sin(i_rad)
            apo_x = x2 * np.cos(Omega_rad) - y2 * np.sin(Omega_rad)
            apo_y = x2 * np.sin(Omega_rad) + y2 * np.cos(Omega_rad)
            apo_z = z2
            
            apo_hover = (
                f"<b>Xiangliu Keplerian Apoapsis</b><br>"
                f"Q = {_pa.orbit_distance_text(_pa.accuracy_for('Xiangliu', 'Gonggong'), apo_r)}<br>"
                f"e = {_pa.as_given(e)}"
                + _orbit_tail(_pa.accuracy_for('Xiangliu', 'Gonggong'), apo_r)
            )
            
            fig.add_trace(go.Scatter3d(
                x=[apo_x], y=[apo_y], z=[apo_z],
                mode='markers',
                marker=dict(color=color, size=6, symbol='square-open'),
                name=f"Xiangliu Keplerian Apoapsis",
                text=[apo_hover],
                hovertemplate='%{text}<extra></extra>',
                showlegend=True
            ))
            
            print(f"  [OK] Added apsidal markers: q={peri_r*KM_PER_AU:.1f} km, Q={apo_r*KM_PER_AU:.1f} km", flush=True)
        
        return fig
        
    except Exception as ex:
        print(f"Error plotting Xiangliu orbit: {ex}", flush=True)
        traceback.print_exc()
        return fig
def plot_patroclus_barycenter_orbit(fig, object_name, date, color, show_apsidal_markers=False, center_id='Patroclus-Menoetius Barycenter'):
    """
    Plot analytical orbit for objects in the Patroclus-Menoetius binary Trojan system.
    
    When "Patroclus-Menoetius Barycenter" is the center:
    - Patroclus orbits the barycenter (~152 km from center, 78% of mass)
    - Menoetius orbits the barycenter (~540 km from center, 22% of mass)
    
    Binary System Parameters (from Brozovic et al. 2024, AJ 167:104):
    - Total separation: 692.5 +/- 4.0 km = 0.00000463 AU
    - Period: 4.282680 +/- 0.000063 days (doubly synchronous)
    - Mass ratio: M_Patroclus/M_total = 0.7798, M_Menoetius/M_total = 0.2202
    - Eccentricity: 0.004 +/- 0.004 (nearly circular)
    - System GM: 0.09498 km^3/s^2
    
    Orbital plane orientation from JPL Horizons osculating elements:
    - Inclination: 152.53 deg (to J2000 ecliptic)
    - Longitude of Ascending Node: 324.12 deg
    
    Phase reference from JPL Horizons vectors (Patroclus @ barycenter):
    - Epoch: 2033-Mar-03 00:00:00 TDB (JD 2463659.5)
    - Position: X=104.24, Y=-109.12, Z=14.35 km
    """
    import numpy as np
    import plotly.graph_objects as go
    from datetime import datetime
    
    # Binary system physical parameters (from Brozovic et al. 2024)
    BINARY_PARAMS = {
        'separation_km': 692.5,               # Total separation in km
        'separation_au': 692.5 / KM_PER_AU, # 0.00000463 AU
        'period_days': 4.282680,              # Orbital period (doubly synchronous)
        'mass_fraction_patroclus': 0.7798,    # Patroclus mass / total mass
        'mass_fraction_menoetius': 0.2202,    # Menoetius mass / total mass
        'eccentricity': 0.004,                # Nearly circular
        # Orbital plane from JPL Horizons osculating elements (barycenter-centered):
        'inclination_ecliptic': 152.53,       # From Horizons IN value
        'Omega_ecliptic': 324.12,             # From Horizons OM value
        'omega': 0.0,                         # Argument of periapsis (undefined for circular)
    }
    
    # Phase reference from JPL Horizons vectors
    # Patroclus position relative to barycenter on 2033-Mar-03 00:00:00 TDB
    PHASE_REFERENCE = {
        'jd_epoch': 2463659.5,                # 2033-Mar-03 00:00:00 TDB
        'patroclus_x_km': 104.2448,           # X position (km)
        'patroclus_y_km': -109.1216,          # Y position (km)  
        'patroclus_z_km': 14.3532,            # Z position (km)
    }
    
    separation = BINARY_PARAMS['separation_au']
    
    is_barycenter_mode = (center_id == 'Patroclus-Menoetius Barycenter')
    
    if not is_barycenter_mode:
        print(f"Warning: plot_patroclus_barycenter_orbit only supports barycenter mode", flush=True)
        return fig
    
    if object_name not in ['Patroclus', 'Menoetius']:
        print(f"Warning: {object_name} is not part of Patroclus-Menoetius system", flush=True)
        return fig
    
    try:
        # Calculate semi-major axis from mass fractions
        # Heavier body (Patroclus, 78%) is CLOSER to barycenter
        # Lighter body (Menoetius, 22%) is FARTHER from barycenter
        if object_name == 'Patroclus':
            a = separation * BINARY_PARAMS['mass_fraction_menoetius']  # ~152 km
            phase_offset = 0.0  # Patroclus is the reference
        else:  # Menoetius
            a = separation * BINARY_PARAMS['mass_fraction_patroclus']  # ~540 km
            phase_offset = 180.0  # Menoetius is opposite Patroclus
        
        e = BINARY_PARAMS['eccentricity']
        i = BINARY_PARAMS['inclination_ecliptic']
        omega = BINARY_PARAMS['omega']
        Omega = BINARY_PARAMS['Omega_ecliptic']
        period = BINARY_PARAMS['period_days']
        
        # Calculate the reference phase angle from Horizons position
        # First, we need to transform the ecliptic XYZ to orbital plane coordinates
        # to find the true anomaly at the reference epoch
        
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        
        # Reference position in ecliptic coordinates (km -> AU)
        ref_x = PHASE_REFERENCE['patroclus_x_km'] / KM_PER_AU
        ref_y = PHASE_REFERENCE['patroclus_y_km'] / KM_PER_AU
        ref_z = PHASE_REFERENCE['patroclus_z_km'] / KM_PER_AU
        
        # Inverse rotation: Ecliptic -> Orbital plane
        # Step 1: Rotate by -Omega around Z
        x1 = ref_x * np.cos(-Omega_rad) - ref_y * np.sin(-Omega_rad)
        y1 = ref_x * np.sin(-Omega_rad) + ref_y * np.cos(-Omega_rad)
        z1 = ref_z
        
        # Step 2: Rotate by -i around X
        x2 = x1
        y2 = y1 * np.cos(-i_rad) - z1 * np.sin(-i_rad)
        z2 = y1 * np.sin(-i_rad) + z1 * np.cos(-i_rad)
        
        # Step 3: Rotate by -omega around Z
        x_orb = x2 * np.cos(-omega_rad) - y2 * np.sin(-omega_rad)
        y_orb = x2 * np.sin(-omega_rad) + y2 * np.cos(-omega_rad)
        
        # Now x_orb, y_orb are in the orbital plane
        # The true anomaly at reference epoch
        ref_true_anomaly = np.degrees(np.arctan2(y_orb, x_orb))
        
        # Calculate current epoch's Julian Date
        # Python datetime to JD approximation
        jd_2000 = 2451545.0  # J2000.0 = 2000-Jan-01 12:00:00
        days_since_2000 = (date - datetime(2000, 1, 1, 12, 0, 0)).total_seconds() / 86400.0
        current_jd = jd_2000 + days_since_2000
        
        # Days elapsed since reference epoch
        days_elapsed = current_jd - PHASE_REFERENCE['jd_epoch']
        
        # Orbital phase change (degrees) - for nearly circular orbit, mean anomaly ~ true anomaly
        phase_change = 360.0 * (days_elapsed / period)
        
        # Current true anomaly for this object
        current_phase = ref_true_anomaly + phase_change + phase_offset
        
        epoch_str = f"{date.strftime('%Y-%m-%d')} osc."
        
        print(f"\n[PATROCLUS BARYCENTER] {object_name}: using Brozovic et al. 2024 + Horizons phase", flush=True)
        print(f"  a = {a:.10f} AU ({a * KM_PER_AU:.1f} km from barycenter)", flush=True)
        print(f"  e = {e:.4f}, i = {i:.1f} deg, Omega = {Omega:.1f} deg", flush=True)
        print(f"  Reference phase (Patroclus): {ref_true_anomaly:.1f} deg at JD {PHASE_REFERENCE['jd_epoch']}", flush=True)
        print(f"  Days from reference: {days_elapsed:.2f}, Phase change: {phase_change:.1f} deg", flush=True)
        print(f"  Current phase for {object_name}: {current_phase % 360:.1f} deg", flush=True)
        
        # Generate ellipse points starting from current phase
        # This ensures the orbit is drawn in the correct orientation
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        # Orbital plane coordinates (periapsis along x-axis)
        x_orb = r * np.cos(theta)
        y_orb = r * np.sin(theta)
        z_orb = np.zeros_like(theta)
        
        # Rotate to ecliptic frame using standard orbital element rotations
        x_ecl, y_ecl, z_ecl = [], [], []
        for x0, y0, z0 in zip(x_orb, y_orb, z_orb):
            # Rotation by argument of periapsis (omega)
            x1 = x0 * np.cos(omega_rad) - y0 * np.sin(omega_rad)
            y1 = x0 * np.sin(omega_rad) + y0 * np.cos(omega_rad)
            z1 = z0
            
            # Rotation by inclination (i)
            x2 = x1
            y2 = y1 * np.cos(i_rad) - z1 * np.sin(i_rad)
            z2 = y1 * np.sin(i_rad) + z1 * np.cos(i_rad)
            
            # Rotation by longitude of ascending node (Omega)
            x3 = x2 * np.cos(Omega_rad) - y2 * np.sin(Omega_rad)
            y3 = x2 * np.sin(Omega_rad) + y2 * np.cos(Omega_rad)
            z3 = z2
            
            x_ecl.append(x3)
            y_ecl.append(y3)
            z_ecl.append(z3)
        
        # Create hover text
        hover_text = (
            f"<b>{object_name} Analytical Orbit</b><br>"
            f"Binary orbit around barycenter<br>"
            f"a = {_pa.km_text(_pa.accuracy_for(object_name, center_id), a*KM_PER_AU)} ({_pa.au_text(_pa.accuracy_for(object_name, center_id), a)})<br>"
            f"P = {period:.3f} days<br>"
            f"e = {_pa.as_given(e)}<br>"
            f"i = {_pa.as_given(i)} deg (to ecliptic)<br>"
            f"Source: Brozovic et al. 2024 (AJ 167:104)"
        )
        
        # Plot the orbit
        fig.add_trace(
            go.Scatter3d(
                x=x_ecl,
                y=y_ecl,
                z=z_ecl,
                mode='lines',
                line=dict(color=color, width=2, dash='dot'),
                name=f"{object_name} Analytical Orbit (Epoch: {epoch_str})",
                legendgroup=f"{object_name} Analytical Orbit (Epoch: {epoch_str})",
                hoverinfo='skip',
                showlegend=True
            )
        )
        # Info marker at midpoint of arc
        info_idx = min(len(x_ecl) // 2, len(x_ecl) - 1)
        fig.add_trace(go.Scatter3d(
            x=[x_ecl[info_idx]], y=[y_ecl[info_idx]], z=[z_ecl[info_idx]],
            mode='markers',
            marker=dict(size=6, color=color, opacity=0.9,
                        symbol='cross', line=dict(color='white', width=1)),
            name='',
            legendgroup=f"{object_name} Analytical Orbit (Epoch: {epoch_str})",
            text=[hover_text],
            customdata=[f"{object_name} Analytical Orbit (Epoch: {epoch_str})"],
            hovertemplate='%{text}<extra></extra>',
            showlegend=False
        ))
        
        print(f"  [OK] Plotted {object_name} analytical orbit ({len(x_ecl)} points)", flush=True)
        
        # Add current position marker based on calculated phase
        if show_apsidal_markers:
            # Calculate current position using current_phase
            current_phase_rad = np.radians(current_phase)
            r_current = a * (1 - e**2) / (1 + e * np.cos(current_phase_rad))
            
            # Position in orbital plane
            x_pos = r_current * np.cos(current_phase_rad)
            y_pos = r_current * np.sin(current_phase_rad)
            z_pos = 0
            
            # Rotate to ecliptic
            x1 = x_pos * np.cos(omega_rad) - y_pos * np.sin(omega_rad)
            y1 = x_pos * np.sin(omega_rad) + y_pos * np.cos(omega_rad)
            z1 = z_pos
            
            x2 = x1
            y2 = y1 * np.cos(i_rad) - z1 * np.sin(i_rad)
            z2 = y1 * np.sin(i_rad) + z1 * np.cos(i_rad)
            
            x_curr_ecl = x2 * np.cos(Omega_rad) - y2 * np.sin(Omega_rad)
            y_curr_ecl = x2 * np.sin(Omega_rad) + y2 * np.cos(Omega_rad)
            z_curr_ecl = z2
            
            pos_hover = (
                f"<b>{object_name} Keplerian Position</b><br>"
                f"Phase: {current_phase % 360:.1f} deg<br>"
                f"r = {_pa.km_text(_pa.accuracy_for(object_name, center_id), r_current*KM_PER_AU)} ({_pa.au_text(_pa.accuracy_for(object_name, center_id), r_current)})<br>"
                f"e = {_pa.as_given(e)} (nearly circular)<br>"
                f"<i>Note: For nearly circular orbits, periapsis is undefined.</i><br>"
                f"<i>This marker shows the current calculated position,</i><br>"
                f"<i>which should match the Horizons actual position.</i>"
            )
            
            fig.add_trace(
                go.Scatter3d(
                    x=[x_curr_ecl],
                    y=[y_curr_ecl],
                    z=[z_curr_ecl],
                    mode='markers',
                    marker=dict(color=color, size=6, symbol='square'),
                    name=f"{object_name} Keplerian Periapsis",
                    text=[pos_hover],
                    hovertemplate='%{text}<extra></extra>',
                    showlegend=True
                )
            )
        
    except Exception as ex:
        import traceback
        print(f"Error plotting {object_name} barycenter orbit: {ex}", flush=True)
        traceback.print_exc()
    
    return fig


# L-421 (2026-10-10): create_pole_transformation_matrix moved, unchanged,
# to pole_frames.py, so code with no Plotly or Tk can use it. Imported
# here so every caller of idealized_orbits keeps working.
from pole_frames import create_pole_transformation_matrix


def create_planet_transformation_matrix(planet_name):
    # REVIVED 2026-06-01 (Opus 4.8): math core for orient_to_planet_pole() below,
    # which routes Uranus belt/ring geometry (U3). Was dead after per-planet inline
    # rotate_points blocks superseded it; unfudged general construction, render-validated on revival.
    """
    Create a transformation matrix for a planet based on its pole direction.
    Transforms from planet's equatorial coordinates to ecliptic coordinates.
    
    Parameters:
        planet_name (str): Name of the planet
        
    Returns:
        numpy.ndarray: 3x3 transformation matrix
    """
    if planet_name not in planet_poles:
        # For planets without explicit pole directions, use the axial tilt
        if planet_name in planet_tilts:
            tilt_rad = np.radians(planet_tilts[planet_name])
            # Simple rotation matrix around the x-axis
            return np.array([
                [1, 0, 0],
                [0, np.cos(tilt_rad), -np.sin(tilt_rad)],
                [0, np.sin(tilt_rad), np.cos(tilt_rad)]
            ])
        return np.identity(3)  # Identity matrix if no data available
    
    # Get pole direction
    # L-322 Stage D (2026-09-23): Earth's pole is the pole of the plot's
    # date, fetched from Horizons by earth_pole_of_date.py; with no date,
    # or no connection, that module returns the fallback pair the
    # planet_poles entry also holds. Every other body reads its entry.
    if planet_name == 'Earth':
        import earth_pole_of_date
        pole = earth_pole_of_date.pole_of_scene_date()
    else:
        pole = planet_poles[planet_name]
    # L-406 (2026-10-02): the construction lives in
    # create_pole_transformation_matrix above, unchanged.
    return create_pole_transformation_matrix(pole['ra'], pole['dec'])

def orient_to_planet_pole(x, y, z, planet_name):
    """
    Rotate a body-equatorial point cloud into the J2000 ecliptic frame using the
    IAU pole vector for planet_name (via create_planet_transformation_matrix).

    Replaces hand-fitted axial-tilt rotations such as the Uranus 105-deg belt/ring
    fudge with a transform derived from planet_poles. The pole math is unfudged and
    general, but this routing is NEW to the render path -- validate by Mode-5 render,
    no inherited trust. If the geometry comes out mirrored, transpose the matrix
    (basis handedness): use matrix.T @ pts instead of matrix @ pts.

    Parameters:
        x, y, z (array-like): body-equatorial coordinates
        planet_name (str): key into planet_poles

    Returns:
        tuple: (x_ecl, y_ecl, z_ecl) as numpy arrays

    Module updated: June 2026 with Anthropic's Claude Opus 4.8
    """
    matrix = create_planet_transformation_matrix(planet_name)
    pts = np.vstack((np.asarray(x, dtype=float),
                     np.asarray(y, dtype=float),
                     np.asarray(z, dtype=float)))
    rot = matrix @ pts
    return rot[0], rot[1], rot[2]
def plot_satellite_orbit(satellite_name, planetary_params, parent_planet, color, fig=None, 
                         date=None, days_to_plot=None, current_position=None,
                         show_apsidal_markers=False):
    """
    Plot the Keplerian orbit of a satellite around its parent planet.
    
    Parameters:
        satellite_name (str): Name of the satellite
        planetary_params (dict): Dictionary containing orbital parameters for all objects
        parent_planet (str): Name of the parent planet
        color (str): Color to use for the orbit line
        fig (plotly.graph_objects.Figure): Existing figure to add the orbit to
        date (datetime): Date for the calculation
        days_to_plot (float): Number of days to plot
        current_position (dict): Current position with 'x', 'y', 'z' keys
        
    Returns:
        plotly.graph_objects.Figure: Figure with the satellite orbit added
    """
    if fig is None:
        fig = go.Figure()
    
    try:
        # Get the orbital parameters for this specific satellite
        if satellite_name not in planetary_params:
            print(f"Error: No orbital parameters found for {satellite_name}", flush=True)
            return fig
            
        orbital_params = planetary_params[satellite_name]
        
        # Extract orbital elements
        a = orbital_params.get('a', 0)  # Semi-major axis in AU
        e = orbital_params.get('e', 0)  # Eccentricity
        i = orbital_params.get('i', 0)  # Inclination in degrees
        omega = orbital_params.get('omega', 0)  # Argument of periapsis in degrees
        Omega = orbital_params.get('Omega', 0)  # Longitude of ascending node in degrees
        
        print(f"\nPlotting {satellite_name} orbit around {parent_planet}", flush=True)
        print(f"Orbital elements: a={a}, e={e}, i={i} deg, omega={omega} deg, Omega={Omega} deg", flush=True)
        
        # Calculate angular range based on days_to_plot
        if days_to_plot is not None and days_to_plot > 0:
            # Get the satellite's orbital period
            if 'orbital_period_days' in orbital_params:
                period_days = orbital_params['orbital_period_days']
            else:
                # L-431 build 2: the period JPL gave, saved in the orbit cache
                # for this view, then the typed table KNOWN_ORBITAL_PERIODS,
                # by orbital_period's fallback order (the typed table came
                # first until build 2)
                _p = _op.period_for_computation(satellite_name, parent_planet)
                if _p['days'] is not None:
                    period_days = _p['days']
                    if _p['kind'] == _op.KIND_TYPED:
                        print(f"  {satellite_name}: typed period, not fetched from JPL", flush=True)
                else:
                    # Fallback for unknown satellites
                    print(f"  Warning: No known period for {satellite_name}, using default", flush=True)
                    period_days = 10  # Default fallback
            
            orbital_fraction = days_to_plot / period_days
            max_angle = 2 * np.pi * orbital_fraction
            
            # Generate orbit points only for the requested time range
            num_points = max(30, int(360 * min(orbital_fraction, 1.0)))  # At least 30 points
            theta = np.linspace(0, max_angle, num_points)
            print(f"  Plotting {days_to_plot} days = {orbital_fraction:.2f} orbits (period: {period_days:.3f} days)", flush=True)
        else:
            # Full orbit
            theta = np.linspace(0, 2*np.pi, 360)  # 360 points for smoothness
        # Generate ellipse in orbital plane
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        # Convert angles to radians
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        # Standard orbital element rotation sequence
        # 1. Longitude of ascending node (Omega) around z-axis
        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, Omega_rad, 'z')
        # 2. Inclination (i) around x-axis
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        # 3. Argument of periapsis (omega) around z-axis
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, omega_rad, 'z')
        
        # Transformation from a planet's equatorial frame to ecliptic frame:
        # 
        # This solution follows an important pattern we discovered across multiple planetary systems:
        # - For Mars satellites: Y-axis rotation of 25.19 deg (Mars's axial tilt) aligns orbits properly
        # - For Uranus satellites: Matching X and Y rotations of 97.77 deg (Uranus's axial tilt) creates proper alignment
        #
        # General principle: When satellite orbital elements are defined in a planet's equatorial reference frame
        # (as documented by JPL), the transformation to the ecliptic frame must incorporate the planet's axial tilt
        # in a manner that reflects the planet's specific orientation in space.
        #
        # For planets with moderate axial tilts (Mars), a single rotation may suffice.
        # For planets with extreme axial tilts (Uranus), compound rotations around multiple axes are required.
        #
        # This transformation correctly maps from the satellite's native reference frame (the planet's equator)
        # to the ecliptic reference frame used in our visualization.
        # Apply transformation based on the planet
        if parent_planet == 'Mars':
            # This 25 deg value is particularly interesting because it's very close to Mars' axial tilt of 25.19 deg. 
            # This suggests there might be a direct relationship between Mars' axial tilt and the reference frame used 
            # for defining its satellites' orbital elements. The fact that Deimos aligns better at 25 deg while Phobos aligns 
            # better at 26 deg could be related to: 1) Small differences in how each moon's orbital elements were measured or 
            # calculated. 2) The fact that Phobos orbits much closer to Mars and might be more affected by Mars' non-spherical 
            # gravity field 3) Possible time-dependent variations in the orbital planes. To put this discovery in context: we've 
            # essentially found that Mars' moons' orbital elements are defined in a reference frame that requires a Y-axis 
            # rotation approximately equal to Mars' axial tilt to align with the ecliptic reference frame used in your 
            # visualization. This makes intuitive sense astronomically, as it suggests the orbital elements are defined relative 
            # to Mars' equatorial plane.
            #
            # Using Mars' exact axial tilt (25.19 deg) as the Y-axis rotation value creates a perfect astronomical justification 
            # for the transformation. It strongly suggests that the orbital elements for Mars' satellites are indeed defined 
            # relative to Mars' equatorial plane, which makes sense from a planetary science perspective.
            #
            # "Reference Frame Note: The orbital elements for Mars' satellites (Phobos and Deimos) are provided relative to 
            # Mars' equatorial plane. When transforming these elements to ecliptic coordinates for visualization, a rotation 
            # of 25.19 deg around the Y-axis (equivalent to Mars' axial tilt) should be applied after the standard orbital element 
            # rotations."
            # 
            # A Y-axis rotation (not X) is needed because it represents a rotation around 
            # the ecliptic plane's normal axis, which correctly positions the orbital planes
            # of Phobos and Deimos relative to Mars' orbital plane.
            # Transform from Mars equatorial to ecliptic coordinates
            # Using Mars' axial tilt. Note: A small (~10-20 deg) offset remains
            # between Keplerian and actual orbits, likely due to JPL's specific
            # convention for defining the ascending node reference.
            #Different reference conventions: JPL might use a slightly different convention for defining the ascending node that 
            # we haven't identified         
            # Small systematic errors: The ~10-20 deg offset might be inherent to how the orbital elements are defined
            # Time-dependent effects: Small variations in Mars' orientation that aren't captured in a static transformation
            # Your time-varying elements are working correctly:
            # Omega change: -157.9 deg per year (matches expected -158 deg)
            # omega change: 27.0 deg per year (matches expected +27 deg)
            #This confirms the precession calculations are accurate.
            if date is not None:
                # Override static orbital elements with time-varying ones
                orbital_params = calculate_mars_satellite_elements(date, satellite_name)
                print(f"Using time-varying elements for {satellite_name} at {date}", flush=True)
                
                # Re-extract the updated orbital elements
                a = orbital_params.get('a', 0)
                e = orbital_params.get('e', 0)
                i = orbital_params.get('i', 0)
                omega = orbital_params.get('omega', 0)
                Omega = orbital_params.get('Omega', 0)
                
                print(f"  Time-varying: a={a:.6f} AU, e={e:.6f}, i={i:.2f} deg, omega={omega:.2f} deg, Omega={Omega:.2f} deg", flush=True)
                # Regenerate the orbit with new elements
                theta = np.linspace(0, 2*np.pi, 360)
                r = a * (1 - e**2) / (1 + e * np.cos(theta))
                
                x_orbit = r * np.cos(theta)
                y_orbit = r * np.sin(theta)
                z_orbit = np.zeros_like(theta)
                
                # Convert updated angles to radians
                i_rad = np.radians(i)
                omega_rad = np.radians(omega)
                Omega_rad = np.radians(Omega)
                
                # Apply standard orbital rotations with updated elements
                x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, Omega_rad, 'z')
                x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
                x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, omega_rad, 'z')
            # The Y-rotation of 25.19 deg suggests the node reference is already 
            # aligned with the ecliptic in some way. However, there's still
            # a visible offset in your plot.
            
            # Try this refined approach: -- not used because it does not resolve the discrepancy
            # 1. First apply a small Z-rotation to account for the remaining offset
    #        z_adjustment = np.radians(15)  # Tune this based on the visual offset. 
    #        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, z_adjustment, 'z')
            
            # 2. Then apply the Mars tilt
            mars_y_rotation = np.radians(25.19)
            x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, mars_y_rotation, 'y')
            print(f"Transformation applied: Mars with Y-axis rotation of 25.19 deg", flush=True)   
    #        z_adjustment = np.radians(10)  # Shift the z adjustment after the y adjustment -- does not improve the discrepancy
    #        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, z_adjustment, 'z') 
        elif parent_planet == 'Jupiter':
            # Jupiter moons with time-varying MEAN elements
            JUPITER_MOONS = ['Io', 'Europa', 'Ganymede', 'Callisto', 
                             'Metis', 'Adrastea', 'Amalthea', 'Thebe']
            
            if satellite_name in JUPITER_MOONS and date is not None:
                # Get time-varying mean elements
                time_varying_params = calculate_jupiter_satellite_elements(date, satellite_name)
                
                if time_varying_params is not None:
                    print(f"Using time-varying MEAN elements for {satellite_name} at {date}", flush=True)
                    
                    # Re-extract updated elements
                    a = time_varying_params.get('a', 0)
                    e = time_varying_params.get('e', 0)
                    i = time_varying_params.get('i', 0)
                    omega = time_varying_params.get('omega', 0)
                    Omega = time_varying_params.get('Omega', 0)
                    
                    print(f"  Mean elements: a={a:.6f} AU, e={e:.6f}, i={i:.4f} deg (Jupiter eq)", flush=True)
                    
                    # Regenerate orbit with updated elements
                    theta = np.linspace(0, 2*np.pi, 360)
                    r = a * (1 - e**2) / (1 + e * np.cos(theta))
                    
                    x_orbit = r * np.cos(theta)
                    y_orbit = r * np.sin(theta)
                    z_orbit = np.zeros_like(theta)
                    
                    # Apply rotations
                    i_rad = np.radians(i)
                    omega_rad = np.radians(omega)
                    Omega_rad = np.radians(Omega)
                    
                    x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, Omega_rad, 'z')
                    x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
                    x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, omega_rad, 'z')
            
            # Transform from Jupiter equatorial to ecliptic
            jupiter_tilt = np.radians(3.13)
            x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, jupiter_tilt, 'x')
            print(f"  Transform: Jupiter equatorial [OK] ecliptic (3.13 deg X-rotation)", flush=True)
        elif parent_planet == 'Saturn':
            if satellite_name == 'Phoebe':
                # Special transformation for Phoebe - irregular retrograde satellite
                # From JPL Horizons header: "mean values with respect to local Laplace plane"
                
                # Transform from Laplace plane to ecliptic:
                # 1. First align with Saturn's orbital plane
                saturn_orbit_inc = np.radians(2.485)  # Saturn's orbital inclination
                saturn_orbit_node = np.radians(113.665)  # Saturn's ascending node
                
                # 2. Apply a partial rotation between Saturn's equator and orbital plane
                # Phoebe is far enough that Laplace plane is tilted from equatorial plane
                laplace_tilt = np.radians(17.0)  # Increased from 15 deg based on residuals
                
                # 3. Additional node alignment correction
                # Based on the Y-component difference in normals, we need a Z rotation
                node_correction = np.radians(-30.0)  # Empirical adjustment
                
                # Apply transformations in sequence:
                # a) Rotate from Laplace plane toward Saturn's orbital plane
                x_rot1, y_rot1, z_rot1 = rotate_points(x_temp, y_temp, z_temp, -laplace_tilt, 'x')
                
                # b) Apply node correction to align ascending nodes
                x_rot2, y_rot2, z_rot2 = rotate_points(x_rot1, y_rot1, z_rot1, node_correction, 'z')
                
                # c) Transform to ecliptic using Saturn's orbital elements
                x_rot3, y_rot3, z_rot3 = rotate_points(x_rot2, y_rot2, z_rot2, -saturn_orbit_node, 'z')
                x_final, y_final, z_final = rotate_points(x_rot3, y_rot3, z_rot3, -saturn_orbit_inc, 'x')
                
                print(f"Transformation applied: Phoebe from Laplace plane to ecliptic (enhanced)", flush=True)
# Saturn moons (except Phoebe) - follows Jupiter pattern. The calculate_saturn_satellite_elements() function currently only has 
# elements for the 8 major moons (Mimas through Iapetus). For Pan, Daphnis, Prometheus, and Pandora, it returns None and prints a warning.
            else:
                # Saturn moons with time-varying MEAN elements (same pattern as Jupiter)
                if satellite_name in SATURN_MOONS and date is not None:
                    # Get time-varying mean elements
                    time_varying_params = calculate_saturn_satellite_elements(date, satellite_name)
                    
                    if time_varying_params is not None:
                        print(f"Using time-varying MEAN elements for {satellite_name} at {date}", flush=True)
                        
                        # Re-extract updated elements
                        a = time_varying_params.get('a', 0)
                        e = time_varying_params.get('e', 0)
                        i = time_varying_params.get('i', 0)
                        omega = time_varying_params.get('omega', 0)
                        Omega = time_varying_params.get('Omega', 0)
                        
                        print(f"  Mean elements: a={a:.6f} AU, e={e:.6f}, i={i:.4f} deg (Saturn eq)", flush=True)
                        
                        # Regenerate FULL orbit with updated elements
                        theta = np.linspace(0, 2*np.pi, 360)
                        r = a * (1 - e**2) / (1 + e * np.cos(theta))
                        
                        x_orbit = r * np.cos(theta)
                        y_orbit = r * np.sin(theta)
                        z_orbit = np.zeros_like(theta)
                        
                        # Apply rotations with updated elements
                        i_rad = np.radians(i)
                        omega_rad = np.radians(omega)
                        Omega_rad = np.radians(Omega)
                        
                        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, Omega_rad, 'z')
                        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
                        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, omega_rad, 'z')
                
                # Transform from Saturn equatorial to ecliptic (same as Jupiter pattern)
                saturn_tilt = np.radians(-26.73)  # Saturn's axial tilt (negative for correct direction)
                x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, saturn_tilt, 'x')
                print(f"  Transform: Saturn equatorial [OK] ecliptic (-26.73 deg X-rotation)", flush=True)
        elif parent_planet == 'Uranus':
            # Transformation from Uranus's equatorial frame to ecliptic frame:
            # 
            # The orbital elements in JPL Horizons are defined relative to Uranus's
            # equatorial plane (per JPL documentation), requiring a transformation
            # to the ecliptic reference frame used in our visualization.
            #
            # Our optimal transformation uses two sequential rotations:
            # 1. First rotation (X+): 105 deg rotation around the X-axis
            # 2. Second rotation (Y+): 105 deg rotation around the Y-axis
            #
            # This compound rotation of 105 deg (rather than Uranus's nominal axial tilt of 97.77 deg)
            # was determined through empirical testing to provide the best alignment between
            # Keplerian and actual satellite orbits. The 7 deg difference may account for:
            #   - Reference frame subtleties not captured in simple transformations
            #   - Uranus's magnetic field orientation (which is offset from its rotation axis)
            #   - The combined effect of Uranus's obliquity and orbital inclination
            #   - Possible reference epoch differences
            #
            # This solution follows a pattern we discovered across planetary systems:
            # - For Mars: Y-axis rotation of ~25 deg (Mars's axial tilt) aligns satellite orbits
            # - For Uranus: Matching X and Y rotations of 105 deg creates optimal alignment
            #
            # The need for dual-axis rotation reflects Uranus's unique 3D orientation
            # in space, where its equatorial plane is nearly perpendicular to its orbital plane.
            uranus_tilt = 105  # uranus tilt is 97.77 degrees            
            
            # First apply rotation around x-axis
            x_rot1, y_rot1, z_rot1 = rotate_points(x_temp, y_temp, z_temp, np.radians(uranus_tilt), 'x')
            
            # Then apply rotation around y-axis with the same angle
            x_final, y_final, z_final = rotate_points(x_rot1, y_rot1, z_rot1, np.radians(uranus_tilt), 'y')
            
            print(f"Transformation applied: Uranus with X and Y rotations of {uranus_tilt} deg", flush=True)
            
            # This transformation was determined by testing and provides the best visual alignment
            # between the Keplerian orbits and the actual orbits of Uranian satellites
        elif parent_planet == 'Neptune':
            if satellite_name == 'Triton':
                # Special transformation for Triton, Neptune's largest moon
                # Triton's orbital elements are defined relative to Neptune's equatorial plane
                # To transform to ecliptic coordinates, we use Neptune's pole orientation
                
                # Step 1: Rotate around z-axis by Neptune's pole Right Ascension
                # This aligns the x-axis with the line of nodes (intersection of Neptune's equator and the ecliptic)
                ra_pole = np.radians(planet_poles['Neptune']['ra'])
                x_rot1, y_rot1, z_rot1 = rotate_points(x_temp, y_temp, z_temp, ra_pole, 'z')
                
                # Step 2: Rotate around x-axis by (90 deg - Neptune's pole Declination)
                # This tilts the orbital plane to match Neptune's equatorial tilt relative to the ecliptic
                dec_pole = np.radians(90 - planet_poles['Neptune']['dec'])
                x_rot2, y_rot2, z_rot2 = rotate_points(x_rot1, y_rot1, z_rot1, dec_pole, 'x')
                
                # Step 3: Fine-tuning with a 3 deg z-axis rotation
                # This small adjustment compensates for reference frame differences between
                # Neptune's pole coordinates and Triton's orbital elements
                x_final, y_final, z_final = rotate_points(x_rot2, y_rot2, z_rot2, np.radians(3), 'z')
                
                print(f"Transformation applied: Triton with Neptune pole orientation + 3 deg z-axis adjustment", flush=True)
            else:
                # Standard transformation for other Neptune satellites
                tilt_rad = np.radians(planet_tilts['Neptune'])
                x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, tilt_rad, 'x')
        elif parent_planet == 'Pluto':
            # DEPRECATED (L-509, obsolete code, its second case; Tony's
            # ruling of 2026-11-06): an analytic orbit of a Pluto moon
            # drawn around Pluto, part of the Pluto-centred view. The
            # dispatch in plot_idealized_orbits sends the five moons in
            # PLUTO_MOONS to Mode 2 before it reaches this function.
            # Unchanged, marked; removed with that view.
            # Special case for Pluto's satellites
            # Apply the optimized transformation: X-Tilt->Y-Tilt->Z-105
            
            # Get Pluto's axial tilt
            pluto_tilt = planet_tilts.get('Pluto', -122.53)
            pluto_tilt_rad = np.radians(pluto_tilt)
            
            # 1. X-axis rotation by Pluto's tilt
            x_rotated, y_rotated, z_rotated = rotate_points(x_temp, y_temp, z_temp, pluto_tilt_rad, 'x')
            # 2. Y-axis rotation by Pluto's tilt
            x_rotated, y_rotated, z_rotated = rotate_points(x_rotated, y_rotated, z_rotated, pluto_tilt_rad, 'y')
            # 3. Z-axis rotation by -105 degrees
            z_angle = np.radians(-105)
            x_final, y_final, z_final = rotate_points(x_rotated, y_rotated, z_rotated, z_angle, 'z')
            
            print(f"Transformation applied: Pluto X-Tilt->Y-Tilt->Z-105", flush=True)
        elif parent_planet in planet_tilts:
            # Use recorded tilt for other planets
            tilt_rad = np.radians(planet_tilts[parent_planet])
            x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, tilt_rad, 'x')
            print(f"Transformation applied: {parent_planet} with tilt={planet_tilts[parent_planet]} deg", flush=True)
            
        else:
            # No transformation for planets without tilt data
            x_final, y_final, z_final = x_temp, y_temp, z_temp
            print(f"No transformation applied for {parent_planet} (no tilt data available)", flush=True)
        
        # Create hover text for the orbit
        # Check if epoch exists in orbital_params (from planetary_params)
        # Do this BEFORE the Mars conditional so it's available for all satellites
        epoch_from_data = orbital_params.get('epoch', None)
        
        # Special analytical note for Mars moons with time-varying elements
        if parent_planet == 'Mars' and satellite_name in ['Phobos', 'Deimos']:
            analytical_note = (
                "<br><br><i>Analytical orbit uses time-varying elements<br>"
                "calculated for this specific date.<br>"
                "<br>Elements updated based on secular variations:<br>"
                "* Apsidal precession (omega changes with time)<br>"
                "* Nodal regression (Omega changes with time)<br>"
                "* Mars equatorial bulge gravitational field effects<br>"
                "* Solar gravitational perturbations<br>"
                "<br>Shows general orbital geometry valid<br>"
                "over months for this epoch.</i>"
            )
            date_str = date.strftime('%Y-%m-%d %H:%M UTC') if date else 'N/A'
            hover_text = (
                f"{satellite_name} Analytical Orbit<br>"
                f"Elements calculated for: {date_str}<br>"
                f"a={_pa.as_given(a)} AU<br>"
                f"e={_pa.as_given(e)}<br>"
                f"i={_pa.as_given(i)} deg"
                f"{analytical_note}"
            )
            # Check if epoch exists in orbital_params (from planetary_params)
            # Build orbit label - use epoch from data if it exists
            if epoch_from_data:
                orbit_label = f"{satellite_name} Analytical Orbit (Epoch: {epoch_from_data})"
            else:
                # For Mars moons with time-varying elements, show the calculation date
                epoch_str = date.strftime('%Y-%m-%d') if date else 'epoch'
                orbit_label = f"{satellite_name} Analytical Orbit (Epoch: {epoch_str})"
        
        elif parent_planet == 'Jupiter' and satellite_name in ['Io', 'Europa', 'Ganymede', 'Callisto', 
                                                                'Metis', 'Adrastea', 'Amalthea', 'Thebe']:
            # Special analytical note for Jupiter moons with time-varying elements
            analytical_note = (
                "<br><br><i>Analytical orbit uses mean elements<br>"
                "in Jupiter equatorial frame.<br>"
                "<br>Mean orbital parameters account for:<br>"
                "* Jupiter equatorial bulge gravitational field (oblateness)<br>"
                "* Time-averaged perturbations<br>"
                "* Orbital precession effects<br>"
                "* Other Galilean moon interactions<br>"
                "<br>Transformed from Jupiter equatorial<br>"
                "to ecliptic frame (+3.13 deg tilt).<br>"
                "<br>Shows time-averaged orbital geometry<br>"
                "valid over orbital periods.</i>"
            )
            date_str = date.strftime('%Y-%m-%d %H:%M UTC') if date else 'N/A'
            hover_text = (
                f"{satellite_name} Analytical Orbit<br>"
                f"Mean elements (Jupiter equatorial frame)<br>"
                f"Calculation date: {date_str}<br>"
                f"a={_pa.as_given(a)} AU<br>"
                f"e={_pa.as_given(e)}<br>"
                f"i={_pa.as_given(i)} deg (before transform)"
                f"{analytical_note}"
            )
            
            # Build orbit label
            if epoch_from_data:
                orbit_label = f"{satellite_name} Analytical Orbit (Epoch: {epoch_from_data})"
            else:
                # For Jupiter moons with time-varying elements, don't show epoch (mean elements)
                orbit_label = f"{satellite_name} Analytical Orbit"
        
        else:
            # All other satellites - use epoch from data if it exists
            if epoch_from_data:
                # Epoch exists in data - use it
                hover_text = f"{satellite_name} Analytical Orbit<br>Epoch: {epoch_from_data}<br>a={_pa.as_given(a)} AU<br>e={_pa.as_given(e)}<br>i={_pa.as_given(i)} deg"
                orbit_label = f"{satellite_name} Analytical Orbit (Epoch: {epoch_from_data})"
            else:
                # No epoch in data - don't show one
                hover_text = f"{satellite_name} Analytical Orbit<br>a={_pa.as_given(a)} AU<br>e={_pa.as_given(e)}<br>i={_pa.as_given(i)} deg"
                orbit_label = f"{satellite_name} Analytical Orbit"
        # Add the orbit trace to the figure
        fig.add_trace(
            go.Scatter3d(
                x=x_final,
                y=y_final,
                z=z_final,
                mode='lines',
                line=dict(dash='dot', width=1, color=color),
                name=orbit_label,
                legendgroup=orbit_label,
                hoverinfo='skip',
                showlegend=True
            )
        )
        # Info marker at midpoint of arc
        info_idx = min(len(x_final) // 2, len(x_final) - 1)
        fig.add_trace(go.Scatter3d(
            x=[x_final[info_idx]], y=[y_final[info_idx]], z=[z_final[info_idx]],
            mode='markers',
            marker=dict(size=6, color=color, opacity=0.9,
                        symbol='cross', line=dict(color='white', width=1)),
            name='',
            legendgroup=orbit_label,
            text=[hover_text],
            customdata=[orbit_label],
            hovertemplate='%{text}<extra></extra>',
            showlegend=False
        ))
        # Add markers at key points
        # Get semi-major axis in km for distance calculations        
        # Convert semi-major axis from AU to km
        a_km = a * KM_PER_AU  # convert AU to km
        
        # Find periapsis (closest approach to parent)
        periapsis_idx = np.argmin(r)
        
        # Prepare orbital parameters for apsidal markers
        orbital_params = planetary_params[satellite_name]
        
        # Add periapsis marker with proper date calculation
        if show_apsidal_markers:  # ADD THIS CONDITION
            add_perihelion_marker(
                fig,
                x_final[periapsis_idx],
                y_final[periapsis_idx],
                z_final[periapsis_idx],
                satellite_name,
                a,
                e,
                date if date else utc_now(),
                current_position,
                orbital_params,
                lambda x: color,  # Simple color function
                q=r[periapsis_idx], # Pass the periapsis distance
                center_body=parent_planet  # Use parent planet for terminology
            )
        # Find apoapsis (farthest point from parent)
        apoapsis_idx = np.argmax(r)
        
        # Add apoapsis marker with proper date calculation
        if show_apsidal_markers:  # ADD THIS CONDITION
            add_apohelion_marker(
                fig,
                x_final[apoapsis_idx],
                y_final[apoapsis_idx],
                z_final[apoapsis_idx],
                satellite_name,
                a,
                e,
                date if date else utc_now(),
                current_position,
                orbital_params,
                lambda x: color,  # Simple color function
                center_body=parent_planet  # Use parent planet for terminology
            )
        
        return fig
    
    except Exception as e:
        print(f"Error plotting {satellite_name} orbit: {e}", flush=True)
        return fig
# Add this function to idealized_orbits.py
def calculate_moon_orbital_elements(date):
    """
    Calculate Moon's orbital elements for a specific date
    Using time-varying mean elements with major perturbations
    
    Parameters:
        date (datetime): Date for which to calculate elements
        
    Returns:
        dict: Dictionary containing orbital elements {a, e, i, omega, Omega}
    """
    # Calculate Julian centuries since J2000.0
    j2000 = datetime(2000, 1, 1, 12, 0, 0)  # J2000.0 epoch
    T = (date - j2000).total_seconds() / (36525.0 * 86400.0)  # Julian centuries
    
    # Mean orbital elements with secular variations
    # These values are from JPL and are relative to the ecliptic
    a = 0.002570  # AU (384,400 km) - relatively stable
    
    # Base eccentricity with secular variation
    e_base = 0.0549  # Mean eccentricity
    
    # Inclination to ecliptic (not Earth's equator!)
    i = 5.145  # degrees - mean inclination to ecliptic
    
    # Node regression (retrograde motion)
    # The Moon's node completes one cycle in about 18.6 years
    Omega = 125.08 - 0.0529538083 * (date - j2000).days  # degrees/day
    
    # Apsidal precession
    # The Moon's line of apsides completes one cycle in about 8.85 years  
    omega = 318.15 + 0.1643573223 * (date - j2000).days  # degrees/day
    
    # Calculate perturbations for more accuracy
    # Days since J2000
    d = (date - j2000).days
    
    # Mean anomalies
    M_moon = (134.963 + 13.064993 * d) % 360  # Moon's mean anomaly
    M_sun = (357.529 + 0.98560028 * d) % 360   # Sun's mean anomaly
    D = (297.850 + 12.190749 * d) % 360        # Mean elongation
    
    # Convert to radians
    M_moon_rad = np.radians(M_moon)
    M_sun_rad = np.radians(M_sun)
    D_rad = np.radians(D)
    
    # Apply perturbations to eccentricity
    # Evection (largest perturbation)
    e_evection = 0.01098 * np.cos(2*D_rad - M_moon_rad)
    e = e_base + e_evection
    
    # Ensure physical bounds
    e = max(0.026, min(e, 0.077))
    
    # Normalize angles
    omega = omega % 360.0
    Omega = Omega % 360.0
    
    return {
        'a': a,
        'e': e,
        'i': i,
        'omega': omega,
        'Omega': Omega
    }
def plot_mars_moon_osculating_orbit(fig, satellite_name, horizons_id, date, color, parent_planet='Mars'):
    """
    Plot osculating orbit for Mars satellites (Phobos/Deimos)
    Similar to Moon's osculating orbit implementation
    
    Parameters:
        fig: Plotly figure object
        satellite_name: Name of satellite ('Phobos' or 'Deimos')
        horizons_id: JPL Horizons ID for the satellite
        date: datetime object for the epoch
        color: Color for the orbit line
        parent_planet: Name of parent planet (should be 'Mars')
        
    Returns:
        fig: Updated Plotly figure
    """
    print(f"\n[OSCULATING] Fetching elements for {satellite_name}...", flush=True)
    
    # Load from cache (pre-fetch already prompted user, so just use cache)
    from osculating_cache_manager import load_cache
    cache = load_cache()
    
    # Check if we have cached elements
    if satellite_name in cache:
#        osc_elements = cache[satellite_name]
        osc_elements = cache[satellite_name]['elements']  # Access 'elements' sub-dict
        print(f"  Using cached osculating elements", flush=True)
    else:
        print(f"  Warning: No osculating elements in cache for {satellite_name}", flush=True)
        return fig
    
    # Extract elements
    a_osc = osc_elements['a']
    e_osc = osc_elements['e']
    i_osc = osc_elements['i']
    omega_osc = osc_elements['omega']
    Omega_osc = osc_elements['Omega']
    epoch_osc = osc_elements.get('epoch', 'N/A')
    
    print(f"\n[OSCULATING] {satellite_name} orbital elements:", flush=True)
    print(f"  Epoch: {epoch_osc}", flush=True)
    print(f"  a = {a_osc:.6f} AU", flush=True)
    print(f"  e = {e_osc:.6f}", flush=True)
    print(f"  i = {i_osc:.2f} deg", flush=True)
    print(f"  omega = {omega_osc:.2f} deg", flush=True)
    print(f"  Omega = {Omega_osc:.2f} deg", flush=True)
    
    # Generate orbit points (full orbit)
    theta = np.linspace(0, 2*np.pi, 360)
    
    # Calculate radius for each point
    r_osc = a_osc * (1 - e_osc**2) / (1 + e_osc * np.cos(theta))
    
    # Convert to Cartesian coordinates in orbital plane
    x_orbit_osc = r_osc * np.cos(theta)
    y_orbit_osc = r_osc * np.sin(theta)
    z_orbit_osc = np.zeros_like(theta)
    
    # Apply orbital element rotations
    i_rad_osc = np.radians(i_osc)
    omega_rad_osc = np.radians(omega_osc)
    Omega_rad_osc = np.radians(Omega_osc)
    
# Standard orbital rotation sequence
    # NOTE: JPL osculating elements for Mars satellites come in ECLIPTIC frame (i ~ 27 deg)
    # This is DIFFERENT from analytical elements which are in Mars equatorial frame (i ~ 1-2 deg)
    # Therefore we do NOT apply the Mars Y-rotation here!
    
    # 1. Rotate by argument of periapsis (omega) around z-axis
    x_temp, y_temp, z_temp = rotate_points(x_orbit_osc, y_orbit_osc, z_orbit_osc, omega_rad_osc, 'z')
    # 2. Rotate by inclination (i) around x-axis  
    x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad_osc, 'x')
    # 3. Rotate by longitude of ascending node (Omega) around z-axis
    x_final_osc, y_final_osc, z_final_osc = rotate_points(x_temp, y_temp, z_temp, Omega_rad_osc, 'z')
    
    # NO Mars Y-rotation needed - elements are already in ecliptic frame!
    print(f"  Note: Osculating elements are in ecliptic frame (i={i_osc:.2f} deg), no Mars rotation applied", flush=True)
    
    # Create hover text
    date_str = date.strftime('%Y-%m-%d %H:%M UTC')
    osculating_note = (
        "<br><br><i>Osculating orbit uses instantaneous elements<br>"
        "from JPL Horizons at specific epoch.<br>"
        "Shows exact orbital state at epoch time.<br>"
        "<br>Incorporates all physical effects:<br>"
        "* Mars equatorial bulge gravitational field<br>"
        "* Solar perturbations<br>"
        "* Tidal effects<br>"
        "* N-body gravitational interactions</i>"
    )
    hover_text_osc = (
        f"{satellite_name} Osculating Orbit<br>"
        f"Epoch: {epoch_osc}<br>"
        f"a={_pa.as_given(a_osc)} AU<br>"
        f"e={_pa.as_given(e_osc)}<br>"
        f"i={_pa.as_given(i_osc)} deg"
        f"{osculating_note}"
    )
    
    # Add osculating trace (dashed line)
    fig.add_trace(
        go.Scatter3d(
            x=x_final_osc,
            y=y_final_osc,
            z=z_final_osc,
            mode='lines',
            line=dict(dash='dash', width=2, color=color),
            name=f"{satellite_name} Osculating Orbit (Epoch: {epoch_osc})",
            legendgroup=f"{satellite_name} Osculating Orbit (Epoch: {epoch_osc})",
            hoverinfo='skip',
            showlegend=True
        )
    )
    # Info marker at midpoint of arc
    info_idx = min(len(x_final_osc) // 2, len(x_final_osc) - 1)
    fig.add_trace(go.Scatter3d(
        x=[x_final_osc[info_idx]], y=[y_final_osc[info_idx]], z=[z_final_osc[info_idx]],
        mode='markers',
        marker=dict(size=6, color=color, opacity=0.9,
                    symbol='cross', line=dict(color='white', width=1)),
        name='',
        legendgroup=f"{satellite_name} Osculating Orbit (Epoch: {epoch_osc})",
        text=[hover_text_osc],
        customdata=[f"{satellite_name} Osculating Orbit (Epoch: {epoch_osc})"],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    ))
    
    print(f"  [OK] Added osculating orbit trace for {satellite_name}", flush=True)
    
    return fig
def plot_moon_ideal_orbit(fig, date, center_object_name='Earth', color=None, days_to_plot=None, 
                          current_position=None, show_apsidal_markers=False, planetary_params=None): 
    """
    Plot BOTH the Moon's analytical and osculating orbits for educational comparison.
    
    Parameters:
        fig: Plotly figure object
        date: datetime object for the calculation epoch
        center_object_name: Name of the central body (should be 'Earth' for Moon)
        color: Color for the orbit line
        days_to_plot: Number of days to plot
        current_position: Dict with 'x', 'y', 'z' keys for current position
        planetary_params: Dictionary containing osculating elements (if available)
    """
    
    # Debug: Show current position if provided
    if current_position:
        print(f"[INFO] Moon current position: x={current_position['x']:.6f}, y={current_position['y']:.6f}, z={current_position['z']:.6f} AU", flush=True)    
    # Use default Moon color if not specified
    if color is None:
        from constants_new import color_map
        color = color_map('Moon')
    
    # Always draw complete orbit(s) - Keplerian trace shows the predicted path,
    # not the traveled path. Partial arcs require TA offset to start at the
    # body's current position, but full ellipses are visually correct regardless.
    if days_to_plot is not None and days_to_plot > 0:
        # L-431 build 2: the Moon's period by the fallback order -- fetched
        # around Earth if it has been, then the typed table, marked. The
        # typed 27.321661 that stood here as a default was a second typed
        # copy, disagreeing with the table's 27.321582.
        _p = _op.period_for_computation('Moon', center_object_name)
        moon_period_days = _p['days']
        if moon_period_days is None:
            print("  [WARN] No period for the Moon: drawing one orbit", flush=True)
            moon_period_days = days_to_plot
        orbital_fraction = max(1.0, days_to_plot / moon_period_days)
    else:
        orbital_fraction = 1.0
    
    num_points = int(360 * orbital_fraction)
    num_points = min(num_points, 7200)
    
    theta = np.linspace(0, 2 * np.pi * orbital_fraction, num_points)
    
    # ==================== PLOT ANALYTICAL ORBIT ====================
    # Always plot the analytical orbit (time-averaged elements)
    analytical_elements = calculate_moon_orbital_elements(date)
    
    a_ana = analytical_elements['a']
    e_ana = analytical_elements['e']
    i_ana = analytical_elements['i']
    omega_ana = analytical_elements['omega']
    Omega_ana = analytical_elements['Omega']
    
    print(f"\n[ANALYTICAL] Moon orbital elements for {date.strftime('%Y-%m-%d')}:", flush=True)
    print(f"  a = {a_ana:.6f} AU", flush=True)
    print(f"  e = {e_ana:.6f}", flush=True)
    print(f"  i = {i_ana:.2f} deg", flush=True)
    print(f"  omega = {omega_ana:.2f} deg", flush=True)
    print(f"  Omega = {Omega_ana:.2f} deg", flush=True)
    
    # Calculate analytical orbit
    r_ana = a_ana * (1 - e_ana**2) / (1 + e_ana * np.cos(theta))
    x_orbit_ana = r_ana * np.cos(theta)
    y_orbit_ana = r_ana * np.sin(theta)
    z_orbit_ana = np.zeros_like(theta)
    
    # Apply rotations for analytical orbit
    i_rad_ana = np.radians(i_ana)
    omega_rad_ana = np.radians(omega_ana)
    Omega_rad_ana = np.radians(Omega_ana)
    
    x_temp, y_temp, z_temp = rotate_points(x_orbit_ana, y_orbit_ana, z_orbit_ana, omega_rad_ana, 'z')
    x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad_ana, 'x')
    x_final_ana, y_final_ana, z_final_ana = rotate_points(x_temp, y_temp, z_temp, Omega_rad_ana, 'z')
    
    # Create hover text for analytical orbit
    date_str = date.strftime('%Y-%m-%d %H:%M UTC')
    analytical_note = (
        "<br><br><i>Analytical orbit uses time-varying elements<br>"
        "calculated for this specific date.<br>"
        "<br>Elements updated based on secular variations:<br>"
        "* Apsidal precession (omega changes with time)<br>"
        "* Nodal regression (Omega changes with time)<br>"
        "* Solar gravitational perturbations<br>"
        "* Earth's gravitational effects<br>"
        "<br>Shows general orbital geometry valid<br>"
        "over months for this epoch.</i>"
    )
    hover_text_ana = f"Moon Analytical Orbit<br>Date: {date_str}<br>a={_pa.au_text(_pa.accuracy_not_from_jpl('Earth'), a_ana)}<br>e={e_ana:.6f}<br>i={i_ana:.2f} deg<br>" + '<br>'.join(_pa.accuracy_lines(_pa.accuracy_not_from_jpl('Earth'))) + f"{analytical_note}"
    
    # Add analytical trace
    fig.add_trace(
        go.Scatter3d(
            x=x_final_ana,
            y=y_final_ana,
            z=z_final_ana,
            mode='lines',
            line=dict(dash='dot', width=2, color=color),
            name=f"Moon Analytical Orbit (Epoch: {date.strftime('%Y-%m-%d')})",
            legendgroup=f"Moon Analytical Orbit (Epoch: {date.strftime('%Y-%m-%d')})",
            hoverinfo='skip',
            showlegend=True
        )
    )
    # Info marker at midpoint of arc
    info_idx = min(len(x_final_ana) // 2, len(x_final_ana) - 1)
    fig.add_trace(go.Scatter3d(
        x=[x_final_ana[info_idx]], y=[y_final_ana[info_idx]], z=[z_final_ana[info_idx]],
        mode='markers',
        marker=dict(size=6, color=color, opacity=0.9,
                    symbol='cross', line=dict(color='white', width=1)),
        name='',
        legendgroup=f"Moon Analytical Orbit (Epoch: {date.strftime('%Y-%m-%d')})",
        text=[hover_text_ana],
        customdata=[f"Moon Analytical Orbit (Epoch: {date.strftime('%Y-%m-%d')})"],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    ))
    
    # ==================== PLOT OSCULATING ORBIT (if available) ====================
        
    if planetary_params is not None:
        # planetary_params is already the Moon's elements dict (not the full dict)
        osc_elements = planetary_params
        a_osc = osc_elements['a']
        e_osc = osc_elements['e']
        i_osc = osc_elements['i']
        omega_osc = osc_elements['omega']
        Omega_osc = osc_elements['Omega']
        epoch_osc = osc_elements.get('epoch', 'N/A')
        
        print(f"\n[OSCULATING] Moon orbital elements:", flush=True)
        print(f"  Epoch: {epoch_osc}", flush=True)
        print(f"  a = {a_osc:.6f} AU", flush=True)
        print(f"  e = {e_osc:.6f}", flush=True)
        print(f"  i = {i_osc:.2f} deg", flush=True)
        print(f"  omega = {omega_osc:.2f} deg", flush=True)
        print(f"  Omega = {Omega_osc:.2f} deg", flush=True)
        
        # Calculate osculating orbit
        r_osc = a_osc * (1 - e_osc**2) / (1 + e_osc * np.cos(theta))
        x_orbit_osc = r_osc * np.cos(theta)
        y_orbit_osc = r_osc * np.sin(theta)
        z_orbit_osc = np.zeros_like(theta)
        
        # Apply rotations for osculating orbit
        i_rad_osc = np.radians(i_osc)
        omega_rad_osc = np.radians(omega_osc)
        Omega_rad_osc = np.radians(Omega_osc)
        
        x_temp, y_temp, z_temp = rotate_points(x_orbit_osc, y_orbit_osc, z_orbit_osc, omega_rad_osc, 'z')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad_osc, 'x')
        x_final_osc, y_final_osc, z_final_osc = rotate_points(x_temp, y_temp, z_temp, Omega_rad_osc, 'z')
        
        # Create hover text for osculating orbit
        osculating_note = (
            "<br><br><i>Osculating orbit 'kisses' actual position at epoch,<br>"
            "then diverges as perturbations accumulate from:<br>"
            "* Solar gravity (largest effect)<br>"
            "* Earth's oblateness (J2 - equatorial bulge)<br>"
            "  causes nodal precession (Omega rotates ~19.3 deg/yr)<br>"
            "* Tidal forces<br>"
            "<br>It fits only the present position, not past or future positions.<br>"
            "<br>See 'Orbital Parameter Visualization' for equatorial bulge details</i>"
        )
        hover_text_osc = f"Moon Osculating Orbit<br>Epoch: {epoch_osc}<br>a={_pa.as_given(a_osc)} AU<br>e={_pa.as_given(e_osc)}<br>i={_pa.as_given(i_osc)} deg{osculating_note}"
        
        # Add osculating trace with different line style
        fig.add_trace(
            go.Scatter3d(
                x=x_final_osc,
                y=y_final_osc,
                z=z_final_osc,
                mode='lines',
                line=dict(dash='dash', width=2, color=color),  # Dashed line to distinguish from analytical
                name=f"Moon Osculating Orbit (Epoch: {epoch_osc})",
                legendgroup=f"Moon Osculating Orbit (Epoch: {epoch_osc})",
                hoverinfo='skip',
                showlegend=True
            )
        )
        # Info marker at midpoint of arc
        info_idx = min(len(x_final_osc) // 2, len(x_final_osc) - 1)
        fig.add_trace(go.Scatter3d(
            x=[x_final_osc[info_idx]], y=[y_final_osc[info_idx]], z=[z_final_osc[info_idx]],
            mode='markers',
            marker=dict(size=6, color=color, opacity=0.9,
                        symbol='cross', line=dict(color='white', width=1)),
            name='',
            legendgroup=f"Moon Osculating Orbit (Epoch: {epoch_osc})",
            text=[hover_text_osc],
            customdata=[f"Moon Osculating Orbit (Epoch: {epoch_osc})"],
            hovertemplate='%{text}<extra></extra>',
            showlegend=False
        ))
    else:
        print(f"[INFO] No osculating elements available for Moon - showing analytical orbit only", flush=True)
    
    # ==================== APSIDAL MARKERS ====================
    if show_apsidal_markers:
        # Use analytical elements for apsidal marker positions
        # Calculate positions using analytical orbit
        r_ana = a_ana * (1 - e_ana**2) / (1 + e_ana * np.cos(theta))
        
        # Find periapsis (closest approach - perigee for Moon)
        periapsis_idx = np.argmin(r_ana)
        
        # Prepare orbital parameters dictionary
        orbital_params = {
            'a': a_ana,
            'e': e_ana,
            'i': i_ana,
            'omega': omega_ana,
            'Omega': Omega_ana
        }
        
        # Add TP if available from analytical elements
        if 'TP' in analytical_elements:
            orbital_params['TP'] = analytical_elements['TP']
        
        # Import standard apsidal marker functions
        from apsidal_markers import add_perihelion_marker, add_apohelion_marker
        
        # Add perigee marker (uses standard function)
        add_perihelion_marker(
            fig,
            x_final_ana[periapsis_idx],
            y_final_ana[periapsis_idx],
            z_final_ana[periapsis_idx],
            'Moon',
            a_ana,
            e_ana,
            date,
            current_position,
            orbital_params,
            lambda x: color,  # Color function
            q=r_ana[periapsis_idx],  # Periapsis distance
            center_body='Earth'  # Will use "Perigee" terminology
        )
        
        # Find apoapsis (farthest point - apogee for Moon)
        apoapsis_idx = np.argmax(r_ana)
        
        # Add apogee marker (uses standard function)
        add_apohelion_marker(
            fig,
            x_final_ana[apoapsis_idx],
            y_final_ana[apoapsis_idx],
            z_final_ana[apoapsis_idx],
            'Moon',
            a_ana,
            e_ana,
            date,
            current_position,
            orbital_params,
            lambda x: color,  # Color function
            center_body='Earth'  # Will use "Apogee" terminology
        )
    
    return fig
def plot_earth_moon_barycenter_orbit(fig, object_name, date, color, show_apsidal_markers=False, center_id='Earth'):
    """
    Plot osculating orbit for objects in the Earth-Moon binary system.
    
    Supports TWO center modes:
    1. center_id='Earth' - Traditional view, Moon orbits Earth
    2. center_id='Earth-Moon Barycenter' - Binary view, BOTH objects orbit barycenter
    
    When "Earth-Moon Barycenter" is the center:
    - Earth orbits the barycenter (tiny orbit ~0.0000312 AU = ~4,670 km)
    - Moon orbits the barycenter (large orbit ~0.00254 AU = ~379,730 km)
    
    Unlike Pluto-Charon or Orcus-Vanth, the barycenter is INSIDE Earth.
    But Earth still wobbles around it every 27.32 days!
    
    All osculating elements from JPL Horizons are in ECLIPTIC frame (J2000.0).
    JPL Horizons has direct ephemeris for both 399@3 (Earth at EMB) and 301@3 (Moon at EMB).
    
    Binary System Parameters:
    - Average separation: 384,400 km = 0.00257 AU
    - Period: 27.32 days (sidereal)
    - Mass ratio: M_Moon/M_Earth = 0.01230 (1.23%)
    - Barycenter: ~4,670 km from Earth center (INSIDE Earth, radius 6,371 km)
    - Moon's orbital inclination to ecliptic: ~5.145 deg
    """
    
    # Horizons IDs for Earth-Moon system objects
    EARTH_MOON_IDS = {
        'Earth': '399',    # Earth body center
        'Moon': '301',     # Moon body center
    }
    
    # Binary system physical parameters
    BINARY_PARAMS = {
        'separation_au': 0.002570,        # 384,400 km average separation
        # FIXED 2026-12-01 (L-536): labelled "Sidereal orbital period",
        # wrong: 27.321582 days is the TROPICAL month (Wikipedia, "Lunar
        # month", citing the Explanatory Supplement, 1961, and Lang, 2012);
        # the sidereal is 27.321661. Typed; no hover prints it since L-536,
        # which print the Moon's measured period through
        # orbital_period.period_hover_lines and period_text.
        'period_days': 27.321582,         # the tropical month, typed
        'mass_ratio': 0.01230,            # M_Moon / M_Earth
        'eccentricity': 0.0549,           # Moon's orbital eccentricity
        # Fallback angular elements (only used if cache unavailable)
        'inclination_ecliptic': 5.145,    # To J2000 ecliptic
        'Omega_ecliptic': 125.0,          # Longitude of ascending node (precesses with 18.6 yr period)
        'omega': 318.0,                   # Argument of periapsis (approximate)
    }
    
    mass_ratio = BINARY_PARAMS['mass_ratio']
    separation = BINARY_PARAMS['separation_au']
    
    horizons_id = EARTH_MOON_IDS.get(object_name)
    if not horizons_id:
        print(f"Warning: No Horizons ID for {object_name} in Earth-Moon system", flush=True)
        return fig
    
    is_barycenter_mode = (center_id == 'Earth-Moon Barycenter')
    
    try:
        from osculating_cache_manager import load_cache, get_cache_key
        cache = load_cache()
        
        if is_barycenter_mode and object_name in ['Earth', 'Moon']:
            # BARYCENTER MODE for Earth/Moon:
            # Try to use barycentric osculating elements from cache first
            # Fall back to calculated values if not available
            
            cache_key = get_cache_key(object_name, '@3')  # e.g., 'Earth@3', 'Moon@3'
            
            if cache_key in cache:
                # USE ACTUAL BARYCENTRIC OSCULATING ELEMENTS
                elements = cache[cache_key]['elements']
                a = elements.get('a', 0)
                e = elements.get('e', BINARY_PARAMS['eccentricity'])
                i = elements.get('i', BINARY_PARAMS['inclination_ecliptic'])
                omega = elements.get('omega', BINARY_PARAMS['omega'])
                Omega = elements.get('Omega', BINARY_PARAMS['Omega_ecliptic'])
                epoch = elements.get('epoch', f"{date.strftime('%Y-%m-%d')}")
                print(f"\n[EMB BARYCENTER MODE] {object_name}: using barycentric osculating elements ({cache_key})", flush=True)
                print(f"  a={a:.7f} AU ({a * KM_PER_AU:.1f} km from barycenter)", flush=True)
                print(f"  e={e:.6f}, i={i:.2f} deg, Omega={Omega:.2f} deg, omega={omega:.2f} deg", flush=True)
            else:
                # FALLBACK: Calculate from mass ratio + angular elements from Moon's Earth-centered cache
                print(f"\n[EMB BARYCENTER MODE] {object_name}: no barycentric cache ({cache_key}), using calculated values", flush=True)
                
                # Calculate semi-major axis from mass ratio
                if object_name == 'Earth':
                    a = separation * mass_ratio / (1 + mass_ratio)  # ~0.0000312 AU (~4,670 km)
                else:  # Moon
                    a = separation * 1.0 / (1 + mass_ratio)  # ~0.00254 AU (~379,730 km)
                
                e = BINARY_PARAMS['eccentricity']
                
                # Get angular elements from Moon's Earth-centered cache (defines the orbital plane)
                if 'Moon' in cache:
                    cached_elements = cache['Moon']['elements']
                    i = cached_elements.get('i', BINARY_PARAMS['inclination_ecliptic'])
                    omega = cached_elements.get('omega', BINARY_PARAMS['omega'])
                    Omega = cached_elements.get('Omega', BINARY_PARAMS['Omega_ecliptic'])
                    epoch = cached_elements.get('epoch', f"{date.strftime('%Y-%m-%d')}")
                    print(f"  Using Moon's Earth-centered angular elements as fallback", flush=True)
                else:
                    # Final fallback to approximations
                    i = BINARY_PARAMS['inclination_ecliptic']
                    omega = BINARY_PARAMS['omega']
                    Omega = BINARY_PARAMS['Omega_ecliptic']
                    epoch = f"{date.strftime('%Y-%m-%d')} (approx)"
                    print(f"  Using fallback angular elements (no cache)", flush=True)
                
                print(f"  a={a:.7f} AU ({a * KM_PER_AU:.1f} km from barycenter)", flush=True)
                print(f"  i={i:.2f} deg, Omega={Omega:.2f} deg, omega={omega:.2f} deg", flush=True)
        else:
            # EARTH-CENTERED MODE (traditional view):
            # Use Moon's cached osculating elements directly
            print(f"\n[OSCULATING] Loading cached elements for {object_name} (Earth-Moon)...", flush=True)
            
            if object_name in cache:
                elements = cache[object_name]['elements']
                print(f"  [OK] Using cached osculating elements", flush=True)
            elif object_name in planetary_params:
                elements = planetary_params[object_name]
                print(f"  [OK] Using analytical elements from planetary_params", flush=True)
            else:
                print(f"  Warning: No elements found for {object_name}", flush=True)
                return fig
            
            a = elements.get('a', 0)
            e = elements.get('e', 0)
            i = elements.get('i', 0)
            omega = elements.get('omega', 0)
            Omega = elements.get('Omega', 0)
            epoch = elements.get('epoch', 'analytical')
        
        # Skip if no valid semi-major axis
        if a == 0:
            print(f"  Warning: Zero semi-major axis for {object_name}", flush=True)
            return fig
        
        print(f"  Plotting: a={a:.7f} AU, i={i:.4f} deg (ecliptic), epoch={epoch}", flush=True)
        
        # Generate orbital path
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        
        # Standard Keplerian rotation sequence
        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, omega_rad, 'z')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, Omega_rad, 'z')
        
        # Build hover text based on mode and object
        if is_barycenter_mode:
            # L-536: the system's period, as the Moon's own hover prints it
            # -- measured once around Earth, through the one formatter -- in
            # place of the typed BINARY_PARAMS figure these hovers printed.
            _moon_period = _op.resolve_display_period(
                'Moon', 'Earth-Moon Barycenter', typed_table=KNOWN_ORBITAL_PERIODS,
                for_printing=True)
            _period_lines = _op.period_hover_lines(_moon_period)
            _period_days = _op.period_text(_moon_period)
            if object_name == 'Earth':
                hover_text_osc = (
                    f"<b>Earth's Osculating Orbit around Barycenter</b><br>"
                    f"<i>The tiny wobble of our home planet</i><br><br>"
                    f"<b>Orbital Elements (Epoch: {epoch}):</b><br>"
                    f"a = {_pa.distance_text(_pa.accuracy_for(object_name, center_id), a)} <i>[calculated]</i><br>"
                    f"e = {_pa.as_given(e)}<br>"
                    f"i = {_pa.as_given(i)} deg to ecliptic <i>[osculating]</i><br>"
                    f"{_period_lines}<br><br>"
                    f"<b>Why Earth's orbit is tiny:</b><br>"
                    f"<i>Earth is ~81x more massive than the Moon,<br>"
                    f"so it orbits much closer to the barycenter.<br>"
                    f"Like a heavy adult on a see-saw sitting<br>"
                    f"right next to the pivot point!</i><br><br>"
                    f"<b>The barycenter is INSIDE Earth!</b><br>"
                    f"<i>~4,670 km from center (~1,700 km below surface)<br>"
                    f"Between the outer core and lower mantle.<br>"
                    f"Compare: Pluto-Charon barycenter is OUTSIDE Pluto!</i><br><br>"
                    f"<b>Note:</b> <i>This wobble affects Earth's<br>"
                    f"heliocentric orbit - the Sun sees Earth<br>"
                    f"oscillating monthly around the EMB.</i>"
                )
            elif object_name == 'Moon':
                hover_text_osc = (
                    f"<b>Moon's Osculating Orbit around Barycenter</b><br>"
                    f"<i>The larger orbit of the pair</i><br><br>"
                    f"<b>Orbital Elements (Epoch: {epoch}):</b><br>"
                    f"a = {_pa.distance_text(_pa.accuracy_for(object_name, center_id), a)} <i>[calculated]</i><br>"
                    f"e = {_pa.as_given(e)}<br>"
                    f"i = {_pa.as_given(i)} deg to ecliptic <i>[osculating]</i><br>"
                    f"{_period_lines}<br><br>"
                    f"<b>Why Moon's orbit is larger:</b><br>"
                    f"<i>The Moon is only 1.23% of Earth's mass,<br>"
                    f"so it orbits much farther from the barycenter.<br>"
                    f"Like a child on a see-saw sitting<br>"
                    f"far from the pivot point!</i><br><br>"
                    f"<b>The Dance:</b><br>"
                    f"<i>Earth and Moon orbit their common center<br>"
                    f"of mass every {_period_days} days. The Moon's orbit<br>"
                    f"is inclined ~5.1 deg to the ecliptic,<br>"
                    f"causing the barycenter to bob up and down<br>"
                    f"relative to Earth's orbital plane.</i>"
                )
            else:
                hover_text_osc = (
                    f"<b>{object_name} Osculating Orbit</b><br>"
                    f"Epoch: {epoch}<br>"
                    f"a={_pa.as_given(a)} AU, e={_pa.as_given(e)}, i={_pa.as_given(i)} deg"
                )
        else:
            hover_text_osc = (
                f"<b>{object_name} Osculating Orbit</b><br>"
                f"<i>(around Earth center)</i><br><br>"
                f"Epoch: {epoch}<br>"
                f"a = {_pa.as_given(a)} AU, e = {_pa.as_given(e)}<br>"
                f"i = {_pa.as_given(i)} deg (J2000 ecliptic)"
            )
        
        # Determine line style
        line_style = dict(color=color, width=2, dash='dash')
        orbit_label = f'{object_name} Osculating Orbit (Epoch: {epoch})'
        
        fig.add_trace(go.Scatter3d(
            x=x_final, y=y_final, z=z_final,
            mode='lines',
            line=line_style,
            name=orbit_label,
            legendgroup=orbit_label,
            hoverinfo='skip',
            showlegend=True
        ))
        # Info marker at midpoint of arc
        info_idx = min(len(x_final) // 2, len(x_final) - 1)
        fig.add_trace(go.Scatter3d(
            x=[x_final[info_idx]], y=[y_final[info_idx]], z=[z_final[info_idx]],
            mode='markers',
            marker=dict(size=6, color=color, opacity=0.9,
                        symbol='cross', line=dict(color='white', width=1)),
            name='',
            legendgroup=orbit_label,
            text=[hover_text_osc],
            customdata=[orbit_label],
            hovertemplate='%{text}<extra></extra>',
            showlegend=False
        ))
        
        print(f"  [OK] Added {object_name} orbit (center: {center_id})", flush=True)
        return fig
        
    except Exception as e:
        print(f"Error plotting {object_name} Earth-Moon orbit: {e}", flush=True)
        traceback.print_exc()
        return fig
def add_earth_moon_barycenter_marker(fig, date, moon_position=None):
    """
    Add the Earth-Moon barycenter marker to Earth-centered view.
    
    The barycenter is ~4,670 km from Earth's center toward the Moon.
    This is INSIDE Earth's surface (radius ~6,371 km)!
    It sits between the outer core and lower mantle.
    
    Parameters:
        fig: Plotly figure
        date: Current date for position calculation
        moon_position: Dict with Moon's x, y, z position (if available)
    """
    # Barycenter distance from Earth center in AU
    # Calculation: separation x (m_moon / (m_earth + m_moon))
    # Calculation+: = 384,400 km x (0.01230 / 1.01230) ~ 4,672 km ~ 0.0000312 AU
    BARYCENTER_DIST_AU = 0.0000312
    
    if moon_position and moon_position.get('x') is not None:
        # Calculate unit vector from Earth toward Moon
        mx, my, mz = moon_position['x'], moon_position['y'], moon_position['z']
        moon_dist = (mx**2 + my**2 + mz**2)**0.5
        
        if moon_dist > 0:
            # Barycenter is along the Earth-Moon line
            bary_x = BARYCENTER_DIST_AU * (mx / moon_dist)
            bary_y = BARYCENTER_DIST_AU * (my / moon_dist)
            bary_z = BARYCENTER_DIST_AU * (mz / moon_dist)
        else:
            bary_x, bary_y, bary_z = BARYCENTER_DIST_AU, 0, 0
    else:
        # Fallback: place on +X axis
        bary_x, bary_y, bary_z = BARYCENTER_DIST_AU, 0, 0
    
    hover_text = (
        f"<b>Earth-Moon Barycenter</b><br>"
        f"<i>Center of mass of the Earth-Moon system</i><br><br>"
        f"Distance from Earth center: ~4,670 km<br>"
        f"Distance below Earth surface: ~1,700 km<br>"
        f"Location: between outer core and lower mantle<br>"
        f"<br><b>Why this matters:</b><br>"
        f"<i>Earth WOBBLES around this point every month!<br>"
        f"The barycenter is inside Earth (unlike Pluto-Charon<br>"
        f"where it's outside both bodies), but the wobble<br>"
        f"is real and measurable.<br><br>"
        f"The Sun-EMB Lagrange points (L1-L5) orbit<br>"
        f"this point, not Earth's center. JWST, SOHO,<br>"
        f"and other spacecraft 'orbit' a point defined<br>"
        f"by this barycenter's path around the Sun.<br><br>"
        f"Mass ratio: Moon/Earth = 1.23%<br>"
        f"Highest of any planet-moon system!<br>"
        f"(Compare: Io/Jupiter = 0.005%)</i>"
    )
    
    fig.add_trace(go.Scatter3d(
        x=[bary_x], y=[bary_y], z=[bary_z],
        mode='markers',
        marker=dict(
            size=8,
            color=color_map('Earth'),
            symbol='square-open',
        ),
        name='Earth-Moon Barycenter',
        text=[hover_text],
        hovertemplate='%{text}<extra></extra>',
        showlegend=True
    ))
    
    print(f"  [OK] Added Earth-Moon barycenter marker at ({bary_x:.7f}, {bary_y:.7f}, {bary_z:.7f}) AU", flush=True)
    
    return fig
def generate_hyperbolic_orbit_points(a, e, i, omega, Omega, rotate_points, max_distance=100):
    """
    Generate points for a hyperbolic orbit trajectory.
    Enhanced to handle very high eccentricity cases.
    
    Parameters:
        a: Semi-major axis (negative for hyperbolic orbits)
        e: Eccentricity (> 1 for hyperbolic orbits)
        i: Inclination in degrees
        omega: Argument of perihelion in degrees
        Omega: Longitude of ascending node in degrees
        rotate_points: Function to rotate points
        max_distance: Maximum distance from Sun to plot (AU)
    
    Returns:
        tuple: (x_final, y_final, z_final, q) where q is perihelion distance
    """
    # Calculate perihelion distance
    q = abs(a) * (e - 1)
    
    # For hyperbolic orbits, the true anomaly range is limited
    theta_inf = np.arccos(-1/e)  # Asymptotic true anomaly
    
    # For very high eccentricity, we need special handling
    if e > 5:
        # High eccentricity: focus on the visible region
        # Calculate the true anomaly where r = max_distance
        # r = a(e^2 - 1) / (1 + e*cos(theta))
        # Solving for theta: cos(theta) = (a(e^2 - 1)/r - 1) / e
        
        cos_theta_max = ((abs(a) * (e**2 - 1) / max_distance) - 1) / e
        
        if cos_theta_max >= -1 and cos_theta_max <= 1:
            theta_visible = np.arccos(cos_theta_max)
            # Use the smaller angle
            theta_limit = min(theta_inf - 0.01, theta_visible)
        else:
            # Very extreme case - just show near perihelion
            theta_limit = min(theta_inf - 0.01, np.pi/4)  # Max 45 degrees
        
        # Use more points for smoother curve
        num_points = 1000
    else:
        # Standard approach for moderate eccentricity
        theta_limit = theta_inf - 0.1  # Use 0.1 radian margin
        num_points = 500
    
    # Create array of true anomaly values
    theta = np.linspace(-theta_limit, theta_limit, num_points)
    
    # Calculate radius for each true anomaly
    r = abs(a) * (e**2 - 1) / (1 + e * np.cos(theta))
    
    # Filter out points that are too far from the Sun
    valid_mask = (r > 0) & (r <= max_distance)
    
    # Check if we have enough valid points
    if np.sum(valid_mask) < 50:
        # If too few points, focus on perihelion region
        if e > 10:
            # For extremely high eccentricity, use very small angle range
            theta_perihelion = np.linspace(-0.05, 0.05, 200)  # +/-2.9 degrees
        else:
            # For high eccentricity, use small angle range
            theta_perihelion = np.linspace(-np.pi/6, np.pi/6, 500)  # +/-30 degrees
        
        r_perihelion = abs(a) * (e**2 - 1) / (1 + e * np.cos(theta_perihelion))
        valid_perihelion = (r_perihelion > 0) & (r_perihelion <= max_distance * 1.5)
        
        if np.sum(valid_perihelion) > 10:
            theta = theta_perihelion[valid_perihelion]
            r = r_perihelion[valid_perihelion]
        else:
            # Last resort: just create a small arc at perihelion
            print(f"Warning: Extremely high eccentricity (e={e:.6f}), showing minimal trajectory", flush=True)
            theta = np.linspace(-0.01, 0.01, 20)
            r = abs(a) * (e**2 - 1) / (1 + e * np.cos(theta))
    else:
        theta = theta[valid_mask]
        r = r[valid_mask]
    
    # Convert to Cartesian coordinates in orbital plane
    x_orbit = r * np.cos(theta)
    y_orbit = r * np.sin(theta)
    z_orbit = np.zeros_like(theta)
    
    # Convert angles to radians
    i_rad = np.radians(i)
    omega_rad = np.radians(omega)
    Omega_rad = np.radians(Omega)
    
    # Apply orbital element rotations
    x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, omega_rad, 'z')
    x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
    x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, Omega_rad, 'z')
    
    return x_final, y_final, z_final, q
def plot_idealized_orbits(fig, objects_to_plot, center_id='Sun', objects=None, 
                          planetary_params=None, parent_planets=None, color_map=None, 
                          date=None, days_to_plot=None, current_positions=None, fetch_position=None, 
                          show_apsidal_markers=False, parent_window=None):
    """
    Plot Keplerian orbits for planets, dwarf planets, asteroids, KBOs, and moons.
    For non-Sun centers, only plots moons of that center body.
    
    Parameters:
        fig (plotly.graph_objects.Figure): The figure to add orbits to
        objects_to_plot (list): List of object names to potentially plot orbits for
        center_id (str): The central body ('Sun' or a planet name)
        objects (list): List of object dictionaries with metadata
        planetary_params (dict): Dictionary of orbital parameters for each object
        parent_planets (dict): Dictionary mapping parent planets to their satellites
        color_map (callable): Function to get color for an object by name
        date (datetime): Date for time-varying orbital elements (used for Moon)
        
    Returns:
        plotly.graph_objects.Figure: Figure with Keplerian orbits added
    """
    # CRITICAL: Import numpy at the function level
    import numpy as np
    import plotly.graph_objects as go
    from datetime import datetime, timedelta
    # Create name to object mapping
    obj_dict = {obj['name']: obj for obj in objects} if objects else {}
    # If current_positions not provided, try to extract from objects parameter
    if current_positions is None and objects is not None:
        current_positions = {}
        for obj in objects:
            if hasattr(obj, 'name') and hasattr(obj, 'x') and hasattr(obj, 'y') and hasattr(obj, 'z'):
                current_positions[obj.name] = {
                    'x': obj.x,
                    'y': obj.y, 
                    'z': obj.z
                }
    # Track skipped objects by category
    skipped = {
        'satellites': [],
        'comets': [],
        'missions': [],
        'no_params': [],
        'invalid_orbit': [],
        'error': []  # ADD THIS LINE
    }
    plotted = []
    # If days_to_plot not provided, try to get from GUI
    if days_to_plot is None:
#        try:
#            days_to_plot = int(days_to_plot_entry.get())
#        except:
        days_to_plot = 365  # Default fallback
    # Add date parameter default
    if date is None:
        date = utc_now()
    # If objects parameter is None, handle gracefully
    if objects is None:
        print("Warning: objects list is None, cannot determine object properties", flush=True)
        return fig
        
    # If planetary_params is None, handle gracefully
    if planetary_params is None:
        print("Warning: planetary_params is None, cannot plot Keplerian orbits", flush=True)
        return fig
        
    # If parent_planets is None, handle gracefully
    if parent_planets is None:
        print("Warning: parent_planets is None, cannot determine satellite relationships", flush=True)
        return fig
        
    # If color_map is None, use a default function
    if color_map is None:
        from constants_new import color_map       
    # In the section where we plot satellites of the center object:
    if center_id != 'Sun':
        # Get list of moons for this center
        moons = parent_planets.get(center_id, [])
        
        # Filter objects_to_plot to only include moons of this center
        objects_to_plot = [obj for obj in objects_to_plot if obj in moons]
        
        # For each satellite of the center object
        for moon_name in objects_to_plot:
            # Find the object in the objects list
            moon_info = next((obj for obj in objects if obj['name'] == moon_name), None)
            if moon_info is None:
                continue
                 
            # Special handling for Earth's Moon with time-varying elements
            if moon_name == 'Moon' and center_id == 'Earth':
                # Get Moon's current position from current_positions
                moon_current_pos = current_positions.get('Moon') if current_positions else None
                moon_params = planetary_params.get('Moon') if planetary_params else None
                fig = plot_moon_ideal_orbit(fig, date, center_id, color_map(moon_name), days_to_plot,
                                            current_position=moon_current_pos,
                                            show_apsidal_markers=show_apsidal_markers,
                                            planetary_params=moon_params)
                # NEW: Add barycenter marker for Earth-centered view
                moon_pos = current_positions.get('Moon') if current_positions else None
                fig = add_earth_moon_barycenter_marker(fig, date, moon_position=moon_pos)
            # NEW: Earth-Moon BARYCENTER mode
            elif center_id == 'Earth-Moon Barycenter' and moon_name in ['Earth', 'Moon']:
                if date:
                    fig = plot_earth_moon_barycenter_orbit(
                        fig, moon_name, date, color_map(moon_name),
                        show_apsidal_markers=show_apsidal_markers,
                        center_id=center_id
                    )
            # Special handling for Mars moons with dual-orbit system
            elif moon_name in ['Phobos', 'Deimos'] and center_id == 'Mars':
                # Get satellite's current position
                satellite_current_pos = current_positions.get(moon_name) if current_positions else None
                
                # DECISION: Skip analytical orbit for Mars moons (June 2026).
                # Removed for consistency with Jupiter/Saturn/Uranus/Neptune (all
                # osculating-only) and for accuracy: the analytical path applied a
                # hardcoded 25.19 deg Y-axis tilt (Mars's obliquity, found empirically)
                # for the equatorial->ecliptic transform -- close but not exact, the
                # same frame-artifact class N15 retired for rings. Osculating elements
                # are already ecliptic and track the actual orbit -- that is the
                # comparison shown. A correct analytical orbit via orient_to_planet_pole
                # is DEFERRED as an optional educational feature (Mars needs an IAU pole
                # added to planet_poles; verify Omega/i frame; render-gated).
                                
                # Plot osculating orbit (JPL elements - dashed line)
                # Get Horizons ID from objects list
                horizons_id = None
                for obj in objects:
                    if obj['name'] == moon_name:
                        horizons_id = obj.get('id')
                        break
                
                if horizons_id and date:
                    fig = plot_mars_moon_osculating_orbit(
                        fig,
                        moon_name,
                        horizons_id,
                        date,
                        color_map(moon_name),
                        parent_planet='Mars'
                    )
                else:
                    print(f"  Warning: Could not plot osculating orbit for {moon_name} (missing ID or date)", flush=True)
            # Special handling for Jupiter moons with dual-orbit system
            elif moon_name in JUPITER_MOONS and center_id == 'Jupiter':
                # Get satellite's current position
                satellite_current_pos = current_positions.get(moon_name) if current_positions else None
                
                # DECISION: Skip analytical orbit for Jupiter moons (June 2026).
                # Removed for consistency with Saturn/Uranus/Neptune (all osculating-
                # only) and for accuracy: the analytical path applied a hardcoded
                # 3.13 deg equatorial->ecliptic tilt and never aligned exactly with the
                # actual orbit (a residual inclination offset that reads as a frame
                # artifact, not perturbation). Osculating elements are already ecliptic
                # and track the actual orbit -- that is the comparison shown. A correct
                # analytical orbit via orient_to_planet_pole is DEFERRED as an optional
                # educational feature (verify Omega/i frame per body; render-gated).
                
                # Plot osculating orbit (JPL elements - dashed line)
                if date:
                    fig = plot_jupiter_moon_osculating_orbit(
                        fig,
                        moon_name,
                        date,
                        color_map(moon_name),
                        show_apsidal_markers=show_apsidal_markers
                    )
                else:
                    print(f"  Warning: Could not plot osculating orbit for {moon_name} (missing date)", flush=True)
# Special handling for Saturn moons with dual-orbit system
            elif moon_name in SATURN_MOONS and center_id == 'Saturn':
                # Get satellite's current position
                satellite_current_pos = current_positions.get(moon_name) if current_positions else None
                
                # DECISION: Skip analytical orbits for Saturn moons
                # Saturn's pole orientation (RA=40.58 deg) is far from ecliptic pole (~270 deg),
                # making reference frame transformation complex. Osculating elements from
                # JPL are already in ecliptic frame and provide excellent alignment.
                # See: SATURN_IMPLEMENTATION_HANDOFF.md for technical details.
                
                # Special handling for Daphnis - no ephemeris after 2018
                if moon_name == 'Daphnis':
                    print(f"  [DAPHNIS] [WARN] JPL ephemeris ends 2018-01-17 (Cassini mission end)", flush=True)
                    print(f"  [DAPHNIS] Limited orbital data - osculating orbit may not be available", flush=True)
                
                # Plot osculating orbit ONLY (JPL elements - dashed line, already ecliptic)
                if date:
                    fig = plot_saturn_moon_osculating_orbit(
                        fig,
                        moon_name,
                        date,
                        color_map(moon_name),
                        show_apsidal_markers=show_apsidal_markers
                    )
                else:
                    print(f"  Warning: Could not plot osculating orbit for {moon_name} (missing date)", flush=True)
# Special handling for Uranus moons with osculating-only system
            elif moon_name in URANUS_MOONS and center_id == 'Uranus':
                # Get satellite's current position
                satellite_current_pos = current_positions.get(moon_name) if current_positions else None
                
                # DECISION: Skip analytical orbits for Uranus moons
                # Uranus's extreme axial tilt (97.77 deg) makes reference frame transformation
                # extremely complex. Osculating elements from JPL are already in ecliptic
                # frame and provide excellent alignment.
                # See: SATELLITE_DUAL_ORBIT_HANDOFF.md for technical details.
                
                # Plot osculating orbit ONLY (JPL elements - dashed line, already ecliptic)
                if date:
                    fig = plot_uranus_moon_osculating_orbit(
                        fig,
                        moon_name,
                        date,
                        color_map(moon_name),
                        show_apsidal_markers=show_apsidal_markers
                    )
                else:
                    print(f"  Warning: Could not plot osculating orbit for {moon_name} (missing date)", flush=True)
# Special handling for Neptune moons with osculating-only system
            elif moon_name in NEPTUNE_MOONS and center_id == 'Neptune':
                # Get satellite's current position
                satellite_current_pos = current_positions.get(moon_name) if current_positions else None
                
                # DECISION: Skip analytical orbits for Neptune moons
                # Neptune's pole RA (299.36 deg) and Triton's retrograde orbit make
                # analytical transformations complex. Osculating elements from JPL
                # are already in ecliptic frame and handle retrograde automatically.
                # See: SATELLITE_DUAL_ORBIT_HANDOFF.md for technical details.
                
                # Plot osculating orbit ONLY (JPL elements - dashed line, already ecliptic)
                if date:
                    fig = plot_neptune_moon_osculating_orbit(
                        fig,
                        moon_name,
                        date,
                        color_map(moon_name),
                        show_apsidal_markers=show_apsidal_markers
                    )
                else:
                    print(f"  Warning: Could not plot osculating orbit for {moon_name} (missing date)", flush=True)
# Special handling for Pluto-Charon BINARY SYSTEM
            # Two modes: traditional Pluto-centered, or barycenter-centered
            
            # Mode 1: Barycenter-centered (binary planet mode)
        #    if center_id == 'Pluto-Charon Barycenter' and moon_name in PLUTO_BARYCENTER_ORBITERS:
            elif center_id == 'Pluto-Charon Barycenter' and moon_name in PLUTO_BARYCENTER_ORBITERS:
                # In barycenter mode, BOTH Pluto and Charon orbit the barycenter
                # Plus the four smaller moons (Styx, Nix, Kerberos, Hydra)
                if date:
                    fig = plot_pluto_barycenter_orbit(
                        fig,
                        moon_name,  # Can be 'Pluto', 'Charon', or other moons
                        date,
                        color_map(moon_name),
                        show_apsidal_markers=show_apsidal_markers,
                        center_id=center_id  # ADD THIS
                    )
                else:
                    print(f"  Warning: Could not plot osculating orbit for {moon_name} (missing date)", flush=True)
            
            # Mode 2: Traditional Pluto-centered (for compatibility)
            # DEPRECATED (L-509, obsolete code, its second case; Tony's
            # ruling of 2026-11-06): the Pluto-centred view of Pluto's
            # moons draws their orbits distorted, since they circle the
            # Pluto-Charon barycentre, not Pluto ("we don't need this
            # option"). Unchanged, marked; removed when the Pluto room is
            # built (road stage 15) or when L-509's talk rules. The
            # barycentre view above (Mode 1) is the one kept.
            elif moon_name in PLUTO_MOONS and center_id == 'Pluto':
                # Skip analytical orbit - only plot osculating
                # (Pluto pole RA=132.99 deg far from ecliptic, analytical transformations fail)
                if date:
                    fig = plot_pluto_barycenter_orbit(
                        fig,
                        moon_name,
                        date,
                        color_map(moon_name),
                        show_apsidal_markers=show_apsidal_markers,
                        center_id=center_id  # ADD THIS
                    )
                else:
                    print(f"  Warning: Could not plot osculating orbit for {moon_name} (missing date)", flush=True)
                
                # Add barycenter marker for Pluto-centered view (once, after processing Charon)
                if moon_name == 'Charon':
                    charon_pos = current_positions.get('Charon') if current_positions else None
                    fig = add_pluto_barycenter_marker(fig, date, charon_position=charon_pos)
            # Special handling for Orcus-Vanth BINARY SYSTEM
            # Two modes: traditional Orcus-centered, or barycenter-centered
            # Orcus-Vanth has the HIGHEST mass ratio (16%) of any known system!
            
            # Mode 1: Barycenter-centered (binary dwarf planet mode)
            elif center_id == 'Orcus-Vanth Barycenter' and moon_name in ORCUS_BARYCENTER_ORBITERS:
                # In barycenter mode, BOTH Orcus and Vanth orbit the barycenter
                if date:
                    fig = plot_orcus_barycenter_orbit(
                        fig,
                        moon_name,  # Can be 'Orcus' or 'Vanth'
                        date,
                        color_map(moon_name),
                        show_apsidal_markers=show_apsidal_markers,
                        center_id=center_id
                    )
                else:
                    print(f"  Warning: Could not plot osculating orbit for {moon_name} (missing date)", flush=True)
            
            # Mode 2: Traditional Orcus-centered (Vanth orbits Orcus)
            elif moon_name == 'Vanth' and center_id == 'Orcus':
                # Plot Vanth's orbit around Orcus using the new function
                if date:
                    fig = plot_orcus_barycenter_orbit(
                        fig,
                        moon_name,
                        date,
                        color_map(moon_name),
                        show_apsidal_markers=show_apsidal_markers,
                        center_id=center_id
                    )
                    
                    # Add barycenter marker for Orcus-centered view
                    vanth_pos = current_positions.get('Vanth') if current_positions else None
                    fig = add_orcus_barycenter_marker(fig, date, vanth_position=vanth_pos)
                else:
                    print(f"  Warning: Could not plot osculating orbit for {moon_name} (missing date)", flush=True)
            # Special handling for Gonggong-Xiangliu system
            # Source: Kiss et al. 2017, 2019 (ApJ Letters, Icarus)
            # Separation: 24,021 km, Period: 25.22 days, e=0.29
            # NOTE: Barycenter mode removed - mass ratio ~0.013, barycenter inside Gonggong
            # NOTE: Neither 920225088 nor 120225088 work at Horizons - analytical only
            elif moon_name == 'Xiangliu' and center_id == 'Gonggong':
                if date:
                    fig = plot_gonggong_xiangliu_orbit(
                        fig,
                        moon_name,
                        date,
                        color_map(moon_name),
                        show_apsidal_markers=show_apsidal_markers,
                        center_id=center_id
                    )
                else:
                    print(f"  Warning: Could not plot analytical orbit for {moon_name} (missing date)", flush=True)
            # Special handling for Patroclus-Menoetius BINARY TROJAN SYSTEM (Lucy target)
            # Source: Brozovic et al. 2024 (AJ 167:104)
            # Binary separation: 692.5 km, Period: 4.283 days
            elif center_id == 'Patroclus-Menoetius Barycenter' and moon_name in PATROCLUS_BARYCENTER_ORBITERS:
                # In barycenter mode, BOTH Patroclus and Menoetius orbit the barycenter
                if date:
                    fig = plot_patroclus_barycenter_orbit(
                        fig,
                        moon_name,  # Can be 'Patroclus' or 'Menoetius'
                        date,
                        color_map(moon_name),
                        show_apsidal_markers=show_apsidal_markers,
                        center_id=center_id
                    )
                else:
                    print(f"  Warning: Could not plot analytical orbit for {moon_name} (missing date)", flush=True)
            # Special handling for TNO satellites (Eris, Haumea, Makemake, etc. moons)
            # These have no reliable analytical elements - osculating only
            # Note: Vanth is now handled above, but other TNO moons still use this path
            elif moon_name in TNO_MOONS and moon_name != 'Vanth':
                if date:
                    fig = plot_tno_satellite_orbit(
                        fig,
                        moon_name,
                        center_id,  # parent name
                        date,
                        color_map(moon_name),
                        show_apsidal_markers=show_apsidal_markers
                    )
                else:
                    print(f"  Warning: Could not plot osculating orbit for {moon_name} (missing date)", flush=True)
            else:
                # Use the standard satellite plotting function for other moons
                # Get satellite's current position
                satellite_current_pos = current_positions.get(moon_name) if current_positions else None
                fig = plot_satellite_orbit(
                    moon_name, 
                    planetary_params,
                    center_id, 
                    color_map(moon_name), 
                    fig,
                    date=date,
                    days_to_plot=days_to_plot,
                    current_position=satellite_current_pos,
                    show_apsidal_markers=show_apsidal_markers
                )
                        
            plotted.append(moon_name)
        
        # COMPLETE CODE: Add After Line 2323 in Keplerian_orbits.py
        # This version loads TP from osculating_cache.json for satellites
        # ========== ADD ACTUAL APSIDAL MARKERS FOR ALL SATELLITES ==========
        if show_apsidal_markers and fetch_position:
            print("\n[ACTUAL APSIDAL] Checking satellites for apsidal markers...", flush=True)
            
            from apsidal_markers import (
                fetch_positions_for_apsidal_dates,
                add_actual_apsidal_markers_enhanced,
                calculate_exact_apsides,
                compute_apsidal_dates_from_tp
            )
            from datetime import timedelta
            import json
            from pathlib import Path
            from astropy.time import Time
            
            # Load osculating cache once for all satellites
            osc_cache = {}
            try:
                cache_path = Path('data/osculating_cache.json')
                if cache_path.exists():
                    with open(cache_path, 'r') as f:
                        osc_cache = json.load(f)
            except Exception as e:
                print(f"  [WARN] Could not load osculating cache: {e}")
            
            for moon_name in plotted:
                moon_info = next((obj for obj in objects if obj['name'] == moon_name), None)
                
                if moon_info and moon_info.get('object_type') == 'satellite':
                    moon_params = planetary_params.get(moon_name)
                    
                    if moon_params:
                        # For satellites, get TP and epoch from osculating cache if not in params
                        # Skip for analytical-only satellites (their osculating cache has wrong heliocentric data)
                #        ANALYTICAL_ONLY_SATELLITES = ['MK2', 'Xiangliu', 'Vanth', 'Weywot']
                        ANALYTICAL_ONLY_SATELLITES = ['MK2', 'Xiangliu', 'Vanth']  
                        if 'TP' not in moon_params and moon_name in osc_cache and moon_name not in ANALYTICAL_ONLY_SATELLITES:
                            try:
                                osc_elements = osc_cache[moon_name].get('elements', {})
                                if 'TP' in osc_elements:
                                    tp_jd = osc_elements['TP']
                                    tp_time = Time(tp_jd, format='jd')
                                    moon_params['TP'] = tp_time.datetime.strftime('%Y-%m-%d %H:%M:%S')
                                    print(f"  Loaded TP from osculating cache for {moon_name}: {moon_params['TP']}")
                                # ALSO load epoch from osculating cache
                                if 'epoch' in osc_elements:
                                    moon_params['epoch'] = osc_elements['epoch']
                                    print(f"  Loaded epoch from osculating cache for {moon_name}: {moon_params['epoch']}")
                            except Exception as e:
                                print(f"  Could not load TP/epoch for {moon_name}: {e}")
                        
                        if 'TP' in moon_params:
                            obj_id = moon_info.get('id')
                            id_type = moon_info.get('id_type', None)
                            
                            if obj_id:
                                try:
                                    print(f"\n[ACTUAL APSIDAL] Processing {moon_name}", flush=True)
                                    print(f"  Object ID: {obj_id}", flush=True)
                                    print(f"  Center: {center_id}", flush=True)
                                    
                                    # Compute apsidal dates from TP
                                    next_periapsis, next_apoapsis = compute_apsidal_dates_from_tp(
                                        moon_name,
                                        moon_params,
                                        current_date=date
                                    )
                                    
                                    # Store dates in params
                                    if next_periapsis:
                                        moon_params['perihelion_dates'] = [next_periapsis.strftime('%Y-%m-%d %H:%M:%S')]
                                        print(f"  Next periapsis: {next_periapsis}")
                                    if next_apoapsis:
                                        moon_params['aphelion_dates'] = [next_apoapsis.strftime('%Y-%m-%d %H:%M:%S')]
                                        print(f"  Next apoapsis: {next_apoapsis}")
                                    
                                    # Calculate Keplerian apsides
                                    apsides = calculate_exact_apsides(
                                        moon_params.get('a'),
                                        moon_params.get('e'),
                                        moon_params.get('i'),
                                        moon_params.get('omega'),
                                        moon_params.get('Omega'),
                                        rotate_points
                                    )
                                                                        
                                    # Use numeric center ID for satellites
                                    # First check if center is in objects list (covers TNO systems)
                                    center_id_numeric = None
                                    if objects:
                                        for obj in objects:
                                            if obj['name'] == center_id:
                                                center_id_numeric = obj['id']
                                                break
                                    # Fallback to hardcoded planet IDs
                                    if not center_id_numeric:
                                        satellite_center_ids = {
                                            'Sun': '10',
                                            'Earth': '399',   # Geocenter
                                            'Mars': '499',    # Mars
                                            'Jupiter': '599', # Jupiter
                                            'Saturn': '699',  # Saturn
                                            'Uranus': '799',  # Uranus
                                            'Neptune': '899', # Neptune
                                            'Pluto': '999'    # Pluto
                                        }
                                        center_id_numeric = satellite_center_ids.get(center_id, center_id)
                                    # Fetch actual positions
                                    positions_dict = fetch_positions_for_apsidal_dates(
                                        obj_id=obj_id,
                                        params=moon_params,
                                        date_range=None,
                                        center_id=center_id_numeric,  # Use numeric ID!
                                        id_type=id_type,
                                        is_satellite=True,
                                        fetch_position=fetch_position
                                    )
                                    
                                    if positions_dict:
                                        print(f"  Fetched {len(positions_dict)} positions", flush=True)
                                        
                                        add_actual_apsidal_markers_enhanced(
                                            fig,
                                            moon_name,
                                            moon_params,
                                            date_range=(date - timedelta(days=365), date + timedelta(days=365)),
                                            positions_dict=positions_dict,
                                            color_map=color_map,
                                            center_body=center_id,
                                            is_satellite=True,
                                            ideal_apsides=apsides,
                                            filter_by_date_range=False
                                        )
                                        
                                        print(f"  [OK] Added actual apsidal markers for {moon_name}", flush=True)
                                    else:
                                        print(f"  [WARN] No positions fetched for {moon_name}", flush=True)
                                        
                                except Exception as e:
                                    print(f"  [WARN] Error adding actual markers for {moon_name}: {e}", flush=True)
                                    import traceback
                                    traceback.print_exc()
                        else:
                            print(f"  [WARN] {moon_name} has no TP in params or osculating cache", flush=True)
    # If center is the Sun, plot orbits for selected heliocentric objects
    else:
        for obj_name in objects_to_plot:
            # Find the object in the objects list
            obj_info = next((obj for obj in objects if obj['name'] == obj_name), None)
            # Get current position for this object
            current_pos = current_positions.get(obj_name) if current_positions else None
            if obj_info is None:
                continue
                
            # Check each skip condition and record the reason
            if obj_name not in planetary_params:
                skipped['no_params'].append(obj_name)
                continue
            # Check if this is a satellite of another object (but not of the center)
            # Only skip if object_type is 'satellite' - this excludes primary bodies like Pluto
            # which appear in parent_planets['Pluto-Charon Barycenter'] for binary visualization
            is_satellite_of_another = False
            if obj_info.get('object_type') == 'satellite':
                for planet, moons in parent_planets.items():
                    if obj_name in moons and planet != center_id:
                        is_satellite_of_another = True
                        break
            if is_satellite_of_another:
                # Skip satellites when centered on Sun (they orbit their parent, not Sun directly)
                skipped['satellites'].append(obj_name)
                continue
            elif obj_info.get('is_mission', False):
                skipped['missions'].append(obj_name)
                continue
            
# USE THE DATA PASSED FROM MAIN THREAD
            # planetary_params already contains the fresh data from the pre-fetch in palomas_orrery.py
            if obj_name in planetary_params:
                params = planetary_params[obj_name]
                
                a = params.get('a', 0)
                e = params.get('e', 0)
                i = params.get('i', 0)
                omega = params.get('omega', 0)
                Omega = params.get('Omega', 0)
            else:
                # Object not available anywhere
                print(f"[WARN] Skipping {obj_name}: No parameters found", flush=True)
                skipped['no_params'].append(obj_name)
                continue
            # L-431 build 2 (ruling 7): the ellipse is drawn around the same
            # centre as the body's period. Where the period record names the
            # solar system's barycentre and holds Horizons' elements around
            # it for this date (Sedna), those are drawn, moved so their focus
            # sits at the barycentre; otherwise the fetched elements are.
            # The period that belongs to the drawn elements times the markers.
            try:
                _orbit = _op.drawing_orbit(obj_name, center_id, params)
            except Exception as _ex:
                # Never let one body's record stop every orbit in the plot;
                # say so loudly and draw from the fetched elements, with no
                # period to time the markers by.
                print(f"[L-431 orbit] ERROR: drawing_orbit failed for {obj_name} ({_ex}); "
                      f"drawn from the fetched elements", flush=True)
                _orbit = {'elements': params, 'center': None, 'label': None,
                          'offset_au': (0.0, 0.0, 0.0), 'note': None,
                          'period': {'days': None, 'err_days': None, 'kind': 'none',
                                     'center': None, 'label': None, 'record': None}}
            # An orbit drawn around another centre gets no comparison with the
            # stored mean elements (Tony's ruling, 2026-10-13).
            _drawn_around = (_orbit.get('label') or 'another centre') \
                if _orbit['elements'] is not params else None
            if _orbit['elements'] is not params:
                params = dict(_orbit['elements'])
                a = params.get('a', 0)
                e = params.get('e', 0)
                i = params.get('i', 0)
                omega = params.get('omega', 0)
                Omega = params.get('Omega', 0)
                print(f"[L-431 orbit] {obj_name}: drawn around {_orbit['center']} "
                      f"(a={a} AU), offset {_orbit['offset_au']} AU", flush=True)
            # L-510 (Tony, 2026-11-04): a small body whose database e and
            # the elements drawn here sit on two sides of 1 fails by name;
            # an ellipse is never drawn from a hyperbolic solution, nor a
            # hyperbola from a closed one (path_or_orbit.side_disagreement).
            # L-512: with no record in the store, the e of the body's typed
            # elements in orbital_elements.py stands in, said by name.
            _side = _poo.side_disagreement(obj_info, e, fallback=True)
            if _side:
                print(f"[PATH OR ORBIT] FAILED {_side}", flush=True)
                skipped['invalid_orbit'].append(obj_name)
                continue
            _off = _orbit['offset_au']
            # L-401's second slice: the body's own accuracy, from its position
            # record, so the orbit's markers print the body's digits
            _rec = (current_pos or {}).get('record') if isinstance(current_pos, dict) else None
            try:
                _acc = _pa.accuracy_for(obj_name, center_id, _rec, objects, parent_planets)
            except Exception as _ex:
                print(f"[L-401 digits] ERROR: no accuracy for {obj_name} ({_ex}); "
                      f"distances shown to the whole kilometer", flush=True)
                _acc = None
            # Add this debug line
            print(f"\n[DEBUG] Processing {obj_name}", flush=True)
            print(f"[DEBUG] params keys: {params.keys()}", flush=True)            
# Improved code for the hyperbolic section in idealized_orbits.py
# Based on the working pattern from orbital_param_viz.py
# Check if this is a hyperbolic orbit (e > 1)
            if e > 1:
                try:
                    x_final, y_final, z_final, q = generate_hyperbolic_orbit_points(a, e, i, omega, Omega, rotate_points)
                    
                    epoch_str = ""
                    if 'epoch' in params:
                        epoch_str = f" (Epoch: {params['epoch']})"
                  
                    # Plot the hyperbolic orbit path - geometry only, hover on info marker
                    hyp_legend_group = f"{obj_name}_keplerian"
                    fig.add_trace(
                        go.Scatter3d(
                            x=x_final,
                            y=y_final,
                            z=z_final,
                            mode='lines',
                            line=dict(dash='dot', width=1, color=color_map(obj_name)),
                            name=f"{obj_name} Keplerian Orbit{epoch_str}",
                            hoverinfo='skip',
                            legendgroup=hyp_legend_group,
                            showlegend=True                    
                        )
                    )
                    # Single info marker for hyperbolic orbit (midpoint of arc)
                    hyp_info_idx = len(x_final) // 4
                    hyp_hover_text = (
                        f"{obj_name} Hyperbolic Orbit<br>"
                        f"e={_pa.as_given(e)}<br>q = {_pa.orbit_distance_text(_acc, q)}"
                        + _orbit_tail(_acc, q) +
                        f"{get_planet_perturbation_note(obj_name)}"
                        f"{get_mean_vs_osculating_assessment(obj_name, planetary_params[obj_name], ORIGINAL_planetary_params.get(obj_name, {}), _acc)}"
                    )
                    fig.add_trace(
                        go.Scatter3d(
                            x=[x_final[hyp_info_idx]],
                            y=[y_final[hyp_info_idx]],
                            z=[z_final[hyp_info_idx]],
                            mode='markers',
                            marker=dict(size=8, color=color_map(obj_name), symbol='cross',
                                        opacity=1.0, line=dict(color='white', width=2)),
                            name='',
                            text=[hyp_hover_text],
                            customdata=[f"{obj_name} Keplerian Orbit"],
                            hovertemplate='%{text}<extra></extra>',
                            legendgroup=hyp_legend_group,
                            showlegend=False
                        )
                    )
                    # ========== CALCULATE EXACT PERIAPSIS AT THETA=0 FOR HYPERBOLIC ==========
                    from apsidal_markers import calculate_exact_apsides
                    # Calculate exact apsidal positions (only periapsis for hyperbolic)
                    apsides = calculate_exact_apsides(abs(a), e, i, omega, Omega, rotate_points)
                    # ========== ADD Keplerian PERIAPSIS MARKER ==========
                    if show_apsidal_markers:
                        if apsides['periapsis']:
                            peri = apsides['periapsis']
 
                            # Get gravity-only perihelion time from osculating
                            # elements fetched AT the solution Tp epoch (not the
                            # pre-fetch epoch, which can be months away).
                            kep_date_str = ""
                            _kep_obj_info = next((o for o in objects if o['name'] == obj_name), None)
 
                            # Step 1: Get solution Tp (tells us WHEN to query)
                            _sol_tp_jd = None
                            try:
                                from osculating_cache_manager import resolve_tp as _resolve_kep
                                _sol_tp_jd, _ = _resolve_kep(obj_name, obj_info=_kep_obj_info)
                            except ImportError:
                                pass
 
                            # Step 2: Fetch osculating elements at solution Tp
                            _osc_tp_at_perihelion = None
                            if _sol_tp_jd is not None:
                                try:
                                    from osculating_cache_manager import fetch_osculating_elements
                                    from astropy.time import Time
                                    _tp_dt = Time(_sol_tp_jd, format='jd').datetime
                                    _entry = fetch_osculating_elements(
                                        obj_name=obj_name,
                                        horizons_id=_kep_obj_info.get('id', obj_name) if _kep_obj_info else obj_name,
                                        id_type=_kep_obj_info.get('id_type', 'smallbody') if _kep_obj_info else 'smallbody',
                                        date=_tp_dt,
                                        center_body='@10',
                                    )
                                    if _entry and _entry['elements'].get('TP'):
                                        _osc_tp_at_perihelion = _entry['elements']['TP']
                                        _osc_time = Time(_osc_tp_at_perihelion, format='jd')
                                        kep_date_str = f"<br>Date: {_osc_time.datetime.strftime('%Y-%m-%d %H:%M:%S')} UTC"
                                        print(f"  Keplerian periapsis TP (at Tp epoch): {_osc_time.datetime.strftime('%H:%M:%S')} UTC", flush=True)
                                except Exception as _ex:
                                    print(f"  Keplerian periapsis fetch at Tp failed: {_ex}", flush=True)
 
                            # Fallback to params['TP'] if fetch failed
                            if not kep_date_str and 'TP' in params:
                                from astropy.time import Time
                                _fb = Time(params['TP'], format='jd').datetime
                                kep_date_str = f"<br>Date: {_fb.strftime('%Y-%m-%d %H:%M:%S')} UTC"
 
                            # Perturbation assessment
                            accuracy_note = ""
                            if e > 10:
                                accuracy_note = "<br><i>Note: Extreme eccentricity - strong perturbations expected</i>"
                            elif e > 5:
                                accuracy_note = "<br><i>Note: Very high eccentricity - significant perturbations expected</i>"
                            elif e > 2:
                                accuracy_note = "<br><i>Note: High eccentricity - moderate perturbations expected</i>"
                            else:
                                accuracy_note = "<br><i>Note: Near-parabolic - perturbations possible</i>"
 
                            hover_text = (
                                f"<b>{obj_name} Keplerian Periapsis</b>"
                                f"{kep_date_str}"
                                f"<br>q = {_pa.orbit_distance_text(_acc, peri['distance'])}"
                                f"<br>Gravity-only orbit (osculating conic at perihelion epoch)"
                                f"<br>One-time passage (hyperbolic)"
                                f"{accuracy_note}"
                                + _orbit_tail(_acc, peri['distance'])
                            )
 
                            fig.add_trace(
                                go.Scatter3d(
                                    x=[peri['x']],
                                    y=[peri['y']],
                                    z=[peri['z']],
                                    mode='markers',
                                    marker=dict(
                                        size=6,
                                        color=color_map(obj_name),
                                        symbol='square-open'
                                    ),
                                    name=f"{obj_name} Keplerian Periapsis",
                                    text=[hover_text],
                                    customdata=[f"{obj_name} Keplerian Periapsis"],
                                    hovertemplate='%{text}<extra></extra>',
                                    showlegend=True
                                )
                            )
                            print(f"  Added Keplerian periapsis for {obj_name} at distance {peri['distance']:.6f} AU (hyperbolic)", flush=True)
                    
                    # ========== GENERATE ACTUAL PERIHELION DATE FROM TP ==========
                    # Use resolve_tp() for the solution-level TP (includes
                    # non-gravitational forces). This is where perihelion
                    # actually happens, not the Keplerian prediction.
                    from datetime import timedelta
                    from astropy.time import Time as AstroTime
 
                    actual_tp_jd = None
                    actual_tp_source = None
                    try:
                        from osculating_cache_manager import resolve_tp as _resolve_actual
                        _obj_info_act = next((o for o in objects if o['name'] == obj_name), None)
                        actual_tp_jd, actual_tp_source = _resolve_actual(obj_name, obj_info=_obj_info_act)
                    except (ImportError, StopIteration):
                        pass
 
                    # Fallback to params['TP'] if resolve_tp unavailable
                    if actual_tp_jd is None and 'TP' in params:
                        actual_tp_jd = params['TP']
                        actual_tp_source = 'osculating (params fallback)'
 
                    # Compute non-grav delta for hover text
                    _nongrav_marker_note = ""
                    if (actual_tp_jd is not None
                            and _osc_tp_at_perihelion is not None
                            and actual_tp_source and 'solution' in actual_tp_source):
                        _delta_d = actual_tp_jd - _osc_tp_at_perihelion
                        _delta_m = abs(_delta_d) * 24 * 60
                        _sign = "later" if _delta_d > 0 else "earlier"
                        if _delta_m > 0.1:
                            _nongrav_marker_note = (
                                f"<br>Non-gravitational shift: {_sign} by {_delta_m:.1f} min"
                                f"<br>(CO2 outgassing: JPL non-grav model)"
                            )
 
                    if actual_tp_jd is not None:
                        actual_tp_time = AstroTime(actual_tp_jd, format='jd')
                        perihelion_datetime = actual_tp_time.datetime
 
                        params['perihelion_datetime'] = perihelion_datetime
                        params['perihelion_dates'] = [perihelion_datetime.strftime('%Y-%m-%d %H:%M:%S')]
                        print(f"  [HYPERBOLIC] Perihelion: {params['perihelion_dates'][0]} UTC (source: {actual_tp_source})", flush=True)
                    else:
                        print(f"  [HYPERBOLIC] No TP available for {obj_name}", flush=True)
                    
                    # ========== SIMPLIFIED ACTUAL MARKER FETCHING FOR HYPERBOLIC ==========
                    # This avoids the datetime parsing issues by fetching with date-only
                    if show_apsidal_markers:  # ADD THIS CONDITION
                        if 'perihelion_dates' in params:
                            print(f"\n[DEBUG] Attempting simplified fetch for hyperbolic {obj_name}", flush=True)
                            
                            # Get the full datetime string and extract just the date part
                            perihelion_full = params['perihelion_dates'][0]
                            perihelion_date_only = perihelion_full.split(' ')[0]  # Get just YYYY-MM-DD
                            print(f"  Full datetime: {perihelion_full}", flush=True)
                            print(f"  Date only for fetch: {perihelion_date_only}", flush=True)
                            
                            # Get object ID
                            obj_id = None
                            id_type = None
                            for obj in objects:
                                if obj['name'] == obj_name:
                                    obj_id = obj['id']
                                    id_type = obj.get('id_type', None)
                                    break
                            
                            print(f"  Object ID: {obj_id}, ID type: {id_type}", flush=True)
                            
                            if obj_id and fetch_position:
                                try:
                                    # Use full datetime for position fetch (not midnight)
                                    # At 68 km/s, 10 hours = 2.4 million km offset
                                    from datetime import datetime
                                    if perihelion_full and ':' in str(perihelion_full):
                                        try:
                                            date_obj = datetime.strptime(str(perihelion_full).strip(), '%Y-%m-%d %H:%M:%S')
                                        except ValueError:
                                            date_obj = datetime.strptime(perihelion_date_only, '%Y-%m-%d')
                                    else:
                                        date_obj = datetime.strptime(perihelion_date_only, '%Y-%m-%d')
                                    print(f"  Fetching position for {date_obj.strftime('%Y-%m-%d %H:%M:%S')}", flush=True)
                                    # Fetch the position
                                    pos_data = fetch_position(obj_id, date_obj, center_id=center_id, id_type=id_type)
                                    
                                    if pos_data and 'x' in pos_data:
                                        print(f"  SUCCESS: Got position ({pos_data['x']:.3f}, {pos_data['y']:.3f}, {pos_data['z']:.3f})", flush=True)
                                        
                                        # Calculate distance for hover text, by the
                                        # body hover's rule, from this position's
                                        # own record (L-401's second slice)
                                        import numpy as np
                                        distance_au = np.sqrt(pos_data['x']**2 + pos_data['y']**2 + pos_data['z']**2)
                                        _pacc = _pa.accuracy_for(obj_name, center_id, pos_data, objects, parent_planets)
                                        
                                        # Manually add the actual perihelion marker
                                        fig.add_trace(
                                            go.Scatter3d(
                                                x=[pos_data['x']],
                                                y=[pos_data['y']],
                                                z=[pos_data['z']],
                                                mode='markers',
                                                marker=dict(
                                                    size=8,
                                                    color='white',
                                                    symbol='square-open'
                                                ),
                                                
                                                name=f"{obj_name} Actual Perihelion",
                                                text=[
                                                    f"<b>{obj_name} at Perihelion (Actual)</b><br>"
                                                    f"Date/Time: {perihelion_full} UTC<br>"
                                                    f"Source: {actual_tp_source if actual_tp_source else 'osculating elements'}<br>"
                                                    f"Distance from {center_id}: {_pa.distance_text(_pacc, distance_au)}"
                                                    f"{_nongrav_marker_note}<br>"
                                                    + '<br>'.join(_pa.accuracy_lines(_pacc))
                                                ],  # Full hover content in text
                                                customdata=[f"{obj_name} Actual Perihelion"],  # Added customdata
                                                hovertemplate='%{text}<extra></extra>',  # Standard template
                                                showlegend=True
                                            )
                                        )
                                        print(f"  Added actual perihelion marker for {obj_name}", flush=True)
                                    else:
                                        print(f"  WARNING: No position data returned for {obj_name}", flush=True)
                                        print(f"  This might be due to limited ephemeris data for this object", flush=True)
                                        
                                except Exception as e:
                                    print(f"  ERROR fetching position: {e}", flush=True)
                                    print(f"  Error type: {type(e).__name__}", flush=True)
                                    
                                    # If it's still the NoneType * float error, it might be in fetch_position itself
                                    if "NoneType" in str(e) and "float" in str(e):
                                        print(f"  This appears to be the period calculation issue", flush=True)
                                        print(f"  The object may have limited ephemeris data in JPL Horizons", flush=True)
                            else:
                                if not obj_id:
                                    print(f"  Could not find object ID for {obj_name}", flush=True)
                                if not fetch_position:
                                    print(f"  fetch_position function not available", flush=True)
                        
                        plotted.append(obj_name)
                        print(f"Plotted hyperbolic orbit for {obj_name}: e={e:.5f}, q={q:.5f} AU", flush=True)
                        # ========== MEAN ORBIT TRACE (from JPL epoch solution) ==========
                        mean_params = ORIGINAL_planetary_params.get(obj_name, {})
                        if mean_params:
                            add_mean_orbit_trace(fig, obj_name, mean_params, color_map)
                except Exception as err:
                    print(f"Error plotting hyperbolic orbit for {obj_name}: {err}", flush=True)
                    import traceback
                    traceback.print_exc()
                    skipped['error'].append(obj_name)
                
                continue  # Skip to next object, don't run elliptical orbit code
            
            # For elliptical orbits (e <= 1), continue with existing code:
            # Generate ellipse in orbital plane
        #    theta = np.linspace(0, 2*np.pi, 360)  # 360 points for smoothness
        #    r = a * (1 - e**2) / (1 + e * np.cos(theta))
            
            # For elliptical orbits (e <= 1), continue with existing code:
            # Generate ellipse in orbital plane
            # CRITICAL FIX: For near-parabolic orbits (e > 0.99), ensure theta=pi is included
            # Otherwise the orbit trace won't pass through the exact apoapsis point
            if e > 0.99:
                # For near-parabolic: create array that includes exactly 0, pi, and 2*pi
                theta_first_half = np.linspace(0, np.pi, 181)  # 0 to pi, including both endpoints
                theta_second_half = np.linspace(np.pi, 2*np.pi, 181)[1:]  # pi to 2*pi, excluding pi (already included)
                theta = np.concatenate([theta_first_half, theta_second_half])
            else:
                theta = np.linspace(0, 2*np.pi, 360)  # 360 points for smoothness
            r = a * (1 - e**2) / (1 + e * np.cos(theta))
            x_orbit = r * np.cos(theta)
            y_orbit = r * np.sin(theta)
            z_orbit = np.zeros_like(theta)
            # Convert angles to radians
            i_rad = np.radians(i)
            omega_rad = np.radians(omega)
            Omega_rad = np.radians(Omega)
            # Rotate ellipse by argument of periapsis (omega) around z-axis
            x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, omega_rad, 'z')
            # Then rotate by inclination (i) around x-axis
            x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
            # Then rotate by longitude of ascending node (Omega) around z-axis
            x_final, y_final, z_final = rotate_points(x_temp, y_temp, z_temp, Omega_rad, 'z')
            # L-431 build 2: an ellipse taken around another centre (the
            # solar system's barycentre) is moved so its focus sits there
            x_final, y_final, z_final = x_final + _off[0], y_final + _off[1], z_final + _off[2]
            # ADD THIS CODE to check for epoch
            epoch_str = ""
            if 'epoch' in params:
                epoch_str = f" (Epoch: {params['epoch']})"
            # PLOT THE ORBIT LINE - geometry only, hover on info marker
            kep_legend_group = f"{obj_name}_keplerian"
            fig.add_trace(
                go.Scatter3d(
                    x=x_final,
                    y=y_final,
                    z=z_final,
                    mode='lines',
                    line=dict(dash='dot', width=1, color=color_map(obj_name)),
                    name=f"{obj_name} Keplerian Orbit{epoch_str}",
                    hoverinfo='skip',
                    legendgroup=kep_legend_group,
                    showlegend=True                    
                )
            )
            # Single info marker for Keplerian orbit (opposite perihelion for clarity)
            kep_info_idx = len(x_final) // 4  # ~aphelion region, away from apsidal markers
            # The elements are repeated from Horizons, so they print as given
            # (L-401's second slice); the centre is named (L-431 build 2)
            kep_hover_text = (
                f"{obj_name} Keplerian Orbit<br>"
                + (f"Drawn around {_orbit['label']}.<br>" if _orbit.get('label') else "")
                + (f"{_orbit['note']}<br>" if _orbit.get('note') else "")
                + f"a={_pa.as_given(a)} AU, e={_pa.as_given(e)},<br>"
                f"i={_pa.as_given(i)} deg"
                f"{get_planet_perturbation_note(obj_name)}"
                f"{get_mean_vs_osculating_assessment(obj_name, planetary_params[obj_name], ORIGINAL_planetary_params.get(obj_name, {}), _acc, _drawn_around)}"
            )
            fig.add_trace(
                go.Scatter3d(
                    x=[x_final[kep_info_idx]],
                    y=[y_final[kep_info_idx]],
                    z=[z_final[kep_info_idx]],
                    mode='markers',
                    marker=dict(size=8, color=color_map(obj_name), symbol='cross',
                                opacity=1.0, line=dict(color='white', width=2)),
                    name='',
                    text=[kep_hover_text],
                    customdata=[f"{obj_name} Keplerian Orbit"],
                    hovertemplate='%{text}<extra></extra>',
                    legendgroup=kep_legend_group,
                    showlegend=False
                )
            )
            # ========== CALCULATE EXACT APSIDES AT THETA=0 AND THETA=PI ==========
            from apsidal_markers import calculate_exact_apsides, compute_apsidal_dates_from_tp
            # Calculate exact apsidal positions, moved with the drawn ellipse
            apsides = _shift_apsides(calculate_exact_apsides(a, e, i, omega, Omega, rotate_points), _off)
            # Get dates for the apsides
            if 'TP' in params:
                next_perihelion, next_aphelion = compute_apsidal_dates_from_tp(
                    obj_name, params, current_date=date
                )
            else:
                next_perihelion = next_aphelion = None
            # ========== ADD Keplerian PERIAPSIS MARKER ==========
            if show_apsidal_markers:  # ADD THIS CONDITION
                if apsides['periapsis']:
                    peri = apsides['periapsis']
                    
                    # Create hover text with date if available
                    date_str = ""
                    if next_perihelion:
                        date_str = f"<br>Date: {next_perihelion.strftime('%Y-%m-%d %H:%M:%S')} UTC"
                    
                    # Add perturbation assessment
                    accuracy_note = ""
                    if e > 0.15:
                        accuracy_note = "<br><i>Note: High eccentricity - strong perturbations expected</i>"
                    elif e > 0.05:
                        accuracy_note = "<br><i>Note: Moderate eccentricity - perturbations expected</i>"
                    
            #        hover_text = (
            #            f"<b>{obj_name} Keplerian Periapsis</b>"
            #            f"{date_str}"
            #            f"<br>q={peri['distance']:.6f} AU"
            #            f"<br>Theoretical minimum distance (theta=0 deg)"
            #            f"<br>Unperturbed Keplerian position at actual periapsis time"
            #            f"{accuracy_note}"
            #        )
                    
                    # Distances by the body hover's rule (L-401's second slice).
                    # q is measured from the orbit's own centre; the surface
                    # distance from the plotted point, one radius out.
                    surface_distance_text = ""
                    _surf = _pa.orbit_surface_text(_acc, _plotted_r(peri), center_id)
                    if _surf:
                        surface_distance_text = f"<br>Distance from surface: {_surf}"
                    
                    hover_text = (
                        f"<b>{obj_name} Keplerian Periapsis</b>"
                        f"{date_str}"
                        f"<br>q = {_pa.orbit_distance_text(_acc, peri['q_or_Q'])}"
                        + _around_line(_orbit, 'q') +
                        f"{surface_distance_text}"
                        f"<br>Theoretical minimum distance (theta=0 deg)"
                        f"<br>Unperturbed Keplerian position at actual periapsis time"
                        f"{accuracy_note}"
                        + _orbit_tail(_acc, peri['q_or_Q'])
                    )
                    fig.add_trace(
                        go.Scatter3d(
                            x=[peri['x']],
                            y=[peri['y']],
                            z=[peri['z']],
                            mode='markers',
                            marker=dict(
                                size=6,
                                color=color_map(obj_name),
                                symbol='square-open'
                            ),
                            name=f"{obj_name} Keplerian Periapsis",
                            text=[hover_text],
                    #        hoverinfo='text',
                            customdata=[f"{obj_name} Keplerian Periapsis"],
                            hovertemplate='%{text}<extra></extra>',
                            showlegend=True
                        )
                    )
                    print(f"  Added Keplerian periapsis for {obj_name} at distance {peri['distance']:.6f} AU", flush=True)
            # ========== ADD Keplerian APOAPSIS MARKER ==========
            if show_apsidal_markers:  # ADD THIS CONDITION
                if apsides['apoapsis']:
                    apo = apsides['apoapsis']
                    
                    # Create hover text with date if available
                    date_str = ""
                    position_description = ""
                    
                    if next_aphelion:
                        date_str = f"<br>Date: {next_aphelion.strftime('%Y-%m-%d %H:%M:%S')} UTC"
                        position_description = "<br>Unperturbed Keplerian position at actual apoapsis time"
                    elif e < 1 and 'TP' in params:
                        # Calculate Keplerian aphelion date if no Tapo provided,
                        # from the period that belongs to the drawn elements, by
                        # the fallback order (L-431 build 2; it read the typed
                        # table KNOWN_ORBITAL_PERIODS first until then)
                        from astropy.time import Time
                        from datetime import timedelta
                        
                        _p = _orbit['period']
                        if _p['days'] is not None:
                            period_days = _p['days']
                            if period_days:
                                tp_time = Time(params['TP'], format='jd')
                                tp_datetime = tp_time.datetime
                                # SAFE CALCULATION WITH OVERFLOW PROTECTION
                                half_period_days = period_days / 2
                                
                                try:
                                    # Test if calculation would work
                                    keplerian_aphelion = tp_datetime + timedelta(days=half_period_days)
                                    date_str = f"<br>Date: {keplerian_aphelion.strftime('%Y-%m-%d %H:%M:%S')} UTC (Keplerian estimate)"
                                    date_str += ''.join('<br>' + _l for _l in _op.date_note_lines(
                                        _p, _op.carried_error_days(_p, 0.5)))
                                    position_description = "<br>Unperturbed Keplerian position at Keplerian apoapsis time"
                                    
                                except (OverflowError, ValueError, OSError):
                                    # Handle overflow gracefully for extremely long periods
                                    years_to_aphelion = int(half_period_days / D_PER_JULIAN_YEAR)
                                    date_str = f"<br>Date: Far future aphelion (~{years_to_aphelion:,} years after perihelion)"
                                    date_str += ''.join('<br>' + _l for _l in _op.date_note_lines(
                                        _p, _op.carried_error_days(_p, 0.5)))
                                    position_description = "<br>Aphelion date beyond calculation range"
                                    print(f"  Aphelion date overflow for {obj_name} - using fallback message", flush=True)
                # CONTEXT: This fix ensures that:
                # - The 3D aphelion marker still appears correctly in the plot
                # - The hover text shows a meaningful message instead of causing a crash
                # - Objects with normal periods work exactly as before
                # - Objects like Leleakuhonua get a "far future" message instead of an overflow error
                        #        # Aphelion occurs at period/2 after perihelion for Keplerian orbit
                        #        keplerian_aphelion = tp_datetime + timedelta(days=period_days/2)
                        #        date_str = f"<br>Date: {keplerian_aphelion.strftime('%Y-%m-%d %H:%M:%S')} UTC (Keplerian estimate)"
                        #        position_description = "<br>Unperturbed Keplerian position at Keplerian apoapsis time"
            #        hover_text = (
            #            f"<b>{obj_name} Keplerian Apoapsis</b>"
            #            f"{date_str}"
            #            f"<br>Q={apo['distance']:.6f} AU"
            #            f"<br>Theoretical maximum distance (theta=180 deg)"
            #            f"{position_description}"
            #            f"{accuracy_note}"
            #        )
                    
                    # Distances by the body hover's rule (L-401's second slice)
                    surface_distance_text = ""
                    _surf = _pa.orbit_surface_text(_acc, _plotted_r(apo), center_id)
                    if _surf:
                        surface_distance_text = f"<br>Distance from surface: {_surf}"
                    
                    hover_text = (
                        f"<b>{obj_name} Keplerian Apoapsis</b>"
                        f"{date_str}"
                        f"<br>Q = {_pa.orbit_distance_text(_acc, apo['q_or_Q'])}"
                        + _around_line(_orbit, 'Q') +
                        f"{surface_distance_text}"
                        f"<br>Theoretical maximum distance (theta=180 deg)"
                        f"{position_description}"
                        f"{accuracy_note}"
                        + _orbit_tail(_acc, apo['q_or_Q'])
                    )
                    fig.add_trace(
                        go.Scatter3d(
                            x=[apo['x']],
                            y=[apo['y']],
                            z=[apo['z']],
                            mode='markers',
                            marker=dict(
                                size=6,
                                color=color_map(obj_name),
                                symbol='square-open'
                            ),
                            name=f"{obj_name} Keplerian Apoapsis",
                            text=[hover_text],
                    #        hoverinfo='text',
                            customdata=[f"{obj_name} Keplerian Apoapsis"],
                            hovertemplate='%{text}<extra></extra>',
                            showlegend=True
                        )
                    )
                    print(f"  Added Keplerian apoapsis for {obj_name} at distance {apo['distance']:.6f} AU", flush=True)
# Fix for Keplerian_orbits.py around lines 3200-3350
# Replace the problematic section with this corrected version:
            # ========== NEW: GENERATE APSIDAL DATES FROM TP ==========
            # Initialize these variables BEFORE any conditional logic
            next_perihelion = None
            next_aphelion = None
            peri_in_range = False
            apo_in_range = False
            
            # After adding Keplerian markers, generate actual dates from TP if available
            if show_apsidal_markers and 'TP' in params:
                from datetime import timedelta
                
                # Get apsidal dates directly from TP and Tapo
                next_perihelion, next_aphelion = compute_apsidal_dates_from_tp(
                    obj_name, params, current_date=date
                )
                # Check JPL range if needed (optional)
                JPL_MIN_DATE = datetime(1900, 1, 1)
                JPL_MAX_DATE = datetime(2199, 12, 29)
                peri_in_range = next_perihelion and JPL_MIN_DATE <= next_perihelion <= JPL_MAX_DATE
                apo_in_range = next_aphelion and JPL_MIN_DATE <= next_aphelion <= JPL_MAX_DATE
                
                # In idealized_orbits.py, when storing apsidal dates:
                if next_perihelion and peri_in_range:
                    # Store with full datetime precision
                    params['perihelion_dates'] = [next_perihelion.strftime('%Y-%m-%d %H:%M:%S')]
                    print(f"  Next perihelion: {params['perihelion_dates'][0]}", flush=True)
                elif next_perihelion and not peri_in_range:
                    print(f"  Next perihelion: {next_perihelion.strftime('%Y-%m-%d %H:%M:%S')} (outside JPL range)", flush=True)
                    
                if next_aphelion and e < 1 and apo_in_range:
                    # Store with full datetime precision
                    params['aphelion_dates'] = [next_aphelion.strftime('%Y-%m-%d %H:%M:%S')]
                    print(f"  Next aphelion: {params['aphelion_dates'][0]}", flush=True)
                elif next_aphelion and e < 1 and not apo_in_range:
                    print(f"  Next aphelion: {next_aphelion.strftime('%Y-%m-%d %H:%M:%S')} (outside JPL range)", flush=True)
            # ========== EXISTING: PLOT ACTUAL APSIDAL MARKERS ==========
            if show_apsidal_markers:  # ADD THIS CONDITION
                if 'perihelion_dates' in params or 'aphelion_dates' in params:
                    print(f"\n[DEBUG] Found apsidal dates for {obj_name}", flush=True)
                    print(f"  Perihelion dates: {params.get('perihelion_dates', [])}", flush=True)
                    print(f"  Aphelion dates: {params.get('aphelion_dates', [])}", flush=True)
                    
                    # Get the object ID for fetching positions
                    obj_id = None
                    id_type = None
                    for obj in objects:
                        if obj['name'] == obj_name:
                            obj_id = obj['id']
                            id_type = obj.get('id_type', None)
                            break
                    
                    if obj_id:
                        # Import the functions we need
                        from apsidal_markers import fetch_positions_for_apsidal_dates, add_actual_apsidal_markers_enhanced, calculate_exact_apsides, compute_apsidal_dates_from_tp
                        from datetime import datetime, timedelta
                        # Use the passed fetch_position
                        if fetch_position is None:
                            print("ERROR: fetch_position not provided to plot_idealized_orbits", flush=True)
                        else:
                            # Calculate apsides HERE, right before use
                            apsides = _shift_apsides(calculate_exact_apsides(
                                params.get('a', a),
                                params.get('e', e),
                                params.get('i', i),
                                params.get('omega', omega),
                                params.get('Omega', Omega),
                                rotate_points
                            ), _off)
                                                
                            # Resolve center_id to numeric for Horizons queries
                            center_id_numeric = None
                            if objects:
                                for obj in objects:
                                    if obj['name'] == center_id:
                                        center_id_numeric = obj['id']
                                        break
                            if not center_id_numeric:
                                satellite_center_ids = {
                                    'Sun': '10',
                                    'Earth': '399', 'Mars': '499', 'Jupiter': '599',
                                    'Saturn': '699', 'Uranus': '799', 'Neptune': '899',
                                    'Pluto': '999'
                                }
                                center_id_numeric = satellite_center_ids.get(center_id, center_id)
                        
                            # Fetch positions for the apsidal dates
                            positions_dict = fetch_positions_for_apsidal_dates(
                                obj_id=obj_id,
                                params=params,
                                date_range=None,  # Don't restrict by date range
                                center_id=center_id_numeric,  # <-- was center_id
                                id_type=id_type,
                                is_satellite=(obj_name in parent_planets.get(center_id, [])),
                                fetch_position=fetch_position
                            )
                                                        
                            print(f"  Fetched positions: {len(positions_dict)} dates", flush=True)
                            
                            # Check if fetch failed for dates that passed the initial range check
                            # This handles satellite ephemeris with shorter ranges than general JPL
                            perihelion_dates = params.get('perihelion_dates', [])
                            aphelion_dates = params.get('aphelion_dates', [])
                            expected_dates = len(perihelion_dates) + len(aphelion_dates)
                            
                            if expected_dates > 0 and len(positions_dict) == 0:
                                # Fetch failed - likely satellite ephemeris range exceeded
                                print(f"  [WARN] Fetch failed for {obj_name} apsidal dates - ephemeris range exceeded", flush=True)
                                from apsidal_markers import add_apsidal_range_note
                                
                                # Get the dates that failed
                                failed_peri = None
                                failed_apo = None
                                if perihelion_dates:
                                    try:
                                        failed_peri = datetime.strptime(perihelion_dates[0], '%Y-%m-%d %H:%M:%S')
                                    except:
                                        pass
                                if aphelion_dates:
                                    try:
                                        failed_apo = datetime.strptime(aphelion_dates[0], '%Y-%m-%d %H:%M:%S')
                                    except:
                                        pass
                                                            
                                # Add the range note with appropriate message
                                add_apsidal_range_note(
                                    fig,
                                    obj_name,
                                    failed_peri,
                                    failed_apo,
                                    color_map,
                                    fetch_failed=True  # Indicates ephemeris limit, not JPL general limit
                                )
                            # DEBUG: Check what we're passing to enhanced markers
                            print(f"[DEBUG] Calling enhanced markers for {obj_name}:", flush=True)
                            print(f"  params has epoch: {'epoch' in params}", flush=True)
                            if 'epoch' in params:
                                print(f"  epoch value: {params['epoch']}", flush=True)
                            print(f"  ideal_apsides is None: {apsides is None}", flush=True)
                            if apsides is not None:
                                print(f"  ideal_apsides keys: {apsides.keys()}", flush=True)
                            
                            # Add the actual markers
                    #        add_actual_apsidal_markers(
                            add_actual_apsidal_markers_enhanced(    
                                fig,
                                obj_name,
                                params,
                                date_range=(date - timedelta(days=365), date + timedelta(days=365)),
                                positions_dict=positions_dict,
                                color_map=color_map,
                                center_body=center_id,
                                is_satellite=(obj_name in parent_planets.get(center_id, [])),
                                ideal_apsides=apsides,
                                filter_by_date_range=False
                            )
            if show_apsidal_markers and 'TP' in params:
                # Check if we should add a note about out-of-range dates
                if (next_perihelion and not peri_in_range) or (next_aphelion and not apo_in_range):
                    from apsidal_markers import add_apsidal_range_note
                    add_apsidal_range_note(
                        fig,
                        obj_name,
                        next_perihelion if not peri_in_range else None,
                        next_aphelion if not apo_in_range else None,
                        color_map
                    )
            # ========== NEW: ADD KEPLERIAN POSITION MARKER ==========
            # This shows the analytically calculated current position
            # based on osculating elements - visible in legend, hidden by default
            if 'MA' in params and 'epoch' in params:
                try:
                    from apsidal_markers import add_keplerian_position_marker
                    add_keplerian_position_marker(
                        fig,
                        obj_name,
                        params,
                        date,  # Current datetime
                        rotate_points,
                        center_body=center_id,
                        # L-431 build 2: the period and the place of the
                        # drawn elements; L-401: the body's digits
                        period_days=_orbit['period']['days'],
                        offset_au=_off,
                        acc=_acc,
                        centre_words=(_orbit['label'] if any(_off) else None),
                    )
                except Exception as kep_err:
                    print(f"[KEPLERIAN POS] Error adding marker for {obj_name}: {kep_err}", flush=True)
                    
            # Mark this object as successfully plotted
            # ========== NEW: ADD LEGEND NOTES FOR OUT-OF-RANGE DATES ==========
            # Only check these if show_apsidal_markers is True and we have TP
        #    if show_apsidal_markers and 'TP' in params:
        #        # Check if we should add a note about out-of-range dates
        #        if (next_perihelion and not peri_in_range) or (next_aphelion and not apo_in_range):
        #            from apsidal_markers import add_apsidal_range_note
        #            add_apsidal_range_note(
        #                fig,
        #                obj_name,
        #                next_perihelion if not peri_in_range else None,
        #                next_aphelion if not apo_in_range else None,
        #                color_map
        #            )
                    
            # Mark this object as successfully plotted
            plotted.append(obj_name)
            # ========== MEAN ORBIT TRACE (from JPL epoch solution) ==========
            mean_params = ORIGINAL_planetary_params.get(obj_name, {})
            if mean_params:
                add_mean_orbit_trace(fig, obj_name, mean_params, color_map)
    # Print summary of plotted and skipped objects
    print("\nKeplerian Orbit Summary:", flush=True)
    print(f"Plotted Keplerian orbits for {len(plotted)} objects:", flush=True)
    for obj in plotted:
        print(f"  - {obj}", flush=True)
    print("\nSkipped Keplerian orbits for:", flush=True)
    for category, objects_list in skipped.items():
        if objects_list:
            print(f"\n{category.capitalize()} ({len(objects_list)}):", flush=True)
            for obj in objects_list:
                print(f"  - {obj}", flush=True)
    return fig
def test_triton_rotations(satellite_name, planetary_params, color, fig=None):
    # DEAD CODE -- Neptune/Triton rotation-combination experiment; the 'Neptune Pole' Euler block lives here
    #              but is NOT a live producer. 0 live callers (verified 2026-06-01, Opus 4.8). Retained for reference, not removed.
    """Test multiple rotation combinations for Triton's orbit"""
    if fig is None:
        fig = go.Figure()
    
    try:
        # Get orbital parameters
        if satellite_name not in planetary_params:
            print(f"Error: No orbital parameters found for {satellite_name}", flush=True)
            return fig
            
        orbital_params = planetary_params[satellite_name]
        
        # Extract orbital elements
        a = orbital_params.get('a', 0)
        e = orbital_params.get('e', 0)
        i = orbital_params.get('i', 0)
        omega = orbital_params.get('omega', 0)
        Omega = orbital_params.get('Omega', 0)
        
        # Generate ellipse in orbital plane
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        # Convert angles to radians
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        # Standard orbital element rotation sequence
        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, Omega_rad, 'z')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, omega_rad, 'z')
        
        # Neptune's axial tilt is 28.32 degrees
        neptune_tilt = 28.32
        
        # Test combinations
        combinations = [
            {"name": "Standard", "rotations": []},
            {"name": "X+", "rotations": [{"axis": 'x', "angle": np.radians(neptune_tilt)}]},
            {"name": "X-", "rotations": [{"axis": 'x', "angle": np.radians(-neptune_tilt)}]},
            {"name": "Y+", "rotations": [{"axis": 'y', "angle": np.radians(neptune_tilt)}]},
            {"name": "Y-", "rotations": [{"axis": 'y', "angle": np.radians(-neptune_tilt)}]},
            {"name": "Z+", "rotations": [{"axis": 'z', "angle": np.radians(neptune_tilt)}]},
            {"name": "Z-", "rotations": [{"axis": 'z', "angle": np.radians(-neptune_tilt)}]},
            
            # Compound rotations like what worked for Uranus
            {"name": "X+Y+", "rotations": [
                {"axis": 'x', "angle": np.radians(neptune_tilt)}, 
                {"axis": 'y', "angle": np.radians(neptune_tilt)}
            ]},
            {"name": "X+Y-", "rotations": [
                {"axis": 'x', "angle": np.radians(neptune_tilt)}, 
                {"axis": 'y', "angle": np.radians(-neptune_tilt)}
            ]},
            {"name": "X-Y+", "rotations": [
                {"axis": 'x', "angle": np.radians(-neptune_tilt)}, 
                {"axis": 'y', "angle": np.radians(neptune_tilt)}
            ]},
            {"name": "X-Y-", "rotations": [
                {"axis": 'x', "angle": np.radians(-neptune_tilt)}, 
                {"axis": 'y', "angle": np.radians(-neptune_tilt)}
            ]},
            
            # Try 90-degree rotations
            {"name": "X+90", "rotations": [{"axis": 'x', "angle": np.radians(90)}]},
            {"name": "Y+90", "rotations": [{"axis": 'y', "angle": np.radians(90)}]},
            {"name": "Z+90", "rotations": [{"axis": 'z', "angle": np.radians(90)}]},
            
            # Compound rotations with 90 degrees
            {"name": "X+90_Y+", "rotations": [
                {"axis": 'x', "angle": np.radians(90)}, 
                {"axis": 'y', "angle": np.radians(neptune_tilt)}
            ]},
            {"name": "X+_Y+90", "rotations": [
                {"axis": 'x', "angle": np.radians(neptune_tilt)}, 
                {"axis": 'y', "angle": np.radians(90)}
            ]},
            
            # Try a different approach with pole-based transformation using Neptune's pole
            {"name": "Neptune Pole", "rotations": [
                {"axis": 'z', "angle": np.radians(planet_poles['Neptune']['ra'])},
                {"axis": 'x', "angle": np.radians(90 - planet_poles['Neptune']['dec'])}
            ]},
            # Add these to your combinations list
            {"name": "Retrograde", "rotations": [
                {"axis": 'z', "angle": np.radians(planet_poles['Neptune']['ra'])},
                {"axis": 'x', "angle": np.radians(90 - planet_poles['Neptune']['dec'])},
                {"axis": 'z', "angle": np.radians(180)}
            ]},
            {"name": "Complex", "rotations": [
                {"axis": 'z', "angle": np.radians(planet_poles['Neptune']['ra'])},
                {"axis": 'y', "angle": np.radians(90 - planet_poles['Neptune']['dec'])},
                {"axis": 'x', "angle": np.radians(30)}
            ]}
        ]
        
        # Define line styles and colors for each rotation
        styles = ["solid", "dash", "dot", "dashdot", "longdash", "longdashdot"]
        
        # Apply each rotation combination
        for idx, combo in enumerate(combinations):
            x_rotated, y_rotated, z_rotated = x_temp.copy(), y_temp.copy(), z_temp.copy()
            
            for rot in combo["rotations"]:
                x_rotated, y_rotated, z_rotated = rotate_points(
                    x_rotated, y_rotated, z_rotated, 
                    rot["angle"], rot["axis"]
                )
            
            # Add trace with unique style
            style = styles[idx % len(styles)]
            
            fig.add_trace(
                go.Scatter3d(
                    x=x_rotated,
                    y=y_rotated,
                    z=z_rotated,
                    mode='lines',
                    line=dict(dash=style, width=1, color=color),
                    name=f"{satellite_name} {combo['name']}",
                    legendgroup=f"{satellite_name} {combo['name']}",
                    hoverinfo='skip',
                    showlegend=True
                )
            )
            # Info marker at midpoint of arc
            info_idx = min(len(x_rotated) // 2, len(x_rotated) - 1)
            fig.add_trace(go.Scatter3d(
                x=[x_rotated[info_idx]], y=[y_rotated[info_idx]], z=[z_rotated[info_idx]],
                mode='markers',
                marker=dict(size=6, color=color, opacity=0.9,
                            symbol='cross', line=dict(color='white', width=1)),
                name='',
                legendgroup=f"{satellite_name} {combo['name']}",
                text=[f"{satellite_name} {combo['name']}"],
                customdata=[f"{satellite_name} {combo['name']}"],
                hovertemplate='%{text}<extra></extra>',
                showlegend=False
            ))
        
        return fig
        
    except Exception as e:
        print(f"Error in test_triton_rotations: {e}", flush=True)
        traceback.print_exc()  # This will print the full stack trace for better debugging
        return fig
    
def test_pluto_moon_rotations(satellite_name, planetary_params, color, fig=None):
#def test_pluto_moon_xyz_rotations(satellite_name, planetary_params, color, fig=None):
    """
    Fine-tuned testing of XYZ rotation combinations for Pluto's moons.
    This function focuses on variations of X, Y, and Z rotations with different angles.
    
    Parameters:
        satellite_name (str): Name of the satellite (Charon, Styx, Nix, Kerberos or Hydra)
        planetary_params (dict): Dictionary containing orbital parameters
        color (str): Color to use for the orbit lines
        fig (plotly.graph_objects.Figure): Existing figure to add the orbit to
        
    Returns:
        plotly.graph_objects.Figure: Figure with various test orbits added
    """
    if fig is None:
        fig = go.Figure()
    
    try:
        # Get orbital parameters
        if satellite_name not in planetary_params:
            print(f"Error: No orbital parameters found for {satellite_name}", flush=True)
            return fig
            
        orbital_params = planetary_params[satellite_name]
        
        # Extract orbital elements
        a = orbital_params.get('a', 0)
        e = orbital_params.get('e', 0)
        i = orbital_params.get('i', 0)
        omega = orbital_params.get('omega', 0)
        Omega = orbital_params.get('Omega', 0)
        
        print(f"Testing fine-tuned XYZ rotations for {satellite_name} orbit around Pluto", flush=True)
        print(f"Orbital elements: a={a}, e={e}, i={i} deg, omega={omega} deg, Omega={Omega} deg", flush=True)
        
        # Generate ellipse in orbital plane
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        # Convert angles to radians
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        # Standard orbital element rotation sequence
        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, Omega_rad, 'z')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, omega_rad, 'z')
        
        # Pluto's axial tilt value
        pluto_tilt = planet_tilts.get('Pluto', -122.53)
        pluto_tilt_rad = np.radians(pluto_tilt)
        
        # Create a list of angles to test
        # We'll focus on different angles around Pluto's tilt and other relevant values
        # Using a mix of fixed angles and variations of Pluto's tilt
        x_angles = [-180, -150, -120, -90, -60, -30, 0, 30, 60, 90, 120, 150, 180]
        y_angles = [-180, -150, -120, -90, -60, -30, 0, 30, 60, 90, 120, 150, 180]
        z_angles = [-180, -150, -120, -90, -60, -30, 0, 30, 60, 90, 120, 150, 180]
        
        # Define specific combinations to test
        combinations = []
        
        # Base combination that was close
        combinations.append({
            "name": "XYZ-Tilt-Base",
            "rotations": [
                {"axis": 'x', "angle": pluto_tilt_rad},
                {"axis": 'y', "angle": pluto_tilt_rad},
                {"axis": 'z', "angle": pluto_tilt_rad}
            ]
        })
        
        # Variations around the base XYZ-Tilt rotation
        # Adjust X rotation
        for angle in [-135, -125, -115, -110, -105, -100, -95, -90]:
            combinations.append({
                "name": f"X{angle}->Y-Tilt->Z-Tilt",
                "rotations": [
                    {"axis": 'x', "angle": np.radians(angle)},
                    {"axis": 'y', "angle": pluto_tilt_rad},
                    {"axis": 'z', "angle": pluto_tilt_rad}
                ]
            })
        
        # Adjust Y rotation
        for angle in [-135, -125, -115, -110, -105, -100, -95, -90]:
            combinations.append({
                "name": f"X-Tilt->Y{angle}->Z-Tilt",
                "rotations": [
                    {"axis": 'x', "angle": pluto_tilt_rad},
                    {"axis": 'y', "angle": np.radians(angle)},
                    {"axis": 'z', "angle": pluto_tilt_rad}
                ]
            })
        
        # Adjust Z rotation
        for angle in [-135, -125, -115, -110, -105, -100, -95, -90]:
            combinations.append({
                "name": f"X-Tilt->Y-Tilt->Z{angle}",
                "rotations": [
                    {"axis": 'x', "angle": pluto_tilt_rad},
                    {"axis": 'y', "angle": pluto_tilt_rad},
                    {"axis": 'z', "angle": np.radians(angle)}
                ]
            })
        
        # Try different rotation orders
        combinations.append({
            "name": "YXZ-Tilt",
            "rotations": [
                {"axis": 'y', "angle": pluto_tilt_rad},
                {"axis": 'x', "angle": pluto_tilt_rad},
                {"axis": 'z', "angle": pluto_tilt_rad}
            ]
        })
        
        combinations.append({
            "name": "ZXY-Tilt",
            "rotations": [
                {"axis": 'z', "angle": pluto_tilt_rad},
                {"axis": 'x', "angle": pluto_tilt_rad},
                {"axis": 'y', "angle": pluto_tilt_rad}
            ]
        })
        
        # Try modified combinations with 90-degree rotations and Pluto's tilt
        combinations.append({
            "name": "X-90->Y-Tilt->Z-Tilt",
            "rotations": [
                {"axis": 'x', "angle": np.radians(-90)},
                {"axis": 'y', "angle": pluto_tilt_rad},
                {"axis": 'z', "angle": pluto_tilt_rad}
            ]
        })
        
        combinations.append({
            "name": "X-Tilt->Y-90->Z-Tilt",
            "rotations": [
                {"axis": 'x', "angle": pluto_tilt_rad},
                {"axis": 'y', "angle": np.radians(-90)},
                {"axis": 'z', "angle": pluto_tilt_rad}
            ]
        })
        
        combinations.append({
            "name": "X-Tilt->Y-Tilt->Z-90",
            "rotations": [
                {"axis": 'x', "angle": pluto_tilt_rad},
                {"axis": 'y', "angle": pluto_tilt_rad},
                {"axis": 'z', "angle": np.radians(-90)}
            ]
        })
        
        # Adding some specific combinations that might work well
        combinations.append({
            "name": "X-110->Y-115->Z-105",
            "rotations": [
                {"axis": 'x', "angle": np.radians(-110)},
                {"axis": 'y', "angle": np.radians(-115)},
                {"axis": 'z', "angle": np.radians(-105)}
            ]
        })
        
        combinations.append({
            "name": "X-115->Y-115->Z-115",
            "rotations": [
                {"axis": 'x', "angle": np.radians(-115)},
                {"axis": 'y', "angle": np.radians(-115)},
                {"axis": 'z', "angle": np.radians(-115)}
            ]
        })
        
        combinations.append({
            "name": "X-120->Y-120->Z-120",
            "rotations": [
                {"axis": 'x', "angle": np.radians(-120)},
                {"axis": 'y', "angle": np.radians(-120)},
                {"axis": 'z', "angle": np.radians(-120)}
            ]
        })
        
        # Fine-tuning around a specific zone
        for x_angle in [-122, -123]:
            for y_angle in [-122, -123]:
                for z_angle in [-122, -123]:
                    combinations.append({
                        "name": f"X{x_angle}->Y{y_angle}->Z{z_angle}",
                        "rotations": [
                            {"axis": 'x', "angle": np.radians(x_angle)},
                            {"axis": 'y', "angle": np.radians(y_angle)},
                            {"axis": 'z', "angle": np.radians(z_angle)}
                        ]
                    })
        
        # Define line styles for different combinations
        styles = ["solid", "dash", "dot", "dashdot", "longdash", "longdashdot", "solid", "dash", "dot"]
        
        # Apply each rotation combination
        for idx, combo in enumerate(combinations):
            x_rotated, y_rotated, z_rotated = x_temp.copy(), y_temp.copy(), z_temp.copy()
            
            for rot in combo["rotations"]:
                x_rotated, y_rotated, z_rotated = rotate_points(
                    x_rotated, y_rotated, z_rotated, 
                    rot["angle"], rot["axis"]
                )
            
            # Add trace with unique style
            style = styles[idx % len(styles)]
            
            fig.add_trace(
                go.Scatter3d(
                    x=x_rotated,
                    y=y_rotated,
                    z=z_rotated,
                    mode='lines',
                    line=dict(dash=style, width=1, color=color),
                    name=f"{satellite_name} {combo['name']}",
                    legendgroup=f"{satellite_name} {combo['name']}",
                    hoverinfo='skip',
                    showlegend=True
                )
            )
            # Info marker at midpoint of arc
            info_idx = min(len(x_rotated) // 2, len(x_rotated) - 1)
            fig.add_trace(go.Scatter3d(
                x=[x_rotated[info_idx]], y=[y_rotated[info_idx]], z=[z_rotated[info_idx]],
                mode='markers',
                marker=dict(size=6, color=color, opacity=0.9,
                            symbol='cross', line=dict(color='white', width=1)),
                name='',
                legendgroup=f"{satellite_name} {combo['name']}",
                text=[f"{satellite_name} {combo['name']}"],
                customdata=[f"{satellite_name} {combo['name']}"],
                hovertemplate='%{text}<extra></extra>',
                showlegend=False
            ))
        
        return fig
        
    except Exception as e:
        print(f"Error in test_pluto_moon_xyz_rotations: {e}", flush=True)
        traceback.print_exc()
        return fig
def very_fine_pluto_rotations(satellite_name, planetary_params, color, fig=None, 
                             x_range=(-125, -115), 
                             y_range=(-125, -115), 
                             z_range=(-125, -115),
                             step=1):
    """
    Extremely fine-grained testing of XYZ rotation combinations for Pluto's moons.
    Tests all combinations within specified ranges with the given step size.
    
    Parameters:
        satellite_name (str): Name of the satellite (Charon, Styx, Nix, Kerberos or Hydra)
        planetary_params (dict): Dictionary containing orbital parameters
        color (str): Color to use for the orbit lines
        fig (plotly.graph_objects.Figure): Existing figure to add the orbit to
        x_range (tuple): Range of X rotation angles to test in degrees (min, max)
        y_range (tuple): Range of Y rotation angles to test in degrees (min, max)
        z_range (tuple): Range of Z rotation angles to test in degrees (min, max)
        step (int): Step size between angles in degrees
        
    Returns:
        plotly.graph_objects.Figure: Figure with various test orbits added
    """
    if fig is None:
        fig = go.Figure()
    
    try:
        # Get orbital parameters
        if satellite_name not in planetary_params:
            print(f"Error: No orbital parameters found for {satellite_name}", flush=True)
            return fig
            
        orbital_params = planetary_params[satellite_name]
        
        # Extract orbital elements
        a = orbital_params.get('a', 0)
        e = orbital_params.get('e', 0)
        i = orbital_params.get('i', 0)
        omega = orbital_params.get('omega', 0)
        Omega = orbital_params.get('Omega', 0)
        
        print(f"Testing very fine XYZ rotations for {satellite_name} orbit around Pluto", flush=True)
        print(f"X range: {x_range}, Y range: {y_range}, Z range: {z_range}, Step: {step}", flush=True)
        
        # Generate ellipse in orbital plane
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        # Convert angles to radians
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        # Standard orbital element rotation sequence
        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, Omega_rad, 'z')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, omega_rad, 'z')
        
        # Create angle ranges
        x_angles = range(x_range[0], x_range[1] + 1, step)
        y_angles = range(y_range[0], y_range[1] + 1, step)
        z_angles = range(z_range[0], z_range[1] + 1, step)
        
        # To limit the number of combinations, we'll only test a few combinations
        # where all three angles are the same or very similar
        combinations = []
        
        # Same angle for all three rotations
        for angle in range(max(x_range[0], y_range[0], z_range[0]), 
                           min(x_range[1], y_range[1], z_range[1]) + 1, 
                           step):
            combinations.append({
                "name": f"X{angle}->Y{angle}->Z{angle}",
                "rotations": [
                    {"axis": 'x', "angle": np.radians(angle)},
                    {"axis": 'y', "angle": np.radians(angle)},
                    {"axis": 'z', "angle": np.radians(angle)}
                ]
            })
        
        # Fixed X, varying Y and Z
        for x_angle in [x_range[0], (x_range[0] + x_range[1]) // 2, x_range[1]]:
            for y_angle in y_angles:
                for z_angle in z_angles:
                    if abs(y_angle - z_angle) <= step:  # Only when Y and Z are similar
                        combinations.append({
                            "name": f"X{x_angle}->Y{y_angle}->Z{z_angle}",
                            "rotations": [
                                {"axis": 'x', "angle": np.radians(x_angle)},
                                {"axis": 'y', "angle": np.radians(y_angle)},
                                {"axis": 'z', "angle": np.radians(z_angle)}
                            ]
                        })
        
        # Define line styles for different combinations
        styles = ["solid", "dash", "dot", "dashdot", "longdash", "longdashdot", "solid", "dash", "dot"]
        
        # Apply each rotation combination
        for idx, combo in enumerate(combinations):
            x_rotated, y_rotated, z_rotated = x_temp.copy(), y_temp.copy(), z_temp.copy()
            
            for rot in combo["rotations"]:
                x_rotated, y_rotated, z_rotated = rotate_points(
                    x_rotated, y_rotated, z_rotated, 
                    rot["angle"], rot["axis"]
                )
            
            # Add trace with unique style
            style = styles[idx % len(styles)]
            
            fig.add_trace(
                go.Scatter3d(
                    x=x_rotated,
                    y=y_rotated,
                    z=z_rotated,
                    mode='lines',
                    line=dict(dash=style, width=1, color=color),
                    name=f"{satellite_name} {combo['name']}",
                    legendgroup=f"{satellite_name} {combo['name']}",
                    hoverinfo='skip',
                    showlegend=True
                )
            )
            # Info marker at midpoint of arc
            info_idx = min(len(x_rotated) // 2, len(x_rotated) - 1)
            fig.add_trace(go.Scatter3d(
                x=[x_rotated[info_idx]], y=[y_rotated[info_idx]], z=[z_rotated[info_idx]],
                mode='markers',
                marker=dict(size=6, color=color, opacity=0.9,
                            symbol='cross', line=dict(color='white', width=1)),
                name='',
                legendgroup=f"{satellite_name} {combo['name']}",
                text=[f"{satellite_name} {combo['name']}"],
                customdata=[f"{satellite_name} {combo['name']}"],
                hovertemplate='%{text}<extra></extra>',
                showlegend=False
            ))
        
        return fig
        
    except Exception as e:
        print(f"Error in very_fine_pluto_rotations: {e}", flush=True)
        traceback.print_exc()
        return fig
def pluto_system_final_transform(satellite_name, planetary_params, color, fig=None, transform=None):
    """
    Apply a specific optimal transformation to Pluto's moons' orbits.
    
    Parameters:
        satellite_name (str): Name of the satellite (Charon, Styx, Nix, Kerberos or Hydra)
        planetary_params (dict): Dictionary containing orbital parameters
        color (str): Color to use for the orbit lines
        fig (plotly.graph_objects.Figure): Existing figure to add the orbit to
        transform (dict, optional): Specific transformation to apply, with structure:
            {
                "x_angle": angle in degrees,
                "y_angle": angle in degrees,
                "z_angle": angle in degrees,
                "order": list of axes in order of rotation, e.g. ['x', 'y', 'z']
            }
            
    Returns:
        plotly.graph_objects.Figure: Figure with the finalized orbit
    """
    if fig is None:
        fig = go.Figure()
    
    try:
        # Get orbital parameters
        if satellite_name not in planetary_params:
            print(f"Error: No orbital parameters found for {satellite_name}", flush=True)
            return fig
            
        orbital_params = planetary_params[satellite_name]
        
        # Extract orbital elements
        a = orbital_params.get('a', 0)
        e = orbital_params.get('e', 0)
        i = orbital_params.get('i', 0)
        omega = orbital_params.get('omega', 0)
        Omega = orbital_params.get('Omega', 0)
        
        # Default transformation if none provided
        if transform is None:
            transform = {
                "x_angle": -120,
                "y_angle": -120,
                "z_angle": -120,
                "order": ['x', 'y', 'z']
            }
        
        print(f"Applying final transformation to {satellite_name} orbit around Pluto", flush=True)
        print(f"Transformation: X={transform['x_angle']} deg, Y={transform['y_angle']} deg, Z={transform['z_angle']} deg, Order={transform['order']}", flush=True)
        
        # Generate ellipse in orbital plane
        theta = np.linspace(0, 2*np.pi, 360)
        r = a * (1 - e**2) / (1 + e * np.cos(theta))
        
        x_orbit = r * np.cos(theta)
        y_orbit = r * np.sin(theta)
        z_orbit = np.zeros_like(theta)
        # Convert angles to radians
        i_rad = np.radians(i)
        omega_rad = np.radians(omega)
        Omega_rad = np.radians(Omega)
        # Standard orbital element rotation sequence
        x_temp, y_temp, z_temp = rotate_points(x_orbit, y_orbit, z_orbit, Omega_rad, 'z')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, i_rad, 'x')
        x_temp, y_temp, z_temp = rotate_points(x_temp, y_temp, z_temp, omega_rad, 'z')
        
        # Apply the custom transformation
        x_rotated, y_rotated, z_rotated = x_temp.copy(), y_temp.copy(), z_temp.copy()
        
        # Convert transformation angles to radians
        x_angle_rad = np.radians(transform['x_angle'])
        y_angle_rad = np.radians(transform['y_angle'])
        z_angle_rad = np.radians(transform['z_angle'])
        
        # Apply rotations in specified order
        for axis in transform['order']:
            if axis == 'x':
                x_rotated, y_rotated, z_rotated = rotate_points(
                    x_rotated, y_rotated, z_rotated, x_angle_rad, 'x'
                )
            elif axis == 'y':
                x_rotated, y_rotated, z_rotated = rotate_points(
                    x_rotated, y_rotated, z_rotated, y_angle_rad, 'y'
                )
            elif axis == 'z':
                x_rotated, y_rotated, z_rotated = rotate_points(
                    x_rotated, y_rotated, z_rotated, z_angle_rad, 'z'
                )
        
        # Add the finalized orbit trace
        fig.add_trace(
            go.Scatter3d(
                x=x_rotated,
                y=y_rotated,
                z=z_rotated,
                mode='lines',
                line=dict(width=2, color=color),
                name=f"{satellite_name} Final",
                legendgroup=f"{satellite_name} Final",
                hoverinfo='skip',
                showlegend=True
            )
        )
        # Info marker at midpoint of arc
        info_idx = min(len(x_rotated) // 2, len(x_rotated) - 1)
        fig.add_trace(go.Scatter3d(
            x=[x_rotated[info_idx]], y=[y_rotated[info_idx]], z=[z_rotated[info_idx]],
            mode='markers',
            marker=dict(size=6, color=color, opacity=0.9,
                        symbol='cross', line=dict(color='white', width=1)),
            name='',
            legendgroup=f"{satellite_name} Final",
            text=[f"{satellite_name} Final"],
            customdata=[f"{satellite_name} Final"],
            hovertemplate='%{text}<extra></extra>',
            showlegend=False
        ))
        
        return fig
    
    except Exception as e:
        print(f"Error in pluto_system_final_transform: {e}", flush=True)
        traceback.print_exc()
        return fig
def calculate_phoebe_correction_from_normals():
    """
    Calculate the optimal rotation to align Keplerian orbit with actual orbit
    based on their normal vectors.
    """
    # Normal vectors from your output
    n_actual = np.array([0.1242, 0.0025, 0.9922])
    n_ideal = np.array([0.1814, -0.1036, 0.9779])
    
    # Calculate rotation axis and angle
    rotation_axis = np.cross(n_ideal, n_actual)
    rotation_axis = rotation_axis / np.linalg.norm(rotation_axis)
    
    cos_angle = np.dot(n_ideal, n_actual)
    angle = np.arccos(np.clip(cos_angle, -1, 1))
    
    print(f"Rotation axis: {rotation_axis}", flush=True)
    print(f"Rotation angle: {np.degrees(angle):.2f} deg", flush=True)
    
    # Decompose into X, Y, Z rotations
    # This is approximate but gives us insight
    x_component = np.arcsin(rotation_axis[0]) * angle
    y_component = np.arcsin(rotation_axis[1]) * angle  
    z_component = np.arcsin(rotation_axis[2]) * angle
    
    print(f"Approximate decomposition:")
    print(f"  X rotation: {np.degrees(x_component):.2f} deg", flush=True)
    print(f"  Y rotation: {np.degrees(y_component):.2f} deg", flush=True)
    print(f"  Z rotation: {np.degrees(z_component):.2f} deg", flush=True)
    
    return rotation_axis, angle
# ============================================================================
# CAPABILITY C: HYPERBOLIC OSCULATING ORBIT
# Added March 2026 for Apophis close approach infrastructure.
# Revised: fetch at CAD perigee epoch; cube-bounded arc; perigee-dense sampling.
# ============================================================================
def plot_hyperbolic_osculating_orbit(fig, obj_name, obj_info, center_id, color_map,
                                      date, show_apsidal_markers=False, parent_window=None,
                                      approach=None):
    """
    Plot a geocentric (or planet-centric) osculating hyperbolic orbit for a
    small body executing a close flyby.
    KEY DESIGN DECISIONS (revised March 2026):
    1. Epoch at perigee, not plot start.
       Elements fetched at the CAD perigee time. At perigee, q from
       osculating elements = actual closest approach distance. Elements
       fetched at an earlier date give a valid osculating conic, but its
       periapsis is NOT the actual perigee -- it's a Keplerian projection.
    2. Arc bounded by the plotted cube.
       We read the current axis range and clip the hyperbola to where
       r <= axis_range * 1.5. This guarantees the arc is always visible
       and never flies off-screen, regardless of eccentricity.
    3. Point density highest at periapsis (sinh spacing).
       Dense near theta=0, sparse near the asymptotes. Smooth curvature
       at closest approach where it matters.
    4. White color, dot line style.
       Consistent with "reference curve, not actual trajectory."
    Parameters:
        fig:              Plotly Figure object
        obj_name (str):   Display name e.g. 'Apophis'
        obj_info (dict):  Object metadata dict from objects list
        center_id (str):  Central body name e.g. 'Earth', 'Mars'
        color_map:        Color lookup function (kept for API compatibility)
        date (datetime):  Plot start date (used as fallback epoch only)
        show_apsidal_markers (bool): Passed through for context
        parent_window:    Tkinter parent window for dialog prompts
        approach (dict):  CAD approach dict. If provided, elements are fetched
                          at the perigee epoch (approach['jd']).
    Returns:
        fig (modified in place; returned for chaining)
    """
    import numpy as np
    import plotly.graph_objects as go
    from datetime import datetime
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
        'Sun':     '10',
    }
    center_horizons_id = CENTER_TO_HORIZONS_ID.get(center_id)
    if center_horizons_id is None:
        print(f"[HypOsc] No Horizons ID for center '{center_id}' -- skipping {obj_name}", flush=True)
        return fig
    center_body_str = f'@{center_horizons_id}'
    horizons_id = obj_info.get('id', obj_name)
    id_type     = obj_info.get('id_type', 'smallbody')
    # ---- Epoch: use CAD perigee time when available --------------------------
    # CRITICAL: Elements at perigee give the most physically meaningful hyperbola.
    # Elements fetched at plot start give a DIFFERENT osculating conic whose
    # "periapsis" is not the actual closest approach. At e=9 with a=-74 km,
    # the pre-perigee conic has totally different shape than at perigee.
    perigee_datetime = None
    if approach is not None and 'jd' in approach:
        try:
            from astropy.time import Time
            t = Time(approach['jd'], format='jd')
            perigee_datetime = t.datetime
            print(f"[HypOsc] Using CAD perigee epoch: "
                  f"{perigee_datetime.strftime('%Y-%m-%d %H:%M')} UTC", flush=True)
        except Exception as ex:
            print(f"[HypOsc] Could not convert CAD JD to datetime: {ex}", flush=True)
    epoch_date = perigee_datetime if perigee_datetime else date
    print(f"\n[HypOsc] Fetching {center_id}-centric osculating elements for {obj_name}", flush=True)
    print(f"  Horizons ID: {horizons_id} | Type: {id_type} | Center: {center_body_str}", flush=True)
    print(f"  Epoch: {epoch_date.strftime('%Y-%m-%d %H:%M')}", flush=True)
    # When we have a specific perigee epoch from CAD, bypass the cache entirely
    # and fetch directly. The osculating cache keys on obj_name+center_body with
    # no date component -- so a cached April 1 entry would be returned even when
    # we ask for April 13, giving wrong elements (e=9.3, q=91636 km instead of
    # e~4.25, q~38012 km). Direct fetch always gives the correct epoch.
    try:
        from osculating_cache_manager import fetch_osculating_elements
        entry = fetch_osculating_elements(
            obj_name=obj_name,
            horizons_id=horizons_id,
            id_type=id_type,
            date=epoch_date,
            center_body=center_body_str,
        )
        elements = entry['elements'] if entry else None
    except Exception as ex:
        print(f"[HypOsc] Could not fetch elements: {ex}", flush=True)
        return fig
    if elements is None:
        print(f"[HypOsc] No elements returned for {obj_name}", flush=True)
        return fig
    e_osc     = elements.get('e', 0)
    a_osc     = elements.get('a', None)
    i_osc     = elements.get('i', 0)
    omega_osc = elements.get('omega', 0)
    Omega_osc = elements.get('Omega', 0)
    epoch_osc = elements.get('epoch', epoch_date.strftime('%Y-%m-%d osc.'))
    if e_osc <= 1:
        print(f"[HypOsc] {obj_name} geocentric e={e_osc:.4f} is elliptical -- skipping", flush=True)
        return fig
    if a_osc is None or a_osc == 0:
        print(f"[HypOsc] Invalid semi-major axis for {obj_name} -- skipping", flush=True)
        return fig
    abs_a = abs(a_osc)
    q_osc = abs_a * (e_osc - 1.0)   # periapsis distance, AU
    print(f"[HypOsc] Elements at perigee epoch:", flush=True)
    print(f"  e={e_osc:.6f}, a={a_osc:.8f} AU, |a|={abs_a:.8f} AU", flush=True)
    print(f"  i={i_osc:.2f} deg, omega={omega_osc:.2f}, Omega={Omega_osc:.2f}", flush=True)
    print(f"  q={q_osc:.9f} AU = {q_osc * KM_PER_AU:,.1f} km", flush=True)
    # ---- Determine clip distance from current plot axis range ----------------
    # Read the figure's axis range if available; fall back to q * 10.
    try:
        axis_range = None
        scene = fig.layout.scene
        if scene and scene.xaxis and scene.xaxis.range:
            r = scene.xaxis.range
            axis_range = abs(r[1] - r[0]) / 2.0
        if not axis_range or axis_range <= 0:
            axis_range = max(q_osc * 10, 0.001)
            print(f"[HypOsc] Axis range fallback: {axis_range:.8f} AU "
                  f"({axis_range * KM_PER_AU:,.0f} km)", flush=True)
        else:
            print(f"[HypOsc] Axis half-width: {axis_range:.8f} AU "
                  f"({axis_range * KM_PER_AU:,.0f} km)", flush=True)
    except Exception:
        axis_range = max(q_osc * 10, 0.001)
    clip_distance = axis_range * 1.5   # 50% beyond visible edge
    # ---- Asymptote angle -----------------------------------------------------
    asymptote_angle = np.arccos(-1.0 / e_osc)   # radians -- r -> inf at this angle
    # ---- Binary search for theta where r = clip_distance ---------------------
    def r_hyp(th):
        return abs_a * (e_osc**2 - 1.0) / (1.0 + e_osc * np.cos(th))
    th_lo, th_hi = 0.0, asymptote_angle - 1e-8
    for _ in range(80):
        th_mid = (th_lo + th_hi) / 2.0
        if r_hyp(th_mid) < clip_distance:
            th_lo = th_mid
        else:
            th_hi = th_mid
    theta_clip = min(th_lo, asymptote_angle - np.radians(0.1))
    print(f"[HypOsc] Asymptote: {np.degrees(asymptote_angle):.1f} deg | "
          f"Clip theta: {np.degrees(theta_clip):.1f} deg "
          f"(r={r_hyp(theta_clip) * KM_PER_AU:,.0f} km)", flush=True)
    # ---- Nonlinear (sinh) sampling: dense near periapsis (theta=0) ----------
    # sinh spacing: t in [0,1] -> sinh(scale*t)/sinh(scale) in [0,1]
    # scale=3 gives ~10x more points near center than at edge.
    N = 300   # points per arm
    scale = 3.0
    t = np.linspace(0, 1, N)
    t_sinh = np.sinh(scale * t) / np.sinh(scale)   # nonlinear 0..1
    theta_arm = t_sinh * theta_clip   # 0 .. theta_clip
    # Full arc: [-theta_clip .. 0 .. +theta_clip]
    # Reverse the negative arm so points run in order from -theta_clip to +theta_clip
    theta_full = np.concatenate([-theta_arm[::-1], theta_arm])
    r_full = r_hyp(theta_full)
    # Guard non-positive r
    valid = r_full > 0
    theta_full = theta_full[valid]
    r_full     = r_full[valid]
    # Hyperbola in perifocal frame (periapsis along +x)
    x_orbit = r_full * np.cos(theta_full)
    y_orbit = r_full * np.sin(theta_full)
    z_orbit = np.zeros_like(theta_full)
    # ---- Standard Keplerian rotation sequence --------------------------------
    # omega around z (arg of periapsis), then i around x, then Omega around z
    i_rad     = np.radians(i_osc)
    omega_rad = np.radians(omega_osc)
    Omega_rad = np.radians(Omega_osc)
    x_t, y_t, z_t = rotate_points(x_orbit, y_orbit, z_orbit, omega_rad, 'z')
    x_t, y_t, z_t = rotate_points(x_t, y_t, z_t, i_rad, 'x')
    x_final, y_final, z_final = rotate_points(x_t, y_t, z_t, Omega_rad, 'z')
    # ---- Hover text ----------------------------------------------------------
    asymptote_deg = np.degrees(asymptote_angle)
    pert_note = (
        "<br><br><i>Osculating hyperbola: instantaneous Keplerian fit<br>"
        f"at perigee epoch ({epoch_osc}).<br>"
        f"Center: {center_id}<br>"
        "Near perigee: closely overlaps actual trajectory.<br>"
        "Farther out: solar gravity causes divergence.<br>"
        "Arc clipped to plotted view volume.</i>"
    )
    hover_text = (
        f"<b>{obj_name} Osculating Orbit (Hyperbola)</b><br>"
        f"Epoch: {epoch_osc}<br>"
        f"Center: {center_id}<br>"
        f"e = {_pa.as_given(e_osc)} (hyperbolic)<br>"
        f"a = {_pa.as_given(a_osc)} AU (negative = hyperbola)<br>"
        f"q = {_pa.orbit_au_text(_pa.accuracy_for(obj_name, center_id), q_osc)}<br>"
        f"q = {_pa.orbit_km_text(_pa.accuracy_for(obj_name, center_id), q_osc * KM_PER_AU)} (center-to-center)<br>"
        f"i = {_pa.as_given(i_osc)} deg<br>"
        f"Asymptotic half-angle: {asymptote_deg:.1f} deg"
        f"{_orbit_tail(_pa.accuracy_for(obj_name, center_id), q_osc)}"
        f"{pert_note}"
    )
    orbit_label = f"{obj_name} Osculating Orbit (Epoch: {epoch_osc})"
    # White, dot style -- reference curve distinct from red actual orbit
    fig.add_trace(
        go.Scatter3d(
            x=x_final,
            y=y_final,
            z=z_final,
            mode='lines',
            line=dict(color='white', width=2, dash='dot'),
            name=orbit_label,
            legendgroup=orbit_label,
            hoverinfo='skip',
            showlegend=True,
        )
    )
    # Info marker at midpoint of arc
    info_idx = min(len(x_final) // 2, len(x_final) - 1)
    fig.add_trace(go.Scatter3d(
        x=[x_final[info_idx]], y=[y_final[info_idx]], z=[z_final[info_idx]],
        mode='markers',
        marker=dict(size=6, color='white', opacity=0.9,
                    symbol='cross', line=dict(color='white', width=1)),
        name='',
        legendgroup=orbit_label,
        text=[hover_text],
        customdata=[orbit_label],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    ))
    print(f"[HypOsc] Added hyperbolic osculating orbit for {obj_name}: "
          f"e={e_osc:.4f}, q={q_osc:.9f} AU ({q_osc * KM_PER_AU:,.1f} km)",
          flush=True)
    return fig
def plot_perihelion_osculating_orbit(fig, obj_name, obj_info, color_map,
                                      date, show_apsidal_markers=False,
                                      parent_window=None):
    """
    Plot Sun-centered osculating orbit arc at perihelion epoch for comets.
    Capability D: The Sun-centered counterpart to Capability C.
    Fetches heliocentric osculating elements at perihelion time (Tp), then
    draws the instantaneous Keplerian conic the comet would follow if the
    Sun were the only gravitational influence.
    For hyperbolic comets (e > 1): draws a hyperbolic arc (open curve).
    For elliptical comets (e <= 1): draws an elliptical arc clipped to plot bounds.
    The arc provides high-resolution perihelion detail that the ephemeris
    trace typically lacks -- comets race through perihelion and the standard
    trajectory points are often days apart through the most dynamic region.
    KEY DESIGN DECISIONS:
    1. Epoch at perihelion (Tp), not plot start.
       Elements fetched at Tp give the osculating conic AT perihelion.
       Three-path Tp resolution: osculating cache -> analytical elements -> fetch.
    2. Arc bounded by the plotted cube (spatial clipping).
       Same approach as Capability C: binary search for theta where r = clip_distance.
       Works for both hyperbolic (asymptote-bounded) and elliptical (full orbit clipped).
    3. Point density highest at perihelion (sinh spacing for hyperbolic,
       uniform with extra density near perihelion for elliptical).
    4. White color, dot line style.
       Consistent with "reference curve, not actual trajectory."
    5. Bypass osculating cache for the epoch-specific fetch.
       Cache keys on obj_name + center_body with no date component.
    Parameters:
        fig:              Plotly Figure object
        obj_name (str):   Display name e.g. '3I/ATLAS', 'Halley'
        obj_info (dict):  Object metadata dict from objects list
        color_map:        Color lookup function
        date (datetime):  Plot start date (used as fallback only)
        show_apsidal_markers (bool): Should always be True when called
        parent_window:    Tkinter parent window for dialog prompts
    Returns:
        fig (modified in place; returned for chaining)
    Claude: 3/10/26 -- initial version
    Claude: 5/29/26 -- fixed info marker: 'color' was undefined (NameError
        silently dropped the marker, leaving the arc with no marker). Now
        white fill, size 8, placed near perihelion (Option B: first outbound
        point at r >= 1.5*q) instead of exactly on perihelion.
    """
    import numpy as np
    import plotly.graph_objects as go
    from datetime import datetime
    horizons_id = obj_info.get('id', obj_name)
    id_type     = obj_info.get('id_type', 'smallbody')
    # ---- Resolve Tp (perihelion epoch) via three-path fallback ---------------
    # Resolve Tp using the authoritative hierarchy:
    # 1. solution_TP (cached)  2. osculating TP (cached)
    # 3. analytical elements   4. live fetch
    try:
        from osculating_cache_manager import resolve_tp
        tp_jd, tp_source = resolve_tp(obj_name, obj_info=obj_info)
    except ImportError:
        tp_jd, tp_source = None, None
 
    if tp_jd is None:
        print(f"[PeriOsc] No perihelion time available for {obj_name} -- skipping", flush=True)
        return fig
 
    # Convert Tp Julian Date to datetime
    try:
        from astropy.time import Time
        tp_datetime = Time(tp_jd, format='jd').datetime
    except Exception as ex:
        print(f"[PeriOsc] Could not convert Tp JD to datetime: {ex}", flush=True)
        return fig
 
    print(f"\n[PeriOsc] Perihelion osculating orbit for {obj_name}", flush=True)
    print(f"  Tp: {tp_datetime.strftime('%Y-%m-%d %H:%M:%S')} UTC (JD {tp_jd:.10f})", flush=True)
    print(f"  Tp source: {tp_source}", flush=True)
    # ---- Fetch osculating elements at Tp, centered on Sun --------------------
    # BYPASS CACHE: cache keys on obj_name+center with no date component.
    # A cached entry from a different date would give wrong elements.
    try:
        from osculating_cache_manager import fetch_osculating_elements
        entry = fetch_osculating_elements(
            obj_name=obj_name,
            horizons_id=horizons_id,
            id_type=id_type,
            date=tp_datetime,
            center_body='@10',   # Sun
        )
        elements = entry['elements'] if entry else None
    except Exception as ex:
        print(f"[PeriOsc] Could not fetch elements at Tp: {ex}", flush=True)
        return fig
    if elements is None:
        print(f"[PeriOsc] No elements returned for {obj_name} at Tp", flush=True)
        return fig
    e_osc     = elements.get('e', 0)
    a_osc     = elements.get('a', None)
    i_osc     = elements.get('i', 0)
    omega_osc = elements.get('omega', 0)
    Omega_osc = elements.get('Omega', 0)
    epoch_osc = elements.get('epoch', tp_datetime.strftime('%Y-%m-%d osc.'))
    if a_osc is None or a_osc == 0:
        print(f"[PeriOsc] Invalid semi-major axis for {obj_name} -- skipping", flush=True)
        return fig
    # Perihelion distance
    if e_osc > 1:
        q_osc = abs(a_osc) * (e_osc - 1.0)
        orbit_type = "Hyperbolic"
    else:
        q_osc = a_osc * (1.0 - e_osc)
        orbit_type = "Elliptical"
    print(f"[PeriOsc] Elements at perihelion epoch:", flush=True)
    print(f"  e={e_osc:.6f} ({orbit_type}), a={a_osc:.8f} AU", flush=True)
    print(f"  i={i_osc:.2f} deg, omega={omega_osc:.2f}, Omega={Omega_osc:.2f}", flush=True)
    print(f"  q={q_osc:.9f} AU = {q_osc * KM_PER_AU:,.1f} km", flush=True)
    # ---- Perihelion velocity from vis-viva equation --------------------------
    # v^2 = GM * (2/r - 1/a) evaluated at r = q (perihelion)
    # GM_sun = k^2 where k = 0.01720209895 AU^(3/2) / day  (Gaussian gravitational constant)
    # For hyperbolic orbits, a is negative, so -1/a becomes +1/|a| -- vis-viva still works.
    GM_sun = 0.01720209895**2   # AU^3 / day^2
    v_perihelion_au_day = np.sqrt(GM_sun * (2.0 / q_osc - 1.0 / a_osc))  # AU/day
    v_perihelion_km_s = v_perihelion_au_day * KM_PER_AU / 86400.0       # km/s
    v_perihelion_km_hr = v_perihelion_km_s * 3600.0                       # km/hr
    print(f"[PeriOsc] Perihelion velocity: {v_perihelion_km_s:,.1f} km/s "
          f"({v_perihelion_au_day:.6f} AU/day, {v_perihelion_km_hr:,.0f} km/hr)", flush=True)
# ---- Non-gravitational acceleration delta --------------------------------
    # Compare solution TP (includes non-grav model) with osculating TP at
    # perihelion epoch (pure Keplerian). The difference is the integrated
    # effect of outgassing forces.
    # IMPORTANT: Use the osculating TP from the fetch AT perihelion (elements),
    # not from the cache (which may be from a distant epoch).
    nongrav_note = ""
    osc_tp_at_perihelion = elements.get('TP')
    if osc_tp_at_perihelion is not None and tp_source and 'solution' in tp_source:
        # tp_jd is the solution TP (from resolve_tp), osc_tp_at_perihelion
        # is the pure Keplerian TP at the perihelion epoch
        delta_days = tp_jd - osc_tp_at_perihelion
        delta_min = abs(delta_days) * 24 * 60
        sign = "later" if delta_days > 0 else "earlier"
        if delta_min > 0.1:  # Show if > 6 seconds
            nongrav_note = (
                f"<br><br><b>Non-gravitational shift:</b><br>"
                f"Solution perihelion {sign} than Keplerian by {delta_min:.1f} min<br>"
                f"(CO2 outgassing: JPL non-grav model)"
            )
            print(f"  [PeriOsc] Non-grav delta: {delta_min:.1f} min ({sign})", flush=True)
            print(f"    Solution TP:  JD {tp_jd:.10f}", flush=True)
            print(f"    Osculating TP (at Tp): JD {osc_tp_at_perihelion:.10f}", flush=True)
    # ---- Determine clip distance from current plot axis range ----------------
    try:
        axis_range = None
        scene = fig.layout.scene
        if scene and scene.xaxis and scene.xaxis.range:
            r = scene.xaxis.range
            axis_range = abs(r[1] - r[0]) / 2.0
        if not axis_range or axis_range <= 0:
            axis_range = max(q_osc * 10, 0.1)  # fallback: 10x perihelion or 0.1 AU minimum
            print(f"[PeriOsc] Axis range fallback: {axis_range:.4f} AU", flush=True)
        else:
            print(f"[PeriOsc] Axis half-width: {axis_range:.4f} AU", flush=True)
    except Exception:
        axis_range = max(q_osc * 10, 0.1)
    clip_distance = axis_range * 1.5   # 50% beyond visible edge
    # ---- Generate orbit points based on conic type ---------------------------
    if e_osc > 1.0:
        # ---- HYPERBOLIC BRANCH (same pattern as Capability C) ----------------
        abs_a = abs(a_osc)
        asymptote_angle = np.arccos(-1.0 / e_osc)
        def r_hyp(th):
            return abs_a * (e_osc**2 - 1.0) / (1.0 + e_osc * np.cos(th))
        # Binary search for theta where r = clip_distance
        th_lo, th_hi = 0.0, asymptote_angle - 1e-8
        for _ in range(80):
            th_mid = (th_lo + th_hi) / 2.0
            if r_hyp(th_mid) < clip_distance:
                th_lo = th_mid
            else:
                th_hi = th_mid
        theta_clip = min(th_lo, asymptote_angle - np.radians(0.1))
        print(f"[PeriOsc] Asymptote: {np.degrees(asymptote_angle):.1f} deg | "
              f"Clip theta: {np.degrees(theta_clip):.1f} deg", flush=True)
        # Sinh spacing: dense near perihelion
        N = 300
        scale = 3.0
        t = np.linspace(0, 1, N)
        t_sinh = np.sinh(scale * t) / np.sinh(scale)
        theta_arm = t_sinh * theta_clip
        theta_full = np.concatenate([-theta_arm[::-1], theta_arm])
        r_full = r_hyp(theta_full)
        # Guard non-positive r
        valid = r_full > 0
        theta_full = theta_full[valid]
        r_full = r_full[valid]
        asymptote_deg = np.degrees(asymptote_angle)
        type_detail = (
            f"e = {_pa.as_given(e_osc)} (hyperbolic)<br>"
            f"a = {_pa.as_given(a_osc)} AU (negative = hyperbola)<br>"
            f"Asymptotic half-angle: {asymptote_deg:.1f} deg<br>"
            f"Perihelion velocity: {_pa.speed_text(_pa.accuracy_for(obj_name, 'Sun'), v_perihelion_km_s, q_osc * KM_PER_AU)}"
            f"{nongrav_note}"
        )
    else:
        # ---- ELLIPTICAL BRANCH -----------------------------------------------
        # Full ellipse in polar: r = a(1-e^2) / (1 + e*cos(theta))
        # Clip to cube bounds where r > clip_distance.
        # For near-parabolic comets (e ~ 0.999), only the perihelion region
        # fits in the plot; the aphelion end is enormous.
        semi_latus = a_osc * (1.0 - e_osc**2)
        def r_ell(th):
            return semi_latus / (1.0 + e_osc * np.cos(th))
        # Find the theta range where r <= clip_distance
        # For high-e ellipses, most of the orbit is beyond clip_distance.
        # Binary search for the clip angle from perihelion (theta=0).
        # At theta=0, r=q (minimum). At theta=pi, r=aphelion (maximum).
        # We want the largest theta where r <= clip_distance.
        r_apo = a_osc * (1.0 + e_osc)  # aphelion distance
        if r_apo <= clip_distance:
            # Entire ellipse fits in the plot
            theta_clip = np.pi
            print(f"[PeriOsc] Full ellipse fits within clip distance "
                  f"(aphelion {r_apo:.4f} AU <= clip {clip_distance:.4f} AU)", flush=True)
        else:
            # Binary search for clip angle
            th_lo, th_hi = 0.0, np.pi
            for _ in range(80):
                th_mid = (th_lo + th_hi) / 2.0
                if r_ell(th_mid) < clip_distance:
                    th_lo = th_mid
                else:
                    th_hi = th_mid
            theta_clip = th_lo
            print(f"[PeriOsc] Ellipse clipped at theta: {np.degrees(theta_clip):.1f} deg "
                  f"(r={r_ell(theta_clip):.4f} AU)", flush=True)
        # Generate points: symmetric about perihelion
        # Use higher density near perihelion for near-parabolic orbits
        N = 500
        if e_osc > 0.95:
            # Sinh spacing for near-parabolic: dense at perihelion
            scale = 2.0
            t = np.linspace(0, 1, N)
            t_spaced = np.sinh(scale * t) / np.sinh(scale)
            theta_arm = t_spaced * theta_clip
        else:
            # Uniform spacing for moderate eccentricity
            theta_arm = np.linspace(0, theta_clip, N)
        theta_full = np.concatenate([-theta_arm[::-1], theta_arm])
        r_full = r_ell(theta_full)
        # Guard non-positive r (shouldn't happen for ellipse but be safe)
        valid = r_full > 0
        theta_full = theta_full[valid]
        r_full = r_full[valid]
        type_detail = (
            f"e = {_pa.as_given(e_osc)} (elliptical)<br>"
            f"a = {_pa.as_given(a_osc)} AU<br>"
            f"Aphelion: {_pa.orbit_au_text(_pa.accuracy_for(obj_name, 'Sun'), r_apo)} = {_pa.orbit_km_text(_pa.accuracy_for(obj_name, 'Sun'), r_apo * KM_PER_AU)}<br>"
            f"Perihelion velocity: {_pa.speed_text(_pa.accuracy_for(obj_name, 'Sun'), v_perihelion_km_s, q_osc * KM_PER_AU)}"
            f"{nongrav_note}"
        )
    # ---- Convert to Cartesian in perifocal frame -----------------------------
    x_orbit = r_full * np.cos(theta_full)
    y_orbit = r_full * np.sin(theta_full)
    z_orbit = np.zeros_like(theta_full)
    # ---- Standard Keplerian rotation sequence --------------------------------
    i_rad     = np.radians(i_osc)
    omega_rad = np.radians(omega_osc)
    Omega_rad = np.radians(Omega_osc)
    x_t, y_t, z_t = rotate_points(x_orbit, y_orbit, z_orbit, omega_rad, 'z')
    x_t, y_t, z_t = rotate_points(x_t, y_t, z_t, i_rad, 'x')
    x_final, y_final, z_final = rotate_points(x_t, y_t, z_t, Omega_rad, 'z')
    # ---- Hover text ----------------------------------------------------------
    pert_note = (
        "<br><br><i>Osculating orbit: instantaneous Keplerian fit<br>"
        f"at perihelion epoch ({epoch_osc}).<br>"
        f"Center: Sun<br>"
        "Near perihelion: closely overlaps actual trajectory.<br>"
        "Farther out: planetary gravity causes divergence.<br>"
        "Arc clipped to plotted view volume.</i>"
    )
    hover_text = (
        f"<b>{obj_name} Osculating Orbit ({orbit_type})</b><br>"
        f"Epoch: {epoch_osc}<br>"
        f"Center: Sun<br>"
        f"{type_detail}<br>"
        f"q = {_pa.orbit_au_text(_pa.accuracy_for(obj_name, 'Sun'), q_osc)}<br>"
        f"q = {_pa.orbit_km_text(_pa.accuracy_for(obj_name, 'Sun'), q_osc * KM_PER_AU)} (perihelion distance)<br>"
        f"i = {_pa.as_given(i_osc)} deg"
        # FIXED (L-401, after build 2's look): the distances above are
        # printed by the digits rule, so the hover says which figure they
        # are rounded to, as every other marker's does. Since 2026-11-29,
        # 15:14 they are a Keplerian orbit's ends: three figures, with the
        # markers' sentence (L-560).
        f"{_orbit_tail(_pa.accuracy_for(obj_name, 'Sun'), q_osc)}"
        f"{pert_note}"
    )
    orbit_label = f"{obj_name} Perihelion Osc. Orbit (Epoch: {epoch_osc})"
    color = 'white'  # reference-curve color; one place to restyle line + marker
    # White, dot style -- reference curve distinct from actual trajectory
    fig.add_trace(
        go.Scatter3d(
            x=x_final,
            y=y_final,
            z=z_final,
            mode='lines',
        #    line=dict(color=color, width=2, dash='dot'),
            line=dict(color=color, width=2),
            name=orbit_label,
            legendgroup=orbit_label,
            hoverinfo='skip',
            showlegend=True,
        )
    )
    # Info marker near perihelion (Option B: outbound, ~1.5x perihelion distance)
    # Place the marker near (not on) perihelion: first outbound point
    # where r >= 1.5*q. Outbound = increasing index from perihelion
    # (argmin r). If the view clips before 1.5*q, use the outermost point.
    # 1.5q chosen (Mode 5, May 29) to stay in the interesting near-perihelion
    # segment while sitting clearly off perihelion.
    peri_idx = int(np.argmin(r_full))
    _hits = np.nonzero(r_full[peri_idx:] >= 1.5 * q_osc)[0]
    info_idx = peri_idx + int(_hits[0]) if len(_hits) > 0 else len(x_final) - 1
    info_idx = min(info_idx, len(x_final) - 1)
    fig.add_trace(go.Scatter3d(
        x=[x_final[info_idx]], y=[y_final[info_idx]], z=[z_final[info_idx]],
        mode='markers',
        marker=dict(size=8, color=color, opacity=0.9,
                    symbol='cross', line=dict(color='white', width=1)),
        name='',
        legendgroup=orbit_label,
        text=[hover_text],
        customdata=[orbit_label],
        hovertemplate='%{text}<extra></extra>',
        showlegend=False
    ))
    print(f"[PeriOsc] Added {orbit_type.lower()} perihelion osculating orbit for {obj_name}: "
          f"e={e_osc:.4f}, q={q_osc:.9f} AU ({q_osc * KM_PER_AU:,.1f} km)",
          flush=True)
    return fig