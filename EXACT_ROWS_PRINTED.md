<!-- Doc-Kind: generated | Which exact rows of constants_new.py a display prints, and where, in the orrery and the gallery; rebuilt by exact_rows_report.py. Do not hand-edit. -->
# Exact Rows Printed

Rebuilt by `exact_rows_report.py` on every orrery maintenance run. An exact row is one whose `# Figures:` line begins `exact`: a definition or a stated rule, not a measurement. provenance-discipline Rule 7 says a display prints such a row by a print count the row states, never by a width chosen where it is printed. This report lists every place a display prints one, with the code on that line, so the width it uses can be read.

## Summary

- 67 exact rows in `constants_new.py`.
- 15 printed by at least one display: `SUN_RADIUS_KM`, `EARTH_LEO_UPPER_ALTITUDE_KM`, `EARTH_VAN_ALLEN_OUTER_RADII`, `EARTH_SOLAR_WIND_PRESSURE_NPA`, `EARTH_SOLAR_WIND_BZ_NT`, `EARTH_MAGNETOPAUSE_CUT_ANGLE_DEG`, `EARTH_BOW_SHOCK_CUT_ANGLE_DEG`, `INNER_CORONA_RADII`, `HELMET_CUSP_RADII`, `INNER_LIMIT_OORT_CLOUD_AU`, `OUTER_OORT_CLOUD_AU`, `EARTH_NEOPROTEROZOIC_START_GYR`, `SUN_EFFECTIVE_TEMPERATURE_K`, `GIANT_RADIUS_LEVEL_BAR`, `GIANT_OCCULTATION_LEVEL_MBAR`.
- 55 printing lines: 40 in the orrery, 15 in the gallery.
- Gallery pointers to exact rows with no PRINTS entry (NOT FOLLOWED): 12: `SUN_RADIUS_KM` at `/objects/0/features/sun_structures/photosphere/nominal_radius_km`, `SUN_EFFECTIVE_TEMPERATURE_K` at `/objects/0/features/sun_structures/photosphere/effective_temperature_k`, `EARTH_NEOPROTEROZOIC_START_GYR` at `/objects/1/features/earth_interior/crust/neoproterozoic_start_gyr`, `GIANT_RADIUS_LEVEL_BAR` at `/objects/2/features/interior/one_bar_level/giant_radius_level_bar`, `GIANT_OCCULTATION_LEVEL_MBAR` at `/objects/2/features/interior/one_bar_level/giant_occultation_level_mbar`, `GIANT_RADIUS_LEVEL_BAR` at `/objects/3/features/interior/one_bar_level/giant_radius_level_bar`, `GIANT_OCCULTATION_LEVEL_MBAR` at `/objects/3/features/interior/one_bar_level/giant_occultation_level_mbar`, `GIANT_RADIUS_LEVEL_BAR` at `/objects/7/features/interior/one_bar_level/giant_radius_level_bar`, `GIANT_RADIUS_LEVEL_BAR` at `/objects/8/features/interior/one_bar_level/giant_radius_level_bar`, `MAIN_BELT_SAMPLE_ORBITS` at `/rooms/solar-system/drawer/rows/84/feature/sample_orbits`, `MAIN_BELT_JPL_COUNT` at `/rooms/solar-system/drawer/rows/84/feature/jpl_count`, `MAIN_BELT_SAMPLE_H_MAX` at `/rooms/solar-system/drawer/rows/84/feature/h_max`.
- Gallery pointers to exact rows read only to place a drawing (DRAWN, not printed): 29: `SUN_RADIUS_KM`, `ROCHE_LIMIT_DRAWN_RADII`, `GALACTIC_NORTH_POLE_RA_J2000_DEG`, `GALACTIC_NORTH_POLE_DEC_J2000_DEG`, `OUTER_OORT_CLOUD_AU`, `DE430_TERRESTRIAL_POSITION_PLACE_KM`, `EARTH_MAGNETOTAIL_DRAWN_RADIUS_RADII`, `EARTH_MAGNETOTAIL_DRAWN_END_RADII`, `EARTH_POLE_RA_J2000_DEG`, `EARTH_POLE_DEC_J2000_DEG`, `DE430_JUPITER_SATURN_POSITION_PLACE_KM`, `DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM`, `DE430_MOON_POSITION_PLACE_KM`, `MAR099_PHOBOS_DEIMOS_POSITION_PLACE_KM`, `SAT441_MIMAS_POSITION_PLACE_KM`, `SAT441_ENCELADUS_POSITION_PLACE_KM`, `SAT441_TETHYS_POSITION_PLACE_KM`, `SAT441_DIONE_POSITION_PLACE_KM`, `SAT441_RHEA_POSITION_PLACE_KM`, `SAT441_TITAN_POSITION_PLACE_KM`, `SAT441_HYPERION_POSITION_PLACE_KM`, `SAT441_IAPETUS_POSITION_PLACE_KM`, `SAT441_PHOEBE_POSITION_PLACE_KM`, `URA182_MIRANDA_POSITION_PLACE_KM`, `URA182_ARIEL_POSITION_PLACE_KM`, `URA182_UMBRIEL_POSITION_PLACE_KM`, `URA182_TITANIA_POSITION_PLACE_KM`, `URA182_OBERON_POSITION_PLACE_KM`, `PLU060_PLUTO_CHARON_POSITION_PLACE_KM`.
- PRINTS or DRAWN entries that no longer match a pointer or their line (BROKEN): 0.

