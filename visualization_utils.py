"""
visualization_utils.py - Shared Plotly utilities for orrery and star visualizations.

Interactive figure controls used by both plot_objects and animate_objects:
hover toggle buttons, camera center/look-at/fly-to buttons, and the
format_detailed_hover_text() builder for orrery object hover strings.
Also contains _calculate_grid_dtick() for scale-aware axis tick spacing.

Key functions:
    format_detailed_hover_text() - Full hover string for orrery objects
    add_hover_toggle_buttons() - Show/hide hover text toggle
    add_fly_to_object_buttons() - Camera fly-to dropdown
    _calculate_grid_dtick() - Auto-dtick from axis span
    build_scene() - Full 3D scene dict (axes + aspectmode + camera + domain)

Module updated: April 2026 with Anthropic's Claude Opus 4.6
Module updated: June 2026 with Anthropic's Claude Opus 4.8. Added
    build_scene/build_scene_axes/build_scene_axis -- single source of truth
    for the static and animation main scene dicts (item 19.3 Phase 1);
    Phase 2 adds auto_dtick + autorange suppression for close-approach grids.
Module updated: October 11, 2026 with Anthropic's Claude Opus 5.5 (L-431,
    build 1: the hover's orbital period is the one fetched from JPL and
    saved with the elements, around the centre it is steadiest about, to
    the digits its errors earn; the typed table only when nothing was
    fetched, and the hover then says it is typed. orbital_period.py.)
Module updated: October 12, 2026 with Anthropic's Claude Opus 5.5 (L-401,
    build 1: the hover's distances and speeds are printed to the digits
    JPL's errors earn -- a planet's published row, a small body's own 2xr
    uncertainty, or whole kilometers with a sentence where JPL states
    none -- each unit by its own Report test, one light-time line, the
    surface line only where the centre has a solid surface, plain numbers.
    position_accuracy.py works out the error and the lines.)
Module updated: November 29, 2026 with Anthropic's Claude Opus 5.5 (L-560,
    the rule's build: the hover's distance and speed lines now print by the
    rule "a digit is earned", in millions of kilometres with au beside; this
    file's only change is the comment that says so.)
Module updated: December 1, 2026 with Anthropic's Claude Opus 5.5 (L-536,
    the time once around: the body hover asks for its period with
    for_printing, so the Moon seen from the Earth-Moon centre of mass
    prints its measured period around Earth, not the typed table.)
Module updated: December 22, 2026 with Anthropic's Claude Opus 5.6 (L-596:
    a body whose words were laid out to a width of their own, the Pluto
    system, is wrapped at that width, 'mission_info_width'; every other
    body's words are wrapped at 80, as before.)
Module updated: January 1, 2027 with Anthropic's Claude Opus 5.6 (L-603:
    a body marked 'words_first' prints its words at the top of its hover, one
    sentence to a bullet, and "Horizons: <id>" last; no other hover changes.)

Role: rendering
Domain: stars
"""

import plotly.graph_objects as go
import numpy as np
from formatting_utils import format_maybe_float, format_km_float
from idealized_orbits import planetary_params
from celestial_coordinates import calculate_radec_for_position, format_radec_hover_component
from constants_new import KM_PER_AU

def add_hover_toggle_buttons(fig):     
    """
    Add hover text toggle buttons to any Plotly figure.
    
    Parameters:
        fig (plotly.graph_objects.Figure): The figure to add buttons to
        
    Returns:
        plotly.graph_objects.Figure: The modified figure with hover toggle buttons
        
    Note:
        Traces must include both 'text' (full hover info) and 'customdata' (minimal hover info)
        properties for the toggle to work correctly.
    """
    # Get existing updatemenus and convert to list
    updatemenus = list(fig.layout.updatemenus) if hasattr(fig.layout, 'updatemenus') and fig.layout.updatemenus is not None else []
    
    # Create hover text toggle buttons
    hover_buttons = dict(
        type="buttons",
        direction="right",
        x=0.2,
        y=0.2,
        buttons=[
            dict(
                label="Full Object Info",
                method="update",
        #        args=[{"hovertemplate": None}]
                args=[{"hovertemplate": "%{text}<extra></extra>"}]
                # Enhanced hover template with semi-transparent background
        #        args=[{"hovertemplate": "<div style='background-color:rgba(0,0,0,0); color:white; padding:10px; border-radius:5px;'>%{text}</div><extra></extra>"}]
            ),
            dict(
                label="Object Names Only",
                method="update",
                args=[{"hovertemplate": '%{customdata}<extra></extra>'}]
                # Enhanced hover template with semi-transparent background
        #        args=[{"hovertemplate": "<div style='background-color:rgba(0,0,0,0); color:white; padding:5px; border-radius:5px;'>%{text}</div><extra></extra>"}]
            ),
        ],
        font=dict(color='blue'),        # button parameters
        bgcolor='rgba(255,255,255,0.70)',
        bordercolor='white',
        borderwidth=1,
    )
    
    # Add hover buttons to updatemenus
    updatemenus.append(hover_buttons)
    
    # Update figure layout
    fig.update_layout(updatemenus=updatemenus)

    # Update default hovertemplate for all traces that aren't orbits
    for trace in fig.data:
        if trace.hoverinfo != 'skip':  # Skip orbit traces
            trace.hovertemplate = "%{text}<extra></extra>"  # Set default template
    
    return fig

