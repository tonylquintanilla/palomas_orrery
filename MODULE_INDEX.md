<!-- Doc-Kind: generated | The human-browsable module index, rebuilt by module_atlas.py alongside the atlas. Do not hand-edit. -->
# Paloma's Orrery - Module Index

**Generated:** January 01, 2027 by `module_atlas.py`  
**Repository:** Paloma's Orrery - Solar System Visualization Suite  
**Philosophy:** Data Preservation is Climate Action

This file and `MODULE_ATLAS.md` are generated from the SAME scan
(see `module_atlas.py`) -- they cannot diverge from each other the
way the old hand-maintained MODULE_INDEX.md did. This is the light,
human-browsable view; `MODULE_ATLAS.md` is the deep reference
(functions, dependencies, consumers) meant for AI-assisted queries.

**Total Python Files:** 199  
**Total Lines of Code (non-blank):** 163,495  
**Total Public Functions/Classes:** 2,264

## Classification Coverage

**Undetermined role (12).** No valid `Role:` tag in the module docstring. Not guessed -- add the tag and re-run `add_docstrings.py`, then this file.

- `earth_pole_live_check.py`
- `orrery_colors.py`
- `path_drawing.py`
- `test_drawings_export.py`
- `test_earth_pole_of_date.py`
- `test_extractor_pins.py`
- `test_hills_cloud_sampler.py`
- `test_ledger_history.py`
- `test_path_drawing.py`
- `test_retrograde.py`
- `test_worksheet_keys.py`
- `worksheet_key_aliases.py`

**Undetermined domain (2).** No valid `Domain:` tag.

- `path_drawing.py`
- `test_path_drawing.py`


---

## Core Applications

| Module | Description |
|--------|-------------|
| `earth_system_controller.py` | KMZ layer selector for Google Earth Pro. (131 lines) |
| `earth_system_visualization_gui.py` | Earth System Visualization GUI for Paloma's Orrery Hub window with climate data visualizations (1,903 lines) |
| `orbital_param_viz.py` | Interactive orbital element visualization tool. (1,984 lines) |
| `palomas_orrery.py` | Main GUI and plotting engine for Paloma's Orrery. (10,019 lines) |
| `palomas_orrery_dashboard.py` | Paloma's Orrery Dashboard Central launch point for the Paloma's Orrery suite. (4,404 lines) |
| `star_visualization_gui.py` | Stellar visualization GUI for Paloma's Orrery. (1,409 lines) |

---

## Visualization Modules