## Printed by the count

Rule 7: each printed exact row states a print count, each orrery line prints it through `exact_text()` or `row_text()`, and the gallery serves the count beside it. **PASSING: 15 rows, every one counted, on 55 lines.**

- `SUN_RADIUS_KM`: prints 4
- `EARTH_LEO_UPPER_ALTITUDE_KM`: prints 4
- `EARTH_VAN_ALLEN_OUTER_RADII`: prints 2
- `EARTH_SOLAR_WIND_PRESSURE_NPA`: prints 1
- `EARTH_SOLAR_WIND_BZ_NT`: prints 1
- `EARTH_MAGNETOPAUSE_CUT_ANGLE_DEG`: prints 3
- `EARTH_BOW_SHOCK_CUT_ANGLE_DEG`: prints 3
- `INNER_CORONA_RADII`: prints 1
- `HELMET_CUSP_RADII`: prints 1
- `INNER_LIMIT_OORT_CLOUD_AU`: prints 1
- `OUTER_OORT_CLOUD_AU`: prints 1
- `EARTH_NEOPROTEROZOIC_START_GYR`: prints 1
- `SUN_EFFECTIVE_TEMPERATURE_K`: prints 4
- `GIANT_RADIUS_LEVEL_BAR`: prints 1
- `GIANT_OCCULTATION_LEVEL_MBAR`: prints 3

## Printed

### `SUN_RADIUS_KM`

- orrery `solar_visualization_shells.py` line 271: `f" ({row_text('SUN_RADIUS_KM', 'au')} to {row_text('CHROMOSPHERE_TOP_KM', 'au')} AU).<br>"`
- orrery `solar_visualization_shells.py` line 273: `f"{exact_text('SUN_RADIUS_KM', grouping=True)} km in radius --<br>"`
- orrery `solar_visualization_shells.py` line 616: `f"This ball is drawn at {row_text('SUN_RADIUS_KM', grouping=True)} "`
- gallery `gallery/feature_renderers.js` line 4110 (config `/objects/0/features/sun_structures/photosphere`): `? fmtServed(cfg.radius.value, sunF, 0) : String(cfg.radius.value);`

### `EARTH_LEO_UPPER_ALTITUDE_KM`

- orrery `earth_visualization_shells.py` line 1630: `f"Low Earth Orbit (LEO) is the region from {row_text('EARTH_LEO_LOWER_ALTITUDE_KM')} km to {e...`
- orrery `earth_visualization_shells.py` line 1707: `f"Altitude range: {row_text('EARTH_LEO_LOWER_ALTITUDE_KM', grouping=True)} km to {exact_text(...`
- gallery `gallery/feature_renderers.js` line 2367 (config `/objects/1/features/earth_orbital_zones/leo_inner/upper`): `vals[k] = servedText(n);`
- gallery `gallery/feature_renderers.js` line 4127 (config `/objects/1/features/earth_orbital_zones/leo_outer/altitude`): `kmAndAu(km.altitudeKm, km.altitudeFigures));`