def add_camera_center_button(fig, center_object_name='Sun'):
    """
    Add a button to move the camera to the center object.
    
    Places the camera AT the center object (like standing on it) looking outward,
    rather than looking AT the center from outside.
    
    Parameters:
        fig (plotly.graph_objects.Figure): The figure to add buttons to
        center_object_name (str): Name of the center object (default: 'Sun')
        
    Returns:
        plotly.graph_objects.Figure: The modified figure with camera center button
    """
    # Get existing updatemenus and convert to list
    existing_menus = list(fig.layout.updatemenus) if hasattr(fig.layout, 'updatemenus') and fig.layout.updatemenus is not None else []
    
    # Capture the CURRENT axis ranges from the figure to preserve them
    try:
        if hasattr(fig.layout, 'scene') and hasattr(fig.layout.scene, 'xaxis'):
            x_range = list(fig.layout.scene.xaxis.range)
            y_range = list(fig.layout.scene.yaxis.range)
            z_range = list(fig.layout.scene.zaxis.range)
            has_ranges = True
            print(f"[Camera Button] Preserving axis ranges: X={x_range}, Y={y_range}, Z={z_range}")
        else:
            has_ranges = False
            print(f"[Camera Button] Warning: Could not read axis ranges")
    except:
        has_ranges = False
        print(f"[Camera Button] Warning: Error reading axis ranges")
    
    # Build button args with camera AT the center looking along +X axis
    # Eye at origin (the center object), looking along +X axis
    # This puts you "at" the center object looking outward
    button_args = {
        "scene.camera": {
            "eye": {"x": 0.001, "y": 0, "z": 0},  # AT the center (tiny offset to avoid singularity)
            "center": {"x": 1, "y": 0, "z": 0},   # Looking along +X axis (toward RA=0deg)
            "up": {"x": 0, "y": 0, "z": 1}        # Z-axis is up
        }
    }
    
    # Add axis ranges if we successfully captured them
    if has_ranges:
        button_args["scene.xaxis.range"] = x_range
        button_args["scene.yaxis.range"] = y_range
        button_args["scene.zaxis.range"] = z_range
    
    # Create camera center button
    camera_button = dict(
        type="buttons",
        direction="left",
        x=0.05,
        y=1.0,
        buttons=[dict(
    #        label=f"Move Camera to {center_object_name} (Center) along the +X axis (Aries)",
            label=f"Center (Aries)",
            method="relayout",
            args=[button_args]
        )],
        bgcolor='rgba(255,255,255,0.50)',
        font=dict(color='blue'),
        bordercolor='white',
        borderwidth=1
    )
    
    # Add to existing menus
    existing_menus.append(camera_button)
    
    # Update figure layout
    fig.update_layout(updatemenus=existing_menus)
    
    return fig

def add_look_at_object_buttons(fig, positions, center_object_name='Sun', target_objects=None,
                               show_target_marker=True):
    """
    Add buttons to point camera from center toward specific target objects.
    
    Parameters:
        fig (plotly.graph_objects.Figure): The figure to add buttons to
        positions (dict): Dictionary mapping object names to their position data
                         Each position should have 'x', 'y', 'z' keys
        center_object_name (str): Name of the center object (default: 'Sun')
        target_objects (list): List of object names to create buttons for
                              If None, creates buttons for all major planets
        
    Returns:
        plotly.graph_objects.Figure: The modified figure with look-at buttons
    """
    # Get existing updatemenus and convert to list
    existing_menus = list(fig.layout.updatemenus) if hasattr(fig.layout, 'updatemenus') and fig.layout.updatemenus is not None else []
    
    # Capture the CURRENT axis ranges from the figure to preserve them
    try:
        if hasattr(fig.layout, 'scene') and hasattr(fig.layout.scene, 'xaxis'):
            x_range = list(fig.layout.scene.xaxis.range)
            y_range = list(fig.layout.scene.yaxis.range)
            z_range = list(fig.layout.scene.zaxis.range)
            has_ranges = True
        else:
            has_ranges = False
    except:
        has_ranges = False
    
    # Default target objects if none specified (major planets + some interesting objects)
    if target_objects is None:
#        target_objects = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 
#                         'Saturn', 'Uranus', 'Neptune', 'Pluto']
    # AFTER (auto-detect all objects):
        target_objects = [name for name in positions.keys() if name != center_object_name]
        print(f"[Camera Buttons] Auto-detected {len(target_objects)} target objects from positions")        

    
    # Get center position (default to origin if not in positions)
    center_pos = [0, 0, 0]
    if center_object_name in positions and positions[center_object_name] is not None:
        center_data = positions[center_object_name]
        if isinstance(center_data, dict) and 'x' in center_data:
            center_pos = [center_data['x'], center_data['y'], center_data['z']]
    
    # Create list of buttons
    buttons = []
    
    # First button: Look along +X axis (original behavior)
    button_args_x = {
        "scene.camera": {
            "eye": {"x": 0.001, "y": 0, "z": 0},
            "center": {"x": 1, "y": 0, "z": 0},
            "up": {"x": 0, "y": 0, "z": 1}
        }
    }
    if has_ranges:
        button_args_x["scene.xaxis.range"] = x_range
        button_args_x["scene.yaxis.range"] = y_range
        button_args_x["scene.zaxis.range"] = z_range
    
    buttons.append(dict(
        label=f"View +X axis (Aries) from {center_object_name}",
        method="relayout",
        args=[button_args_x]
    ))
    
    # Add buttons for each target object
    for target_name in target_objects:
        if target_name not in positions or positions[target_name] is None:
            continue
            
        target_data = positions[target_name]
        if not isinstance(target_data, dict) or 'x' not in target_data:
            continue
        
        target_pos = [target_data['x'], target_data['y'], target_data['z']]
        
        # Calculate direction vector from center to target
        direction = np.array(target_pos) - np.array(center_pos)
        distance = np.linalg.norm(direction)
        
        if distance < 1e-10:  # Too close, skip
            continue
        
        # Normalize the direction
        direction_norm = direction / distance
        
        # Place camera at center, looking toward target
        # Use a small offset to avoid singularity at origin
        camera_offset = 0.001
        
        # Camera position
        eye_pos = {
            'x': center_pos[0] + direction_norm[0] * camera_offset,
            'y': center_pos[1] + direction_norm[1] * camera_offset,
            'z': center_pos[2] + direction_norm[2] * camera_offset
        }
        
        # Look at the target position
        center_look = {
            'x': target_pos[0],
            'y': target_pos[1],
            'z': target_pos[2]
        }
        
        button_args = {
            "scene.camera": {
                "eye": eye_pos,
                "center": center_look,
                "up": {"x": 0, "y": 0, "z": 1}
            }
        }
        
        if has_ranges:
            button_args["scene.xaxis.range"] = x_range
            button_args["scene.yaxis.range"] = y_range
            button_args["scene.zaxis.range"] = z_range
        
        buttons.append(dict(
            label=f"View {target_name} from {center_object_name}",
            method="relayout",
            args=[button_args]
        ))
    
    # Create dropdown menu with all buttons
    if buttons:
        camera_dropdown = dict(
            type="dropdown",
            direction="down",
            x=0.02,
            y=1.0,
            xanchor="left",
            yanchor="top",
            buttons=buttons,
            bgcolor='rgba(255,255,255,0.70)',
            font=dict(color='blue'),
            bordercolor='white',
            borderwidth=1,
            pad=dict(t=0, b=0)
        )
        
        # Add to existing menus
        existing_menus.append(camera_dropdown)
        
        # Update figure layout
        fig.update_layout(updatemenus=existing_menus)
        
        # Add target marker annotation at screen center.
        # (Phase 4) This reticle is a hand-aligned screen-space '<>' at a
        # fixed paper coordinate -- it marks roughly where the center object
        # appears, not the data center, so it was never pixel-exact. At a
        # tiny camera-tracking scale (one body filling the view) that
        # eyeball error becomes visible and there is nothing to disambiguate,
        # so the caller suppresses it under tracking.
        if show_target_marker:
            fig.add_annotation(
                dict(       # target marker
                    x=0.6,
                    y=0.5085,
                    text='<span style="vertical-align:1em;"><></span>',
                    showarrow=False,
                    xref='paper',
                    yref='paper',
                    font=dict(size=60, color='rgba(0, 255, 255, 0.5)')  # Semi-transparent cyan
                )
            )

        print(f"[Camera Buttons] Added dropdown with {len(buttons)} view options")
    
    return fig


def _calculate_grid_dtick(axis_span):
    """
    Calculate an appropriate grid tick spacing for a given axis span.
    
    Aims for ~5-8 gridlines across the view, using clean round numbers.
    Works across scales from AU (full solar system) down to fractions
    of AU (comet close-ups where 0.001 AU ~ 150,000 km).
    
    Parameters:
        axis_span (float): Total width of the axis range in AU
        
    Returns:
        float: Appropriate dtick value in AU
    """
    import math
    
    if axis_span <= 0:
        return 1.0
    
    # Target ~6 gridlines across the span
    raw_tick = axis_span / 6.0
    
    # Round to a clean number: 1, 2, 5 x 10^n
    exponent = math.floor(math.log10(raw_tick))
    mantissa = raw_tick / (10 ** exponent)
    
    if mantissa < 1.5:
        clean_mantissa = 1.0
    elif mantissa < 3.5:
        clean_mantissa = 2.0
    elif mantissa < 7.5:
        clean_mantissa = 5.0
    else:
        clean_mantissa = 10.0
    
    return clean_mantissa * (10 ** exponent)