| Module | Description |
|--------|-------------|
| `exoplanet_orbits.py` | Keplerian Orbit Calculations for Exoplanets (615 lines) |
| `hr_diagram_apparent_magnitude.py` | HR diagram pipeline for apparent magnitude queries. (432 lines) |
| `hr_diagram_distance.py` | HR diagram pipeline for distance-based queries. (451 lines) |
| `orrery_rendering.py` | Rendering contract between plot_objects and animate_objects. (352 lines) |
| `paleoclimate_dual_scale.py` | Dual-Scale Paleoclimate Visualization for Paloma's Orrery Side-by-side layout: Deep Time (log scale) + Modern Era (linear scale) (957 lines) |
| `paleoclimate_human_origins_full.py` | Paleoclimate Visualization for Paloma's Orrery Phanerozoic temperature reconstruction (540 Ma - present) (1,886 lines) |
| `paleoclimate_visualization.py` | Paleoclimate Visualization for Paloma's Orrery Cenozoic temperature and CO₂ reconstruction (66 Ma - present) (480 lines) |
| `paleoclimate_visualization_full.py` | Paleoclimate Visualization for Paloma's Orrery Phanerozoic temperature reconstruction (540 Ma - present) (1,489 lines) |
| `paleoclimate_wet_bulb_full.py` | Paleoclimate + Wet Bulb Visualization for Paloma's Orrery Phanerozoic temperature reconstruction (540 Ma - present) with human survivability context (2,226 lines) |
| `planet_visualization.py` | High-level planet and Sun visualization orchestration. (827 lines) |
| `planet_visualization_utilities.py` | Shared geometry helpers and body-radius aliases. (1,489 lines) |
| `planetarium_apparent_magnitude.py` | Create 3D visualization for stars brighter than specified apparent magnitude. (355 lines) |
| `planetarium_distance.py` | 3D star field pipeline for distance-based queries. (401 lines) |
| `plot_data_report_widget.py` | Embedded report panel for star visualization results. (562 lines) |
| `sgr_a_grand_tour.py` | Stage 4 FINAL: The Grand Tour of the Galactic Center (742 lines) |
| `sgr_a_visualization_animation.py` | Stage 2: Animated visualization of S-Stars orbiting Sagittarius A*. (345 lines) |
| `sgr_a_visualization_core.py` | Core visualization module for S-Stars orbiting Sagittarius A*. (561 lines) |
| `sgr_a_visualization_precession.py` | Stage 3: The Relativistic Rosette (Schwarzschild Precession). (357 lines) |
| `star_sphere_builder.py` | Build and render celestial sphere for Paloma's Orrery. (1,109 lines) |
| `visualization_2d.py` | 2D HR diagram (color-magnitude) plot builder. (525 lines) |
| `visualization_3d.py` | 3D stellar neighborhood and planetarium plot builder. (859 lines) |
| `visualization_core.py` | Shared data preparation and formatting for star visualizations. (352 lines) |
| `visualization_utils.py` | Shared Plotly utilities for orrery and star visualizations. (865 lines) |

---

## Planetary & Solar Shell Visualizations

| Module | Description |
|--------|-------------|
| `asteroid_belt_visualization_shells.py` | Asteroid Belt Visualization Module Functions for creating visualizations of asteroid belt structures in 3D plots. Includes Main Belt, Hildas, Trojans, and Greeks. Also includes helper functions for dynamic Trojan positioning based on Jupiter's location. (372 lines) |
| `comet_visualization_shells.py` | Comet visual components for 3D orrery plots. (1,912 lines) |
| `earth_visualization_shells.py` | Earth interior and orbital shell traces. (1,750 lines) |
| `eris_visualization_shells.py` | Eris interior and boundary shell traces. (477 lines) |
| `jupiter_visualization_shells.py` | Jupiter interior, ring, and magnetosphere shell traces. (1,019 lines) |
| `mars_visualization_shells.py` | Mars interior and remnant field shell traces. (978 lines) |
| `mercury_visualization_shells.py` | Mercury interior, exosphere, and unique feature traces. (622 lines) |
| `moon_visualization_shells.py` | Lunar interior and exosphere shell traces. (575 lines) |
| `neptune_visualization_shells.py` | Neptune interior, ring, and magnetosphere shell traces. (1,642 lines) |
| `planet9_visualization_shells.py` | Hypothetical Planet 9 shell traces. (267 lines) |
| `pluto_visualization_shells.py` | Pluto interior and atmosphere shell traces. (685 lines) |
| `saturn_visualization_shells.py` | Saturn interior, ring, and magnetosphere shell traces. (1,148 lines) |
| `solar_visualization_shells.py` | Sun interior, corona, and heliosphere shell traces. (1,739 lines) |
| `uranus_visualization_shells.py` | Uranus interior, ring, and magnetosphere shell traces. (1,162 lines) |
| `venus_visualization_shells.py` | Venus interior and atmosphere shell traces. (819 lines) |

---

## Orbital Mechanics & Calculations