### `EARTH_VAN_ALLEN_OUTER_RADII`

- orrery `earth_visualization_shells.py` line 1481: `f"the poles, and they are thickest at L = {exact_text('EARTH_VAN_ALLEN_OUTER_RADII')}, about ...`
- orrery `earth_visualization_shells.py` line 1491: `f"the L = {_band_low} to {_band_high} band; the drawn {exact_text('EARTH_VAN_ALLEN_OUTER_RADI...`
- orrery `shell_configs.py` line 2236: `f"{exact_text('EARTH_VAN_ALLEN_OUTER_RADII')} Earth radii out (doi:10.1029/2024JA033504).\n"`
- gallery `gallery/feature_renderers.js` line 1735 (config `/objects/1/features/van_allen_belts/outer_belt_distance`): `fmtServed(distances[i], counts[i], 1) +`
- gallery `gallery/feature_renderers.js` line 1750 (config `/objects/1/features/van_allen_belts/outer_belt_distance`): `drawn: fmtServed(distances[i], counts[i], 1),`
- gallery `gallery/feature_renderers.js` line 1756 (config `/objects/1/features/van_allen_belts/outer_belt_distance`): `? SOFT_BR + "(given as L = " + fmtServed(distances[i], counts[i], 1) +`
- gallery `gallery/feature_renderers.js` line 1760 (config `/objects/1/features/van_allen_belts/outer_belt_distance`): `kmAndAu(distances[i] * radiusKm,`

### `EARTH_SOLAR_WIND_PRESSURE_NPA`

- orrery `earth_visualization_shells.py` line 1121: `f"Sun-facing side at a nominal solar wind pressure of {exact_text('EARTH_SOLAR_WIND_PRESSURE_...`
- orrery `earth_visualization_shells.py` line 1304: `f"side at a nominal solar wind pressure of {exact_text('EARTH_SOLAR_WIND_PRESSURE_NPA')} nPa....`
- orrery `earth_visualization_shells.py` line 1395: `f"Sun-facing side at a nominal solar wind pressure of {exact_text('EARTH_SOLAR_WIND_PRESSURE_...`
- gallery `gallery/feature_renderers.js` line 4430 (config `/objects/1/features/earth_magnetosphere/magnetopause/surface/pressure`): `pressure: fmtServed(dp, servedFigures(mpS.pressure), 1),`
- gallery `gallery/feature_renderers.js` line 4668 (config `/objects/1/features/earth_magnetosphere/bow_shock/surface/pressure`): `pressure: fmtServed(bsP, servedFigures(bsS.pressure), 1),`

### `EARTH_SOLAR_WIND_BZ_NT`

- gallery `gallery/feature_renderers.js` line 4429 (config `/objects/1/features/earth_magnetosphere/magnetopause/surface/bz`): `bz: fmtServed(bz, servedFigures(mpS.bz), 1),`

### `EARTH_MAGNETOPAUSE_CUT_ANGLE_DEG`

- gallery `gallery/feature_renderers.js` line 4431 (config `/objects/1/features/earth_magnetosphere/magnetopause/surface/cut_angle`): `cut_angle: fmtServed(mpCut, servedFigures(mpS.cut_angle), 0)`

### `EARTH_BOW_SHOCK_CUT_ANGLE_DEG`

- gallery `gallery/feature_renderers.js` line 4669 (config `/objects/1/features/earth_magnetosphere/bow_shock/surface/cut_angle`): `cut_angle: fmtServed(bsCut, servedFigures(bsS.cut_angle), 0)`

### `INNER_CORONA_RADII`

- orrery `comet_visualization_shells.py` line 598: `f"Inside Inner K-corona (~{row_text('INNER_CORONA_RADII')} R_sun, ~{row_text('INNER_CORONA_RA...`
- orrery `comet_visualization_shells.py` line 771: `f"Roche limit (about {row_text('ROCHE_LIMIT_RADII')} R_sun, {row_text('ROCHE_LIMIT_RADII', 'a...`

### `HELMET_CUSP_RADII`