def build_scene_axis(axis_range, axis_title, dtick=None, autorange=None,
                     show_grid=True, show_background=True):
    """
    Build one 3D scene axis dict (x, y, or z) for an orrery plot.

    Reproduces the orrery's standard dark-theme axis: black backplane,
    gray gridlines, range pinned to the supplied data extent. dtick and
    autorange are emitted ONLY when explicitly supplied, so the default
    call is byte-identical to the legacy inline axis dict (no dtick key,
    no autorange key). Close-approach callers pass an explicit dtick
    (from _calculate_grid_dtick) plus autorange=False to make the
    AU-scale grid readable -- the same discipline the camera-tracking
    (_track_axis) path already uses.

    Parameters:
        axis_range (list): [min, max] range for the axis, in AU.
        axis_title (str): Axis title, e.g. 'X (AU)'.
        dtick (float, optional): Grid tick spacing in AU. Omitted from
            the output when None (Plotly auto-ticks).
        autorange (bool, optional): Emitted only when not None. Pass
            False to pin the explicit range against Plotly auto-fit.
        show_grid (bool): showgrid -- show gridlines.
        show_background (bool): showbackground -- show the axis backplane.

    Returns:
        dict: A Plotly scene-axis spec.
    """
    axis = dict(
        title=axis_title,
        range=axis_range,
        backgroundcolor='black',
        gridcolor='gray',
        showbackground=show_background,
        showgrid=show_grid,
    )
    if autorange is not None:
        axis['autorange'] = autorange
    if dtick is not None:
        axis['dtick'] = dtick
    return axis


def build_scene_axes(axis_range, dtick=None, autorange=None,
                     show_grid=True, show_background=True):
    """
    Build the x/y/z axis dicts for a 3D orrery scene.

    All three axes share the same range, styling, and (when supplied)
    dtick/autorange. See build_scene_axis for parameter semantics.

    Returns:
        dict: {'xaxis': ..., 'yaxis': ..., 'zaxis': ...}
    """
    return dict(
        xaxis=build_scene_axis(axis_range, 'X (AU)', dtick, autorange,
                               show_grid, show_background),
        yaxis=build_scene_axis(axis_range, 'Y (AU)', dtick, autorange,
                               show_grid, show_background),
        zaxis=build_scene_axis(axis_range, 'Z (AU)', dtick, autorange,
                               show_grid, show_background),
    )


def build_scene(axis_range, camera, domain, dtick=None, autorange=None,
                auto_dtick=False, aspectmode='cube', show_grid=True,
                show_background=True):
    """
    Build the full 3D scene dict for an orrery plot: x/y/z axes plus
    aspectmode, camera, and domain.

    Single source of truth for the static (plot_objects) and animation
    (animate_objects) main scene specs, which were previously duplicated
    inline and byte-identical. The layout envelope (title / legend /
    annotations / margin / paper_bgcolor) stays at the call site -- only
    the scene dict is built here.

    The default call reproduces the legacy inline scene exactly (no dtick,
    no autorange key). Close-approach readability (item 19.3 Phase 2) is two
    flags: auto_dtick=True (derives dtick from the range span via the shared
    _calculate_grid_dtick) and autorange=False (pins the range and suppresses
    Plotly per-frame autorange during animation).

    Parameters:
        axis_range (list): [min, max] applied to all three axes, in AU.
        camera (dict): Plotly scene camera, e.g. get_default_camera().
        domain (dict): Scene domain, e.g. dict(x=[0.2, 1.0], y=[0.0, 1.0]).
        dtick (float, optional): Grid tick spacing in AU (all axes). An
            explicit value overrides auto_dtick.
        autorange (bool, optional): Emitted only when not None. Pass False
            with an explicit range to pin it and suppress per-frame autorange.
        auto_dtick (bool): When True, dtick is None, and axis_range is not
            None, derive dtick from the range span via _calculate_grid_dtick.
        aspectmode (str): Plotly aspectmode, default 'cube'.
        show_grid (bool): showgrid on all axes.
        show_background (bool): showbackground on all axes.

    Returns:
        dict: A Plotly scene spec, drop-in for fig.update_layout(scene=...).
    """
    # Auto-dtick (item 19.3 Phase 2): derive readable tick spacing from the
    # final range span via the shared _calculate_grid_dtick, so close-approach
    # cubes do not fall back to AU-scale gridlines. An explicit dtick wins.
    # dtick and autorange are meaningful only with an explicit range; with
    # axis_range=None we emit neither and let Plotly auto-fit (pinning a
    # range that is not there would fight the auto-fit).
    if axis_range is None:
        dtick = None
        autorange = None
    elif dtick is None and auto_dtick:
        dtick = _calculate_grid_dtick(axis_range[1] - axis_range[0])
    scene = build_scene_axes(axis_range, dtick, autorange,
                             show_grid, show_background)
    scene['aspectmode'] = aspectmode
    scene['camera'] = camera
    scene['domain'] = domain
    return scene