| Module | Description |
|--------|-------------|
| `apsidal_markers.py` | Perihelion, aphelion, perigee, and apogee marker generation. (1,743 lines) |
| `catalog_selection.py` | Unified star selection from Hipparcos and Gaia catalogs. (94 lines) |
| `celestial_coordinates.py` | Module for calculating and formatting Right Ascension and Declination coordinates for celestial objects in Paloma's Orrery. (225 lines) |
| `coordinate_system_guide.py` | Educational reference for J2000 Ecliptic Coordinate System (559 lines) |
| `data_acquisition.py` | Unified module for both distance- and magnitude-based queries, integrating the simpler logic of data_acquisition_distance.py. (222 lines) |
| `data_acquisition_distance.py` | Module for fetching stellar data based on distance. (172 lines) |
| `data_processing.py` | Star catalog data cleaning, merging, and analysis. (436 lines) |
| `earth_exosphere_sampler.py` | Earth's hydrogen exosphere, the geocorona, as dots that thin out with distance, from 3 to 100 Earth radii. (200 lines) |
| `energy_imbalance.py` | Energy Imbalance Visualization for Paloma's Orrery Modern era (2005-2025) temperature and energy imbalance (841 lines) |
| `fetch_climate_data.py` | Climate Data Fetcher - Paloma's Orrery Preserves critical climate datasets for future reference (763 lines) |
| `fetch_paleoclimate_data.py` | Paleoclimate Data Fetcher for Paloma's Orrery Fetches and caches paleoclimate proxy data from authoritative sources (171 lines) |
| `galactic_tide_sampler.py` | Where the galaxy's tide sends comets in from: dots in the outer Oort cloud about the galaxy's pole, placed once from a seed, sparse at the galaxy's plane and at its poles, thickest halfway. (230 lines) |
| `hills_cloud_sampler.py` | The Hills cloud (the inner Oort cloud) as dots along orbits, following Nesvorny et al. (2025), Fig. 3. (427 lines) |
| `idealized_orbits.py` | Keplerian orbit ellipse construction and satellite orbit models. Computes and plots idealized (Keplerian) orbit paths from orbital elements, with osculating element support for high-accuracy visualization. Handles elliptical, parabolic, and hyperbolic orbits. Includes specia... (6,302 lines) |
| `jpl_outcome.py` | - what JPL Horizons answered when the orrery asked it for a body, sorted into the kinds a caller has to tell apart (L-512, slice a, part A2; Tony's ruling 1 of 2026-11-04: "no such object" is not a failure to reach JPL). (235 lines) |
| `main_belt_sampler.py` | The main asteroid belt as a cloud of dots placed at random inside the belt's spread, measured from JPL's own orbits. (365 lines) |
| `object_type_analyzer.py` | Object Type Analysis and Report Generation Module Provides comprehensive analysis of astronomical data including object types, data quality metrics, and full report generation. (756 lines) |
| `orbital_elements.py` | Standalone data module containing orbital element dictionaries. NO IMPORTS - Pure data only to avoid circular dependencies. (1,296 lines) |
| `orbital_period.py` | A body's orbital period from JPL, printed to the digits its errors earn. (1,337 lines) |
| `outer_oort_sampler.py` | The outer Oort cloud as a thin scatter of loose dots with clumps among them, placed once from a seed, between the rows' edges. (202 lines) |
| `path_or_orbit.py` | - the one home of the rule that decides whether a small body is drawn as a path or as an orbit: by the eccentricity of its orbit solution in JPL's Small-Body Database, refreshed on the 30-day cycle (L-510, part 1). (353 lines) |
| `pole_frames.py` | The matrix that turns coordinates measured about a pole into the drawing's frame, the ecliptic of J2000. (72 lines) |
| `position_accuracy.py` | How well a plotted position is known, and the hover's distances and speeds printed with the figures that knowledge earns. (1,304 lines) |
| `retrograde.py` | - the one home of the word "retrograde" (L-574): which bodies the orrery and the website call retrograde, and the words they say it in. Every hover, description and export asks here; nothing types the word for a body. (410 lines) |
| `simbad_manager.py` | Enhanced SIMBAD Query Manager with configurable rate limiting and retry logic. This module replaces simbad_test.py and provides robust SIMBAD querying capabilities. (1,030 lines) |
| `sun_corona_sampler.py` | The Sun's corona as dots that thin out with distance, from the base of the corona to the Alfven surface. (245 lines) |
| `van_allen_belt_sampler.py` | Earth's two radiation belts as dots scattered at random along dipole field lines, thickest at each belt's measured peak. (201 lines) |
| `zodiacal_dust_sampler.py` | The zodiacal dust cloud as dots: a flattened cloud of dust around the Sun that thins with distance, from the edge of the dust-free zone out to 5.2 AU. (272 lines) |

---

## Data Catalogs & Constants

| Module | Description |
|--------|-------------|
| `celestial_objects.py` | Celestial object definitions for Paloma's Orrery. (2,339 lines) |
| `close_approach_data.py` | JPL CAD API client for small-body close approach data. (513 lines) |
| `constants_new.py` | Verified numeric constants for Paloma's Orrery. (7,678 lines) |
| `constants_tokens.py` | - what each "# Unit:" token in constants_new.py means. (457 lines) |
| `earth_pole_of_date.py` | Earth's rotation pole and tilt for the date of a plot. (277 lines) |
| `encounter_words.py` | The approved words of a guided encounter, and those of the same features' rows in the website's live rooms, with their sources, for export_objects.py to write into data/objects_export.json. (415 lines) |
| `exoplanet_coordinates.py` | Stellar Positioning and Coordinate Transformations (412 lines) |
| `exoplanet_stellar_properties.py` | Stellar Properties for Exoplanet Host Stars (484 lines) |
| `exoplanet_systems.py` | Hardcoded Exoplanet System Catalog (572 lines) |
| `info_dictionary.py` | Descriptive text and narrative content for Paloma's Orrery. (2,166 lines) |
| `messier_catalog.py` | Static catalog of Messier objects and bright deep-sky objects. (406 lines) |
| `sgr_a_star_data.py` | S-star catalog and orbital mechanics for Sagittarius A*. (590 lines) |
| `shell_configs.py` | Shell configuration data for all celestial bodies. (2,517 lines) |
| `spacecraft_encounters.py` | Tagged encounter data for spacecraft missions in Paloma's Orrery. (1,334 lines) |
| `star_notes.py` | Curated hover text annotations for notable stars. (1,158 lines) |
| `star_properties.py` | SIMBAD stellar property queries with local caching. (340 lines) |
| `stellar_data_patches.py` | Manual corrections for stars with known bad catalog data. (43 lines) |
| `stellar_parameters.py` | Stellar temperature and parameter estimation from spectral types. (354 lines) |

---

## Cache Management

| Module | Description |
|--------|-------------|
| `climate_cache_manager.py` | Climate Cache Manager for Paloma's Orrery Manages safe updates of climate data caches with validation and rollback. (163 lines) |
| `incremental_cache_manager.py` | Smart incremental cache manager for VizieR catalog data and SIMBAD properties. Handles incremental fetching when query parameters change, avoiding redundant queries. (659 lines) |
| `orbit_data_manager.py` | Advanced orbit data caching and management (1,167 lines) |
| `osculating_cache_manager.py` | Auto-updating cache for osculating orbital elements from JPL Horizons. Uses two-generation backup protection and always-prompt user workflow, with one exception, period_fetch.py (L-444), stamped below. (861 lines) |
| `vot_cache_manager.py` | VOT Cache Manager - Safe management of VizieR VOT cache files Similar protection protocols as PKL files in simbad_manager.py (432 lines) |

---

## Save, Export & Pipeline Utilities

| Module | Description |
|--------|-------------|
| `messier_object_data_handler.py` | Messier object coordinate transforms and data preparation. (331 lines) |
| `plot_data_exchange.py` | JSON data exchange between subprocess scripts and GUI. (170 lines) |
| `save_utils.py` | Unified save/export for all Plotly visualizations. (971 lines) |
| `sgr_a_visualization_core_arcs.py` | Sgr_a_visualization_core.py Core visualization module for S-Stars orbiting Sagittarius A*. (539 lines) |
| `social_media_export.py` | Generates a second HTML file from an existing Plotly figure, optimized for screen recording Instagram Reels and YouTube Shorts (9:16 portrait). (971 lines) |

---

## Earth System Scenarios

| Module | Description |
|--------|-------------|
| `scenarios_coral_bleaching.py` | Paloma's Orrery: Coral Bleaching Scenario Definitions Provides fetch function + SCENARIOS list for the earth_system_generator engine. Data Source: NOAA Coral Reef Watch (ERDDAP API) - Degree Heating Weeks (DHW) (193 lines) |
| `scenarios_food_insecurity.py` | Scenario registry for the IPC acute food-insecurity KMZ layers (Earth System family). (50 lines) |
| `scenarios_food_insecurity_sdn.py` | Sudan's facts and words for the IPC acute food-insecurity layer: read by food_insecurity_generator.py. (810 lines) |
| `scenarios_food_insecurity_ssd.py` | South Sudan's facts and words for the IPC acute food-insecurity layer: read by food_insecurity_generator.py. (628 lines) |
| `scenarios_heatwaves.py` | Paloma's Orrery: Heatwave Scenario Definitions Provides fetch function + SCENARIOS list for the earth_system_generator engine. Data Source: ERA5 via Open-Meteo Archive API (711 lines) |
| `scenarios_western_heatwave_march_2026.py` | Paloma's Orrery: Western North America Heat Dome - March 2026 Scenario Module: Parameterized Timeline Snapshots (1,538 lines) |

---

## Utility & Helper Modules

| Module | Description |
|--------|-------------|
| `constants_rows.py` | - read constants_new.py as rows: each top-level assignment, its right-hand side, and the comment fields beneath it. (927 lines) |
| `earth_system_common.py` | Shared, engine-agnostic helpers for the Earth System KMZ generators (climate/heat and food insecurity). (134 lines) |
| `formatting_utils.py` | Basic formatting utilities used by both palomas_orrery.py and visualization_utils.py. (19 lines) |
| `palomas_orrery_helpers.py` | Support functions extracted from the main orrery monolith. (811 lines) |
| `report_manager.py` | Scientific Report Manager for Astronomical Data Analysis Manages generation, storage, and retrieval of analysis reports. (126 lines) |
| `shared_utilities.py` | Small shared helpers used across shell visualization modules. (216 lines) |
| `shutdown_handler.py` | Graceful shutdown and safe figure display for Plotly. (75 lines) |
| `utc_clock.py` | The orrery's one reading of the clock, in UTC, and its one switch for asking JPL fresh. (87 lines) |

---

## Developer Tools

| Module | Description |
|--------|-------------|
| `add_docstrings.py` | Two related tools for module-level docstrings. (1,210 lines) |
| `check_horizons_confirmations.py` | - every object the website takes from the orrery's list has been confirmed against JPL Horizons, recently, and has not changed since; each fetched period too; and every spacecraft data sheet a row quotes still gives the row's figure (L-395, L-431). (292 lines) |
| `constants_change_report.py` | - what moved in constants_new.py, and why. (727 lines) |
| `convert_hot_ph_to_json.py` | Convert HOT ocean pH data to JSON format Manual converter for ocean acidification visualization (199 lines) |
| `create_cache_backups.py` | One-shot script to create timestamped backups of star data caches. (10 lines) |
| `create_ephemeris_database.py` | Create satellite_ephemerides.json from multiple sources (246 lines) |
| `data_inventory.py` | Inventory data stores and gallery for handoff and headroom. (236 lines) |
| `dep_trace.py` | Targeted dependency path tracer for Paloma's Orrery Usage: python dep_trace.py <module_name> [hops] (419 lines) |
| `diagnose_bcodmo.py` | Diagnostic script to examine BCO-DMO pH data structure (67 lines) |
| `doc_index.py` | - regenerate README.md's key-documents table from the documents themselves. (360 lines) |
| `earth_system_generator.py` | Paloma's Orrery: Earth System Generator Engine Architecture: The Teaser (Plotly) & Blockbuster (KMZ) Pipeline (673 lines) |
| `enso_page_generator.py` | El Nino's page on the website: NOAA's record since 1950 and what NOAA expects next, a walk in five steps (L-060). (1,788 lines) |
| `exact_rows_report.py` | - which exact rows a display prints, and where. (706 lines) |
| `examine_hot_csv.py` | Examine the HOT CSV file structure (47 lines) |
| `export_constants.py` | - write data/constants_export.json from constants_new.py. The orrery is the producer of its numbers; the gallery reads this file and never reads orrery source. (592 lines) |
| `export_drawings.py` | - write the orrery's stored drawings into data/drawings/, one file per drawing, for the website to pull and draw. (436 lines) |
| `export_objects.py` | - write data/objects_export.json from the object list in celestial_objects.py. The orrery is the one definition of each object; the gallery reads this file and never reads orrery source. (1,054 lines) |
| `export_orbit_cache.py` | DEPRECATED: export_orbit_cache.py Obsolete since November 4, 2026 (L-512, ruling 0): data/orbit_paths.json is retired. Run on purpose, this script still reads data/orbit_paths.json and data/osculating_cache.json (read-only), and stops with "caches not found" when either is missing, so once Tony d... (629 lines) |
| `food_insecurity_generator.py` | IPC acute food-insecurity KMZ layers (a country's three periods, for Google Earth on the web). (2,046 lines) |
| `horizons_check.py` | - check each object the website serves against JPL Horizons: that its entry names exactly one object, that the object's id, index and name are what the orrery's list says, and that the orbital period the website prints is the one JPL gives. And re-read each spacecraft's Horizon... (1,438 lines) |
| `horizons_unserved.py` | - every entry of the orrery's list that the website does not serve, but that the orrery asks JPL Horizons for, held to the name and the kind JPL gives its id (L-539). (880 lines) |
| `ledger_history.py` | The ledger's companion file, LEDGER_HISTORY.md: what moves there, the proof that nothing was lost, the checks, and one search over both files (L-522, step 4 of the document caps). (560 lines) |
| `ledger_index.py` | Generate the at-a-glance INDEX for the consolidated ledger. (771 lines) |
| `measure_animation_html.py` | Measure frame payload in a saved Plotly animation HTML. (101 lines) |
| `measure_perframe_elements.py` | Byte budget table for the per-frame animation engine. (129 lines) |
| `module_atlas.py` | Codebase encyclopedia generator for Paloma's Orrery (1,031 lines) |
| `night_push.py` | Push the night's one commit to main, and when another push got there first, replay it on top or yield to that push. (222 lines) |
| `once_around.py` | - how long a moon takes to go once around its planet, measured from where JPL places it over many trips (L-536). (683 lines) |
| `orrery_maintenance_run.py` | - L-188. One command, the whole maintenance suite. (1,578 lines) |
| `path_plan.py` | - the orrery's plan for drawing each path the website serves: a spacecraft's flown and planned trajectory, and a comet on an open path around its perihelion (L-443, slice 2). (1,625 lines) |
| `period_fetch.py` | - fetch from JPL the orbital period of each object the website serves that has none fetched yet, with the same code the orrery uses when Tony plots, so the Horizons check can compare it with JPL the same day and the objects export can carry it to the website (L-444). (712 lines) |
| `provenance_history.py` | Run history and run-to-run delta for the provenance scanner (ledger L-189). (505 lines) |
| `provenance_scanner.py` | Fact provenance auditor for Paloma's Orrery. (3,569 lines) |
| `skills_index.py` | Write the skill manifest, skills/SKILL_MANIFEST.md, and the protocol's list of skill names, from the SKILL.md files in skills/. (989 lines) |
| `solution_watch.py` | - the solution JPL's Horizons names for each body whose printed figures rest on it, recorded each night, with a flag when it changes (L-558, Part 3 of the brief of Dec 1, 2026). (399 lines) |
| `test_box_words.py` | Earth's crust's and the Sun's photosphere's boxes, held to their approved words and to their sources; the eight planets', to their sources. (324 lines) |
| `test_centers.py` | The center list offers only what JPL can center on, a center with dates refuses a plot outside them, and a body marked 'words_first' prints its words at the top of its hover. (211 lines) |
| `test_citation_inheritance.py` | Regression tests for citation-block inheritance. (516 lines) |
| `test_constants_export.py` | - data/constants_export.json says what constants_new.py holds. (800 lines) |
| `test_constants_provenance.py` | Regression tests for verified numeric constants. (476 lines) |
| `test_constants_rounding.py` | The rule a conversion is rounded by, held by values worked out by hand: constants_rows._to_place(), the last step of every "in" value the constants export serves. (134 lines) |
| `test_cross_checked.py` | Regression tests for cross-check annotations. (501 lines) |
| `test_dashboard_parity.py` | Every step the maintenance runs and the Daily Run take has a dashboard button with the same name and the same script, every button under a runner names one of its steps, every button's script is on disk, and every card carries its short line; and proof that this check c... (498 lines) |
| `test_derived_figures.py` | - a derived constant declares no more significant figures than its inputs support, and names every derived row it cannot judge. (1,247 lines) |
| `test_dimensions.py` | - a derived constant's unit follows from its arithmetic. (591 lines) |
| `test_domain_split.py` | Checks for L-437: the provenance scanner's whole-tree Tier-1 total prints with its domain split, and a module's domain is read from its own docstring Domain: tag. (406 lines) |
| `test_encounter_words.py` | Mercury's sodium tail and Hill sphere, and BepiColombo's story, held to their approved words, sources and rows. (356 lines) |
| `test_enso_night_check.py` | The El Nino night check (L-060) on NOAA's saved files, with no network: a newer discussion, RONI season or chances says EL NINO DUE and saves the copies, whatever NOAA's sentences say; an unreadable date says EL NINO UNREAD and keeps the copies; NOAA's files as the page... (427 lines) |
| `test_horizons_check.py` | - the Horizons check (L-395, L-431) on JPL's recorded answers, with no network: every entry agrees, and every planted fault is caught by name. (1,072 lines) |
| `test_horizons_unserved.py` | - the unserved entries' half of the Horizons check (L-539, horizons_unserved.py) on JPL's recorded answers, with no network: each planted fault is caught by name. (654 lines) |
| `test_hover_fit.py` | A tall hover box ends on the screen, in a real browser. (228 lines) |
| `test_info_crosses.py` | The check that each info cross can be seen and used. (234 lines) |
| `test_maintenance_report.py` | The maintenance run's summary names every file whose Tier-1 rose since the scanner's previous run; and proof that this check can fail. (478 lines) |
| `test_night_push.py` | A night whose push is refused replays its commit, yields or ends red, as night_push.py says it does; and proof that this check can fail. (580 lines) |
| `test_objects_export.py` | - data/objects_export.json says what the object list in celestial_objects.py holds, and no entry in the list writes a field twice. (589 lines) |
| `test_once_around.py` | - the check that a moon's printed period is the time it takes to go once around, measured from JPL's positions (L-536), and that nothing that draws an orbit took it in place of the fitted period. (1,172 lines) |
| `test_orbit_cache.py` | Comprehensive test suite for orbit data caching and repair (954 lines) |
| `test_orbit_markers.py` | Each orbit is drawn around its period's centre, each marker's date comes from the period JPL gave, and every orbit and marker hover prints by the errors JPL states; and proof that this check can fail. (1,104 lines) |
| `test_path_or_orbit.py` | - the rule that draws a small body as a path or an orbit by its orbit solution's e in JPL's Small-Body Database (path_or_orbit.py, L-510), on made-up records, with no network; and the guard that the retired 'open_path' does not come back to the object list. Each check is fi... (409 lines) |
| `test_path_plan.py` | - the path plan, offline, against a made-up solar system answered in JPL's own vector format (L-443, slice 2). (1,284 lines) |
| `test_period_fetch.py` | - the period fetch (L-444) on recorded answers, with no network: it asks only for what is missing, with plotting's own call, writes the record plotting writes, and names a failure; and every planted fault is caught by name. (1,053 lines) |
| `test_position_digits.py` | The orrery's body hover prints each distance and speed with the figures its errors earn, by the rule "a digit is earned" (L-560), and proof that this check can fail. (1,572 lines) |
| `test_provenance_1d.py` | Regression tests for the Phase 1d/1e changes. (485 lines) |
| `test_reset_completeness.py` | - guard the Reset button against partial-reset drift. (123 lines) |
| `test_row_run.py` | Pins for L-414: a row's citation context is its own comment run, declared rows are their own kind, and the gate-path figure is computed and recorded by name. (370 lines) |
| `test_solution_watch.py` | - the check that the night notices when JPL's Horizons moves a body to another solution (L-558, Part 3), and that it says nothing when nothing moved. (300 lines) |
| `test_status_lines.py` | Enforce the Status Line grammar in constants_new.py. (372 lines) |
| `test_worksheet_checker.py` | - L-192. Can each layer actually fail? (1,003 lines) |
| `test_worksheet_request_builder.py` | - L-195 / L-192. Does the marker join actually join, and can it fail? (439 lines) |
| `verify_orbit_cache.py` | DEPRECATED: verify_orbit_cache.py Obsolete since November 4, 2026 (L-512, ruling 0, Tony: "a heavy file that is wrong and nobody reads is a bad breadcrumb leading nowhere"): data/orbit_paths.json is retired, and the app no longer reads or writes it. Run on purpose, this script still reads the fil... (184 lines) |
| `worksheet_checker.py` | - L-192. Does the worksheet say what the annotation claims it says? (2,151 lines) |
| `worksheet_keys.py` | Worksheet row keys -- one owner for the syntax and the resolution. (551 lines) |
| `worksheet_request_builder.py` | Worksheet request builder -- ask the question the checker can read. (652 lines) |

---

## Undetermined -- Needs a Role: Tag

| Module | Description |
|--------|-------------|
| `earth_pole_live_check.py` | Fetch Earth's pole and orbit from Horizons and check the tilt of date against an independent calculation. (136 lines) |
| `orrery_colors.py` | The orrery's colour for each body it draws, by the name it shows. (255 lines) |
| `path_drawing.py` | The orrery draws a planned path by its path plan (L-476): a spacecraft's flown and planned trajectory, or a comet on an open path, around the Sun. (532 lines) |
| `test_drawings_export.py` | Each stored drawing in data/drawings/ is the drawing its rows give today, git tracks it, and each check can fail. (524 lines) |
| `test_earth_pole_of_date.py` | Offline checks of Earth's pole and tilt of date. (194 lines) |
| `test_extractor_pins.py` | The instruction filter keeps and drops what it kept and dropped. (278 lines) |
| `test_hills_cloud_sampler.py` | The Hills cloud's three checks, and proof that each one can fail. (95 lines) |
| `test_ledger_history.py` | Faults planted in copies of the ledger and its history file, each of which ledger_history.py must catch by name (L-522, step 4 of the document caps; A Check That Cannot Fail Is Not Passing). (124 lines) |
| `test_path_drawing.py` | The orrery's drawing of a path by its plan (path_drawing.py, L-476), offline, with one live check against JPL and the website. (436 lines) |
| `test_retrograde.py` | - the rule that says which bodies are retrograde (retrograde.py, L-574), on the real object list, the real stores and planted faults, with no network. Each check that can be planted is run against its fault and must catch it. (763 lines) |
| `test_worksheet_keys.py` | Round trip: every annotated site mints a key that resolves back. (301 lines) |
| `worksheet_key_aliases.py` | Retired worksheet keys and what replaced them. (67 lines) |

---

*Generated by `module_atlas.py` -- Paloma's Orrery Developer Tools. For function-level detail, dependencies, and consumers, see `MODULE_ATLAS.md`.*