- orrery `comet_visualization_shells.py` line 587: `f"(~{row_text('HELMET_CUSP_RADII')} R_sun, ~{row_text('HELMET_CUSP_RADII', 'au')} AU)<br>"`
- orrery `comet_visualization_shells.py` line 595: `f"Inside the helmet cusp (~{row_text('HELMET_CUSP_RADII')} R_sun, "`
- orrery `comet_visualization_shells.py` line 596: `f"~{row_text('HELMET_CUSP_RADII', 'au')} AU): {helmet_status}<br>"`
- orrery `comet_visualization_shells.py` line 770: `f"({row_text('HELMET_CUSP_RADII')} R_sun, {row_text('HELMET_CUSP_RADII', 'au')} AU),<br>"`
- orrery `solar_visualization_shells.py` line 848: `f'* Streamer Belt (Visible Corona): helmets pinch at {row_text('HELMET_CUSP_RADII')} R_sun, t...`
- orrery `solar_visualization_shells.py` line 876: `f'* Streamer Belt (Visible Corona): helmets pinch at {row_text('HELMET_CUSP_RADII')} R_sun, t...`
- orrery `solar_visualization_shells.py` line 1564: `f"higher than {row_text('HELMET_CUSP_LOW_RADII')}-{row_text('HELMET_CUSP_HIGH_RADII')} R_sun,...`
- orrery `solar_visualization_shells.py` line 1565: `f"({row_text('HELMET_CUSP_RADII', 'km', grouping=True)} km, {row_text('HELMET_CUSP_RADII', 'a...`
- gallery `gallery/feature_renderers.js` line 2180 (config `/objects/0/features/solar_atmosphere/streamer_belt/cusp_radius`): `"Cusp: " + (servedText(cfg.cusp_radius) || cuspR) + " solar radii<br>= " +`

### `INNER_LIMIT_OORT_CLOUD_AU`

- orrery `palomas_orrery.py` line 10818: `f"* Inner Limit of Oort Cloud: {row_text('INNER_LIMIT_OORT_CLOUD_AU', grouping=True)} AU\n* O...`
- orrery `solar_visualization_shells.py` line 215: `_OORT_INNER_EDGE = row_text('INNER_LIMIT_OORT_CLOUD_AU', grouping=True)`
- orrery `solar_visualization_shells.py` line 1245: `f'From {_OORT_INNER_EDGE} AU ({row_text("INNER_LIMIT_OORT_CLOUD_AU", unit="km", grouping=True...`
- gallery `gallery/feature_renderers.js` line 2507 (config `/objects/0/features/oort_cloud/hills_cloud_torus/inner_radius`): `hover += "From " + (fmtAuServed(cfg.inner_radius) || fmtAu(lo)) + "," +`

### `OUTER_OORT_CLOUD_AU`

- orrery `palomas_orrery.py` line 10818: `f"* Inner Limit of Oort Cloud: {row_text('INNER_LIMIT_OORT_CLOUD_AU', grouping=True)} AU\n* O...`
- orrery `solar_visualization_shells.py` line 225: `_OORT_OUTER_EDGE = row_text('OUTER_OORT_CLOUD_AU', grouping=True)`
- gallery `gallery/feature_renderers.js` line 2617 (config `/objects/0/features/oort_cloud/outer_oort_clumpy/outer_radius`): `var z = fmtAuServed(cfg.outer_radius) || fmtAu(hi);`
- gallery `gallery/feature_renderers.js` line 2617 (config `/objects/0/features/oort_cloud/galactic_tide/outer_radius`): `var z = fmtAuServed(cfg.outer_radius) || fmtAu(hi);`

### `EARTH_NEOPROTEROZOIC_START_GYR`

- orrery `earth_visualization_shells.py` line 728: `f"{row_text('EARTH_NEOPROTEROZOIC_START_GYR')} billion years.",`

### `SUN_EFFECTIVE_TEMPERATURE_K`

- orrery `solar_visualization_shells.py` line 624: `f"{row_text('SUN_EFFECTIVE_TEMPERATURE_K', grouping=True)} kelvin.",`

### `GIANT_RADIUS_LEVEL_BAR`