def add_fly_to_object_buttons(fig, positions, center_object_name='Sun', target_objects=None, 
                               fly_distance=0.1, distance_scale_factor=0.05,
                               target_extents=None):
    """
    Add buttons to fly the camera TO specific target objects, keeping focus on the object.
    
    Unlike add_look_at_object_buttons (which views FROM center TOWARD target),
    this places the camera NEAR the target looking AT the target.
    
    Parameters:
        fig (plotly.graph_objects.Figure): The figure to add buttons to
        positions (dict): Dictionary mapping object names to their position data
                         Each position should have 'x', 'y', 'z' keys
        center_object_name (str): Name of the center object (default: 'Sun')
        target_objects (list): List of object names to create buttons for
                              If None, creates buttons for all objects in positions
        fly_distance (float): Base distance from object for camera (AU), default 0.1
        distance_scale_factor (float): Scale factor for distance-based offset, default 0.05
                                       Camera distance = fly_distance + (object_distance * scale_factor)
        
    Returns:
        plotly.graph_objects.Figure: The modified figure with fly-to buttons
    """
    # Get existing updatemenus and convert to list
    existing_menus = list(fig.layout.updatemenus) if hasattr(fig.layout, 'updatemenus') and fig.layout.updatemenus is not None else []
    
    # Default target objects if none specified
    if target_objects is None:
        target_objects = [name for name in positions.keys() if name != center_object_name]
        print(f"[Fly To Buttons] Auto-detected {len(target_objects)} target objects from positions")
    
    # Get center position (default to origin if not in positions)
    center_pos = np.array([0.0, 0.0, 0.0])
    if center_object_name in positions and positions[center_object_name] is not None:
        center_data = positions[center_object_name]
        if isinstance(center_data, dict) and 'x' in center_data:
            center_pos = np.array([center_data['x'], center_data['y'], center_data['z']])
    
    # Create list of buttons
    buttons = []
        
    # Capture original axis ranges for "Full View" button
    try:
        orig_x_range = list(fig.layout.scene.xaxis.range) if fig.layout.scene.xaxis.range else None
        orig_y_range = list(fig.layout.scene.yaxis.range) if fig.layout.scene.yaxis.range else None
        orig_z_range = list(fig.layout.scene.zaxis.range) if fig.layout.scene.zaxis.range else None
    except:
        orig_x_range = orig_y_range = orig_z_range = None
    
    # Add "Full View" button first if we have original ranges
    if orig_x_range and orig_y_range and orig_z_range:
        # Calculate original dtick from full axis range
        orig_span = orig_x_range[1] - orig_x_range[0]
        orig_dtick = _calculate_grid_dtick(orig_span)
        
        buttons.append(dict(
            label="Return to Full View",
            method="relayout",
            args=[{
                "scene.camera": {
                    "eye": {"x": 1.5, "y": 1.5, "z": 1.2},
                    "center": {"x": 0, "y": 0, "z": 0},
                    "up": {"x": 0, "y": 0, "z": 1}
                },
                "scene.xaxis.range": orig_x_range,
                "scene.yaxis.range": orig_y_range,
                "scene.zaxis.range": orig_z_range,
                "scene.xaxis.dtick": orig_dtick,
                "scene.yaxis.dtick": orig_dtick,
                "scene.zaxis.dtick": orig_dtick,
                "scene.xaxis.title": "X (AU)",
                "scene.yaxis.title": "Y (AU)",
                "scene.zaxis.title": "Z (AU)",
                "scene.aspectmode": "cube",
                "scene.aspectratio": {"x": 1, "y": 1, "z": 1}
            }]
        ))
    
    # Add buttons for each target object
    for target_name in target_objects:
        if target_name not in positions or positions[target_name] is None:
            continue
            
        target_data = positions[target_name]
        if not isinstance(target_data, dict) or 'x' not in target_data:
            continue
        
        target_pos = np.array([target_data['x'], target_data['y'], target_data['z']])
        
        # Calculate direction vector from target to center (camera will be on this side)
        direction_to_center = center_pos - target_pos
        distance_from_center = np.linalg.norm(direction_to_center)
        
        if distance_from_center < 1e-10:  # Target is at center, skip
            continue
        
        # Normalize the direction
        direction_norm = direction_to_center / distance_from_center
        
        # Calculate camera offset distance (closer for nearby objects, slightly further for distant)
        # (Phase 4 render-gate, Tony's call) When the caller supplies a
        # measured element extent for this target (magnetosphere, sodium
        # tail, belts), size the window to the LARGEST active element --
        # 1.2x margin, small absolute floor -- so the body and its shells
        # are framed, not a sub-pixel speck in an orbital-distance box.
        # Falls back to the orbital-distance formula when no extent is known.
        _tgt_ext = None
        if target_extents:
            _tgt_ext = target_extents.get(target_name)
        if _tgt_ext and _tgt_ext > 0:
            view_radius = max(_tgt_ext * 1.2, 0.0005)
        else:
            view_radius = fly_distance + (distance_from_center * distance_scale_factor)

        # Zoom axis ranges to target area
        new_x_range = [float(target_pos[0]) - view_radius, float(target_pos[0]) + view_radius]
        new_y_range = [float(target_pos[1]) - view_radius, float(target_pos[1]) + view_radius]
        new_z_range = [float(target_pos[2]) - view_radius, float(target_pos[2]) + view_radius]
        
        # Adaptive grid: pick dtick so ~5-8 gridlines appear across the view
        zoom_dtick = _calculate_grid_dtick(view_radius * 2)
        
        # Format tick labels: show km equivalent when zoomed in close
        # At small scales (< 0.1 AU), AU values like 1.357 are hard to interpret
        zoom_dtick_km = zoom_dtick * KM_PER_AU
        if zoom_dtick < 0.01:
            # Very close: show grid spacing in km in axis title
            axis_title_suffix = f" (grid: {zoom_dtick_km:,.0f} km)"
        elif zoom_dtick < 0.1:
            axis_title_suffix = f" (grid: {zoom_dtick_km/1e6:.1f}M km)"
        else:
            axis_title_suffix = ""
        
        button_args = {
            "scene.camera": {
                "eye": {"x": 1.5, "y": 1.5, "z": 1.2},
                "center": {"x": 0, "y": 0, "z": 0},
                "up": {"x": 0, "y": 0, "z": 1}
            },
            "scene.xaxis.range": new_x_range,
            "scene.yaxis.range": new_y_range,
            "scene.zaxis.range": new_z_range,
            "scene.xaxis.dtick": zoom_dtick,
            "scene.yaxis.dtick": zoom_dtick,
            "scene.zaxis.dtick": zoom_dtick,
            "scene.xaxis.title": f"X (AU){axis_title_suffix}",
            "scene.yaxis.title": f"Y (AU){axis_title_suffix}",
            "scene.zaxis.title": f"Z (AU){axis_title_suffix}",
            "scene.aspectmode": "cube",
            "scene.aspectratio": {"x": 1, "y": 1, "z": 1}            
        }
        
        # Format distance for label
        if distance_from_center < 0.01:
            dist_str = f"{distance_from_center*KM_PER_AU:.0f} km"  # Convert AU to km
        elif distance_from_center < 1:
            dist_str = f"{distance_from_center:.3f} AU"
        else:
            dist_str = f"{distance_from_center:.2f} AU"
        
        buttons.append(dict(
            label=f"Fly to {target_name} ({dist_str})",
            method="relayout",
            args=[button_args]
        ))
    
    # Sort buttons by distance for easier navigation
    def extract_distance(button):
        label = button['label']
        if "Full View" in label:
            return -1  # Keep Full View first
        try:
            # Extract the part in parentheses
            dist_part = label.split('(')[1].split(')')[0]
            if 'km' in dist_part:
                return float(dist_part.replace(' km', '').replace(',', '')) / KM_PER_AU
            else:
                return float(dist_part.replace(' AU', ''))
        except:
            return float('inf')
    
    buttons.sort(key=extract_distance)
    
    # Create dropdown menu with all buttons
    if buttons:
        fly_to_dropdown = dict(
            type="dropdown",
            direction="down",
            x=0.02,
            y=0.92,  # Position below the "View from" dropdown
            xanchor="left",
            yanchor="top",
            buttons=buttons,
            bgcolor='rgba(255,255,200,0.85)',  # Slightly yellow to distinguish from View dropdown
            font=dict(color='darkgreen'),
            bordercolor='green',
            borderwidth=1,
            pad=dict(t=0, b=0)
        )
        
        # Add to existing menus
        existing_menus.append(fly_to_dropdown)
        
        # Update figure layout
        fig.update_layout(updatemenus=existing_menus)
        
        print(f"[Fly To Buttons] Added dropdown with {len(buttons)} fly-to options")
    
    return fig