- orrery `jupiter_visualization_shells.py` line 352: `f"{row_text('GIANT_RADIUS_LEVEL_BAR')} bar.",`
- orrery `jupiter_visualization_shells.py` line 404: `f"The radius at the {row_text('GIANT_RADIUS_LEVEL_BAR')} bar "`
- orrery `jupiter_visualization_shells.py` line 411: `f"kelvin at another, at the {row_text('GIANT_RADIUS_LEVEL_BAR')} "`
- orrery `jupiter_visualization_shells.py` line 417: `f"A 2005 paper looks at the {row_text('GIANT_RADIUS_LEVEL_BAR')} bar "`
- orrery `neptune_visualization_shells.py` line 259: `f"{row_text('GIANT_RADIUS_LEVEL_BAR')} bar.",`
- orrery `neptune_visualization_shells.py` line 297: `f"The temperature at {row_text('GIANT_RADIUS_LEVEL_BAR')} bar is not "`
- orrery `saturn_visualization_shells.py` line 343: `f"{row_text('GIANT_RADIUS_LEVEL_BAR')} bar.",`
- orrery `saturn_visualization_shells.py` line 378: `f"The temperature at {row_text('GIANT_RADIUS_LEVEL_BAR')} bar is not "`
- orrery `saturn_visualization_shells.py` line 397: `f"{row_text('GIANT_RADIUS_LEVEL_BAR')} bar level as the outer "`
- orrery `uranus_visualization_shells.py` line 238: `f"{row_text('GIANT_RADIUS_LEVEL_BAR')} bar.",`

### `GIANT_OCCULTATION_LEVEL_MBAR`

- orrery `jupiter_visualization_shells.py` line 402: `f"{row_text('GIANT_OCCULTATION_LEVEL_MBAR')} millibar, a tenth of "`
- orrery `jupiter_visualization_shells.py` line 406: `f"{row_text('GIANT_OCCULTATION_LEVEL_MBAR')} millibar, not "`
- orrery `saturn_visualization_shells.py` line 394: `f"{row_text('GIANT_OCCULTATION_LEVEL_MBAR')} millibar, a tenth of "`

## Printed to a terminal only

A tool logging a value is not a display a visitor sees, so these are not counted above.

- `KM_PER_AU`: orrery `export_orbit_cache.py` line 399: `print(" constants_new.KM_PER_AU: %s" % KM_PER_AU)`
- `EARTH_OBLIQUITY_J2000_DEG`: orrery `star_sphere_builder.py` line 516: `print(f" Obliquity: {EARTH_OBLIQUITY_J2000_DEG}\u00b0")`

## Not printed

No display prints these exact rows. Under Rule 7 they carry no print count. The number is how many other orrery lines name the row, so a use that prints it through another name can still be found by reading those lines.

- `KM_PER_AU`: named on 239 other orrery line(s).
- `PARSEC_TO_AU`: named on 10 other orrery line(s).
- `S_PER_HOUR`: named on 3 other orrery line(s).
- `S_PER_DAY`: named on 11 other orrery line(s).
- `S_PER_MINUTE`: named on 1 other orrery line(s).
- `D_PER_JULIAN_YEAR`: named on 15 other orrery line(s).
- `EARTH_POLE_RA_J2000_DEG`: named on 6 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/feature_renderers.js` line 1121 (config `/objects/1/features/orientation/pole/ra`): `var ra = measured(pole.ra, "deg", slug + "/orientation/pole/ra", warn);`
- `EARTH_POLE_DEC_J2000_DEG`: named on 6 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/feature_renderers.js` line 1122 (config `/objects/1/features/orientation/pole/dec`): `var dec = measured(pole.dec, "deg", slug + "/orientation/pole/dec", warn);`
- `ARCSEC_PER_DEG`: named on 0 other orrery line(s).
- `EARTH_OBLIQUITY_J2000_ARCSEC`: named on 0 other orrery line(s).
- `EARTH_OBLIQUITY_J2000_DEG`: named on 30 other orrery line(s).
- `GALACTIC_NORTH_POLE_RA_J2000_DEG`: named on 15 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/feature_renderers.js` line 2559 (config `/objects/0/features/oort_cloud/galactic_tide/galactic_pole/ra`): `var gra = measured(gp.ra, "deg", where + "/galactic_pole/ra", warn);`
  - gallery: read to draw, not printed, at `gallery/feature_renderers.js` line 2647 (config `/objects/0/features/oort_cloud/galactic_plane/galactic_pole/ra`): `var gra = measured(gp.ra, "deg", where + "/galactic_pole/ra", warn);`
- `GALACTIC_NORTH_POLE_DEC_J2000_ARCSEC`: named on 0 other orrery line(s).
- `GALACTIC_NORTH_POLE_DEC_J2000_DEG`: named on 13 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/feature_renderers.js` line 2560 (config `/objects/0/features/oort_cloud/galactic_tide/galactic_pole/dec`): `var gdec = measured(gp.dec, "deg", where + "/galactic_pole/dec", warn);`
  - gallery: read to draw, not printed, at `gallery/feature_renderers.js` line 2648 (config `/objects/0/features/oort_cloud/galactic_plane/galactic_pole/dec`): `var gdec = measured(gp.dec, "deg", where + "/galactic_pole/dec", warn);`
- `DEG_PER_RAD`: named on 0 other orrery line(s).
- `DEG_PER_TURN`: named on 2 other orrery line(s).
- `EARTH_SOLAR_WIND_SPEED_KM_S`: named on 0 other orrery line(s).
- `EARTH_MAGNETOTAIL_DRAWN_RADIUS_RADII`: named on 3 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/feature_renderers.js` line 4490 (config `/objects/1/features/earth_magnetosphere/magnetotail/drawn_radius`): `var tailRadius = measured(tl.drawn_radius, "r_earth",`
- `EARTH_MAGNETOTAIL_DRAWN_END_RADII`: named on 3 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/feature_renderers.js` line 4492 (config `/objects/1/features/earth_magnetosphere/magnetotail/drawn_end`): `var tailEnd = measured(tl.drawn_end, "r_earth", tlWhere + "/drawn_end",`
- `OUTER_CORONA_RADII`: named on 7 other orrery line(s).
- `ROCHE_LIMIT_DRAWN_RADII`: named on 6 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/feature_renderers.js` line 4057 (config `/objects/0/features/solar_atmosphere/roche_limit/drawn_radius`): `drawAu = measuredRadiusAu(cfg.drawn_radius,`
- `MAIN_BELT_SAMPLE_H_MAX`: named on 4 other orrery line(s).
- `MAIN_BELT_SAMPLE_ORBITS`: named on 7 other orrery line(s).
- `MAIN_BELT_JPL_COUNT`: named on 5 other orrery line(s).
- `HILLS_CLOUD_PLANES_NODE_CELL_DEG`: named on 3 other orrery line(s).
- `HILLS_CLOUD_PLANES_INCL_CELL_DEG`: named on 3 other orrery line(s).
- `HILLS_CLOUD_PLANES_READ`: named on 6 other orrery line(s).
- `HILLS_CLOUD_ECCENTRICITY`: named on 4 other orrery line(s).
- `PERCENT_PER_WHOLE`: named on 0 other orrery line(s).
- `DE430_TERRESTRIAL_POSITION_PLACE_KM`: named on 10 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/1/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/1/position_accuracy`): `v = node.value;`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/4/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/4/position_accuracy`): `v = node.value;`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/5/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/5/position_accuracy`): `v = node.value;`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/6/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/6/position_accuracy`): `v = node.value;`
- `DE430_JUPITER_SATURN_POSITION_PLACE_KM`: named on 6 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/2/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/2/position_accuracy`): `v = node.value;`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/3/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/3/position_accuracy`): `v = node.value;`
- `DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM`: named on 7 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/7/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/7/position_accuracy`): `v = node.value;`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/8/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/8/position_accuracy`): `v = node.value;`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/53/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/53/position_accuracy`): `v = node.value;`
- `DE430_MOON_POSITION_PLACE_KM`: named on 7 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/9/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/9/position_accuracy`): `v = node.value;`
- `MAR099_PHOBOS_DEIMOS_POSITION_PLACE_KM`: named on 8 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/18/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/18/position_accuracy`): `v = node.value;`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/19/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/19/position_accuracy`): `v = node.value;`
- `PLU060_PLUTO_CHARON_POSITION_PLACE_KM`: named on 7 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/54/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/54/position_accuracy`): `v = node.value;`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/55/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/55/position_accuracy`): `v = node.value;`
- `SAT441_MIMAS_POSITION_PLACE_KM`: named on 4 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/31/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/31/position_accuracy`): `v = node.value;`
- `SAT441_ENCELADUS_POSITION_PLACE_KM`: named on 4 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/32/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/32/position_accuracy`): `v = node.value;`
- `SAT441_TETHYS_POSITION_PLACE_KM`: named on 4 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/33/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/33/position_accuracy`): `v = node.value;`
- `SAT441_DIONE_POSITION_PLACE_KM`: named on 4 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/34/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/34/position_accuracy`): `v = node.value;`
- `SAT441_RHEA_POSITION_PLACE_KM`: named on 4 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/35/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/35/position_accuracy`): `v = node.value;`
- `SAT441_TITAN_POSITION_PLACE_KM`: named on 4 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/36/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/36/position_accuracy`): `v = node.value;`
- `SAT441_HYPERION_POSITION_PLACE_KM`: named on 4 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/37/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/37/position_accuracy`): `v = node.value;`
- `SAT441_IAPETUS_POSITION_PLACE_KM`: named on 4 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/38/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/38/position_accuracy`): `v = node.value;`
- `SAT441_PHOEBE_POSITION_PLACE_KM`: named on 4 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/39/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/39/position_accuracy`): `v = node.value;`
- `URA182_MIRANDA_POSITION_PLACE_KM`: named on 4 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/42/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/42/position_accuracy`): `v = node.value;`
- `URA182_ARIEL_POSITION_PLACE_KM`: named on 4 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/43/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/43/position_accuracy`): `v = node.value;`
- `URA182_UMBRIEL_POSITION_PLACE_KM`: named on 4 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/44/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/44/position_accuracy`): `v = node.value;`
- `URA182_TITANIA_POSITION_PLACE_KM`: named on 4 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/45/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/45/position_accuracy`): `v = node.value;`
- `URA182_OBERON_POSITION_PLACE_KM`: named on 4 other orrery line(s).
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 436 (config `/objects/46/position_accuracy`): `if (node.unit === "km" && typeof node.value === "number") {`
  - gallery: read to draw, not printed, at `gallery/solar_system_figures.js` line 437 (config `/objects/46/position_accuracy`): `v = node.value;`