def format_hover_text(obj_data, name, is_solar_system=False):
    """
    Format hover text consistently for different types of objects.
    
    Parameters:
        obj_data (dict): Object data containing position and other properties
        name (str): Name of the object
        is_solar_system (bool): Whether this is a solar system object
        
    Returns:
        tuple: (full_hover_text, minimal_hover_text)
    """
    minimal_hover_text = f"<b>{name}</b>"
    
    if is_solar_system:
        # Format values with proper handling of non-numeric values
        range_str = f"{obj_data.get('range', 'N/A'):.5f}" if isinstance(obj_data.get('range'), (int, float)) else 'N/A'
        dist_lm_str = f"{obj_data.get('distance_lm', 'N/A'):.5f}" if isinstance(obj_data.get('distance_lm'), (int, float)) else 'N/A'
        dist_lh_str = f"{obj_data.get('distance_lh', 'N/A'):.5f}" if isinstance(obj_data.get('distance_lh'), (int, float)) else 'N/A'
        vel_str = f"{obj_data.get('velocity', 'N/A'):.5f}" if isinstance(obj_data.get('velocity'), (int, float)) else 'N/A'
        
        # Build hover text
        full_hover_text = (
            f"<b>{name}</b><br><br>"
            f"Distance from Center: {range_str} AU<br>"
            f"Distance: {dist_lm_str} light-minutes<br>"
            f"Distance: {dist_lh_str} light-hours<br>"
            f"Velocity: {vel_str} AU/day<br>"
            f"Orbital Period: {obj_data.get('orbital_period', 'N/A')} Earth years"
        )
        
        if obj_data.get('mission_info'):
            full_hover_text += f"<br>{obj_data['mission_info']}"
    else:
        # Format for stellar objects with proper handling of non-numeric values
        dist_pc = obj_data.get('Distance_pc', 'N/A')
        dist_ly = obj_data.get('Distance_ly', 'N/A')
        temp = obj_data.get('Temperature', 'N/A')
        lum = obj_data.get('Luminosity', 'N/A')
        app_mag = obj_data.get('Apparent_Magnitude', 'N/A')
        
        dist_pc_str = f"{dist_pc:.2f}" if isinstance(dist_pc, (int, float)) else 'N/A'
        dist_ly_str = f"{dist_ly:.2f}" if isinstance(dist_ly, (int, float)) else 'N/A'
        temp_str = f"{temp:.0f}" if isinstance(temp, (int, float)) else 'N/A'
        lum_str = f"{lum:.6f}" if isinstance(lum, (int, float)) else 'N/A'
        app_mag_str = f"{app_mag:.2f}" if isinstance(app_mag, (int, float)) else 'N/A'
        
        full_hover_text = (
            f"<b>{name}</b><br><br>"
            f"Distance: {dist_pc_str} pc ({dist_ly_str} ly)<br>"
            f"Temperature: {temp_str} K<br>"
            f"Luminosity: {lum_str} Lsun<br>"
            f"Apparent Magnitude: {app_mag_str}<br>"
            f"Spectral Type: {obj_data.get('Spectral_Type', 'Unknown')}<br>"
            f"Source Catalog: {obj_data.get('Source_Catalog', 'Unknown')}"
        )
    
    return full_hover_text, minimal_hover_text

def format_detailed_hover_text(obj_data, obj_name, center_object_name, objects, planetary_params, parent_planets, CENTER_BODY_RADII, 
                               KM_PER_AU, LIGHT_MINUTES_PER_AU, KNOWN_ORBITAL_PERIODS):
    """
    Generate detailed hover text for celestial objects with comprehensive information.
    
    Parameters:
        obj_data (dict): Object position data
        obj_name (str): Name of the celestial object
        center_object_name (str): Name of the center body
        objects (list): List of all celestial objects
        planetary_params (dict): Dictionary of planetary parameters
        parent_planets (dict): Dictionary mapping planets to their satellites
        CENTER_BODY_RADII (dict): Dictionary of body radii in km
        KM_PER_AU (float): Conversion factor from AU to km
        LIGHT_MINUTES_PER_AU (float): Conversion factor from AU to light-minutes
        KNOWN_ORBITAL_PERIODS (dict): Dictionary of known orbital periods
        
    Returns:
        tuple: (full_hover_text, minimal_hover_text, satellite_note)
    """
    # Distance and speed, printed with the figures their errors earn
    # (L-401; L-560, "a digit is earned"; position_accuracy.py). What the
    # figures rest on is worked out once for this body, this centre and
    # this date -- a source's error, four figures on the fallback, or no
    # distance where JPL's figure was not fetched -- and both units carry
    # one count.
    from position_accuracy import resolve_accuracy, distance_speed_lines
    distance_from_origin = np.sqrt(obj_data['x']**2 + obj_data['y']**2 + obj_data['z']**2)
    _accuracy = resolve_accuracy(obj_name, center_object_name, obj_data,
                                 objects, parent_planets)
    _velocity = obj_data.get('velocity', 'N/A')
    _dist_lines = distance_speed_lines(
        _accuracy, float(distance_from_origin),
        _velocity if isinstance(_velocity, (int, float)) else None,
        center_object_name, CENTER_BODY_RADII.get(center_object_name))
    distance_block = '<br>'.join(_dist_lines) + '<br>'
    
    # Check if this is a planetary satellite
    is_satellite = False
    planet = None
    for p, satellites in parent_planets.items():
        if obj_name in satellites:
            is_satellite = True
            planet = p
            break
    
    # Get orbital period information
#    calculated_period = "N/A"
    known_period = "N/A"
    
    # Calculate orbital period for non-satellites
#    if not is_satellite and obj_name in planetary_params:
#        a = planetary_params[obj_name]['a']  # Semi-major axis in AU
            
#       if a > 0:
#            orbital_period_years = np.sqrt(a ** 3)
#            calculated_period = {
#                'years': orbital_period_years,
#                'days': orbital_period_years * 365.25
#            }  # OK: Correct indentation - closes the dict properly

    
    # Format calculated period
#    if isinstance(calculated_period, dict):
#        calc_years = calculated_period.get('years')
#        calc_days = calculated_period.get('days')
#        calculated_period_str = f"{calc_years:.4f} Earth years ({calc_days:.2f} days)"
#    else:
#        calculated_period_str = str(calculated_period)
    
    # Get known orbital period if available
#    if obj_name in KNOWN_ORBITAL_PERIODS:
#        known_value = KNOWN_ORBITAL_PERIODS[obj_name]
        
#        if known_value is None:
            # Handle hyperbolic/parabolic objects