- `GM_SUN_SI`: named on 2 other orrery line(s).
- `BOLTZMANN_CONSTANT_J_PER_K`: named on 2 other orrery line(s).
- `M3_PER_KM3`: named on 1 other orrery line(s).

## How the search works

Orrery: every tracked `.py` file outside `documentation/`, except `constants_new.py` and this tool, searched for each exact row's name inside `{...}` in a formatted string, as the argument of `_declared`, `_whole_figures` or `_with_uncertainty`, after `%`, or inside `str(...)` or `format(...)`. Comment lines are skipped.

Gallery: each pointer in `data/objects_config.json` to an exact row, followed to its print lines by the PRINTS table in the tool: the page script, the function and a piece of the print line. A pointer read only to place a drawing is named instead in the DRAWN table, by the line that reads it, and that line must not be a print line. A pointer with no entry, or an entry that matches nothing, is reported above rather than dropped. Page scripts read: `gallery/analytics.js`, `gallery/arrival.js`, `gallery/direction_arrows.js`, `gallery/drawer_order.js`, `gallery/earth_geometry.js`, `gallery/encounter.js`, `gallery/encounter_story.js`, `gallery/far_lines.js`, `gallery/feature_renderers.js`, `gallery/first_guide.js`, `gallery/front_cards.js`, `gallery/guestbook.js`, `gallery/nav_cluster.js`, `gallery/picture_folds.js`, `gallery/room_views.js`, `gallery/scene_address.js`, `gallery/scene_moment.js`, `gallery/solar_system_drawer.js`, `gallery/solar_system_figures.js`, `gallery/source_list.js`, `gallery/tap_hover.js`, `gallery/text_box.js`, `gallery/view_centre.js`, `interactive.html`.

Not searched: an exact row's value typed into text as words or digits instead of read from the row.