#            known_period = "N/A (hyperbolic/parabolic orbit)"
#        else:
#            known_period = {
#                'days': known_value,
#                'years': known_value / 365.25
#            }
    
    # The orbital period to show (L-431, build 1). A period fetched from JPL
    # Horizons and saved with the elements in the orbit cache comes first,
    # around the centre it is steadiest about, to the digits the larger of
    # its errors earns; the typed table KNOWN_ORBITAL_PERIODS only when
    # nothing was fetched, and the hover then says so (orbital_period.py).
    # Context-aware: Pluto viewed from the Pluto-Charon Barycenter keeps its
    # old typed value, 6.387 days, as its typed fallback in that view.
    from orbital_period import resolve_display_period, period_hover_lines
    _typed_override = None
    if obj_name == 'Pluto' and center_object_name == 'Pluto-Charon Barycenter':
        _typed_override = 6.387  # typed: Pluto around the barycenter, as Charon
    _resolved_period = resolve_display_period(
        obj_name, center_object_name=center_object_name,
        parent_name=planet if is_satellite else None,
        typed_table=KNOWN_ORBITAL_PERIODS, typed_override=_typed_override,
        for_printing=True)   # L-536: a view whose period is another centre's
    known_period_str = period_hover_lines(_resolved_period)
    
    # Find the object's info in the objects list
    obj_info = next((o for o in objects if o['name'] == obj_name), None)
    mission_info = obj_info.get('mission_info', '') if obj_info else ''
    wrap_at = obj_info.get('mission_info_width', 80) if obj_info else 80

    # L-603: an entry marked 'words_first' prints its words at the top, one
    # sentence to a bullet, then everything else in its order, and its
    # "Horizons: <id>" last, where the words stand for every other body.
    words_top = ''
    if mission_info and obj_info.get('words_first'):
        from celestial_objects import words_first_box
        bullets, mission_info = words_first_box(mission_info)
        words_top = bullets.replace('\n', '<br>') + '<br><br>'
    
    # ===== NEW: Calculate RA/Dec for full hover text =====
    radec_component = format_radec_hover_component(obj_data, obj_name, compact=False)    
        
    # Position timestamp -- every marker should show its datetime
    position_date_str = ""
    pos_date = obj_data.get('position_date')
    if pos_date is not None:
        try:
            if hasattr(pos_date, 'strftime'):
                position_date_str = f"Position at: {pos_date.strftime('%Y-%m-%d %H:%M:%S')} UTC<br>"
            else:
                position_date_str = f"Position at: {pos_date}<br>"
        except Exception:
            pass

    # Now build the hover text
    if radec_component:
            # If we have RA/Dec, include it
        full_hover_text = (
            f"<b>{obj_name}</b><br>"  # <- Note: Changed from "<br><br>" to "<br>"
            f"{words_top}"
            f"{position_date_str}"  # <- NEW LINE: Position timestamp
            f"{radec_component}<br><br>"  # <- NEW LINE: RA/Dec info
            f"{distance_block}"
        )
    
    else:
        # If no RA/Dec available, keep original format
        full_hover_text = (
            f"<b>{obj_name}</b><br>{words_top or '<br>'}"
            f"{position_date_str}<br>"  # <- NEW LINE: Position timestamp
            f"{distance_block}"
        )
    
    # Add orbital period information (L-431: fetched first, typed last and marked)
    full_hover_text += known_period_str
    
    # Add derivation note for Orcus when derived from Vanth
    if obj_data.get('derived_from_vanth'):
        full_hover_text += (
            f"<br><br><b>Position: Derived from Vanth</b><br>"
            f"JPL cannot query Orcus (920090482) at barycenter.<br>"
            f"Derived: Orcus pos = -Vanth pos x 0.16 (mass ratio)<br>"
            f"Data: JPL Horizons ID 120090482"
        )

    # Add mission_info if it exists
#    if mission_info:
#        full_hover_text += f"<br>{mission_info}"

    # Add mission_info if it exists
    if mission_info:
        # Convert \n to <br> for HTML hover text, and auto-wrap long lines
        info_html = mission_info.replace('\n', '<br>')
        # Word-wrap lines longer than 80 characters, or than the width the
        # words were laid out at (celestial_objects.body_box, L-596)
        wrapped_lines = []
        for line in info_html.split('<br>'):
            while len(line) > wrap_at:
                # Find last space before the width
                break_at = line.rfind(' ', 0, wrap_at)
                if break_at <= 0:
                    break_at = wrap_at
                wrapped_lines.append(line[:break_at])
                line = line[break_at:].lstrip()
            wrapped_lines.append(line)
        full_hover_text += f"<br>{'<br>'.join(wrapped_lines)}"        
    
    # Determine if this is a satellite of the center object specifically
    satellite_note = ""
    if is_satellite and planet == center_object_name:
        satellite_note = f"<br>Moon of {center_object_name}"
    

    # ===== NEW: Calculate RA/Dec for minimal hover text =====
    radec_compact = format_radec_hover_component(obj_data, obj_name, compact=True)

    minimal_hover_text = f"<b>{obj_name}</b>"
    if radec_compact:
        minimal_hover_text += f"<br>{radec_compact}"  # <- NEW LINE   
    
    return full_hover_text, minimal_hover_text, satellite_note

def update_figure_frames(fig, include_hover_toggle=True):
    """
    Update figure frames to maintain hover text toggle functionality in animations.
    
    Parameters:
        fig (plotly.graph_objects.Figure): The figure containing frames
        include_hover_toggle (bool): Whether to include hover toggle buttons
    
    Returns:
        plotly.graph_objects.Figure: The updated figure
    """
    if not hasattr(fig, 'frames') or not fig.frames:
        return fig
        
    # Add hover toggle buttons if requested
    if include_hover_toggle:
        fig = add_hover_toggle_buttons(fig)
    
    # Ensure frames maintain hover text format
    for frame in fig.frames:
        for trace in frame.data:
            if hasattr(trace, 'hovertemplate'):
                trace.hovertemplate = '%{text}<extra></extra>'
    
    return fig
