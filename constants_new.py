"""
constants_new.py - Verified numeric constants for Paloma's Orrery.

Single source of truth for all physical constants, orbital periods,
body radii, and color mappings. Every propagating constant has a
source citation and verification date. Derived values are computed
from primary constants -- never hardcoded independently.

Import from this module. Do not redefine these values locally.
See provenance_scanner.py for audit, module_atlas.py for consumers.

Verification process (April 2026):
    1. Claude sourced constants from IAU resolutions and NASA fact sheets
    2. Google Gemini reviewed all values against authoritative sources
    3. Gemini caught two errors Claude introduced during verification:
       - Arrokoth radius: 0.0088 km (8.8 m!) -> 9.95 km (actual mean)
       - Parker closest approach: 8.86 R_sun (surface altitude)
         -> 9.86 R_sun (from Sun center, consistent with shell radii);
         perihelion number corrected from 21 to 22
    4. Tony integrated corrections and made final decisions

Revised 2026-04-16 by Anthropic's Claude Opus 4.6 and Google Gemini:
    - CENTER_BODY_RADII convention changed from volumetric mean to
      hybrid (equatorial for major planets, volumetric for small
      bodies). Rationale: shell modules scale by R_body as a unit
      of measure (e.g. 5.9 R_J for Io torus), and planetary-science
      literature cites these fractions against equatorial radii.
      Volumetric mean introduced silent ~2.3% position errors.
    - Parker Solar Probe closest approach: 8.86 -> 9.86 R_sun was
      correctly applied; this revision does not affect Parker.    

Lesson: Verification by the same AI that generated the value is not
verification. Cross-AI review (Mode 7) is load-bearing for facts.

Role: data
Domain: orrery

Module updated: April 2026 with Anthropic's Claude Opus 4.6
Reviewed: April 2026 by Google Gemini (Mode 7 cross-verification)

Module updated: August 20, 2026 with Anthropic's Claude Opus 5 (L-210 reconciliation; see the Resolved legs on the affected rows)
Module updated: August 21, 2026 with Anthropic's Claude Opus 5 (L-209: DeForest 2014 rehomed to ALFVEN_SURFACE_RADII, and its figure corrected from 17 to the published 15 R_sun)
Module updated: July 2026 with Anthropic's Claude Sonnet 5 (L-162: 14
remaining CENTER_BODY_RADII bodies promoted to named constants; value
and citation carried forward unchanged from each dict entry)
Module updated: August 25, 2026 with Anthropic's Claude Opus 5 (L-247:
the five migrated Sgr A* and galactic-scale constants sourced against
three independent returns. GM_SUN_SI and SGR_A_DISTANCE_PC added as
sourced primaries; SOLAR_MASS_KG and SGR_A_DISTANCE_LY derived from
them; PARSEC_TO_AU given its exact definitional value; SGR_A_MASS_SOLAR
advanced from the 2019 to the 2022 GRAVITY determination under the
epoch policy recorded in the section header)
Module updated: August 25, 2026 with Anthropic's Claude Opus 5 (L-247:
annotation repair only, no value moves -- continuation lines marked,
four Resolved legs added, an invented Superseded label retired into
Review-note, and an UNMATCHED cross-check on SGR_A_DISTANCE_PC removed)
Module updated: August 26, 2026 with Anthropic's Claude Opus 5
(L-253: two figures removed from EARTH_D660_DEPTH_KM's Note that
the Ishii 2019 reference beside them does not support. The Note
keeps the qualitative statement; the figures and their candidate
papers move to the ledger, which is outside the audit)
Module updated: August 26, 2026 with Anthropic's Claude Opus 5
(L-249: Earth's four interior boundary radii added as sourced
primaries with derived shell fractions. Tony's ruling of the same
day -- the original radius fractions were approximate values taken
by hand, not declared drawing choices, so every one of them derives
from the sourced radius and constants_new.py is the only store.
Derived quotients are held at full float precision and REPORTED
to the significant figures their least precise input supports)
Module updated: September 12, 2026 with Anthropic's Claude Opus 5
(L-305 Gap item 4: Earth's magnetosphere rebuilt on two published
models. Fifteen rows added -- three declared solar wind conditions,
Shue et al. (1998)'s eight magnetopause coefficients, Jelinek et al.
(2012)'s three bow shock parameters and the bow shock cut angle. The
two standoffs are superseded and are now derived from those rows
rather than typed. A Lugaz-midpoint derivation and a Farris & Russell
"Model form" miscitation are removed. Every row written here carries a
"# Unit:" line, the fifteenth comment key, per L-322 ruling 1)
Module updated: September 12, 2026 with Anthropic's Claude Opus 5
(L-325: the two derived rows now STORE the figure they already said
to report -- 10.25 and 13.51 -- rather than the arithmetic result.
test_derived_figures.py recomputes each from the inputs its Status
line names and fails when the rounding stops holding)
Module updated: September 22, 2026 with Anthropic's Claude Opus 5
(L-322 Stage C2: Earth's magnetosphere rows get their figure counts and
reads, and the Earth slice closes. The two standoffs are arithmetic
again; the L-325 entry above describes the version of
test_derived_figures.py that Tony's withdrawal of 2026-09-16 replaced,
so its last sentence no longer describes anything that runs. Earth's
dipole tilt is computed from six IGRF-13 coefficient rows (the typed 9.6
was in no epoch of that model) with its rate beside it, the outer
belt's drawn peak is a declared midpoint over two band rows, four
kilometre and AU rows let the magnetosphere hovers print served numbers,
and DEG_PER_RAD joins as an exact conversion. Five rows leave the
retired "dimensionless" token for tokens that name the quantity)
Module updated: September 23, 2026 with Anthropic's Claude Opus 5.5
(L-322 Stage D, patch D2: Earth's sidereal rotation period is derived
from the rotation rate through an exact S_PER_HOUR row; Earth's pole
rows are the frame's own axis, drawn only when the pole of the scene's
date cannot be fetched; the frame's defining obliquity is stored in
arcseconds, the form Horizons prints, and is never Earth's tilt; and the
planet_poles dict moves here from idealized_orbits.py, with its false
cross-check sentence removed)
Module updated: September 25, 2026 with Anthropic's Claude Opus 5.5
(L-322 Stage D, patch D8: four magnetotail rows. The end of flaring and
the tail's width are measured, from Slavin et al. (1985) with their
stated uncertainties; the drawn radius and the drawn end are declared,
and carry the three rules the orrery's tail drawing adds -- round, a
straight line from Shue's cut to the end of flaring, and a stop at the
observed reach. They replace five numbers chosen by eye in
earth_visualization_shells.py)
Module updated: September 28, 2026 with Anthropic's Claude Opus 5.5
(L-322 Stage D, patch D17: the Sun's nominal radius, the chromosphere's
depth and radius gain units and figure counts, and the top of the
chromosphere gets its own row, CHROMOSPHERE_TOP_KM, 698,000 km. The
chromosphere's radius counts to 1.003 solar radii under
provenance-discipline 2.21's scaling rule.)
Module updated: September 27, 2026 with Anthropic's Claude Opus 5.5
(L-322 Stage D, patch D15: the seven exact rows a display prints state
their print count on their "# Figures:" line, directly after "exact --",
from the digits each was defined or chosen with. The trailing .0 each
is typed with is Python's, not a figure (provenance-discipline 2.20,
Rule 2).)
Module updated: September 28, 2026 with Anthropic's Claude Opus 5.5
(L-345, patch L322_D_19a: the tops of the lower and upper atmosphere
gain kilometre rows, EARTH_STRATOPAUSE_RADIUS_KM (6428 km) and
EARTH_THERMOPAUSE_RADIUS_KM (6980 km), each Earth's radius plus the
altitude. The export works out their values in Earth radii and AU, so
the gallery can point at them; the two _RADII rows become conversions
of them at D20.)
Module updated: September 28, 2026 with Anthropic's Claude Opus 5.5
(L-345, patch L322_D_20: the fifteen names that were a row's value in
another unit stop being rows. Each keeps its name, its unit and its
expression -- rewritten over its one source row where it was a sum or
chained through another conversion -- and carries "# Conversion: of
<ROW>" instead of a count, a status and a source of its own. Every value
is unchanged to the last bit. The frame note and EARTH_MEAN_RADIUS_KM's
note now say the crust is drawn at the mean radius.)
Module updated: October 5, 2026 with Anthropic's Claude Opus 5.5
(L-389: notes on the two atmosphere tops and the two LEO edges say why
each is the equatorial radius plus its altitude, Tony's reading of
2026-10-05; the frame note no longer reads a consequence of the
2026-09-28 crust ruling as the ruling itself; the LEO outer edge's
stale note is corrected. L-292: the geocorona row's note says the
orrery now draws it. No value changes.)
Module updated: October 6, 2026 with Anthropic's Claude Opus 5.5
(L-420: Sgr A*'s position on the sky, SGR_A_STAR_RA_ICRS_ARCSEC and
SGR_A_STAR_DEC_ICRS_ARCSEC, read from Liu, Zhu and Hu, arXiv:1110.6268,
eq. (8), with their degree rows derived. The Star Background marks it
as the direction of the galactic centre.)
Module updated: October 10, 2026 with Anthropic's Claude Opus 5.5
(L-421, the inner Oort cloud as a tilted disk: rows read from Nesvorny
et al. (2025), arXiv:2502.11252v1 -- where the disk gives way to the
round outer cloud, its tilt, the ecliptic's node in galactic longitude,
the two arms' argument-of-perihelion bands and Fig. 3's caption ranges
-- and three declared rows: the reading of Fig. 3 the Hills cloud is
drawn from, its two cell sizes, and the drawn orbits' eccentricity.)
Module updated: October 11, 2026 with Anthropic's Claude Opus 5.5
(L-431, orbital periods from JPL, build 1: D_PER_JULIAN_YEAR, an exact
conversion read from the IAU Style Manual, so the period's years and its
one-year test step go through a row; a note above KNOWN_ORBITAL_PERIODS
says it is now the last fallback for showing a period. No value changes.)
Module updated: October 12, 2026 with Anthropic's Claude Opus 5.5
(L-401, the distance digits, build 1: DE430_MOON_POSITION_PLACE_KM, the
place the 2014 report's "known to submeter accuracy" reports to, read in
its abstract, and S_PER_DAY, an exact conversion read from NIST SP 811,
which the body hover's speed goes through; and the Voyagers' predicted
pointing uncertainties, four rows read from their Horizons data sheets,
the only spacecraft sheets of the 26 the orrery draws that state one.
No value changes.)
Module updated: October 17, 2026 with Anthropic's Claude Opus 5.5
(the Sun's numbers, L-228, L-411, L-386 and L-371: the Alfven
surface's usual range as two rows and the coronagraph floor as a row,
from Cranmer et al. (2023) and DeForest, Howard and McComas (2014); the
core's radius and the photosphere's thickness and temperature from
Hathaway's NASA/Marshall pages, and the radiative zone's edge as a
measured row from Delahaye and Pinsonneault; Parker Solar Probe's
closest approach as its altitude, its distance from the centre derived;
the termination shock's range (Treumann and Jaroschek), Voyager 2's
crossing (NASA SVS) and the wind's speed either side (Li, Wang and
Richardson); the chromosphere's depth re-homed to an open source.
CORE_AU, RADIATIVE_ZONE_AU, SOLAR_RADIUS_AU and PARKER_CLOSEST_RADII
are conversions of their rows.)
Module updated: October 18, 2026 with Anthropic's Claude Opus 5.5
(L-411 follow-up: Voyager 2's termination-shock crossing is read from
Li, Wang and Richardson (2008), the paper its wind speeds come from, on
Tony's word; the chromosphere's two citations are separated.)
Module updated: October 18, 2026 with Anthropic's Claude Opus 5.5
(L-455, Earth's share of the typed numbers: twelve rows for numbers the
website's Earth words typed -- the inner core's temperature, the crust's
two thicknesses, the surface's coldest and hottest records, the
troposphere's height and its two temperatures, the thermosphere's
temperature, Apophis's 2029 height, and the two low-orbit periods worked
out from the edges -- and S_PER_MINUTE, the exact conversion the periods
go through. Each measured row was read from an open page today.)
Module updated: October 20, 2026 with Anthropic's Claude Opus 5.5
(L-410 with L-131, the Sun's two fades: the corona's density model, three
rows from Mann et al. (2023), with Boltzmann's constant and the proton's
mass from CODATA 2022; the corona's temperature from NASA; the dust
cloud's shape, seven rows from Kelsall et al. (1998); the dust-free and
depletion zones from Lamy et al. (2022); where the dust comes from,
three rows from Nesvorny et al. (2010). Each read 2026-10-19 from an
open copy; citations approved by Tony.)
Module updated: October 21, 2026 with Anthropic's Claude Opus 5.5
(L-456, what a visitor reads: the open address of the copy read goes on
the Source line of 63 rows, the Sun's and Earth's, each re-opened this
day and given a Read line; PREM's three rows re-homed to the model's
open tabulation; the Roche limit re-homed to Rappaport et al. (2013).)
Module updated: October 21, 2026 with Anthropic's Claude Opus 5.5
(L-460: CORONA_BASE_HEIGHT_KM, where the corona begins, 3,000 km above
the photosphere, from Mann et al. (2023), Sect. 2, read this day; with
CORONA_BASE_KM from the Sun's centre and CORONA_BASE_RADII. The
corona's dots and the streamer belt start there.)
Module updated: October 22, 2026 with Anthropic's Claude Opus 5.5
(L-434: no value changed. GALACTIC_NORTH_POLE_RA_J2000_DEG's Declared
note names where the tide is now placed, galactic_tide_sampler.py.)
Module updated: October 22, 2026 with Anthropic's Claude Opus 5.5
(L-465, the Sun's rotation axis on the website: SUN_POLE_RA_J2000_DEG
and SUN_POLE_DEC_J2000_DEG, the Sun's pole as rows of its own, which
planet_poles now reads; SUN_ROTATION_RATE_DEG_PER_DAY from NASA NAIF's
pck00011, read this day; DEG_PER_TURN; and two derived rows the website
prints, SUN_SIDEREAL_ROTATION_PERIOD_D and SUN_EQUATOR_TILT_DEG.)
Module updated: October 24, 2026 with Anthropic's Claude Opus 5.5
(L-470: no value changed. Two comments on C/2025 K1's piece C no longer
call it bound: JPL's e of 0.999994, give or take 0.00003, cannot tell.)
Module updated: October 26, 2026 with Anthropic's Claude Opus 5.5
(L-491: nine comet nucleus sizes, each sourced to a page opened that
day, in a section of their own; they replace a table typed from memory
in comet_visualization_shells.py.)
Module updated: October 27, 2026 with Anthropic's Claude Opus 5.5
(L-465 (a), the orrery's Sun axis hover: four new rows, the latitude the
Sun's adopted period is taken at, its turn at the equator and near the
poles, and the Carrington rotation's turn as seen from Earth; the NASA
Sun Fact Sheet joins the citations of the rate and the pole. No value
changed.)
Module updated: October 28, 2026 with Anthropic's Claude Opus 5.5
(L-443: the main asteroid belt, a section of its own: JPL's MBA class
limits, the brightness cut, two counts and three spread tables measured
from 5,429 of JPL's main-belt orbits, for main_belt_sampler.py.)
Module updated: November 2, 2026 with Anthropic's Claude Opus 5.5
(L-411, the Sun's eight: five rows the Sun room prints, the centre's
temperature and density and the convection zone's base from Bahcall,
Pinsonneault and Basu (2001), the chromosphere's bottom and top from
Carlsson (2007); NASA/Marshall's temperature words come off three
Source lines.)
Module updated: November 18, 2026 with Anthropic's Claude Opus 5.5
(L-297, the Lagrange points: color_map turns a name shown into its
colour key by celestial_objects.COLOR_KEY_BY_NAME before the table is
read, so the eight points keep their colours under their new names.)
Module updated: November 19, 2026 with Anthropic's Claude Opus 5.5
(L-432: color_map() moved to orrery_colors.py, a drawing module, and
re-exported here by one import; the name map of the line above went
with it, as the table now holds the eight points' names shown.)
Module updated: December 1, 2026 with Anthropic's Claude Opus 5.5 (L-558:
the four class-evidence rows for Jupiter's eight moons, added Nov 30,
removed by Tony's ruling of Dec 1, 12:23; a breadcrumb stands where they
were.)
Module updated: December 4, 2026 with Anthropic's Claude Opus 5.5 (L-574:
planet_spin_sense, the sign of each moon-bearing planet's spin from NAIF,
read by retrograde.py to check its sentence.)
Module updated: December 5, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Uranus's fold, Part 3: planet_poles['Uranus'] corrected to the IAU's and
NAIF's 257.311, -15.175; five rows URA182_<MOON>_POSITION_PLACE_KM at 100
km; notes on the DE430 rows for Jupiter, Saturn and Uranus as served
(L-564), and the rows' header no longer lists them as still to be read.)
Module updated: December 6, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Neptune's fold, Part 3: planet_poles['Neptune'] corrected to the IAU's
full expression at 2026-12-06, 299.505, 42.961, by NAIF's pck00011; a
note on DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM for Neptune as
served (L-564); Neptune stays on the header's "Still to be read".)
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
the surfaces: MARS_MEAN_RADIUS_KM added, 3389.50 +/- 0.2 km from JPL's
Planetary Physical Parameters, the radius Mars's crust is drawn at;
MARS_RADIUS_KM unchanged, by Tony's ruling of that day. The eight
radius rows the surfaces print -- Mercury, Venus, Mars, Jupiter's two,
Saturn, Uranus, Neptune, Pluto -- brought to the row standard, each read
on its page that day; Mercury's 2439.7 corrected to 2439.4 km, the
mean radius of Archinal et al. 2018, Table 4. And the "L-558 surfaces
block": 56 rows, one for each figure the approved words print, each
read on its page that day.)
Module updated: December 23, 2026 with Anthropic's Claude Opus 5.6 (L-588):
the "L-588 block", 17 rows for the figures the new words of Earth's crust
and the Sun's photosphere print.
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-588):
four rows gone, the website's old figures for the crust's thickness on land
and under the ocean and for the photosphere's thickness and temperature,
once nothing on the website pointed at them.
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-600: Earth's mean
radius is JPL's, 6371.0084 km, and its polar radius the IAU report's,
6356.7519 km; the Moon's distance and radius rest on JPL's own tables, and
the Moon's radius joins the export; the Sun's adopted latitude is said to be
the fact sheet's description of its own period.)
Module updated: December 24, 2026 with Anthropic's Claude Opus 5.6 (L-610: the
year added to five papers' Source lines; no value moves).
Module updated: December 25, 2026 with Anthropic's Claude Opus 5.6 (L-529,
Mercury's pole as two rows from NAIF's pck00011, which planet_poles now
reads, where 61.45 was typed for 61.4155.)
Module updated: December 25, 2026 with Anthropic's Claude Opus 5.6 (L-529,
L-177): Mercury's mass, orbit, sodium tail and Hill sphere, 14 rows.
"""

import math
import numpy as np
from datetime import datetime, timedelta

# L-322 Stage C2: the store's expressions call math, not numpy. A numpy
# function returns a numpy scalar, and a comparison on one gives a numpy
# boolean, which plotly refuses where it wants True or False -- found when
# Earth's dipole cone stopped building in the live-dispatch test. Every
# value here stays a plain Python float, as every value was before the
# first expression that called a function.


# ============================================================
# FUNDAMENTAL CONSTANTS (IAU-defined, exact)
# ============================================================

KM_PER_AU = 149597870.7
# Unit: km
# Status: measured V_CROSS_CHECKED 2026-09-19 -- belongs to no body's slice; it
# Status+: is visited with Earth's because the Hill sphere needs it.
# Figures: exact -- IAU 2012 Resolution B2 fixes 1 au at 149 597 870 700 m
# Figures+: exactly, so every digit is known.
# Read: Resolution B2, "on the re-definition of the astronomical unit of
# Read+: length", IAU 2012 resolutions text, 2026-09-19, Claude Opus 5
# Read+: Re-read in the IAU's own PDF of the 2012 resolutions, the address
# Read+: on the Source line, 2026-10-21, Claude Opus 5.5: "that the
# Read+: astronomical unit be re-defined to be a conventional unit of
# Read+: length equal to 149 597 870 700 m exactly".
# Source: IAU 2012 Resolution B2,
# Source+: https://www.iau.org/static/resolutions/IAU2012_English.pdf --
# Source+: exact definition
# Ref: https://syrte.obspm.fr/IAU_resolutions/Res_IAU2012_B2.pdf
# Also: https://nssdc.gsfc.nasa.gov/planetary/factsheet/fact_notes.html
# Cross-checked: Claude 2026-08-02 -- IAU B2 (worksheet_claude_constants_new.md)
# Cross-checked: GPT 2026-08-02 -- IAU B2 (constants_new_citation_verification_gpt.md)
# Note: 1 AU = 149,597,870,700 m exactly. We use km (divide by 1000).

PARSEC_TO_AU = 206264.806247096
# Unit: au
# Status: measured V_CROSS_CHECKED 2026-10-04 -- belongs to no body's slice;
# Status+: visited with the Sun's because the Sun's gravitational reach is
# Status+: stated in parsecs (L-371).
# Figures: exact -- the notes to IAU 2015 Resolution B2 define one parsec
# Figures+: as exactly 648000/pi au; the literal carries 15 figures of that
# Figures+: irrational number.
# Read: sec. 5 and the appendix's item 2, Prsa et al. (2016), AJ 152, 41,
# Read+: arXiv:1605.09788, 2026-10-04, Claude Opus 5.5
# Note: DEFINED, not measured. One parsec is the distance at which one
# Note+: astronomical unit subtends one arcsecond, so the value is
# Note+: exactly 648000/pi au and no source publishes it as a
# Note+: measurement.
# Derived: 648000 / pi = 206264.80624709636...
# Derived+: Previous hardcoded value was 206265.0 (consistent to 6 sig
# Derived+: figs; relative error 9.39e-07). The trailing .0 asserted a
# Derived+: tenth-of-an-au precision the number did not have -- the
# Derived+: true fourth decimal is 8, not 0.
# Source: IAU 2015 Resolution B2; the exact relation is restated in
# Source+: Prsa et al. (2016), AJ 152, 41,
# Source+: doi:10.3847/0004-6256/152/2/41.
# Cross-checked: Claude 2026-08-25 -- IAU 2015 B2 (worksheet_claude-opus-5_L247_sgr_a_constants_20260825.md)
# Cross-checked: GPT 2026-08-25 -- IAU 2015 B2 (worksheet_gpt-5.6-sol_L247_sgr_a_constants_20260825.md)
# Cross-checked: Gemini 2026-08-25 -- IAU 2015 B2 (worksheet_gemini-2.5-pro_L247_sgr_a_constants_20260825.md)
# Resolved: worksheet_gpt-5.6-sol_L247_sgr_a_constants_20260825.md constants_new.py::PARSEC_TO_AU -- rounded 206265.0 replaced by the exact IAU definition 648000/pi (L-247)
# Note: written as a literal rather than as 648000.0/math.pi, following
# Note+: SPEED_OF_LIGHT_KM_S, which is equally exact by definition and
# Note+: equally written out. A math.pi expression would also be
# Note+: unreadable to constants_change_report.py's DERIVED case, which
# Note+: accepts only names tracked in this file.
# Note: this value carries the whole star pipeline once L-248 lands.
# Note+: PARSEC_TO_AU / AU_PER_LIGHT_YEAR is 3.2615637772 with the
# Note+: exact parsec and was 3.2615668 with the rounded one; the
# Note+: literal 3.26156 that L-248 sweeps is closer to the first.
# Note: moved here from the galactic-centre block on 2026-10-04 (L-371),
# Note+: so that KM_PER_PARSEC below and the Sun's rows can use it.

KM_PER_PARSEC = PARSEC_TO_AU * KM_PER_AU
# Unit: km
# Conversion: of PARSEC_TO_AU -- computed from that row, which carries the
# Conversion+: source and the count. This is the row that defines the "pc"
# Conversion+: token in constants_tokens.py (L-371, 2026-10-04).

SUN_RADIUS_KM = 695700.0
# Unit: km
# Status: measured V_CROSS_CHECKED 2026-08-02
# Figures: exact -- prints 4, the definition's own digits (6.957 x 10^5
# Figures+: km). IAU 2015 Resolution B3 defines the nominal solar radius
# Figures+: as exactly 6.957 x 10^8 m, a conversion constant, so every
# Figures+: digit is known; the .0 is Python's (Rule 2).
# Source: IAU 2015 Resolution B3 -- nominal solar radius,
# Source+: https://www.iau.org/common/Uploaded%20files/IAUGA2015-Resolution-B3-recommended-nominal-conversion.pdf
# Read: "Resolution B3 on recommended nominal conversion constants for
# Read+: selected solar and planetary properties", Recommends 3, Solar
# Read+: conversion constants: 1 R_sun^N = 6.957 x 10^8 m; the IAU's PDF,
# Read+: 2026-10-21, Claude Opus 5.5. Gemini 4 (medium) quoted the same line
# Read+: there (worksheet_gemini4_medium_l456_sun_20261020.md, S5).
# Ref: Prsa et al. 2016, AJ 152:41 (arXiv:1605.09788)
# Also: https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html
# Cross-checked: Claude 2026-08-02 -- IAU B3 (worksheet_claude_constants_new.md)
# Cross-checked: GPT 2026-08-02 -- IAU B3 (constants_new_citation_verification_gpt.md)
# Note: This is the IAU nominal value (conversion constant), not a
# Note+: measurement. The measured photospheric radius is ~696,340 km
# Note+: (Haberreiter et al. 2008). Use nominal for all calculations.

EARTH_EQUATORIAL_RADIUS_KM = 6378.1366
# Unit: km
# Status: measured V_CROSS_CHECKED 2026-09-19
# Figures: 8 -- uncertainty 0.0001 km. IERS gives 6378136.6 m with an
# Figures+: uncertainty of 0.1 m, so the last significant digit is the tenth
# Figures+: of a metre. The field at the head of this line is that 0.1 m in
# Figures+: this row's own unit, so test_derived_figures.py can read it
# Figures+: (L-322 C2); the words after it are unchanged.
# Read: Table 1.1 "IERS numerical standards", IERS Technical Note 36
# Read+: p. 18, 2026-09-19, Claude Opus 5
# Read+: Re-read at the IERS Conventions Centre's copy, the address on the
# Read+: Source line, 2026-10-21, Claude Opus 5.5: the same table line.
# Source: IERS Conventions (2010), Petit & Luzum (eds.), IERS Technical
# Source+: Note No. 36, Table 1.1, https://iers-conventions.obspm.fr/content/tn36.pdf
# Ref: Prsa et al. 2016, AJ 152:41 (arXiv:1605.09788)
# Also: https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html
# Note: IERS publishes 6378136.6 +/- 0.1 m. IAU B3's 6.3781e6 m is an
# Note+: exact nominal conversion constant, not a measurement, and the two
# Note+: differ by 36.6 m.
# Resolved: worksheet_claude-opus-5_pilot_constants_new_20260818.jsonl constants_new.py::EARTH_EQUATORIAL_RADIUS_KM -- Source moved from IAU B3 to IERS and the value taken to IERS precision (L-210)
# Cross-checked: Claude 2026-08-02 -- IAU B3 / IERS (worksheet_claude_constants_new.md)
# Cross-checked: GPT 2026-08-02 -- IAU B3 / IERS (constants_new_citation_verification_gpt.md)

EARTH_POLAR_RADIUS_KM = 6356.7519
# Unit: km
# Status: measured V_SOURCED 2026-12-24
# Figures: 8 -- uncertainty 0.0001 km.
# Read: Archinal et al. 2018, Table 4 "Size and shape parameters of the
# Read+: planets", Earth, Polar radius: "6356.7519 +/- 0.0001", and the
# Read+: table's note (b): "These values for the Earth are for comparison
# Read+: only." 2026-12-24, Claude Opus 5.6.
# Source: Archinal, B.A. et al. 2018, "Report of the IAU Working Group on
# Source+: Cartographic Coordinates and Rotational Elements: 2015", Celest.
# Source+: Mech. Dyn. Astr. 130:22, Table 4: Earth's polar radius, 6356.7519
# Source+: +/- 0.0001 km, https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/files/WGCCRE2015reprint.pdf
# Corrected: 2026-12-24 -- 6356.752 -> 6356.7519 (L-600). 6356.752 was a
# Corrected+: fact sheet's, a page naming no source. The two cross-checks of
# Corrected+: 2026-08-02 went with it: they had checked the old figure and
# Corrected+: the old citation.
# Note: the same figure follows from the equatorial radius and flattening
# Note+: of EARTH_EQUATORIAL_RADIUS_KM's table, 6378136.6 m x
# Note+: (1 - 1/298.25642) = 6356751.86 m, which agrees to a tenth of a
# Note+: meter. Not printed by either instrument.

# ============================================================
# EARTH INTERIOR BOUNDARIES (L-249)
# ============================================================
# Each boundary is stored ONCE, here, as a radius from Earth's centre in
# km with its own source. The shell fraction beside it is derived. No
# consumer -- shell_configs.py, earth_visualization_shells.py, hover text
# or tooltip -- may carry a numeric copy of either.
#
# FRAME NOTE, and it is load-bearing. PREM's radii and the seismological
# depth scale are both referenced to a MEAN Earth of 6371.0 km. The
# orrery scales Earth's shells by EARTH_EQUATORIAL_RADIUS_KM (6378.1366),
# because that is what CENTER_BODY_RADII['Earth'] hands to
# build_sphere_shell(), and the equatorial radius is the Earth radius
# used as a unit. Dividing a sourced radius by the equatorial radius
# therefore draws each boundary at its correct ABSOLUTE radius. Since
# patch D20 (L-345, Tony's ruling of 2026-09-28) the crust is drawn at
# the mean radius, EARTH_MEAN_RADIUS_KM over the equatorial radius
# (6371.0084 since 2026-12-24, L-600: PREM's sphere to 8.4 meters),
# because Earth is drawn as a sphere and a sphere at the mean radius
# stays nearest sea level everywhere. The equatorial radius stays the
# standard Earth radius. One consequence follows, and it is not a rule
# of Tony's: an interior boundary's depth below the drawn crust is now
# its textbook depth. Heights above the crust are NOT mirrored. The
# atmosphere tops and the low Earth orbit edges are the equatorial
# radius plus their altitude, so each sits further above the drawn
# crust than its altitude, by the difference between the two radii.
# That is the cost of drawing Earth as a sphere, not an error (Tony,
# 2026-10-05, L-389; this note had read the consequence as the ruling
# and was corrected the same day). Until then the crust was drawn at 1.0, the equatorial radius,
# and every depth below it came out about 7 km greater -- the
# equatorial-versus-mean difference, not an error in either number.
# Radius is what PREM measures; depth is derived from it. Radius wins.
#
# PRECISION. The derivations below are held at FULL float precision in
# code -- rounding a derived constant would introduce error and would
# also make the rounded copy a second store of a value that lives here.
# What significant figures govern is REPORTING: every quotient stated in
# a comment, a hover string or a tooltip carries no more figures than its
# least precise input, and the figure count is named beside it so the
# next reader does not have to re-derive it.

EARTH_MEAN_RADIUS_KM = 6371.0084
# Unit: km
# Status: measured V_SOURCED 2026-12-24
# Figures: 8 -- uncertainty 0.0001 km.
# Read: Planetary Physical Parameters, the table's Earth row, Mean Radius
# Read+: column: "6371.0084 [ D ] +/-0.0001"; its column note: "Radius of a
# Read+: sphere with the equivalent volume of the planet." And its reference
# Read+: [D] itself, Archinal et al. 2018, Table 4, Earth, Mean radius:
# Read+: "6371.0084 +/- 0.0001", with the table's note (b): "These values
# Read+: for the Earth are for comparison only." Both 2026-12-24, Claude
# Read+: Opus 5.6.
# Source: JPL Solar System Dynamics, "Planetary Physical Parameters", the
# Source+: Earth row: mean radius 6371.0084 +/- 0.0001 km, the radius of a
# Source+: sphere with the planet's volume (its reference [D]: Archinal,
# Source+: B.A. et al. 2018, Celest. Mech. Dyn. Astr. 130:22).
# Source+: https://ssd.jpl.nasa.gov/planets/phys_par.html
# Corrected: 2026-12-24 -- 6371.0 -> 6371.0084 (L-600; Tony, Dec 24, shown
# Corrected+: three ways to print it: "1"). 6371.000 was a fact sheet's, a
# Corrected+: page naming no source.
# Note: the radius Earth's crust is drawn at since patch D20
# Note+: (shell_configs.py; Tony's ruling of 2026-09-28) -- see the frame
# Note+: note above. PREM and the seismological depth scale are quoted
# Note+: against a mean Earth of 6371 km, which this row meets to 8.4
# Note+: meters, finer than any depth they give. The Earth radius used as a
# Note+: unit stays the equatorial one.

EARTH_INNER_CORE_KM = 1221.5
# Unit: km
# Status: measured V_SOURCED 2026-09-19
# Figures: 5 -- PREM Table I gives the inner-core boundary as 1221.5 km.
# Read: Table I, "Preliminary reference Earth model", Phys. Earth Planet.
# Read+: Inter. 25:297-356, p. 308, 2026-09-19, Claude Opus 5
# Read+: The 1981 paper is walled (Caltech's record of it is metadata
# Read+: only). Its tabulation was read instead, 2026-10-21, Claude Opus
# Read+: 5.5, at the address on the Source line: Table A.1, "Preliminary
# Read+: Reference Earth Model (isotropic version)", attributed to "the
# Read+: Preliminary Reference Earth Model (PREM) of Dziewonski and
# Read+: Anderson (1981)", radius 1221.5 km on two rows, the boundary. The
# Read+: page names no book or author; its address is P. Shearer's at UCSD
# Read+: (L-456, The Access Standard: re-home to an open copy of the same
# Read+: result).
# Source: Dziewonski, A. M. & Anderson, D. L. (1981), "Preliminary
# Source+: reference Earth model", Phys. Earth Planet. Inter. 25:297-356;
# Source+: the model's tabulation, open: the appendix "The PREM Model",
# Source+: Table A.1, https://igpppublic.ucsd.edu/~shearer/ED2/appendices.pdf
# Source+: -- inner core boundary (ICB) at r = 1221.5 km.
# Note: the shell previously carried radius_fraction 0.19, an
# Note+: approximate value taken by hand when the shells were first
# Note+: drawn (Tony's account, 2026-08-26). It drew 1211.8 km.
EARTH_INNER_CORE_RADII = EARTH_INNER_CORE_KM / EARTH_EQUATORIAL_RADIUS_KM
# Unit: r_earth
# Conversion: of EARTH_INNER_CORE_KM -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).

EARTH_OUTER_CORE_KM = 3480.0
# Unit: km
# Status: measured V_SOURCED 2026-09-19
# Figures: 5 -- PREM Table I prints 3480.0, and a trailing zero after the
# Figures+: decimal point is significant when it is within the source's
# Figures+: reporting resolution. That table reports every boundary radius
# Figures+: to 0.1 km, so the zero is within it and counts. Corrected
# Figures+: 2026-09-19 from 4: the old line said the zero was the table's
# Figures+: padding and did not count, which is a rule this project never
# Figures+: made. See Wikipedia, Significant figures, the trailing-zeros
# Figures+: clause, which Tony named as the reference.
# Read: Table I, "Preliminary reference Earth model", Phys. Earth Planet.
# Read+: Inter. 25:297-356, p. 308, 2026-09-19, Claude Opus 5
# Read+: The 1981 paper is walled (Caltech's record of it is metadata
# Read+: only). Its tabulation was read instead, 2026-10-21, Claude Opus
# Read+: 5.5, at the address on the Source line: Table A.1, "Preliminary
# Read+: Reference Earth Model (isotropic version)", attributed to "the
# Read+: Preliminary Reference Earth Model (PREM) of Dziewonski and
# Read+: Anderson (1981)", radius 3480.0 km on two rows, the boundary. The
# Read+: page names no book or author; its address is P. Shearer's at UCSD
# Read+: (L-456, The Access Standard: re-home to an open copy of the same
# Read+: result).
# Source: Dziewonski & Anderson (1981), PREM, Phys. Earth Planet. Inter.
# Source+: 25:297-356; the model's tabulation, open: the appendix "The PREM Model",
# Source+: Table A.1, https://igpppublic.ucsd.edu/~shearer/ED2/appendices.pdf
# Source+: -- core-mantle boundary (CMB) at r = 3480 km.
# Note: the NASA Earth Fact Sheet lists a core radius of 3485 km. PREM is
# Note+: preferred because the other three boundaries in this nested
# Note+: stack are PREM's, and mixing reference models across one stack
# Note+: is the class of inconsistency this migration exists to remove.
# Note+: The 5 km difference is below the drawn resolution either way.
EARTH_OUTER_CORE_RADII = EARTH_OUTER_CORE_KM / EARTH_EQUATORIAL_RADIUS_KM
# Unit: r_earth
# Conversion: of EARTH_OUTER_CORE_KM -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).

EARTH_D660_DEPTH_KM = 660.0
# Unit: km
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 2 -- uncertainty 10 km. The global average depth is 660 +/- 10
# Figures+: km, so the last significant digit is the tens place. The
# Figures+: trailing zero is not significant; the +/- 10 km is the Source
# Figures+: line's. The field at the head of this line is that 10 km,
# Figures+: written so test_derived_figures.py can read it (L-322 C2).
# Read: Ishii et al. (2018), "Complete agreement of the post-spinel
# Read+: transition with the 660-km seismic discontinuity", Sci. Rep.
# Read+: 8:6358, results section -- "the global average depth of the
# Read+: discontinuity is 660 +/- 10 km", 2026-09-19, Claude Opus 5;
# Read+: re-read for the title, authors, DOI and section through the open
# Read+: PMC copy, 2026-10-17, Claude Opus 5.5.
# Read+: Re-read 2026-10-21, Claude Opus 5.5 at Scientific Reports' own
# Read+: open page, where the DOI resolves: "the global average depth of
# Read+: the discontinuity is 660 +/- 10 km".
# Source: Ishii, T., Huang, R., Fei, H. et al. (2018), "Complete agreement
# Source+: of the post-spinel transition with the 660-km seismic
# Source+: discontinuity", Sci. Rep. 8:6358, https://doi.org/10.1038/s41598-018-24832-y
# Source+: -- section "New results of the post-spinel transition pressure in
# Source+: complete agreement with the discontinuity depth": the global
# Source+: average depth of the discontinuity is 660 +/- 10 km.
# Access: open full text, https://pmc.ncbi.nlm.nih.gov/articles/PMC5910398
# Access+: (2026-10-17).
# Ref: Ishii, T., Huang, R., Myhill, R. et al. (2019), "Sharp 660-km
# Ref+: discontinuity controlled by extremely narrow binary post-spinel
# Ref+: transition", Nature Geoscience 12:869-872.
# Note: the 660-km seismic discontinuity, where ringwoodite dissociates
# Note+: to bridgmanite plus ferropericlase. Until 2026-10-17 (L-450) the
# Note+: Source line was this sentence and named no work; the paper was
# Note+: only in the website's note.
# Note: a GLOBAL AVERAGE, not a constant depth. The boundary is not
# Note+: uniform: it lies deeper where the mantle is colder and shallower
# Note+: where it is warmer. The shell is drawn at one radius because a
# Note+: sphere is what the renderer draws, and no figure for that
# Note+: variation is stated anywhere in this codebase, because none has
# Note+: been sourced.
# Review-note: single leg (Claude, 2026-08-26). A second independent
# Review-note+: cross-check is owed before this row counts as confirmed.
# Review-note+: Two figures for the variation, and the papers that may
# Review-note+: support them, are held in L-253 -- unsourced, unused, and
# Review-note+: deliberately not restated here or the breadcrumb would
# Review-note+: itself read as a citation for this value.

EARTH_LOWER_MANTLE_KM = EARTH_MEAN_RADIUS_KM - EARTH_D660_DEPTH_KM
# Derived: 6371.0084 - 660 = 5710 km -- the OUTER boundary of the lower
# Derived+: mantle shell, which is the 660 discontinuity. A SUBTRACTION is
# Derived+: governed by decimal places, not significant figures. Corrected
# Derived+: 2026-09-19: the old line said 660 was good to units and read off
# Derived+: 5711. It is good to TENS -- its source gives 660 +/- 10 km --
# Derived+: so the difference is good to tens and the value is 5710 km.
# Unit: km
# Status: derived -- inherits EARTH_MEAN_RADIUS_KM, EARTH_D660_DEPTH_KM
# Figures: 3 -- 5710, the tens place, set by EARTH_D660_DEPTH_KM.
EARTH_LOWER_MANTLE_RADII = EARTH_LOWER_MANTLE_KM / EARTH_EQUATORIAL_RADIUS_KM
# Unit: r_earth
# Conversion: of EARTH_LOWER_MANTLE_KM -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).

EARTH_UPPER_MANTLE_KM = 6346.6
# Unit: km
# Status: measured V_SOURCED 2026-09-19
# Figures: 5 -- PREM Table I gives the crust/LID boundary as 6346.6 km.
# Read: Table I, "Preliminary reference Earth model", Phys. Earth Planet.
# Read+: Inter. 25:297-356, p. 308, 2026-09-19, Claude Opus 5
# Read+: The 1981 paper is walled (Caltech's record of it is metadata
# Read+: only). Its tabulation was read instead, 2026-10-21, Claude Opus
# Read+: 5.5, at the address on the Source line: Table A.1, "Preliminary
# Read+: Reference Earth Model (isotropic version)", attributed to "the
# Read+: Preliminary Reference Earth Model (PREM) of Dziewonski and
# Read+: Anderson (1981)", radius 6346.6 km on two rows, the boundary. The
# Read+: page names no book or author; its address is P. Shearer's at UCSD
# Read+: (L-456, The Access Standard: re-home to an open copy of the same
# Read+: result).
# Source: Dziewonski & Anderson (1981), PREM, Phys. Earth Planet. Inter.
# Source+: 25:297-356; the model's tabulation, open: the appendix "The PREM Model",
# Source+: Table A.1, https://igpppublic.ucsd.edu/~shearer/ED2/appendices.pdf
# Source+: -- base of the crust (Mohorovicic discontinuity) in
# Source+: the reference model, r = 6346.6 km.
# Note: the Moho is not a sphere. It lies about 5-10 km below ocean
# Note+: basins, 30-50 km below continents, and as deep as 70 km below
# Note+: young mountain belts. 6346.6 km is the reference global average
# Note+: and the shell's hover text says so rather than implying a
# Note+: precision the boundary does not have.
# Note+: It is 24.4 km below the mean radius (our arithmetic, in the
# Note+: Source line until 2026-10-17, L-450).
EARTH_UPPER_MANTLE_RADII = EARTH_UPPER_MANTLE_KM / EARTH_EQUATORIAL_RADIUS_KM
# Unit: r_earth
# Conversion: of EARTH_UPPER_MANTLE_KM -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).

# --- Earth exhibit block (L-291, 2026-09-07) -------------------------------
# The values below are what the Earth exhibit (interactive.html?exhibit=earth)
# renders and what the orrery's Earth shells draw. Until this block existed
# they were typed literals in earth_visualization_shells.py and
# shell_configs.py; the exhibit's served entry points at these names and the
# live store-drift run checks them by name. Migrating the shell modules onto
# these names is a follow-on patch, not this one.

EARTH_GM_KM3_S2 = 398600.4418
# Unit: km3_s2
# Status: measured V_SOURCED 2026-09-19
# Figures: 9 -- uncertainty 0.0008 km^3 s^-2. The tabulated uncertainty,
# Figures+: 8e5 m^3 s^-2 on 3.986004418e14, is about 2 parts in 1e9, so it
# Figures+: falls in the ninth figure. The field at the head of this line
# Figures+: is that 8e5 m^3 s^-2 in this row's own unit (L-322 C2).
# Read: Table 1.1 "IERS numerical standards", IERS Technical Note 36
# Read+: p. 18, 2026-09-19, Claude Opus 5
# Read+: Re-read at the IERS Conventions Centre's copy, the address on the
# Read+: Source line, 2026-10-21, Claude Opus 5.5: the same table line.
# Source: IERS Conventions (2010), IERS Technical Note 36, Table 1.1, https://iers-conventions.obspm.fr/content/tn36.pdf --
# Source+: geocentric gravitational constant GM_E = 3.986004418e14 m^3 s^-2
# Source+: (uncertainty 8e5 m^3 s^-2).
# Ref: https://iers-conventions.obspm.fr/content/tn36.pdf
# Note: the table gives m^3 s^-2; this row stores km^3 s^-2 (in the
# Note+: Source line until 2026-10-17, L-450).
# Note: TCG-compatible value as tabulated; the TT-compatible value differs
# Note+: in the ninth figure, below anything this file derives from it.
# Note+: Corrected 2026-09-19 -- the old line said TCB. Table 1.1's own footnote
# Note+: reads "The value for GM(Earth) is TCG-compatible."

EARTH_ROTATION_RATE_RAD_S = 7.292115e-5
# Unit: rad_s
# Status: measured V_SOURCED 2026-09-19
# Figures: 7 -- as printed.
# Read: Table 1.2 "Parameters of the Geodetic Reference System GRS80",
# Read+: IERS Technical Note 36 p. 19, 2026-09-19, Claude Opus 5
# Read+: Re-read at the IERS Conventions Centre's copy, the address on the
# Read+: Source line, 2026-10-21, Claude Opus 5.5: the same table line.
# Source: IERS Conventions (2010), IERS Technical Note 36, Table 1.2,
# Source+: https://iers-conventions.obspm.fr/content/tn36.pdf
# Source+: "Parameters of the Geodetic Reference System GRS80" -- nominal
# Source+: mean Earth angular velocity, 7.292115e-5 rad s^-1.
# Corrected: 2026-09-19 -- the old line said Table 1.1, which has no
# Corrected+: angular velocity in it. The value is unchanged; only the table
# Corrected+: is. In the Source line until 2026-10-17 (L-450).
# Ref: https://iers-conventions.obspm.fr/content/tn36.pdf

EARTH_GEOSTATIONARY_RADIUS_KM = (EARTH_GM_KM3_S2 / EARTH_ROTATION_RATE_RAD_S ** 2) ** (1.0 / 3.0)
# Derived: (398600.4418 / 7.292115e-5^2)^(1/3) = 42164.17 km -- the
# Derived+: circular orbit whose period is one sidereal rotation. The
# Derived+: rotation rate carries seven figures and the GM nine, so seven
# Derived+: is the count; report 42,164 km.
# Unit: km
# Status: derived -- inherits EARTH_GM_KM3_S2, EARTH_ROTATION_RATE_RAD_S
# Figures: 7 -- set by EARTH_ROTATION_RATE_RAD_S (7.292115e-5, 7). The
# Figures+: cube root damps rather than magnifies, so no figure is dropped.
# Source: as EARTH_GM_KM3_S2. IERS Conventions (2010), IERS Technical Note
# Source+: 36, Table 1.2 "Parameters of the Geodetic Reference System GRS80"
# Source+: -- nominal mean Earth angular velocity, 7.292115e-5 rad s^-1.
# Source+: NASA Earth Observatory, Riebeek (2009, page updated 2025-11-14),
# Source+: "Catalog of Earth Satellite Orbits", section High Earth Orbit,
# Source+: https://science.nasa.gov/earth/earth-observatory/catalog-of-earth-satellite-orbits/
# Source+: -- at 42,164 km from Earth's center the orbit matches Earth's
# Source+: rotation, so a satellite seems to stay over a single longitude;
# Source+: circular and over the equator, it is geostationary.
# Read: the NASA page, 2026-10-06, as the website's note recorded it.
# Note: the row's own Source since 2026-10-17 (L-452, Tony: "why drop the
# Note+: source?"). It is the two inputs' citations, then the NASA page the
# Note+: hover's sentence on keeping pace with Earth comes from, which until
# Note+: then was only in the website's note.
# Note: the orrery's geostationary shell types 42164.0 km and quotes
# Note+: 6.62 radii, a ratio taken against the 6371 km mean radius. Against
# Note+: the equatorial radius this file draws to, it is 6.611.
EARTH_GEOSTATIONARY_RADII = EARTH_GEOSTATIONARY_RADIUS_KM / EARTH_EQUATORIAL_RADIUS_KM
# Unit: r_earth
# Conversion: of EARTH_GEOSTATIONARY_RADIUS_KM -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).

# --- Earth's rotation axis and period (L-322 Stage D, 2026-09-23) ------------
# Three kinds of number live here, and none of them is Earth's tilt.
# The period is derived from the rotation rate above. The pole rows are the
# frame's own axis, drawn only when the pole of the scene's date cannot be
# fetched from Horizons. The obliquity rows are the angle that DEFINES the
# drawing's frame from the ICRF; they turn Horizons' sky directions into
# that frame. Earth's actual tilt on a date is not stored anywhere: it is
# the angle between the fetched pole of that date and the fetched orbit of
# that date (Tony's ruling, 2026-09-23, build manifest rev 3 section 0).

S_PER_HOUR = 3600.0
# Unit: s_per_h
# Status: declared 2026-09-23 -- an exact unit conversion, seconds in one
# Status+: hour. Belongs to no body's slice.
# Figures: exact -- a definition, not a measurement.
# Read: Table 6, sec. 5.1.1, NIST Guide to the SI (SP 811), chapter 5,
# Read+: 2026-09-23, Claude Opus 5.5
# Read+: Re-read at the address on the Source line, 2026-10-21, Claude Opus
# Read+: 5.5: Table 6's rows for the minute, the hour and the day, and the
# Read+: minute and second of arc. Gemini 4 (medium) quoted the same rows
# Read+: (worksheet_gemini4_medium_l456_sun_20261020.md, S11).
# Source: NIST Special Publication 811, Guide for the Use of the SI,
# Source+: https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-5-units-outside-si, sec.
# Source+: 5.1.1, Table 6 (units the CIPM accepts for use with the SI) --
# Source+: the hour is 60 minutes, 3600 seconds, by definition.
# Ref: https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-5-units-outside-si
# Note: exists so the period below converts through a row and not a bare
# Note+: 3600, because the unit check converts units by itself and a bare
# Note+: divisor makes the stored value disagree with the arithmetic
# Note+: (provenance-discipline 2.18, a unit conversion inside an
# Note+: expression is an exact row). Neither checker judges this row; its
# Note+: unit is asserted here, as DEG_PER_RAD's is.

S_PER_DAY = 86400.0
# Unit: s_per_d
# Status: declared 2026-10-12 -- an exact unit conversion, seconds in one
# Status+: day. Belongs to no body's slice.
# Figures: exact -- a definition, not a measurement.
# Read: Table 6, sec. 5.1.1, NIST Guide to the SI (SP 811), chapter 5,
# Read+: 2026-10-12, Claude Opus 5.5, through the chat's web-fetch tool
# Read+: Re-read at the address on the Source line, 2026-10-21, Claude Opus
# Read+: 5.5: Table 6's rows for the minute, the hour and the day, and the
# Read+: minute and second of arc. Gemini 4 (medium) quoted the same rows
# Read+: (worksheet_gemini4_medium_l456_sun_20261020.md, S11).
# Source: NIST Special Publication 811, Guide for the Use of the SI,
# Source+: https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-5-units-outside-si, sec.
# Source+: 5.1.1, Table 6 (units the CIPM accepts for use with the SI) --
# Source+: the day is 24 hours, 86 400 seconds, by definition.
# Ref: https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-5-units-outside-si
# Note: L-401. The body hover's speed converts from AU per day through
# Note+: this row (position_accuracy.py), not a bare 24 or 86400.

S_PER_MINUTE = 60.0
# Unit: s_per_min
# Status: declared 2026-10-18 -- an exact unit conversion, seconds in one
# Status+: minute. Belongs to no body's slice.
# Figures: exact -- a definition, not a measurement.
# Read: Table 6, sec. 5.1.1, NIST Guide to the SI (SP 811), chapter 5,
# Read+: row "minute -- time", 2026-10-18, Claude Opus 5.5, through the
# Read+: chat's web-fetch tool
# Read+: Re-read at the address on the Source line, 2026-10-21, Claude Opus
# Read+: 5.5: Table 6's rows for the minute, the hour and the day, and the
# Read+: minute and second of arc. Gemini 4 (medium) quoted the same rows
# Read+: (worksheet_gemini4_medium_l456_sun_20261020.md, S11).
# Source: NIST Special Publication 811, Guide for the Use of the SI,
# Source+: https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-5-units-outside-si, sec.
# Source+: 5.1.1, Table 6 (units the CIPM accepts for use with the SI) --
# Source+: the minute is 60 seconds, by definition.
# Ref: https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-5-units-outside-si
# Note: L-455. The low-orbit periods convert through this row, not a bare
# Note+: 60.

D_PER_JULIAN_YEAR = 365.25
# Unit: d_per_yr
# Status: declared 2026-10-11 -- an exact unit conversion, days in one
# Status+: Julian year. Belongs to no body's slice.
# Figures: exact -- a definition, not a measurement.
# Read: Table 5 and sec. 5.15, IAU Style Manual, "SI Units" page,
# Read+: 2026-10-11, Claude Opus 5.5, through the chat's web-fetch tool
# Source: IAU Style Manual, SI Units, Table 5 (non-SI units recognised for
# Source+: use in astronomy) -- year (Julian), a, 31.5576 Ms = 365.25 d;
# Source+: sec. 5.15 regards a year as a Julian year of 365.25 days.
# Ref: https://www.iau.org/publications/proceedings_rules/units/
# Note: L-431. The orbital period's years convert through this row, and
# Note+: the period's one-year test steps by it (orbital_period.py), so
# Note+: neither divides by a bare 365.25. The older bare 365.25s in other
# Note+: modules are one class on L-431, not chased.

EARTH_SIDEREAL_ROTATION_PERIOD_H = 2.0 * math.pi / EARTH_ROTATION_RATE_RAD_S / S_PER_HOUR
# Derived: one full turn, two pi radians, divided by the angular rate, in
# Derived+: hours = 23.93447
# Unit: hours
# Status: derived 2026-09-23 -- inherits EARTH_ROTATION_RATE_RAD_S,
# Status+: S_PER_HOUR
# Figures: 7 -- set by EARTH_ROTATION_RATE_RAD_S (7.292115e-5, 7)
# Note: the SIDEREAL period, one turn measured against the stars. The
# Note+: 24-hour day a visitor knows is the turn measured against the Sun,
# Note+: which is longer because Earth moves along its orbit while it
# Note+: turns. The two pi stays a bare number on purpose: the rad_s token
# Note+: already treats the radian as dimensionless, so giving two pi a
# Note+: unit fails the unit check the other way.

EARTH_POLE_RA_J2000_DEG = 0.0
# Unit: deg
# Status: declared 2026-09-23 -- a frame definition, the FALLBACK only
# Figures: exact -- the ICRF's z-axis, by the frame's construction.
# Declared: the right ascension of the axis drawn for Earth when the pole of
# Declared+: the scene's date cannot be fetched from Horizons. At declination
# Declared+: 90 every right ascension names the same direction, so this 0.0
# Declared+: is a placeholder the transform ignores. The displays that draw
# Declared+: this fallback say the axis shown is the frame's year-2000 axis
# Declared+: because Horizons could not be reached.
# Read: IERS Technical Note 36, chapter 2, section 2.1.1 "Equator", pp.
# Read+: 21-22, 2026-09-23, Claude Opus 5.5; and the Horizons manual,
# Read+: "Reference Frames", sections "International Celestial Reference
# Read+: Frame (ICRF)" and "Ecliptic of Standard Epoch", 2026-09-23, Claude
# Read+: Opus 5.5.
# Read+: Re-read 2026-10-21, Claude Opus 5.5: sec. 2.1.1 at the IERS copy
# Read+: on the Source line (the mean pole's offsets, 17.1 and 5.0 mas, and
# Read+: 16.6 and 6.8 mas); the Horizons manual's "International Celestial
# Read+: Reference Frame (ICRF)" section, "differ from the previous
# Read+: FK5/J2000 dynamical system by at most 0.02 arcseconds".
# Source: IERS Conventions (2010), IERS Technical Note 36, sec. 2.1.1,
# Source+: https://iers-conventions.obspm.fr/content/tn36.pdf -- the
# Source+: ICRS principal plane is held close to the mean equator at
# Source+: J2000.0, and the mean pole at J2000.0 sits 17.1 mas toward 12h and
# Source+: 5.0 mas toward 18h from the ICRS pole (IERS 1996 nutation), or
# Source+: 16.6 mas and 6.8 mas (MHB2000): about 0.02 arcseconds, some five
# Source+: millionths of a degree. The Horizons manual,
# Source+: https://ssd.jpl.nasa.gov/horizons/manual.html: the ICRF was built to
# Source+: align with FK5/J2000 and differs from it by at most 0.02
# Source+: arcseconds.
# Ref: https://iers-conventions.obspm.fr/content/tn36.pdf
# Ref: https://ssd.jpl.nasa.gov/horizons/manual.html
# Note: until 2026-09-23 this direction was typed in the planet_poles dict
# Note+: in idealized_orbits.py and cited to the IAU working group report of
# Note+: 2015 (Archinal et al. 2018), which says in its abstract, Table 1
# Note+: footnote 2 and section 10 that it no longer gives Earth's pole.

EARTH_POLE_DEC_J2000_DEG = 90.0
# Unit: deg
# Status: declared 2026-09-23 -- a frame definition, the FALLBACK only
# Figures: exact -- the ICRF's z-axis, by the frame's construction.
# Declared: the declination of the axis drawn for Earth when the pole of the
# Declared+: scene's date cannot be fetched. The ICRF's z-axis is Earth's
# Declared+: mean pole of the year 2000 to within the offset in the Source
# Declared+: line of the row above, far below anything a drawing shows.
# Read: as EARTH_POLE_RA_J2000_DEG, 2026-09-23, Claude Opus 5.5.
# Source: as EARTH_POLE_RA_J2000_DEG.
# Ref: https://iers-conventions.obspm.fr/content/tn36.pdf

ARCSEC_PER_DEG = 3600.0
# Unit: arcsec_per_deg
# Status: declared 2026-09-23 -- an exact unit conversion, arcseconds in
# Status+: one degree. Belongs to no body's slice.
# Figures: exact -- a definition, not a measurement.
# Read: Table 6, sec. 5.1.1, NIST Guide to the SI (SP 811), chapter 5,
# Read+: 2026-09-23, Claude Opus 5.5
# Read+: Re-read at the address on the Source line, 2026-10-21, Claude Opus
# Read+: 5.5: Table 6's rows for the minute, the hour and the day, and the
# Read+: minute and second of arc. Gemini 4 (medium) quoted the same rows
# Read+: (worksheet_gemini4_medium_l456_sun_20261020.md, S11).
# Source: NIST Special Publication 811, sec. 5.1.1, Table 6,
# Source+: https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-5-units-outside-si -- the second
# Source+: of arc is one sixtieth of the minute of arc, which is one
# Source+: sixtieth of the degree, so a degree is 3600 arcseconds by
# Source+: definition.
# Ref: https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-5-units-outside-si
# Note: neither checker judges this row; its unit is asserted here.

EARTH_OBLIQUITY_J2000_ARCSEC = 84381.448
# Unit: arcsec
# Status: declared 2026-09-23 -- a frame definition, not a measurement
# Figures: exact -- a frame definition.
# Declared: the angle Horizons rotates about the ICRF x-axis to build the
# Declared+: frame it calls the ecliptic of J2000, which is the frame both
# Declared+: drawings place everything in. It is the IAU 1976 value, and it
# Declared+: is NOT Earth's tilt: IERS Technical Note 36, Table 1.1, gives
# Declared+: Earth's obliquity at J2000.0 as 84381.406 arcseconds (IAU
# Declared+: 2006), and the tilt on any other date moves further. This row
# Declared+: is used to turn Horizons' ICRF directions into the drawing's
# Declared+: frame and is never printed as Earth's tilt (build manifest rev
# Declared+: 3, section 0).
# Read: the Horizons manual, "General Definitions", "Ecliptic", and
# Read+: "Reference Frames", "Ecliptic of Standard Epoch (J2000 or B1950)",
# Read+: 2026-09-23, Claude Opus 5.5.
# Read+: The manual re-opened at the address on the Source line,
# Read+: 2026-10-21, Claude Opus 5.5, for the reference frames section
# Read+: only; the obliquity's own section stands on the 2026-09-23 read.
# Source: JPL Horizons manual, https://ssd.jpl.nasa.gov/horizons/manual.html --
# Source+: Horizons turns the ICRF into its ecliptic
# Source+: of J2000 with the fixed IAU 1976/1980 obliquity of 84381.448
# Source+: arcseconds at the J2000.0 epoch, a rotation about the ICRF x-axis.
# Ref: https://ssd.jpl.nasa.gov/horizons/manual.html

EARTH_OBLIQUITY_J2000_DEG = EARTH_OBLIQUITY_J2000_ARCSEC / ARCSEC_PER_DEG
# Derived: the frame's defining angle in degrees, 84381.448 / 3600
# Derived+: = 23.439291111
# Unit: deg
# Status: derived 2026-09-23 -- inherits EARTH_OBLIQUITY_J2000_ARCSEC,
# Status+: ARCSEC_PER_DEG
# Figures: exact -- both inputs are exact.
# Note: replaces the 23.439291 typed in idealized_orbits.py (the rotation
# Note+: into the ecliptic frame) and in the gallery's feature_renderers.js,
# Note+: both labelled "IAU 2006". The value was the frame's and the label
# Note+: was wrong: the IAU 2006 value is 84381.406 arcseconds. Not printed
# Note+: by any display, so it carries no print count.

GALACTIC_NORTH_POLE_RA_J2000_DEG = 192.85948125
# Unit: deg
# Status: declared 2026-10-02 -- a frame definition, not a measurement
# Figures: exact -- a frame definition; the source prints it as
# Figures+: 12h 51m 26.2755s, which is exactly 192.85948125 degrees.
# Declared: the right ascension of the north galactic pole of the year
# Declared+: 2000, the pole of the galactic coordinate system defined by
# Declared+: the IAU in 1958 and carried to J2000 by Murray's 1989
# Declared+: transformation, which the Hipparcos team adopted as the
# Declared+: standard. It sets the plane the galactic tide is drawn
# Declared+: about (galactic_tide_sampler.py places the tide's stored dots
# Declared+: about it, and both instruments draw the tide's cone about
# Declared+: it; L-434). The source also reports that
# Declared+: the plane fitted to modern 2MASS and radio catalogues is
# Declared+: inclined 0.4 to 0.6 degrees more than this one, far below
# Declared+: anything the drawing shows.
# Read: eq. (2), sec. 1, of the document named in the Source line,
# Read+: 2026-10-02, Claude Opus 5.5. Re-read 2026-10-21, Claude Opus 5.5,
# Read+: in A&A's own full text, free to read, where the DOI resolves:
# Read+: "Constructing a Galactic coordinate system based on near-infrared
# Read+: and radio catalogs", J.-C. Liu, Z. Zhu and B. Hu, the same eq. (2).
# Read+: The layer below read too, the same day: Murray, C. A., "The
# Read+: transformation of coordinates between the systems of B1950.0 and
# Read+: J2000.0, and the principal galactic axes referred to J2000.0",
# Read+: A&A 218, 325-329 (1989), from the ADS scan in Tony's papers/
# Read+: folder. Sect. 7.1, p. 329: the pole of J2000.0 is 12h 51m
# Read+: 26.2755s, +27 deg 7' 41.704", the same figures; the third column
# Read+: of eq. (33), its direction cosines (-0.867666136, -0.198076390,
# Read+: 0.455983795), gives RA 192.8594812 and Dec 27.1282512 deg, within
# Read+: 0.0004" of this row and the declination row. Gemini 4 (medium)
# Read+: could not open Murray (worksheet_gemini4_medium_l456_sun_20261020.md, S8). The
# Read+: Hipparcos volume's sec. 1.5.3 (p. 91) has not been read.
# Source: Liu, Zhu and Hu, "Constructing a Galactic coordinate system
# Source+: based on near-infrared and radio catalogs", A&A 536, A102,
# Source+: https://doi.org/10.1051/0004-6361/201116947 (arXiv:1110.6268),
# Source+: eq. (2) -- the north galactic pole at J2000.0, alpha =
# Source+: 12h 51m 26.2755s, delta = +27 deg 07' 41.704", as derived by
# Source+: Murray (1989) and adopted by the Hipparcos team as the
# Source+: standard transformation. The layer below: Murray, C. A. 1989,
# Source+: A&A 218, 325, sect. 7.1,
# Source+: https://ui.adsabs.harvard.edu/abs/1989A&A...218..325M/abstract;
# Source+: ESA 1997, The Hipparcos and Tycho Catalogues, ESA SP-1200.
# Ref: https://arxiv.org/pdf/1110.6268
# Note: added 2026-10-02 (L-406). Until then the galactic tide was drawn
# Note+: about the ecliptic while its words said the galaxy's plane.

GALACTIC_NORTH_POLE_DEC_J2000_ARCSEC = 97661.704
# Unit: arcsec
# Status: declared 2026-10-02 -- a frame definition, not a measurement
# Figures: exact -- a frame definition; the source prints it as
# Figures+: +27 deg 07' 41.704", which is exactly 97,661.704 arcseconds.
# Declared: the declination of the north galactic pole of the year 2000,
# Declared+: the companion of GALACTIC_NORTH_POLE_RA_J2000_DEG. Stored in
# Declared+: arcseconds because that is exact; in degrees it does not end.
# Read: as GALACTIC_NORTH_POLE_RA_J2000_DEG, 2026-10-02, Claude Opus 5.5.
# Source: as GALACTIC_NORTH_POLE_RA_J2000_DEG.
# Ref: https://arxiv.org/pdf/1110.6268

GALACTIC_NORTH_POLE_DEC_J2000_DEG = GALACTIC_NORTH_POLE_DEC_J2000_ARCSEC / ARCSEC_PER_DEG
# Derived: the pole's declination in degrees, 97661.704 / 3600
# Derived+: = 27.128251111...
# Unit: deg
# Status: derived 2026-10-02 -- inherits GALACTIC_NORTH_POLE_DEC_J2000_ARCSEC,
# Status+: ARCSEC_PER_DEG
# Figures: exact -- both inputs are exact.
# Note: drawn, never printed, so it carries no print count.

SGR_A_STAR_RA_ICRS_ARCSEC = 959100.6
# Unit: arcsec
# Status: measured V_SOURCED 2026-10-06
# Figures: 9 -- the source prints 17h 45m 40.0400s, to a ten-thousandth
# Figures+: of a second of time, and the two trailing zeros are printed
# Figures+: digits within that resolution, so they count. Times 15, an
# Figures+: exact conversion, that is 959,100.600 arcseconds.
# Read: eq. (8), sec. 3.2, of the document named in the Source line, read
# Read+: as the ar5iv HTML rendering, 2026-10-06, Claude Opus 5.5. Re-read
# Read+: in A&A's own full text, free to read, where the DOI resolves,
# Read+: 2026-10-21, Claude Opus 5.5: the same eq. (8), attributed to Reid and
# Read+: Brunthaler. Their paper's arXiv page opened the same day: "The
# Read+: Proper Motion of Sgr A*: II. The Mass of Sgr A*", M. J. Reid and
# Read+: A. Brunthaler. Gemini 4 (medium) quoted both (worksheet_gemini4_medium_l456_sun_20261020.md,
# Read+: S7 and S10).
# Source: Liu, Zhu and Hu, "Constructing a Galactic coordinate system
# Source+: based on near-infrared and radio catalogs", A&A 536, A102,
# Source+: https://doi.org/10.1051/0004-6361/201116947 (arXiv:1110.6268),
# Source+: sec. 3.2, eq. (8) -- the absolute position of Sgr A*, referred
# Source+: to the ICRS, derived by Reid and Brunthaler from Very Long
# Source+: Baseline Array measurements: alpha = 17h 45m 40.0400s,
# Source+: delta = -29 deg 00' 28.138". The layer below: Reid, M. J. and
# Source+: Brunthaler, A. 2004, ApJ 616, 872,
# Source+: https://arxiv.org/abs/astro-ph/0408107.
# Ref: https://ar5iv.arxiv.org/html/1110.6268
# Note: added 2026-10-06 (L-420), the direction of the galactic centre
# Note+: in the Star Background. The same paper's eq. (7) gives the point
# Note+: the frame defines as galactic longitude zero, 17h 45m 37.1991s,
# Note+: -28 deg 56' 10.221"; it lies on the plane of
# Note+: GALACTIC_NORTH_POLE_RA_J2000_DEG to a hundred-millionth of a
# Note+: degree, checked 2026-10-06, and Sgr A* sits 0.05 degrees from
# Note+: it, far below anything the drawing shows. The ICRS and the
# Note+: J2000 frame the orrery draws in differ by a few hundredths of an
# Note+: arcsecond, also far below it.

SGR_A_STAR_DEC_ICRS_ARCSEC = -104428.138
# Unit: arcsec
# Status: measured V_SOURCED 2026-10-06
# Figures: 9 -- the source prints -29 deg 00' 28.138", to a thousandth
# Figures+: of an arcsecond, which is exactly -104,428.138 arcseconds.
# Read: as SGR_A_STAR_RA_ICRS_ARCSEC, 2026-10-06, Claude Opus 5.5.
# Source: as SGR_A_STAR_RA_ICRS_ARCSEC.
# Ref: https://ar5iv.arxiv.org/html/1110.6268
# Note: stored in arcseconds because that is exact; in degrees it does
# Note+: not end. Its companion is SGR_A_STAR_RA_ICRS_ARCSEC. The paper
# Note+: prints no error bar for either.

SGR_A_STAR_RA_ICRS_DEG = SGR_A_STAR_RA_ICRS_ARCSEC / ARCSEC_PER_DEG
# Derived: Sgr A*'s right ascension in degrees, 959100.6 / 3600
# Derived+: = 266.416833, to the row's nine figures
# Unit: deg
# Status: derived 2026-10-06 -- inherits SGR_A_STAR_RA_ICRS_ARCSEC,
# Status+: ARCSEC_PER_DEG
# Figures: 9 -- set by SGR_A_STAR_RA_ICRS_ARCSEC (959100.6, 9); the
# Figures+: divisor is exact.
# Note: drawn, never printed, so it carries no print count.

SGR_A_STAR_DEC_ICRS_DEG = SGR_A_STAR_DEC_ICRS_ARCSEC / ARCSEC_PER_DEG
# Derived: Sgr A*'s declination in degrees, -104428.138 / 3600
# Derived+: = -29.0078161, to the row's nine figures
# Unit: deg
# Status: derived 2026-10-06 -- inherits SGR_A_STAR_DEC_ICRS_ARCSEC,
# Status+: ARCSEC_PER_DEG
# Figures: 9 -- set by SGR_A_STAR_DEC_ICRS_ARCSEC (-104428.138, 9); the
# Figures+: divisor is exact.
# Note: drawn, never printed, so it carries no print count.

# The Sun's pole, as two rows of its own (L-465, 2026-10-22): the website
# draws the Sun's rotation axis about it, and the Sun's equator's tilt,
# SUN_EQUATOR_TILT_DEG, is worked out from it. Until this day the two
# numbers were typed in planet_poles below, which now reads them.

SUN_POLE_RA_J2000_DEG = 286.13
# Unit: deg
# Status: measured V_SOURCED 2026-10-22
# Figures: 5 -- the kernel prints 286.13, to hundredths of a degree.
# Read: the kernel's text at the address on the Source line, the line
# Read+: "BODY10_POLE_RA = ( 286.13 0. 0. )" and the Sun section's note
# Read+: "Values are unchanged in the 2015 IAU report.", 2026-10-22,
# Read+: Claude Opus 5.5.
# Read: the fact sheet's block "North Pole of Rotation", "Right Ascension:
# Read+: 286.13", and its row "Obliquity to ecliptic (deg.) 7.25", at the
# Read+: fact sheet's address on the Source line, 2026-10-27, Claude Opus
# Read+: 5.5.
# Source: NASA NAIF, planetary constants kernel pck00011.tpc,
# Source+: https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/pck00011.tpc
# Source+: -- BODY10_POLE_RA = 286.13 degrees, the right ascension of the
# Source+: Sun's north pole in the ICRF, with no change over time. The
# Source+: kernel says the Sun's values are unchanged in the 2015 report of
# Source+: the IAU Working Group on Cartographic Coordinates and Rotational
# Source+: Elements (Archinal et al. 2018, Cel. Mech. Dyn. Astron. 130:22).
# Source+: NASA Sun Fact Sheet, D. R. Williams, NASA Goddard Space
# Source+: Flight Center, last updated 9 May 2024,
# Source+: https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html
# Source+: -- "North Pole of Rotation", Right Ascension 286.13; its
# Source+: obliquity to ecliptic, 7.25 deg, is the tilt worked out from this
# Source+: pole (SUN_EQUATOR_TILT_DEG).
# Ref: https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/pck00011.tpc
# Ref: https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html
# Note: drawn, never printed, so the website prints no pole; the tilt it
# Note+: prints is SUN_EQUATOR_TILT_DEG. The fact sheet joined this row's
# Note+: Source on 2026-10-27 because the orrery's axis hover names it for
# Note+: the tilt (L-465); the IAU's elements are the work behind it.

SUN_POLE_DEC_J2000_DEG = 63.87
# Unit: deg
# Status: measured V_SOURCED 2026-10-22
# Figures: 4 -- the kernel prints 63.87, to hundredths of a degree.
# Read: as SUN_POLE_RA_J2000_DEG, the line "BODY10_POLE_DEC = ( 63.87 0.
# Read+: 0. )", 2026-10-22, Claude Opus 5.5.
# Read: the fact sheet's line "Declination : 63.87", at the fact sheet's
# Read+: address on the Source line, 2026-10-27, Claude Opus 5.5.
# Source: NASA NAIF, planetary constants kernel pck00011.tpc,
# Source+: https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/pck00011.tpc
# Source+: -- BODY10_POLE_DEC = 63.87 degrees, the declination of the Sun's
# Source+: north pole in the ICRF, with no change over time; unchanged in
# Source+: the IAU working group's 2015 report (Archinal et al. 2018).
# Source+: NASA Sun Fact Sheet, D. R. Williams, NASA Goddard Space
# Source+: Flight Center, last updated 9 May 2024,
# Source+: https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html
# Source+: -- "North Pole of Rotation", Declination 63.87.
# Ref: https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/pck00011.tpc
# Ref: https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html

MERCURY_POLE_RA_J2000_DEG = 281.0103
# Unit: deg
# Status: measured V_SOURCED 2026-12-25
# Figures: 7 -- the kernel prints 281.0103, to a ten-thousandth of a degree.
# Read: the kernel's text at the address on the Source line, under "Current
# Read+: values", the line "BODY199_POLE_RA = ( 281.0103 -0.0328 0. )",
# Read+: 2026-12-25, Claude Opus 5.6.
# Source: NASA NAIF, planetary constants kernel pck00011.tpc,
# Source+: https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/pck00011.tpc
# Source+: -- BODY199_POLE_RA = 281.0103 degrees at J2000, the right ascension
# Source+: of Mercury's north pole in the ICRF.
# Ref: https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/pck00011.tpc
# Note: drawn, never printed: Mercury's axis, and the plane of the dashed
# Note+: circle at its Hill sphere's largest size (L-529). The kernel lets it
# Note+: move by -0.0328 degrees a century, under a hundredth of a degree by
# Note+: 2026, so the J2000 value is drawn.

MERCURY_POLE_DEC_J2000_DEG = 61.4155
# Unit: deg
# Status: measured V_SOURCED 2026-12-25
# Figures: 6 -- the kernel prints 61.4155, to a ten-thousandth of a degree.
# Read: as MERCURY_POLE_RA_J2000_DEG, the line "BODY199_POLE_DEC = ( 61.4155
# Read+: -0.0049 0. )", 2026-12-25, Claude Opus 5.6.
# Source: NASA NAIF, planetary constants kernel pck00011.tpc,
# Source+: https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/pck00011.tpc
# Source+: -- BODY199_POLE_DEC = 61.4155 degrees at J2000, the declination of
# Source+: Mercury's north pole in the ICRF.
# Ref: https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/pck00011.tpc
# Note: until 2026-12-25 planet_poles typed 281.01, 61.45 and cited the IAU's
# Note+: 2018 report; 61.45 is not the figure the kernel gives as current.
# Note+: Checked against JPL Horizons' own page for Mercury (199), "Obliquity
# Note+: to orbit 2.11' +/- 0.1'": this pole stands 2.06' from Mercury's orbit
# Note+: in the orrery's cached elements, the old one 0.91'.

# The pole directions of the bodies the orrery draws with an axis, as ICRF
# right ascension and declination in degrees. Moved here from
# idealized_orbits.py on 2026-09-23 (L-322 ruling (a) of 2026-09-14), which
# now imports it. Earth's entry reads the two fallback rows above; the
# orrery draws Earth's pole of the scene's date from Horizons when it can.
# Every other entry keeps the value it had and has no status line, which is
# how this file says the provenance pass has not reached it. The checkers
# read only top-level rows, so no checker sees these entries: the move
# changes where they live, not whether anything checks them. Each is
# checked when its own body is walked.
# Source: IAU WGCCRE report, Archinal et al. (2018), Cel. Mech. Dyn. Astron.
# Source+: 130:22, Table 1 (Sun and planets). Not for Earth, which the report
# Source+: no longer gives, and not for the Moon, whose Table 2 row now reads
# Source+: "See Sect. 3".
# Note: compared with Table 1 at the year 2000 on 2026-09-22 (build manifest
# Note+: section 2.5): Mercury, Uranus and Neptune disagree with the table and
# Note+: are recorded on L-322 as one class, not fixed here. An earlier
# Note+: comment said six entries cross-check exactly against the table; for
# Note+: Uranus and Neptune that was false, and it is removed.
# Note: Uranus CORRECTED 2026-12-05 (L-558, Uranus's fold; Tony's rulings of
# Note+: Dec 4, 21:47, and Dec 5, 15:57, "A") from 257.43, -15.10, the
# Note+: report's figure for four of Uranus's moons, to Uranus's own:
# Note+: alpha0 257.311, delta0 -15.175 (Table 1), the same in NAIF's
# Note+: pck00011.tpc (BODY799_POLE_RA, _DEC, "unchanged in the 2015 IAU
# Note+: report"); its end, IAU north, unchanged. The plane of Uranus's five
# Note+: large moons is stored apart, in once_around.REFERENCE_PLANES: the
# Note+: pole Jacobson and Park (2025, AJ 169:65) give, 77.311258,
# Note+: +15.171977, the other end, 0.003 degrees from this one turned
# Note+: over. Two sources, both ruled; the gap is theirs, not drift.
# Note: Neptune CORRECTED 2026-12-06 (L-558, Neptune's fold; Tony's ruling
# Note+: of Dec 6, 10:36, "A") from 299.36, 43.46, the report's figures
# Note+: with its periodic term dropped, to its full expression worked at
# Note+: 2026-12-06 00:00 TDB (JD 2461380.5): 299.5048, 42.9610, stored
# Note+: to the thousandth. Read in NAIF's pck00011.tpc, whose principal
# Note+: source is the report ([1], Archinal et al. 2018), 2026-12-06:
# Note+: "BODY899_POLE_RA = ( 299.36 0. 0. )", "BODY899_POLE_DEC = ( 43.46
# Note+: 0. 0. )", "BODY899_NUT_PREC_RA = ( 0.70 0. ...)",
# Note+: "BODY899_NUT_PREC_DEC = ( -0.51 0. ...)", and the first pair of
# Note+: BODY8_NUT_PREC_ANGLES, "357.85 52.316": alpha0 = 299.36 + 0.70 sin N,
# Note+: delta0 = 43.46 - 0.51 cos N, N = 357.85 + 52.316 T, T in Julian
# Note+: centuries from J2000. The report itself was not opened (USGS
# Note+: refused automated access, Dec 6). A figure fixed at one date
# Note+: drifts from the formula about 0.05 degrees a decade, first 0.1
# Note+: degree after 22 years; no check follows it (Tony, Dec 6, 11:54,
# Note+: "C"). A second reading, not stored: the pole in JPL's NEP098
# Note+: satellite file (NAIF nep098_part-2.cmt, ZACPL8, ZDEPL8 and four
# Note+: periodic terms), 299.523, 42.976 at the same date, read with
# Note+: sine for right ascension and cosine for declination as the IAU
# Note+: writes its own; the file does not say which, and read the other
# Note+: way it lies about 0.4 degrees off. This session's reading of the
# Note+: file, never JPL's stated pole. The plane of Triton and the four
# Note+: inner moons in once_around.REFERENCE_PLANES is this row's figure,
# Note+: held equal by test_retrograde.py. Its end, IAU north, unchanged.
# Note+: documentation/DESIGN_L558_neptune_fold_20261206.md, 1.4 and 2.4.
# Note: Pluto CORRECTED 2026-12-07 (L-558, Pluto's fold; Tony's ruling 8
# Note+: of Dec 7, "Yes", and his "Yes" to the figures the same night)
# Note+: from 132.99, -6.16, which carried no source, to 132.993, -6.163,
# Note+: 0.003 degrees away. Read in NAIF's pck00011.tpc, 2026-12-07 (the
# Note+: design session and the coordinating review): BODY999_POLE_RA
# Note+: 132.993, BODY999_POLE_DEC -6.163, and "Values are unchanged in
# Note+: the 2015 IAU report." The IAU's positive pole for a dwarf planet
# Note+: is set by the right-hand rule, so planet_spin_sense below is +1
# Note+: for Pluto. The plane of Pluto's moons is stored apart, in
# Note+: once_around.REFERENCE_PLANES: the pole of JPL's PLU060 solution,
# Note+: 133.0073, -6.2449 at J2000, 0.083 degrees from this one.
# Note+: documentation/DESIGN_L558_pluto_fold_20261207.md, 1.5 and 2.8.
planet_poles = {
    'Sun': {'ra': SUN_POLE_RA_J2000_DEG, 'dec': SUN_POLE_DEC_J2000_DEG},  # the two rows above (L-465)
    'Mercury': {'ra': MERCURY_POLE_RA_J2000_DEG, 'dec': MERCURY_POLE_DEC_J2000_DEG},  # the two rows above (L-529)
    'Venus': {'ra': 272.76, 'dec': 67.16},    # Source: IAU 2018 (retrograde; pole is IAU-north)
    'Earth': {'ra': EARTH_POLE_RA_J2000_DEG, 'dec': EARTH_POLE_DEC_J2000_DEG},  # the frame's axis; fallback only
    'Moon': {'ra': 269.99, 'dec': 66.54},     # the cited Table 2 no longer has a row for the Moon ("See Sect. 3")
    'Mars': {'ra': 317.68, 'dec': 52.89},
    'Jupiter': {'ra': 268.05, 'dec': 64.49},
    'Saturn': {'ra': 40.58, 'dec': 83.54},
    'Uranus': {'ra': 257.311, 'dec': -15.175},  # Source: IAU 2018 Table 1; NAIF pck00011 (L-558)
    'Neptune': {'ra': 299.505, 'dec': 42.961},  # Source: IAU 2018 Table 1 at 2026-12-06; NAIF pck00011 (L-558)
    'Pluto': {'ra': 132.993, 'dec': -6.163},  # Source: IAU 2015 values (Archinal et al. 2018); NAIF pck00011 BODY999 (L-558)
}

# Which way each planet with a moon the orrery draws turns about the pole
# above: 1 when it turns counterclockwise seen from above that pole, -1
# when it turns the other way. Only the sign of the rate is kept; nothing
# here prints a rate. retrograde.py (L-574) reads it to point each spin
# axis the way the planet spins, so the sentence "it moves around <planet>
# in the opposite direction to the way <planet> spins" is checked before
# it is said.
# Source: NASA NAIF, pck00011.tpc, the prime meridian rates W1 (second
# Source+: term of BODYn_PM, degrees per day), read 2026-12-04 by the L-574
# Source+: session: BODY399_PM 360.9856235 (Earth), BODY499_PM
# Source+: 350.891982443297 (Mars), BODY599_PM 870.5360000 (Jupiter),
# Source+: BODY699_PM 810.7939024 (Saturn), BODY799_PM -501.1600928
# Source+: (Uranus), BODY899_PM 541.1397757 (Neptune), BODY999_PM
# Source+: 56.3625225 (Pluto). The kernel's words: the prime meridian W
# Source+: "is expressed as a rotation about the north pole", that pole
# Source+: given by BODYn_POLE_RA and _DEC. Our reading: a rate that adds
# Source+: to W turns the body counterclockwise seen from above that pole.
# Ref: https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/pck00011.tpc
# Note: NAIF's poles are the same ends as the dict above, measured
# Note+: 2026-12-04: Mars 1.56 degrees apart (NAIF 317.269/54.433), the
# Note+: others under 0.01; Uranus was 0.14 apart until its figures were
# Note+: corrected to NAIF's, 257.311/-15.175, on 2026-12-05 (L-558). So each
# Note+: sign belongs to the pole stored here.
planet_spin_sense = {
    'Earth': 1,
    'Mars': 1,
    'Jupiter': 1,
    'Saturn': 1,
    'Uranus': -1,
    'Neptune': 1,
    'Pluto': 1,
}

PLUTO_ROTATION_RATE_DEG_PER_DAY = 56.3625225
# Unit: deg_per_day
# Status: measured V_SOURCED 2026-12-07
# Figures: 9 -- the kernel prints 56.3625225
# Read: the kernel's text at the address on the Source line, the line
# Read+: "BODY999_PM = ( 302.695 56.3625225 0. )" under "Orientation
# Read+: Constants for the Dwarf Planet Pluto", with "Values are unchanged
# Read+: in the 2015 IAU report.", 2026-12-07, Claude Opus 5.5 (the Part 3
# Read+: session of Pluto's fold). First read 2026-12-04 by the L-574
# Read+: session (planet_spin_sense's Source line, above).
# Source: NASA NAIF, planetary constants kernel pck00011.tpc,
# Source+: https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/pck00011.tpc
# Source+: -- BODY999_PM, the angle W of Pluto's prime meridian, 302.695 +
# Source+: 56.3625225 d degrees, d in days from J2000; the IAU's 2015 values
# Source+: (Archinal et al. 2018).
# Ref: https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/pck00011.tpc
# Note: Pluto's spin label (planet_visualization_utilities.spin_label,
# Note+: L-558, Pluto's fold, ruling 7) prints one turn, 360 degrees over
# Note+: this rate, 6.387223 days, to three figures, "6.39 d", the figures
# Note+: the label has always printed; the same as the time Pluto and
# Note+: Charon take to circle each other, which is what keeps their faces
# Note+: turned toward each other.

EARTH_LEO_UPPER_ALTITUDE_KM = 2000.0
# Unit: km
# Status: measured V_SOURCED 2026-09-19
# Figures: exact -- prints 4, the definition's own digits (2,000 km). The
# Figures+: IADC protected region is DEFINED at that altitude. A definition,
# Figures+: not a measurement; the .0 is Python's (Rule 2).
# Read: IADC-02-01 Revision 2, section 3.3.2 (1), p. 8 -- "Region A,
# Read+: Low Earth Orbit (or LEO) Protected Region -- spherical region
# Read+: that extends from the Earth's surface up to an altitude (Z) of
# Read+: 2,000 km", 2026-09-19, Tony Quintanilla. Corroborated the same
# Read+: day by Claude Opus 5, which read the whole document and found
# Read+: the revision error corrected below. Detail, and where Tony's
# Read+: local copies of the paper and his image of the paragraph sit,
# Read+: are in documentation/L322_earth_read_record_20260919.md.
# Read+: Re-read at NASA's Orbital Debris Program Office copy, the address
# Read+: on the Source line, and in Tony's copy in papers/, 2026-10-21,
# Read+: Claude Opus 5.5: cover "IADC-02-01 Revision 2, Mar 2020"; 3.3.1,
# Read+: "the equatorial radius of the Earth is taken as 6,378 km"; 3.3.2
# Read+: (1), "up to an altitude (Z) of 2,000 km", p. 8.
# Source: IADC Space Debris Mitigation Guidelines, IADC-02-01 REVISION 2,
# Source+: https://orbitaldebris.jsc.nasa.gov/library/IADC-Space-Debris-Guidelines-Revision-2.pdf
# Source+: (NASA's Orbital Debris Program Office copy), March 2020, section 3.3.2 (1) -- the LEO Protected Region
# Source+: extends from the Earth's surface to an altitude of 2,000 km.
# Source+: Section 3.3.1 takes the equatorial radius as the reference
# Source+: surface and gives it as 6,378 km.
# Note: this file takes the same reference surface.
# Corrected: 2026-09-19 -- the old line said "Rev. 3 (June 2021)". The
# Corrected+: document at the Ref link below, which is the one that was read,
# Corrected+: is Revision 2 of March 2020, and its revision history table
# Corrected+: ends there. No Rev. 3 was involved. In the Source line until
# Corrected+: 2026-10-17 (L-450).
# Ref: https://orbitaldebris.jsc.nasa.gov/library/iadc-space-debris-guidelines-revision-2.pdf
EARTH_LEO_LOWER_ALTITUDE_KM = 180.0
# Unit: km
# Status: measured V_SOURCED 2026-10-17 -- open
# Figures: 2 -- the page prints "180 km", a round figure; the trailing zero
# Figures+: is a placeholder (Rule 2), and the .0 is Python's.
# Read: "Types of orbits", ESA, section "Low Earth orbit (LEO)", page dated
# Read+: 30/03/2020, 2026-10-17, Claude Opus 5.5.
# Source: ESA, "Types of orbits" (2020), section "Low Earth orbit (LEO)",
# Source+: https://www.esa.int/Our_Activities/Launchers/Types_of_orbits --
# Source+: the lower limit for how low a satellite can fly is down to the
# Source+: impact of Earth's atmosphere; generally, satellites do not fly
# Source+: below 180 km for this reason.
# Note: where the drawn LEO shell starts. The IADC region (the upper edge's
# Note+: row) starts at the surface; this is where satellites start.
# Corrected: 2026-10-17 (Tony's option A) -- was a declared 200 km, "a
# Corrected+: drawing choice marking where orbits stop decaying within
# Corrected+: days", a reason nothing sourced. Tony: "if drawn we need to
# Corrected+: settle it."
EARTH_LEO_INNER_KM = EARTH_EQUATORIAL_RADIUS_KM + EARTH_LEO_LOWER_ALTITUDE_KM
# Derived: 6378.1366 + 180 = 6560 km, to tens of kilometres. A SUM is good
# Derived+: to the coarsest decimal place among its MEASURED inputs, and the
# Derived+: 180 km edge is good to tens of kilometres.
# Unit: km
# Status: derived -- inherits EARTH_EQUATORIAL_RADIUS_KM,
# Status+: EARTH_LEO_LOWER_ALTITUDE_KM
# Figures: 3 -- set by EARTH_LEO_LOWER_ALTITUDE_KM (180, tens of km). It was
# Figures+: 8 while the edge was a declared, exact 200 (until 2026-10-17).
# Note: the altitude is added to the EQUATORIAL radius, the standard
# Note+: Earth radius, on purpose (Tony, 2026-10-05, L-389). The crust is
# Note+: drawn at the mean radius only because Earth is drawn as a
# Note+: sphere, so this edge sits further above the drawn crust than
# Note+: its altitude, by the difference between the two radii. See the
# Note+: frame note above the interior boundaries.
EARTH_LEO_OUTER_KM = EARTH_EQUATORIAL_RADIUS_KM + EARTH_LEO_UPPER_ALTITUDE_KM
# Unit: km
# Status: derived -- inherits EARTH_EQUATORIAL_RADIUS_KM,
# Status+: EARTH_LEO_UPPER_ALTITUDE_KM
# Figures: 8 -- set by EARTH_EQUATORIAL_RADIUS_KM; the 2,000 km IADC
# Figures+: altitude is exact and does not limit the sum.
# Derived: 6378.1366 + 2000 = 8378.1 km.
# Note: the altitude is added to the EQUATORIAL radius, as on the row
# Note+: above (Tony, 2026-10-05, L-389). Corrected in passing the same
# Note+: day: this note said the LEO shell's hover typed its distances
# Note+: from the mean radius; the hover has read this row since L-291.
EARTH_LEO_INNER_RADII = EARTH_LEO_INNER_KM / EARTH_EQUATORIAL_RADIUS_KM
# Unit: r_earth
# Conversion: of EARTH_LEO_INNER_KM -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).
EARTH_LEO_OUTER_RADII = EARTH_LEO_OUTER_KM / EARTH_EQUATORIAL_RADIUS_KM
# Unit: r_earth
# Conversion: of EARTH_LEO_OUTER_KM -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).

EARTH_STRATOPAUSE_ALTITUDE_KM = 50.0
# Unit: km
# Status: measured V_SOURCED 2026-09-19
# Figures: 2 -- NOAA gives the top of the stratosphere as "around 31 miles
# Figures+: (50 km)"; 31 miles is 49.9 km, so two figures is what it says.
# Read: "Layers of the Atmosphere", NOAA JetStream, stratosphere section,
# Read+: 2026-09-19, Claude Opus 5
# Read+: Re-read at both addresses on the Source line, 2026-10-21, Claude
# Read+: Opus 5.5: NOAA, "to around 31 miles (50 km)"; NASA's "Earth's
# Read+: Atmospheric Layers" (January 22, 2013), "extends to 50 kilometers
# Read+: (31 miles) high".
# Source: NOAA JetStream, "Layers of the Atmosphere",
# Source+: https://www.noaa.gov/jetstream/atmosphere/layers-of-atmosphere --
# Source+: stratosphere to about 50 km; and NASA, "Earth's Atmospheric
# Source+: Layers", https://www.nasa.gov/image-article/earths-atmospheric-layers-3/
# Source+: -- the stratosphere extends to 50 km.
# Ref: https://www.noaa.gov/jetstream/atmosphere/layers-of-atmosphere
# Ref: https://www.nasa.gov/image-article/earths-atmospheric-layers-3/
EARTH_THERMOPAUSE_ALTITUDE_KM = 600.0
# Unit: km
# Status: measured V_SOURCED 2026-09-19
# Figures: 2 -- NOAA gives the thermopause at "about 375 miles (600 km)";
# Figures+: 375 miles is 603.5 km, so the km figure carries two.
# Read: "Layers of the Atmosphere", NOAA JetStream, thermosphere and
# Read+: exosphere sections, 2026-09-19, Claude Opus 5
# Read+: Re-read at both addresses on the Source line, 2026-10-21, Claude
# Read+: Opus 5.5: NOAA, "Between about 53 miles (85 km) and 375 miles (600
# Read+: km) lies the thermosphere"; NASA, "extends to 600 kilometers (372
# Read+: miles) high".
# Source: NOAA JetStream, same page,
# Source+: https://www.noaa.gov/jetstream/atmosphere/layers-of-atmosphere --
# Source+: thermosphere from about 85 km to about 600 km, the exosphere
# Source+: beyond; NASA, same page,
# Source+: https://www.nasa.gov/image-article/earths-atmospheric-layers-3/
# Source+: -- the thermosphere extends to 600 km.
# Note: a nominal figure. The thermopause moves with solar activity over
# Note+: roughly 500 to 1,000 km; the drawn shell is not that precise.
EARTH_STRATOPAUSE_RADIUS_KM = EARTH_EQUATORIAL_RADIUS_KM + EARTH_STRATOPAUSE_ALTITUDE_KM
# Derived: 6378.1366 + 50 = 6428 km from Earth's centre. A SUM is good
# Derived+: to the coarsest decimal place among its measured inputs, and
# Derived+: the 50 km altitude carries two figures, so the ones place.
# Unit: km
# Status: derived -- inherits EARTH_EQUATORIAL_RADIUS_KM,
# Status+: EARTH_STRATOPAUSE_ALTITUDE_KM
# Figures: 4 -- set by EARTH_STRATOPAUSE_ALTITUDE_KM (50, 2), good to the
# Figures+: kilometre.
# Note: the top of the lower atmosphere, measured from Earth's centre.
# Note+: The altitude is added to the EQUATORIAL radius, the standard
# Note+: Earth radius, on purpose (Tony, 2026-10-05, L-389). The crust is
# Note+: drawn at the mean radius only because Earth is drawn as a
# Note+: sphere, so this top sits further above the drawn crust than its
# Note+: altitude, by the difference between the two radii. That is the
# Note+: sphere's cost, not an error.
# Note+: Its value in Earth radii and AU is computed from this row
# Note+: (L-345); EARTH_STRATOPAUSE_RADII below is that conversion, since
# Note+: patch D20. Added at patch D19a.
EARTH_THERMOPAUSE_RADIUS_KM = EARTH_EQUATORIAL_RADIUS_KM + EARTH_THERMOPAUSE_ALTITUDE_KM
# Derived: 6378.1366 + 600 = 6980 km from Earth's centre. The 600 km
# Derived+: altitude carries two figures, so the sum is good to tens.
# Unit: km
# Status: derived -- inherits EARTH_EQUATORIAL_RADIUS_KM,
# Status+: EARTH_THERMOPAUSE_ALTITUDE_KM
# Figures: 3 -- set by EARTH_THERMOPAUSE_ALTITUDE_KM (600, 2), good to
# Figures+: tens of kilometres.
# Note: the top of the upper atmosphere, measured from Earth's centre.
# Note+: The altitude is added to the EQUATORIAL radius, as on the
# Note+: stratopause row above (Tony, 2026-10-05, L-389).
# Note+: Its value in Earth radii and AU is computed from this row
# Note+: (L-345); EARTH_THERMOPAUSE_RADII below is that conversion, since
# Note+: patch D20. Added at patch D19a.
EARTH_STRATOPAUSE_RADII = EARTH_STRATOPAUSE_RADIUS_KM / EARTH_EQUATORIAL_RADIUS_KM
# Unit: r_earth
# Conversion: of EARTH_STRATOPAUSE_RADIUS_KM -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).
EARTH_THERMOPAUSE_RADII = EARTH_THERMOPAUSE_RADIUS_KM / EARTH_EQUATORIAL_RADIUS_KM
# Unit: r_earth
# Conversion: of EARTH_THERMOPAUSE_RADIUS_KM -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).
# Note: until L-295 (2026-09-07) SHELL_CONFIGS['Earth'] drew the lower
# Note+: atmosphere at 1.05 radii and the upper at 1.25, visibility choices
# Note+: their own hover text contradicted. Both shells now draw at these
# Note+: two conversions. (Corrected in passing at patch D20: this note
# Note+: still described the old drawing.)

# ---------------------------------------------------------------------
# L-455 (2026-10-18): Earth's numbers a visitor reads in the website's
# words, each a row (provenance-discipline, One Value, One Home and What a
# Visitor Reads). Until today they were typed into data/objects_config.json
# with no row and no citation; the temperatures were in degrees Celsius,
# condensed from the orrery's old Earth hover text (L-331). Temperatures
# are in kelvin (provenance-discipline 2.31).
# ---------------------------------------------------------------------

EARTH_INNER_CORE_TEMPERATURE_K = 5600.0
# Unit: k
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 2 -- the page prints "5,600 K", a round figure; its trailing
# Figures+: zeros are placeholders (Rule 2), and the .0 is Python's.
# Read: "A Guide to Cosmic Temperatures", NASA Scientific Visualization
# Read+: Studio 14374 (August 3, 2023), the inner core's entry, 2026-10-18,
# Read+: Claude Opus 5.5, through the chat's web-fetch tool.
# Source: NASA Scientific Visualization Studio, "A Guide to Cosmic
# Source+: Temperatures" (2023) -- Earth's inner core, a solid ball of iron
# Source+: and nickel about 1,220 km in radius, reaches temperatures up to
# Source+: 5,600 K. https://svs.gsfc.nasa.gov/14374/
# Also: NASA Science, "Facts About Earth" (updated 2025-12-05) gives the
# Also+: inner core as high as 5,400 degrees Celsius (5,673 K), which is the
# Also+: figure the website typed until today; the SVS page prints the store's
# Also+: unit and needs no conversion. The ESRF's 2013 laboratory result
# Also+: (Anzellini et al., Science) puts the inner core boundary near
# Also+: 6,000 +/- 500 degrees Celsius.
# Note: the highest temperature, at the centre. The temperatures of the
# Note+: outer core and the mantle were typed too (4,500 to 5,400, 2,200 to
# Note+: 4,500 and 500 to 2,200 degrees Celsius); no open page carrying them
# Note+: was found, so they came out of the website's words (L-455).

EARTH_SURFACE_COLDEST_K = 184.0
# Unit: k
# Status: measured V_SOURCED 2026-10-18 -- open document
# Figures: 4 -- tenths of a kelvin, the source's place. The source prints
# Figures+: -89.2 degrees Celsius; adding 273.15 gives 183.95, which rounds
# Figures+: half to even to 184.0 (Rule 5).
# Read: "Records of Weather and Climate Extremes", World Meteorological
# Read+: Organization, table as of 31 July 2025, row "Lowest temperature",
# Read+: 2026-10-18, Claude Opus 5.5, through the chat's web-fetch tool.
# Source: World Meteorological Organization, "Records of Weather and
# Source+: Climate Extremes" (table as of 31 July 2025) -- lowest
# Source+: temperature -89.2 degrees Celsius, Vostok, Antarctica, 21 July 1983.
# Source+: https://wmo.int/sites/default/files/2025-07/Table_Records_25Jul2025.pdf
# Note: converted from degrees Celsius by adding 273.15
# Note+: (provenance-discipline 2.31). Replaces the website's typed "minus
# Note+: 80" degrees Celsius.

EARTH_SURFACE_HOTTEST_K = 329.8
# Unit: k
# Status: measured V_SOURCED 2026-10-18 -- open document
# Figures: 4 -- tenths of a kelvin, the source's place. The source prints
# Figures+: 56.7 degrees Celsius; adding 273.15 gives 329.85, which rounds
# Figures+: half to even to 329.8 (Rule 5).
# Read: as EARTH_SURFACE_COLDEST_K, row "Highest temperature".
# Source: World Meteorological Organization, "Records of Weather and
# Source+: Climate Extremes" (table as of 31 July 2025) -- highest
# Source+: temperature 56.7 degrees Celsius, Furnace Creek (Greenland Ranch),
# Source+: California, 10 July 1913.
# Source+: https://wmo.int/sites/default/files/2025-07/Table_Records_25Jul2025.pdf
# Note: converted from degrees Celsius by adding 273.15
# Note+: (provenance-discipline 2.31). Replaces the website's typed 60
# Note+: degrees Celsius.

EARTH_TROPOPAUSE_ALTITUDE_KM = 12.0
# Unit: km
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 2 -- the page prints "about 12 kilometers (7.5 miles)"; the .0
# Figures+: is Python's.
# Read: "Earth's Atmosphere: A Multi-layered Cake", NASA Science (2019,
# Read+: updated 2024-10-22), section "Troposphere", 2026-10-18, Claude
# Read+: Opus 5.5, through the chat's web-fetch tool.
# Source: NASA Science, "Earth's Atmosphere: A Multi-layered Cake" -- the
# Source+: troposphere extends from Earth's surface to, on average, about
# Source+: 12 km.
# Source+: https://science.nasa.gov/earth/earth-atmosphere/earths-atmosphere-a-multi-layered-cake/
# Also: NOAA JetStream, "Layers of the Atmosphere", gives its height by
# Also+: latitude: 18 to 20 km at the equator, 9 km at 50 degrees north and
# Also+: south, just under 6 km at the poles.

EARTH_SURFACE_MEAN_TEMPERATURE_K = 290.0
# Unit: k
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 3 -- whole kelvin, the source's place. The page prints an
# Figures+: average around 17 degrees Celsius (62 degrees Fahrenheit);
# Figures+: adding 273.15 gives 290.15, 290 to the kelvin.
# Read: "Layers of the Atmosphere", NOAA JetStream (last updated
# Read+: 2026-02-17), section "Troposphere", 2026-10-18, Claude Opus 5.5,
# Read+: through the chat's web-fetch tool.
# Source: NOAA JetStream, "Layers of the Atmosphere" -- in the troposphere
# Source+: the temperature drops from an average around 17 degrees Celsius
# Source+: to -51 degrees Celsius at the tropopause.
# Source+: https://www.noaa.gov/jetstream/atmosphere/layers-of-atmosphere
# Note: converted from degrees Celsius by adding 273.15
# Note+: (provenance-discipline 2.31). Replaces the website's typed 15
# Note+: degrees Celsius "at sea level".

EARTH_TROPOPAUSE_TEMPERATURE_K = 222.0
# Unit: k
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 3 -- whole kelvin, the source's place. The page prints -51
# Figures+: degrees Celsius (-60 degrees Fahrenheit); adding 273.15 gives
# Figures+: 222.15, 222 to the kelvin.
# Read: as EARTH_SURFACE_MEAN_TEMPERATURE_K.
# Source: NOAA JetStream, "Layers of the Atmosphere" -- the temperature
# Source+: is about -51 degrees Celsius at the tropopause.
# Source+: https://www.noaa.gov/jetstream/atmosphere/layers-of-atmosphere
# Note: converted from degrees Celsius by adding 273.15
# Note+: (provenance-discipline 2.31). The website typed "minus 60" degrees
# Note+: Celsius here; the page's -60 is in degrees Fahrenheit.

EARTH_THERMOSPHERE_TOP_TEMPERATURE_K = 2000.0
# Unit: k
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 1 -- thousands of kelvin, the source's place. The page prints
# Figures+: 2,000 degrees Celsius, a round figure (Rule 2); adding 273.15
# Figures+: gives 2,273.15, 2,000 to the thousand.
# Read: as EARTH_SURFACE_MEAN_TEMPERATURE_K, section "Thermosphere".
# Source: NOAA JetStream, "Layers of the Atmosphere" -- temperatures in
# Source+: the thermosphere can reach as high as 2,000 degrees Celsius near
# Source+: its top.
# Source+: https://www.noaa.gov/jetstream/atmosphere/layers-of-atmosphere
# Note: converted from degrees Celsius by adding 273.15
# Note+: (provenance-discipline 2.31).

EARTH_LEO_INNER_PERIOD_MIN = 2.0 * math.pi * math.sqrt(EARTH_LEO_INNER_KM ** 3 / EARTH_GM_KM3_S2) / S_PER_MINUTE
# Derived: 2 pi sqrt(6558.1366^3 / 398600.4418) / 60 = 88 min, a
# Derived+: circular orbit's period at the lower edge's radius (88.09 in full).
# Unit: min
# Status: derived 2026-10-18 -- inherits EARTH_LEO_INNER_KM,
# Status+: EARTH_GM_KM3_S2, S_PER_MINUTE
# Figures: 2 -- set by EARTH_LEO_INNER_KM (6560, 3), less one because the
# Figures+: radius enters to the power three halves (Rule 3).
# Note: the period of a satellite on a circular orbit at the lower edge of
# Note+: low Earth orbit, from Kepler's third law with Earth alone. Replaces
# Note+: the website's typed "about 90" minutes. The two pi stays a bare
# Note+: number, as on EARTH_SIDEREAL_ROTATION_PERIOD_H.

EARTH_LEO_OUTER_PERIOD_MIN = 2.0 * math.pi * math.sqrt(EARTH_LEO_OUTER_KM ** 3 / EARTH_GM_KM3_S2) / S_PER_MINUTE
# Derived: 2 pi sqrt(8378.1366^3 / 398600.4418) / 60 = 127 min, at
# Derived+: the upper edge's radius (127.20 in full).
# Unit: min
# Status: derived 2026-10-18 -- inherits EARTH_LEO_OUTER_KM,
# Status+: EARTH_GM_KM3_S2, S_PER_MINUTE
# Figures: 3 -- capped. EARTH_LEO_OUTER_KM carries 8 (the 2,000 km edge is
# Figures+: exact), but the relation is approximate: a two-body circular
# Figures+: period leaves out Earth's equatorial bulge, which changes a real
# Figures+: satellite's period at this height by its inclination, so the
# Figures+: figure is held to the minute (Rule 7, a cap with its reason).
# Note: replaces the website's typed "120" minutes.

APOPHIS_2029_APPROACH_ALTITUDE_KM = 32000.0
# Unit: km
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 2 -- the page prints "about 20,000 miles (32,000 kilometers)";
# Figures+: the trailing zeros are placeholders (Rule 2).
# Read: "Apophis Facts", NASA Science (updated 2026-09-23), introduction
# Read+: and section "Size and Distance", 2026-10-18, Claude Opus 5.5,
# Read+: through the chat's web-fetch tool.
# Source: NASA Science, "Apophis Facts" -- on April 13, 2029 the asteroid
# Source+: Apophis will pass about 32,000 km from Earth's surface, closer than
# Source+: many satellites in geosynchronous orbit, at about 36,000 km in
# Source+: altitude. https://science.nasa.gov/solar-system/asteroids/apophis-facts
# Note: a prediction from the asteroid's orbit, the height above the
# Note+: surface at closest approach. The page gives 32,000 km twice; one
# Note+: sentence of its own, in "What Will Happen in 2029", says 36,000 km
# Note+: beside the same 20,000 miles, which is the geosynchronous figure
# Note+: repeated; 20,000 miles is 32,187 km.

EARTH_CORE_MANTLE_BOUNDARY_TEMPERATURE_K = 4100.0
# Unit: k
# Status: measured V_SOURCED 2026-10-18 -- open full text
# Figures: 2 -- uncertainty 200 K, which places the figure to the hundred
# Figures+: (the ceiling, Report test).
# Read: Andrault, Monteux, Le Bars and Samuel (2016), "The deep Earth may
# Read+: not be cooling down", sections 3.3 and 4, p. 198, 2026-10-18, Claude
# Read+: Opus 5.5, through the chat's web-fetch tool; the same figure read
# Read+: the same day by Gemini 4 (documentation/worksheets/worksheet_gemini4_high_l455_earth_20261018.md).
# Source: Andrault, D., Monteux, J., Le Bars, M. and Samuel, H. (2016),
# Source+: "The deep Earth may not be cooling down", Earth Planet. Sci. Lett.
# Source+: 443, 195-203 -- sec. 4, p. 198: the core-mantle boundary
# Source+: temperature is at, or just below, the solidus of the silicate
# Source+: mantle, at 4100 (+/- 200) K.
# Source+: https://www.ipgp.fr/~samuel/henriIPGP/Publications_files/Andrault_etal.2016.pdf
# Also: Deschamps and Cobden (2022), Front. Earth Sci. 10:1031507, sec. 1,
# Also+: give 3,850 to 4,600 K for an adiabatic outer core; Kawai and
# Also+: Tsuchiya (2009), PNAS 106:22119, give 3,800 +/- 200 K.
# Note: the top of the outer core and the bottom of the lower mantle: one
# Note+: boundary, one temperature. Replaces the website's typed 4,500 and
# Note+: 4,500 degrees Celsius at that boundary, which the papers found by
# Note+: Gemini 4 put several hundred kelvin too high.

EARTH_INNER_CORE_BOUNDARY_TEMPERATURE_K = 5580.0
# Unit: k
# Status: measured V_SOURCED 2026-10-18 -- open full text
# Figures: 2 -- uncertainty 600 K, which places the figure to the hundred
# Figures+: (the ceiling, Report test); prints 5,600.
# Read: as EARTH_CORE_MANTLE_BOUNDARY_TEMPERATURE_K, sec. 3.3, p. 198.
# Source: Andrault, D., Monteux, J., Le Bars, M. and Samuel, H. (2016),
# Source+: "The deep Earth may not be cooling down", Earth Planet. Sci. Lett.
# Source+: 443, 195-203 -- sec. 3.3, p. 198: the melting point of pure iron
# Source+: at the inner core boundary, 6230 (+/- 500) K, lowered by about
# Source+: 650 K for the outer core's light elements, gives an inner core
# Source+: boundary temperature of 5580 (+/- 600) K.
# Source+: https://www.ipgp.fr/~samuel/henriIPGP/Publications_files/Andrault_etal.2016.pdf
# Also: Anzellini et al. (2013), Science 340:464, abstract: pure iron melts
# Also+: at 6230 +/- 500 K at the inner core boundary (the ESRF's "6000
# Also+: degrees"); Nimmo (2007), Treatise on Geophysics 9.09: 5650 +/- 600 K.
# Note: the bottom of the outer core. Replaces the website's typed 5,400
# Note+: degrees Celsius; agrees with EARTH_INNER_CORE_TEMPERATURE_K, NASA's
# Note+: "up to 5,600 K" for the inner core.

EARTH_UPPER_MANTLE_TOP_TEMPERATURE_K = 1646.0
# Unit: k
# Status: measured V_SOURCED 2026-10-18 -- open full text
# Figures: 3 -- uncertainty 35 K, which places the figure to the ten
# Figures+: (the ceiling, Report test); prints 1,650.
# Read: Katsura (2022), "A Revised Adiabatic Temperature Profile for the
# Read+: Mantle", abstract, 2026-10-18, Claude Opus 5.5, through the chat's
# Read+: web-fetch tool; read the same day by Gemini 4 (documentation/worksheets/worksheet_gemini4_high_l455_earth_20261018.md).
# Source: Katsura, T. (2022), "A Revised Adiabatic Temperature Profile for
# Source+: the Mantle", J. Geophys. Res. Solid Earth 127, e2021JB023562,
# Source+: doi:10.1029/2021JB023562 -- abstract: on the adiabat the mantle is
# Source+: 1646 (35) K at a 50-km depth, 1994 (40) K just above the 660-km
# Source+: discontinuity, 1960 (40) K just below it, and 2587 (60) K at a
# Source+: 2,800-km depth. https://d-nb.info/1271218135/34
# Note: near the top of the upper mantle, 50 km down. Replaces the
# Note+: website's typed 500 degrees Celsius, and National Geographic's
# Note+: 1000, which the paper puts several hundred kelvin too low.

EARTH_UPPER_MANTLE_BASE_TEMPERATURE_K = 1994.0
# Unit: k
# Status: measured V_SOURCED 2026-10-18 -- open full text
# Figures: 3 -- uncertainty 40 K, which places the figure to the ten
# Figures+: (the ceiling, Report test); prints 1,990.
# Read: as EARTH_UPPER_MANTLE_TOP_TEMPERATURE_K.
# Source: Katsura, T. (2022), "A Revised Adiabatic Temperature Profile for
# Source+: the Mantle", J. Geophys. Res. Solid Earth 127, e2021JB023562,
# Source+: doi:10.1029/2021JB023562 -- abstract: 1994 (40) K just above the
# Source+: 660-km discontinuity. https://d-nb.info/1271218135/34
# Note: the base of the upper mantle. Replaces the website's typed 2,200
# Note+: degrees Celsius.

EARTH_LOWER_MANTLE_TOP_TEMPERATURE_K = 1960.0
# Unit: k
# Status: measured V_SOURCED 2026-10-18 -- open full text
# Figures: 3 -- uncertainty 40 K, which places the figure to the ten
# Figures+: (the ceiling, Report test); prints 1,960.
# Read: as EARTH_UPPER_MANTLE_TOP_TEMPERATURE_K.
# Source: Katsura, T. (2022), "A Revised Adiabatic Temperature Profile for
# Source+: the Mantle", J. Geophys. Res. Solid Earth 127, e2021JB023562,
# Source+: doi:10.1029/2021JB023562 -- abstract: 1960 (40) K just below the
# Source+: 660-km discontinuity. https://d-nb.info/1271218135/34
# Note: the top of the lower mantle; its bottom is
# Note+: EARTH_CORE_MANTLE_BOUNDARY_TEMPERATURE_K. Replaces the website's
# Note+: typed 2,200 degrees Celsius.

EARTH_ATMOSPHERE_MASS_BELOW_STRATOPAUSE_PERCENT = 99.0
# Unit: percent
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 2 -- the page prints "Over 99%".
# Read: "Demonstrating the Thickness of Atmospheric Layers", UCAR Center
# Read+: for Science Education, section "Background", 2026-10-18, Claude
# Read+: Opus 5.5, through the chat's web-fetch tool; found and read the
# Read+: same day by Gemini 4 (documentation/worksheets/worksheet_gemini4_high_l455_earth_20261018.md).
# Source: UCAR Center for Science Education, "Demonstrating the Thickness
# Source+: of Atmospheric Layers" -- over 99 percent of the mass of Earth's
# Source+: atmosphere is in its two lowest layers, the troposphere and the
# Source+: stratosphere. https://scied.ucar.edu/activity/atmospheric-layers
# Note: "more than", as the page says "over"; the words print it so. The
# Note+: share for the two layers the lower-atmosphere shell holds, up to
# Note+: the stratopause. The website's "99 percent" was typed; this is its
# Note+: source, found by Gemini 4.

EARTH_THERMOPAUSE_LOW_KM = 500.0
# Unit: km
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 1 -- the page prints "between 500 and 1,000 km", round figures.
# Read: "Layers of Earth's Atmosphere" and "The Thermosphere", UCAR Center
# Read+: for Science Education, 2026-10-18, Claude Opus 5.5, through the
# Read+: chat's web-fetch tool.
# Source: UCAR Center for Science Education, "Layers of Earth's
# Source+: Atmosphere" -- the top of the thermosphere can be found anywhere
# Source+: between 500 and 1,000 km above the ground, its height set by how
# Source+: much energy comes from the Sun.
# Source+: https://scied.ucar.edu/learning-zone/atmosphere/layers-earths-atmosphere
# Note: the low end of the thermopause's range. The drawn shell sits at
# Note+: EARTH_THERMOPAUSE_ALTITUDE_KM, NOAA's 600 km, inside it.

EARTH_THERMOPAUSE_HIGH_KM = 1000.0
# Unit: km
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 1 -- the page prints "between 500 and 1,000 km", round figures.
# Read: as EARTH_THERMOPAUSE_LOW_KM.
# Source: UCAR Center for Science Education, "Layers of Earth's
# Source+: Atmosphere" -- the top of the thermosphere can be found anywhere
# Source+: between 500 and 1,000 km above the ground, its height set by how
# Source+: much energy comes from the Sun.
# Source+: https://scied.ucar.edu/learning-zone/atmosphere/layers-earths-atmosphere
# Note: the high end of the thermopause's range.

EARTH_MAGNETOPAUSE_STORM_2005_RADII = 3.0
# Unit: r_earth
# Status: measured V_SOURCED 2026-10-18 -- open full text
# Figures: 1 -- the abstract prints "~3 Re".
# Read: abstract, Dmitriev et al., "Anomalous dynamics of the extremely
# Read+: compressed magnetosphere during 21 January 2005 magnetic storm",
# Read+: arXiv:1402.0927, 2026-10-18, Claude Opus 5.5, through the chat's
# Read+: web-fetch tool.
# Source: Dmitriev, A. V., Suvorova, A. V., Chao, J.-K., Wang, C. B.,
# Source+: Rastaetter, L., Panasyuk, M. I., Lazutin, L. L., Kovtyukh, A. S.,
# Source+: Veselovsky, I. S. and Myagkova, I. N. (2014), "Anomalous dynamics
# Source+: of the extremely compressed magnetosphere during 21 January 2005
# Source+: magnetic storm", J. Geophys. Res. Space Physics 119,
# Source+: doi:10.1002/2013JA019534 -- abstract: during the storm the
# Source+: subsolar magnetopause was continuously inside geosynchronous orbit
# Source+: because of strong compression, at its closest about 3 Earth radii.
# Source+: https://arxiv.org/abs/1402.0927
# Note: the nose's distance from Earth's centre at its closest in that
# Note+: storm, against the quiet standoff drawn. Brings back, with a
# Note+: source, the website note's "under storm compression it can fall
# Note+: inside geostationary orbit".

MOON_SEMI_MAJOR_AXIS_KM = 384400.0
# Unit: km
# Status: measured V_SOURCED 2026-12-24 -- open page
# Figures: 4 -- the page prints "384400." and does not say whether its two
# Figures+: zeros count; JPL's own glossary writes the same distance as
# Figures+: .002570 au, which is four.
# Read: "Planetary Satellite Mean Elements", the table's Moon row:
# Read+: ephemeris DE405/LE405, a (km) "384400."; its text: "Mean elements,
# Read+: in this context, are simply the elements of a precessing ellipse
# Read+: which has been fit in a least squares sense to the numerically
# Read+: integrated orbit." Its reference column reads "n/a" for the Moon.
# Read+: 2026-12-24, Claude Opus 5.6.
# Source: JPL Solar System Dynamics, "Planetary Satellite Mean Elements",
# Source+: the Moon: semi-major axis 384400 km, worked out from JPL's own
# Source+: ephemeris DE405/LE405. https://ssd.jpl.nasa.gov/sats/elem/
# Also: JPL Solar System Dynamics, Glossary, "LD": "a mean semimajor axis
# Also+: for the moon of 384400 km (~.002570 au)",
# Also+: https://ssd.jpl.nasa.gov/glossary/LD.html
# Note: JPL fitted this ellipse to JPL's own ephemeris, so its page is the
# Note+: work behind the figure and not a summary of another's. Until
# Note+: 2026-12-24 the row rested on a fact sheet naming no source (L-600);
# Note+: the value is unchanged.
# Note: the Moon's mean distance. The website's Hill sphere words print it
# Note+: in Earth radii, from this row; the note typed "about 60".

ISS_ALTITUDE_LOW_KM = 370.0
# Unit: km
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 2 -- the page prints "370-460 km", round figures.
# Read: "ISS: International Space Station", ESA, table "On orbit", rows
# Read+: "Orbital altitude" and "Orbital inclination", 2026-10-18, Claude
# Read+: Opus 5.5, through the chat's web-fetch tool.
# Source: ESA, "ISS: International Space Station", table "On orbit" --
# Source+: orbital altitude 370-460 km; orbital inclination 51.6 degrees.
# Source+: https://www.esa.int/Our_Activities/Human_Spaceflight/International_Space_Station/ISS_International_Space_Station
# Note: the low end of the station's height. Replaces the orrery's typed
# Note+: "~400 km".

ISS_ALTITUDE_HIGH_KM = 460.0
# Unit: km
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 2 -- the page prints "370-460 km", round figures.
# Read: as ISS_ALTITUDE_LOW_KM.
# Source: ESA, "ISS: International Space Station", table "On orbit" --
# Source+: orbital altitude 370-460 km.
# Source+: https://www.esa.int/Our_Activities/Human_Spaceflight/International_Space_Station/ISS_International_Space_Station

ISS_INCLINATION_DEG = 51.6
# Unit: deg
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 3 -- the page prints 51.6.
# Read: as ISS_ALTITUDE_LOW_KM.
# Source: ESA, "ISS: International Space Station", table "On orbit" --
# Source+: orbital inclination 51.6 degrees.
# Source+: https://www.esa.int/Our_Activities/Human_Spaceflight/International_Space_Station/ISS_International_Space_Station

HUBBLE_ALTITUDE_KM = 550.0
# Unit: km
# Status: measured V_SOURCED 2026-10-18 -- open document
# Figures: 2 -- the sheet prints "about 340 miles", two figures; 340 miles
# Figures+: is 547.2 km (1.609344 km to the mile, exact), 550 to two.
# Read: "Hubble Space Telescope -- An Overview", NASA fact sheet,
# Read+: 2026-10-18, Claude Opus 5.5, through the chat's web-fetch tool.
# Source: NASA, "Hubble Space Telescope -- An Overview" (fact sheet) --
# Source+: Hubble is currently located about 340 miles above Earth's
# Source+: surface, and completes 15 orbits per day, about one every 95
# Source+: minutes.
# Source+: https://science.nasa.gov/wp-content/uploads/2023/04/hst_overview_fact_sheet.pdf
# Note: converted from miles by the international mile's exact 1.609344
# Note+: km. Replaces the orrery's typed "~540 km".

SATELLITES_FUNCTIONING_COUNT = 15900.0
# Unit: count
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 3 -- the page prints "About 15900".
# Read: "Space Environment Statistics", ESA Space Debris Office, "By the
# Read+: numbers", information last updated 14 October 2026, 2026-10-18,
# Read+: Claude Opus 5.5, through the chat's web-fetch tool.
# Source: ESA Space Debris Office, Space Environment Statistics, "By the
# Source+: numbers" (14 October 2026) -- satellites still functioning in
# Source+: Earth orbit, about 15900, in every orbit.
# Source+: https://sdup.esoc.esa.int/discosweb/statistics/
# Note: a count that changes every month; this row holds ESA's figure of
# Note+: that date. Replaces the orrery's typed "~11,000 active satellites
# Note+: in LEO", which named no source anyone here had read.

LEO_OBJECTS_TRACKED_COUNT = 28015.0
# Unit: count
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 5 -- a catalogue count, every digit meant.
# Read: "Space Environment Statistics", ESA Space Debris Office, table
# Read+: "Current number of orbiting objects per type and orbital regime",
# Read+: row LEO, last update 14 October 2026, 2026-10-18, Claude Opus 5.5,
# Read+: through the chat's web-fetch tool; found by Gemini 4
# Read+: (documentation/worksheets/worksheet_gemini4_high_l455_earth_20261018.md).
# Source: ESA Space Debris Office, Space Environment Statistics (14 October
# Source+: 2026) -- catalogued objects in low Earth orbit, perigee and apogee
# Source+: both below 2,000 km: 28015, of 47142 in all orbits.
# Source+: https://sdup.esoc.esa.int/discosweb/statistics/
# Note: a count that changes every month. Replaces the orrery's typed
# Note+: "35,000 tracked objects" in low orbit, which ESA's table contradicts.

STARLINK_PEAK_ALTITUDE_KM = 550.0
# Unit: km
# Status: measured V_SOURCED 2026-10-18 -- open document
# Figures: 2 -- the newsletter prints "a peak at 550 km", a round figure.
# Read: Matney and Liou, "Overview of the Cataloged Population Over the
# Read+: Past 20 Years", Orbital Debris Quarterly News 29(3), September 2025,
# Read+: p. 6, 2026-10-18, Claude Opus 5.5, through the chat's web-fetch
# Read+: tool; found by Gemini 4 (documentation/worksheets/worksheet_gemini4_high_l455_earth_20261018.md).
# Source: Matney, M. and Liou, J.-C. (2025), "Overview of the Cataloged
# Source+: Population Over the Past 20 Years", NASA Orbital Debris Quarterly
# Source+: News 29(3), p. 6 -- SpaceX's Starlink spacecraft operate mostly
# Source+: below 600 km, with a peak at 550 km.
# Source+: https://www.orbitaldebris.jsc.nasa.gov/quarterly-news/pdfs/ODQNv29i3.pdf
# Also: FCC 21-48 (2021) authorizes Starlink's first-generation shells at
# Also+: 540, 550, 560 and 570 km; FCC 22-91 (2022) the second's at 525 to
# Also+: 535 km.
# Note: where most Starlink satellites fly. Replaces the orrery's typed
# Note+: "~550 km".

STARLINK_WORKING_COUNT = 11140.0
# Unit: count
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 5 -- a count from a satellite catalogue, every digit meant.
# Read: "Space Statistics", Jonathan's Space Report (J. McDowell), the
# Read+: Starlink summary table's "Total" row, data of 15 October 2026,
# Read+: 2026-10-18, Claude Opus 5.5, through the chat's web-fetch tool.
# Source: Jonathan McDowell, Jonathan's Space Report, Starlink statistics
# Source+: (15 October 2026) -- Starlink satellites working in orbit:
# Source+: 11,140 of 11,154 in orbit, 13,015 launched.
# Source+: https://planet4589.org/space/con/star/stats.html
# Note: a count that changes every week. Replaces the orrery's typed
# Note+: "nearly 7,000", which was already stale.

EARTH_VAN_ALLEN_INNER_RADII = 1.5
# Unit: r_earth
# Status: measured V_SOURCED 2026-09-14 -- open full text
# Figures: 2 -- the source prints 1.5.
# Read: sec. 2, Baker et al. (2018) at the Springer link below,
# Read+: 2026-09-21, Claude Opus 5
# Read+: Re-read 2026-10-21, Claude Opus 5.5 at the Springer page the DOI
# Read+: resolves to, full text open: sec. 2, "near the geocentric radial
# Read+: distance of r~1.5R_E at which the inner zone proton fluxes peak".
# Source: Baker, D. N. et al. (2018), "Space Weather Effects in the
# Source+: Earth's Radiation Belts", Space Sci. Rev. 214:17,
# Source+: https://doi.org/10.1007/s11214-017-0452-7 -- sec. 2: inner-zone proton fluxes
# Source+: peak near geocentric r ~ 1.5 R_E.
# Access: open full text,
# Access+: https://link.springer.com/article/10.1007/s11214-017-0452-7
# Access+: (2026-09-13).
# Note: a peak, not an edge; the edges are their own rows since 2026-09-14.
# Note+: Geocentric and equatorial: the frame this row is in (in the
# Note+: Source line until 2026-10-17, L-450). The drawn belt's dots are
# Note+: thickest here (L-330, 2026-10-17).
# Note+: The same number is read a second time in a different frame, kept
# Note+: here as a second reading and not as agreement: Li et al. (2025),
# Note+: doi:10.1029/2024JA033504, centres the inner belt near L = 1.5, and
# Note+: Selesnick et al. (2014), doi:10.1002/2014JA020188 sec. 5, puts the
# Note+: peak near L = 1.5 for 46 and 66 MeV protons against 1.6 for 26 MeV.
# Note+: L and geocentric radii coincide at the magnetic equator, so the
# Note+: agreement here is arithmetic rather than evidence about the frame.
# Record: documentation/worksheets/L321_worksheet_3_van_allen_gemini31pro_20260913.md
# --- the outer belt's band, L-322 C2 (2026-09-22) ---------------------------
# The two ends of the band the outer belt's peak is drawn in. They were prose
# on the peak row's "# Declared:" line, and the orrery's hover typed the band
# again as literal text. Rows now, so the drawn midpoint is an expression
# over them and every display reads the band from here
# (provenance-discipline 2.17, When the source gives a range).

EARTH_VAN_ALLEN_OUTER_BAND_LOW_L = 4.0
# Unit: l_shell
# Status: measured V_SOURCED 2026-09-22 -- open full text
# Figures: 1 -- the source prints "4".
# Read: sec. 1 para. 1, p. 1, the par.nsf.gov copy of Li et al. (2025),
# Read+: 2026-09-22, Claude Opus 5
# Read+: Re-read at the NSF copy on the Source line, 2026-10-21, Claude
# Read+: Opus 5.5: sec. 1 para. 1, "the outer radiation belt which is most
# Read+: intense around L = 4 and 5".
# Source: Li, X., Xiang, Z., Mei, Y., O'Brien, D., Brennan, D., Zhao, H.,
# Source+: Baker, D. N. and Temerin, M. A. (2025), "A New Electron and
# Source+: Proton Radiation Belt Identified by CIRBE/REPTile-2 Measurements
# Source+: After the Magnetic Super Storm of 10 May 2024", J. Geophys. Res.
# Source+: Space Physics 130, e2024JA033504, doi:10.1029/2024JA033504,
# Source+: https://par.nsf.gov/servlets/purl/10575739 --
# Source+: sec. 1: the outer radiation belt is most intense around L = 4
# Source+: and 5.
# Also: Li et al. (2015), doi:10.1002/2014JA020777, sec. 1 -- greatest
# Also+: intensity between 4 and 5 equatorial R_E for electrons above
# Also+: 500 keV. Kellerman et al. (2014), as reported in "Electron
# Also+: intensity measurements by the Cluster/RAPID/IES instrument in
# Also+: Earth's radiation belts and ring current" (2018,
# Also+: arXiv:1809.00902) -- maximum electron flux at L = 4-5. The arXiv
# Also+: paper is the document opened; Kellerman is the layer below it.
# Also+: These two corroborate; they were carried on the peak row's
# Also+: "# Declared:" line until 2026-09-22 and were not re-read, so since
# Also+: 2026-10-17 (L-450) they are not part of the citation a visitor
# Also+: reads.
# Note: the lower end of that band.
# Access: open full text, https://par.nsf.gov/servlets/purl/10575739
# Access+: (2026-09-22), the same paper Wiley serves.

EARTH_VAN_ALLEN_OUTER_BAND_HIGH_L = 5.0
# Unit: l_shell
# Status: measured V_SOURCED 2026-09-22 -- open full text
# Figures: 1 -- the source prints "5".
# Read: sec. 1 para. 1, p. 1, the par.nsf.gov copy of Li et al. (2025),
# Read+: 2026-09-22, Claude Opus 5
# Read+: Re-read at the NSF copy on the Source line, 2026-10-21, Claude
# Read+: Opus 5.5: sec. 1 para. 1, "the outer radiation belt which is most
# Read+: intense around L = 4 and 5".
# Source: Li et al. (2025), doi:10.1029/2024JA033504,
# Source+: https://par.nsf.gov/servlets/purl/10575739 -- sec. 1: the outer
# Source+: radiation belt is most intense around L = 4 and 5.
# Note: the upper end of that band; corroborated as the row above (its
# Note+: Also lines).
# Access: open full text, https://par.nsf.gov/servlets/purl/10575739
# Access+: (2026-09-22).

EARTH_VAN_ALLEN_OUTER_RADII = (EARTH_VAN_ALLEN_OUTER_BAND_LOW_L + EARTH_VAN_ALLEN_OUTER_BAND_HIGH_L) / 2.0
# Derived: the midpoint rule over the two band rows -- (4 + 5) / 2 = 4.5
# Unit: l_shell
# Status: declared 2026-09-22 -- the midpoint of the band held in the two
# Status+: rows above, L-305 item 7
# Figures: exact -- prints 2, the digits of the value its rule gives
# Figures+: (4.5); declared construction: midpoint of
# Figures+: EARTH_VAN_ALLEN_OUTER_BAND_LOW_L, EARTH_VAN_ALLEN_OUTER_BAND_HIGH_L
# Declared: the midpoint of an L band, not a measured peak, and the pick is
# Declared+: ours. The band is the two rows above, each measured and read;
# Declared+: this row carries only the rule. It was typed 4.5 until
# Declared+: 2026-09-22, with the band in prose on this line (L-322 C2).
# Declared+: As an expression it is exact as a construction, so the export
# Declared+: serves 4.5 unrounded and the gallery and the orrery draw the
# Declared+: same ring; counted from its one-figure rows it would have
# Declared+: exported as 4.0 while the orrery drew 4.5.
# Note: a peak, not an edge; the edges are their own rows since 2026-09-14.
# Note+: The unit is L, the McIlwain parameter, because the value is the
# Note+: midpoint of an L band. L equals geocentric distance in Earth radii
# Note+: only where a field line crosses the magnetic equator, so any string
# Note+: printing this row says "at the equator".
# Note+: Baker et al. (2018) was REMOVED from this row's citation on
# Note+: 2026-09-14. His figure 30 uses L* = 4.5 as a selected analysis
# Note+: location and his figure 12 concerns variable peak positions, so
# Note+: neither identifies a universal peak. His span figure is on
# Note+: EARTH_VAN_ALLEN_OUTER_BELT_OUTER_EDGE, which is what it measures.
# Record: documentation/worksheets/L321_worksheet_3_van_allen_gemini31pro_20260913.md

# --- Van Allen belt edges, L-305 item 7 (2026-09-14) ------------------------
# The spans used to live in each peak row's "# Note:" line, as prose, while
# the hovers, the information panel and the gallery config each typed their
# own copy. A Note became a store. These rows hold the figures instead, so a
# string can interpolate one and a checker can compare them.
#
# FRAME: geocentric, in the geomagnetic equatorial plane. That is the frame
# the cited papers state, and Tony ruled on 2026-09-14 that the store holds
# it. The literature is mixed -- Y. X. Li et al. (2023) states the outer
# span in L shells and Baker et al. (2018) states it both ways -- so "the
# frame the source states" only answers once the row names WHICH source its
# figure follows. Each row does, and the frame travels with it.
#
# Design record:
# documentation/DESIGN_a_figure_in_prose_needs_a_home_rev3_20260914.md

EARTH_VAN_ALLEN_INNER_BELT_INNER_EDGE = 1.1
# Unit: r_earth
# Status: measured V_SOURCED 2026-09-14 -- open full text
# Figures: 2 -- the source prints 1.1.
# Read: introduction para. 1, Meredith et al. (2014), read through the Wiley
# Read+: article page (the NORA PDF below did not open that day),
# Read+: 2026-09-21, Claude Opus 5
# Source: Meredith, N. P., Horne, R. B., Kersten, T., Fraser, B. J. and
# Source+: Grew, R. S. (2014), "Global morphology and spectral properties of
# Source+: EMIC waves derived from CRRES observations", J. Geophys. Res.
# Source+: Space Physics 119, 5328-5342, doi:10.1002/2014JA020064, open full
# Source+: text at https://nora.nerc.ac.uk/id/eprint/507469/1/jgra51120.pdf --
# Source+: introduction, first paragraph: the inner belt extends from about
# Source+: 1.1 to 2 Earth radii in the geomagnetic equatorial plane.
# Access: open full text,
# Access+: https://nora.nerc.ac.uk/id/eprint/507469/1/jgra51120.pdf
# Access+: (2026-09-13).
# Note: Meredith states this as background and passes it on from Baker et
# Note+: al. (2007), which is the layer below rather than the source.
# Note+: Koskinen and Kilpua (2022) sec. 1.1 corroborate 1.1 to 2 R_E, and
# Note+: are NOT this row's source, because they state it for the inner
# Note+: ELECTRON belt; the same section puts the energetic protons over
# Note+: about 1.1 to 3 R_E, so they cannot carry a hover calling this belt
# Note+: mainly protons. The figure matched and the scope did not.
# Record: documentation/worksheets/L321_worksheet_3_van_allen_gemini31pro_20260913.md

EARTH_VAN_ALLEN_INNER_BELT_OUTER_EDGE = 2.0
# Unit: r_earth
# Status: measured V_SOURCED 2026-09-14 -- open full text
# Figures: 1 -- the source prints "2", not "2.0", so the stored trailing
# Figures+: zero falls outside its reporting resolution and does not count
# Figures+: (Rule 2). The float keeps 2.0; the count says it is one figure.
# Read: introduction para. 1, Meredith et al. (2014), read through the Wiley
# Read+: article page, 2026-09-21, Claude Opus 5
# Read+: Re-read 2026-10-21, Claude Opus 5.5: the NERC archive's copy of
# Read+: Meredith et al. (2014), "Global morphology and spectral properties
# Read+: of EMIC waves derived from CRRES observations", introduction para.
# Read+: 1, the inner belt "from approximately 1.1 to 2 Earth radii" and
# Read+: the outer "from 3 to 7 RE"; and the NSF copy of Li, Tu et al.
# Read+: (2024), "extends from approximately 3 to 7 Earth radii (RE)".
# Source: Meredith et al. (2014), doi:10.1002/2014JA020064,
# Source+: https://nora.nerc.ac.uk/id/eprint/507469/1/jgra51120.pdf -- introduction,
# Source+: first paragraph, the outer end of the same stated span.
# Access: open full text,
# Access+: https://nora.nerc.ac.uk/id/eprint/507469/1/jgra51120.pdf
# Access+: (2026-09-13).
# Note: two rows rather than a tuple, because provenance is per number and
# Note+: the two edges do not move together. The layer below is Baker et al.
# Note+: (2007), as above.
# Record: documentation/worksheets/L321_worksheet_3_van_allen_gemini31pro_20260913.md

EARTH_VAN_ALLEN_OUTER_BELT_INNER_EDGE = 3.0
# Unit: r_earth
# Status: measured V_SOURCED 2026-09-14 -- open full text
# Figures: 1 -- both sources print "3", so the stored trailing zero does not
# Figures+: count (Rule 2).
# Read: introduction para. 1, Meredith et al. (2014), read through the Wiley
# Read+: article page, and introduction para. 1, Li, Tu et al. (2024) at
# Read+: par.nsf.gov, 2026-09-21, Claude Opus 5
# Source: Meredith et al. (2014), doi:10.1002/2014JA020064, open full text at
# Source+: https://nora.nerc.ac.uk/id/eprint/507469/1/jgra51120.pdf --
# Source+: introduction, first paragraph: the outer belt extends from 3 to 7
# Source+: R_E. Li, Tu,
# Source+: Selesnick and Huang (2024), "Modeling the contribution of
# Source+: precipitation loss to a radiation belt electron dropout observed
# Source+: by Van Allen Probes", J. Geophys. Res. Space Physics 129,
# Source+: e2023JA032171, doi:10.1029/2023JA032171, open full text at
# Source+: https://par.nsf.gov/servlets/purl/10578577 -- introduction, first
# Source+: paragraph, the same span independently.
# Access: open full text,
# Access+: https://nora.nerc.ac.uk/id/eprint/507469/1/jgra51120.pdf and
# Access+: https://par.nsf.gov/servlets/purl/10578577 (2026-09-13).
# Note: the layer below is Paulikas and Blake (1979) with Baker et al.
# Note+: (1986) for Meredith, and Ganushkina et al. (2011) with Van Allen et
# Note+: al. (1958) for Li. Both papers state the span as background.
# Note+: Baker et al. (2018) sec. 2 gives the same inner edge, r ~ 3 R_E
# Note+: from SAMPEX, and reports it reaching L ~ 2.5 under strong driving.
# Record: documentation/worksheets/L321_worksheet_3_van_allen_gemini31pro_20260913.md

EARTH_VAN_ALLEN_OUTER_BELT_OUTER_EDGE = 7.0
# Unit: r_earth
# Status: measured V_SOURCED 2026-09-14 -- open full text
# Figures: 1 -- both sources print "7", so the stored trailing zero does not
# Figures+: count (Rule 2).
# Read: introduction para. 1, Meredith et al. (2014), read through the Wiley
# Read+: article page, and introduction para. 1, Li, Tu et al. (2024) at
# Read+: par.nsf.gov, 2026-09-21, Claude Opus 5
# Read+: Re-read 2026-10-21, Claude Opus 5.5: the NERC archive's copy of
# Read+: Meredith et al. (2014), "Global morphology and spectral properties
# Read+: of EMIC waves derived from CRRES observations", introduction para.
# Read+: 1, the inner belt "from approximately 1.1 to 2 Earth radii" and
# Read+: the outer "from 3 to 7 RE"; and the NSF copy of Li, Tu et al.
# Read+: (2024), "extends from approximately 3 to 7 Earth radii (RE)".
# Source: Meredith et al. (2014), doi:10.1002/2014JA020064,
# Source+: https://nora.nerc.ac.uk/id/eprint/507469/1/jgra51120.pdf, and Li, Tu et
# Source+: al. (2024), doi:10.1029/2023JA032171,
# Source+: https://par.nsf.gov/servlets/purl/10578577 -- both state the outer belt
# Source+: extending to 7 Earth radii, in their introductions.
# Access: open full text,
# Access+: https://nora.nerc.ac.uk/id/eprint/507469/1/jgra51120.pdf and
# Access+: https://par.nsf.gov/servlets/purl/10578577 (2026-09-13).
# Note: the measuring review disagrees on the outside and the disagreement
# Note+: is recorded rather than resolved by silence. Baker et al. (2018),
# Note+: doi:10.1007/s11214-017-0452-7, sec. 2 and 3.4, puts the outer zone
# Note+: at r ~ 3 to >= 6.5 R_E from SAMPEX and, in L, at about 3.0 to 6.5.
# Note+: Koskinen and Kilpua (2022) sec. 1.1 put the outer reach at 7 to 10
# Note+: R_E, which is why 10.4 R_E is not the physical impossibility one
# Note+: checker called it: the belt's outer edge approaches the
# Note+: magnetopause, and magnetopause shadowing is a standard loss
# Note+: mechanism.
# Record: documentation/worksheets/L321_worksheet_3_van_allen_gemini31pro_20260913.md
# Record: documentation/worksheets/Fable51_medium_citation_worksheet_3_van_allen_belts_RETURN.md

# --- magnetosphere: two published models, L-305 (2026-09-12) ----------------
# The magnetopause is Shue et al. (1998), the bow shock is Jelinek et al.
# (2012). They are separate fits in separate frames -- Shue in aberrated GSM,
# Jelinek in aberrated GSE -- and both are rotationally symmetric about the
# aberrated Sun-Earth line, so the two frames share the X axis and nothing
# drawn depends on the difference. Do not "fix" a frame mismatch here; there
# is none to fix. The two models disagree about the magnetopause nose by
# about 1 R_E (Shue's standoff below against Jelinek's own magnetopause fit,
# which this file does not store), which is inside Shue's own fit scatter
# below, and the hovers say so rather than letting the pair read as one
# measurement. (The figures typed here until L-322 C2 were 10.25 and 11.24;
# the first is no longer what the store computes.)
#
# The declared conditions come first because the standoffs are evaluated at
# them. L-314 replaces all three with a measured feed.

# --- Earth's dipole tilt, from IGRF-13's degree-1 coefficients (L-322 C2) --
# IGRF-13 prints no tilt. It prints the three degree-1 Gauss coefficients
# for each epoch, and their secular variation, and Alken et al. (2021) say
# the geomagnetic poles are computed from those three. So the tilt is an
# expression over three coefficient rows, and its rate is the derivative
# over those three and their three rates (provenance-discipline 2.17,
# Rule 6 and Rule 3). The typed 9.6 this block replaces, stored until
# 2026-09-22, was in no epoch of the cited model.
# Epoch 2020.0 of IGRF-13 throughout. A later IGRF generation exists;
# moving these six rows to it is a re-sourcing with its own access check,
# recorded on L-322 and not done here.

DEG_PER_RAD = 180.0 / math.pi
# Unit: deg
# Status: declared 2026-09-22 -- an exact unit conversion, one radian in
# Status+: degrees. Belongs to no body's slice.
# Figures: exact -- a definition, not a measurement.
# Note: neither checker judges this row, because it uses no other store
# Note+: row; its unit is asserted here, not checked. It exists because an
# Note+: angle computed from a pure number cannot take np.degrees under the
# Note+: unit check, so the tilt and its rate multiply by this row instead
# Note+: (provenance-discipline 2.17, Rule 3).

# --- The Sun's turning and the tilt of its equator (L-465, 2026-10-22) ----
# The website's Sun room draws the Sun's rotation axis, as the orrery does,
# and its hover prints the two numbers below. Both come from the IAU's
# rotational elements for the Sun as NASA NAIF's kernel carries them: the
# pole above (SUN_POLE_RA_J2000_DEG, SUN_POLE_DEC_J2000_DEG) and the rate
# here. Since 2026-10-27 (L-465 (a)) the orrery's own axis hover prints
# from these rows and the four below the tilt; until then it typed its Sun
# numbers in planet_visualization_utilities.py, PLANET_ROTATION.

DEG_PER_TURN = 360.0
# Unit: deg
# Status: declared 2026-10-22 -- an exact unit conversion, degrees in one
# Status+: full turn. Belongs to no body's slice.
# Figures: exact -- a definition, not a measurement.
# Read: Table 6, sec. 5.1.1, NIST Guide to the SI (SP 811), chapter 5,
# Read+: "Non-SI units accepted for use with the SI by the CIPM and this
# Read+: Guide", the row "degree -- plane angle", 1 deg = (pi/180) rad,
# Read+: at the address on the Source line, 2026-10-22, Claude Opus 5.5.
# Source: NIST Special Publication 811, sec. 5.1.1, Table 6,
# Source+: https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-5-units-outside-si
# Source+: -- the degree is pi/180 radian, so a full turn, 2 pi radians,
# Source+: is 360 degrees by definition.
# Ref: https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-5-units-outside-si
# Note: exists so the Sun's period below divides a turn by the rate
# Note+: through a row and not a bare 360. Neither checker judges this row;
# Note+: its unit is asserted here, as DEG_PER_RAD's is.

SUN_ROTATION_RATE_DEG_PER_DAY = 14.1844
# Unit: deg_per_day
# Status: measured V_SOURCED 2026-10-22
# Figures: 6 -- the kernel prints 14.18440. Its trailing zero is not
# Figures+: counted: the kernel writes its rates to a fixed number of
# Figures+: places, and nothing in it says the IAU's rate was measured to
# Figures+: that place, so the row claims no more than the digits before it.
# Read: the kernel's text at the address on the Source line, the line
# Read+: "BODY10_PM = ( 84.176 14.18440 0. )", 2026-10-22, Claude Opus 5.5.
# Read+: The sense: the correction to the IAU working group's 2015 report,
# Read+: "Correction to: Report of the IAU Working Group on Cartographic
# Read+: Coordinates and Rotational Elements: 2015", B. A. Archinal, C. H.
# Read+: Acton, A. Conrad and others, its Fig. 1 caption at Springer's
# Read+: page, the address on the Source line, 2026-10-22, Claude Opus 5.5.
# Read: the fact sheet's row "Sidereal rotation period (hrs)* 609.12" and
# Read+: its footnote, at the fact sheet's address on the Source line,
# Read+: 2026-10-27, Claude Opus 5.5. 609.12 hours is 25.380 days, the
# Read+: period this rate gives (SUN_SIDEREAL_ROTATION_PERIOD_D).
# Source: NASA NAIF, planetary constants kernel pck00011.tpc,
# Source+: https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/pck00011.tpc
# Source+: -- BODY10_PM, the angle W of the Sun's prime meridian,
# Source+: 84.176 + 14.18440 d degrees, d in days from J2000; the Sun's
# Source+: values are unchanged in the IAU working group's 2015 report. The
# Source+: sense of the turning: Archinal et al. (2019), Correction to:
# Source+: Report of the IAU Working Group on Cartographic Coordinates and
# Source+: Rotational Elements: 2015, Cel. Mech. Dyn. Astron. 131:61,
# Source+: https://doi.org/10.1007/s10569-019-9925-1 -- Fig. 1 caption:
# Source+: where W increases with time, the body's rotation is prograde.
# Source+: NASA Sun Fact Sheet, D. R. Williams, NASA Goddard Space
# Source+: Flight Center, last updated 9 May 2024,
# Source+: https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html
# Source+: -- "Sidereal rotation period (hrs)* 609.12", and its note: "This
# Source+: is the adopted period at 16 deg. latitude - the actual rotation
# Source+: rate varies with latitude".
# Ref: https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/pck00011.tpc
# Ref: https://doi.org/10.1007/s10569-019-9925-1
# Ref: https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html
# Note: the IAU's rate for the Sun's map frame. The Sun is not solid and
# Note+: does not turn at one rate; this is the rate the frame is defined
# Note+: by. Since 2026-10-27 the orrery's axis hover says so, from
# Note+: SUN_DIFFERENTIAL_ROTATION_EQUATOR_D and _POLE_D below (L-465).

SUN_SIDEREAL_ROTATION_PERIOD_D = DEG_PER_TURN / SUN_ROTATION_RATE_DEG_PER_DAY
# Derived: one full turn divided by the rate, 360 / 14.1844
# Derived+: = 25.3800
# Unit: days
# Status: derived 2026-10-22 -- inherits DEG_PER_TURN,
# Status+: SUN_ROTATION_RATE_DEG_PER_DAY
# Figures: 6 -- set by SUN_ROTATION_RATE_DEG_PER_DAY (14.1844, 6)
# Note: the SIDEREAL period, one turn measured against the stars. Printed
# Note+: in the website's Sun room, on the rotation axis's hover.

SUN_EQUATOR_TILT_DEG = math.acos(math.sin(SUN_POLE_DEC_J2000_DEG / DEG_PER_RAD) * math.cos(EARTH_OBLIQUITY_J2000_DEG / DEG_PER_RAD) - math.cos(SUN_POLE_DEC_J2000_DEG / DEG_PER_RAD) * math.sin(EARTH_OBLIQUITY_J2000_DEG / DEG_PER_RAD) * math.sin(SUN_POLE_RA_J2000_DEG / DEG_PER_RAD)) * DEG_PER_RAD
# Derived: the angle between the Sun's pole and the pole of the drawing's
# Derived+: ecliptic of J2000, which is the tilt of the Sun's equator from
# Derived+: the plane of Earth's orbit. The ecliptic pole sits at right
# Derived+: ascension 270 degrees and declination 90 degrees less the
# Derived+: frame's obliquity, so the cosine of the angle is
# Derived+: sin(dec) cos(eps) - cos(dec) sin(eps) sin(ra) = 7.25
# Unit: deg
# Status: derived 2026-10-22 -- inherits SUN_POLE_DEC_J2000_DEG,
# Status+: EARTH_OBLIQUITY_J2000_DEG, SUN_POLE_RA_J2000_DEG, DEG_PER_RAD
# Figures: 3 -- hundredths of a degree, the place of SUN_POLE_RA_J2000_DEG
# Figures+: (286.13) and SUN_POLE_DEC_J2000_DEG (63.87). The tilt is an
# Figures+: angle between two directions and moves degree for degree with
# Figures+: the pole, so it keeps the pole's place; counting the pole's four
# Figures+: figures would claim thousandths, a place finer than the pole is
# Figures+: given to (provenance-discipline, Rule 3: a function that
# Figures+: magnifies its input's uncertainty drops a figure, said here).
# Note: printed in the website's Sun room, on the rotation axis's hover.

# --- The Sun's turning, for the orrery's axis hover (L-465 (a), 2026-10-27)
# Four rows the orrery's Sun axis hover prints beside the period and the
# tilt above, in the words Tony confirmed at the talk of 2026-10-27
# (documentation/DESIGN_talk_20261027_rulings.md, section 5; the Carrington
# words his of the same evening). Two pages, both read that evening.

SUN_ADOPTED_PERIOD_LATITUDE_DEG = 16
# Unit: deg
# Status: measured V_SOURCED 2026-10-27
# Figures: 2 -- the fact sheet prints "16 deg." with no decimal.
# Read: the footnote to the fact sheet's row "Sidereal rotation period
# Read+: (hrs)*", "This is the adopted period at 16 deg. latitude", at the
# Read+: address on the Source line, 2026-10-27, Claude Opus 5.5.
# Source: NASA Sun Fact Sheet, D. R. Williams, NASA Goddard Space Flight
# Source+: Center, last updated 9 May 2024,
# Source+: https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html --
# Source+: the sidereal rotation period 609.12 hours "is the adopted period
# Source+: at 16 deg. latitude".
# Ref: https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html
# Note: the latitude at which the period in SUN_SIDEREAL_ROTATION_PERIOD_D
# Note+: is the Sun's turn. Printed on the orrery's Sun axis hover.
# Note: DECIDED 2026-12-24 (L-600): the sheet is this figure's own source,
# Note+: not a summary of another's. The figure says which latitude the
# Note+: sheet's OWN adopted period belongs to, and the sheet prints the rule
# Note+: it comes from beside it: 14.37 - 2.33 sin^2 L - 1.56 sin^4 L degrees
# Note+: per day. At L = 16 that is 14.184, the adopted rate
# Note+: (SUN_ROTATION_RATE_DEG_PER_DAY); at 15 it is 14.207 and at 17
# Note+: 14.159, so 16 is the whole degree it gives. Page read again, and
# Note+: the rule worked out, 2026-12-24, Claude Opus 5.6. The sheet does not
# Note+: say whose rule it is. Other published rules put the same period at
# Note+: another latitude, so the words keep "adopted" and the sheet's name.

SUN_DIFFERENTIAL_ROTATION_EQUATOR_D = 25
# Unit: days
# Status: measured V_SOURCED 2026-10-27
# Figures: 2 -- the page prints "every 25 days", a whole number of days.
# Read: the page's first paragraph, "the Sun rotates every 25 days at the
# Read+: equator and takes progressively longer to rotate at higher
# Read+: latitudes, up to 35 days at the poles. This is known as
# Read+: differential rotation.", at the address on the Source line,
# Read+: 2026-10-27, Claude Opus 5.5.
# Source: NASA SOHO, "Differential Rotation of the Sun" (Grades 9-12),
# Source+: lesson page by Ginger Sutula,
# Source+: https://soho.nascom.nasa.gov/explore/lessons/diffrot9_12.html
# Source+: -- "the Sun rotates every 25 days at the equator".
# Ref: https://soho.nascom.nasa.gov/explore/lessons/diffrot9_12.html
# Note: an agency page that names no source of its own, which
# Note+: provenance-discipline reads as a lead. Cited here on Tony's
# Note+: ruling of 2026-10-27 (L-465); a work behind the figure, when
# Note+: one is found and opened, re-homes it.
# Note+: The fact sheet's latitude formula gives about 25.1 days at the
# Note+: equator, which agrees.

SUN_DIFFERENTIAL_ROTATION_POLE_D = 35
# Unit: days
# Status: measured V_SOURCED 2026-10-27
# Figures: 2 -- the page prints "up to 35 days", a whole number of days.
# Read: as SUN_DIFFERENTIAL_ROTATION_EQUATOR_D, the same sentence,
# Read+: 2026-10-27, Claude Opus 5.5.
# Source: NASA SOHO, "Differential Rotation of the Sun" (Grades 9-12),
# Source+: lesson page by Ginger Sutula,
# Source+: https://soho.nascom.nasa.gov/explore/lessons/diffrot9_12.html
# Source+: -- "up to 35 days at the poles".
# Ref: https://soho.nascom.nasa.gov/explore/lessons/diffrot9_12.html
# Note: an agency page that names no source of its own, which
# Note+: provenance-discipline reads as a lead. Cited here on Tony's
# Note+: ruling of 2026-10-27 (L-465); a work behind the figure, when
# Note+: one is found and opened, re-homes it.
# Note+: The fact sheet's latitude formula gives about 34.4 days at the
# Note+: pole, inside the page's "up to".

SUN_CARRINGTON_SYNODIC_PERIOD_D = 27.28
# Unit: days
# Status: measured V_SOURCED 2026-10-27
# Figures: 4 -- the page prints 27.28.
# Read: the page's paragraph "The Carrington Rotations are named for
# Read+: Richard Carrington, an astronomer who first noted that sunspots
# Read+: rotate every 27.28 days. Rotations are numbered starting with 9
# Read+: November 1853.", at the address on the Source line, 2026-10-27,
# Read+: Claude Opus 5.5.
# Source: NASA SOHO, "Differential Rotation of the Sun" (Grades 9-12),
# Source+: lesson page by Ginger Sutula,
# Source+: https://soho.nascom.nasa.gov/explore/lessons/diffrot9_12.html
# Source+: -- "sunspots rotate every 27.28 days. Rotations are numbered
# Source+: starting with 9 November 1853."
# Ref: https://soho.nascom.nasa.gov/explore/lessons/diffrot9_12.html
# Note: an agency page that names no source of its own, which
# Note+: provenance-discipline reads as a lead. Cited here on Tony's
# Note+: ruling of 2026-10-27 (L-465); a work behind the figure, when
# Note+: one is found and opened, re-homes it.
# Note+: The turn as seen from Earth, which moves along its orbit
# Note+: meanwhile; against the stars it is SUN_SIDEREAL_ROTATION_PERIOD_D.
# Note+: That the turn seen from Earth is the longer because Earth moves
# Note+: along its orbit meanwhile is the hover's wording, Tony's of
# Note+: 2026-10-27; neither page read states it, and no year length is
# Note+: typed here to work it. The date the count starts is printed in
# Note+: words on the hover, where its source is cited.

EARTH_IGRF13_G10_NT = -29404.8
# Unit: nt
# Status: measured V_SOURCED 2026-09-22 -- open file
# Figures: 6 -- the file prints the 2020.0 column to 0.1 nT, its reporting
# Figures+: resolution (the definitive epochs print to 0.01 nT). A published
# Figures+: error budget for the model exists and was not opened; recorded
# Figures+: on L-322 as a class.
# Read: row "g 1 0", column 2020.0, igrf13coeffs.txt, 2026-09-21,
# Read+: Claude Opus 5
# Read+: Re-read at NOAA NCEI's copy of the file, the address on the Source
# Read+: line, 2026-10-21, Claude Opus 5.5: g 1 0 -29404.8 and 5.7, g 1 1
# Read+: -1450.9 and 7.4, h 1 1 4652.5 and -25.9 (2020.0, and SV 2020-25).
# Source: IGRF-13 coefficient file igrf13coeffs.txt, https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt
# Source+: (IAGA Working Group
# Source+: V-MOD, served by NOAA NCEI) -- g(1,0) at epoch 2020.0 is
# Source+: -29404.8 nT. The model is Alken, P. et al. (2021), "International
# Source+: Geomagnetic Reference Field: the thirteenth generation", Earth
# Source+: Planets Space 73:49, https://doi.org/10.1186/s40623-020-01288-x, which names
# Source+: this file as the digital form of its Table 2.
# Access: open, https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt
# Access+: (2026-09-21).

EARTH_IGRF13_G11_NT = -1450.9
# Unit: nt
# Status: measured V_SOURCED 2026-09-22 -- open file
# Figures: 5 -- the file prints the 2020.0 column to 0.1 nT, as above.
# Read: row "g 1 1", column 2020.0, igrf13coeffs.txt, 2026-09-21,
# Read+: Claude Opus 5
# Read+: Re-read at NOAA NCEI's copy of the file, the address on the Source
# Read+: line, 2026-10-21, Claude Opus 5.5: g 1 0 -29404.8 and 5.7, g 1 1
# Read+: -1450.9 and 7.4, h 1 1 4652.5 and -25.9 (2020.0, and SV 2020-25).
# Source: IGRF-13 coefficient file igrf13coeffs.txt,
# Source+: https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt -- g(1,1) at epoch
# Source+: 2020.0 is -1450.9 nT. Alken et al. (2021),
# Source+: https://doi.org/10.1186/s40623-020-01288-x.
# Access: open, https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt
# Access+: (2026-09-21).

EARTH_IGRF13_H11_NT = 4652.5
# Unit: nt
# Status: measured V_SOURCED 2026-09-22 -- open file
# Figures: 5 -- the file prints the 2020.0 column to 0.1 nT, as above.
# Read: row "h 1 1", column 2020.0, igrf13coeffs.txt, 2026-09-21,
# Read+: Claude Opus 5
# Read+: Re-read at NOAA NCEI's copy of the file, the address on the Source
# Read+: line, 2026-10-21, Claude Opus 5.5: g 1 0 -29404.8 and 5.7, g 1 1
# Read+: -1450.9 and 7.4, h 1 1 4652.5 and -25.9 (2020.0, and SV 2020-25).
# Source: IGRF-13 coefficient file igrf13coeffs.txt,
# Source+: https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt -- h(1,1) at epoch
# Source+: 2020.0 is 4652.5 nT. Alken et al. (2021),
# Source+: https://doi.org/10.1186/s40623-020-01288-x.
# Access: open, https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt
# Access+: (2026-09-21).

EARTH_IGRF13_G10_SV_NT_PER_YEAR = 5.7
# Unit: nt_per_year
# Status: measured V_SOURCED 2026-09-22 -- open file
# Figures: 2 -- the file prints the 2020-25 secular variation to 0.1 nT
# Figures+: per year.
# Read: row "g 1 0", column "SV 2020-25", igrf13coeffs.txt, 2026-09-21,
# Read+: Claude Opus 5
# Read+: Re-read at NOAA NCEI's copy of the file, the address on the Source
# Read+: line, 2026-10-21, Claude Opus 5.5: g 1 0 -29404.8 and 5.7, g 1 1
# Read+: -1450.9 and 7.4, h 1 1 4652.5 and -25.9 (2020.0, and SV 2020-25).
# Source: IGRF-13 coefficient file igrf13coeffs.txt,
# Source+: https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt -- the predicted rate
# Source+: of change of g(1,0) over 2020-2025 is 5.7 nT per year. Alken et
# Source+: al. (2021), https://doi.org/10.1186/s40623-020-01288-x.
# Access: open, https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt
# Access+: (2026-09-21).

EARTH_IGRF13_G11_SV_NT_PER_YEAR = 7.4
# Unit: nt_per_year
# Status: measured V_SOURCED 2026-09-22 -- open file
# Figures: 2 -- the file prints the 2020-25 secular variation to 0.1 nT
# Figures+: per year.
# Read: row "g 1 1", column "SV 2020-25", igrf13coeffs.txt, 2026-09-21,
# Read+: Claude Opus 5
# Read+: Re-read at NOAA NCEI's copy of the file, the address on the Source
# Read+: line, 2026-10-21, Claude Opus 5.5: g 1 0 -29404.8 and 5.7, g 1 1
# Read+: -1450.9 and 7.4, h 1 1 4652.5 and -25.9 (2020.0, and SV 2020-25).
# Source: IGRF-13 coefficient file igrf13coeffs.txt,
# Source+: https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt -- the predicted rate
# Source+: of change of g(1,1) over 2020-2025 is 7.4 nT per year. Alken et
# Source+: al. (2021), https://doi.org/10.1186/s40623-020-01288-x.
# Access: open, https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt
# Access+: (2026-09-21).

EARTH_IGRF13_H11_SV_NT_PER_YEAR = -25.9
# Unit: nt_per_year
# Status: measured V_SOURCED 2026-09-22 -- open file
# Figures: 3 -- the file prints the 2020-25 secular variation to 0.1 nT
# Figures+: per year.
# Read: row "h 1 1", column "SV 2020-25", igrf13coeffs.txt, 2026-09-21,
# Read+: Claude Opus 5
# Read+: Re-read at NOAA NCEI's copy of the file, the address on the Source
# Read+: line, 2026-10-21, Claude Opus 5.5: g 1 0 -29404.8 and 5.7, g 1 1
# Read+: -1450.9 and 7.4, h 1 1 4652.5 and -25.9 (2020.0, and SV 2020-25).
# Source: IGRF-13 coefficient file igrf13coeffs.txt,
# Source+: https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt -- the predicted rate
# Source+: of change of h(1,1) over 2020-2025 is -25.9 nT per year. Alken
# Source+: et al. (2021), https://doi.org/10.1186/s40623-020-01288-x.
# Access: open, https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt
# Access+: (2026-09-21).

EARTH_DIPOLE_TILT_DEG = math.atan(math.sqrt(EARTH_IGRF13_G11_NT**2 + EARTH_IGRF13_H11_NT**2) / abs(EARTH_IGRF13_G10_NT)) * DEG_PER_RAD
# Derived: the angle between the dipole axis and the rotation axis at epoch
# Derived+: 2020.0, arctan(sqrt(g11^2 + h11^2) / |g10|) in degrees
# Derived+: = 9.4105
# Unit: deg
# Status: derived 2026-09-22 -- inherits EARTH_IGRF13_G10_NT,
# Status+: EARTH_IGRF13_G11_NT, EARTH_IGRF13_H11_NT, DEG_PER_RAD
# Figures: 5 -- set by EARTH_IGRF13_G11_NT and EARTH_IGRF13_H11_NT (5 each),
# Figures+: through the sum of their squares. The tilt moves, and IGRF-13
# Figures+: publishes the rate, so the value is shown at this count with its
# Figures+: epoch and the rate row below beside it rather than capped
# Figures+: (provenance-discipline 2.17, Show or cap).
# Source: Alken et al. (2021), "International Geomagnetic Reference Field:
# Source+: the thirteenth generation", Earth Planets Space 73:49,
# Source+: https://doi.org/10.1186/s40623-020-01288-x -- the geomagnetic poles, and so
# Source+: the dipole's tilt, are computed from the three degree-1 Gauss
# Source+: coefficients; the paper prints no tilt of its own. Its Table 4
# Source+: gives the 2020.0 north geomagnetic pole at 80.65 N, -72.68 E.
# Read: Table 4, 2026-09-21, Claude Opus 5.
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in the journal's own open
# Read+: page, where the DOI resolves: Table 4, "Magnetic pole position
# Read+: since 1900 determined from IGRF-13", row 2020.0, north geomagnetic
# Read+: pole 80.65, -72.68. Table 3 lists magnetic observatories, so Table
# Read+: 4 stands (the coordination brief of 2026-10-21 carried a Gemini
# Read+: claim of Table 3).
# Access: open full text,
# Access+: https://link.springer.com/article/10.1186/s40623-020-01288-x
# Access+: (2026-09-21).
# Note: this row computes the tilt from those coefficients, and they
# Note+: reproduce Table 4's pole as 80.6512 N, -72.6797 E. Both were in the
# Note+: Source line until 2026-10-17 (L-450).
# Note: promoted to the store 2026-09-15 (L-231) because a value cannot be
# Note+: quoted on the web page unless the store carries it. It previously
# Note+: lived only as a literal in PLANET_DIPOLE, which made it a sourced
# Note+: value with a home outside the citation home. PLANET_DIPOLE reads
# Note+: this row; the fuller note and source strings stay in that table
# Note+: because the cone's hover reads them.
# Note+: An uncited 11 degrees once typed in earth_visualization_shells.py
# Note+: was removed from the code by L-305 and from its last comment at
# Note+: L-322 C2.

EARTH_DIPOLE_TILT_RATE_DEG_PER_YEAR = ((abs(EARTH_IGRF13_G10_NT) * (EARTH_IGRF13_G11_NT * EARTH_IGRF13_G11_SV_NT_PER_YEAR + EARTH_IGRF13_H11_NT * EARTH_IGRF13_H11_SV_NT_PER_YEAR) / math.sqrt(EARTH_IGRF13_G11_NT**2 + EARTH_IGRF13_H11_NT**2) + math.sqrt(EARTH_IGRF13_G11_NT**2 + EARTH_IGRF13_H11_NT**2) * EARTH_IGRF13_G10_SV_NT_PER_YEAR) / (EARTH_IGRF13_G11_NT**2 + EARTH_IGRF13_H11_NT**2 + EARTH_IGRF13_G10_NT**2)) * DEG_PER_RAD
# Derived: the time derivative of EARTH_DIPOLE_TILT_DEG at epoch 2020.0,
# Derived+: from the three coefficients and their three rates. With
# Derived+: H = sqrt(g11^2 + h11^2), d(tilt)/dt is
# Derived+: (|g10| (g11 g11' + h11 h11') / H - H d|g10|/dt) / (H^2 + g10^2),
# Derived+: in radians per year, and d|g10|/dt is -g10' because g10 is
# Derived+: negative, which is why the second term is added in the code.
# Derived+: Negative: the tilt is decreasing. = -0.0493
# Unit: deg_per_year
# Status: derived 2026-09-22 -- inherits EARTH_IGRF13_G10_NT,
# Status+: EARTH_IGRF13_G11_NT, EARTH_IGRF13_H11_NT,
# Status+: EARTH_IGRF13_G10_SV_NT_PER_YEAR, EARTH_IGRF13_G11_SV_NT_PER_YEAR,
# Status+: EARTH_IGRF13_H11_SV_NT_PER_YEAR, DEG_PER_RAD
# Figures: 3 -- set by the sum EARTH_IGRF13_G11_NT *
# Figures+: EARTH_IGRF13_G11_SV_NT_PER_YEAR + EARTH_IGRF13_H11_NT *
# Figures+: EARTH_IGRF13_H11_SV_NT_PER_YEAR, whose two terms are each good
# Figures+: to the thousands of nT^2 per year. Written as the derivative and
# Figures+: never as a difference of two evaluated tilts, which would take
# Figures+: its count from the main field's places instead
# Figures+: (provenance-discipline 2.17, Rule 3).

EARTH_SOLAR_WIND_PRESSURE_NPA = 2.0
# Unit: npa
# Status: declared pending 2026-09-12 -- L-314
# Figures: exact -- prints 1, the digits it was chosen with: Shue et al.
# Figures+: (1998) use Dp = 2 nPa. A declared condition, not a measurement;
# Figures+: the .0 is Python's (Rule 2).
# Declared: the solar wind dynamic pressure both fits are evaluated at.
# Declared+: Shue et al. (1998) p. 17,695 uses Dp = 2 nPa as an average
# Declared+: value, which is the paper's own reason for this pick. It sits
# Declared+: inside Shue's fitted range (0.5 to 8.5 nPa, p. 17,693) and
# Declared+: inside Jelinek's recommended range (0.6 to 11 nPa, conclusion
# Declared+: para. 30).
# Note: Shue's Dp includes the helium contribution by the factor
# Note+: (1 + 0.04 N_alpha), where N_alpha is the He++ concentration as a
# Note+: PERCENTAGE, 4 percent being used when it is missing -- so a factor
# Note+: of 1.16, not 1.0016 (fig. 1 caption, p. 17,692). A feed reporting
# Note+: proton density alone inherits that assumption. See L-314.

EARTH_SOLAR_WIND_BZ_NT = 0.0
# Unit: nt
# Status: declared pending 2026-09-12 -- L-314
# Figures: exact -- prints 1, because a zero prints as 0 (Rule 7). A
# Figures+: declared condition, not a measurement; the .0 is Python's
# Figures+: (Rule 2).
# Declared: a neutral midpoint chosen here, NOT a figure from the paper.
# Declared+: Shue's own averages are +/- 4 nT, northward and southward taken
# Declared+: separately (p. 17,695). Zero is the unloaded case the drawn
# Declared+: shape shows, and it sits inside the fitted range
# Declared+: -18 nT < Bz < 15 nT (p. 17,693).

EARTH_SOLAR_WIND_SPEED_KM_S = 400.0
# Unit: km_s
# Status: declared pending 2026-09-12 -- L-314
# Figures: exact -- a declared condition, not a measurement (Rule 2).
# Declared: a nominal speed whose reason is NOT YET WRITTEN, and that is the
# Declared+: honest state of this row. The 410 km/s on Shue p. 17,694 is the
# Declared+: speed during one January 1997 event and does not source a
# Declared+: nominal figure.
# Note: neither standoff depends on this. It sets the aberration angle,
# Note+: atan(v_orbit / v_sw), about 4.3 degrees at this value.

EARTH_MAGNETOPAUSE_SHUE_A1_RADII = 10.22
# Unit: r_earth
# Status: measured V_SOURCED 2026-09-11 -- open full text
# Figures: 4 -- Table 1 prints 10.22, uncertainty 0.10
# Read: Table 1 "After Fit", p. 17,698, 2026-09-11, Claude Fable 5.1
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in Tony's copy of the paper in
# Read+: papers/, downloaded from the DOI on the Source line, which AGU
# Read+: serves free to read but refuses automated readers: Table 1 "After
# Read+: Fit", a1 10.22 +/- 0.10, a2 1.29 +/- 0.06, a3 0.184 +/- 0.007, a4
# Read+: 8.14 +/- 0.39, a5 6.6 +/- 0.5, a6 0.58 +/- 0.01, a7 -0.007 +/-
# Read+: 0.0005, a8 0.024 +/- 0.0004; p. 17,697, the improved model's
# Read+: uncertainty 1.23 R_E.
# Source: Shue, J.-H., Song, P., Russell, C. T., Steinberg, J. T., Chao,
# Source+: J. K., Zastenker, G., Vaisberg, O. L., Kokubun, S., Singer, H. J.,
# Source+: Detman, T. R. and Kawano, H. (1998), "Magnetopause location under
# Source+: extreme solar wind conditions", J. Geophys. Res. 103(A8),
# Source+: 17691-17700, https://doi.org/10.1029/98JA01103 -- Table 1 "After Fit" row a1,
# Source+: p. 17,698: 10.22 +/- 0.10 R_E. The leading term of eq. 10.
# Access: open full text, https://doi.org/10.1029/98JA01103, read from the
# Access+: PDF 2026-09-11. Sandbox fetches of the DOI page are refused by bot
# Access+: detection, which is not a paywall; the download was Tony's.
# Record: documentation/L305_gap1_read_record_20260911.md
# Note: eq. 10, p. 17,697, is the standoff --
# Note+: r0 = {a1 + a2 tanh[a3 (Bz + a4)]} Dp^(-1/a5), with Bz in nT, Dp in
# Note+: nPa and r0 in Earth radii. The +/- figures on rows a1 to a8 are
# Note+: standard deviations from 200 Monte Carlo refits (p. 17,698).

EARTH_MAGNETOPAUSE_SHUE_A2_RADII = 1.29
# Unit: r_earth
# Status: measured V_SOURCED 2026-09-11 -- open full text
# Figures: 3 -- Table 1 prints 1.29, uncertainty 0.06
# Read: Table 1 "After Fit", p. 17,698, 2026-09-11, Claude Fable 5.1
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in Tony's copy of the paper in
# Read+: papers/, downloaded from the DOI on the Source line, which AGU
# Read+: serves free to read but refuses automated readers: Table 1 "After
# Read+: Fit", a1 10.22 +/- 0.10, a2 1.29 +/- 0.06, a3 0.184 +/- 0.007, a4
# Read+: 8.14 +/- 0.39, a5 6.6 +/- 0.5, a6 0.58 +/- 0.01, a7 -0.007 +/-
# Read+: 0.0005, a8 0.024 +/- 0.0004; p. 17,697, the improved model's
# Read+: uncertainty 1.23 R_E.
# Source: Shue et al. (1998), https://doi.org/10.1029/98JA01103 -- Table 1 "After Fit"
# Source+: row a2, p. 17,698: 1.29 +/- 0.06 R_E. The amplitude of eq. 10's
# Source+: Bz term.
# Access: open full text, https://doi.org/10.1029/98JA01103 (2026-09-11).

EARTH_MAGNETOPAUSE_SHUE_A3_PER_NT = 0.184
# Unit: per_nt
# Status: measured V_SOURCED 2026-09-11 -- open full text
# Figures: 3 -- Table 1 prints 0.184, uncertainty 0.007
# Read: Table 1 "After Fit", p. 17,698, 2026-09-11, Claude Fable 5.1
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in Tony's copy of the paper in
# Read+: papers/, downloaded from the DOI on the Source line, which AGU
# Read+: serves free to read but refuses automated readers: Table 1 "After
# Read+: Fit", a1 10.22 +/- 0.10, a2 1.29 +/- 0.06, a3 0.184 +/- 0.007, a4
# Read+: 8.14 +/- 0.39, a5 6.6 +/- 0.5, a6 0.58 +/- 0.01, a7 -0.007 +/-
# Read+: 0.0005, a8 0.024 +/- 0.0004; p. 17,697, the improved model's
# Read+: uncertainty 1.23 R_E.
# Source: Shue et al. (1998), https://doi.org/10.1029/98JA01103 -- Table 1 "After Fit"
# Source+: row a3, p. 17,698: 0.184 +/- 0.007 per nT. The scale inside
# Source+: eq. 10's hyperbolic tangent.
# Access: open full text, https://doi.org/10.1029/98JA01103 (2026-09-11).

EARTH_MAGNETOPAUSE_SHUE_A4_NT = 8.14
# Unit: nt
# Status: measured V_SOURCED 2026-09-11 -- open full text
# Figures: 3 -- Table 1 prints 8.14, uncertainty 0.39
# Read: Table 1 "After Fit", p. 17,698, 2026-09-11, Claude Fable 5.1
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in Tony's copy of the paper in
# Read+: papers/, downloaded from the DOI on the Source line, which AGU
# Read+: serves free to read but refuses automated readers: Table 1 "After
# Read+: Fit", a1 10.22 +/- 0.10, a2 1.29 +/- 0.06, a3 0.184 +/- 0.007, a4
# Read+: 8.14 +/- 0.39, a5 6.6 +/- 0.5, a6 0.58 +/- 0.01, a7 -0.007 +/-
# Read+: 0.0005, a8 0.024 +/- 0.0004; p. 17,697, the improved model's
# Read+: uncertainty 1.23 R_E.
# Source: Shue et al. (1998), https://doi.org/10.1029/98JA01103 -- Table 1 "After Fit"
# Source+: row a4, p. 17,698: 8.14 +/- 0.39 nT. The Bz offset inside
# Source+: eq. 10's hyperbolic tangent.
# Access: open full text, https://doi.org/10.1029/98JA01103 (2026-09-11).

EARTH_MAGNETOPAUSE_SHUE_A5 = 6.6
# Unit: inverse_exponent
# Status: measured V_SOURCED 2026-09-11 -- open full text
# Figures: 2 -- Table 1 prints 6.6, uncertainty 0.5
# Read: Table 1 "After Fit", p. 17,698, 2026-09-11, Claude Fable 5.1
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in Tony's copy of the paper in
# Read+: papers/, downloaded from the DOI on the Source line, which AGU
# Read+: serves free to read but refuses automated readers: Table 1 "After
# Read+: Fit", a1 10.22 +/- 0.10, a2 1.29 +/- 0.06, a3 0.184 +/- 0.007, a4
# Read+: 8.14 +/- 0.39, a5 6.6 +/- 0.5, a6 0.58 +/- 0.01, a7 -0.007 +/-
# Read+: 0.0005, a8 0.024 +/- 0.0004; p. 17,697, the improved model's
# Read+: uncertainty 1.23 R_E.
# Source: Shue et al. (1998), https://doi.org/10.1029/98JA01103 -- Table 1 "After Fit"
# Source+: row a5, p. 17,698: 6.6 +/- 0.5. The pressure exponent, r0 varying
# Source+: as Dp^(-1/a5).
# Access: open full text, https://doi.org/10.1029/98JA01103 (2026-09-11).
# Note: the name carries no unit suffix because the value has no physical
# Note+: dimension. The "# Unit:" line above is the declaration, and since
# Note+: L-322 C2 its token names what the number is -- the n in a power law
# Note+: Dp^(-1/n) -- instead of "dimensionless"; nothing is renamed to suit
# Note+: a reader of names (L-322).

EARTH_MAGNETOPAUSE_SHUE_A6 = 0.58
# Unit: flaring_exponent
# Status: measured V_SOURCED 2026-09-11 -- open full text
# Figures: 2 -- Table 1 prints 0.58, uncertainty 0.01
# Read: Table 1 "After Fit", p. 17,698, 2026-09-11, Claude Fable 5.1
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in Tony's copy of the paper in
# Read+: papers/, downloaded from the DOI on the Source line, which AGU
# Read+: serves free to read but refuses automated readers: Table 1 "After
# Read+: Fit", a1 10.22 +/- 0.10, a2 1.29 +/- 0.06, a3 0.184 +/- 0.007, a4
# Read+: 8.14 +/- 0.39, a5 6.6 +/- 0.5, a6 0.58 +/- 0.01, a7 -0.007 +/-
# Read+: 0.0005, a8 0.024 +/- 0.0004; p. 17,697, the improved model's
# Read+: uncertainty 1.23 R_E.
# Source: Shue et al. (1998), https://doi.org/10.1029/98JA01103 -- Table 1 "After Fit"
# Source+: row a6, p. 17,698: 0.58 +/- 0.01. The leading term of eq. 11.
# Access: open full text, https://doi.org/10.1029/98JA01103 (2026-09-11).
# Note: eq. 11, p. 17,697, is the flaring --
# Note+: alpha = (a6 + a7 Bz) [1 + a8 ln(Dp)], and the surface is then
# Note+: r = r0 [2 / (1 + cos theta)]^alpha, theta measured from the
# Note+: aberrated Sun-Earth line.

EARTH_MAGNETOPAUSE_SHUE_A7_PER_NT = -0.007
# Unit: per_nt
# Status: measured V_SOURCED 2026-09-11 -- open full text
# Figures: 1 -- Table 1 prints -0.007, uncertainty 0.0005
# Read: Table 1 "After Fit", p. 17,698, 2026-09-11, Claude Fable 5.1
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in Tony's copy of the paper in
# Read+: papers/, downloaded from the DOI on the Source line, which AGU
# Read+: serves free to read but refuses automated readers: Table 1 "After
# Read+: Fit", a1 10.22 +/- 0.10, a2 1.29 +/- 0.06, a3 0.184 +/- 0.007, a4
# Read+: 8.14 +/- 0.39, a5 6.6 +/- 0.5, a6 0.58 +/- 0.01, a7 -0.007 +/-
# Read+: 0.0005, a8 0.024 +/- 0.0004; p. 17,697, the improved model's
# Read+: uncertainty 1.23 R_E.
# Source: Shue et al. (1998), https://doi.org/10.1029/98JA01103 -- Table 1 "After Fit"
# Source+: row a7, p. 17,698: -0.007 +/- 0.0005 per nT.
# Note: eq. 11 prints it as the subtraction (0.58 - 0.007 Bz); the table
# Note+: carries the sign, so the stored coefficient is negative and adds
# Note+: (in the Source line until 2026-10-17, L-450).
# Access: open full text, https://doi.org/10.1029/98JA01103 (2026-09-11).

EARTH_MAGNETOPAUSE_SHUE_A8 = 0.024
# Unit: log_pressure_coefficient
# Status: measured V_SOURCED 2026-09-11 -- open full text
# Figures: 2 -- Table 1 prints 0.024, uncertainty 0.0004
# Read: Table 1 "After Fit", p. 17,698, 2026-09-11, Claude Fable 5.1
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in Tony's copy of the paper in
# Read+: papers/, downloaded from the DOI on the Source line, which AGU
# Read+: serves free to read but refuses automated readers: Table 1 "After
# Read+: Fit", a1 10.22 +/- 0.10, a2 1.29 +/- 0.06, a3 0.184 +/- 0.007, a4
# Read+: 8.14 +/- 0.39, a5 6.6 +/- 0.5, a6 0.58 +/- 0.01, a7 -0.007 +/-
# Read+: 0.0005, a8 0.024 +/- 0.0004; p. 17,697, the improved model's
# Read+: uncertainty 1.23 R_E.
# Source: Shue et al. (1998), https://doi.org/10.1029/98JA01103 -- Table 1 "After Fit"
# Source+: row a8, p. 17,698: 0.024 +/- 0.0004. The pressure term of eq. 11.
# Access: open full text, https://doi.org/10.1029/98JA01103 (2026-09-11).
# Note: the Kumar and Pulkkinen EGUsphere preprint (2024-1113) prints this
# Note+: as 0.24. That is a typo in the preprint; the primary says 0.024.
# Note+: Recorded so nobody re-derives the doubt.

EARTH_MAGNETOPAUSE_CUT_ANGLE_DEG = 120.0
# Unit: deg
# Status: declared 2026-09-14 -- a drawing limit, not an edge
# Figures: exact -- prints 3, the digits it was chosen with (120
# Figures+: degrees). A declared drawing limit; the .0 is Python's (Rule 2).
# Declared: where the drawn magnetopause stops, measured from the nose.
# Declared+: Shue's surface has no end. At the store's declared conditions
# Declared+: the flaring is 0.5896, and for any flaring at or above 0.5 the
# Declared+: radius grows without bound as theta approaches 180 degrees, so
# Declared+: a drawing must choose a stop.
# Declared+: Shue et al. (1998), doi:10.1029/98JA01103 -- fig. 6, p. 17,695,
# Declared+: plots the model's own uncertainty out to 120 degrees solar
# Declared+: zenith angle, the furthest the authors evaluate their own model.
# Declared+: Past that the drawing would show a surface the paper does not.
# Declared+: The paper states no angular range for the crossings it was
# Declared+: fitted to; that number exists only in Shue et al. (1997), which
# Declared+: is not read.
# Access: open full text, https://doi.org/10.1029/98JA01103 (2026-09-11).
# Record: documentation/L305_gap1_read_record_20260911.md
# Note: the same shape as EARTH_BOW_SHOCK_CUT_ANGLE_DEG and a different
# Note+: kind of reason. The bow shock stops where its crossings stopped,
# Note+: within 7 hours of local noon. The magnetopause stops where its
# Note+: authors stopped plotting. Both are drawing limits; neither is an
# Note+: edge of anything physical, and the hover has to say so.
# Note+: At the declared conditions the cut falls at r = 23.2 R_E,
# Note+: x = -11.6 R_E, R_yz = 20.1 R_E. For comparison the bow shock cut
# Note+: falls at x = -7.8 R_E, R_yz = 29.0 R_E, so the drawn shock is the
# Note+: wider and shorter of the two. That is not a physical statement
# Note+: about the two boundaries; it is two drawing limits set by two
# Note+: different papers for two different reasons.
# Note: Tony's ruling, 2026-09-14 (L-305 item 6b).

EARTH_BOW_SHOCK_JELINEK_R0_RADII = 15.02
# Unit: r_earth
# Status: measured V_SOURCED 2026-09-10 -- open full text
# Figures: 4 -- eq. 14 prints 15.02.
# Read: eq. 14, p. 5, 2026-09-11, Claude Fable 5.1
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in Tony's copy of the paper in
# Read+: papers/, downloaded from the DOI on the Source line, which AGU
# Read+: serves free to read but refuses automated readers: eq. 14, R_BS =
# Read+: 15.02 p^(-1/6.55); sec. 4, lambda_BS = 1.17; Fig. 7(a), p. 7, its
# Read+: legend, "standard deviation: 0.69 [Re]" for the bow shock (0.76
# Read+: for the magnetopause, panel b).
# Source: Jelinek, K., Nemecek, Z. and Safrankova, J. (2012), "A new
# Source+: approach to magnetopause and bow shock modeling based on automated
# Source+: region identification", J. Geophys. Res. 117, A05208,
# Source+: https://doi.org/10.1029/2011JA017252 -- eq. 14, p. 5: R_BS = 15.02 p^(-1/6.55),
# Source+: so 15.02 R_E is the bow shock stand-off at p = 1 nPa. Fitted from
# Source+: Themis crossings, in aberrated GSE.
# Access: open full text, https://doi.org/10.1029/2011JA017252, read from the
# Access+: PDF 2026-09-10.
# Record: documentation/L305_gap1_read_record_20260911.md
# Note: the paper states no uncertainty on its six fitted numbers. It gives
# Note+: the scatter of crossings about the model instead -- fig. 7, 0.69 R_E
# Note+: for the bow shock and 0.76 R_E for the magnetopause.
# Note+: Do NOT pick up eqs. 17-18 (12.90 and 14.94). Those are a validation
# Note+: refit against observed crossings (sec. 5.2), not the model, and the
# Note+: two pairs are close enough to be mistaken for one another.

EARTH_BOW_SHOCK_JELINEK_EPS = 6.55
# Unit: inverse_exponent
# Status: measured V_SOURCED 2026-09-10 -- open full text
# Figures: 3 -- eq. 14 prints 6.55.
# Read: eq. 14, p. 5, 2026-09-11, Claude Fable 5.1
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in Tony's copy of the paper in
# Read+: papers/, downloaded from the DOI on the Source line, which AGU
# Read+: serves free to read but refuses automated readers: eq. 14, R_BS =
# Read+: 15.02 p^(-1/6.55); sec. 4, lambda_BS = 1.17; Fig. 7(a), p. 7, its
# Read+: legend, "standard deviation: 0.69 [Re]" for the bow shock (0.76
# Read+: for the magnetopause, panel b).
# Source: Jelinek et al. (2012), https://doi.org/10.1029/2011JA017252 -- eq. 14, p. 5:
# Source+: the pressure exponent of R_BS = 15.02 p^(-1/6.55).
# Access: open full text, https://doi.org/10.1029/2011JA017252 (2026-09-10).

EARTH_BOW_SHOCK_JELINEK_LAMBDA = 1.17
# Unit: shape_factor
# Status: measured V_SOURCED 2026-09-10 -- open full text
# Figures: 3 -- sec. 4 prints 1.17.
# Read: sec. 4, text after eq. 11, p. 4, 2026-09-11, Claude Fable 5.1
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in Tony's copy of the paper in
# Read+: papers/, downloaded from the DOI on the Source line, which AGU
# Read+: serves free to read but refuses automated readers: eq. 14, R_BS =
# Read+: 15.02 p^(-1/6.55); sec. 4, lambda_BS = 1.17; Fig. 7(a), p. 7, its
# Read+: legend, "standard deviation: 0.69 [Re]" for the bow shock (0.76
# Read+: for the magnetopause, panel b).
# Source: Jelinek et al. (2012), https://doi.org/10.1029/2011JA017252 -- sec. 4, in the
# Source+: text after eq. 11: lambda = 1.17 for the bow shock.
# Note: the same sentence gives 1.54 for the magnetopause, which this file
# Note+: does not store because the magnetopause is Shue's (in the Source
# Note+: line until 2026-10-17, L-450).
# Access: open full text, https://doi.org/10.1029/2011JA017252 (2026-09-10).
# Note: the per-boundary scaling of the parabolic surface, eqs. 15-16:
# Note+: x = R0 p^(-1/eps) - tau^2 / 2 and
# Note+: R_yz = sqrt(2 R0 p^(-1/eps)) tau / lambda.

EARTH_BOW_SHOCK_CUT_ANGLE_DEG = 105.0
# Unit: deg
# Status: declared 2026-09-21 -- a drawing limit, not an edge
# Declared: where the drawn bow shock stops, measured from the nose. Tony's
# Declared+: ruling of 2026-09-21 (L-322 C2) made this row declared, the same
# Declared+: shape as EARTH_MAGNETOPAUSE_CUT_ANGLE_DEG: a choice of where to
# Declared+: stop drawing, taken from where the fit's crossings stopped.
# Declared+: 7 h x 15 deg/h = 105 deg from the nose. The paper gives the
# Declared+: hours; the degrees are this file's conversion, exact by
# Declared+: definition (360 deg / 24 h). Until 2026-09-21 this conversion
# Declared+: sat on a "# Derived:" line and the row was measured; counted as
# Declared+: measured it would carry the one figure of "7 hours", export as
# Declared+: 100 and stop the drawn shock five degrees short.
# Figures: exact -- prints 3, the digits of the conversion that sets it
# Figures+: (7 h x 15 deg/h = 105 degrees). A declared drawing limit; the
# Figures+: .0 is Python's (Rule 2).
# Read: sec. 2 para. 9, p. 2, 2026-09-11, Claude Fable 5.1
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in Tony's copy of the paper in
# Read+: papers/, downloaded from the DOI on the Source line, which AGU
# Read+: serves free to read but refuses automated readers: eq. 14, R_BS =
# Read+: 15.02 p^(-1/6.55); sec. 4, lambda_BS = 1.17; Fig. 7(a), p. 7, its
# Read+: legend, "standard deviation: 0.69 [Re]" for the bow shock (0.76
# Read+: for the magnetopause, panel b).
# Source: Jelinek et al. (2012), https://doi.org/10.1029/2011JA017252 -- sec. 2 para. 9,
# Source+: p. 2: the regions are identified on the whole dayside and toward
# Source+: the flanks within +/- 7 hours of local time about local noon.
# Source+: That envelope is the extent over which the fit is supported.
# Access: open full text, https://doi.org/10.1029/2011JA017252 (2026-09-11).
# Note: the drawn bow shock stops here. Beyond it the paraboloid is
# Note+: unsupported -- it reaches 67 R_E at x = -100 R_E -- and the real
# Note+: shock follows a Mach cone the paper does not model. At the declared
# Note+: pressure the cut falls at x = -7.8 R_E, R_yz = 29.0 R_E.

EARTH_MAGNETOPAUSE_SHUE_SCATTER_RADII = 1.23
# Unit: r_earth
# Status: measured V_SOURCED 2026-09-14 -- open full text
# Figures: 3 -- p. 17,697 prints 1.23.
# Read: p. 17,697, 2026-09-11, Claude Fable 5.1
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in Tony's copy of the paper in
# Read+: papers/, downloaded from the DOI on the Source line, which AGU
# Read+: serves free to read but refuses automated readers: Table 1 "After
# Read+: Fit", a1 10.22 +/- 0.10, a2 1.29 +/- 0.06, a3 0.184 +/- 0.007, a4
# Read+: 8.14 +/- 0.39, a5 6.6 +/- 0.5, a6 0.58 +/- 0.01, a7 -0.007 +/-
# Read+: 0.0005, a8 0.024 +/- 0.0004; p. 17,697, the improved model's
# Read+: uncertainty 1.23 R_E.
# Source: Shue et al. (1998), https://doi.org/10.1029/98JA01103, p. 17,697 -- the
# Source+: improved model's standard deviation against the observed
# Source+: magnetopause crossings it was fitted to is 1.23 R_E.
# Access: open full text, https://doi.org/10.1029/98JA01103, read from the
# Access+: PDF 2026-09-11.
# Note: a spread of real crossings about the fitted surface, not an
# Note+: uncertainty on the standoff below, which is an evaluation of eq. 10
# Note+: at the declared conditions and carries its own inputs' figures.
# Note+: It is also the yardstick for the seam between the two published
# Note+: fits: Shue and Jelinek disagree about the magnetopause nose by
# Note+: about 1 R_E, which sits inside this one figure alone.
# Record: documentation/L305_gap1_read_record_20260911.md

EARTH_MAGNETOPAUSE_STANDOFF_RADII = (EARTH_MAGNETOPAUSE_SHUE_A1_RADII + EARTH_MAGNETOPAUSE_SHUE_A2_RADII * math.tanh(EARTH_MAGNETOPAUSE_SHUE_A3_PER_NT * (EARTH_SOLAR_WIND_BZ_NT + EARTH_MAGNETOPAUSE_SHUE_A4_NT))) * EARTH_SOLAR_WIND_PRESSURE_NPA ** (-1.0 / EARTH_MAGNETOPAUSE_SHUE_A5)
# Unit: r_earth
# Status: derived 2026-09-22 -- inherits EARTH_MAGNETOPAUSE_SHUE_A1_RADII
# Status+: through EARTH_MAGNETOPAUSE_SHUE_A5, EARTH_SOLAR_WIND_PRESSURE_NPA
# Status+: and EARTH_SOLAR_WIND_BZ_NT
# Derived: Shue eq. 10 at the declared conditions --
# Derived+: (a1 + a2 tanh[a3 (Bz + a4)]) Dp^(-1/a5)
# Derived+: = (10.22 + 1.29 tanh(0.184 x 8.14)) x 2^(-1/6.6) = 10.3
# Figures: 3 -- uncertainty 0.13, root-sum-square of the Table 1 standard
# Figures+: deviations of EARTH_MAGNETOPAUSE_SHUE_A1_RADII through
# Figures+: EARTH_MAGNETOPAUSE_SHUE_A5, each coefficient moved up and down
# Figures+: by its own and the half-difference taken (a central difference),
# Figures+: from full digits. The five are taken as independent because the
# Figures+: paper gives no correlations between them; their plain sum is
# Figures+: 0.25, and the tenths place holds only up to 0.158, so the
# Figures+: reported place survives the independence assumption and would
# Figures+: not survive the plain sum. The tenths place is the one whose
# Figures+: implied half-unit is closest on a log scale (provenance-
# Figures+: discipline 2.17, Rule 3, The ceiling). This is how well Shue's
# Figures+: MODEL surface is pinned down at these conditions; real crossings
# Figures+: scatter about it by the scatter row above, which the hovers
# Figures+: print beside the value rather than propagate into it.
# Note: arithmetic again since L-322 C2 (2026-09-22). The row is Shue's
# Note+: eq. 10 at the declared conditions at full float precision, and
# Note+: export_constants.py rounds it once, to the count above, when it
# Note+: writes the export (Rule 6). It was a typed 10.25 from 2026-09-12
# Note+: under the L-325 ruling that a derived row stores a rounded literal.
# Note+: Tony withdrew that ruling on 2026-09-16, and 10.25 was in any case
# Note+: a figure more than the coefficients' uncertainty supports.
# Note+: Superseded a typed 10.0 on 2026-09-12 (L-305). The old row's own
# Note+: Source already read 10.2 R_E at these conditions while the value
# Note+: read 10.0 -- a drift inside one row, cleared here.
# Note+: Quiet-time. Under storm compression the magnetopause can fall
# Note+: inside geostationary orbit (6.6 R_E); the drawn shape is the quiet
# Note+: one. Lugaz et al. (2016), doi:10.1038/ncomms13001, gives 9-11 R_E
# Note+: as the typical subsolar distance, which contains this.

EARTH_MAGNETOPAUSE_STANDOFF_KM = EARTH_MAGNETOPAUSE_STANDOFF_RADII * EARTH_EQUATORIAL_RADIUS_KM
# Unit: km
# Conversion: of EARTH_MAGNETOPAUSE_STANDOFF_RADII -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).
# Note: its count follows the standoff's stated uncertainty scaled by
# Note+: Earth's radius, 850 km, so it is served as 65,000 km at two
# Note+: figures beside 10.3 Earth radii at three: each unit is reported
# Note+: by its own uncertainty.

EARTH_MAGNETOPAUSE_STANDOFF_AU = EARTH_MAGNETOPAUSE_STANDOFF_RADII * EARTH_EQUATORIAL_RADIUS_KM / KM_PER_AU
# Unit: au
# Conversion: of EARTH_MAGNETOPAUSE_STANDOFF_RADII -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).

EARTH_BOW_SHOCK_JELINEK_SCATTER_RADII = 0.69
# Unit: r_earth
# Status: measured V_SOURCED 2026-09-14 -- open full text
# Figures: 2 -- fig. 7 prints 0.69.
# Read: fig. 7, 2026-09-11, Claude Fable 5.1
# Read+: Re-read 2026-10-21, Claude Opus 5.5 in Tony's copy of the paper in
# Read+: papers/, downloaded from the DOI on the Source line, which AGU
# Read+: serves free to read but refuses automated readers: eq. 14, R_BS =
# Read+: 15.02 p^(-1/6.55); sec. 4, lambda_BS = 1.17; Fig. 7(a), p. 7, its
# Read+: legend, "standard deviation: 0.69 [Re]" for the bow shock (0.76
# Read+: for the magnetopause, panel b).
# Source: Jelinek, Nemecek and Safrankova (2012), J. Geophys. Res. 117,
# Source+: A05208, https://doi.org/10.1029/2011JA017252 -- fig. 7: the scatter of
# Source+: observed crossings about the bow shock model is 0.69 R_E. The
# Source+: same figure gives 0.76 R_E for their magnetopause.
# Access: open full text, https://doi.org/10.1029/2011JA017252 (2026-09-10).
# Note: this is NOT an uncertainty on the model's own numbers -- the paper
# Note+: states none for its six fitted values. It is how far real crossings
# Note+: sit from the surface the model draws, which is a different quantity
# Note+: and the one a visitor needs in order not to read an evaluated model
# Note+: as a measurement. The standoff below therefore keeps the figures its
# Note+: inputs support and prints this beside it.
# Record: documentation/L305_gap1_read_record_20260911.md

EARTH_BOW_SHOCK_STANDOFF_RADII = EARTH_BOW_SHOCK_JELINEK_R0_RADII * EARTH_SOLAR_WIND_PRESSURE_NPA ** (-1.0 / EARTH_BOW_SHOCK_JELINEK_EPS)
# Unit: r_earth
# Status: derived 2026-09-22 -- inherits EARTH_BOW_SHOCK_JELINEK_R0_RADII,
# Status+: EARTH_BOW_SHOCK_JELINEK_EPS and EARTH_SOLAR_WIND_PRESSURE_NPA
# Derived: Jelinek eq. 14 at the declared pressure -- 15.02 x 2^(-1/6.55)
# Derived+: = 13.5
# Figures: 3 -- set by EARTH_BOW_SHOCK_JELINEK_EPS (6.55, 3). Rule 3's fewest
# Figures+: figures, over R0 (4) and epsilon (3); the pressure is declared
# Figures+: and skipped. The exponent -1/6.55 is 0.153 in size, below one, so
# Figures+: Rule 3 drops no figure. Jelinek states no uncertainty on either
# Figures+: coefficient, so counting sets this and propagation does not.
# Note: arithmetic again since L-322 C2 (2026-09-22). The row is Jelinek's
# Note+: eq. 14 at the declared pressure at full float precision, and
# Note+: export_constants.py rounds it once, to the count above, when it
# Note+: writes the export (Rule 6). It was a typed 13.51 from 2026-09-12
# Note+: under the L-325 ruling that a derived row stores a rounded literal;
# Note+: Tony withdrew that ruling on 2026-09-16.
# Note+: superseded a typed 12.5 on 2026-09-12 (L-305). Two claims went with
# Note+: it. The value was the midpoint of Lugaz et al. (2016)'s 11-14 R_E,
# Note+: which is not a model; and the shape was cited to Farris & Russell
# Note+: (1994), doi:10.1029/94JA01020, which is a semiempirical relation for
# Note+: the STANDOFF at a given Mach number and takes obstacle shape as an
# Note+: INPUT -- so citing it for a shape was a miscitation. Lugaz's
# Note+: 11-14 R_E survives as a corroborating range and this value sits
# Note+: inside it.
# Note+: The stale Note saying the shell draws 15 R_E is gone too:
# Note+: earth_visualization_shells.py has read this constant since L-291.

EARTH_BOW_SHOCK_STANDOFF_KM = EARTH_BOW_SHOCK_STANDOFF_RADII * EARTH_EQUATORIAL_RADIUS_KM
# Unit: km
# Conversion: of EARTH_BOW_SHOCK_STANDOFF_RADII -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).
# Note: served as 86,000 km at two figures, not 86,200: the standoff's
# Note+: last figure is worth 638 km (provenance-discipline 2.22, the
# Note+: ruling's own case).

EARTH_BOW_SHOCK_STANDOFF_AU = EARTH_BOW_SHOCK_STANDOFF_RADII * EARTH_EQUATORIAL_RADIUS_KM / KM_PER_AU
# Unit: au
# Conversion: of EARTH_BOW_SHOCK_STANDOFF_RADII -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).

EARTH_MAGNETOTAIL_OBSERVED_RADII = 220.0
# Unit: r_earth
# Status: measured V_SOURCED 2026-09-14 -- abstract, open
# Figures: 2 -- the abstract prints 220; its zero is not stated significant.
# Read: abstract, NTRS document 19830066648, 2026-09-22, Claude Opus 5
# Source: Slavin, J. A., Tsurutani, B. T., Smith, E. J., Jones, D. E. and
# Source+: Sibeck, D. G. (1983), "Average configuration of the distant (less
# Source+: than 220-earth-radii) magnetotail - Initial ISEE-3 magnetic field
# Source+: results", Geophys. Res. Lett. 10(10), 973-976,
# Source+: doi:10.1029/GL010i010p00973, abstract open at
# Source+: https://ntrs.nasa.gov/citations/19830066648 -- the abstract states
# Source+: that the magnetotail retains much of its near-Earth structure out
# Source+: to X = -220 Earth radii.
# Access: abstract, open, https://ntrs.nasa.gov/citations/19830066648
# Access+: (NTRS document 19830066648, read 2026-09-14). The Wiley pages are
# Access+: walled. The NTRS abstract prints "-100 to -1200 earth radii" where
# Access+: -120 is meant.
# Note: read as OBSERVED TO AT LEAST, the same form as EARTH_GEOCORONA_RADII
# Note+: below. 220 R_E is ISEE-3's reach on its first two tail passes, not
# Note+: an edge: the tail kept its near-Earth structure out to the
# Note+: spacecraft's apogee, so the figure is bounded by the orbit.
# Note+: Two further signatures are recorded here so a later session does not
# Note+: read this row as ignorance of them. Both are more distant and less
# Note+: like a tail, which is why neither is the value.
# Note+: Ness, N. F., Scearce, C. S. and Cantarano, S. C. (1967), "Probable
# Note+: observations of the geomagnetic tail at 10^3 Earth radii by Pioneer
# Note+: 7", J. Geophys. Res. 72(15), 3769-3776,
# Note+: doi:10.1029/JZ072i015p03769 -- Pioneer 7 was in the expected tail
# Note+: region at 900 to 1,050 R_E from 26 September to 3 October 1966, with
# Note+: tail-like fields appearing intermittently and no coherent,
# Note+: well-ordered tail observed. The title says "probable". Open as GSFC
# Note+: preprint X-612-67-183,
# Note+: https://ntrs.nasa.gov/citations/19670023428
# Note+: Intriligator, D. S. et al. (1979), Geophys. Res. Lett. 6, 585 --
# Note+: tail-ASSOCIATED phenomena near 3,100 R_E, read by later work as
# Note+: signatures disconnected from Earth rather than a tail. Abstract
# Note+: open, https://ntrs.nasa.gov/citations/19790061874
# Note+: The orrery's tail drawing ends at this row, through
# Note+: EARTH_MAGNETOTAIL_DRAWN_END_RADII below, since L-322 Stage D
# Note+: (2026-09-25). Until then it ended at a typed 100 R_E chosen by eye,
# Note+: which was removed rather than promoted (A Drawing Approximation
# Note+: Does Not Promote).
# Note+: The same abstract says flaring ceases at 100-120 R_E and the tail
# Note+: diameter settles near 60 R_E; both were in the Source line until
# Note+: 2026-10-17 (L-450), where a visitor read figures the room does not
# Note+: use.
# Note+: This row's 100-120 R_E for the end of flaring is superseded as a
# Note+: value by EARTH_MAGNETOTAIL_FLARE_END_RADII, the same mission's
# Note+: later average with a stated uncertainty (Tony, 2026-09-25). This
# Note+: row keeps only the reach.
# Record: documentation/worksheets/L321_worksheet_1_magnetopause_fable_high_recheck_20260913.md

# --- the magnetotail's shape, L-322 Stage D (2026-09-25) -------------------
# The orrery drew the tail from five numbers chosen by eye. These rows
# replace them: two measured sizes from Slavin et al. (1985) and two
# declared rows holding the three rules the drawing adds. The tail's
# starting radius is not a row: the drawing computes it from Shue's
# surface at EARTH_MAGNETOPAUSE_CUT_ANGLE_DEG, where the surface stops.

EARTH_MAGNETOTAIL_FLARE_END_RADII = 120.0
# Unit: r_earth
# Status: measured V_SOURCED 2026-09-25 -- abstract, open
# Figures: 2 -- uncertainty 10 R_E. The abstract prints 120 +/- 10 R_E, so the
# Figures+: last significant digit is the tens place and the trailing zero
# Figures+: is not significant.
# Read: abstract, the Wiley abstract page of Slavin et al. (1985) as a web
# Read+: search returned it (the page blocks a direct fetch), 2026-09-25,
# Read+: Claude Opus 5.5
# Read+: Re-read 2026-10-21 by Tony Quintanilla at the address on the
# Read+: Source line, the abstract free to read (the paper is not), pasted
# Read+: to Claude Opus 5.5 the same day: "On the basis of 756 magnetopause
# Read+: crossings a low-latitude magnetotail diameter of 60+/-5 RE at |X|
# Read+: = 130 - 225 RE is determined"; "Flaring ceases on average at |X| =
# Read+: 120 +/- 10 RE".
# Source: Slavin, J. A., Smith, E. J., Sibeck, D. G., Baker, D. N.,
# Source+: Zwickl, R. D. and Akasofu, S.-I. (1985), "An ISEE 3 study of
# Source+: average and substorm conditions in the distant magnetotail",
# Source+: J. Geophys. Res. 90(A11), 10875-10895,
# Source+: https://doi.org/10.1029/JA090iA11p10875 -- abstract: flaring ceases on
# Source+: average at |X| = 120 +/- 10 R_E.
# Access: abstract, open,
# Access+: https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/ja090ia11p10875
# Access+: (2026-09-25). A browser opens it; the sandbox's fetch is refused
# Access+: as a bot, so the abstract was read as the search engine served it.
# Note: Slavin et al. (1983), the source of EARTH_MAGNETOTAIL_OBSERVED_RADII,
# Note+: gave 100-120 R_E from ISEE-3's first two passes. This row is the
# Note+: 1985 average from the same mission, with its uncertainty, and is
# Note+: the value (Tony, 2026-09-25). The 1983 abstract, as NTRS prints it,
# Note+: says "Beyond X = -100 to -1200 earth radii" the diameter settles.
# Note+: Read as -120, because the same abstract gives the end of flaring as
# Note+: 100-120 earth radii. Quoted as printed, not corrected.
# Note+: The 1983 abstract also says the tail's radius grows about 30
# Note+: percent between X = -20 and -120 R_E. The drawn straight line grows
# Note+: about 44 percent over that span at the declared solar wind, and
# Note+: about 32 percent at the low end of the 1985 width's uncertainty, so
# Note+: the 1983 figure lies inside the 1985 envelope and the line is kept.
# Note+: Recorded for whoever revisits the construction
# Note+: (documentation/RUN_RECORD_L322_D8_20260925.md).

EARTH_MAGNETOTAIL_DIAMETER_RADII = 60.0
# Unit: r_earth
# Status: measured V_SOURCED 2026-09-25 -- abstract, open
# Figures: 2 -- uncertainty 5 R_E. The abstract prints 60 +/- 5 R_E; the
# Figures+: uncertainty is in the units place, so the trailing zero counts.
# Read: abstract, the Wiley abstract page of Slavin et al. (1985) as a web
# Read+: search returned it (the page blocks a direct fetch), 2026-09-25,
# Read+: Claude Opus 5.5
# Read+: Re-read 2026-10-21 by Tony Quintanilla at the address on the
# Read+: Source line, the abstract free to read (the paper is not), pasted
# Read+: to Claude Opus 5.5 the same day: "On the basis of 756 magnetopause
# Read+: crossings a low-latitude magnetotail diameter of 60+/-5 RE at |X|
# Read+: = 130 - 225 RE is determined"; "Flaring ceases on average at |X| =
# Read+: 120 +/- 10 RE".
# Source: Slavin et al. (1985), https://doi.org/10.1029/JA090iA11p10875 -- abstract:
# Source+: from 756 magnetopause crossings, a low-latitude magnetotail
# Source+: diameter of 60 +/- 5 R_E at |X| = 130 - 225 R_E.
# Access: abstract, open, as EARTH_MAGNETOTAIL_FLARE_END_RADII (2026-09-25).
# Note: LOW-LATITUDE. The crossings were near the plane of Earth's orbit, so
# Note+: this is the tail's width, side to side, not its height.
# Note+: EARTH_MAGNETOTAIL_DRAWN_RADIUS_RADII says how the drawing uses it.

EARTH_MAGNETOTAIL_DRAWN_RADIUS_RADII = EARTH_MAGNETOTAIL_DIAMETER_RADII / 2.0
# Derived: half the measured low-latitude diameter = 30
# Unit: r_earth
# Status: declared 2026-09-25 -- the drawn tail's radius and how it is
# Status+: reached, L-322 Stage D
# Figures: exact -- declared construction: half of
# Figures+: EARTH_MAGNETOTAIL_DIAMETER_RADII
# Declared: two rules, both ours, over the measured rows above.
# Declared+: ROUND. The tail is drawn as a round tube with this radius all
# Declared+: the way round. The diameter was measured near the plane of
# Declared+: Earth's orbit, as a width. The real distant tail is often
# Declared+: flattened into an ellipse whose long axis follows the part of the
# Declared+: solar wind's magnetic field that lies across the Sun-Earth line,
# Declared+: and that field keeps changing: Sibeck, D. G. and Lin, R.-Q.
# Declared+: (2014), "Size and shape of the distant magnetotail", J. Geophys.
# Declared+: Res. Space Physics 119, doi:10.1002/2013JA019471, abstract. The
# Declared+: store declares no dawn-dusk part of that field, so there is no
# Declared+: direction to flatten along. Under average conditions GEOTAIL
# Declared+: found the distant tail (x < -150 R_E) almost the same size in
# Declared+: both directions: Maezawa, K., Hori, T., Mukai, T., Saito, Y.,
# Declared+: Yamamoto, T., Kokubun, S. and Nishida, A. (1997), "Structure of
# Declared+: the distant magnetotail and its dependence on the IMF By
# Declared+: component: GEOTAIL observations", Adv. Space Res. 20(4-5),
# Declared+: 949-959, doi:10.1016/S0273-1177(97)00503-6, abstract. Round is
# Declared+: therefore the average shape, not the shape at any moment, and
# Declared+: the hover says so (Tony, 2026-09-25).
# Declared+: STRAIGHT. From where Shue's surface stops, at
# Declared+: EARTH_MAGNETOPAUSE_CUT_ANGLE_DEG, the radius grows in a straight
# Declared+: line to this value at EARTH_MAGNETOTAIL_FLARE_END_RADII, then
# Declared+: stays at it. The measurements give the two ends and nothing
# Declared+: between them; the straight line is the simplest join and makes
# Declared+: no claim about the shape in between (Tony, 2026-09-25).
# Access: abstracts, open. Maezawa et al. (1997):
# Access+: https://www.sciencedirect.com/science/article/abs/pii/S0273117797005036
# Access+: (fetched 2026-09-25). Sibeck and Lin (2014):
# Access+: https://agupubs.onlinelibrary.wiley.com/doi/10.1002/2013JA019471
# Access+: (as a web search returned it, 2026-09-25); an open copy is
# Access+: https://ntrs.nasa.gov/api/citations/20140009185/downloads/20140009185.pdf

EARTH_MAGNETOTAIL_DRAWN_END_RADII = EARTH_MAGNETOTAIL_OBSERVED_RADII
# Derived: equal to the observed reach = 220
# Unit: r_earth
# Status: declared 2026-09-25 -- where the drawing stops, not an edge,
# Status+: L-322 Stage D
# Figures: exact -- declared construction: equal to
# Figures+: EARTH_MAGNETOTAIL_OBSERVED_RADII
# Declared: the drawn tail stops where ISEE-3 stopped observing it. That is
# Declared+: how far the spacecraft went, not where the tail ends, and the
# Declared+: hover says so. The same kind of stop as
# Declared+: EARTH_MAGNETOPAUSE_CUT_ANGLE_DEG: a drawing limit, not an edge
# Declared+: of anything physical (Tony, 2026-09-25).

EARTH_GEOCORONA_RADII = 100.0
# Unit: r_earth
# Status: measured V_SOURCED 2026-09-19
# Figures: 1 -- Baliukin reports a detection FLOOR, "at least 100 Earth
# Figures+: radii". The trailing zeros are not significant, and the note
# Figures+: below says what the number is rather than implying an edge.
# Read: abstract, Baliukin et al. (2019), J. Geophys. Res. Space Physics
# Read+: 124:861-885 -- "found to extend at least up to 100 Earth Radii
# Read+: ... encompassing the orbit of the Moon", 2026-09-19, Claude Opus 5
# Read+: Re-read 2026-10-21 by Tony Quintanilla at the address on the
# Read+: Source line, where the paper is free to read, the abstract pasted
# Read+: to Claude Opus 5.5 the same day: "The geocorona was found to
# Read+: extend at least up to 100 Earth radii (RE) with an intensity of 5
# Read+: Rayleigh".
# Source: Baliukin, I. I., Bertaux, J.-L., Quemerais, E., Izmodenov, V.
# Source+: V. & Schmidt, W. (2019), "SWAN/SOHO Lyman-alpha mapping: the
# Source+: hydrogen geocorona extends well beyond the Moon", J. Geophys.
# Source+: Res. Space Physics 124, 861-885, https://doi.org/10.1029/2018JA026136 --
# Source+: the geocorona is detected to at least 100 Earth radii.
# Note: a detection floor, not an edge -- the hydrogen thins without a
# Note+: boundary. It encloses the Moon's orbit at about 60 radii. Since
# Note+: 2026-10-17 (L-410) it is where the exosphere's dots stop, in both
# Note+: instruments: they thin out from EARTH_EXOSPHERE_H_FIT_INNER_RADII by
# Note+: the profile below (earth_exosphere_sampler.py). From 2026-10-05 to
# Note+: then it was drawn as a sharp shell (L-292).

# L-410 (2026-10-17): Earth's hydrogen profile, the fade's seven rows,
# approved by Tony on 2026-10-17 ("read and approved"). The quotations and
# the checks of them are in documentation/SOURCES_earth_fade_20261017.md.
EARTH_EXOSPHERE_H_FIT_INNER_RADII = 3.0
# Unit: r_earth
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 1 -- the paper gives the range as "3-15 RE", whole Earth radii.
# Read: Zoennchen et al. (2022), sec. 6, p. 275 (eq. 7 and its range);
# Read+: Zoennchen et al. (2024), abstract and sec. 3.2, 2026-10-17,
# Read+: Claude Opus 5.5.
# Source: Zoennchen, J. H., Connor, H. K., Jung, J., Nass, U. and Fahr,
# Source+: H. J. (2022), "Terrestrial exospheric dayside H-density profile
# Source+: at 3-15 RE from UVIS/HDAC and TWINS Lyman-alpha data combined",
# Source+: Ann. Geophys. 40:271-279,
# Source+: https://angeo.copernicus.org/articles/40/271/2022/ -- sec. 6,
# Source+: eq. 7: the day-side hydrogen density fitted over the radial range
# Source+: 3-15 RE. Day and night: Zoennchen, J. H., Cucho-Padin, G.,
# Source+: Waldrop, L. and Fahr, H. J. (2024), "Comparison of terrestrial
# Source+: exospheric hydrogen 3D distributions at solar minimum and maximum
# Source+: using TWINS Lyman-alpha observations", Front. Astron. Space Sci.
# Source+: 11:1409744, doi:10.3389/fspas.2024.1409744 -- abstract: "All models
# Source+: showed a high concentration of atomic H on the dayside and
# Source+: nightside near the Sun-Earth line".
# Note: where the exosphere's dots start. The hydrogen continues inward to
# Note+: the top of the upper atmosphere; the measured profile starts here.
# Note+: The 2024 study's model covers 3.75 to 6 Earth radii (sec. 2.3 and
# Note+: 2.2.1); the drawing is round and its hover says the real hydrogen
# Note+: is not.

EARTH_EXOSPHERE_H_FIT_OUTER_RADII = 15.0
# Unit: r_earth
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 2 -- "3-15 RE", whole Earth radii.
# Read: Zoennchen et al. (2022), sec. 6, p. 275, 2026-10-17, Claude Opus 5.5.
# Source: as EARTH_EXOSPHERE_H_FIT_INNER_RADII.
# Note: where eq. 7 stops and the outer fall (EARTH_EXOSPHERE_H_OUTER_EXPONENT)
# Note+: takes over, from eq. 7's value here. Eq. 7 gives 10.2 atoms per
# Note+: cubic centimetre at 15 Earth radii and eq. 9 gives 10.3, so the
# Note+: two agree at the join (our arithmetic, 2026-10-17).

EARTH_EXOSPHERE_H_FIT_COEFF_CM3 = 370520.0
# Unit: density_fit_coefficient
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 5 -- eq. 7 prints "370 520"; the paper does not say the trailing
# Figures+: zero is significant (Rule 2).
# Read: Zoennchen et al. (2022), sec. 6, eq. 7, p. 275, 2026-10-17,
# Read+: Claude Opus 5.5.
# Source: Zoennchen et al. (2022), Ann. Geophys. 40:271-279, sec. 6, eq. 7:
# Source+: nH(r) = 370 520 (r + 2.47)^-3.67 cm^-3, r geocentric in RE; "the
# Source+: UVIS/HDAC observations can be calculated very precisely over the
# Source+: entire radial range 3-15 RE within +/-2 % error."
# Note: eq. 7's coefficient: atoms per cubic centimetre when the distance
# Note+: is in Earth radii from Earth's centre.

EARTH_EXOSPHERE_H_FIT_OFFSET_RADII = 2.47
# Unit: r_earth
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 3 -- eq. 7 prints 2.47.
# Read: Zoennchen et al. (2022), sec. 6, eq. 7, p. 275, 2026-10-17,
# Read+: Claude Opus 5.5.
# Source: as EARTH_EXOSPHERE_H_FIT_COEFF_CM3.
# Note: eq. 7's offset, added to the distance before the power is taken.

EARTH_EXOSPHERE_H_FIT_EXPONENT = 3.67
# Unit: falloff_exponent
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 3 -- eq. 7 prints 3.67.
# Read: Zoennchen et al. (2022), sec. 6, eq. 7, p. 275, 2026-10-17,
# Read+: Claude Opus 5.5.
# Source: as EARTH_EXOSPHERE_H_FIT_COEFF_CM3.
# Note: eq. 7's exponent.

EARTH_EXOSPHERE_H_OUTER_EXPONENT = 3.02
# Unit: falloff_exponent
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 3 -- eq. 9 prints 3.02.
# Read: Zoennchen et al. (2022), abstract, p. 271, and sec. 6, eq. 9,
# Read+: p. 276, 2026-10-17, Claude Opus 5.5.
# Source: Zoennchen et al. (2022), Ann. Geophys. 40:271-279,
# Source+: https://angeo.copernicus.org/articles/40/271/2022/ -- sec. 6,
# Source+: eq. 9: nH(r) = 35.17 (10 RE / r)^3.02 cm^-3, "The fit of the
# Source+: H-density profile between 9-15 RE delivers a r-3 fall"; abstract:
# Source+: "a faster radial H-density decrease was found at distances above
# Source+: 8 RE (~ r-3)".
# Also: ESA, "Earth's atmosphere stretches out to the Moon -- and beyond",
# Also+: on Baliukin et al. (2019): "70 atoms per cubic centimeter at 60 000
# Also+: kilometers above Earth's surface" and "about 0.2 atoms at the Moon's
# Also+: distance" -- between those, a fall as r^-3.3 (our arithmetic). Read
# Also+: through ESA, a secondary source; the paper refused the reader.
# Note: the drawing carries this fall from EARTH_EXOSPHERE_H_FIT_OUTER_RADII
# Note+: out to EARTH_GEOCORONA_RADII. The paper fits it only to 15 Earth
# Note+: radii; carrying it further is a drawing choice, said in the hover.

EARTH_EXOSPHERE_H_AT_10_RADII_CM3 = 35.0
# Unit: per_cm3
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 2 -- the abstract prints 35.
# Read: Zoennchen et al. (2022), abstract, p. 271, and sec. 6, p. 276,
# Read+: 2026-10-17, Claude Opus 5.5.
# Source: Zoennchen et al. (2022), Ann. Geophys. 40:271-279,
# Source+: https://angeo.copernicus.org/articles/40/271/2022/ -- abstract:
# Source+: the observations "constrained the neutral H density there at 10 RE
# Source+: to a value of 35 cm-3"; sec. 6: the "found value of 35 cm-3 at
# Source+: 10 RE is more likely to be a lower limit."
# Note: for the hover only; the drawing does not use it. Sec. 6 also gives
# Note+: an expected total error of about 25 percent. Eq. 7 gives 35.2 here.
# Note+: Where it was measured is EARTH_EXOSPHERE_H_AT_RADII.

EARTH_EXOSPHERE_H_AT_RADII = 10.0
# Unit: r_earth
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 2 -- the abstract prints "10 RE", whole Earth radii.
# Read: Zoennchen et al. (2022), abstract, p. 271, 2026-10-17,
# Read+: Claude Opus 5.5.
# Source: as EARTH_EXOSPHERE_H_AT_10_RADII_CM3.
# Note: the distance at which EARTH_EXOSPHERE_H_AT_10_RADII_CM3 is stated,
# Note+: its own row so the hover does not type it (One Value, One Home;
# Note+: added at the build, 2026-10-17).
# --- end Earth exhibit block --------------------------------------------------

JUPITER_EQUATORIAL_RADIUS_KM = 71492.0
# Unit: km
# Status: measured V_CROSS_CHECKED 2026-12-16
# Figures: 5 -- uncertainty 4 km. The .0 is Python's (Rule 2).
# Read: arXiv 1605.09788 (the PDF), Prsa et al., the IAU 2015 Resolution
# Read+: B3 text: "the mean (m), equatorial (e) and polar (p) radii of
# Read+: Jupiter correspond to the layer at 1 bar of pressure and are,
# Read+: respectively, RJm = 69 911 +/- 6 km, RJe = 71 492 +/- 4 km, and RJp
# Read+: = 66 854 +/- 10 km"; Archinal et al. 2018, Table 4, Jupiter,
# Read+: Equatorial radius "71492 +/- 4", 2026-12-16, Claude Opus 5.5.
# Source: IAU 2015 Resolution B3 -- nominal jovian equatorial radius at the
# Source+: 1 bar level, 71 492 +/- 4 km, https://arxiv.org/abs/1605.09788
# Ref: Prsa et al. 2016, AJ 152:41 (arXiv:1605.09788)
# Note: Jupiter's unit in CENTER_BODY_RADII; served to the website as
# Note+: Jupiter's radiation belts' planet_radius. Brought to standard
# Note+: 2026-12-16 (L-558); the value and the cited resolution are
# Note+: unchanged, so the two legs stand.
# Cross-checked: Claude 2026-08-02 -- IAU B3 (worksheet_claude_constants_new.md)
# Cross-checked: GPT 2026-08-02 -- IAU B3 (constants_new_citation_verification_gpt.md)

JUPITER_POLAR_RADIUS_KM = 66854.0
# Unit: km
# Status: measured V_CROSS_CHECKED 2026-12-16
# Figures: 5 -- uncertainty 10 km. The .0 is Python's (Rule 2).
# Read: as JUPITER_EQUATORIAL_RADIUS_KM, the same sentence: "RJp = 66 854
# Read+: +/- 10 km", 2026-12-16, Claude Opus 5.5.
# Source: IAU 2015 Resolution B3 -- nominal jovian polar radius at the 1 bar
# Source+: level, 66 854 +/- 10 km, https://arxiv.org/abs/1605.09788
# Ref: Prsa et al. 2016, AJ 152:41 (arXiv:1605.09788)
# Note: printed by JU-3a. Brought to standard 2026-12-16 (L-558); value
# Note+: and citation unchanged, so the two legs stand.
# Cross-checked: Claude 2026-08-02 -- IAU B3 (worksheet_claude_constants_new.md)
# Cross-checked: GPT 2026-08-02 -- IAU B3 (constants_new_citation_verification_gpt.md)

SPEED_OF_LIGHT_KM_S = 299792.458
# Source: NIST/SI exact definition
# Ref: https://physics.nist.gov/cgi-bin/cuu/Value?c
# Cross-checked: Claude 2026-08-02 -- NIST/SI (worksheet_claude_constants_new.md)
# Cross-checked: GPT 2026-08-02 -- NIST/SI (constants_new_citation_verification_gpt.md)


# ============================================================
# DERIVED CONSTANTS (computed from primaries above)
# ============================================================
# Do not hardcode these values. They are computed to ensure
# consistency with the IAU primary definitions.

SOLAR_RADIUS_AU = SUN_RADIUS_KM / KM_PER_AU
# Unit: au
# Conversion: of SUN_RADIUS_KM -- computed from that row, which carries the source and the count.

LIGHT_MINUTES_PER_AU = KM_PER_AU / SPEED_OF_LIGHT_KM_S / 60.0
# Derived: 149597870.7 / 299792.458 / 60 = 8.31675...
# Derived+: Previous hardcoded value was 8.3167 (consistent to 5 sig figs)

AU_PER_LIGHT_YEAR = (SPEED_OF_LIGHT_KM_S * 365.25 * 86400.0) / KM_PER_AU
# Derived: 299792.458 km/s x Julian year (365.25 d x 86400 s) / KM_PER_AU
# Derived+: = 63,241.077 AU per light-year
# Source: IAU -- the light-year is defined as c x the Julian year.
# Ref: https://www.iau.org/public/themes/measuring/
# Note: reproduces the IAU published light-year (9.4607304726e12 km)
#       to ten significant figures. Added 2026-08-07 (L-179) so that
#       display text can derive light-year figures instead of typing
#       them beside an AU value that then drifts away from them.


# ============================================================
# GUI CONSTANTS (application settings, not physical)
# ============================================================

DEFAULT_MARKER_SIZE = 7
HORIZONS_MAX_DATE = datetime(2199, 12, 29, 0, 0, 0)
CENTER_MARKER_SIZE = 10  # For central objects like the Sun


# ============================================================
# SOLAR STRUCTURE (in AU unless noted)
# ============================================================
# Interior boundaries are approximate; based on standard solar models.
# Source: Carroll & Ostlie, "Introduction to Modern Astrophysics" (2017)
# Also: https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html
# Cross-checked: Gemini 2026-08-02 -- Carroll & Ostlie (worksheet_gemini_constants_remaining.md)
# Cross-checked: GPT 2026-08-02 -- NASA Sun Fact Sheet (constants_new_citation_verification_gpt.md)

CORE_RADII = 0.25
# Unit: r_sun
# Status: measured V_SOURCED 2026-10-17 -- open page
# Figures: 2 -- the source prints "25%".
# Read: the solar interior page, NASA/Marshall Solar Physics, 2026-10-17,
# Read+: Claude Opus 5.5.
# Source: Hathaway, D. H., "NASA/Marshall Solar Physics", the solar interior page -- energy is
# Source+: generated in the core, the innermost 25%; the nuclear burning
# Source+: is almost completely shut off beyond its outer edge, about 25%
# Source+: of the distance to the surface.
# Source+: https://solarscience.msfc.nasa.gov/interior.shtml
# Note: the centre's temperature and density are rows of their own,
# Note+: SUN_CENTRAL_TEMPERATURE_K and SUN_CENTRAL_DENSITY_G_CM3, from
# Note+: Bahcall, Pinsonneault and Basu (2001), Table 5 (L-411, 2026-11-02).
# Access: open, https://solarscience.msfc.nasa.gov/interior.shtml
# Access+: (2026-10-17).
# Corrected: 2026-10-17 (L-386, L-411) -- was CORE_AU = 0.2 x the solar
# Corrected+: radius, the low end of a 0.2-0.25 range in Carroll and
# Corrected+: Ostlie (2017), a book no one here can open (the Access
# Corrected+: Standard). The open source gives 25%, so the core is drawn
# Corrected+: there. Now in the unit its source gives.
# Cross-check retired: 2026-10-17 -- the Gemini and GPT legs of
# Cross-check retired+: 2026-08-02 checked 0.2 against Carroll and Ostlie
# Cross-check retired+: and a NASA structure page; the value and the
# Cross-check retired+: citation have both moved.

CORE_AU = CORE_RADII * SUN_RADIUS_KM / KM_PER_AU
# Unit: au
# Conversion: of CORE_RADII -- computed from that row, which carries the source and the count.

SUN_CENTRAL_TEMPERATURE_K = 15.696e6
# Unit: k
# Status: measured V_SOURCED 2026-11-02 -- open full text
# Figures: 2 -- capped. The source prints 15.696, five figures, but the
# Figures+: same table's variant models of the Sun give 15.62 to 15.73
# Figures+: million, so the figure is held to two (Rule 7, a cap with its
# Figures+: reason).
# Read: Table 5 (the Standard row) and sec. 3.4, Bahcall, Pinsonneault
# Read+: and Basu (2001), the arXiv source text, 2026-11-02, Claude Opus
# Read+: 5.5.
# Source: Bahcall, J. N., Pinsonneault, M. H. and Basu, S. (2001),
# Source+: "Solar Models: current epoch and time dependences, neutrinos,
# Source+: and helioseismological properties", ApJ 555:990,
# Source+: arXiv:astro-ph/0010346 -- Table 5: the
# Source+: Standard model's central temperature at the current epoch,
# Source+: 15.696 million K. https://arxiv.org/abs/astro-ph/0010346
# Access: open, https://arxiv.org/abs/astro-ph/0010346 (2026-11-02).
# Also: Hathaway, D. H., "NASA/Marshall Solar Physics", the solar
# Also+: interior page -- the temperature at the very center of the Sun
# Also+: is about 15,000,000 degrees C and the density is about 150 g/cm3.
# Also+: https://solarscience.msfc.nasa.gov/interior.shtml (2026-11-02).
# Note: the paper prints this figure's unit wrongly twice: Table 5's
# Note+: heading gives T_c "in units of 10^7 K", and sec. 3.4 "15.7 x
# Note+: 10^9 K at the current epoch". Its size is 10^6 K: sec. 3.3
# Note+: gives the convection zone's base, further out, as 2.18 x 10^6 K
# Note+: (CONVECTION_ZONE_BASE_TEMPERATURE_K), and NASA/Marshall gives
# Note+: about 15,000,000 degrees at the centre (Also). The rounding is
# Note+: why the website's typed "15 million" becomes 16,000,000 (L-411;
# Note+: Tony's approval of 2026-11-02).

SUN_CENTRAL_DENSITY_G_CM3 = 152.7
# Unit: g_per_cm3
# Status: measured V_SOURCED 2026-11-02 -- open full text
# Figures: 2 -- capped. The source prints 152.7, four figures, but the
# Figures+: same table's variant models of the Sun give 148.1 to 152.9,
# Figures+: so the figure is held to two (Rule 7, a cap with its reason).
# Read: Table 5 (the Standard row), Bahcall, Pinsonneault and Basu
# Read+: (2001), the arXiv source text, 2026-11-02, Claude Opus 5.5.
# Source: Bahcall, J. N., Pinsonneault, M. H. and Basu, S. (2001),
# Source+: "Solar Models: current epoch and time dependences, neutrinos,
# Source+: and helioseismological properties", ApJ 555:990,
# Source+: arXiv:astro-ph/0010346 -- Table 5: the
# Source+: Standard model's central density at the current epoch, 152.7
# Source+: grams per cubic centimeter. https://arxiv.org/abs/astro-ph/0010346
# Access: open, https://arxiv.org/abs/astro-ph/0010346 (2026-11-02).
# Also: Hathaway, D. H., "NASA/Marshall Solar Physics", the solar
# Also+: interior page -- the density is about 150 g/cm3.
# Also+: https://solarscience.msfc.nasa.gov/interior.shtml (2026-11-02).
# Also: U.S. Geological Survey, Water Science School, "Water Density"
# Also+: -- the density of water is roughly 1 gram per milliliter.
# Also+: https://www.usgs.gov/special-topics/water-science-school/science/water-density
# Also+: (2026-11-02).
# Note: Table 5's heading prints the density's unit as 10^2 gm cm^-3;
# Note+: its size is grams per cubic centimetre, as NASA/Marshall's 150
# Note+: g/cm3 (Also). A millilitre is a cubic centimetre, and water is
# Note+: roughly one gram in it (USGS, Also), so the website's "times as
# Note+: dense as water" prints this row's number as it stands. Replaces
# Note+: the website's typed 150 (L-411).

RADIATIVE_ZONE_RADII = 0.713
# Unit: r_sun
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 2 -- uncertainty 0.003; the source prints 0.713, and that
# Figures+: uncertainty reports to hundredths (the Report test).
# Read: sec. 2.2, Delahaye and Pinsonneault, the arXiv PDF, 2026-10-17,
# Read+: Claude Opus 5.5.
# Source: Delahaye, F. and Pinsonneault, M. H., "The Solar Heavy Element
# Source+: Abundances: I. Constraints from Stellar Interiors",
# Source+: arXiv:astro-ph/0511779 -- sec. 2.2: the base of the convection
# Source+: zone, in solar radii, is 0.7133 +/- 0.0005 (Basu and Antia 2004),
# Source+: effectively identical to the 1991 estimate of 0.713 +/- 0.003.
# Source+: Hathaway, D. H., "NASA/Marshall Solar Physics", the solar interior page -- the
# Source+: radiative zone extends from the outer edge of the core to the
# Source+: interface layer, and an individual photon takes about a
# Source+: million years to reach the interface layer.
# Source+: https://solarscience.msfc.nasa.gov/interior.shtml
# Also: Christensen-Dalsgaard, Gough and Thompson (1991), "The depth of
# Also+: the solar convection zone", ApJ 378:413 -- the 1991 estimate,
# Also+: given in its abstract as a depth of 0.287 +/- 0.003 solar radii
# Also+: (NASA ADS, bibcode 1991ApJ...378..413C).
# Note: the 1991 figure is kept, not Basu and Antia's tighter 0.7133:
# Note+: that is a different work, and taking it is a re-sourcing (The
# Note+: Store Carries the Verified Figure).
# Corrected: 2026-08-29 (L-258) -- held 0.7 beside a comment saying it
# Corrected+: rounded 0.713, the founding case for The Store Carries the
# Corrected+: Verified Figure (provenance-discipline 2.10). The comment
# Corrected+: also called this the helioseismic TACHOCLINE; the work
# Corrected+: measures the base of the convection zone. 2026-10-17
# Corrected+: (L-386): moved from RADIATIVE_ZONE_AU into the unit its
# Corrected+: source gives, and cited to the open text that states it.
# Cross-check retired: 2026-08-29 -- two legs dated 2026-08-02 were
# Cross-check retired+: stripped when the value moved 0.7 -> 0.713 and
# Cross-check retired+: the source line was repaired.

RADIATIVE_ZONE_AU = RADIATIVE_ZONE_RADII * SUN_RADIUS_KM / KM_PER_AU
# Unit: au
# Conversion: of RADIATIVE_ZONE_RADII -- computed from that row, which carries the source and the count.

CONVECTION_ZONE_BASE_TEMPERATURE_K = 2.18e6
# Unit: k
# Status: measured V_SOURCED 2026-11-02 -- open full text
# Figures: 2 -- capped. The source prints 2.18 x 10^6 K, three figures,
# Figures+: but the same paper's variant models of the Sun (Table 6) give
# Figures+: 2.15 to 2.20 million, so the figure is held to two (Rule 7, a
# Figures+: cap with its reason).
# Read: sec. 3.3 and Table 6 (the Standard row), Bahcall, Pinsonneault
# Read+: and Basu (2001), the arXiv source text, 2026-11-02, Claude Opus
# Read+: 5.5.
# Source: Bahcall, J. N., Pinsonneault, M. H. and Basu, S. (2001),
# Source+: "Solar Models: current epoch and time dependences, neutrinos,
# Source+: and helioseismological properties", ApJ 555:990,
# Source+: arXiv:astro-ph/0010346 -- sec. 3.3: the
# Source+: Standard model's temperature at the base of the convective
# Source+: zone at the current epoch, T(CZ, today) = 2.18 x 10^6 K.
# Source+: https://arxiv.org/abs/astro-ph/0010346
# Access: open, https://arxiv.org/abs/astro-ph/0010346 (2026-11-02).
# Note: the top of the radiative zone, whose radius RADIATIVE_ZONE_RADII
# Note+: gives. Replaces the website's typed "2 million" (L-411). The
# Note+: website's "7 million near the core" was removed, not sourced:
# Note+: the paper's model file that would give it
# Note+: (www.sns.ias.edu/~jnb, BP2000) sits behind a robot check this
# Note+: session could not pass (Tony's approval of 2026-11-02).

# Solar atmosphere (in solar radii)
# RETIRED 2026-08-16 -- CHROMOSPHERE_RADII = 1.1, the DRAWN shell radius.
# The chromosphere now draws at CHROMOSPHERE_PHYSICAL_RADII (below), at
# true scale. Tony's ruling: the user should see the real proportion, and
# a 2000 km skin reading as a hairline on the photosphere IS the lesson.
# Discoverability moved to the legend name and the info marker (see
# orrery-coding-conventions, 20-degree info marker separation).
# L-180 (2026-08-07) required display text to declare the stylization. It
# stays ON RECORD and DORMANT: it governs nothing while no solar shell is
# stylized, and is NOT categorically superseded -- a future stylization
# anywhere would revive it (Tony's ruling, 2026-08-16).
# The 2026-08-02 cross-checks were checks on the drawn value and retire
# with it; the physical value below carries its own.

CHROMOSPHERE_PHYSICAL_KM = 2000.0
# Unit: km
# Status: measured V_SOURCED 2026-10-17 -- open page
# Figures: 1 -- the source gives approximately 2000 km, so the zeros are
# Figures+: placeholders and only the 2 counts (Rule 2); good to
# Figures+: thousands of kilometres.
# Read: Yohkoh Public Outreach Project, "A 'Dancing' Layer of the Sun",
# Read+: 2026-10-17, Claude Opus 5.5.
# Source: Yohkoh Public Outreach Project, Montana State University Solar
# Source+: Physics, "A 'Dancing' Layer of the Sun" -- above the photosphere
# Source+: is a layer of gas, approximately 2000 km thick, known as the
# Source+: chromosphere.
# Source+: https://solar.physics.montana.edu/YPOP/Spotlight/SunInfo/Chromosph.html;
# Source+: Hathaway, D. H., "NASA/Marshall Solar Physics", the chromosphere page -- hydrogen
# Source+: there gives off a reddish light
# Source+: (H-alpha), which gives the chromosphere its name.
# Source+: https://solarscience.msfc.nasa.gov/chromos.shtml
# Also: Carroll and Ostlie, An Introduction to Modern Astrophysics, Ch. 11,
# Also+: the same figure (a book, not opened here). NASA's 2017 eclipse
# Also+: page gives about 5,000 km, and the layer has no sharp top:
# Also+: https://science.gsfc.nasa.gov/attic/eclipse2017.gsfc.nasa.gov/chromosphere.html
# Corrected: 2026-10-17 (L-411) -- cited Carroll and Ostlie, which fails
# Corrected+: the Access Standard; re-homed to an open page with the same
# Corrected+: figure. The value is unchanged. The Gemini cross-check of
# Corrected+: 2026-08-02 checked that citation and is stripped with it.
# Note: the PHYSICAL extent, and since 2026-08-16 the drawn one too.
# Note+: CHROMOSPHERE_TOP_KM below adds it to the Sun's radius, and
# Note+: CHROMOSPHERE_PHYSICAL_RADII, a conversion of that row into solar
# Note+: radii, is what the shell draws at. The 1.1 stylization is retired.

CHROMOSPHERE_TOP_KM = SUN_RADIUS_KM + CHROMOSPHERE_PHYSICAL_KM
# Unit: km
# Status: derived -- inherits SUN_RADIUS_KM, CHROMOSPHERE_PHYSICAL_KM
# Figures: 3 -- set by CHROMOSPHERE_PHYSICAL_KM (2000, 1), good to
# Figures+: thousands; SUN_RADIUS_KM is exact.
# Derived: 695700 + 2000 = 698000 km from the Sun's centre
# Note: the top of the chromosphere, for the hover's kilometre line.
# Note+: L-322 Stage D, patch D17.

CHROMOSPHERE_PHYSICAL_RADII = CHROMOSPHERE_TOP_KM / SUN_RADIUS_KM
# Unit: r_sun
# Conversion: of CHROMOSPHERE_TOP_KM -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).
# Note: served as 1.003 solar radii at four figures, one more than the
# Note+: kilometre row's three: the sum is good to thousands of km, which
# Note+: is thousandths of a solar radius (provenance-discipline 2.21 and
# Note+: 2.22, Rule 3). The shell draws at this value. Until patch D20 it
# Note+: was its own row, the sum written over the radius (patch D17).

CHROMOSPHERE_BOTTOM_TEMPERATURE_K = 4000.0
# Unit: k
# Status: measured V_SOURCED 2026-11-02 -- open full text
# Figures: 1 -- the source gives around 4000 K; the zeros are
# Figures+: placeholders (Rule 2).
# Read: sec. 1, Carlsson (2007), the arXiv source text, 2026-11-02,
# Read+: Claude Opus 5.5.
# Source: Carlsson, M. (2007), "Modeling the Solar Chromosphere",
# Source+: arXiv:0704.1509 -- sec. 1: the early
# Source+: plane-parallel models give a temperature falling to a minimum
# Source+: around 4000 K about 500 km above the visible surface.
# Source+: https://arxiv.org/pdf/0704.1509
# Access: open, https://arxiv.org/abs/0704.1509 (2026-11-02).
# Note: the bottom of the chromosphere, its temperature minimum. Replaces
# Note+: the website's typed 6,000 kelvin and the orrery's typed 4,000
# Note+: and 6,000 K (L-411; Tony's approved words of 2026-10-20).

CHROMOSPHERE_TOP_TEMPERATURE_K = 7000.0
# Unit: k
# Status: measured V_SOURCED 2026-11-02 -- open full text
# Figures: 1 -- the source gives 7000 K; the zeros are placeholders
# Figures+: (Rule 2).
# Read: sec. 2, Carlsson (2007), the arXiv source text, 2026-11-02,
# Read+: Claude Opus 5.5.
# Source: Carlsson, M. (2007), "Modeling the Solar Chromosphere",
# Source+: arXiv:0704.1509 -- sec. 2: the
# Source+: semi-empirical models rise to about 6000 K at 1000 km height
# Source+: and thereafter a gradual temperature increase to 7000 K at
# Source+: 2000 km height, with a very rapid increase from there to
# Source+: coronal temperatures. https://arxiv.org/pdf/0704.1509
# Access: open, https://arxiv.org/abs/0704.1509 (2026-11-02).
# Note: sec. 1 gives the early models' 8000 K at about 2000 km. This row
# Note+: takes sec. 2's semi-empirical models, at the 2,000 km the room
# Note+: draws (CHROMOSPHERE_PHYSICAL_KM); Tony kept his approved words
# Note+: on 2026-11-02, with both sections before him. Replaces the
# Note+: website's typed 20,000 and the orrery's typed 20,000 K (L-411).

CORONA_BASE_HEIGHT_KM = 3000.0
# Unit: km
# Status: measured V_SOURCED 2026-10-21 -- open full text
# Figures: 1 -- the source gives about 3 Mm, so the zeros are
# Figures+: placeholders and only the 3 counts (Rule 2); good to
# Figures+: thousands of kilometres.
# Read: Sect. 2, Mann, Warmuth, Vocks and Rouillard (2023), the A&A
# Read+: article page, 2026-10-21, Claude Opus 5.5.
# Source: Mann, Warmuth, Vocks and Rouillard (2023), "A heliospheric
# Source+: density and magnetic field model", A&A 679, A64,
# Source+: https://www.aanda.org/articles/aa/full_html/2023/11/aa45050-22/aa45050-22.html
# Source+: -- Sect. 2: the base of the corona is defined as the level
# Source+: where the temperature exceeds a million kelvin, about 3 Mm
# Source+: above the photosphere, so the bottom of the corona lies 1.0043
# Source+: solar radii from the Sun's center.
# Also: the article takes the 3 Mm from Priest (1982), Solar
# Also+: Magnetohydrodynamics (a book, not opened here).
# Note: the height above the visible surface where the corona begins,
# Note+: above the chromosphere's top (CHROMOSPHERE_PHYSICAL_KM). The
# Note+: article's density model is then extended down to 1 solar radius
# Note+: for convenience (the article rounds 1.0043 to 1); the dots
# Note+: start here, at the measured base, not at that extension
# Note+: (L-460, 2026-10-21: until then the drawing began at the Sun's
# Note+: surface, under the chromosphere).

CORONA_BASE_KM = SUN_RADIUS_KM + CORONA_BASE_HEIGHT_KM
# Unit: km
# Status: derived -- inherits SUN_RADIUS_KM, CORONA_BASE_HEIGHT_KM
# Figures: 3 -- set by CORONA_BASE_HEIGHT_KM (3000, 1), good to
# Figures+: thousands; SUN_RADIUS_KM is exact.
# Derived: 695700 + 3000 = 699000 km from the Sun's centre, to its
# Derived+: three figures
# Note: where the corona's dots and the streamer belt begin, from the
# Note+: Sun's centre.

CORONA_BASE_RADII = CORONA_BASE_KM / SUN_RADIUS_KM
# Unit: r_sun
# Conversion: of CORONA_BASE_KM -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3).
# Note: served as 1.004 solar radii at four figures, as the chromosphere's
# Note+: 1.003 is: the sum is good to thousands of km, which is thousandths
# Note+: of a solar radius. The drawings use the full value.

INNER_CORONA_RADII = 3
# Unit: r_sun
# Figures: exact -- prints 1. A declared convention is exact for
# Figures+: counting (Rule 2); it prints the digit it was chosen with.
# Source: Lamy, Gilardy, Llebaria, Quemerais & Ernandez, "Coronal
#   Photopolarimetry with the LASCO-C3 Coronagraph over 24 Years
#   [1996-2019]", Solar Physics, arXiv:2009.04820 -- Sec. 1: the inner
#   solar corona,
#   "defined here as extending to ~3 R_sun from the center of the
#   solar disk".
# Status: declared 2026-08-29 -- a stated CONVENTION, not a
#   measurement. The inner (K-)corona has no sharp edge; the
#   boundary is where the F-corona overtakes the K-corona in
#   brightness, which happens across roughly 2-3 R_sun. 3 is the
#   top of that transition and the value the cited work adopts.
# Access: open arXiv full text, arXiv:2009.04820. Companion Paper I
#   (LASCO-C2) is Lamy et al. (2020), Solar Phys. 295:89.
# Corrected: 2026-08-29 (L-258) -- previously cited Golub &
#   Pasachoff, "The Solar Corona" (2010). That work fails the
#   access standard on its own terms: the independent nine-source
#   read of 2026-08-20 could locate it only as "Chapter 1", with no
#   figure and no findable position. The VALUE is unchanged and was
#   never in doubt; only the citation moved. (That read was about
#   helmet-streamer extent, a different claim, so its finding does
#   not transfer -- reachability does.)
# Cross-check retired: 2026-08-29 -- the Gemini leg of 2026-08-02
#   was stripped with the citation it checked. A cross-check of a
#   citation that no longer exists grants credit for nothing.

OUTER_CORONA_RADII = 50
# Unit: r_sun
# Status: declared 2026-10-04 -- a boundary chosen for the drawing, L-371
# Figures: exact -- prints 2, the digits it was chosen with (50).
# Declared: the faint outer corona, sunlight scattered by dust, has no
# Declared+: sharp edge. The shell marks a reach chosen so the drawing
# Declared+: shows that faint envelope; nothing is measured at 50.
# Review-note: the citation this row carried until 2026-10-04 could not
# Review-note+: be found saying this. It is recorded on L-371 and
# Review-note+: deliberately not restated here.

# New shells (added April 2026); renamed and resourced 2026-08-22 (L-224)
# The helmets' 2-4 solar radii is a range, so it is two rows and the
# drawn cusp is an expression over them (L-371, 2026-10-04).
HELMET_CUSP_LOW_RADII = 2
# Unit: r_sun
# Status: measured V_SOURCED 2026-10-04 -- abstract, open
# Figures: 1 -- the source prints "2-4".
# Read: abstract, Suess and Nerney (2004), at NASA ADS, 2026-08-21, Tony
# Read+: Quintanilla; record:
# Read+: documentation/SOURCE_suess_nerney_2004_helmet_extent_20260821.md
# Read+: The same abstract's first sentence re-read at NASA NTRS,
# Read+: https://ntrs.nasa.gov/citations/20040066095, "Flow In Streamer
# Read+: Boundaries, and Streamer Stability", Suess, S. T. and Nerney, S.,
# Read+: 2026-10-21, Claude Opus 5.5; Gemini 4 (medium) quoted the same sentence
# Read+: there (worksheet_gemini4_medium_l456_sun_20261020.md, S16). The ADS address below is
# Read+: the one Tony opened.
# Source: Suess & Nerney (2004), Adv. Space Res. 33:668-675, bibcode
# Source+: 2004AdSpR..33..668S,
# Source+: https://ui.adsabs.harvard.edu/abs/2004AdSpR..33..668S/abstract --
# Source+: the closed field regions, or helmets, reach no higher than 2-4
# Source+: solar radii.
# Note: the low end of that stated range. Moved out of the Source line
# Note+: 2026-10-17 (L-450): a visitor reads that line, and has no "row".
# Access: abstract, open,
# Access+: https://ui.adsabs.harvard.edu/abs/2004AdSpR..33..668S/abstract
# Access+: (2026-08-21).

HELMET_CUSP_HIGH_RADII = 4
# Unit: r_sun
# Status: measured V_SOURCED 2026-10-04 -- abstract, open
# Figures: 1 -- the source prints "2-4".
# Read: as HELMET_CUSP_LOW_RADII, 2026-08-21, Tony Quintanilla.
# Source: as HELMET_CUSP_LOW_RADII.
# Note: the high end of that stated range. Until 2026-10-17 (L-450) the
# Note+: Source line said so, after the low row's own "This row is the low
# Note+: end.", so a visitor read both.
# Access: as HELMET_CUSP_LOW_RADII.

HELMET_CUSP_RADII = HELMET_CUSP_HIGH_RADII
# Derived: the top of the helmets' range = 4
# Unit: r_sun
# Status: declared 2026-10-04 -- the top of the range held in the two
# Status+: rows above, L-371
# Figures: exact -- prints 1, the digits of the value its rule gives
# Figures+: (4); declared construction: equal to HELMET_CUSP_HIGH_RADII
# Declared: the top of the range, so the drawn cusp does not understate
# Declared+: the helmet. Until 2026-10-04 it was typed 4.0 with the
# Declared+: range in the Source line below.
# Source: Suess & Nerney (2004), Adv. Space Res. 33:668-675, bibcode
#   2004AdSpR..33..668S,
#   https://ui.adsabs.harvard.edu/abs/2004AdSpR..33..668S/abstract --
#   "the closed field regions, or helmets, reach no higher than 2-4
#   solar radii".
# Note: this is the CUSP -- where the closed loops open -- not an outer
#   edge of the streamer belt. The belt has no outer edge: above the
#   cusp an open stalk continues into the slow solar wind. The renderer
#   draws the transition and dissolves the stalk rather than stopping
#   it (L-224, solar_visualization_shells.create_sun_streamer_band).
# Note: the source STATES 2-4 as established background; the paper's own
#   result is an analytic stagnation-flow model. Correctly cited, but do
#   not read 2-4 as this paper's measurement. Modelled, so the rendered
#   pinch is drawn soft rather than sharp.
# Corrected: 2026-08-22 -- was STREAMER_BELT_RADII = 6.0, an unsourced
#   visualization assumption sitting above the helmet and inside the
#   stalk, representing neither (L-210). The rename is the substance:
#   a constant named for the belt while holding the helmet cusp is the
#   name-meaning drift that produced the citation failure it replaces.
# Record: documentation/SOURCE_suess_nerney_2004_helmet_extent_20260821.md
# Review-note: this row's entire citation stack was removed on
#   2026-08-20 after an independent nine-source read, when it was
#   STREAMER_BELT_RADII = 6.0. Kept because the removals still stand
#   and the reasoning is why this row is now cited to a different work
#   for a different quantity. Recorded here
#   because a removal leaves no trace otherwise, and the next reader
#   should not have to re-derive why an uncited constant is uncited.
#   (a) "helmet streamers extend 4-6 R_sun" appeared in neither
#   cited work. (b) DeForest, Howard & McComas (2014), ApJ 787:124
#   was removed: its 6 R_sun is the inbound-wave DETECTION
#   THRESHOLD, not a streamer extent, and its streamer-belt result
#   is an Alfven surface at >= 15 R_sun -- a result that belongs to
#   ALFVEN_SURFACE_RADII (L-209), where it was rehomed 2026-08-21.
#   That figure read ">= 17" here until 2026-08-21; 17 is the arXiv
#   abstract-metadata value and the published paper says 15. (c) Golub &
#   Pasachoff, "The Solar Corona" (2010) was removed last: asked
#   for helmet-streamer extent it returned a cavity height near 1
#   R_sun and a loose 5-10 R_sun corona bound, located only as
#   "Chapter 1" -- the one return in nine that gave no figure, no
#   uncertainty and no findable position. (d) The two Cross-checked
#   legs went with them: Gemini 2026-08-02 against Golub &
#   Pasachoff, GPT 2026-08-02 against DeForest. A cross-check of a
#   citation that no longer exists grants credit for nothing.
#   The read was decisive about what to REMOVE and silent about what
#   to KEEP. Those need different evidence: a removal needs only the
#   absence of support, a citation needs its presence.
# Resolved: worksheet_claude-opus-5_pilot_constants_new_20260818.jsonl constants_new.py::HELMET_CUSP_RADII (as STREAMER_BELT_RADII) -- value held, unsupported citation removed, 4-6 R_sun range withdrawn (L-210); renamed and resourced 2026-08-22 (L-224)

ROCHE_LIMIT_RADII = 3.45
# Unit: r_sun
# Figures: 1 -- set by the comet density it is worked out from, "~500"
# Figures+: kg/m3, one figure (Rule 3; a cube root does not magnify it).
# Note: its inputs are typed in the Calculation lines below, not rows;
# Note+: sourcing the comet density is recorded on L-371. Printed at one
# Note+: figure; drawn through ROCHE_LIMIT_DRAWN_RADII below, at its full
# Note+: digits.
# Source: Rappaport, S., Sanchis-Ojeda, R., Rogers, L. A., Levine, A. and
# Source+: Winn, J. N. (2013), "The Roche limit for close-orbiting planets:
# Source+: Minimum density, composition constraints, and application to the
# Source+: 4.2-hour planet KOI 1843.03", doi:10.1088/2041-8205/773/1/L15,
# Source+: https://arxiv.org/abs/1307.4080 -- sec. 2, eq. (1): the Roche
# Source+: limit of a body of incompressible fluid orbiting a star is about
# Source+: 2.44 R (rho_s/rho_p)^(1/3), R the star's radius and rho_s and
# Source+: rho_p the mean densities of the star and the body.
# Read: sec. 2, eq. (1), the arXiv PDF of the paper on the Source line,
# Read+: 2026-10-21, Claude Opus 5.5: "The Roche limiting distance for a body comprised
# Read+: of an incompressible fluid", a_min = 2.44 R (rho_s/rho_p)^(1/3), "R
# Read+: is the radius of the parent star". The comet stands for the planet
# Read+: and the Sun for the star; the formula is the same.
# Also: Murray & Dermott, "Solar System Dynamics" (1999), Sec. 4.8 ("The
# Also+: Roche zone"), not read: no open copy exists.
# Corrected: 2026-10-21 (L-456) -- re-homed from Murray & Dermott, cited
# Corrected+: here as Sec. 4.6, to an open paper stating the same formula (The
# Corrected+: Access Standard). The book's contents put the Roche zone at
# Corrected+: 4.8, and 4.6 is the Darwin-Radau relation: read on the authors'
# Corrected+: book site, https://ssdbook.maths.qmul.ac.uk/toc.html, and in the
# Corrected+: printed contents Gemini 4 (medium) quoted (worksheet_gemini4_medium_l456_sun_20261020.md,
# Corrected+: S12). The comet density the value is worked out from stays
# Corrected+: unsourced (L-371).
# Derived: Fluid Roche limit formula: d = 2.44 * R * (rho_sun/rho_comet)^(1/3)
# Calculation: 2.44 * 1.0 * (1408/500)^(1/3) = 3.45 R_sun
# Calculation+: Using rho_sun = 1408 kg/m3, rho_comet ~ 500 kg/m3
# Cross-checked: Claude 2026-08-02 -- formula verified (worksheet_claude_constants_new.md)
# Cross-checked: GPT 2026-08-02 -- formula verified (constants_new_citation_verification_gpt.md)
# Note: Roche limit is NOT absolute; tensile strength allows survival
# Note+: inside it. Ikeya-Seki survived at 1.66 R_sun.

ROCHE_LIMIT_DRAWN_RADII = ROCHE_LIMIT_RADII
# Derived: where the Roche limit is drawn, its row at full digits = 3.45
# Unit: r_sun
# Status: declared 2026-10-04 -- where the shell is drawn, L-371
# Figures: exact -- prints 3, the digits of the value its rule gives
# Figures+: (3.45); declared construction: equal to ROCHE_LIMIT_RADII at
# Figures+: its full digits
# Declared: the Roche limit is known to one figure, about 3 solar radii,
# Declared+: the same as the line the inner corona is drawn at, so drawn
# Declared+: at that value the two shells would sit on top of each other.
# Declared+: It is drawn at the formula's full answer instead, so the two
# Declared+: stay apart and the orrery and the gallery draw the same place.
# Declared+: Which is really further out is not known. Tony's ruling of
# Declared+: 2026-10-04, option B: an interim, until edges known only as
# Declared+: ranges are drawn as fuzzy bands (a design item of its own).

ALFVEN_SURFACE_RADII = 19.7
# Unit: r_sun
# Status: measured V_SOURCED 2026-10-04 -- open full text
# Figures: 3 -- the source prints 19.7.
# Read: p. 255101-1, Kasper et al. (2021), the APS article page,
# Read+: 2026-10-04, Claude Opus 5.5. Table 1 of the same paper lists
# Read+: the interval's start as 19.8; the text's 19.7 is kept.
# Access: open, https://doi.org/10.1103/PhysRevLett.127.255101
# Access+: (2026-10-04).
# Source: Kasper, J. C. et al. (2021), "Parker Solar Probe Enters the
# Source+: Magnetically Dominated Solar Corona", Phys. Rev. Lett. 127:255101,
# Source+: https://link.aps.org/doi/10.1103/PhysRevLett.127.255101 -- Parker
# Source+: Solar Probe's first crossing, 28 April 2021 09:33 UT; the
# Source+: sub-Alfvenic interval spans 19.7 to 18.4 solar radii from the
# Source+: center of the Sun
# Corrected: 2026-10-20 (L-410) -- the citation gains the title as printed
# Corrected+: and the open address, which until then sat only on the Access
# Corrected+: line, where no visitor reads it (Tony: "the citation should
# Corrected+: have a live url link"). Title and address read 2026-10-20 at
# Corrected+: link.aps.org, Claude Opus 5.5; the quoted figures are the
# Corrected+: 2026-10-04 read's.
# See: HELIOCENTRIC, from Sun center, like every other shell radius in this
# See+: file. The widely quoted 18.8 R_sun is the ALTITUDE above the
# See+: photosphere, stated by the NASA/JHUAPL release of 14 December 2021;
# See+: the paper's own abstract gives the same event as 13 million km above
# See+: the photosphere. Adding one solar radius gives 19.8, which agrees
# See+: with the paper's own 19.7 to rounding.
# See+: PARKER_CLOSEST_RADII below carries the identical correction, made
# See+: 2026-04-15: 8.86 was altitude, 9.86 is from Sun center.
# See+: The surface is neither smooth nor fixed (its usual range is the two
# See+: ALFVEN_SURFACE_RANGE_ rows below), and the 2021 crossing was into a
# See+: boundary layer above
# See+: a pseudostreamer rather than a global shell. 19.7 is the measured
# See+: first crossing, drawn here as a nominal sphere.
# Also: https://www.nasa.gov/feature/goddard/2021/nasa-enters-the-solar-atmosphere
# Also+: DeForest, Howard & McComas (2014), ApJ 787:124 -- the first remote
# Also+: measurement of the Alfven surface, a LOWER BOUND of 15 R_sun in the
# Also+: streamer belt and 12 R_sun over the polar coronal holes, from inbound
# Also+: wave motion in STEREO-A/COR2. It does NOT source the value above: it
# Also+: is a 2014 bound superseded by Kasper's 2021 in-situ crossing, and it
# Also+: is consistent with it (19.7 is above 15). Both of its bounds are
# Also+: INSTRUMENTAL rather than physical -- the paper states the streamer
# Also+: figure is set by the coronagraph's field of view and the polar figure
# Also+: by the noise floor, so the true surface lies somewhere above each.
# Also+: Rehomed here 2026-08-21 from HELMET_CUSP_RADII (then named
# Also+: STREAMER_BELT_RADII), where it had been
# Also+: cited for a claim it does not make (L-210).
# Review-note: this row previously would have received "17 R_sun in the
#   streamer belt, 12.5 over the poles". The published paper says 15 and 12,
#   in its abstract, its Section 5 and its Section 6. The 12.5/17 pair is the
#   arXiv ABSTRACT METADATA at arxiv.org/abs/1404.3235, which does not match
#   the accepted manuscript at arxiv.org/pdf/1404.3235; NASA ADS and Cranmer
#   et al. 2016 (ApJ 828:66) both carry 12 and 15. Two earlier reads reported
#   17 because both quoted that same listing page -- agreement between two
#   reads of one wrong page is not verification. Do not "restore" 17.
# Corrected: 2026-08-19 -- was 18.8, an altitude used as a heliocentric radius.
#   The prose above was carried on a bare Note: line and an invented
#   HELIOCENTRIC: label, neither of which the request builder reads, so it
#   reached no responder. It now rides on See+ legs that do carry (L-214).
#   The two Cross-checked legs dated 2026-08-02 certified 18.8 and were
#   stripped with it: a check of the old value is not a check of the new one.
# Resolved: worksheet_claude-opus-5_pilot_constants_new_20260818.jsonl constants_new.py::ALFVEN_SURFACE_RADII -- origin mismatch, value and Source replaced (L-209)

# The Alfven surface's usual range is two rows, so the hovers print it
# from here rather than typing it (L-228, 2026-10-17).
ALFVEN_SURFACE_RANGE_LOW_RADII = 10
# Unit: r_sun
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 1 -- the source prints "about 10 and 20"; the zero does not
# Figures+: count.
# Read: abstract, Cranmer et al. (2023), the arXiv PDF, 2026-10-17,
# Read+: Claude Opus 5.5.
# Source: Cranmer, Chhiber, Gilly, Cairns, Colaninno, McComas, Raouafi,
# Source+: Usmanov, Gibson and DeForest (2023), "The Sun's Alfven Surface:
# Source+: Recent Insights and Prospects for the Polarimeter to Unify the
# Source+: Corona and Heliosphere (PUNCH)", abstract -- the Alfven surface
# Source+: spends most of its time at heliocentric distances between about
# Source+: 10 and 20 solar radii; sec. 3.1 -- in global models the
# Source+: surface's local maxima sit near the centers of large polar
# Source+: coronal holes and its minima at the tops of helmet streamers.
# Source+: https://arxiv.org/abs/2310.05887
# Note: the low end of that stated range. It replaces three ranges the
# Note+: hovers typed, cited to Cranmer et al. (2007), whose text as far
# Note+: as its Section 8 states no Alfven radius (L-228).
# Access: open full text, https://arxiv.org/pdf/2310.05887 (2026-10-17).

ALFVEN_SURFACE_RANGE_HIGH_RADII = 20
# Unit: r_sun
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 1 -- the source prints "about 10 and 20"; the zero does not
# Figures+: count.
# Read: as ALFVEN_SURFACE_RANGE_LOW_RADII, 2026-10-17, Claude Opus 5.5.
# Source: as ALFVEN_SURFACE_RANGE_LOW_RADII.
# Note: the high end of that stated range.
# Access: as ALFVEN_SURFACE_RANGE_LOW_RADII.

ALFVEN_SURFACE_STREAMER_FLOOR_RADII = 15
# Unit: r_sun
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 2 -- the source prints 15.
# Read: abstract and sec. 5, DeForest, Howard and McComas (2014), the
# Read+: arXiv PDF, 2026-10-17, Claude Opus 5.5.
# Source: DeForest, Howard and McComas (2014), "Inbound Waves in the Solar
# Source+: Corona: A Direct Indicator of Alfven Surface Location", ApJ
# Source+: 787:124 -- abstract: the Alfven surface is at least 15 solar radii
# Source+: from the Sun in the streamer belt; sec. 5: that bound is set by
# Source+: the field of view of the instrument, the COR2 coronagraph on
# Source+: STEREO-A. https://arxiv.org/pdf/1404.3235
# Note: a lower bound, not an extent. Read the PDF, not the arXiv
# Note+: listing page, whose abstract text gives 12.5 and 17 (see
# Note+: ALFVEN_SURFACE_RADII's Review-note).


# ============================================================
# THE CORONA'S FADE AND THE ZODIACAL DUST CLOUD
# L-410 with L-131, designed 2026-10-19 (Tony's rulings in
# documentation/SOURCES_L410_sun_corona_dust_20261019.md), built
# 2026-10-19. Two stored drawings: the corona's dots placed by the
# electron density of Mann et al. (2023), and the dust's dots placed by
# the COBE model of Kelsall et al. (1998). sun_corona_sampler.py and
# zodiacal_dust_sampler.py read these rows; no number is typed there.
# ============================================================

CORONA_MODEL_TEMPERATURE_K = 1.18e6
# Unit: k
# Status: measured V_SOURCED 2026-10-19 -- open full text
# Figures: 3 -- the source prints 1.18 MK.
# Read: Sect. 3, Mann, Warmuth, Vocks and Rouillard (2023), the A&A
# Read+: article page, 2026-10-19, Claude Opus 5.5.
# Source: Mann, Warmuth, Vocks and Rouillard (2023), "A heliospheric
# Source+: density and magnetic field model", A&A 679, A64,
# Source+: https://www.aanda.org/articles/aa/full_html/2023/11/aa45050-22/aa45050-22.html
# Source+: -- Sect. 3: the solar wind's density from Parker's equation
# Source+: (eqs. 9 and 10), "from the bottom of the corona up to a
# Source+: heliocentric distance of 250 solar radii", "in the sense of a
# Source+: long-term average global model"; "point M is given by Ce =
# Source+: 9.127 x 10^34 s^-1 and T = 1.18 MK."
# Note: the model's one temperature, the same everywhere: a setting of
# Note+: the density model, not the corona's measured temperature, which
# Note+: CORONA_TEMPERATURE_MAX_K gives. 1 MK is a million kelvin, so the
# Note+: source's figure is kelvin as printed.
# Note: the density the sampler works out from this row,
# Note+: CORONA_MODEL_MEAN_MOLECULAR_WEIGHT, CORONA_MODEL_ELECTRON_FLUX_PER_S,
# Note+: BOLTZMANN_CONSTANT_J_PER_K, PROTON_MASS_KG and GM_SUN_SI lies 0.9
# Note+: to 1.6 percent above the article's Table 8 at every one of its
# Note+: 2,491 distances, 1 to 250 solar radii (table8.dat, CDS catalogue
# Note+: J/A+A/679/A64, sha256 385845be881b7ec569d6a02f3950bdea019a2d79
# Note+: 8c992ee750d3515b6e73a319, saved by Tony Quintanilla and read by
# Note+: Claude Opus 5.5 on 2026-10-19). The drawing uses only the
# Note+: profile's shape, and a near-constant factor moves no dot.

CORONA_MODEL_MEAN_MOLECULAR_WEIGHT = 0.57
# Unit: mean_molecular_weight
# Status: measured V_SOURCED 2026-10-19 -- open full text
# Figures: 2 -- the source prints 0.57.
# Read: Sect. 2, Mann et al. (2023), the A&A article page, 2026-10-19,
# Read+: Claude Opus 5.5.
# Source: Mann, Warmuth, Vocks and Rouillard (2023), A&A 679, A64 -- Sect.
# Source+: 2: "the mean value of 0.058 can be considered as typical for the
# Source+: ratio nu, leading to mu = 0.57".
# Note: the mean mass per particle in proton masses, from the share of
# Note+: helium in the solar wind; it sets the model's sound speed.

CORONA_MODEL_ELECTRON_FLUX_PER_S = 9.127e34
# Unit: per_s
# Status: measured V_SOURCED 2026-10-19 -- open full text
# Figures: 4 -- the source prints 9.127 x 10^34.
# Read: Sect. 3, Mann et al. (2023), the A&A article page, 2026-10-19,
# Read+: Claude Opus 5.5.
# Source: as CORONA_MODEL_TEMPERATURE_K.
# Note: the model's constant Ce, r^2 N_e v, the electrons leaving
# Note+: through each steradian every second (Sect. 3, eq. 10).

CORONA_TEMPERATURE_MAX_K = 2e6
# Unit: k
# Status: measured V_SOURCED 2026-10-19 -- agency page, open
# Figures: 1 -- the source prints 2 million.
# Read: "Sun: Facts - NASA Science", 2026-10-19, Claude Opus 5.5.
# Source: NASA Science, "Sun: Facts", https://science.nasa.gov/sun/facts/
# Source+: -- the corona reaches up to 2 million degrees Celsius, "much,
# Source+: much hotter than the photosphere".
# Note: converted from degrees Celsius by adding 273.15, which changes no
# Note+: figure printed at a million (provenance-discipline, The Unit Field).

ZODIACAL_DUST_DENSITY_EXPONENT = 1.34
# Unit: falloff_exponent
# Status: measured V_SOURCED 2026-10-19 -- open full text
# Figures: 3 -- Table 1 prints 1.34, uncertainty 0.022.
# Read: Sect. 4.2 and Table 1, Kelsall et al. (1998), the arXiv PDF,
# Read+: 2026-10-19, Claude Opus 5.5.
# Source: Kelsall, Weiland, Franz, Reach, Arendt, Dwek, Freudenreich,
# Source+: Hauser, Moseley, Odegard, Silverberg and Wright (1998), "The
# Source+: COBE Diffuse Infrared Background Experiment Search for the
# Source+: Cosmic Infrared Background: II. Model of the Interplanetary Dust
# Source+: Cloud", ApJ 508, 44, https://arxiv.org/abs/astro-ph/9806250 --
# Source+: Sect. 4.2, eqs. 6 and 7: the smooth cloud's density, n0 R^-alpha
# Source+: f(zeta), with f(zeta) = exp(-beta g^gamma); Table 1, "Density and
# Source+: Geometrical Parameters of the IPD Model": alpha, the radial
# Source+: power-law exponent, 1.34.
# Note: alpha, how fast the dust thins with distance from the Sun.

ZODIACAL_DUST_BETA = 4.14
# Unit: fan_shape_parameter
# Status: measured V_SOURCED 2026-10-19 -- open full text
# Figures: 3 -- Table 1 prints 4.14, uncertainty 0.067.
# Read: as ZODIACAL_DUST_DENSITY_EXPONENT, 2026-10-19, Claude Opus 5.5.
# Source: Kelsall, Weiland, Franz, Reach, Arendt, Dwek, Freudenreich,
# Source+: Hauser, Moseley, Odegard, Silverberg and Wright (1998), "The
# Source+: COBE Diffuse Infrared Background Experiment Search for the
# Source+: Cosmic Infrared Background: II. Model of the Interplanetary Dust
# Source+: Cloud", ApJ 508, 44, https://arxiv.org/abs/astro-ph/9806250 --
# Source+: Sect. 4.2, eqs. 6 and 7, the smooth cloud; Table 1, "Density and
# Source+: Geometrical Parameters of the IPD Model": beta, the vertical shape
# Source+: parameter, 4.14.
# Note: beta, the vertical shape: how fast the dust thins above and
# Note+: below the cloud's middle plane.

ZODIACAL_DUST_GAMMA = 0.942
# Unit: fan_shape_parameter
# Status: measured V_SOURCED 2026-10-19 -- open full text
# Figures: 3 -- Table 1 prints 0.942, uncertainty 0.025.
# Read: as ZODIACAL_DUST_DENSITY_EXPONENT, 2026-10-19, Claude Opus 5.5.
# Source: Kelsall, Weiland, Franz, Reach, Arendt, Dwek, Freudenreich,
# Source+: Hauser, Moseley, Odegard, Silverberg and Wright (1998), "The
# Source+: COBE Diffuse Infrared Background Experiment Search for the
# Source+: Cosmic Infrared Background: II. Model of the Interplanetary Dust
# Source+: Cloud", ApJ 508, 44, https://arxiv.org/abs/astro-ph/9806250 --
# Source+: Sect. 4.2, eqs. 6 and 7, the smooth cloud; Table 1, "Density and
# Source+: Geometrical Parameters of the IPD Model": gamma, the vertical
# Source+: power-law exponent, 0.942.
# Note: gamma, the vertical power-law exponent.

ZODIACAL_DUST_MU = 0.189
# Unit: fan_shape_parameter
# Status: measured V_SOURCED 2026-10-19 -- open full text
# Figures: 3 -- Table 1 prints 0.189, uncertainty 0.014.
# Read: as ZODIACAL_DUST_DENSITY_EXPONENT, 2026-10-19, Claude Opus 5.5.
# Source: Kelsall, Weiland, Franz, Reach, Arendt, Dwek, Freudenreich,
# Source+: Hauser, Moseley, Odegard, Silverberg and Wright (1998), "The
# Source+: COBE Diffuse Infrared Background Experiment Search for the
# Source+: Cosmic Infrared Background: II. Model of the Interplanetary Dust
# Source+: Cloud", ApJ 508, 44, https://arxiv.org/abs/astro-ph/9806250 --
# Source+: Sect. 4.2, eqs. 6 and 7, the smooth cloud; Table 1, "Density and
# Source+: Geometrical Parameters of the IPD Model": mu, the widening
# Source+: parameter, 0.189.
# Note: mu, the widening parameter, which rounds the fan's crest.

ZODIACAL_DUST_TILT_DEG = 2.03
# Unit: deg
# Status: measured V_SOURCED 2026-10-19 -- open full text
# Figures: 3 -- Table 1 prints 2.03, uncertainty 0.017.
# Read: as ZODIACAL_DUST_DENSITY_EXPONENT, 2026-10-19, Claude Opus 5.5.
# Source: Kelsall, Weiland, Franz, Reach, Arendt, Dwek, Freudenreich,
# Source+: Hauser, Moseley, Odegard, Silverberg and Wright (1998), "The
# Source+: COBE Diffuse Infrared Background Experiment Search for the
# Source+: Cosmic Infrared Background: II. Model of the Interplanetary Dust
# Source+: Cloud", ApJ 508, 44, https://arxiv.org/abs/astro-ph/9806250 --
# Source+: Sect. 4.2, eqs. 6 and 7, the smooth cloud; Table 1, "Density and
# Source+: Geometrical Parameters of the IPD Model": i, the inclination of
# Source+: the midplane, 2.03 deg; the model is computed in heliocentric
# Source+: ecliptic coordinates (Sect. 4.2).
# Note: the tilt of the cloud's middle plane to the ecliptic.

ZODIACAL_DUST_NODE_DEG = 77.7
# Unit: deg
# Status: measured V_SOURCED 2026-10-19 -- open full text
# Figures: 3 -- Table 1 prints 77.7, uncertainty 0.6.
# Read: as ZODIACAL_DUST_DENSITY_EXPONENT, 2026-10-19, Claude Opus 5.5.
# Source: Kelsall, Weiland, Franz, Reach, Arendt, Dwek, Freudenreich,
# Source+: Hauser, Moseley, Odegard, Silverberg and Wright (1998), "The
# Source+: COBE Diffuse Infrared Background Experiment Search for the
# Source+: Cosmic Infrared Background: II. Model of the Interplanetary Dust
# Source+: Cloud", ApJ 508, 44, https://arxiv.org/abs/astro-ph/9806250 --
# Source+: Sect. 4.2, eqs. 6 and 7, the smooth cloud; Table 1, "Density and
# Source+: Geometrical Parameters of the IPD Model": Omega, the ascending
# Source+: node of the midplane, 77.7 deg.
# Note: where the cloud's middle plane crosses the ecliptic going north.
# Note+: Near the Sun the plane is warped and its node differs (87.6 deg,
# Note+: Lamy et al. 2022); the drawing follows Kelsall's fit throughout,
# Note+: because its shape parameters were fitted together.

ZODIACAL_DUST_OUTER_AU = 5.2
# Unit: au
# Status: declared 2026-10-19 -- the drawing stops where the COBE model
# Status+: stops adding up its light; the cloud itself has no edge.
# Figures: 2 -- the source prints 5.2.
# Read: Sect. 4.2, Kelsall et al. (1998), the arXiv PDF, 2026-10-19,
# Read+: Claude Opus 5.5.
# Source: Kelsall, Weiland, Franz, Reach, Arendt, Dwek, Freudenreich,
# Source+: Hauser, Moseley, Odegard, Silverberg and Wright (1998), "The
# Source+: COBE Diffuse Infrared Background Experiment Search for the
# Source+: Cosmic Infrared Background: II. Model of the Interplanetary Dust
# Source+: Cloud", ApJ 508, 44, https://arxiv.org/abs/astro-ph/9806250 --
# Source+: Sect. 4.2: "an outer radial cutoff of 5.2 AU from the Sun, which
# Source+: roughly corresponds to the orbit of Jupiter."

DUST_DEPLETION_OUTER_RADII = 19
# Unit: r_sun
# Status: measured V_SOURCED 2026-10-19 -- abstract, open
# Figures: 2 -- the source prints 19.
# Read: abstract, Lamy, Gilardy and Llebaria (2022), the arXiv listing,
# Read+: 2026-10-19, Claude Opus 5.5.
# Source: Lamy, Gilardy and Llebaria (2022), "Observations of the Solar
# Source+: F-corona from Space", Space Sci. Rev., doi
# Source+: 10.1007/s11214-022-00918-y, https://arxiv.org/abs/2202.11533 --
# Source+: abstract: "The outer border of the depletion zone where
# Source+: interplanetary dust particles start to be affected by sublimation
# Source+: appears well constrained at 19Rsun. This zone extends down to
# Source+: 5Rsun, thus defining the boundary of the dust-free zone".

DUST_FREE_ZONE_RADII = 5
# Unit: r_sun
# Status: measured V_SOURCED 2026-10-19 -- abstract, open
# Figures: 1 -- the source prints 5.
# Read: as DUST_DEPLETION_OUTER_RADII, 2026-10-19, Claude Opus 5.5.
# Source: as DUST_DEPLETION_OUTER_RADII. Parker Solar Probe's first signs
# Source+: of it: Howard, Vourlidas, Bothmer et al. (2019), "Near-Sun
# Source+: observations of an F-corona decrease and K-corona fine
# Source+: structure", Nature 576, 232-236,
# Source+: https://www.nature.com/articles/s41586-019-1807-x -- abstract:
# Source+: the F-corona's intensity falls at short elongations,
# Source+: "suggestive of the long-sought dust-free zone".

ZODIACAL_DUST_JFC_LOW_PERCENT = 85
# Unit: percent
# Status: measured V_SOURCED 2026-10-19 -- abstract, open
# Figures: 2 -- the source prints 85-95%.
# Read: abstract, Nesvorny, Jenniskens, Levison, Bottke and Vokrouhlicky
# Read+: (2010), the arXiv listing, 2026-10-19, Claude Opus 5.5.
# Source: Nesvorny, Jenniskens, Levison, Bottke and Vokrouhlicky (2010),
# Source+: "Cometary Origin of the Zodiacal Cloud and Carbonaceous
# Source+: Micrometeorites", ApJ 713, 816, https://arxiv.org/abs/0909.4322 --
# Source+: abstract: "We find that 85-95% of the observed mid-infrared
# Source+: emission is produced by particles from the Jupiter-family comets
# Source+: (JFCs) and <10% by dust from long period comets. Asteroidal dust
# Source+: is found to be present at <10%."

ZODIACAL_DUST_JFC_HIGH_PERCENT = 95
# Unit: percent
# Status: measured V_SOURCED 2026-10-19 -- abstract, open
# Figures: 2 -- the source prints 85-95%.
# Read: as ZODIACAL_DUST_JFC_LOW_PERCENT, 2026-10-19, Claude Opus 5.5.
# Source: as ZODIACAL_DUST_JFC_LOW_PERCENT.

ZODIACAL_DUST_ASTEROID_MAX_PERCENT = 10
# Unit: percent
# Status: measured V_SOURCED 2026-10-19 -- abstract, open
# Figures: 1 -- the source prints <10%; the zero does not count.
# Read: as ZODIACAL_DUST_JFC_LOW_PERCENT, 2026-10-19, Claude Opus 5.5.
# Source: as ZODIACAL_DUST_JFC_LOW_PERCENT.
# Note: an upper limit: the asteroids' share is less than this.

# ============================================================
# THE MAIN ASTEROID BELT
# L-443, Tony's ruling of 2026-10-28 (form B): JPL's edges for the class,
# and the belt's spread measured from JPL's own orbits; the drawn cloud
# is dots placed at random inside that spread, stored once. JPL's answer
# is kept unchanged in
# documentation/worksheets/main_belt_jpl_mba_h13_20261028.json, and
# main_belt_sampler.py measures the three tables from it; no number is
# typed there. test_drawings_export.py fails if the tables are not the
# kept answer's.
# ============================================================

MAIN_BELT_A_INNER_AU = 2.0
# Unit: au
# Status: measured V_SOURCED 2026-10-28 -- open page
# Figures: 2 -- the page prints 2.0.
# Read: "SBDB Filter Parameters", version 1.0 (2021 August), the MBA
# Read+: row, 2026-10-28, Claude Opus 5.5.
# Source: JPL Solar System Dynamics, "SBDB Filter Parameters", version
# Source+: 1.0 (2021 August), orbit class MBA, Main-belt Asteroid:
# Source+: "Asteroids with orbital elements constrained by (2.0 au < a <
# Source+: 3.2 au; q > 1.666 au)". https://ssd-api.jpl.nasa.gov/doc/sbdb_filter.html
# Note: a limit on the semi-major axis, the orbit's size, not on distance
# Note+: from the Sun; the drawing's ends are the distance table's.

MAIN_BELT_A_OUTER_AU = 3.2
# Unit: au
# Status: measured V_SOURCED 2026-10-28 -- open page
# Figures: 2 -- the page prints 3.2.
# Read: as MAIN_BELT_A_INNER_AU, 2026-10-28, Claude Opus 5.5.
# Source: as MAIN_BELT_A_INNER_AU.

MAIN_BELT_Q_MIN_AU = 1.666
# Unit: au
# Status: measured V_SOURCED 2026-10-28 -- open page
# Figures: 4 -- the page prints 1.666.
# Read: as MAIN_BELT_A_INNER_AU, 2026-10-28, Claude Opus 5.5.
# Source: as MAIN_BELT_A_INNER_AU.
# Note: the limit on the perihelion, an orbit's nearest point to the Sun.

MAIN_BELT_SAMPLE_H_MAX = 13
# Unit: mag
# Status: declared 2026-10-28 -- which asteroids the spread is measured
# Status+: from: the brightest, roughly the larger ones, enough to keep
# Status+: the cloud near the size the orrery drew before.
# Figures: exact -- a choice, not a measurement.
# Declared: Tony's go-ahead of 2026-10-28 on the 5,429 brightest (L-443).

MAIN_BELT_SAMPLE_ORBITS = 5429
# Unit: count
# Status: measured V_FETCHED 2026-10-28 -- JPL's own answer, kept
# Figures: exact -- a count JPL returned.
# Source: JPL Solar System Dynamics, SBDB Query API, version 1.0, asked
# Source+: 2026-10-28 for every asteroid of orbit class MBA (Main-belt
# Source+: Asteroid) with absolute magnitude H 13 or brighter: 5,429
# Source+: orbits (heliocentric elements a, e, i, om, w, ma at their
# Source+: epochs). https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html
# Note: JPL's "count" field in the kept answer; the count changes as
# Note+: JPL adds asteroids, and this row holds the answer of that date.

MAIN_BELT_JPL_COUNT = 1394455
# Unit: count
# Status: measured V_FETCHED 2026-10-28 -- JPL's own answer, kept
# Figures: exact -- a count JPL returned.
# Source: JPL Solar System Dynamics, SBDB Query API, version 1.0, asked
# Source+: 2026-10-28 for every asteroid of orbit class MBA, of any
# Source+: brightness: 1,394,455. https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html
# Note: as MAIN_BELT_SAMPLE_ORBITS, a count of that date.

MAIN_BELT_DISTANCE_PERCENTILES_AU = {
    '0': 1.668,
    '1': 1.926,
    '2': 2.015,
    '3': 2.076,
    '4': 2.127,
    '5': 2.169,
    '10': 2.319,
    '15': 2.431,
    '20': 2.527,
    '25': 2.613,
    '30': 2.684,
    '35': 2.744,
    '40': 2.799,
    '45': 2.849,
    '50': 2.895,
    '55': 2.941,
    '60': 2.991,
    '65': 3.043,
    '70': 3.097,
    '75': 3.154,
    '80': 3.217,
    '85': 3.294,
    '90': 3.395,
    '95': 3.544,
    '96': 3.583,
    '97': 3.626,
    '98': 3.679,
    '99': 3.761,
    '100': 4.263,
}
# Unit: au
# Status: measured V_FETCHED 2026-10-28 -- worked out from JPL's own
# Status+: answer, kept
# Figures: 3 -- capped by the sample, not by JPL's digits: measured
# Figures+: again from the 2,038 brightest of these orbits (H 12 or
# Figures+: brighter), the entries move by up to 0.031 AU, median 0.015
# Figures+: (2026-10-28), so the hundredths are the last place the
# Figures+: sample supports; every entry lies between 1 and 10 AU, so 3
# Figures+: figures is that place throughout. Stored as measure() rounds
# Figures+: them, to 0.001 AU; the export and the hover report 3.
# Source: JPL Solar System Dynamics, SBDB Query API, version 1.0, asked
# Source+: 2026-10-28 for every asteroid of orbit class MBA (Main-belt
# Source+: Asteroid) with absolute magnitude H 13 or brighter: 5,429
# Source+: orbits (heliocentric elements a, e, i, om, w, ma at their
# Source+: epochs). https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html
# Note: the distance from the Sun at each percentile, keyed by the percentile,
# Note+: of every orbit followed through one whole turn, 720 points evenly in
# Note+: time, all orbits pooled: where these asteroids spend their time, on no
# Note+: particular date. Every 5th percentile, and every one in the first and
# Note+: last five.
# Note+: The 0th is the nearest perihelion among the orbits and the 100th the
# Note+: farthest aphelion, exactly: the drawing's two ends.

MAIN_BELT_LATITUDE_PERCENTILES_DEG = {
    '0': 0.00,
    '1': 0.08,
    '2': 0.16,
    '3': 0.23,
    '4': 0.31,
    '5': 0.39,
    '10': 0.80,
    '15': 1.21,
    '20': 1.65,
    '25': 2.12,
    '30': 2.61,
    '35': 3.17,
    '40': 3.83,
    '45': 4.54,
    '50': 5.27,
    '55': 6.06,
    '60': 6.91,
    '65': 7.79,
    '70': 8.66,
    '75': 9.55,
    '80': 10.53,
    '85': 11.72,
    '90': 13.30,
    '95': 15.72,
    '96': 16.61,
    '97': 17.84,
    '98': 19.85,
    '99': 22.54,
    '100': 41.44,
}
# Unit: deg
# Status: measured V_FETCHED 2026-10-28 -- worked out from JPL's own
# Status+: answer, kept
# Figures: 2 -- capped by the sample: measured again from the 2,038
# Figures+: brightest (H 12 or brighter), the entries move by up to 0.18
# Figures+: deg, median 0.05 (2026-10-28), so the tenths are the last place
# Figures+: the sample supports; 2 figures keeps that place from 1 to 10
# Figures+: deg and is coarser above. The entries under 1 deg keep a finer
# Figures+: place than the sample supports, which moves no dot. Stored as
# Figures+: measure() rounds them, to 0.01 deg.
# Source: JPL Solar System Dynamics, SBDB Query API, version 1.0, asked
# Source+: 2026-10-28 for every asteroid of orbit class MBA (Main-belt
# Source+: Asteroid) with absolute magnitude H 13 or brighter: 5,429
# Source+: orbits (heliocentric elements a, e, i, om, w, ma at their
# Source+: epochs). https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html
# Note: the angle above or below the ecliptic, either side, at each
# Note+: percentile, measured as MAIN_BELT_DISTANCE_PERCENTILES_AU is.
# Note+: The 100th is the largest inclination among the orbits, exactly.

MAIN_BELT_HEIGHT_PERCENTILES_AU = {
    '0': 0.000,
    '1': 0.004,
    '2': 0.008,
    '3': 0.012,
    '4': 0.015,
    '5': 0.019,
    '10': 0.040,
    '15': 0.060,
    '20': 0.081,
    '25': 0.104,
    '30': 0.127,
    '35': 0.153,
    '40': 0.183,
    '45': 0.218,
    '50': 0.256,
    '55': 0.298,
    '60': 0.343,
    '65': 0.389,
    '70': 0.435,
    '75': 0.481,
    '80': 0.529,
    '85': 0.586,
    '90': 0.667,
    '95': 0.825,
    '96': 0.874,
    '97': 0.937,
    '98': 1.024,
    '99': 1.153,
    '100': 2.766,
}
# Unit: au
# Status: measured V_FETCHED 2026-10-28 -- worked out from JPL's own
# Status+: answer, kept
# Figures: 2 -- capped by the sample: measured again from the 2,038
# Figures+: brightest (H 12 or brighter), the entries move by up to
# Figures+: 0.014 AU, median 0.005 (2026-10-28), so the hundredths are the
# Figures+: last place the sample supports; 2 figures keeps that place for
# Figures+: the entries the hover prints (the 50th and 90th) and is coarser
# Figures+: from 1 AU up. The entries under 0.1 AU, at the ecliptic, keep
# Figures+: a finer place than the sample supports, which moves no dot.
# Figures+: Stored as measure() rounds them, to 0.001 AU.
# Source: JPL Solar System Dynamics, SBDB Query API, version 1.0, asked
# Source+: 2026-10-28 for every asteroid of orbit class MBA (Main-belt
# Source+: Asteroid) with absolute magnitude H 13 or brighter: 5,429
# Source+: orbits (heliocentric elements a, e, i, om, w, ma at their
# Source+: epochs). https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html
# Note: the distance above or below the ecliptic, either side, at each
# Note+: percentile, measured as MAIN_BELT_DISTANCE_PERCENTILES_AU is. The
# Note+: drawing does not place dots by it; the check holds the drawn dots'
# Note+: heights to it, and the hover prints its 50th and 90th.

# ============================================================
# HELIOSPHERE BOUNDARIES (in AU)
# ============================================================

TERMINATION_SHOCK_AU = 94.01
# Unit: au
# Status: measured V_SOURCED 2026-10-04 -- abstract, open
# Figures: 4 -- the source prints 94.01.
# Read: abstract, Stone et al. (2005), at NASA ADS, 2026-10-04, Claude
# Read+: Opus 5.5. Re-read 2026-10-21, Claude Opus 5.5, at Caltech's
# Read+: record of the paper, the address below: the same title, authors
# Read+: and abstract sentence. Gemini 4 (medium) quoted the same sentence
# Read+: at PubMed (worksheet_gemini4_medium_l456_sun_20261020.md, S15), which refused this
# Read+: session.
# Source: Stone, E. C., Cummings, A. C., McDonald, F. B., Heikkila, B. C.,
# Source+: Lal, N. and Webber, W. R. (2005), "Voyager 1 explores the
# Source+: termination shock region and the heliosheath beyond", Science
# Source+: 309, 2017-2020, doi:10.1126/science.1117684,
# Source+: https://authors.library.caltech.edu/records/rb184-jnt10 --
# Source+: abstract: Voyager 1 crossed the termination shock on 16 December
# Source+: 2004 at 94.01 AU.
# Access: abstract, open,
# Access+: https://ui.adsabs.harvard.edu/abs/2005Sci...309.2017S/abstract
# Access+: (2026-10-04).
# Note: one spacecraft's crossing of a surface that is not round; it is
# Note+: drawn as a sphere at that distance. Voyager 2 crossed nearer the
# Note+: Sun, which is why the shape is called asymmetric.
# Corrected: 2026-10-04 (L-371) -- was 94, two figures where the source
# Corrected+: prints four.
# Cross-check retired: 2026-10-04 -- the Claude and GPT legs of 2026-08-02
# Cross-check retired+: checked the value 94; a check of the old value is
# Cross-check retired+: not a check of the new one.

VOYAGER2_TERMINATION_SHOCK_AU = 83.6
# Unit: au
# Status: measured V_SOURCED 2026-10-18 -- open page
# Figures: 3 -- the source prints "about 83.6 AU".
# Read: Li, Wang and Richardson (2008), the abstract and secs. 1 and 3,
# Read+: 2026-10-18, Claude Opus 5.5.
# Source: Li, H., Wang, C. and Richardson, J. D. (2008), "Properties of
# Source+: the termination shock observed by Voyager 2", GRL 35:L19107 --
# Source+: abstract: in August 2007, Voyager 2 reached the termination
# Source+: shock and entered the heliosheath at a distance of about 83.6 AU.
# Source+: https://www.spaceweather.ac.cn/~hli/papers/Li%20et%20al%202008%20GRL%20Properties%20of%20the%20termination%20shock%20observed%20by%20Voyager%202.pdf
# Also: NASA Scientific Visualization Studio, "Voyager 2 Proves Solar
# Also+: System is Squashed" (23 January 2008) -- 84 AU, whole AU.
# Also+: https://svs.gsfc.nasa.gov/20132. Stone et al. (2008), "An
# Also+: asymmetric solar wind termination shock", Nature 454:71, abstract
# Also+: -- 83.7 au; the paper is not open. The shock moved, and Voyager 2
# Also+: crossed it more than once.
# Corrected: 2026-10-18 (L-411) -- was 84 from NASA SVS 20132, two
# Corrected+: figures. Li et al. is the same paper and crossing as
# Corrected+: VOYAGER2_TS_UPSTREAM_SPEED_KM_S and its downstream row
# Corrected+: (Tony, 2026-10-18).
# Note: the hovers typed 84 with no row, and their comments credited it
# Note+: to Stone et al. (2005), which is Voyager 1's crossing only (L-411).

TERMINATION_SHOCK_RANGE_LOW_AU = 80
# Unit: au
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 1 -- the source prints "80 AU and 100 AU" and "80-100 AU".
# Read: secs. V.A and V.D.2, Treumann and Jaroschek, arXiv HTML,
# Read+: 2026-10-17, Claude Opus 5.5.
# Source: Treumann, R. A. and Jaroschek, C. H., "The Heliospheric
# Source+: Termination Shock", arXiv:0807.4170 -- sec. V.A: depending on
# Source+: the heliocentric distance of the termination shock between 80 AU
# Source+: and 100 AU; sec. V.D.2: the location of the termination shock
# Source+: at 80-100 AU. https://arxiv.org/abs/0807.4170
# Note: the low end of that stated range. The hovers typed "about 75 to
# Note+: 100 AU" with no source; 75 AU is where Voyager 2 entered the
# Note+: shock's foreshock (Richardson et al. 2022, Space Sci. Rev. 218:35,
# Note+: sec. 3), not an edge of the range (L-411).
# Access: open, https://arxiv.org/html/0807.4170v1 (2026-10-17).

TERMINATION_SHOCK_RANGE_HIGH_AU = 100
# Unit: au
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 1 -- the source prints "80 AU and 100 AU" and "80-100 AU".
# Read: as TERMINATION_SHOCK_RANGE_LOW_AU, 2026-10-17, Claude Opus 5.5.
# Source: as TERMINATION_SHOCK_RANGE_LOW_AU.
# Note: the high end of that stated range.
# Access: as TERMINATION_SHOCK_RANGE_LOW_AU.

VOYAGER2_TS_UPSTREAM_SPEED_KM_S = 321.01
# Unit: km_s
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 2 -- uncertainty 2.84; the source prints 321.01, and that
# Figures+: uncertainty reports to tens (the Report test).
# Read: Table 1, Li, Wang and Richardson (2008), the authors' copy,
# Read+: 2026-10-17, Claude Opus 5.5.
# Source: Li, H., Wang, C. and Richardson, J. D. (2008), "Properties of
# Source+: the termination shock observed by Voyager 2", GRL 35:L19107 --
# Source+: Table 1, shock 1: the solar wind's radial speed averaged 321.01
# Source+: +/- 2.84 km/s upstream and 184.67 +/- 23.38 km/s downstream.
# Source+: https://www.spaceweather.ac.cn/~hli/papers/Li%20et%20al%202008%20GRL%20Properties%20of%20the%20termination%20shock%20observed%20by%20Voyager%202.pdf
# Note: Voyager 2's first crossing, 30 August 2007; the +/- is the
# Note+: table's standard deviation over the interval it averages.
# Access: the authors' copy, open (2026-10-17).

VOYAGER2_TS_DOWNSTREAM_SPEED_KM_S = 184.67
# Unit: km_s
# Status: measured V_SOURCED 2026-10-17 -- open full text
# Figures: 1 -- uncertainty 23.38; the source prints 184.67, and that
# Figures+: uncertainty reports to hundreds (the Report test).
# Read: as VOYAGER2_TS_UPSTREAM_SPEED_KM_S, 2026-10-17, Claude Opus 5.5.
# Source: as VOYAGER2_TS_UPSTREAM_SPEED_KM_S.
# Note: the hovers typed "~100 to 200 km/s" and the website "a few
# Note+: hundred kilometers a second", neither with a source (L-411).
# Access: as VOYAGER2_TS_UPSTREAM_SPEED_KM_S.

HELIOPAUSE_AU = 121
# Unit: au
# Status: measured V_SOURCED 2026-10-04 -- open full text
# Figures: 3 -- the source prints 121.
# Read: p. 1489, second column, Gurnett et al. (2013), the authors' copy at
# Read+: space.physics.uiowa.edu, 2026-10-04, Claude Opus 5.5. Re-read at
# Read+: the address below, 2026-10-21, Claude Opus 5.5: the same title,
# Read+: authors and two sentences on p. 1489. Gemini 4 (medium) quoted
# Read+: them there too (worksheet_gemini4_medium_l456_sun_20261020.md, S4).
# Source: Gurnett, D. A., Kurth, W. S., Burlaga, L. F. and Ness, N. F.
# Source+: (2013), "In situ observations of interstellar plasma with
# Source+: Voyager 1", Science 341, 1489-1492, doi:10.1126/science.1241681,
# Source+: https://space.physics.uiowa.edu/~dag/publications/2013_InSituObservationsOfInterstellarPlasmaWaveVoyager1_SCIENCE.pdf
# Source+: -- p. 1489: the first sign of the heliopause came on 28 July 2012,
# Source+: at 121 AU; the last of five crossings was on 25 August 2012.
# Access: open full text, the address on the Source line (2026-10-21).
# Access+: The address this line held until then,
# Access+: .../2013_InSituObservationsOfInterstellarPlasmaWaveVoyager_Science.pdf,
# Access+: differs from it in two places and was not re-opened.
# Note: one spacecraft's crossing of a surface that is not round; it is
# Note+: drawn as a sphere at that distance. The paper gives no distance
# Note+: for 25 August. The 121.6 AU this file's comment attributed to it
# Note+: until 2026-10-04 is not in it.
# Note+: Stored in AU, the unit its source gives (L-386); HELIOPAUSE_RADII
# Note+: below is the same distance in solar radii, computed.
# Cross-check retired: 2026-10-04 -- the Claude and GPT legs of 2026-08-02,
# Cross-check retired+: on HELIOPAUSE_RADII, certified 26148 from 121.6 AU; a
# Cross-check retired+: check of the old value is not a check of the new one.

HELIOPAUSE_RADII = HELIOPAUSE_AU * KM_PER_AU / SUN_RADIUS_KM
# Unit: r_sun
# Conversion: of HELIOPAUSE_AU -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as that
# Conversion+: row's "in" (provenance-discipline 2.22, Rule 3; L-386).
# Note: kept under its old name for the code that reads it. Until
# Note+: 2026-10-04 it was its own row, typed 26148 from 121.6 AU.

# Oort cloud and gravitational influence (in AU)
# --- the two edges of the Oort cloud, each a range (L-371, 2026-10-04) ---
# NASA gives both edges as ranges. Each range is two rows; the drawn edge
# is an expression over them with its reason on the row, and a display
# prints the range from the rows (provenance-discipline, When the Source
# Gives a Range). Tony's ruling of 2026-10-03: draw one end of each range
# and say so.

OORT_CLOUD_INNER_EDGE_LOW_AU = 2000
# Unit: au
# Status: measured V_SOURCED 2026-10-04 -- open page
# Figures: 1 -- the source prints "2,000" as the low end of a range it
# Figures+: states to thousands; the trailing zeros are placeholders
# Figures+: (Rule 2).
# Read: "Oort Cloud Facts", NASA Science, the paragraph on the inner and
# Read+: outer edges, 2026-10-04, Claude Opus 5.5. Re-read under "Scale and
# Read+: Distance", 2026-10-21, Claude Opus 5.5; Gemini 4 (medium) quoted the
# Read+: same sentence (worksheet_gemini4_medium_l456_sun_20261020.md, S13).
# Source: NASA Science, "Oort Cloud Facts",
# Source+: https://science.nasa.gov/solar-system/oort-cloud/facts/ -- the
# Source+: inner edge of the Oort cloud is thought to lie between 2,000 and
# Source+: 5,000 AU from the Sun.
# Access: open, https://science.nasa.gov/solar-system/oort-cloud/facts
# Access+: (2026-10-04).

OORT_CLOUD_INNER_EDGE_HIGH_AU = 5000
# Unit: au
# Status: measured V_SOURCED 2026-10-04 -- open page
# Figures: 1 -- the source prints "5,000", the high end of the same range.
# Read: as OORT_CLOUD_INNER_EDGE_LOW_AU, 2026-10-04, Claude Opus 5.5.
# Source: as OORT_CLOUD_INNER_EDGE_LOW_AU.
# Access: as OORT_CLOUD_INNER_EDGE_LOW_AU.

INNER_LIMIT_OORT_CLOUD_AU = OORT_CLOUD_INNER_EDGE_LOW_AU
# Derived: the low end of the inner edge's range = 2000
# Unit: au
# Status: declared 2026-10-04 -- the low end of the range held in the two
# Status+: rows above, L-371
# Figures: exact -- prints 1, the digits of the value its rule gives
# Figures+: (2000); declared construction: equal to
# Figures+: OORT_CLOUD_INNER_EDGE_LOW_AU
# Declared: the inner edge is drawn at the near end of its range, and the
# Declared+: outer edge at the far end, so the cloud is drawn at the widest
# Declared+: reach its sources allow. The pick is ours (Tony, 2026-10-03,
# Declared+: ruling A); the hover says the range and the end drawn.
# Corrected: 2026-10-04 (L-371) -- was typed 2000, citing Hills (1981) and
# Corrected+: Oort (1950), which do not print it (Hills' abstract read
# Corrected+: 2026-10-02).

INNER_OORT_CLOUD_AU = 20000
# Unit: au
# Status: measured V_SOURCED 2026-10-04 -- open full text
# Figures: 1 -- the source prints "20 000" as a bound, to tens of thousands.
# Read: sec. 2.2, Portegies Zwart et al. (2021), arXiv:2105.12816v2,
# Read+: 2026-10-04, Claude Opus 5.5. Re-read in A&A's own full text, free
# Read+: to read, where the DOI resolves, 2026-10-21, Claude Opus 5.5: the
# Read+: same sentence, "(<~20 000 au)". Gemini 4 (medium) quoted it from
# Read+: arXiv (worksheet_gemini4_medium_l456_sun_20261020.md, S14).
# Source: Portegies Zwart, S., Torres, S., Cai, M. X. and Brown, A. G. A.
# Source+: (2021), "Oort cloud Ecology II: the chronology of the formation
# Source+: of the Oort cloud", A&A 652, A144,
# Source+: https://doi.org/10.1051/0004-6361/202040096
# Source+: -- sec. 2.2: the Hills cloud lies between the outer edge of the
# Source+: parking zone and the inner edge of the Oort cloud, at about
# Source+: 20,000 au or less.
# Access: open full text, https://arxiv.org/html/2105.12816v2 (2026-10-04).
# Note: the boundary between the inner (Hills) cloud and the outer cloud,
# Note+: and an uncertain one: the paper says what defines the transition
# Note+: remains unclear (sec. 2.3).
# Note+: Since 2026-10-10 (L-421) it is also the far end of the band
# Note+: where the inner cloud's disk gives way to the round outer cloud;
# Note+: INNER_OORT_DISK_OUTER_AU is the band's near end.
# Corrected: 2026-10-04 (L-371) -- cited Hills (1981), which does not
# Corrected+: print it.

OORT_CLOUD_OUTER_EDGE_LOW_AU = 10000
# Unit: au
# Status: measured V_SOURCED 2026-10-04 -- open page
# Figures: 1 -- the source prints "10,000", the low end of a range it
# Figures+: states to tens of thousands.
# Read: as OORT_CLOUD_INNER_EDGE_LOW_AU, 2026-10-04, Claude Opus 5.5.
# Source: NASA Science, "Oort Cloud Facts",
# Source+: https://science.nasa.gov/solar-system/oort-cloud/facts/ -- the
# Source+: outer edge of the Oort cloud is thought to lie between 10,000 and
# Source+: 100,000 AU from the Sun.
# Access: as OORT_CLOUD_INNER_EDGE_LOW_AU.

OORT_CLOUD_OUTER_EDGE_HIGH_AU = 100000
# Unit: au
# Status: measured V_SOURCED 2026-10-04 -- open page
# Figures: 1 -- the source prints "100,000", the high end of the same range.
# Read: as OORT_CLOUD_INNER_EDGE_LOW_AU, 2026-10-04, Claude Opus 5.5.
# Source: as OORT_CLOUD_OUTER_EDGE_LOW_AU.
# Access: as OORT_CLOUD_INNER_EDGE_LOW_AU.

OUTER_OORT_CLOUD_AU = OORT_CLOUD_OUTER_EDGE_HIGH_AU
# Derived: the high end of the outer edge's range = 100000
# Unit: au
# Status: declared 2026-10-04 -- the high end of the range held in the two
# Status+: rows above, L-371
# Figures: exact -- prints 1, the digits of the value its rule gives
# Figures+: (100000); declared construction: equal to
# Figures+: OORT_CLOUD_OUTER_EDGE_HIGH_AU
# Declared: the far end of the range, for the reason on
# Declared+: INNER_LIMIT_OORT_CLOUD_AU: the cloud is drawn at the widest
# Declared+: reach its sources allow (Tony, 2026-10-03, ruling A).
# Corrected: 2026-10-04 (L-371) -- was typed 100000, citing Oort (1950)
# Corrected+: and Weissman (1996); Oort (1950) does not print it.

# --- the inner Oort cloud, a tilted disk (L-421, 2026-10-10) ---
# Nesvorny et al. (2025) find the inner Oort cloud a slightly warped disk
# tilted about 30 degrees to the ecliptic, nearly upright to the galaxy's
# plane, with two spiral arms. The Hills cloud is drawn as dots along
# orbits following the paper's Fig. 3 (hills_cloud_sampler.py), so the
# tilt and the arms come out of the orbits. Tony's rulings of 2026-10-09
# and 2026-10-10: the inner cloud gives way to the round outer cloud
# across a band from INNER_OORT_DISK_OUTER_AU to INNER_OORT_CLOUD_AU;
# "follow the paper. Draw following figure 3 and describe following the
# text. And cite everything."

INNER_OORT_DISK_OUTER_AU = 10000
# Unit: au
# Status: measured V_SOURCED 2026-10-10 -- open full text
# Figures: 1 -- the source prints "10,000" as the outer end of a range it
# Figures+: states to thousands; the trailing zeros are placeholders
# Figures+: (Rule 2).
# Read: sec. 1, p. 2 (two sentences), of the document named in the Source
# Read+: line, 2026-10-10, Claude Opus 5.5
# Source: Nesvorny, D., Dones, L., Vokrouhlicky, D., Levison, H. F.,
# Source+: Beauge, C., Faherty, J., Emmart, C. and Parker, J. P. (2025),
# Source+: "A Spiral Structure in the Inner Oort Cloud", arXiv:2502.11252v1,
# Source+: https://arxiv.org/pdf/2502.11252v1 -- sec. 1, p. 2: simulations
# Source+: form the inner Oort cloud at
# Source+: 1,000 < r < 10,000 au; and the new long-period comets' nearly
# Source+: isotropic inclinations suggest the outer Oort cloud at
# Source+: r > 10,000 au is roughly spherical.
# Access: open full text, https://arxiv.org/pdf/2502.11252v1 (2026-10-10).
# Note: where the inner cloud's disk gives way to the round outer cloud:
# Note+: the near end of the band whose far end is INNER_OORT_CLOUD_AU.
# Note+: Not the same quantity as OORT_CLOUD_OUTER_EDGE_LOW_AU, NASA's low
# Note+: end of the whole cloud's outer edge, which happens to print the
# Note+: same number; each keeps its own source (One Value, One Home).

HILLS_CLOUD_TILT_DEG = 30
# Unit: deg
# Status: measured V_SOURCED 2026-10-10 -- open full text
# Figures: 1 -- the source prints "i ~ 30", an approximate figure to tens
# Figures+: of degrees; the trailing zero is a placeholder (Rule 2).
# Read: sec. 1, p. 3, of the document named in the Source line,
# Read+: 2026-10-10, Claude Opus 5.5
# Source: Nesvorny, D., Dones, L., Vokrouhlicky, D., Levison, H. F.,
# Source+: Beauge, C., Faherty, J., Emmart, C. and Parker, J. P. (2025),
# Source+: "A Spiral Structure in the Inner Oort Cloud", arXiv:2502.11252v1,
# Source+: https://arxiv.org/pdf/2502.11252v1 -- sec. 1, p. 3: the inner
# Source+: Oort cloud is a slightly warped disk,
# Source+: roughly 15,000 au across, inclined i ~ 30 deg to the ecliptic
# Source+: (nearly polar in the Galactic reference system).
# Access: open full text, https://arxiv.org/pdf/2502.11252v1 (2026-10-10).
# Note: printed by the hover as "about 30 degrees". The drawing's tilt is
# Note+: not set to it; it comes out of the orbits, and
# Note+: hills_cloud_sampler.py prints it (Tony, 2026-10-09: "consistent
# Note+: with 'about' 30 degrees").

ECLIPTIC_NODE_GALACTIC_LON_DEG = 186
# Unit: deg
# Status: measured V_SOURCED 2026-10-10 -- open full text
# Figures: 3 -- the source prints "l = 186", to whole degrees.
# Read: the caption of Fig. 3, p. 19, and sec. 2, p. 5, of the document
# Read+: named in the Source line, 2026-10-10, Claude Opus 5.5
# Source: Nesvorny, D., Dones, L., Vokrouhlicky, D., Levison, H. F.,
# Source+: Beauge, C., Faherty, J., Emmart, C. and Parker, J. P. (2025),
# Source+: "A Spiral Structure in the Inner Oort Cloud", arXiv:2502.11252v1
# Source+: -- Fig. 3 caption, p. 19: the ascending node of the ecliptic is
# Source+: at the Galactic longitude l = 186 deg; sec. 2, p. 5, the same,
# Source+: "near" l = 186 deg.
# Access: open full text, https://arxiv.org/pdf/2502.11252v1 (2026-10-10).
# Note: turns the paper's galactic longitudes into the frame
# Note+: pole_frames.create_pole_transformation_matrix builds about the
# Note+: galactic pole, whose x axis is the line of the two planes' nodes.
# Note+: Checked by hills_cloud_sampler.py: with this row, Sgr A* (the rows
# Note+: SGR_A_STAR_RA_ICRS_ARCSEC and _DEC_) falls within a degree of
# Note+: galactic longitude 0, where the frame puts the galaxy's centre.

HILLS_CLOUD_PERI_ARG_BAND1_LOW_DEG = 70
# Unit: deg
# Status: measured V_SOURCED 2026-10-10 -- open full text
# Figures: 1 -- the source prints "70-180", to tens of degrees; the
# Figures+: trailing zero is a placeholder (Rule 2).
# Read: the caption of Fig. 2, p. 18, of the document named in the Source
# Read+: line, 2026-10-10, Claude Opus 5.5
# Source: Nesvorny, D., Dones, L., Vokrouhlicky, D., Levison, H. F.,
# Source+: Beauge, C., Faherty, J., Emmart, C. and Parker, J. P. (2025),
# Source+: "A Spiral Structure in the Inner Oort Cloud", arXiv:2502.11252v1
# Source+: -- Fig. 2 caption, p. 18: most orbits in the inner Oort cloud
# Source+: are expected to have omega_G = 70-180 deg or omega_G = 250-360
# Source+: deg; these two broad concentrations appear as two spiral arms.
# Access: open full text, https://arxiv.org/pdf/2502.11252v1 (2026-10-10).
# Note: omega_G is the argument of perihelion in the galactic frame. The
# Note+: two bands are the two arms; the sampler draws half its orbits in
# Note+: each.

HILLS_CLOUD_PERI_ARG_BAND1_HIGH_DEG = 180
# Unit: deg
# Status: measured V_SOURCED 2026-10-10 -- open full text
# Figures: 2 -- the source prints "180" in a range stated to tens.
# Read: as HILLS_CLOUD_PERI_ARG_BAND1_LOW_DEG, 2026-10-10, Claude Opus 5.5.
# Source: as HILLS_CLOUD_PERI_ARG_BAND1_LOW_DEG.
# Access: open full text, https://arxiv.org/pdf/2502.11252v1 (2026-10-10).

HILLS_CLOUD_PERI_ARG_BAND2_LOW_DEG = 250
# Unit: deg
# Status: measured V_SOURCED 2026-10-10 -- open full text
# Figures: 2 -- the source prints "250" in a range stated to tens.
# Read: as HILLS_CLOUD_PERI_ARG_BAND1_LOW_DEG, 2026-10-10, Claude Opus 5.5.
# Source: as HILLS_CLOUD_PERI_ARG_BAND1_LOW_DEG.
# Access: open full text, https://arxiv.org/pdf/2502.11252v1 (2026-10-10).

HILLS_CLOUD_PERI_ARG_BAND2_HIGH_DEG = 360
# Unit: deg
# Status: measured V_SOURCED 2026-10-10 -- open full text
# Figures: 2 -- the source prints "360" in a range stated to tens.
# Read: as HILLS_CLOUD_PERI_ARG_BAND1_LOW_DEG, 2026-10-10, Claude Opus 5.5.
# Source: as HILLS_CLOUD_PERI_ARG_BAND1_LOW_DEG.
# Access: open full text, https://arxiv.org/pdf/2502.11252v1 (2026-10-10).

HILLS_CLOUD_NODE_LOW_DEG = 120
# Unit: deg
# Status: measured V_SOURCED 2026-10-10 -- open full text
# Figures: 2 -- the source prints "120-180", to tens of degrees.
# Read: the caption of Fig. 3, p. 19, of the document named in the Source
# Read+: line, 2026-10-10, Claude Opus 5.5
# Source: Nesvorny, D., Dones, L., Vokrouhlicky, D., Levison, H. F.,
# Source+: Beauge, C., Faherty, J., Emmart, C. and Parker, J. P. (2025),
# Source+: "A Spiral Structure in the Inner Oort Cloud", arXiv:2502.11252v1
# Source+: -- Fig. 3 caption, p. 19: bodies in the inner Oort cloud are
# Source+: expected to have nearly polar orbits in the Galactic frame
# Source+: (i_G = 75-90 deg) and orbital planes only slightly rotated away
# Source+: from the ecliptic (Omega_G = 120-180 deg).
# Access: open full text, https://arxiv.org/pdf/2502.11252v1 (2026-10-10).
# Note: the caption's words for where Fig. 3's dots gather. Not drawn
# Note+: from: the drawing follows the figure itself (HILLS_CLOUD_PLANES_READ),
# Note+: and hills_cloud_sampler.py checks the reading against these four
# Note+: rows, so a misread figure shows.

HILLS_CLOUD_NODE_HIGH_DEG = 180
# Unit: deg
# Status: measured V_SOURCED 2026-10-10 -- open full text
# Figures: 2 -- the source prints "180" in a range stated to tens.
# Read: as HILLS_CLOUD_NODE_LOW_DEG, 2026-10-10, Claude Opus 5.5.
# Source: as HILLS_CLOUD_NODE_LOW_DEG.
# Access: open full text, https://arxiv.org/pdf/2502.11252v1 (2026-10-10).

HILLS_CLOUD_INCL_GAL_LOW_DEG = 75
# Unit: deg
# Status: measured V_SOURCED 2026-10-10 -- open full text
# Figures: 2 -- the source prints "75-90", to whole degrees.
# Read: as HILLS_CLOUD_NODE_LOW_DEG, 2026-10-10, Claude Opus 5.5.
# Source: as HILLS_CLOUD_NODE_LOW_DEG.
# Access: open full text, https://arxiv.org/pdf/2502.11252v1 (2026-10-10).

HILLS_CLOUD_INCL_GAL_HIGH_DEG = 90
# Unit: deg
# Status: measured V_SOURCED 2026-10-10 -- open full text
# Figures: 2 -- the source prints "90" in a range stated to whole degrees,
# Figures+: so its trailing zero counts (Rule 2).
# Read: as HILLS_CLOUD_NODE_LOW_DEG, 2026-10-10, Claude Opus 5.5.
# Source: as HILLS_CLOUD_NODE_LOW_DEG.
# Access: open full text, https://arxiv.org/pdf/2502.11252v1 (2026-10-10).

HILLS_CLOUD_PLANES_NODE_CELL_DEG = 10
# Unit: deg
# Status: declared 2026-10-10 -- the width of a cell in the reading of
# Status+: Fig. 3, along galactic nodal longitude
# Figures: exact -- a choice of the reading, not a measurement.
# Declared: HILLS_CLOUD_PLANES_READ counts the figure's dots in cells this
# Declared+: wide in Omega_G and HILLS_CLOUD_PLANES_INCL_CELL_DEG high in i_G;
# Declared+: a cell's key is its low corner. Chosen so the figure's dense
# Declared+: part spans several cells either way.

HILLS_CLOUD_PLANES_INCL_CELL_DEG = 5
# Unit: deg
# Status: declared 2026-10-10 -- the height of a cell in the reading of
# Status+: Fig. 3, along galactic inclination
# Figures: exact -- a choice of the reading, not a measurement.
# Declared: as HILLS_CLOUD_PLANES_NODE_CELL_DEG.

HILLS_CLOUD_PLANES_READ = {
    '0,35': 1,
    '0,45': 2,
    '0,50': 2,
    '0,95': 4,
    '10,35': 1,
    '10,80': 1,
    '10,85': 2,
    '20,80': 3,
    '20,85': 7,
    '20,95': 1,
    '30,75': 1,
    '30,80': 4,
    '30,85': 7,
    '30,90': 2,
    '30,100': 1,
    '30,125': 1,
    '40,75': 3,
    '40,80': 1,
    '40,85': 1,
    '40,95': 1,
    '50,45': 1,
    '50,70': 1,
    '50,75': 2,
    '50,80': 5,
    '50,85': 7,
    '60,70': 1,
    '60,75': 3,
    '60,80': 8,
    '60,85': 2,
    '60,100': 1,
    '70,60': 1,
    '70,70': 1,
    '70,75': 4,
    '70,80': 4,
    '70,85': 1,
    '70,90': 1,
    '80,45': 1,
    '80,55': 1,
    '80,65': 1,
    '80,70': 1,
    '80,75': 3,
    '80,80': 7,
    '90,35': 1,
    '90,65': 1,
    '90,70': 5,
    '90,75': 4,
    '90,80': 9,
    '90,85': 4,
    '90,95': 1,
    '90,100': 1,
    '100,10': 2,
    '100,35': 2,
    '100,60': 2,
    '100,65': 1,
    '100,70': 2,
    '100,75': 8,
    '100,80': 22,
    '100,85': 9,
    '110,40': 1,
    '110,60': 2,
    '110,65': 1,
    '110,70': 1,
    '110,75': 14,
    '110,80': 19,
    '110,85': 13,
    '110,90': 1,
    '110,95': 1,
    '120,50': 1,
    '120,55': 2,
    '120,70': 2,
    '120,75': 8,
    '120,80': 38,
    '120,85': 13,
    '120,90': 8,
    '120,100': 1,
    '120,105': 1,
    '130,25': 1,
    '130,55': 2,
    '130,65': 2,
    '130,70': 2,
    '130,75': 19,
    '130,80': 57,
    '130,85': 55,
    '130,90': 7,
    '130,95': 1,
    '140,50': 2,
    '140,55': 2,
    '140,60': 1,
    '140,65': 1,
    '140,70': 3,
    '140,75': 22,
    '140,80': 130,
    '140,85': 176,
    '140,90': 3,
    '140,95': 2,
    '150,20': 1,
    '150,25': 3,
    '150,30': 1,
    '150,50': 1,
    '150,55': 1,
    '150,60': 3,
    '150,65': 5,
    '150,70': 8,
    '150,75': 46,
    '150,80': 111,
    '150,85': 176,
    '150,90': 13,
    '150,95': 3,
    '150,135': 1,
    '160,10': 1,
    '160,35': 1,
    '160,50': 2,
    '160,60': 5,
    '160,65': 6,
    '160,70': 20,
    '160,75': 31,
    '160,80': 105,
    '160,85': 176,
    '160,90': 8,
    '160,95': 1,
    '160,100': 1,
    '160,105': 2,
    '170,30': 2,
    '170,35': 2,
    '170,40': 2,
    '170,45': 1,
    '170,50': 1,
    '170,55': 1,
    '170,60': 2,
    '170,65': 7,
    '170,70': 13,
    '170,75': 28,
    '170,80': 119,
    '170,85': 72,
    '170,90': 5,
    '170,95': 1,
    '170,110': 1,
    '180,35': 1,
    '180,50': 1,
    '180,55': 1,
    '180,60': 3,
    '180,65': 7,
    '180,70': 15,
    '180,75': 22,
    '180,80': 25,
    '180,85': 40,
    '180,90': 13,
    '180,100': 1,
    '180,105': 1,
    '190,15': 1,
    '190,50': 1,
    '190,55': 1,
    '190,60': 3,
    '190,65': 9,
    '190,70': 7,
    '190,75': 10,
    '190,80': 15,
    '190,85': 14,
    '190,90': 4,
    '190,95': 2,
    '200,15': 1,
    '200,30': 1,
    '200,45': 2,
    '200,55': 1,
    '200,75': 1,
    '200,80': 2,
    '200,85': 12,
    '200,90': 4,
    '200,95': 1,
    '200,100': 1,
    '200,105': 1,
    '210,15': 1,
    '210,20': 2,
    '210,60': 1,
    '210,70': 3,
    '210,75': 2,
    '210,80': 2,
    '210,85': 2,
    '210,110': 1,
    '220,70': 1,
    '220,75': 2,
    '220,100': 1,
    '230,45': 1,
    '230,95': 1,
    '250,5': 2,
    '250,75': 2,
    '260,110': 1,
    '270,75': 1,
    '280,70': 3,
    '280,100': 1,
    '290,70': 1,
    '290,75': 1,
    '300,75': 2,
    '300,105': 1,
    '300,110': 1,
    '320,105': 1,
    '330,70': 1,
    '340,110': 1,
    '340,125': 1,
    '350,45': 1,
    '350,50': 2,
    '350,75': 2,
    '350,145': 2,
}
# Unit: dot_count
# Status: declared 2026-10-10 -- a reading of the paper's Fig. 3, which
# Status+: plots one dot per orbit and prints no numbers for them
# Figures: exact -- each count is stored as the reading gave it.
# Declared: the estimated number of the figure's dots in each cell, keyed
# Declared+: "Omega_G,i_G" in degrees at the cell's low corner, cells
# Declared+: HILLS_CLOUD_PLANES_NODE_CELL_DEG by HILLS_CLOUD_PLANES_INCL_CELL_DEG;
# Declared+: 203 cells, 2052 dots. Read by the script
# Declared+: documentation/L421_fig3_reading_20261010.py from the figure as
# Declared+: the PDF stores it (a 714 x 551 pixel JPEG), its axes checked
# Declared+: against the figure's own lines (the ecliptic node at 186, the
# Declared+: ecliptic plane at 60, the polar orbits at 90 degrees, each read
# Declared+: within half a degree), and overlapping dots estimated from how
# Declared+: much of each cell is inked. THE FIGURE CANNOT SAY how many dots
# Declared+: are in its solid-black core: the cells 140,85, 150,85 and
# Declared+: 160,85 are held at the most the method gives, so the core, if
# Declared+: anything, has too little weight here. Dots under the figure's
# Declared+: labels, arrows and star are lost; those parts are sparse.
# Read: Fig. 3 and its caption, p. 19, of the document named in the Source
# Read+: line, read by the script above, 2026-10-10, Claude Opus 5.5
# Source: Nesvorny, D., Dones, L., Vokrouhlicky, D., Levison, H. F.,
# Source+: Beauge, C., Faherty, J., Emmart, C. and Parker, J. P. (2025),
# Source+: "A Spiral Structure in the Inner Oort Cloud", arXiv:2502.11252v1
# Source+: -- Fig. 3, p. 19: the orbital elements of bodies in the inner
# Source+: Oort cloud (a ~ 3,000 au), galactic nodal longitude against
# Source+: galactic inclination.
# Access: open full text, https://arxiv.org/pdf/2502.11252v1 (2026-10-10).
# Note: 67% of the dots fall inside the caption's ranges
# Note+: (HILLS_CLOUD_NODE_LOW_DEG to _HIGH_, HILLS_CLOUD_INCL_GAL_LOW_DEG to
# Note+: _HIGH_); sec. 2, p. 5, says the orbits' nodes turn away from the
# Note+: ecliptic's by a rotation broadly centered at about 30 deg, which
# Note+: is where the reading's densest cells sit.

HILLS_CLOUD_ECCENTRICITY = 0.8
# Unit: eccentricity
# Status: declared 2026-10-10 -- chosen for the picture; the paper shows
# Status+: today's eccentricities only as a plot
# Figures: exact -- a choice, not a measurement; drawn, never printed.
# Declared: how stretched the drawn orbits are, one value for all of
# Declared+: them. The paper prints no eccentricity for today's inner Oort
# Declared+: cloud; Fig. 6 (p. 22) plots its evolution. 0.8 is high enough
# Declared+: that the dots, placed along each orbit evenly in time, gather
# Declared+: at the orbits' far ends, which is where the two arms are.
# Declared+: Tony's confirmed words, 2026-10-09: "how stretched the orbits
# Declared+: are is chosen for the picture: the model shows it only as a
# Declared+: plot."

# --- the Sun's gravitational reach (L-371, 2026-10-04) ---

GRAVITATIONAL_INFLUENCE_PC = 0.65
# Unit: pc
# Status: measured V_SOURCED 2026-10-04 -- open full text
# Figures: 2 -- the source prints 0.65.
# Read: sec. 2.3, the captions of Figs. 2 and 3, and sec. 5, Portegies
# Read+: Zwart et al. (2021), arXiv:2105.12816v2, 2026-10-04, Claude Opus 5.5.
# Read+: Re-read, the two captions' "about 0.65 pc", at arXiv,
# Read+: 2026-10-21, Claude Opus 5.5; the DOI below resolves to A&A's own full
# Read+: text, free to read, opened the same day. Gemini 4 (medium) quoted
# Read+: the same captions (worksheet_gemini4_medium_l456_sun_20261020.md, S14).
# Source: Portegies Zwart et al. (2021), A&A 652, A144,
# Source+: https://doi.org/10.1051/0004-6361/202040096 -- the Hill radius of the Sun in
# Source+: the Galactic potential is about 0.65 pc (Fig. 2 and Fig. 3
# Source+: captions; sec. 5); the outer limit of the Oort cloud is taken to
# Source+: coincide with it (sec. 2.3).
# Access: open full text, https://arxiv.org/html/2105.12816v2 (2026-10-04).
# Note: CALCULATED, not measured: where the galaxy's tidal pull overtakes
# Note+: the Sun's gravity, worked out from a model of the galaxy (the
# Note+: paper's Table 4). It is a published value, which is what
# Note+: "measured" means in the status line. The Hill surface is not a
# Note+: sphere; it is drawn as one at this radius.
# Note+: TRAP: Fig. 3 also gives an inner edge of the Oort cloud near
# Note+: 0.21 pc. That is a different definition -- where the galaxy's tide
# Note+: starts to matter in their model -- and is not NASA's inner edge.
# Note+: Do not mix the two.

GRAVITATIONAL_INFLUENCE_AU = GRAVITATIONAL_INFLUENCE_PC * KM_PER_PARSEC / KM_PER_AU
# Unit: au
# Conversion: of GRAVITATIONAL_INFLUENCE_PC -- computed from that row, which
# Conversion+: carries the source and the count; the export serves this
# Conversion+: value as that row's "in" (provenance-discipline 2.22, Rule 3).
# Note: kept under its old name for the code that reads it. Until
# Note+: 2026-10-04 it was typed 150000, the midpoint of an unsourced
# Note+: 100,000-200,000 AU range; the range row went with it (L-371,
# Note+: Tony's correction of 2026-10-03: a Hill radius is calculated, not
# Note+: chosen).

# Spacecraft reference
PARKER_CLOSEST_ALTITUDE_KM = 6160000.0
# Unit: km
# Status: measured V_SOURCED 2026-10-17 -- open page
# Figures: 3 -- the source prints "6.16 million kilometers".
# Read: The Mission page, Parker Solar Probe, JHU/APL, and NASA SVS
# Read+: 14741, 2026-10-17, Claude Opus 5.5.
# Source: Johns Hopkins APL, Parker Solar Probe, "The Mission" -- coming
# Source+: as close as 3.83 million miles (and 6.16 million kilometers) to
# Source+: the Sun. NASA Scientific Visualization Studio, "Parker Solar
# Source+: Probe: Humanity's Closest Encounter with the Sun" (27 December
# Source+: 2024) -- on Dec. 24, 2024 it flew just 3.8 million miles above
# Source+: the surface of the Sun.
# Source+: https://parkersolarprobe.jhuapl.edu/The-Mission/index.php
# Source+: https://svs.gsfc.nasa.gov/14741/
# Note: above the photosphere, as the NASA page states;
# Note+: PARKER_CLOSEST_KM adds the Sun's radius.
# Corrected: 2026-10-17 (L-411) -- PARKER_CLOSEST_RADII held a typed
# Corrected+: 9.86 (corrected 2026-04-15 from 8.86, the altitude), with no
# Corrected+: unit or count, and the hovers typed 8.8 beside it. It is
# Corrected+: now worked out from this row. The Claude and GPT legs of
# Corrected+: 2026-08-02 checked 9.86 and are retired with it.

PARKER_CLOSEST_KM = SUN_RADIUS_KM + PARKER_CLOSEST_ALTITUDE_KM
# Unit: km
# Status: derived -- inherits SUN_RADIUS_KM, PARKER_CLOSEST_ALTITUDE_KM
# Figures: 3 -- set by PARKER_CLOSEST_ALTITUDE_KM (6160000, 3), good to
# Figures+: ten-thousands of km; SUN_RADIUS_KM is exact.
# Derived: 695700 + 6160000 = 6860000 km from the Sun's centre

PARKER_CLOSEST_RADII = PARKER_CLOSEST_KM / SUN_RADIUS_KM
# Unit: r_sun
# Conversion: of PARKER_CLOSEST_KM -- computed from that row, which carries the source and the count.


# ============================================================
# CENTER BODY RADII (km)
# ============================================================
# Hybrid convention:
#   - Major planets (Earth through Neptune) + Sun + Pluto: equatorial
#     radius. Matches IAU 2015 nominal values and planetary-science
#     literature convention for "N radii" measurements (e.g. Io torus
#     at 5.9 R_J assumes equatorial = 71,492 km).
#   - Small bodies (Bennu, Eris, Haumea, Makemake, Arrokoth, Planet 9):
#     volumetric mean radius. "Equatorial" is not well-defined for
#     irregular or highly ellipsoidal bodies.
#   - Mercury, Venus, Moon: difference is sub-0.1%; volumetric retained.
#
# Sources:
#   IAU 2015 Resolution B3 (Prsa et al. 2016, AJ 152:41) for Sun,
#     Earth, Jupiter nominal values.
#   Archinal et al. 2018 (Celest. Mech. Dyn. Astr. 130:22) for Mars,
#     Saturn, Uranus, Neptune equatorial radii (IAU WGCCRE 2015 report).
#   NASA NSSDCA Planetary Fact Sheets for Mercury, Venus, Moon.
#   JPL Solar System Dynamics for dwarf planets / small bodies.
#   Nimmo et al. 2017 (Icarus) for Pluto.
# Ref: https://nssdc.gsfc.nasa.gov/planetary/factsheet/
# Ref: https://ssd.jpl.nasa.gov/planets/phys_par.html
# Note: equatorial convention adopted 2026-04-16 per downstream usage
#   analysis; prior volumetric values caused ~2.3% position error for
#   Jupiter-scaled shells like Io torus.
# Cross-checked: Claude 2026-08-02 -- IAU B3 / Archinal / JPL SSD (worksheet_claude_constants_new.md)
# Cross-checked: GPT 2026-08-02 -- IAU B3 / Archinal / JPL SSD (constants_new_citation_verification_gpt.md)

# ------------------------------------------------------------
# Named constants (L-162, 2026-07-29): the 14 remaining bodies,
# promoted from CENTER_BODY_RADII dict entries to their own named
# constant, same pattern as SUN_RADIUS_KM / EARTH_EQUATORIAL_RADIUS_KM /
# JUPITER_EQUATORIAL_RADIUS_KM above. Value and citation carried forward
# unchanged from the dict entry each replaces -- no new sourcing done
# in this pass. Planet 9 excluded (model estimate; L-159).
# ------------------------------------------------------------

MERCURY_RADIUS_KM = 2439.4
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 5 -- uncertainty 0.1 km.
# Read: Archinal et al. 2018, Table 4 "Size and shape parameters of the
# Read+: planets", Mercury, Mean radius: "2439.4 +/- 0.1"; and its text:
# Read+: "The MESSENGER PDS products use a mean radius for Mercury of
# Read+: 2439.4 +/- 0.1 km, which we recommend for use in mapping
# Read+: projects." 2026-12-16, Claude Opus 5.5.
# Source: Archinal, B.A. et al. 2018, "Report of the IAU Working Group on
# Source+: Cartographic Coordinates and Rotational Elements: 2015", Celest.
# Source+: Mech. Dyn. Astr. 130:22, Table 4: Mercury's mean radius, 2439.4
# Source+: +/- 0.1 km, https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/files/WGCCRE2015reprint.pdf
# Also: JPL Solar System Dynamics, "Planetary Physical Parameters", Mean
# Also+: Radius column, the same figure,
# Also+: https://ssd.jpl.nasa.gov/planets/phys_par.html
# Corrected: 2026-12-16 -- 2439.7 -> 2439.4 (L-558; Tony, Dec 14: "On
# Corrected+: mercury, we should use sourced values."). 2439.7 was NASA's
# Corrected+: Mercury Fact Sheet's volumetric mean, a page naming no source.
# Note: the mean radius, the radius of a ball with Mercury's volume. It is
# Note+: Mercury's unit in CENTER_BODY_RADII, so every Mercury shell scales
# Note+: from it, and the crust is drawn at it.

VENUS_RADIUS_KM = 6051.8
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 5 -- uncertainty 1.0 km.
# Read: Archinal et al. 2018, Table 4, Venus, Mean radius "6051.8 +/- 1.0",
# Read+: Equatorial radius "Same"; JPL's Planetary Physical Parameters,
# Read+: Venus row, Mean Radius "6051.8 [ D ] +/-1.0", 2026-12-16, Claude
# Read+: Opus 5.5.
# Source: Archinal, B.A. et al. 2018, "Report of the IAU Working Group on
# Source+: Cartographic Coordinates and Rotational Elements: 2015", Celest.
# Source+: Mech. Dyn. Astr. 130:22, Table 4: Venus's mean radius, 6051.8
# Source+: +/- 1.0 km, https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/files/WGCCRE2015reprint.pdf
# Also: JPL Solar System Dynamics, "Planetary Physical Parameters",
# Also+: https://ssd.jpl.nasa.gov/planets/phys_par.html
# Note: the mean radius, the radius of a ball with Venus's volume; the
# Note+: table gives the same figure at the equator. Re-sourced 2026-12-16
# Note+: (L-558) from NASA's Venus Fact Sheet, a page naming no source;
# Note+: the value is unchanged.

MOON_RADIUS_KM = 1737.4
# Unit: km
# Status: measured V_SOURCED 2026-12-24
# Figures: 5 -- uncertainty 0.1 km.
# Read: Planetary Satellite Physical Parameters, the table's Moon row, Mean
# Read+: Radius columns: value "1737.4", sigma "0.1", ref "1". And its
# Read+: reference 1 itself, Archinal et al. 2018, Table 5, Moon, Mean
# Read+: radius: "1737.4", with the table's note (a): "The mean radius for
# Read+: the Moon is for cartographic use (related to map scale and map
# Read+: projection) and for elevation reference". Both 2026-12-24, Claude
# Read+: Opus 5.6.
# Source: JPL Solar System Dynamics, "Planetary Satellite Physical
# Source+: Parameters", the Moon: mean radius 1737.4 +/- 0.1 km (its
# Source+: reference 1: Archinal, B.A. et al. 2018, Celest. Mech. Dyn. Astr.
# Source+: 130:22, Table 5). https://ssd.jpl.nasa.gov/sats/phys_par/
# Corrected: 2026-12-24 -- the citation, not the value (L-600). It named a
# Corrected+: fact sheet, a page naming no source, and an earlier report of
# Corrected+: the same working group that had not been opened. The three
# Corrected+: cross-checks of 2026-08-02 went with it: they had checked the
# Corrected+: old citation.

MARS_RADIUS_KM = 3396.2
# Unit: km
# Status: measured V_CROSS_CHECKED 2026-12-16
# Figures: 5 -- uncertainty 0.1 km. Table 4 prints 3396.19; the row keeps
# Figures+: the tenth it has always held, which the uncertainty supports.
# Read: Archinal et al. 2018, Table 4, Mars, Equatorial radius "3396.19
# Read+: +/- 0.1"; JPL's Planetary Physical Parameters, Mars row,
# Read+: Equatorial Radius "3396.19 [ D ] +/-0.1", 2026-12-16, Claude Opus
# Read+: 5.5.
# Source: Archinal, B.A. et al. 2018, "Report of the IAU Working Group on
# Source+: Cartographic Coordinates and Rotational Elements: 2015", Celest.
# Source+: Mech. Dyn. Astr. 130:22, Table 4: Mars's equatorial radius,
# Source+: 3396.19 +/- 0.1 km, https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/files/WGCCRE2015reprint.pdf
# Note: the EQUATORIAL radius, Mars's unit in CENTER_BODY_RADII; Mars's
# Note+: mean radius is MARS_MEAN_RADIUS_KM. Brought to standard
# Note+: 2026-12-16 (L-558): the same work, its table and an open copy
# Note+: named; the value and the cited work are unchanged, so the two
# Note+: legs below stand.
# Cross-checked: Claude 2026-08-02 -- JPL SSD (worksheet_claude_constants_new.md)
# Cross-checked: GPT 2026-08-02 -- JPL SSD (constants_new_citation_verification_gpt.md)

MARS_MEAN_RADIUS_KM = 3389.50
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 6 -- uncertainty 0.2. JPL's table reports Mars's radii to the
# Figures+: hundredth (3396.19 beside it), so the trailing zero counts.
# Read: Planetary Physical Parameters, the table's Mars row, Mean Radius
# Read+: column: "3389.50 [ D ] +/-0.2"; its column note: "Radius of a
# Read+: sphere with the equivalent volume of the planet." 2026-12-16,
# Read+: Claude Opus 5.5.
# Source: JPL Solar System Dynamics, "Planetary Physical Parameters", the
# Source+: Mars row: mean radius 3389.50 +/- 0.2 km, the radius of a sphere
# Source+: with the planet's volume (its reference [D]: Archinal, B.A. et
# Source+: al. 2018, Celest. Mech. Dyn. Astr. 130:22).
# Source+: https://ssd.jpl.nasa.gov/planets/phys_par.html
# Note: the radius Mars's crust is drawn at, MARS_MEAN_RADIUS_KM over
# Note+: MARS_RADIUS_KM, as Earth's crust is (Tony's ruling, 2026-12-16,
# Note+: L-558). MARS_RADIUS_KM stays the unit Mars's other shells, its
# Note+: magnetosphere and every distance from its surface use.

PHOBOS_RADIUS_KM = 11.1
# Source: NASA/JPL Solar System Dynamics group

SATURN_RADIUS_KM = 60268
# Unit: km
# Status: measured V_CROSS_CHECKED 2026-12-16
# Figures: 5 -- uncertainty 4 km.
# Read: Archinal et al. 2018, Table 4, Saturn, Equatorial radius "60268
# Read+: +/- 4", note (c): "The radii correspond to a one-bar surface",
# Read+: 2026-12-16, Claude Opus 5.5.
# Source: Archinal, B.A. et al. 2018, "Report of the IAU Working Group on
# Source+: Cartographic Coordinates and Rotational Elements: 2015", Celest.
# Source+: Mech. Dyn. Astr. 130:22, Table 4: Saturn's equatorial radius at
# Source+: the one-bar surface, 60268 +/- 4 km, https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/files/WGCCRE2015reprint.pdf
# Note: the equatorial radius at the 1 bar level, Saturn's unit in
# Note+: CENTER_BODY_RADII. Brought to standard 2026-12-16 (L-558); the
# Note+: value and the cited work are unchanged, so the two legs stand.
# Cross-checked: Claude 2026-08-02 -- JPL SSD (worksheet_claude_constants_new.md)
# Cross-checked: GPT 2026-08-02 -- JPL SSD (constants_new_citation_verification_gpt.md)

URANUS_RADIUS_KM = 25559
# Unit: km
# Status: measured V_CROSS_CHECKED 2026-12-16
# Figures: 5 -- uncertainty 4 km.
# Read: Archinal et al. 2018, Table 4, Uranus, Equatorial radius "25559
# Read+: +/- 4", note (c): "The radii correspond to a one-bar surface";
# Read+: Lindal et al. 1987, abstract at EarthRef: "The 1-bar isobaric
# Read+: surface has an equatorial radius of 25,559+/-4 km.", 2026-12-16,
# Read+: Claude Opus 5.5.
# Source: Archinal, B.A. et al. 2018, "Report of the IAU Working Group on
# Source+: Cartographic Coordinates and Rotational Elements: 2015", Celest.
# Source+: Mech. Dyn. Astr. 130:22, Table 4: Uranus's equatorial radius at
# Source+: the one-bar surface, 25559 +/- 4 km, https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/files/WGCCRE2015reprint.pdf
# Also: the measurement: Lindal, G.F. et al. 1987, "The atmosphere of
# Also+: Uranus: Results of radio occultation measurements with Voyager
# Also+: 2", Journal of Geophysical Research 92 (1987),
# Also+: http://earthref.org/ERR/30306/
# Note: the equatorial radius at the 1 bar level, Uranus's unit in
# Note+: CENTER_BODY_RADII. Brought to standard 2026-12-16 (L-558); the
# Note+: value and the cited work are unchanged, so the two legs stand.
# Cross-checked: Claude 2026-08-02 -- JPL SSD (worksheet_claude_constants_new.md)
# Cross-checked: GPT 2026-08-02 -- JPL SSD (constants_new_citation_verification_gpt.md)

NEPTUNE_RADIUS_KM = 24764
# Unit: km
# Status: measured V_CROSS_CHECKED 2026-12-16
# Figures: 5 -- uncertainty 15 km.
# Read: Archinal et al. 2018, Table 4, Neptune, Equatorial radius "24764
# Read+: +/- 15"; Lindal et al. 1990, abstract at EarthRef: "The 1 bar
# Read+: isobaric surface has an equatorial radius of 24,764+/-15 km and a
# Read+: polar radius of 24,341+/-30 km.", 2026-12-16, Claude Opus 5.5.
# Source: Archinal, B.A. et al. 2018, "Report of the IAU Working Group on
# Source+: Cartographic Coordinates and Rotational Elements: 2015", Celest.
# Source+: Mech. Dyn. Astr. 130:22, Table 4: Neptune's equatorial radius at
# Source+: the one-bar surface, 24764 +/- 15 km, https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/files/WGCCRE2015reprint.pdf
# Also: the measurement: Lindal, G.F. et al. 1990, "The atmosphere of
# Also+: Neptune: Results of radio occultation measurements with the
# Also+: Voyager 2 spacecraft", Geophysical Research Letters 17 (1990),
# Also+: http://earthref.org/ERR/11978/
# Note: the equatorial radius at the 1 bar level, Neptune's unit in
# Note+: CENTER_BODY_RADII. Brought to standard 2026-12-16 (L-558); the
# Note+: value and the cited work are unchanged, so the two legs stand.
# Cross-checked: Claude 2026-08-02 -- JPL SSD (worksheet_claude_constants_new.md)
# Cross-checked: GPT 2026-08-02 -- JPL SSD (constants_new_citation_verification_gpt.md)

PLUTO_RADIUS_KM = 1188.3
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 5 -- uncertainty 1.6 km, two standard deviations.
# Read: Nimmo et al., arXiv 1603.00821, abstract: "The resulting mean
# Read+: radii of Pluto and Charon are 1188.3 +/- 1.6 km and 606.0 +/- 1.0
# Read+: km, respectively (2-sigma)"; "The primary observations are limb
# Read+: locations derived using three independent techniques", from
# Read+: "images taken by the LORRI imaging system during the New Horizons
# Read+: spacecraft encounter", 2026-12-16, Claude Opus 5.5.
# Source: Nimmo, F. et al. 2017, "Mean radius and shape of Pluto and Charon
# Source+: from New Horizons images", arXiv 1603.00821: Pluto's mean radius,
# Source+: 1188.3 +/- 1.6 km (two standard deviations), from the edge of
# Source+: Pluto's disk in New Horizons images, https://arxiv.org/abs/1603.00821
# Also: Archinal et al. 2018, Table 5, the same figure.
# Corrected: 2026-12-16 -- the citation said "New Horizons occultation";
# Corrected+: the paper measures the edge of the disk in images (L-558).
# Note: the mean radius, Pluto's unit in CENTER_BODY_RADII; the crust is
# Note+: drawn at it. The year was added 2026-12-24 (L-610): the arXiv
# Note+: copy (2016) prints none and gives the paper's DOI,
# Note+: 10.1016/j.icarus.2016.06.027, whose record says Icarus 287, May
# Note+: 2017, pages 12-29.

# --- L-588 block (2026-12-23) -------------------------------------------------
# The figures the words of Earth's crust and the Sun's photosphere print, one
# row each (documentation/WORDS_L588_crust_photosphere_20261223.md; each row
# names the sentence that prints it). The words' other figures have rows
# above: EARTH_MEAN_RADIUS_KM, EARTH_SURFACE_COLDEST_K,
# EARTH_SURFACE_HOTTEST_K, SUN_RADIUS_KM, CHROMOSPHERE_BOTTOM_TEMPERATURE_K.

PERCENT_PER_WHOLE = 100.0
# Unit: percent
# Status: declared 2026-12-23 -- an exact unit conversion, one whole in
# Status+: percent. Belongs to no body's slice.
# Figures: exact -- a definition, not a measurement.
# Note: a share worked out from two rows is a pure number, and the unit
# Note+: check reads a bare 100 as a hundredfold; so the share multiplies by
# Note+: this row, as an angle does by DEG_PER_RAD.

# Earth's crust ----------------------------------------------------------------

EARTH_OCEAN_AREA_KM2 = 361900000.0
# Unit: km2
# Status: measured V_SOURCED 2026-12-23 -- open document
# Figures: 4 -- the table prints 361,900,000; its last five zeros are
# Figures+: placeholders.
# Read: "World Ocean Volumes", the table's total row, 2026-12-23, Claude Opus 5.6.
# Source: NOAA National Centers for Environmental Information, "World Ocean
# Source+: Volumes", from the ETOPO1 relief model -- the oceans cover
# Source+: 361,900,000 square kilometers.
# Source+: https://www.ncei.noaa.gov/sites/default/files/2023-01/World%20Ocean%20Volumes.pdf
# Also: Charette and Smith (2010), "The Volume of Earth's Ocean", 361.841
# Also+: million square km, https://tos.org/oceanography/assets/docs/23-2_charette.pdf
# Note: read for EA-4a, through EARTH_OCEAN_COVER_PERCENT.

EARTH_OCEAN_COVER_PERCENT = PERCENT_PER_WHOLE * EARTH_OCEAN_AREA_KM2 / (4.0 * math.pi * EARTH_MEAN_RADIUS_KM ** 2)
# Unit: percent
# Status: derived -- inherits EARTH_OCEAN_AREA_KM2, EARTH_MEAN_RADIUS_KM
# Figures: 2 -- fewer than EARTH_OCEAN_AREA_KM2 (4) allows: the ocean's edge
# Figures+: moves with the tide and the shore, and the words say "about".
# Derived: PERCENT_PER_WHOLE x EARTH_OCEAN_AREA_KM2 / (4 pi
# Derived+: EARTH_MEAN_RADIUS_KM^2) = 71 percent, the ocean's area over a
# Derived+: sphere of Earth's mean radius.
# Note: printed by EA-4a.

EARTH_CRUST_CONTINENTAL_MEAN_THICKNESS_KM = 34.4
# Unit: km
# Status: measured V_SOURCED 2026-12-23 -- abstract, open
# Figures: 3 -- uncertainty 4.1 km.
# Read: arXiv 1301.0365, abstract: "yields an average crustal thickness of
# Read+: 34.4+-4.1 km in the continents and 8.0+-2.7 km in the oceans",
# Read+: 2026-12-23, Claude Opus 5.6.
# Source: Huang, Y., Chubakov, V., Mantovani, F., Rudnick, R. L. and
# Source+: McDonough, W. F. (2013), "A reference Earth model for the heat
# Source+: producing elements and associated geoneutrino flux" -- the crust
# Source+: averages 34.4 +/- 4.1 km thick in the continents and 8.0 +/- 2.7
# Source+: km in the oceans, combining three models of the crust.
# Source+: https://arxiv.org/pdf/1301.0365
# Note: printed by EA-4c. The website's round 30 km, NASA Science's, left
# Note+: the store with its old words on 2026-12-24 (L-588).

EARTH_CRUST_OCEANIC_MEAN_THICKNESS_KM = 8.0
# Unit: km
# Status: measured V_SOURCED 2026-12-23 -- abstract, open
# Figures: 2 -- uncertainty 2.7 km.
# Read: as EARTH_CRUST_CONTINENTAL_MEAN_THICKNESS_KM.
# Source: Huang, Y., Chubakov, V., Mantovani, F., Rudnick, R. L. and
# Source+: McDonough, W. F. (2013), "A reference Earth model for the heat
# Source+: producing elements and associated geoneutrino flux" -- the crust
# Source+: averages 34.4 +/- 4.1 km thick in the continents and 8.0 +/- 2.7
# Source+: km in the oceans, combining three models of the crust.
# Source+: https://arxiv.org/pdf/1301.0365
# Note: printed by EA-4c, the sediment counted. The website's round 5 km,
# Note+: NASA Science's, left the store with its old words on 2026-12-24
# Note+: (L-588).

EARTH_DEEPEST_HOLE_KM = 12.3
# Unit: km
# Status: measured V_SOURCED 2026-12-23 -- open page
# Figures: 3
# Read: "Drilling to Earth's mantle", Box 1, 2026-12-23, Claude Opus 5.6.
# Source: Umino, S., Nealson, K. and Wood, B. (2013), "Drilling to Earth's
# Source+: mantle", Physics Today -- the deepest hole ever drilled, on the
# Source+: Kola Peninsula in Russia, reaches 12.3 km underground.
# Source+: https://physicstoday.aip.org/features/drilling-to-earths-mantle
# Note: printed by EA-5a.

EARTH_OLDEST_CRUST_GRAIN_AGE_GYR = 4.404
# Unit: gyr
# Status: measured V_SOURCED 2026-12-23 -- abstract, open
# Figures: 2 -- the paper's own title gives the age as 4.4 Gyr; its abstract
# Figures+: prints 4,404 +/- 8 million years for the one grain.
# Read: the abstract at nature.com, 2026-12-23, Claude Opus 5.6.
# Source: Wilde, S. A., Valley, J. W., Peck, W. H. and Graham, C. M. (2001),
# Source+: "Evidence from detrital zircons for the existence of continental
# Source+: crust and oceans on the Earth 4.4 Gyr ago", Nature 409 -- a
# Source+: mineral grain (a zircon) from Western Australia, 4,404 +/- 8
# Source+: million years old. https://doi.org/10.1038/35051550
# Note: printed by EA-5b.

EARTH_PLATES_DOMINANT_ONSET_GYR = 3
# Unit: gyr
# Status: measured V_SOURCED 2026-12-23 -- open full text; the date the study
# Status+: works out, not an observation
# Figures: 1 -- the source writes "~3 Ga".
# Read: the abstract, frontiersin.org, 2026-12-23, Claude Opus 5.6.
# Source: Hawkesworth, C. J., Cawood, P. A. and Dhuime, B. (2020), "The
# Source+: Evolution of the Continental Crust and the Onset of Plate
# Source+: Tectonics", Frontiers in Earth Science 8 -- plate tectonics
# Source+: became the dominant global regime about 3 billion years ago.
# Source+: https://doi.org/10.3389/feart.2020.00326
# Note: printed by EA-5c.

EARTH_NEOPROTEROZOIC_START_GYR = 1
# Unit: gyr
# Status: measured V_SOURCED 2026-12-23 -- open page; a boundary set by
# Status+: definition
# Figures: exact -- prints 1, the boundary DEFINED at 1,000 million years.
# Read: the table of boundaries, row "Tonian": "1000", "Defined
# Read+: chronometrically", "Ratified 1990", 2026-12-23, Claude Opus 5.6.
# Source: International Commission on Stratigraphy, "Global Boundary
# Source+: Stratotype Sections and Points" -- the Neoproterozoic Era begins
# Source+: with the Tonian Period, whose start is defined as 1,000 million
# Source+: years ago (ratified 1990). https://stratigraphy.org/gssps/
# Note: printed by EA-5c. The words file named Knoll (2000) for this; its
# Note+: abstract, read live, does not give the date.

# The Sun's photosphere --------------------------------------------------------

PHOTOSPHERE_GRANULE_DIAMETER_KM = 1050
# Unit: km
# Status: measured V_SOURCED 2026-12-23 -- abstract, open
# Figures: 3 -- the source prints 1050 km; whether the zero counts is not
# Figures+: said, so it does not.
# Read: arXiv 1208.4337, abstract, 2026-12-23, Claude Opus 5.6.
# Source: Abramenko, V. I., Yurchyshyn, V. B., Goode, P. R., Kitiashvili, I.
# Source+: N. and Kosovichev, A. G. (2012), "Detection of Small-Scale
# Source+: Granular Structures in the Quiet Sun with the New Solar
# Source+: Telescope" -- the regular granules have a mean diameter of 1050
# Source+: km. https://arxiv.org/pdf/1208.4337
# Note: printed by SU-2b.

PHOTOSPHERE_GRANULE_LIFETIME_LOW_MIN = 5
# Unit: min
# Status: measured V_SOURCED 2026-12-23 -- open full text
# Figures: 1
# Read: arXiv 1005.5376, p. 4, "a typical lifetime/renovation time of 5 to
# Read+: 10 minutes", 2026-12-23, Claude Opus 5.6.
# Source: Rincon, F. and Rieutord, M. (2018), "The Sun's supergranulation"
# Source+: -- granules have a typical lifetime of 5 to 10 minutes, and pave
# Source+: the entire surface of the quiet Sun.
# Source+: https://arxiv.org/pdf/1005.5376
# Note: printed by SU-2b.

PHOTOSPHERE_GRANULE_LIFETIME_HIGH_MIN = 10
# Unit: min
# Status: measured V_SOURCED 2026-12-23 -- open full text
# Figures: 1 -- "5 to 10 minutes"; the zero is a placeholder.
# Read: as PHOTOSPHERE_GRANULE_LIFETIME_LOW_MIN.
# Source: Rincon, F. and Rieutord, M. (2018), "The Sun's supergranulation"
# Source+: -- granules have a typical lifetime of 5 to 10 minutes, and pave
# Source+: the entire surface of the quiet Sun.
# Source+: https://arxiv.org/pdf/1005.5376
# Note: printed by SU-2b.

SUN_RADIUS_MERCURY_TRANSITS_KM = 696342
# Unit: km
# Status: measured V_SOURCED 2026-12-23 -- abstract, open
# Figures: 6 -- uncertainty 65 km.
# Read: arXiv 1203.4898, abstract, 2026-12-23, Claude Opus 5.6.
# Source: Emilio, M., Kuhn, J. R., Bush, R. I. and Scholl, I. F. (2012),
# Source+: "Measuring the Solar Radius from Space during the 2003 and 2006
# Source+: Mercury Transits" -- 696,342 +/- 65 km, from the times at which
# Source+: Mercury touched the Sun's edge. https://arxiv.org/pdf/1203.4898
# Note: printed by SU-3b. A measurement; the drawing and every conversion
# Note+: use SUN_RADIUS_KM, the nominal value.

SUN_EFFECTIVE_TEMPERATURE_K = 5772
# Unit: k
# Status: measured V_SOURCED 2026-12-23 -- open document
# Figures: exact -- prints 4, the definition's own digits. The nominal value
# Figures+: is DEFINED as 5772 K.
# Read: the resolution's list of nominal solar values, 2026-12-23, Claude Opus 5.6.
# Source: International Astronomical Union (2015), "Resolution B3 on
# Source+: recommended nominal conversion constants for selected solar and
# Source+: planetary properties" -- the Sun's nominal effective temperature
# Source+: is 5772 K. https://arxiv.org/pdf/1510.07674
# Also: Prsa and others (2016), the estimate behind it, 5772.0 +/- 0.8 K,
# Also+: https://arxiv.org/pdf/1605.09788.pdf
# Note: printed by SU-4a. The website's 5,700 K, NASA/Marshall's, left the
# Note+: store with its old words on 2026-12-24 (L-588).

SUN_IRRADIANCE_AT_EARTH_W_M2 = 1361
# Unit: w_m2
# Status: measured V_SOURCED 2026-12-23 -- open document
# Figures: 4 -- uncertainty 1 W per square meter, two sigma.
# Read: the resolution's note 3, 2026-12-23, Claude Opus 5.6.
# Source: International Astronomical Union (2015), "Resolution B3 on
# Source+: recommended nominal conversion constants for selected solar and
# Source+: planetary properties", note 3 -- the sunlight reaching Earth's
# Source+: distance, averaged over a solar cycle, is 1361 +/- 1 watts per
# Source+: square meter. https://arxiv.org/pdf/1510.07674
# Note: printed by SU-4b.

PHOTOSPHERE_THICKNESS_TO_COOLEST_LEVEL_KM = 500
# Unit: km
# Status: measured V_SOURCED 2026-12-23 -- open full text
# Figures: 1 -- the source gives 500 km; the zeros are placeholders.
# Read: arXiv 1107.0908, p. 3, 2026-12-23, Claude Opus 5.6.
# Source: Hood, A. W. and Hughes, D. W. (2011), "Solar Magnetic Fields" --
# Source+: the photosphere is only 500 km thick, its top where the
# Source+: temperature reaches its minimum. https://arxiv.org/pdf/1107.0908
# Note: printed by SU-5a. ANOTHER DEFINITION than the website's 100 km,
# Note+: NASA/Marshall's, which left the store with its old words on
# Note+: 2026-12-24 (L-588).

SUN_CONVECTION_ZONE_DEPTH_KM = SUN_RADIUS_KM - RADIATIVE_ZONE_RADII * SUN_RADIUS_KM
# Unit: km
# Status: derived -- inherits SUN_RADIUS_KM, RADIATIVE_ZONE_RADII
# Figures: 2 -- set by RADIATIVE_ZONE_RADII, good to hundredths of a solar
# Figures+: radius.
# Derived: SUN_RADIUS_KM - RADIATIVE_ZONE_RADII x SUN_RADIUS_KM =
# Derived+: 200,000 km.
# Note: printed by SU-5c.

# --- L-558 surfaces block (2026-12-16) ----------------------------------------
# Every figure the eight planets' surface words print is a row here, read
# on its own page this day (L-558, the surfaces' build, Half 1). The words
# are documentation/WORDS_L558_surfaces_rewrite_20261214.md; each row
# names the row id of the sentence that prints it. The radii are the
# planets' own rows above; MARS_MEAN_RADIUS_KM is beside MARS_RADIUS_KM.

# Mercury ----------------------------------------------------------------------

MERCURY_CRUST_THICKNESS_PADOVAN_KM = 35
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 2 -- uncertainty 18 km.
# Read: Columbia Academic Commons record of Padovan et al., "Thickness of
# Read+: the crust of Mercury from geoid-to-topography ratios", abstract:
# Read+: "we infer an average crustal thickness of 35 +/- 18 km.",
# Read+: 2026-12-16, Claude Opus 5.5.
# Source: Padovan, S., Wieczorek, M.A., Margot, J.-L., Tosi, N. and Solomon,
# Source+: S.C. 2015, "Thickness of the crust of Mercury from
# Source+: geoid-to-topography ratios", Geophysical Research Letters:
# Source+: average crustal thickness 35 +/- 18 km, from MESSENGER's gravity
# Source+: and topography over the northern hemisphere,
# Source+: https://academiccommons.columbia.edu/doi/10.7916/d8-mnga-mm14
# Note: printed by ME-4a. Held 1 of the words file: Sori 2018's 26 +/- 11
# Note+: km was never reached, so it has no row.

MERCURY_CRUST_THICKNESS_BEUTHE_DEFAULT_KM = 35
# Unit: km
# Status: measured V_SOURCED 2026-12-16 -- the figure the study prints, its
# Status+: own default, not an observation
# Figures: 2
# Read: arXiv 2011.15066 (ar5iv's page), Beuthe, "Mercury's crustal
# Read+: thickness correlates with lateral variations in mantle melt
# Read+: production": "For the average crustal thickness, we adopt a
# Read+: default value of 35 km to facilitate comparison with previous work,
# Read+: but we also consider models with average thickness of 25 and 45
# Read+: km", 2026-12-16, Claude Opus 5.5.
# Source: Beuthe, M. et al. 2020, "Mercury's crustal thickness correlates
# Source+: with lateral variations in mantle melt production": a default
# Source+: average crustal thickness of 35 km, with models at 25 and 45 km,
# Source+: https://arxiv.org/abs/2011.15066
# Note: printed by ME-5b. The year was added 2026-12-24 (L-610), read on
# Note+: the paper: "Published in Geophysical Research Letters 47 (2020)".

MERCURY_CRUST_THICKNESS_BEUTHE_THIN_KM = 25
# Unit: km
# Status: measured V_SOURCED 2026-12-16 -- the figure the study prints,
# Status+: one of its alternative models, not an observation
# Figures: 2
# Read: as MERCURY_CRUST_THICKNESS_BEUTHE_DEFAULT_KM.
# Source: as MERCURY_CRUST_THICKNESS_BEUTHE_DEFAULT_KM.
# Note: printed by ME-5b.

MERCURY_CRUST_THICKNESS_BEUTHE_THICK_KM = 45
# Unit: km
# Status: measured V_SOURCED 2026-12-16 -- the figure the study prints,
# Status+: one of its alternative models, not an observation
# Figures: 2
# Read: as MERCURY_CRUST_THICKNESS_BEUTHE_DEFAULT_KM.
# Source: as MERCURY_CRUST_THICKNESS_BEUTHE_DEFAULT_KM.
# Note: printed by ME-5b.

# Mercury's orbit, its mass and its sodium tail (L-529, L-177; 2026-12-25).
# The Hill sphere's two sizes are worked out from these beside Earth's,
# below, where GM_SUN_SI is defined.

MERCURY_GM_KM3_S2 = 22031.868551
# Unit: km3_s2
# Status: measured V_SOURCED 2026-12-25
# Figures: 11
# Read: JPL "Astrodynamic Parameters", table "Planetary Masses", GM (km^3
# Read+: s^-2), row Mercury: "22031.868551", 2026-12-25, Claude Opus 5.6.
# Source: JPL Solar System Dynamics, "Astrodynamic Parameters", Planetary
# Source+: Masses, from the planetary ephemeris DE440: Mercury's GM,
# Source+: https://ssd.jpl.nasa.gov/astro_par.html

MERCURY_SEMI_MAJOR_AXIS_AU = 0.38709927
# Unit: au
# Status: measured V_SOURCED 2026-12-25
# Figures: 8
# Read: JPL "Approximate Positions of the Planets", Table 1, valid 1800 AD -
# Read+: 2050 AD, row Mercury, a: "0.38709927", 2026-12-25, Claude Opus 5.6.
# Source: JPL Solar System Dynamics, "Approximate Positions of the Planets",
# Source+: Table 1: Mercury's semi-major axis and eccentricity,
# Source+: https://ssd.jpl.nasa.gov/planets/approx_pos.html
# Note: JPL's fit over 1800 to 2050, not the orbit of one day. The two
# Note+: Hill sphere sizes it gives agree with Horizons' closest approach of
# Note+: Nov 10, 2026 within 2 km of the sphere's size.

MERCURY_ECCENTRICITY = 0.20563593
# Unit: length_ratio
# Status: measured V_SOURCED 2026-12-25
# Figures: 8
# Read: as MERCURY_SEMI_MAJOR_AXIS_AU, column e: "0.20563593", 2026-12-25,
# Read+: Claude Opus 5.6.
# Source: as MERCURY_SEMI_MAJOR_AXIS_AU.

MERCURY_SODIUM_TAIL_LONGEST_RADII = 1400
# Unit: length_ratio
# Status: measured V_SOURCED 2026-12-25
# Figures: 2 -- the paper prints "~1400 Mercury radii" and "3.4 x 10^6 km".
# Read: Baumgardner et al. 2008, the paper itself, section 2.2, paragraph 13:
# Read+: "simple geometry can be used to convert the ~1.5 degree angular
# Read+: length of the tail to ~3.4 x 10^6 km or a remarkable ~1400 Mercury
# Read+: radii"; the image is of May 30, 2007. 2026-12-25, Claude Opus 5.6.
# Source: Baumgardner, J., Wilson, J. and Mendillo, M. 2008, "Imaging the
# Source+: Sources and Full Extent of the Sodium Tail of the Planet Mercury",
# Source+: Geophysical Research Letters 35, L03201,
# Source+: https://web.archive.org/web/20240707031044/http://sirius.bu.edu/people/2007GL032337.pdf
# Note: the Internet Archive's copy; the authors' own page,
# Note+: sirius.bu.edu/people/2007GL032337.pdf, did not answer that day.

MERCURY_SODIUM_TAIL_LONGEST_KM = MERCURY_SODIUM_TAIL_LONGEST_RADII * MERCURY_RADIUS_KM
# Unit: km
# Status: derived -- inherits MERCURY_SODIUM_TAIL_LONGEST_RADII, MERCURY_RADIUS_KM
# Figures: 2 -- set by MERCURY_SODIUM_TAIL_LONGEST_RADII.
# Derived: 1400 x 2439.4 km = 3,400,000 km, as the paper prints.
# Note: the orrery draws the tail at this length.

MERCURY_SODIUM_TAIL_2008_LIMIT_RADII = 120
# Unit: length_ratio
# Status: measured V_SOURCED 2026-12-25
# Figures: 2
# Read: Schmidt et al. 2010, abstract, NASA's record: "no tail was observed
# Read+: extending beyond 120 R(sub m) during the January 2008 MESSENGER
# Read+: Fly-by period, or during a similar orbital phase of Mercury in July
# Read+: 2008." 2026-12-25, Claude Opus 5.6.
# Source: Schmidt, C. et al. 2010, "Orbital Effects on Mercury's Escaping
# Source+: Sodium Exosphere", https://ntrs.nasa.gov/citations/20100037201
# Note: not a length: no tail was seen past it that month.

MERCURY_SODIUM_TAIL_2008_LIMIT_KM = MERCURY_SODIUM_TAIL_2008_LIMIT_RADII * MERCURY_RADIUS_KM
# Unit: km
# Status: derived -- inherits MERCURY_SODIUM_TAIL_2008_LIMIT_RADII, MERCURY_RADIUS_KM
# Figures: 2 -- set by MERCURY_SODIUM_TAIL_2008_LIMIT_RADII.
# Derived: 120 x 2439.4 km = 290,000 km.

MERCURY_SODIUM_TAIL_WIDTH_KM = 20000
# Unit: km
# Status: measured V_SOURCED 2026-12-25
# Figures: 1 -- the source prints "about 20,000 km".
# Read: Potter, Killen and Morgan 2002, the meeting abstract: "On June 05,
# Read+: 2000 and April 25, 2002 we mapped the cross-sectional extent of the
# Read+: tail at a distance of about 17,500 km downstream. At this distance,
# Read+: the half-power full-width of the emission was about 20,000 km."
# Read+: 2026-12-25, Claude Opus 5.6.
# Source: Potter, A.E., Killen, R.M. and Morgan, T.H. 2002, the sodium tail
# Source+: of Mercury, American Astronomical Society, Division for Planetary
# Source+: Sciences meeting 34, abstract 8.01,
# Source+: https://aasarchives.blob.core.windows.net/archives/BAAS/v34n3/dps2002/129.htm
# Note: the full width at half the brightness, at the distance in
# Note+: MERCURY_SODIUM_TAIL_WIDTH_AT_KM.

MERCURY_SODIUM_TAIL_WIDTH_AT_KM = 17500
# Unit: km
# Status: measured V_SOURCED 2026-12-25
# Figures: 3 -- the source prints "about 17,500 km".
# Read: as MERCURY_SODIUM_TAIL_WIDTH_KM.
# Source: as MERCURY_SODIUM_TAIL_WIDTH_KM.

MERCURY_SODIUM_TAIL_SIDE_RADII = 35
# Unit: length_ratio
# Status: measured V_SOURCED 2026-12-25
# Figures: 2
# Read: Baumgardner et al. 2008, section 2.2, paragraph 14, of the cross-tail
# Read+: profiles of Figure 2: "At such distances, the cross tail extent is a
# Read+: fairly uniform +/-35 RM." 2026-12-25, Claude Opus 5.6.
# Source: as MERCURY_SODIUM_TAIL_LONGEST_RADII.
# Note: how far the faint sides reach from the tail's middle, each way.

MERCURY_SODIUM_TAIL_SIDE_KM = MERCURY_SODIUM_TAIL_SIDE_RADII * MERCURY_RADIUS_KM
# Unit: km
# Status: derived -- inherits MERCURY_SODIUM_TAIL_SIDE_RADII, MERCURY_RADIUS_KM
# Figures: 2 -- set by MERCURY_SODIUM_TAIL_SIDE_RADII.
# Derived: 35 x 2439.4 km = 85,000 km.
# Note: the shape between the two width measurements is a drawing choice
# Note+: (Tony, 2026-12-25, choice 2): create_mercury_sodium_tail has it.

# Venus ------------------------------------------------------------------------

VENUS_SURFACE_TEMPERATURE_K = 730.9
# Unit: k
# Status: measured V_SOURCED 2026-12-16
# Figures: 4
# Read: NMSU Planetary Atmosphere's Datasets, "Venus Temperature and
# Read+: Pressure", the text file's lowest row, "0.00 .9216E+02 730.9
# Read+: .6528E+02" (km, bars, K, kg/m3), its note: "Altitudes are relative
# Read+: to the sounder probe landing site."; the page's source: Seiff et
# Read+: al. 1980, 2026-12-16, Claude Opus 5.5.
# Source: NMSU Planetary Atmosphere's Datasets, "Venus Temperature and
# Source+: Pressure", lowest row of the Pioneer Venus sounder probe's table:
# Source+: 730.9 K at 92.16 bar, from Seiff, A. et al. 1980, "Measurements
# Source+: of Thermal Structure and Thermal Contrasts in the Atmosphere of
# Source+: Venus and Related Dynamical Observations: Results from the Four
# Source+: Pioneer Venus Probes", Journal of Geophysical Research 85,
# Source+: https://atmos.nmsu.edu/planetary_datasets/venus_temppres.html
# Note: printed by VE-4a. The table gives no uncertainty and does not say
# Note+: how its lowest rows were obtained, so the words do not say
# Note+: "measured" (Tony's ruling with Venus's words, Dec 15).

VENUS_SURFACE_PRESSURE_BAR = 92.16
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: 4
# Read: as VENUS_SURFACE_TEMPERATURE_K, the same row: ".9216E+02" bars.
# Source: as VENUS_SURFACE_TEMPERATURE_K.
# Note: printed by VE-4a.

VENUS_CRUST_THICKNESS_LOW_KM = 8
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 1
# Read: MIT DSpace record of James et al., "Crustal thickness and support
# Read+: of topography on Venus", abstract: "The mean thickness of the crust
# Read+: is constrained to a range of 8-25 km, somewhat lower than previous
# Read+: estimates", 2026-12-16, Claude Opus 5.5.
# Source: James, P.B., Zuber, M.T. and Phillips, R.J. 2013, "Crustal
# Source+: thickness and support of topography on Venus", Journal of
# Source+: Geophysical Research: Planets: a mean crustal thickness of 8 to
# Source+: 25 km, https://dspace.mit.edu/handle/1721.1/85638
# Note: printed by VE-4c. A worked-out figure; the words stand it under
# Note+: "what we infer".

VENUS_CRUST_THICKNESS_HIGH_KM = 25
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 2
# Read: as VENUS_CRUST_THICKNESS_LOW_KM.
# Source: as VENUS_CRUST_THICKNESS_LOW_KM.
# Note: printed by VE-4c.

# Mars -------------------------------------------------------------------------

MARS_MOLA_SHAPE_ACCURACY_M = 1
# Unit: m
# Status: measured V_SOURCED 2026-12-16
# Figures: 1 -- the source writes "~1 m".
# Read: CaltechAUTHORS record of "Mars Orbiter Laser Altimeter: Experiment
# Read+: summary after the first year of global mapping of Mars", abstract:
# Read+: "The altimeter measurements have been converted to both" ...
# Read+: "models for the topography and shape of Mars that have" ...
# Read+: "vertical and radial accuracies of ~1 m with respect to the
# Read+: planet's center of mass", 2026-12-16, Claude Opus 5.5.
# Source: Smith, D.E. et al. 2001, "Mars Orbiter Laser Altimeter:
# Source+: Experiment summary after the first year of global mapping of
# Source+: Mars", Journal of Geophysical Research: models of Mars's
# Source+: topography and shape with vertical and radial accuracies of
# Source+: about 1 m, https://authors.library.caltech.edu/27881
# Note: printed by MA-3b.

MARS_EQUATOR_RADIUS_MIN_KM = 3390.219
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 7
# Read: PDS Geosciences, MOLA PEDR data set catalog (pedrds.cat): "the
# Read+: radius of Mars at the equator varies from 3390.219 to 3411.522 km,
# Read+: with mean 3396.195 km", 2026-12-16, Claude Opus 5.5.
# Source: NASA Planetary Data System, Geosciences Node, Mars Global
# Source+: Surveyor MOLA Precision Experiment Data Record catalog: the radius
# Source+: of Mars at the equator varies from 3390.219 to 3411.522 km, with
# Source+: mean 3396.195 km,
# Source+: https://pds-geosciences.wustl.edu/mgs/mgs-m-mola-5-iegdr-l3-v2/mgsl_2xxx/catalog/pedrds.cat
# Note: printed by MA-4a.

MARS_EQUATOR_RADIUS_MAX_KM = 3411.522
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 7
# Read: as MARS_EQUATOR_RADIUS_MIN_KM.
# Source: as MARS_EQUATOR_RADIUS_MIN_KM.
# Note: printed by MA-4a.

MARS_EQUATOR_RADIUS_MEAN_KM = 3396.195
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 7
# Read: as MARS_EQUATOR_RADIUS_MIN_KM.
# Source: as MARS_EQUATOR_RADIUS_MIN_KM.
# Note: printed by MA-4a. The mean of MOLA's equatorial radii, not the
# Note+: IAU's reference figure MARS_RADIUS_KM, which the drawing uses.

MARS_CRUST_THICKNESS_INSIGHT_SECOND_KM = 20
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 2 -- uncertainty 5 km.
# Read: Europe PMC's record of PubMed 34437117, Knapmeyer-Endrun et al.,
# Read+: "Thickness and structure of the martian crust from InSight seismic
# Read+: data", abstract: "If the second interface is the boundary of the
# Read+: crust, the thickness is 20 +/- 5 kilometers, whereas if the third
# Read+: interface is the boundary, the thickness is 39 +/- 8 kilometers.",
# Read+: 2026-12-16, Claude Opus 5.5.
# Source: Knapmeyer-Endrun, B. et al. 2021, "Thickness and structure of the
# Source+: martian crust from InSight seismic data", Science 373: beneath
# Source+: InSight's landing site, 20 +/- 5 km if the second interface is
# Source+: the crust's base, 39 +/- 8 km if the third is,
# Source+: https://pubmed.ncbi.nlm.nih.gov/34437117/
# Note: printed by MA-5b.

MARS_CRUST_THICKNESS_INSIGHT_THIRD_KM = 39
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 2 -- uncertainty 8 km.
# Read: as MARS_CRUST_THICKNESS_INSIGHT_SECOND_KM.
# Source: as MARS_CRUST_THICKNESS_INSIGHT_SECOND_KM.
# Note: printed by MA-5b.

MARS_CRUST_THICKNESS_AVERAGE_LOW_KM = 24
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 2
# Read: as MARS_CRUST_THICKNESS_INSIGHT_SECOND_KM, the abstract: "Global
# Read+: maps of gravity and topography allow extrapolation of this point
# Read+: measurement to the whole planet, showing that the average
# Read+: thickness of the martian crust lies between 24 and 72 kilometers."
# Source: Knapmeyer-Endrun, B. et al. 2021, "Thickness and structure of the
# Source+: martian crust from InSight seismic data", Science 373: the average
# Source+: thickness of the martian crust lies between 24 and 72 km,
# Source+: https://pubmed.ncbi.nlm.nih.gov/34437117/
# Note: printed by MA-4b.

MARS_CRUST_THICKNESS_AVERAGE_HIGH_KM = 72
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 2
# Read: as MARS_CRUST_THICKNESS_AVERAGE_LOW_KM.
# Source: as MARS_CRUST_THICKNESS_AVERAGE_LOW_KM.
# Note: printed by MA-4b.

# Pluto ------------------------------------------------------------------------

PLUTO_SP_MOUNTAIN_BLOCK_WIDTH_KM = 40
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 1 -- "up to 40 km", a bound written to the ten.
# Read: arXiv 1604.05702 (the PDF), Moore et al., "The Geology of Pluto and
# Read+: Charon Through the Eyes of New Horizons": "A discontinuous chain of
# Read+: mountains, consisting of discrete angular blocks with apparently
# Read+: random orientations and sizes up to 40 km across and 5 km high,
# Read+: extends for hundreds of km along the west margin of SP.",
# Read+: 2026-12-16, Claude Opus 5.5.
# Source: Moore, J.M. et al. 2016, "The Geology of Pluto and Charon Through
# Source+: the Eyes of New Horizons": angular blocks up to 40 km across and 5
# Source+: km high along the west margin of Sputnik Planitia,
# Source+: https://arxiv.org/abs/1604.05702
# Note: printed by PL-4a.

PLUTO_SP_MOUNTAIN_BLOCK_HEIGHT_KM = 5
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 1
# Read: as PLUTO_SP_MOUNTAIN_BLOCK_WIDTH_KM.
# Source: as PLUTO_SP_MOUNTAIN_BLOCK_WIDTH_KM.
# Note: printed by PL-4a.

PLUTO_SP_SURFACE_AGE_MAX_MYR = 10
# Unit: myr
# Status: measured V_SOURCED 2026-12-16
# Figures: 1 -- an order-of-magnitude bound.
# Read: PubMed Central PMC4720356, Trilling, "The Surface Age of Sputnik
# Read+: Planum, Pluto, Must Be Less than 10 Million Years": "an order of
# Read+: magnitude estimate that the surface age of Sputnik Planum must be
# Read+: less than 10 million years", 2026-12-16, Claude Opus 5.5.
# Source: Trilling, D.E. 2016, "The Surface Age of Sputnik Planum, Pluto,
# Source+: Must Be Less than 10 Million Years": an order of magnitude
# Source+: estimate,
# Source+: https://pmc.ncbi.nlm.nih.gov/articles/PMC4720356/
# Note: printed by PL-5a, in millions of years. The year was added
# Note+: 2026-12-24 (L-610), read on the paper: "Published: January 20,
# Note+: 2016", PLoS ONE 11(1).

PLUTO_SP_CELL_WIDTH_LOW_KM = 10
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 1 -- "about 10 to 40 kilometres".
# Read: Europe PMC's record of PubMed 27251279, McKinnon et al.,
# Read+: "Convection in a volatile nitrogen-ice-rich layer drives Pluto's
# Read+: geological vigour", abstract: "organized into cells or polygons,
# Read+: typically about 10 to 40 kilometres across", 2026-12-16, Claude
# Read+: Opus 5.5.
# Source: McKinnon, W.B. et al. 2016, "Convection in a volatile
# Source+: nitrogen-ice-rich layer drives Pluto's geological vigour", Nature
# Source+: 534: cells or polygons typically about 10 to 40 kilometres across,
# Source+: https://pubmed.ncbi.nlm.nih.gov/27251279/
# Note: printed by PL-5b, as "kilometers" in the words (US spelling).

PLUTO_SP_CELL_WIDTH_HIGH_KM = 40
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 1
# Read: as PLUTO_SP_CELL_WIDTH_LOW_KM.
# Source: as PLUTO_SP_CELL_WIDTH_LOW_KM.
# Note: printed by PL-5b.

PLUTO_SP_NO_OCEAN_NITROGEN_LAYER_KM = 40
# Unit: km
# Status: measured V_SOURCED 2026-12-16 -- the figure the study prints, a
# Status+: bound it works out, not an observation
# Figures: 1 -- the source writes "(>40 km)".
# Read: arXiv 1903.05574 (the PDF), Nimmo et al., "Reorientation of Sputnik
# Read+: Planitia implies a Subsurface Ocean on Pluto": "Without a subsurface
# Read+: ocean a positive gravity anomaly requires an implausibly thick N2
# Read+: layer (>40 km).", 2026-12-16, Claude Opus 5.5.
# Source: Nimmo, F. et al. 2016, "Reorientation of Sputnik Planitia implies a
# Source+: Subsurface Ocean on Pluto": without an ocean, a nitrogen layer more
# Source+: than 40 km thick, https://arxiv.org/abs/1903.05574
# Note: printed by PL-5e. The year was added 2026-12-24 (L-610), read on
# Note+: the paper's arXiv record: "Nature, 540, 94-96 (2016)".

# The giants -------------------------------------------------------------------

GIANT_RADIUS_LEVEL_BAR = 1
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: exact -- prints 1, the convention's own digit. The level a
# Figures+: giant's radius is given at is DEFINED, not measured.
# Read: Archinal et al. 2018, text: "The radii and axes of the large
# Read+: gaseous planets, Jupiter, Saturn, Uranus, and Neptune in Table 4
# Read+: refer to a one-bar-pressure surface"; Table 4 note (c): "The radii
# Read+: correspond to a one-bar surface", 2026-12-16, Claude Opus 5.5.
# Source: Archinal, B.A. et al. 2018, "Report of the IAU Working Group on
# Source+: Cartographic Coordinates and Rotational Elements: 2015", Celest.
# Source+: Mech. Dyn. Astr. 130:22: the giants' radii refer to a
# Source+: one-bar-pressure surface, https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/files/WGCCRE2015reprint.pdf
# Note: printed wherever the giants' words say "1 bar" (GI-1b, JU-5a,
# Note+: JU-5c, SA-5b, SA-5d, NE-5a).

GIANT_OCCULTATION_LEVEL_MBAR = 100
# Unit: mbar
# Status: measured V_SOURCED 2026-12-16
# Figures: exact -- prints 3, the level the sources name.
# Read: arXiv 1103.3450 (the PDF), Helled, "Jupiter's Occultation Radii:
# Read+: Implications for its Internal Dynamics": "The advantage in using
# Read+: the 100 mbar level is that radio occultation data refer directly
# Read+: to this pressure-level"; arXiv 1304.4707 (the PDF), Nettelmann et
# Read+: al.: "Although the Voyager I, II, and Pioneer 11 observational data
# Read+: refer to the isobar-surface at 100 mbar", 2026-12-16, Claude Opus
# Read+: 5.5.
# Source: Helled, R. 2011, "Jupiter's Occultation Radii: Implications for
# Source+: its Internal Dynamics": radio occultation data refer directly to
# Source+: the 100 mbar level, https://arxiv.org/abs/1103.3450
# Also: Nettelmann, N. et al. 2013, "Saturn layered structure and
# Also+: homogeneous evolution models with different EOSs", the same level
# Also+: for Saturn, https://arxiv.org/abs/1304.4707
# Note: printed by JU-5a and SA-5d.

# Jupiter ----------------------------------------------------------------------

JUPITER_1BAR_TEMPERATURE_VOYAGER_K = 165
# Unit: k
# Status: measured V_SOURCED 2026-12-16
# Figures: 3 -- uncertainty 5 K.
# Read: EarthRef ERR 27971, Lindal et al. 1981, "The atmosphere of Jupiter:
# Read+: an analysis of the Voyager radio occulation measurements",
# Read+: abstract: "At the 1000-mbar level, the temperature was 165+/-5 K"
# Read+: (the page renders the sign as a replacement character),
# Read+: 2026-12-16, Claude Opus 5.5.
# Source: Lindal, G.F. et al. 1981, "The atmosphere of Jupiter: an analysis
# Source+: of the Voyager radio occulation measurements", Journal of
# Source+: Geophysical Research 86: at the 1000-mbar level, 165 +/- 5 K,
# Source+: https://earthref.org/ERR/27971/
# Note: printed by JU-4a. The title's "occulation" is the record's own.

JUPITER_1BAR_TEMPERATURE_GALILEO_K = 166.1
# Unit: k
# Status: measured V_SOURCED 2026-12-16
# Figures: 4 -- uncertainty 0.8 K.
# Read: arXiv 2302.07656 (the PDF), Miguel and Vazan, "Interior and
# Read+: Evolution of the Giant Planets": "in situ measurements of the
# Read+: Galileo probe in" ... "one of Jupiter's dry spots located at a
# Read+: latitude of 6.57" ... "gave a temperature at 1 bar of T1bar = 166.1
# Read+: +/- 0.8 K [90]", [90] being Seiff et al. 1998, 2026-12-16, Claude
# Read+: Opus 5.5.
# Source: Miguel, Y. and Vazan, A. 2023, "Interior and Evolution of the
# Source+: Giant Planets", a review: the Galileo probe's 166.1 +/- 0.8 K at
# Source+: 1 bar, in one of Jupiter's dry spots (from Seiff et al. 1998),
# Source+: https://arxiv.org/abs/2302.07656
# Note: printed by JU-4b.

JUPITER_GALILEO_CLOUD_HIGH_BAR = 0.55
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: 2
# Read: Atreya and Wong 2005, "Coupled clouds and chemistry of the giant
# Read+: planets -- a case for multiprobes" (the author's PDF): "The
# Read+: Galileo Probe Nephelometer detected" ... "a tenuous cloud layer at
# Read+: 1.3 bar, and more tenuous ones at 1.6 bar and 0.55 bar" (Ragent
# Read+: et al., 1998), 2026-12-16, Claude Opus 5.5.
# Source: Atreya, S.K. and Wong, A.-S. 2005, "Coupled clouds and chemistry
# Source+: of the giant planets -- a case for multiprobes": the Galileo
# Source+: probe's nephelometer found tenuous cloud layers at 1.3, 1.6 and
# Source+: 0.55 bar (Ragent et al. 1998),
# Source+: https://public.websites.umich.edu/~atreya/Chapters/2005_JovianCloud_Multiprobes.pdf
# Note: printed by JU-4d.

JUPITER_GALILEO_CLOUD_MID_BAR = 1.3
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: 2
# Read: as JUPITER_GALILEO_CLOUD_HIGH_BAR.
# Source: as JUPITER_GALILEO_CLOUD_HIGH_BAR.
# Note: printed by JU-4d.

JUPITER_GALILEO_CLOUD_LOW_BAR = 1.6
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: 2
# Read: as JUPITER_GALILEO_CLOUD_HIGH_BAR.
# Source: as JUPITER_GALILEO_CLOUD_HIGH_BAR.
# Note: printed by JU-4d.

JUPITER_GALILEO_DEEP_TEMPERATURE_K = 429
# Unit: k
# Status: measured V_SOURCED 2026-12-16
# Figures: 3
# Read: EarthRef ERR 61065, Seiff et al. 1998, "Thermal structure of
# Read+: Jupiter's atmosphere near the edge of a 5-um hot spot in the north
# Read+: equatorial belt", abstract: "during entry and descent of the
# Read+: Galileo probe" ... "The deep atmosphere, which reached 429 K at 22
# Read+: bars", 2026-12-16, Claude Opus 5.5.
# Source: Seiff, A. et al. 1998, "Thermal structure of Jupiter's atmosphere
# Source+: near the edge of a 5-um hot spot in the north equatorial belt",
# Source+: Journal of Geophysical Research 103: the Galileo probe's deep
# Source+: atmosphere reached 429 K at 22 bars,
# Source+: https://earthref.org/ERR/61065/
# Note: printed by JU-4c.

JUPITER_GALILEO_DEEP_PRESSURE_BAR = 22
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: 2
# Read: as JUPITER_GALILEO_DEEP_TEMPERATURE_K.
# Source: as JUPITER_GALILEO_DEEP_TEMPERATURE_K.
# Note: printed by JU-4c.

JUPITER_1BAR_TEMPERATURE_VOYAGER1_A_K = 170.3
# Unit: k
# Status: measured V_SOURCED 2026-12-16
# Figures: 4 -- uncertainty 3.8 K.
# Read: arXiv 2302.07656 (the PDF), Miguel and Vazan: "a recent
# Read+: reassessment of the Voyager 1 radio occultation measurements gave a
# Read+: value of T1bar = 170.3 +/- 3.8 K" and 167.3 +/- 3.8 K at a second
# Read+: place, 2026-12-16, Claude Opus 5.5.
# Source: Miguel, Y. and Vazan, A. 2023, "Interior and Evolution of the
# Source+: Giant Planets", a review: a reassessment of Voyager 1's radio
# Source+: occultation gives 170.3 +/- 3.8 K and 167.3 +/- 3.8 K at 1 bar,
# Source+: https://arxiv.org/abs/2302.07656
# Note: printed by JU-5b.

JUPITER_1BAR_TEMPERATURE_VOYAGER1_B_K = 167.3
# Unit: k
# Status: measured V_SOURCED 2026-12-16
# Figures: 4 -- uncertainty 3.8 K.
# Read: as JUPITER_1BAR_TEMPERATURE_VOYAGER1_A_K.
# Source: as JUPITER_1BAR_TEMPERATURE_VOYAGER1_A_K.
# Note: printed by JU-5b.

JUPITER_1BAR_HELIUM_CORRECTION_K = 5
# Unit: k
# Status: measured V_SOURCED 2026-12-16 -- the figure the paper prints,
# Status+: a change it works out, not an observation
# Figures: 1 -- "about 5 K"; the PDF's text renders the sign before the
# Figures+: number as "?".
# Read: arXiv astro-ph/0502068 (the PDF), Guillot, "The Interiors of Giant
# Read+: Planets: Models and Outstanding Questions": "the 1 bar temperatures
# Read+: listed in table 2 are retrieved from radio-occultation measurements
# Read+: using a helium to hydrogen ratio which, at least in the case of
# Read+: Jupiter and Saturn, was shown to be incorrect. The new values of Y
# Read+: are found to lead to increased temperatures by ? 5 K in Jupiter",
# Read+: 2026-12-16, Claude Opus 5.5.
# Source: Guillot, T. 2005, "The Interiors of Giant Planets: Models and
# Source+: Outstanding Questions", Annual Review of Earth and Planetary
# Source+: Sciences: corrected helium ratios raise Jupiter's 1 bar
# Source+: temperature by about 5 K, https://arxiv.org/abs/astro-ph/0502068
# Note: printed by JU-5c.

# Saturn -----------------------------------------------------------------------

SATURN_POLAR_RADIUS_KM = 54364
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 5 -- uncertainty 10 km.
# Read: Archinal et al. 2018, Table 4, Saturn, Polar radius "54364 +/-
# Read+: 10", 2026-12-16, Claude Opus 5.5.
# Source: Archinal, B.A. et al. 2018, "Report of the IAU Working Group on
# Source+: Cartographic Coordinates and Rotational Elements: 2015", Celest.
# Source+: Mech. Dyn. Astr. 130:22, Table 4: Saturn's polar radius at the
# Source+: one-bar surface, 54364 +/- 10 km, https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/files/WGCCRE2015reprint.pdf
# Note: printed by SA-3a.

SATURN_1BAR_TEMPERATURE_K = 135
# Unit: k
# Status: measured V_SOURCED 2026-12-16
# Figures: 3
# Read: arXiv 1304.4707 (the PDF), Nettelmann et al.: "Saturn's atmospheric
# Read+: temperature was determined to be 135 +/- 4 K at the 1 bar level and
# Read+: 145 +/- 4 K at 1.3 bars (Lindal et al., 1985)"; arXiv 2302.07656,
# Read+: Miguel and Vazan: "For Saturn, Voyager occultations give T1bar =
# Read+: 135 +/- 5 K [27]", 2026-12-16, Claude Opus 5.5.
# Source: Nettelmann, N. et al. 2013, "Saturn layered structure and
# Source+: homogeneous evolution models with different EOSs": 135 K at the 1
# Source+: bar level, from Voyager's radio occultation (Lindal et al. 1985),
# Source+: https://arxiv.org/abs/1304.4707
# Note: printed by SA-4a and SA-5c. Held 2 of the words file: the two
# Note+: reviews give the uncertainty as 4 K and 5 K, and the measuring work
# Note+: was not reached, so this row states none and the words print none.

SATURN_1BAR_TEMPERATURE_MILITZER_K = 142.7
# Unit: k
# Status: measured V_SOURCED 2026-12-16 -- the figure the paper prints,
# Status+: its model's chosen value, not an observation
# Figures: 4
# Read: arXiv 1905.08907 (the PDF), Militzer et al., "Models of Saturn's
# Read+: Interior Constructed with Accelerated Concentric Maclaurin Spheroid
# Read+: Method": "chosen to be consistent with the observed temperature
# Read+: 142.7 K at 1 bar"; arXiv 2304.09215, Fortney et al.: "Militzer et
# Read+: al. (2019) use 143 K after correcting the 135 K value from Lindal
# Read+: (1992) for a change in (very uncertain) helium abundance",
# Read+: 2026-12-16, Claude Opus 5.5.
# Source: Militzer, B. et al. 2019, "Models of Saturn's Interior Constructed
# Source+: with Accelerated Concentric Maclaurin Spheroid Method": 142.7 K at
# Source+: 1 bar, https://arxiv.org/abs/1905.08907
# Also: Fortney, J.J. et al. 2023, "Saturn's Interior After the Cassini
# Also+: Grand Finale", https://arxiv.org/abs/2304.09215
# Note: printed by SA-5c.

# Uranus -----------------------------------------------------------------------

URANUS_POLAR_RADIUS_KM = 24973
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 5 -- uncertainty 20 km.
# Read: Archinal et al. 2018, Table 4, Uranus, Polar radius "24973 +/-
# Read+: 20", 2026-12-16, Claude Opus 5.5.
# Source: Archinal, B.A. et al. 2018, "Report of the IAU Working Group on
# Source+: Cartographic Coordinates and Rotational Elements: 2015", Celest.
# Source+: Mech. Dyn. Astr. 130:22, Table 4: Uranus's polar radius at the
# Source+: one-bar surface, 24973 +/- 20 km, https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/files/WGCCRE2015reprint.pdf
# Note: printed by UR-3a.

URANUS_1BAR_TEMPERATURE_K = 76
# Unit: k
# Status: measured V_SOURCED 2026-12-16
# Figures: 2 -- uncertainty 2 K.
# Read: arXiv 2302.07656 (the PDF), Miguel and Vazan: "radio occultations
# Read+: with Voyager 2 indicate that Uranus and Neptune have values of
# Read+: T1bar = 76 +/- 2 K" and 72 +/- 2 K, 2026-12-16, Claude Opus 5.5.
# Source: Miguel, Y. and Vazan, A. 2023, "Interior and Evolution of the
# Source+: Giant Planets", a review: Voyager 2's radio occultations give 76
# Source+: +/- 2 K at 1 bar for Uranus and 72 +/- 2 K for Neptune,
# Source+: https://arxiv.org/abs/2302.07656
# Note: printed by UR-4a.

URANUS_TROPOPAUSE_PRESSURE_MBAR = 100
# Unit: mbar
# Status: measured V_SOURCED 2026-12-16
# Figures: 1 -- "near the 100-mbar level".
# Read: EarthRef ERR 30306, Lindal et al. 1987, "The atmosphere of Uranus:
# Read+: Results of radio occultation measurements with Voyager 2",
# Read+: abstract: "At the tropopause, which was observed near the 100-mbar
# Read+: level, the temperature is 53+/-1 K." (the page renders the sign as
# Read+: a replacement character), 2026-12-16, Claude Opus 5.5.
# Source: Lindal, G.F. et al. 1987, "The atmosphere of Uranus: Results of
# Source+: radio occultation measurements with Voyager 2", Journal of
# Source+: Geophysical Research 92: the tropopause, near the 100-mbar level,
# Source+: at 53 +/- 1 K, https://earthref.org/ERR/30306/
# Note: printed by UR-4c.

URANUS_TROPOPAUSE_TEMPERATURE_K = 53
# Unit: k
# Status: measured V_SOURCED 2026-12-16
# Figures: 2 -- uncertainty 1 K.
# Read: as URANUS_TROPOPAUSE_PRESSURE_MBAR.
# Source: as URANUS_TROPOPAUSE_PRESSURE_MBAR.
# Note: printed by UR-4c.

URANUS_METHANE_CLOUD_PRESSURE_BAR = 1.2
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: 2
# Read: as URANUS_TROPOPAUSE_PRESSURE_MBAR, the abstract: "consistent with
# Read+: the presence of a methane cloud layer centered at the 1.2-bar
# Read+: level".
# Source: Lindal, G.F. et al. 1987, "The atmosphere of Uranus: Results of
# Source+: radio occultation measurements with Voyager 2", Journal of
# Source+: Geophysical Research 92: a methane cloud layer centered at the
# Source+: 1.2-bar level, https://earthref.org/ERR/30306/
# Note: printed by UR-4b.

URANUS_ORTON_MATCH_LOW_BAR = 1
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: 1 -- "roughly 1 to 2 bars".
# Read: arXiv 1407.2120 (the PDF), Orton et al., "Mid-Infrared Spectroscopy
# Read+: of Uranus from the Spitzer Infrared Spectrometer: 1.": "The derived
# Read+: global-mean temperatures are warmer by several degrees than the
# Read+: radio-occultation profile"; "matches our standard model profile at
# Read+: pressures between roughly 1 to 2 bars"; "but not at pressures
# Read+: between 1 bar and 200 mbar", 2026-12-16, Claude Opus 5.5.
# Source: Orton, G.S. et al. 2014, "Mid-Infrared Spectroscopy of Uranus from
# Source+: the Spitzer Infrared Spectrometer: 1. Determination of the Mean
# Source+: Temperature Structure of the Upper Troposphere and Stratosphere":
# Source+: Voyager 2's "F" profile matches between roughly 1 and 2 bars, not
# Source+: between 1 bar and 200 mbar, https://arxiv.org/abs/1407.2120
# Note: printed by UR-5a.

URANUS_ORTON_MATCH_HIGH_BAR = 2
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: 1
# Read: as URANUS_ORTON_MATCH_LOW_BAR.
# Source: as URANUS_ORTON_MATCH_LOW_BAR.
# Note: printed by UR-5a.

URANUS_ORTON_MISMATCH_BOTTOM_BAR = 1
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: 1
# Read: as URANUS_ORTON_MATCH_LOW_BAR.
# Source: as URANUS_ORTON_MATCH_LOW_BAR.
# Note: printed by UR-5a, "between 1 bar and 200 millibar".

URANUS_ORTON_MISMATCH_TOP_MBAR = 200
# Unit: mbar
# Status: measured V_SOURCED 2026-12-16
# Figures: 1
# Read: as URANUS_ORTON_MATCH_LOW_BAR.
# Source: as URANUS_ORTON_MATCH_LOW_BAR.
# Note: printed by UR-5a.

URANUS_H2S_CLOUD_LOW_BAR = 2
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: 1
# Read: arXiv 2105.06377 (the PDF), Fletcher, "The Atmosphere of Uranus
# Read+: (Oxford Research Encyclopedia of Planetary Science)": "Condensation
# Read+: of H2S ice therefore forms an important cloud deck near 2-4
# Read+: bars.", 2026-12-16, Claude Opus 5.5.
# Source: Fletcher, L.N. 2021, "The Atmosphere of Uranus", Oxford Research
# Source+: Encyclopedia of Planetary Science: hydrogen sulfide ice forms an
# Source+: important cloud deck near 2-4 bars, https://arxiv.org/abs/2105.06377
# Note: printed by UR-5b.

URANUS_H2S_CLOUD_HIGH_BAR = 4
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: 1
# Read: as URANUS_H2S_CLOUD_LOW_BAR.
# Source: as URANUS_H2S_CLOUD_LOW_BAR.
# Note: printed by UR-5b.

# Neptune ----------------------------------------------------------------------

NEPTUNE_POLAR_RADIUS_KM = 24341
# Unit: km
# Status: measured V_SOURCED 2026-12-16
# Figures: 5 -- uncertainty 30 km.
# Read: EarthRef ERR 11978, Lindal et al. 1990, abstract: "The 1 bar
# Read+: isobaric surface has an equatorial radius of 24,764+/-15 km and a
# Read+: polar radius of 24,341+/-30 km."; Archinal et al. 2018, Table 4,
# Read+: Neptune, Polar radius "24341 +/- 30", 2026-12-16, Claude Opus 5.5.
# Source: Lindal, G.F. et al. 1990, "The atmosphere of Neptune: Results of
# Source+: radio occultation measurements with the Voyager 2 spacecraft",
# Source+: Geophysical Research Letters 17: the 1 bar surface's polar radius,
# Source+: 24,341 +/- 30 km, https://earthref.org/ERR/11978/
# Note: printed by NE-3a.

NEPTUNE_1BAR_TEMPERATURE_K = 72
# Unit: k
# Status: measured V_SOURCED 2026-12-16
# Figures: 2 -- uncertainty 2 K.
# Read: as URANUS_1BAR_TEMPERATURE_K.
# Source: as URANUS_1BAR_TEMPERATURE_K.
# Note: printed by NE-4a.

NEPTUNE_CLOUD_WIND_EAST_M_S = 20
# Unit: m_s
# Status: measured V_SOURCED 2026-12-16
# Figures: 2
# Read: NASA Technical Reports Server 19890067149, Hammel et al., "Neptune's
# Read+: wind speeds obtained by tracking clouds in Voyager images",
# Read+: abstract: "range from 20 meters per second eastward to 325 meters
# Read+: per second westward"; "The wind speeds computed with respect to
# Read+: this radio period"; "the 16.05-hour period"; "deduced from
# Read+: Voyager's planetary radio astronomy experiment", 2026-12-16,
# Read+: Claude Opus 5.5.
# Source: Hammel, H.B. et al. 1989, "Neptune's wind speeds obtained by
# Source+: tracking clouds in Voyager images": from 20 meters per second
# Source+: eastward to 325 meters per second westward, computed with respect
# Source+: to the 16.05-hour radio period,
# Source+: https://ntrs.nasa.gov/citations/19890067149
# Note: printed by NE-4b.

NEPTUNE_CLOUD_WIND_WEST_M_S = 325
# Unit: m_s
# Status: measured V_SOURCED 2026-12-16
# Figures: 3
# Read: as NEPTUNE_CLOUD_WIND_EAST_M_S.
# Source: as NEPTUNE_CLOUD_WIND_EAST_M_S.
# Note: printed by NE-4b.

NEPTUNE_RADIO_ROTATION_PERIOD_HOURS = 16.05
# Unit: hours
# Status: measured V_SOURCED 2026-12-16
# Figures: 4
# Read: as NEPTUNE_CLOUD_WIND_EAST_M_S.
# Source: as NEPTUNE_CLOUD_WIND_EAST_M_S.
# Note: printed by NE-4c: the period that study computed its speeds
# Note+: against, from Voyager's radio astronomy experiment.

NEPTUNE_METHANE_ICE_LAYER_BAR = 0.2
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: 1 -- the source writes "~0.2 bar".
# Read: arXiv 2201.04516 (ar5iv's page), Irwin et al., "Hazy blue worlds: A
# Read+: holistic aerosol model for Uranus and Neptune, including Dark
# Read+: Spots": "For Neptune, we find that we also need to add a thin layer
# Read+: of micron-sized methane ice particles at ~0.2 bar to explain the
# Read+: enhanced reflection at longer methane-absorbing wavelengths",
# Read+: 2026-12-16, Claude Opus 5.5.
# Source: Irwin, P.G.J. et al. 2022, "Hazy blue worlds: A holistic aerosol
# Source+: model for Uranus and Neptune, including Dark Spots": a thin layer
# Source+: of methane ice particles at about 0.2 bar on Neptune,
# Source+: https://arxiv.org/abs/2201.04516
# Note: printed by NE-5b.

NEPTUNE_H2S_CLOUD_LOW_BAR = 2.5
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: 2
# Read: arXiv 1812.05382 (the PDF), Irwin et al., "Probable detection of
# Read+: hydrogen sulphide (H2S) in Neptune's atmosphere": "the principal
# Read+: constituent of the 2.5 - 3.5-bar cloud is likely to be H2S ice",
# Read+: 2026-12-16, Claude Opus 5.5.
# Source: Irwin, P.G.J. et al. 2019, "Probable detection of hydrogen
# Source+: sulphide (H2S) in Neptune's atmosphere": the principal constituent
# Source+: of the 2.5 - 3.5-bar cloud is likely to be H2S ice,
# Source+: https://arxiv.org/abs/1812.05382
# Note: printed by NE-5b. The year was added 2026-12-24 (L-610), the
# Note+: journal's, read on the paper's arXiv record: "Icarus 321 (2019)
# Note+: 550-563" (posted there 13 Dec 2018).

NEPTUNE_H2S_CLOUD_HIGH_BAR = 3.5
# Unit: bar
# Status: measured V_SOURCED 2026-12-16
# Figures: 2
# Read: as NEPTUNE_H2S_CLOUD_LOW_BAR.
# Source: as NEPTUNE_H2S_CLOUD_LOW_BAR.
# Note: printed by NE-5b.
# --- end L-558 surfaces block --------------------------------------------------

BENNU_RADIUS_KM = 0.24503
# Source: Barnouin et al. 2019, Nature Geoscience 12:247, Table 1 --
# Source+: mean radius 245.03 +/- 0.08 m from OSIRIS-REx OLA and imaging
# Note: supersedes the pre-encounter radar shape model of Nolan et al.
# Note+: 2013, Icarus 226:629 (mean diameter 492 +/- 20 m, implying ~0.246
# Note+: km), which this row previously carried. The mission figure is
# Note+: independently derived, not a restatement of the radar result.
# Corrected: 2026-08-02 -- 0.262 -> 0.246 (prior value matched no published source)
# Corrected: 2026-08-20 -- 0.246 -> 0.24503 (OSIRIS-REx supersedes radar)
# Cross-checked: Claude 2026-08-02 -- Nolan et al. (worksheet_claude_constants_new.md)
# Review-note: a `Cross-checked: GPT 2026-08-02 -- OSIRIS-REx` leg was
#   removed here 2026-08-20. GPT REFUSED this row in that worksheet;
#   the row was then corrected in response. A verdict that causes an
#   edit is Resolved, not Cross-checked -- but Resolved did not exist
#   until L-200 (2026-08-17), so there was no correct leg to write at
#   the time. Recorded rather than treated as bad faith.
# Resolved: worksheet_claude-opus-5_pilot_constants_new_20260818.jsonl constants_new.py::BENNU_RADIUS_KM -- value superseded by OSIRIS-REx, misattributed OLA confirmation removed (L-210)

ERIS_RADIUS_KM = 1163
# Source: Volumetric mean (Sicardy et al. 2011 occultation)

HAUMEA_RADIUS_KM = 798
# Source: Ortiz et al. 2017, Nature 550:219 (stellar occultation) --
# Source+: semi-axes 1161 +/- 30, 852 +/- 4, 513 +/- 16 km
# Derived: volume-equivalent radius (1161 * 852 * 513)^(1/3) = 797.6 km,
# Derived+: rounded to 798. Ortiz publishes the semi-axes and no mean
# Derived+: radius, so this value is COMPUTED here rather than quoted.
# Note: VISUALIZATION VALUE, and the two shape solutions differ by ~11%
# Note+: in radius. Lockwood et al. 2014, Earth Moon Planets 111:127 publishes
# Note+: 715 km directly and is what JPL SSD adopted; the 2017 occultation is
# Note+: the only direct measurement. 798 is chosen for that reason.
# Review-note: an unsourced "1050x840x537 km -> geometric mean 779.5 km"
#   line was removed 2026-08-20. Those axes match NO published shape
#   model -- Lockwood gives 960x770x495, Ortiz 1161x852x513 -- yet the
#   779.5 computes correctly FROM them, so valid arithmetic on numbers
#   with no source left no trace a reader or scanner could catch.
#   Beware also the widespread secondary-source error of reading Ortiz's
#   semi-axes as full axes, which halves Haumea to ~399 km.
# Corrected: 2026-08-02 -- 816 -> 715 per JPL SSD (prior value matched neither axes nor database)
# Corrected: 2026-08-20 -- 715 -> 798 per the 2017 occultation
# Resolved: worksheet_claude-opus-5_pilot_constants_new_20260818.jsonl constants_new.py::HAUMEA_RADIUS_KM -- moved to the 2017 occultation solution, unsourced axes removed (L-210)
# Cross-checked: Claude 2026-08-02 -- JPL SSD (worksheet_claude_constants_new.md)
# Cross-checked: GPT 2026-08-02 -- JPL SSD (constants_new_citation_verification_gpt.md)

MAKEMAKE_RADIUS_KM = 715
# Source: Volumetric mean (Brown et al.)

ARROKOTH_RADIUS_KM = 9.1
# Source: Keane et al. 2022, JGR Planets (New Horizons shape model)
# Source+: Volume 3166 km^3 -> equivalent sphere radius 9.1 km
# Source+: Overall dims 35.95 x 19.90 x 9.75 km (bilobed contact binary)
# Source+: Corrected 2026-04-15 per Gemini review (was 0.0088 = 8.8 meters!)
# Corrected: 2026-08-02 -- 9.95 -> 9.1 per Keane shape model (prior dims were wrong)
# Cross-checked: Claude 2026-08-02 -- Keane et al. 2022 (worksheet_claude_constants_new.md)
# Cross-checked: GPT 2026-08-02 -- Keane et al. 2022 (constants_new_citation_verification_gpt.md)

CENTER_BODY_RADII = {       # km (equatorial for major bodies, volumetric for small)
    # L-162 (2026-07-29): all 17 named bodies now reference their own
    # named constant below instead of a raw literal -- Sun/Earth/Jupiter
    # were already named; Mercury through Arrokoth are newly promoted in
    # this pass. Planet 9 stays a raw literal -- model estimate, excluded
    # from promotion and from pinning per L-159.
    'Sun':      SUN_RADIUS_KM,
    'Mercury':  MERCURY_RADIUS_KM,
    'Venus':    VENUS_RADIUS_KM,
    'Earth':    EARTH_EQUATORIAL_RADIUS_KM,
    'Moon':     MOON_RADIUS_KM,
    'Mars':     MARS_RADIUS_KM,
    'Phobos':   PHOBOS_RADIUS_KM,
    'Jupiter':  JUPITER_EQUATORIAL_RADIUS_KM,
    'Saturn':   SATURN_RADIUS_KM,
    'Uranus':   URANUS_RADIUS_KM,
    'Neptune':  NEPTUNE_RADIUS_KM,
    'Pluto':    PLUTO_RADIUS_KM,
    'Bennu':    BENNU_RADIUS_KM,
    'Eris':     ERIS_RADIUS_KM,
    'Haumea':   HAUMEA_RADIUS_KM,
    'Makemake': MAKEMAKE_RADIUS_KM,
    'Arrokoth': ARROKOTH_RADIUS_KM,
    'Planet 9': 24000       # Model estimate (Batygin & Brown; 5-10 M_Earth assumption)
}

# L-431 (2026-10-11): the LAST fallback for showing a period. A period
# fetched with a body's elements and saved in data/osculating_cache.json
# comes first (orbital_period.py), and a hover that reaches this table
# says the value is typed. Its rows carry no source line: one class on
# L-431, not chased. The drawn orbits and the markers still read it until
# L-431's second build.
KNOWN_ORBITAL_PERIODS = {
    # Planets (converted from years to days)
    'Mercury':  87.969,      
    'Venus':    224.701,       
    'Earth':    365.256,       
    'Mars':     686.980,
    'Phobos':   0.319,        # JPL Horizons        
    'Jupiter':  4332.589,    
    'Saturn':   10759.22,   
    'Uranus':   30688.5,    
    'Neptune':  60189.0,   
    
    # Earth satellite
    'Moon': 27.321582,
    
    # Mars satellites
    'Phobos': 0.319,       # Verified from JPL
    'Deimos': 1.263,       # Verified from JPL
    
    # Jupiter satellites
    'Io': 1.769,           # 42.456 hours
    'Europa': 3.551,       # 85.224 hours
    'Ganymede': 7.155,     # 171.72 hours
    'Callisto': 16.689,    # 400.536 hours
    'Metis': 0.295,        # 7.08 hours
    'Adrastea': 0.298,     # 7.15 hours
    'Amalthea': 0.498,     # 11.95 hours
    'Thebe': 0.675,        # 16.20 hours
    
    # Saturn satellites
    'Mimas': 0.942,        # 22.61 hours
    'Enceladus': 1.370,    # 32.88 hours
    'Tethys': 1.888,       # 45.31 hours
    'Dione': 2.737,        # 65.69 hours
    'Rhea': 4.518,         # 108.43 hours
    'Titan': 15.945,       # 382.68 hours
    'Hyperion': 21.277,    # 510.65 hours
    'Iapetus': 79.331,     # 1903.94 hours
    'Phoebe': 550.56,      # 1.51 years
    'Pan': 0.575,          # 13.80 hours
    'Daphnis': 0.594,      # 14.26 hours
    'Atlas': 0.602,        # 14.45 hours
    'Prometheus': 0.616,   # 14.78 hours
    'Pandora': 0.631,      # 15.14 hours
    'Epimetheus': 0.694,   # 16.66 hours
    'Janus': 0.695,        # 16.68 hours
    
    # Uranus satellites
    'Miranda': 1.413,      # 33.91 hours
    'Ariel': 2.520,        # 60.48 hours
    'Umbriel': 4.144,      # 99.46 hours
    'Titania': 8.706,      # 208.94 hours
    'Oberon': 13.463,      # 323.11 hours
    'Puck': 0.762,         # 18.29 hours
    'Portia': 0.513,       # 12.31 hours
    'Mab': 0.923,          # 22.15 hours
    
    # Neptune satellites  
    'Triton': 5.877,       # 141.05 hours 
    'Despina': 0.335,      # 8.04 hours
    'Galatea': 0.429,      # 10.30 hours
    'Proteus': 1.122,      # 26.93 hours
    'Larissa': 0.555,      # 13.32 hours
    'Naiad': 0.294,        # 7.06 hours
    
    # Pluto satellites
    'Charon': 6.387,       # 153.29 hours
    'Styx': 20.162,        # 483.89 hours
    'Nix': 24.856,         # 596.54 hours
    'Kerberos': 32.168,    # 772.03 hours
    'Hydra': 38.202,       # 916.85 hours
        
    # Eris satellite
    'Dysnomia': 15.786,    # 378.86 hours
    
    # Gonggong satellite
    'Xiangliu': 25.22,      # Based on arXiv:2305.17175 (May 2023)

    # Orcus satellite
    'Vanth': 9.54,         # Based on arXiv:1509.01719 (Sept 2015)

    # Quaoar satellite
    'Weywot': 12.44,       # Based on arXiv:astro-ph/0405636 (May 2004)

    # Haumea satellites
    "Hi'iaka": 49.12,      # ~49 days
    'Namaka': 18.28,       # ~18 days (non-Keplerian due to Hi'iaka)
    
    # Makemake satellite
    'MK2': 18.0,           # Based on arXiv:2509.05880 (Sept 2025)
    
    # Dwarf planets and KBOs (converted from years to days)
    'Pluto': 90560.0,    
    'Ceres': 1680.15,      # 4.6 * 365.25
    'Eris': 203809.50,     # 558.0 * 365.25
    'Haumea': 103731.00,   # 284.0 * 365.25
    'Makemake': 111766.50, # 306.0 * 365.25
    'Quaoar': 105192.00,   # 288.0 * 365.25
    'Orcus': 90314.9912925,     # 247.26897 * 365.25; 247.26897
    'Ixion': 91239.49018,       # PER= 249.80011 jy
    'Mani': 99305.28767,        # PER= 271.88306 jy
    'GV9': 100352.0613,         # PER= 274.74897 jy
    'Varuna': 102799.14,
    'Arrokoth': 108224.98,
    'Gonggong': 201010.45,
    '2017 OF201': 10048413.07,

    # Sednoid Trans-Neptunian Objects
    'Ammonite': 1444383.67 ,     # PER 3954.53339 Julian years 
    'Sedna': 4163850.00,   # 11400.0 * 365.25
    'Leleakuhonua': 12643548.84594,  # Orbital period in days;  34616.15016 julian years x 365.25

    # Centaurs -- unstable objects between Jupiter and Neptune
    'Chariklo': 22996.00,         # PER= 62.95962 jy = 22996.00121 days 

    # Asteroids
    'Apophis': 323.60,          # 0.89 * 365.25
    'Bennu': 436.65,            # 1.20 * 365.25
    'Ryugu': 473.98,            # 1.30 * 365.25
    'Phaethon': 523.42,         # 1.43 * 365.25
    'Itokawa': 556.38,          # 1.52 * 365.25
    'Eros': 642.63,             # 1.76 * 365.25
    'Lutetia': 1321.00,         # 3.62 * 365.25
    'Vesta': 1325.75,           # 3.63 * 365.25
    'Steins': 1327.41,          # 3.64 * 365.25
    'Dinkinesh': 1387.50,       # 3.80 * 365.25
    'Donaldjohanson': 1446.04,  # 3.96 * 365.25
    'Juno': 1591.93,            # 4.358 * 365.25
    'Pallas': 1685.37,          # 4.614 * 365.25
    '16 Psyche': 1826.18,       # 4.99982 * 365.25  
    'Hygiea': 2041.88,          # 5.592 * 365.25
 
    # Trojan asteroids (Jupiter's L4 and L5)
    'Orus': 4274.32,       # 11.71 * 365.25
    'Polymele': 4319.33,   # 11.83 * 365.25
    'Eurybates': 4333.71,  # 11.87 * 365.25
    'Patroclus': 4336.36,  # 11.88 * 365.25
    'Menoetius': 4336.36,  # 11.88 * 365.25
    'Leucus': 4352.24,     # 11.92 * 365.25
    
    # Near-Earth asteroids
    '2024 YR4': 922.84,         # 2.53 * 365.25
    '2025 PN7': 367.5547275,    # 1.00631 * 365.25   
    '2024 PT5': 368.75,         # 1.01 * 365.25
    '2025 PY1': 409.072695,     # days from PER in julian years
    '2023 JF': 493.37,          # 1.35 * 365.25
    '2025 KV': 695.85,          # 1.91 * 365.25
    
    # Comets (converted from years to days where applicable)
    'Halley': 27731.29226,          # 75.92414033 * 365.25 = 27731.29226; EPOCH=  2439907.5 ! 1968-Feb-21.0000000
    'Hyakutake': 35773534.62,       # PER= 97942.599927659 jy
    'Hale-Bopp': 863279.5035,       # PER= 2363.5304681429 jy = 863279.5035
    'Ikeya-Seki': 319800.00,        # 876.0 * 365.25 (estimate)
    'ISON': 230970.00,              # 632.3 * 365.25 (pre-disruption)
    'SWAN': 8237831.493,            # PER= 22553.953438133 jy
    '6AC4721': 311232,              # Approximate period for sungrazer comet C/2026 A1. This is equivalent to roughly 852.1 years.
    'MAPS': 418226.4926,            # Approximate period for sungrazer comet C/2026 A1. This is equivalent to roughly 1145.041732 years.    
    'Lemmon': 492252.5179,          # PER= 1347.7139437075 jy    
    'Schaumasse': 3014.1,           # 8.252 years * 365.25 = 3014.1 days
    'Howell': 2009.4,              # ~5.5 years * 365.25 = 2009.375 days
    'Tempel 2': 1961.8,            # 5.37 years * 365.25 = 1961.4 days
  
    # For hyperbolic/parabolic objects, period is undefined
    'West': None,           # West (C/1975 V1-A);  Parabolic comet - effectively infinite period  
    'C/2025_K1': None,      # Hyperbolic comet - effectively infinite period
    'C/2025_K1-B': None,    # Hyperbolic fragment - escaping solar system
    'C/2025_K1-C': None,    # Near-parabolic: JPL cannot yet tell a closed path from an open one
    'C/2025_K1-D': None,    # Hyperbolic fragment - escaping solar system    
    'Borisov': None,        # Hyperbolic comet - effectively infinite period    
    'McNaught': None,       # Hyperbolic comet - effectively infinite period 
    'ATLAS': None,          # Hyperbolic comet -- infinite period   PER= 9.999999E99
    'PANSTARRS': None,      # PER= 9.999999E99 jy (hyperbolic)
    '3I/ATLAS': None,       # Interstellar hyperbolic object - effectively infinite period
    '1I/Oumuamua': None,    # Interstellar hyperbolic object - effectively infinite period  
    '2I/Borisov': None,     # Interstellar hyperbolic object - effectively infinite period
    'Wierzchos': None,      # Near-parabolic, outbound ~200,000 years; effectively open trajectory     
    
    # Hypothetical
    'Planet 9': 3652500.00, # ~10000 * 365.25 (estimated)
}

# Mapping of SIMBAD object types to full descriptions



# Function to map celestial objects to colors
# color_map() moved to orrery_colors.py on 2026-11-19 (L-432): a colour
# is a rendering setting and lives in the drawing code (provenance-
# discipline, Three Kinds of Drawing Number; Tony, 2026-09-22). This
# import keeps every "from constants_new import color_map" working.
from orrery_colors import color_map

# Define positions for stellar class labels with different x positions and fonts
stellar_class_labels = [
        {
            'text': 'Supergiants', 
            'x': 0.2, 
            'y': 5.5,
            'font': dict(color='lightblue', size=14, family='Arial')
        },
        {
            'text': 'Supergiants', 
            'x': 0.66, 
            'y': 5.5,
            'font': dict(color='red', size=14, family='Arial')
        },
        {
            'text': 'Bright Giants', 
            'x': 0.22, 
            'y': 3.7,
            'font': dict(color='lightblue', size=14, family='Arial')
        },
        {
            'text': 'Bright Giants', 
            'x': 0.857, 
            'y': 3.7,
            'font': dict(color='red', size=14, family='Arial')
        },
        {
            'text': 'Carbon Stars', 
            'x': 0.96, 
            'y': 3.0,
            'font': dict(color='red', size=14, family='Arial')
        },
        {
            'text': 'Giants', 
            'x': 0.25, 
            'y': 2.25,
            'font': dict(color='lightblue', size=14, family='Arial')
        },
        {
            'text': 'Giants', 
            'x': 0.83, 
            'y': 2.25,
            'font': dict(color='red', size=14, family='Arial')
        },
        {
            'text': 'Subgiants', 
            'x': 0.2, 
            'y': 1.0,
            'font': dict(color='lightblue', size=14, family='Arial')
        },
        {
            'text': 'Subgiants', 
            'x': 0.75, 
            'y': 1.0,
            'font': dict(color='red', size=14, family='Arial')
        },
        {
            'text': 'Main Sequence', 
            'x': 0.4, 
            'y': 0.2, 
            'rotation': 15,
            'font': dict(color='white', size=20, family='Arial', weight='bold')  # Making this one bold as an example
        },
                {
            'text': 'Dwarfs', 
            'x': 0.77, 
            'y': -1,
            'font': dict(color='red', size=14, family='Arial')
        },
        {
            'text': 'White Dwarfs', 
            'x': 0.4, 
            'y': -4.5,
            'font': dict(color='white', size=14, family='Arial')
        }
    ]

spectral_subclass_temps = {
    'O': {0: 50000, 9: 30000},    # O0 to O9
    'B': {0: 30000, 9: 10000},    # B0 to B9
    'A': {0: 10000, 9: 7500},     # A0 to A9
    'F': {0: 7500, 9: 6000},      # F0 to F9
    'G': {0: 6000, 9: 5200},      # G0 to G9
    'K': {0: 5200, 9: 3700},      # K0 to K9
    'M': {0: 3700, 9: 2400},      # M0 to M9
    'L': {0: 2400, 9: 1300},      # L0 to L9
    'T': {0: 1300, 9: 600},       # T0 to T9 (optional)
}

# ============================================================
# PLANETARY EPHEMERIS ACCURACY (JPL DE430; L-398)
# How well JPL knows where each planet is, from the report of the
# ephemeris Horizons serves positions from. The gallery's Solar System
# room prints a planet's distance to no finer place than its group's
# row allows (provenance-discipline 2.23, A Computed Position Prints
# What Its Errors Earn). JPL states each group's accuracy in WORDS, not
# as a number, so each row stores the PLACE those words report to: the
# place the Report test gives for every value the words can mean, the
# coarser where they could mean two. It never stores a number the
# source does not print. The groups are the 2014 report's. DE440 (Park
# et al. 2021, AJ 161:105) improved Jupiter, Saturn and Pluto and left
# Uranus and Neptune consistent with DE430 (read 2026-10-01, L-398).
# CORRECTED 2026-12-01 (L-558): this header said DE440 was the ephemeris
# Horizons uses now. It is DE441: Horizons' own answers name it
# (solution_watch.py's first run, Dec 1), and JPL's page for the
# ephemeris files says Horizons gives "planetary positions from the
# planetary ephemeris DE441". The same page states how far DE441 is from
# DE440. The planets: "The positions of the planets for DE441 agree with
# the positions on DE440 ... to within one meter over the time covered by
# DE440." The Moon: "a difference in along-track position of the Moon of
# ~10 meters 100 years from the present ... growing quadratically for
# times more thna [sic] 100 years from present." JPL does not state the
# Moon's difference, its size or its shape, inside 100 years.
# So, by JPL's words, DE441 is no worse than DE440 for Mercury, Venus,
# Earth and the Moon, and their rows stand (the rule's "no worse" case,
# provenance-discipline, Finding a body's evidence, step 7): one meter is
# a thousandth of the terrestrial row's place. The Moon's row (one meter)
# holds for a body shown today. For a lander or sample taker on or near
# the Moon shown at a PAST date, the gap at that date must be worked out
# when such a body is built, not assumed (the review of Dec 1, 18:14, on
# Tony's word; Apollo 11's July 1969 its case).
# Still to be read: the bodies these rows serve from a satellite
# solution no source here compares with DE430, as Horizons names each:
# Mars (mar099) and Neptune (nep098_merged); one class row on L-431
# (orbital periods), Jupiter first (Tony, Dec 1, 18:36). Read since, each
# in a Note on its row: Jupiter (jup365_merged, Dec 2), Saturn (sat441l)
# and Uranus (ura184_merged, Dec 5; L-564), Pluto from the Sun
# (plu060_merged, Dec 7). Neptune's two legs read Dec 6 (its Note on
# DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM); it stays here until a
# source describes DE442's Neptune.
# Source: JPL Solar System Dynamics, "JPL Planetary and Lunar
# Source+: Ephemerides: Export Information" [21 December 2020],
# Source+: https://ssd.jpl.nasa.gov/planets/eph_export.html, sections
# Source+: Introduction and Accessing the JPL Planetary Ephemerides;
# Source+: read 2026-12-01 by Claude Opus 5.5.
# ============================================================

DE430_TERRESTRIAL_POSITION_PLACE_KM = 1.0
# Unit: km
# Status: declared 2026-10-01 -- the reporting place of the source's
# Status+: words, not a number the source prints
# Figures: exact -- declared construction: the place every value of
# Figures+: "a few hundred meters" reports to by the Report test; 0.2 to
# Figures+: 0.999 km all give whole kilometres
# Read: abstract, p. 1, 2026-10-01, Claude Opus 5.5
# Read+: Re-read at JPL's own PDF of the report, the address on the Source
# Read+: line, 2026-10-21, Claude Opus 5.5: "The Planetary and Lunar
# Read+: Ephemerides DE430 and DE431", William M. Folkner, James G.
# Read+: Williams, Dale H. Boggs, Ryan S. Park and Petr Kuchynka, the
# Read+: abstract.
# Source: Folkner, W. M., Williams, J. G., Boggs, D. H., Park, R. S. &
# Source+: Kuchynka, P. (2014), "The Planetary and Lunar Ephemerides
# Source+: DE430 and DE431", IPN Progress Report 42-196,
# Source+: https://ipnpr.jpl.nasa.gov/progress_report/42-196/196C.pdf --
# Source+: abstract: the
# Source+: inner planets' orbits are known to subkilometer accuracy, and
# Source+: the frame tie limits the terrestrial planets to orbit
# Source+: uncertainties of a few hundred meters.
# Ref: https://ipnpr.jpl.nasa.gov/progress_report/42-196/196C.pdf
# Declared: the group is Mercury, Venus, Earth and Mars. The place is
# Declared+: ours, by the rule in the section header; the words are
# Declared+: JPL's. Whole kilometres is also the finest the Solar System
# Declared+: room prints, so this row changes nothing a visitor sees
# Declared+: today; it is the row those four bodies point at.

DE430_JUPITER_SATURN_POSITION_PLACE_KM = 100.0
# Unit: km
# Status: declared 2026-10-01 -- the reporting place of the source's
# Status+: words, not a number the source prints
# Figures: exact -- declared construction: the coarser of the two places
# Figures+: "tens of kilometers" reports to by the Report test; 10 to
# Figures+: 15 km give tens, 16 to 99 km give hundreds
# Read: abstract, p. 1, 2026-10-01, Claude Opus 5.5
# Read+: Re-read at JPL's own PDF of the report, the address on the Source
# Read+: line, 2026-10-21, Claude Opus 5.5: "The Planetary and Lunar
# Read+: Ephemerides DE430 and DE431", William M. Folkner, James G.
# Read+: Williams, Dale H. Boggs, Ryan S. Park and Petr Kuchynka, the
# Read+: abstract.
# Source: Folkner, W. M., Williams, J. G., Boggs, D. H., Park, R. S. &
# Source+: Kuchynka, P. (2014), "The Planetary and Lunar Ephemerides
# Source+: DE430 and DE431", IPN Progress Report 42-196,
# Source+: https://ipnpr.jpl.nasa.gov/progress_report/42-196/196C.pdf --
# Source+: abstract: the
# Source+: orbits of Jupiter and Saturn are determined to accuracies of
# Source+: tens of kilometers.
# Ref: https://ipnpr.jpl.nasa.gov/progress_report/42-196/196C.pdf
# Declared: the group is Jupiter and Saturn. The place is ours, by the
# Declared+: rule in the section header; the words are JPL's.
# Note: Jupiter and Saturn as Horizons serves them (L-564; Tony, Dec 1,
# Note+: 18:36, and Dec 5, 16:35, "Yes" to the three row notes). Each is
# Note+: two legs. THE SUN TO THE SYSTEM BARYCENTER: jup365_merged and
# Note+: sat441l carry DE441's barycenter (0.000 km apart, Dec 5 and 6:
# Note+: documentation/worksheets/measure_L564_barycenter_first_leg_20261205.json),
# Note+: and JPL's description of DE440 says the orbits of Jupiter and
# Note+: Saturn improved on DE430 (JUP365's file, lines 212 to 220; this
# Note+: header: DE441 within a meter of DE440). Documented no worse than
# Note+: this row; JPL prints no figure in km, so the row is not made finer.
# Note+: THE BARYCENTER TO THE PLANET'S CENTRE, worked out: minus the sum
# Note+: over the large moons of (moon's GM / system's GM) times the moon's
# Note+: position from the planet. Jupiter (GMs from JUP365's file): about
# Note+: 81 km on Dec 5, reproducing Horizons to 0.28 and 0.20 m (Dec 5,
# Note+: 6); tens of meters at worst (FINDING_L564_jupiter_itself_jup365_20261202.md).
# Note+: Saturn (GMs from Jacobson 2022, Table 4): about 275 km, Titan's
# Note+: pull, reproducing Horizons to 0.01 m; a few meters at worst
# Note+: (FINDING_L564_saturn_itself_sat441l_20261205.md). Both checks:
# Note+: documentation/worksheets/measure_L564_planet_from_barycenter_20261205.py,
# Note+: its _jupiter_ and _saturn_ outputs. The row stands for both.

DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM = 10000.0
# Unit: km
# Status: declared 2026-10-01 -- the reporting place of the source's
# Status+: words, not a number the source prints
# Figures: exact -- declared construction: the place every value of
# Figures+: "several thousand kilometers" reports to by the Report test;
# Figures+: 2,000 to 9,999 km all give ten-thousands
# Read: abstract, p. 1, 2026-10-01, Claude Opus 5.5
# Read+: Re-read at JPL's own PDF of the report, the address on the Source
# Read+: line, 2026-10-21, Claude Opus 5.5: "The Planetary and Lunar
# Read+: Ephemerides DE430 and DE431", William M. Folkner, James G.
# Read+: Williams, Dale H. Boggs, Ryan S. Park and Petr Kuchynka, the
# Read+: abstract.
# Source: Folkner, W. M., Williams, J. G., Boggs, D. H., Park, R. S. &
# Source+: Kuchynka, P. (2014), "The Planetary and Lunar Ephemerides
# Source+: DE430 and DE431", IPN Progress Report 42-196,
# Source+: https://ipnpr.jpl.nasa.gov/progress_report/42-196/196C.pdf --
# Source+: abstract: the
# Source+: orbits of Uranus, Neptune and Pluto are determined mainly
# Source+: from astrometry, which limits position accuracies to several
# Source+: thousand kilometers.
# Ref: https://ipnpr.jpl.nasa.gov/progress_report/42-196/196C.pdf
# Declared: the group is Uranus, Neptune and Pluto. The gallery draws
# Declared+: Pluto as the Pluto-Charon barycentre, whose orbit about the
# Declared+: Sun is the one this sentence is about. The place is ours,
# Declared+: by the rule in the section header; the words are JPL's.
# Note: Uranus as Horizons serves it (L-564; Tony, Dec 5, 16:35, "Yes").
# Note+: THE SUN TO THE BARYCENTER: ura184_merged carries DE442's
# Note+: barycenter, 1,232 km from the DE441 barycenter Horizons gives
# Note+: alone (Dec 5 and 6: documentation/worksheets/
# Note+: measure_L564_barycenter_first_leg_20261205.json). Jacobson and Park
# Note+: (2025), AJ 169:65, built DE442 ("an update of that in ephemeris
# Note+: DE440") and give its Uranus's formal uncertainty in their Figure
# Note+: 4, to be tripled; read by eye, at three sigma about 4,100 km,
# Note+: which reports to this row's 10,000 km. THE BARYCENTER TO URANUS'S
# Note+: CENTRE, worked out as for Jupiter and Saturn (GMs from the paper's
# Note+: Table 2): about 35 km, reproducing Horizons to 1.5 and 3.1 m;
# Note+: about a kilometre at worst. The row stands for Uranus
# Note+: (FINDING_L564_uranus_itself_ura184_20261205.md; the check,
# Note+: documentation/worksheets/measure_L564_planet_from_barycenter_20261205.py
# Note+: and its _uranus_ output). Neptune and Pluto are not read.
# Note: Neptune as Horizons serves it (L-564; Neptune's fold, Tony's "A"
# Note+: of Dec 6, 13:44). THE SUN TO THE BARYCENTER: nep098_merged
# Note+: carries DE442's barycenter (NAIF's nep098 notes), 352 km from the
# Note+: DE441 barycenter Horizons gives alone (Dec 6 and 7: documentation/
# Note+: worksheets/measure_L564_barycenter_first_leg_neptune_20261206.json).
# Note+: No source read describes DE442's Neptune: NAIF's notes describe
# Note+: DE442 as DE440 updated with Uranus, Mars and Juno data, which
# Note+: names no Neptune data; that it is no worse than DE440's is a
# Note+: reading, not a statement. The 352 km is under the range this
# Note+: row's place covers (1,581 to 15,811 km at three sigma), so it
# Note+: cannot make the place coarser. THE BARYCENTER TO NEPTUNE'S
# Note+: CENTRE, worked out as for Uranus (GMs from the NEP098 file's own
# Note+: list, no uncertainty printed): 74.11 km, nearly all Triton's
# Note+: pull, reproducing Horizons to 0.00 and 1.13 m. The row stands for
# Note+: Neptune; Neptune stays on the header's "Still to be read"
# Note+: (FINDING_L564_neptune_itself_nep098_20261206.md; documentation/
# Note+: worksheets/measure_L564_planet_from_barycenter_20261206.py and its
# Note+: _neptune_ output).
# Note: Pluto as Horizons serves it (L-564; Pluto's fold, Tony's ruling 12
# Note+: of Dec 7, "yes"). THE SUN TO THE BARYCENTER: plu060_merged carries
# Note+: DE440's barycenter (NAIF's plu060.cmt: "Planetary Ephemeris Number:
# Note+: DE-0440/LE-0440"; documentation/worksheets/
# Note+: read_L558_plu060_cmt_20261207.txt), 0.000 km from the DE441
# Note+: barycenter Horizons gives alone, Dec 6 and 7 (documentation/
# Note+: worksheets/measure_L564_barycenter_first_leg_pluto_20261207.json).
# Note+: DE440 improved Pluto on DE430 (Park et al. 2021, this section's
# Note+: header); DE441 is within a meter of DE440 (JPL's export page, the
# Note+: header's Source). THE BARYCENTER TO PLUTO'S CENTRE: 2,131 km, known
# Note+: to ten kilometres (PLU060_PLUTO_CHARON_POSITION_PLACE_KM). The row
# Note+: stands for Pluto from the Sun; nothing printed changes
# Note+: (documentation/DESIGN_L558_pluto_fold_20261207.md, 1.4 and 2.12).

DE430_MOON_POSITION_PLACE_KM = 0.001
# Unit: km
# Status: declared 2026-10-12 -- the reporting place of the source's
# Status+: words, not a number the source prints
# Figures: exact -- declared construction: the coarser of the places
# Figures+: "submeter" reports to by the Report test; 0.2 to 0.999 m give
# Figures+: whole meters, 0.1 to 0.15 m give tenths, finer values finer
# Figures+: still, so the row is one meter, written in kilometers
# Read: abstract, p. 1, 2026-10-12, Claude Opus 5.5, through the chat's
# Read+: web-fetch tool
# Read+: Re-read at JPL's own PDF of the report, the address on the Source
# Read+: line, 2026-10-21, Claude Opus 5.5: "The Planetary and Lunar
# Read+: Ephemerides DE430 and DE431", William M. Folkner, James G.
# Read+: Williams, Dale H. Boggs, Ryan S. Park and Petr Kuchynka, the
# Read+: abstract.
# Source: Folkner, W. M., Williams, J. G., Boggs, D. H., Park, R. S. &
# Source+: Kuchynka, P. (2014), "The Planetary and Lunar Ephemerides
# Source+: DE430 and DE431", IPN Progress Report 42-196,
# Source+: https://ipnpr.jpl.nasa.gov/progress_report/42-196/196C.pdf --
# Source+: abstract: the
# Source+: present-day lunar orbit is known to submeter accuracy through
# Source+: fitting lunar laser ranging data.
# Ref: https://ipnpr.jpl.nasa.gov/progress_report/42-196/196C.pdf
# Declared: the Moon's orbit about Earth. The place is ours, by the rule
# Declared+: in the section header; the words are JPL's. Kilometers, as
# Declared+: the three rows above are, so the orrery's hover reads all
# Declared+: four the same way (L-401, build 1).

# Mars's moons (L-514): not in DE430. Horizons serves Phobos and Deimos
# around Mars from the satellite ephemeris MAR099 ("{source: mar099}",
# read 2026-11-15) and prints "n.a." in every 2xr sigma column, so their
# accuracy comes from JPL's paper on MAR099 itself, stored by the same
# rule as the rows above.

MAR099_PHOBOS_DEIMOS_POSITION_PLACE_KM = 10.0
# Unit: km
# Status: declared 2026-11-15 -- the reporting place of the source's
# Status+: words, not a number the source prints
# Figures: exact -- declared construction: the place every value of "a
# Figures+: few kilometers" reports to by the Report test; 2 to 9.999 km
# Figures+: all give tens
# Read: Section 6, Conclusions, p. 13 of 14, and Section 5.3, p. 11,
# Read+: 2026-11-15, Claude Opus 5.5, from Tony's saved copy of the paper
# Read+: (papers/, local only), its text read out by a script, since the
# Read+: publisher's page refused an automated read: "Revised Ephemerides
# Read+: of the Martian Satellites, Phobos and Deimos", Marina Brozovic,
# Read+: Robert A. Jacobson and Ryan S. Park. The abstract, p. 1: "We
# Read+: report on the new ephemerides (MAR099) for the satellites of Mars".
# Source: Brozovic, M., Jacobson, R. A. & Park, R. S. (2025), "Revised
# Source+: Ephemerides of the Martian Satellites, Phobos and Deimos", AJ
# Source+: 170:42, https://doi.org/10.3847/1538-3881/addab4 (open access)
# Source+: -- Section 6, Conclusions, p. 13: "the realistic 1 sigma value
# Source+: for the uncertainties is on the order of a few kilometers for
# Source+: the next couple of decades" (the paper prints the Greek sigma).
# Ref: https://doi.org/10.3847/1538-3881/addab4
# Note: Section 5.3, p. 11, finds the formal covariance "overly
# Note+: optimistic": MAR099 differs from the NOE-4-2020 ephemerides by
# Note+: about 3 km for Phobos and 2 km for Deimos, so the mapped
# Note+: uncertainties "for Phobos should be scaled by about a factor of 4,
# Note+: and for Deimos they should be doubled". Section 6's few kilometers
# Note+: is that realistic figure, and it is the one stored.
# Note: read and superseded, not cited: Jacobson (2010), AJ 139:668, p.
# Note+: 677 ("no better than 1 km" for Phobos, "roughly 2 km" for Deimos),
# Note+: read by the coordinating session of 2026-11-14 (L-514's brief),
# Note+: which describes MAR085, two versions before the one Horizons
# Note+: serves.
# Declared: the group is Phobos and Deimos, each about Mars: one source,
# Declared+: one row. The place is ours, by the rule in the section
# Declared+: header; the words are JPL's, and their level is 1 sigma. The
# Declared+: paper puts the Mars system barycentre's orbit about the Sun
# Declared+: "below 300 m (1 sigma) for the next decade" (Section 5.4, p.
# Declared+: 12), small beside this.

# Pluto and Charon, each from the Pluto system barycentre (L-560, the
# rule's build): JPL's paper on PLU060, the ephemeris Horizons serves
# Pluto's system from, states no error for either distance; it states the
# mass ratio that fixes both, so the error is worked out from that (step 1a
# of Finding a Body's Evidence, provenance-discipline).

PLU060_PLUTO_CHARON_POSITION_PLACE_KM = 10.0
# Unit: km
# Status: declared 2026-11-29 -- the reporting place of an error worked out
# Status+: from the source's mass ratio, not a number the source prints
# Figures: exact -- declared construction: with q = mc/mp and s the
# Figures+: Pluto-Charon separation, Pluto lies s q/(1+q) from the
# Figures+: barycentre and Charon s/(1+q), so a change dq moves each by
# Figures+: s dq/(1+q)^2; q = 0.1220, dq = 0.0003 (one sigma, already
# Figures+: doubled by the authors), s = 19,593.5 km give 4.67 km at one
# Figures+: sigma and 14.0 km at three, which reports to tens
# Read: the sentence of the mass ratio, from Tony's saved copy
# Read+: papers/Brozovic_Jacobson_2024_AJ_167_256.pdf (local only), its
# Read+: text read out by a script, 2026-11-29, Claude Opus 5.5: "Post-New
# Read+: Horizons Orbits and Masses for the Satellites of Pluto", Marina
# Read+: Brozovic and Robert A. Jacobson; Section 3.2, p. 7, as the design
# Read+: talk of 2026-11-28 placed it (this read did not see page numbers).
# Read+: First read 2026-11-28 by that talk, Claude Opus 5.5.
# Source: Brozovic, M. & Jacobson, R. A. (2024), "Post-New Horizons Orbits
# Source+: and Masses for the Satellites of Pluto", AJ 167:256,
# Source+: https://doi.org/10.3847/1538-3881/ad39f0 -- Section 3.2, p. 7:
# Source+: "we scaled the solution uncertainties by a factor of two: ...
# Source+: the ratio of Charon's and Pluto's masses is mc/mp = 0.1220 +/-
# Source+: 0.0003."
# Ref: https://doi.org/10.3847/1538-3881/ad39f0
# Note: the check, by reproducing the served distances (the gallery's
# Note+: coverage_index.json of 2026-11-27T21:27Z, read by the design talk
# Note+: of 2026-11-28, L-560's note of 11:10): the formula puts Pluto at
# Note+: 2,130.5 km against 2,131.1 served, and Charon at 17,463.0 against
# Note+: 17,462.4. s is the sum of the two served distances, so the check
# Note+: tests the ratio, not the separation.
# Note: the limits. From the Pluto system barycentre only: Pluto from the
# Note+: Sun keeps DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM, and Charon
# Note+: from the Sun has no source. The separation's own error is not
# Note+: printed; read from the paper's Figure 8 BY EYE (one sigma, near 1
# Note+: km radial for Charon), it makes the three-sigma figure 14.3 km,
# Note+: still tens. Charon's margin is thin: it keeps four figures while
# Note+: the error stays under 15.8 km at three sigma. Section 3.5's
# Note+: general caution that true uncertainties could be larger does not
# Note+: move the place (step 4 of the rule needs the authors scaling their
# Note+: own figures, which they did, by two).
# Declared: one row for the pair, as MAR099's serves Phobos and Deimos (the
# Declared+: brief's step 4); the place is ours, by the Report test; the
# Declared+: ratio and its uncertainty are the authors'. Never called JPL's
# Declared+: published accuracy for a position (Tony, 2026-11-28, 10:36).

# The Pluto system's mean-motion uncertainties (L-558, Pluto's fold,
# ruling 11 of Dec 7, "B", and Tony's "Yes" to the figures that night):
# the 2024 paper's Section 3.5 states one for each moon. A moon's
# once-around period earns its printed digits from the larger of the
# measure's own error and P squared over 360 times three of these
# (orbital_period.MEAN_MOTION_SIGMA_ROWS); without a row a moon keeps
# three figures. The level: Section 3.5 reads them from the slopes of
# Figure 8, whose caption reads "Orbital uncertainties for PLU060 (1
# sigma)" (the paper prints the Greek sigma), so each is one sigma. They
# are not the figures Section 3.2 doubled (those are the masses).
# Read (all six): Section 3.5, "Orbital Uncertainties", and Figure 8's
# Read+: caption, from Tony's saved copy
# Read+: papers/Brozovic_Jacobson_2024_AJ_167_256.pdf (local only), its
# Read+: text read out by a script, 2026-12-07, Claude Opus 5.5 (the Part 3
# Read+: session of Pluto's fold); first read the same day by the design
# Read+: talk (the design record's ruling 11).
# Source (all six): Brozovic, M. & Jacobson, R. A. (2024), "Post-New
# Source+: Horizons Orbits and Masses for the Satellites of Pluto", AJ
# Source+: 167:256, https://doi.org/10.3847/1538-3881/ad39f0 -- Section
# Source+: 3.5: "the fit to the slopes yields the mean motion
# Source+: uncertainties: 9 x 10^-7 deg day^-1 for Charon, 2 x 10^-5 deg
# Source+: day^-1 for Styx, 4 x 10^-6 deg day^-1 for Nix, 7 x 10^-6 deg
# Source+: day^-1 for Kerberos, and 2 x 10^-6 deg day^-1 for Hydra."
# Caution (all six), the paper's next sentence, kept beside the figures:
# "True uncertainties could be larger than this due to unknown
# systematic errors." A general caution does not coarsen a figure (step
# 4 of the rule in provenance-discipline needs the authors' own scaling).

PLU060_CHARON_MEAN_MOTION_SIGMA_DEG_PER_DAY = 9e-7
# Unit: deg_per_day
# Status: measured V_SOURCED 2026-12-07
# Figures: 1 -- the paper prints "9 x 10^-7"
# Read: Section 3.5, as the block above says.
# Source: Brozovic & Jacobson (2024), AJ 167:256, Section 3.5, Charon's
# Source+: figure, quoted in the block above.
# Ref: https://doi.org/10.3847/1538-3881/ad39f0

PLU060_STYX_MEAN_MOTION_SIGMA_DEG_PER_DAY = 2e-5
# Unit: deg_per_day
# Status: measured V_SOURCED 2026-12-07
# Figures: 1 -- the paper prints "2 x 10^-5"
# Read: Section 3.5, as the block above says.
# Source: Brozovic & Jacobson (2024), AJ 167:256, Section 3.5, Styx's
# Source+: figure, quoted in the block above.
# Ref: https://doi.org/10.3847/1538-3881/ad39f0

PLU060_NIX_MEAN_MOTION_SIGMA_DEG_PER_DAY = 4e-6
# Unit: deg_per_day
# Status: measured V_SOURCED 2026-12-07
# Figures: 1 -- the paper prints "4 x 10^-6"
# Read: Section 3.5, as the block above says.
# Source: Brozovic & Jacobson (2024), AJ 167:256, Section 3.5, Nix's
# Source+: figure, quoted in the block above.
# Ref: https://doi.org/10.3847/1538-3881/ad39f0

PLU060_KERBEROS_MEAN_MOTION_SIGMA_DEG_PER_DAY = 7e-6
# Unit: deg_per_day
# Status: measured V_SOURCED 2026-12-07
# Figures: 1 -- the paper prints "7 x 10^-6"
# Read: Section 3.5, as the block above says.
# Source: Brozovic & Jacobson (2024), AJ 167:256, Section 3.5, Kerberos's
# Source+: figure, quoted in the block above.
# Ref: https://doi.org/10.3847/1538-3881/ad39f0

PLU060_HYDRA_MEAN_MOTION_SIGMA_DEG_PER_DAY = 2e-6
# Unit: deg_per_day
# Status: measured V_SOURCED 2026-12-07
# Figures: 1 -- the paper prints "2 x 10^-6"
# Read: Section 3.5, as the block above says.
# Source: Brozovic & Jacobson (2024), AJ 167:256, Section 3.5, Hydra's
# Source+: figure, quoted in the block above.
# Ref: https://doi.org/10.3847/1538-3881/ad39f0

PLU060_PLUTO_MEAN_MOTION_SIGMA_DEG_PER_DAY = PLU060_CHARON_MEAN_MOTION_SIGMA_DEG_PER_DAY
# Unit: deg_per_day
# Derived: PLU060_CHARON_MEAN_MOTION_SIGMA_DEG_PER_DAY = 9e-7 deg/day,
# Derived+: Charon's figure taken whole, unscaled.
# Status: declared 2026-12-07 -- Charon's figure, by Tony's ruling 11 and
# Status+: the review's point 4 (Dec 7): Pluto and Charon circle their
# Status+: centre of mass as one pair, in one period, and the paper states
# Status+: none for Pluto
# Figures: 1 -- PLU060_CHARON_MEAN_MOTION_SIGMA_DEG_PER_DAY's
# Source: Brozovic & Jacobson (2024), AJ 167:256, Section 3.5, Charon's
# Source+: figure; the pair's one period is the design record's ruling 11
# Source+: (documentation/DESIGN_L558_pluto_fold_20261207.md).
# Ref: https://doi.org/10.3847/1538-3881/ad39f0

# Saturn's main moons, each about Saturn (L-558, Saturn's fold, Dec 3,
# 2026): JPL's paper on SAT441, the solution Horizons serves Mimas to
# Phoebe from ("{source: sat441l}", asked 2026-12-03; JPL's satellite
# ephemeris page, https://ssd.jpl.nasa.gov/sats/ephem/, read that day,
# lists the file sat441l.bsp under SAT441 with this paper as its
# reference 36). One row per moon, each read as Titan's was ruled on
# Nov 28 (Tony, 10:20: "Titan is stored as a row like the planets', at 10
# km."; L-560's notes, L-564): Table 13's radial figure, the direction
# along the radius from Saturn, which is the distance the hover prints;
# the larger of the table's two columns (the coordinating review of Dec 3,
# point 4); at three sigma; reported by the Report test; and one place
# coarser, Tony's reason of Nov 28 for Titan: "the paper's own Figure 14
# shows its ephemeris differing from an independent one by several times
# the table's figure along the orbit, so the table may be optimistic.
# Take the next coarser place." Ruled for all nine: Dec 3, "A" (the
# design record's item 5); each figure shown to Tony before it was
# stored: "Yes, store all nine" (Dec 3). The design record is
# documentation/DESIGN_L558_saturn_fold_20261203.md.
# Read: Table 13, "Satellite Orbit 1 sigma Uncertainties", and Section 4.8,
# Read+: "Orbit Accuracy", from Tony's saved copy
# Read+: papers/Jacobson_2022_AJ_164_199.pdf (local only), its text read out
# Read+: by a script with Python's own zlib, 2026-12-03, Claude Opus 5.5
# Read+: (this read did not see page numbers; the Nov 28 talk placed the
# Read+: table on p. 9 and Section 4.8 on p. 11). Section 4.8: "Table 13
# Read+: gives our assessment of the 1 sigma orbital uncertainties at the
# Read+: time of the end of the Cassini mission and at about the time of
# Read+: the proposed Dragonfly mission (Lorenz et al. 2018) in the
# Read+: direction along the radius from Saturn, the direction along the
# Read+: orbital track, and the direction normal to the orbital plane."
# Read+: and "for all but Mimas, Hyperion, and Phoebe the radial
# Read+: uncertainties have little or no variation." (the paper prints the
# Read+: Greek sigma). The table's two rows per moon are marked 2018 and
# Read+: 2033.
# Limits, for all nine: each moon from Saturn only (from the Sun, Saturn's
# own row enters, and the larger governs); one sigma, the author's own
# assessment, tripled here, not scaled by him; the downtrack figures are
# larger and grow with time ("a consequence of error in the satellites'
# mean motion", Section 4.8), and they are not the distance from Saturn.

SAT441_MIMAS_POSITION_PLACE_KM = 100.0
# Unit: km
# Status: declared 2026-12-03 -- the reporting place of the source's figure, one
# Status+: place coarser, not a number the source prints
# Figures: exact -- declared construction: the larger radial figure, 2.2 km, at
# Figures+: three sigma is 6.6 km, which reports to 10 km by the Report test; one
# Figures+: place coarser, 100 km
# Source: Jacobson, R. A. (2022), "The Orbits of the Main Saturnian Satellites,
# Source+: the Saturnian System Gravity Field, and the Orientation of Saturn's
# Source+: Pole", AJ 164:199, https://doi.org/10.3847/1538-3881/ac90c9 -- Table
# Source+: 13, radial, Mimas: 1.2 km (2018), 2.2 km (2033).
# Ref: https://doi.org/10.3847/1538-3881/ac90c9
# Declared: the place is ours, by the rule in this group's header; the figure is
# Declared+: the paper's, from JPL's own author, on the solution Horizons serves.

SAT441_ENCELADUS_POSITION_PLACE_KM = 10.0
# Unit: km
# Status: declared 2026-12-03 -- the reporting place of the source's figure, one
# Status+: place coarser, not a number the source prints
# Figures: exact -- declared construction: the larger radial figure, 126 m, at
# Figures+: three sigma is 0.378 km, which reports to 1 km by the Report test; one
# Figures+: place coarser, 10 km
# Source: Jacobson, R. A. (2022), "The Orbits of the Main Saturnian Satellites,
# Source+: the Saturnian System Gravity Field, and the Orientation of Saturn's
# Source+: Pole", AJ 164:199, https://doi.org/10.3847/1538-3881/ac90c9 -- Table
# Source+: 13, radial, Enceladus: 35 m (2018), 126 m (2033).
# Ref: https://doi.org/10.3847/1538-3881/ac90c9
# Declared: the place is ours, by the rule in this group's header; the figure is
# Declared+: the paper's, from JPL's own author, on the solution Horizons serves.

SAT441_TETHYS_POSITION_PLACE_KM = 100.0
# Unit: km
# Status: declared 2026-12-03 -- the reporting place of the source's figure, one
# Status+: place coarser, not a number the source prints
# Figures: exact -- declared construction: the larger radial figure, 1.4 km, at
# Figures+: three sigma is 4.2 km, which reports to 10 km by the Report test; one
# Figures+: place coarser, 100 km
# Source: Jacobson, R. A. (2022), "The Orbits of the Main Saturnian Satellites,
# Source+: the Saturnian System Gravity Field, and the Orientation of Saturn's
# Source+: Pole", AJ 164:199, https://doi.org/10.3847/1538-3881/ac90c9 -- Table
# Source+: 13, radial, Tethys: 1.4 km (2018), 1.4 km (2033).
# Ref: https://doi.org/10.3847/1538-3881/ac90c9
# Declared: the place is ours, by the rule in this group's header; the figure is
# Declared+: the paper's, from JPL's own author, on the solution Horizons serves.

SAT441_DIONE_POSITION_PLACE_KM = 100.0
# Unit: km
# Status: declared 2026-12-03 -- the reporting place of the source's figure, one
# Status+: place coarser, not a number the source prints
# Figures: exact -- declared construction: the larger radial figure, 1.0 km, at
# Figures+: three sigma is 3 km, which reports to 10 km by the Report test; one
# Figures+: place coarser, 100 km
# Source: Jacobson, R. A. (2022), "The Orbits of the Main Saturnian Satellites,
# Source+: the Saturnian System Gravity Field, and the Orientation of Saturn's
# Source+: Pole", AJ 164:199, https://doi.org/10.3847/1538-3881/ac90c9 -- Table
# Source+: 13, radial, Dione: 1.0 km (2018), 1.0 km (2033).
# Ref: https://doi.org/10.3847/1538-3881/ac90c9
# Declared: the place is ours, by the rule in this group's header; the figure is
# Declared+: the paper's, from JPL's own author, on the solution Horizons serves.

SAT441_RHEA_POSITION_PLACE_KM = 100.0
# Unit: km
# Status: declared 2026-12-03 -- the reporting place of the source's figure, one
# Status+: place coarser, not a number the source prints
# Figures: exact -- declared construction: the larger radial figure, 2.1 km, at
# Figures+: three sigma is 6.3 km, which reports to 10 km by the Report test; one
# Figures+: place coarser, 100 km
# Source: Jacobson, R. A. (2022), "The Orbits of the Main Saturnian Satellites,
# Source+: the Saturnian System Gravity Field, and the Orientation of Saturn's
# Source+: Pole", AJ 164:199, https://doi.org/10.3847/1538-3881/ac90c9 -- Table
# Source+: 13, radial, Rhea: 2.1 km (2018), 2.1 km (2033).
# Ref: https://doi.org/10.3847/1538-3881/ac90c9
# Declared: the place is ours, by the rule in this group's header; the figure is
# Declared+: the paper's, from JPL's own author, on the solution Horizons serves.

SAT441_TITAN_POSITION_PLACE_KM = 10.0
# Unit: km
# Status: declared 2026-11-28 (Tony, 10:20), stored 2026-12-03 -- the reporting
# Status+: place of the source's figure, one place coarser, not a number the
# Status+: source prints
# Figures: exact -- declared construction: the larger radial figure, 261 m, at
# Figures+: three sigma is 0.783 km, which reports to 1 km by the Report test; one
# Figures+: place coarser, 10 km
# Source: Jacobson, R. A. (2022), "The Orbits of the Main Saturnian Satellites,
# Source+: the Saturnian System Gravity Field, and the Orientation of Saturn's
# Source+: Pole", AJ 164:199, https://doi.org/10.3847/1538-3881/ac90c9 -- Table
# Source+: 13, radial, Titan: 250 m (2018), 261 m (2033).
# Ref: https://doi.org/10.3847/1538-3881/ac90c9
# Declared: the place is ours, by the rule in this group's header; the figure is
# Declared+: the paper's, from JPL's own author, on the solution Horizons serves.

SAT441_HYPERION_POSITION_PLACE_KM = 1000.0
# Unit: km
# Status: declared 2026-12-03 -- the reporting place of the source's figure, one
# Status+: place coarser, not a number the source prints
# Figures: exact -- declared construction: the larger radial figure, 17.1 km, at
# Figures+: three sigma is 51.3 km, which reports to 100 km by the Report test;
# Figures+: one place coarser, 1,000 km
# Source: Jacobson, R. A. (2022), "The Orbits of the Main Saturnian Satellites,
# Source+: the Saturnian System Gravity Field, and the Orientation of Saturn's
# Source+: Pole", AJ 164:199, https://doi.org/10.3847/1538-3881/ac90c9 -- Table
# Source+: 13, radial, Hyperion: 8.5 km (2018), 17.1 km (2033).
# Ref: https://doi.org/10.3847/1538-3881/ac90c9
# Declared: the place is ours, by the rule in this group's header; the figure is
# Declared+: the paper's, from JPL's own author, on the solution Horizons serves.

SAT441_IAPETUS_POSITION_PLACE_KM = 100.0
# Unit: km
# Status: declared 2026-12-03 -- the reporting place of the source's figure, one
# Status+: place coarser, not a number the source prints
# Figures: exact -- declared construction: the larger radial figure, 4.0 km, at
# Figures+: three sigma is 12 km, which reports to 10 km by the Report test; one
# Figures+: place coarser, 100 km
# Source: Jacobson, R. A. (2022), "The Orbits of the Main Saturnian Satellites,
# Source+: the Saturnian System Gravity Field, and the Orientation of Saturn's
# Source+: Pole", AJ 164:199, https://doi.org/10.3847/1538-3881/ac90c9 -- Table
# Source+: 13, radial, Iapetus: 4.0 km (2018), 4.0 km (2033).
# Ref: https://doi.org/10.3847/1538-3881/ac90c9
# Declared: the place is ours, by the rule in this group's header; the figure is
# Declared+: the paper's, from JPL's own author, on the solution Horizons serves.

SAT441_PHOEBE_POSITION_PLACE_KM = 1000.0
# Unit: km
# Status: declared 2026-12-03 -- the reporting place of the source's figure, one
# Status+: place coarser, not a number the source prints
# Figures: exact -- declared construction: the larger radial figure, 22.5 km, at
# Figures+: three sigma is 67.5 km, which reports to 100 km by the Report test;
# Figures+: one place coarser, 1,000 km
# Source: Jacobson, R. A. (2022), "The Orbits of the Main Saturnian Satellites,
# Source+: the Saturnian System Gravity Field, and the Orientation of Saturn's
# Source+: Pole", AJ 164:199, https://doi.org/10.3847/1538-3881/ac90c9 -- Table
# Source+: 13, radial, Phoebe: 17.4 km (2018), 22.5 km (2033).
# Ref: https://doi.org/10.3847/1538-3881/ac90c9
# Declared: the place is ours, by the rule in this group's header; the figure is
# Declared+: the paper's, from JPL's own author, on the solution Horizons serves.

# Uranus's five large moons, each about Uranus (L-558, Uranus's fold, Dec
# 5, 2026): JPL's paper on URA182, the solution JPL's satellite ephemeris
# page (https://ssd.jpl.nasa.gov/sats/ephem/, read 2026-12-05) lists for
# Miranda, Ariel, Umbriel, Titania and Oberon with this paper as its
# reference 45. Horizons serves them from "ura184_merged" ("{source:
# ura184_merged}", asked 2026-12-05); NAIF's comment files for
# ura184_part-1 to -3 (Sep 25, 2025) record that bodies 701 to 705 came
# unchanged into ura184 from ura183, which took them from ura182, so the
# paper describes the solution served. One row per moon, each Table 7's
# radial figure (R), the direction along the radius from Uranus, which is
# the distance the hover prints; the figure for the paper's span 2025 to
# 2075 (the growth column is the downtrack's, not R's). Table 7 names no
# sigma level; read as one sigma, tripled to three sigma, reported by the
# Report test. No place coarser: the paper shows no comparison with an
# independent solution, as Saturn's paper's Figure 14 did for Titan's
# reason of Nov 28, and step 4 of Finding a body's evidence
# (provenance-discipline) asks for one. Tony's ruling of Dec 5, 17:30, on
# the coordinating review's point 1: "as recommended" (100 km; it replaced
# his 15:48 ruling of 1,000 km). The design record is
# documentation/DESIGN_L558_uranus_fold_20261205.md, items 3 and section 4.
# Read: Table 7, "Satellite Orbit Uncertainties for the Period 2025-2075",
# Read+: and the paragraph before it, from the journal's HTML page and Tony's
# Read+: saved copy papers/Jacobson_Park_2025_AJ_169_65.pdf (local only;
# Read+: CC BY 4.0), 2026-12-05, Claude Opus 5.5: "Table 7 provides the
# Read+: expected uncertainties in the orbital positions in the R, T, and
# Read+: out-of-plane (N) directions for the 2025-2075 time frame." and
# Read+: "These uncertainties are larger than the formal ones quoted by R. A.
# Read+: Jacobson (2014) and represent a more accurate appraisal of the orbit
# Read+: uncertainty." The table, R / T / N km: Ariel 19 / 600 / 60, Umbriel
# Read+: 29 / 200 / 60, Titania 44 / 200 / 68, Oberon 44 / 200 / 69, Miranda
# Read+: 11 / 800 / 290.
# Limits, for all five: each moon from Uranus only (from the Sun, Uranus's
# own row enters, and the larger governs); the sigma level is not named by
# the paper and is read here as one sigma; the downtrack figures (T) are
# larger and grow with time, and they are not the distance from Uranus.
# Portia and Mab have no row: JPL lists their solution (URA184) under a
# personal communication, and NAIF's notes state no uncertainty; they print
# four figures on the fallback (Tony, Dec 5, 15:48).

URA182_MIRANDA_POSITION_PLACE_KM = 100.0
# Unit: km
# Status: declared 2026-12-05 -- the reporting place of the source's figure, not
# Status+: a number the source prints
# Figures: exact -- declared construction: the radial figure, 11 km, read as one
# Figures+: sigma, at three sigma is 33 km, which reports to 100 km by the Report
# Figures+: test; no place coarser
# Source: Jacobson, R. A. & Park, R. S. (2025), "The Orbits of Uranus, Its
# Source+: Satellites and Rings, the Gravity Field of the Uranian System, and the
# Source+: Orientation of the Poles of Uranus and Its Satellites", AJ 169:65,
# Source+: https://doi.org/10.3847/1538-3881/ad99d1 -- Table 7, R, Miranda: 11 km.
# Ref: https://doi.org/10.3847/1538-3881/ad99d1
# Declared: the place is ours, by the rule in this group's header; the figure is
# Declared+: the paper's, from JPL's own authors, on the solution Horizons serves.

URA182_ARIEL_POSITION_PLACE_KM = 100.0
# Unit: km
# Status: declared 2026-12-05 -- the reporting place of the source's figure, not
# Status+: a number the source prints
# Figures: exact -- declared construction: the radial figure, 19 km, read as one
# Figures+: sigma, at three sigma is 57 km, which reports to 100 km by the Report
# Figures+: test; no place coarser
# Source: Jacobson, R. A. & Park, R. S. (2025), "The Orbits of Uranus, Its
# Source+: Satellites and Rings, the Gravity Field of the Uranian System, and the
# Source+: Orientation of the Poles of Uranus and Its Satellites", AJ 169:65,
# Source+: https://doi.org/10.3847/1538-3881/ad99d1 -- Table 7, R, Ariel: 19 km.
# Ref: https://doi.org/10.3847/1538-3881/ad99d1
# Declared: the place is ours, by the rule in this group's header; the figure is
# Declared+: the paper's, from JPL's own authors, on the solution Horizons serves.

URA182_UMBRIEL_POSITION_PLACE_KM = 100.0
# Unit: km
# Status: declared 2026-12-05 -- the reporting place of the source's figure, not
# Status+: a number the source prints
# Figures: exact -- declared construction: the radial figure, 29 km, read as one
# Figures+: sigma, at three sigma is 87 km, which reports to 100 km by the Report
# Figures+: test; no place coarser
# Source: Jacobson, R. A. & Park, R. S. (2025), "The Orbits of Uranus, Its
# Source+: Satellites and Rings, the Gravity Field of the Uranian System, and the
# Source+: Orientation of the Poles of Uranus and Its Satellites", AJ 169:65,
# Source+: https://doi.org/10.3847/1538-3881/ad99d1 -- Table 7, R, Umbriel: 29 km.
# Ref: https://doi.org/10.3847/1538-3881/ad99d1
# Declared: the place is ours, by the rule in this group's header; the figure is
# Declared+: the paper's, from JPL's own authors, on the solution Horizons serves.

URA182_TITANIA_POSITION_PLACE_KM = 100.0
# Unit: km
# Status: declared 2026-12-05 -- the reporting place of the source's figure, not
# Status+: a number the source prints
# Figures: exact -- declared construction: the radial figure, 44 km, read as one
# Figures+: sigma, at three sigma is 132 km, which reports to 100 km by the Report
# Figures+: test; no place coarser
# Source: Jacobson, R. A. & Park, R. S. (2025), "The Orbits of Uranus, Its
# Source+: Satellites and Rings, the Gravity Field of the Uranian System, and the
# Source+: Orientation of the Poles of Uranus and Its Satellites", AJ 169:65,
# Source+: https://doi.org/10.3847/1538-3881/ad99d1 -- Table 7, R, Titania: 44 km.
# Ref: https://doi.org/10.3847/1538-3881/ad99d1
# Declared: the place is ours, by the rule in this group's header; the figure is
# Declared+: the paper's, from JPL's own authors, on the solution Horizons serves.

URA182_OBERON_POSITION_PLACE_KM = 100.0
# Unit: km
# Status: declared 2026-12-05 -- the reporting place of the source's figure, not
# Status+: a number the source prints
# Figures: exact -- declared construction: the radial figure, 44 km, read as one
# Figures+: sigma, at three sigma is 132 km, which reports to 100 km by the Report
# Figures+: test; no place coarser
# Source: Jacobson, R. A. & Park, R. S. (2025), "The Orbits of Uranus, Its
# Source+: Satellites and Rings, the Gravity Field of the Uranian System, and the
# Source+: Orientation of the Poles of Uranus and Its Satellites", AJ 169:65,
# Source+: https://doi.org/10.3847/1538-3881/ad99d1 -- Table 7, R, Oberon: 44 km.
# Ref: https://doi.org/10.3847/1538-3881/ad99d1
# Declared: the place is ours, by the rule in this group's header; the figure is
# Declared+: the paper's, from JPL's own authors, on the solution Horizons serves.

# REMOVED 2026-12-01 (L-558): the four class-evidence rows for Jupiter's
# eight moons, added 2026-11-30, by Tony's ruling of Dec 1, 12:23 ("Yes"):
# the papers they stored describe other solutions than jup365, the one
# Horizons serves (his rule of 10:29). The eight print four figures. What
# was read is in the design records of L-558 and documentation/
# SKILL_HISTORIES.md; if JPL moves Horizons to jup380, the thesis is read
# again.

# ============================================================
# SPACECRAFT TRAJECTORY UNCERTAINTY (JPL Horizons data sheets; L-401)
# What each spacecraft's own Horizons data sheet states about how well
# JPL knows its trajectory. A survey of the sheets of all 26 spacecraft
# the orrery draws (2026-10-12; documentation/
# SURVEY_L401_spacecraft_data_sheets_20261012.md) found a figure on two:
# the Voyagers, as a predicted pointing uncertainty seen from Earth, an
# angle, for 2030-Jan-1. Neither sheet states an uncertainty in the
# distance, nor the sigma level. From 2026-10-12 (Tony, option A) to the
# rule's build of 2026-11-29 the orrery's hover converted the larger angle
# at the spacecraft's distance from Earth; since then the rows set no
# figures: the angle is across the line of sight and does not fit the
# distance (L-560, the ruling of 2026-11-28, 19:16). They stay here as
# the evidence held.
# ============================================================

VOYAGER_1_POINTING_RA_2030_ARCSEC = 1.701
# Unit: arcsec
# Status: measured V_SOURCED 2026-10-12 -- a predicted figure JPL prints
# Figures: 4 -- the sheet prints 1.701
# Read: data sheet, the uncertainty paragraph, 2026-10-12, Claude Opus 5.5
# Read+: through the chat's web-fetch tool; Claude Fable 5.1 through the
# Read+: browser pane the same day
# Source: JPL Horizons, spacecraft data sheet for Voyager 1 (-31),
# Source+: revised Aug 19, 2022 -- "Formal predicted geocentric pointing
# Source+: uncertainty on 2030-Jan-1: RA +/- 1.701 arcseconds, DEC +/- 1.535
# Source+: arcseconds"; trajectory a 2022 refit by R. Jacobson; "there has
# Source+: been no new tracking data possible since 1992".
# Ref: https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND='-31'&OBJ_DATA='YES'&MAKE_EPHEM='NO'

VOYAGER_1_POINTING_DEC_2030_ARCSEC = 1.535
# Unit: arcsec
# Status: measured V_SOURCED 2026-10-12 -- a predicted figure JPL prints
# Figures: 4 -- the sheet prints 1.535
# Read: data sheet, the uncertainty paragraph, 2026-10-12, Claude Opus 5.5
# Read+: through the chat's web-fetch tool
# Source: JPL Horizons, spacecraft data sheet for Voyager 1 (-31),
# Source+: revised Aug 19, 2022 -- "DEC +/- 1.535 arcseconds", in the same
# Source+: sentence as the RA figure above.
# Ref: https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND='-31'&OBJ_DATA='YES'&MAKE_EPHEM='NO'

VOYAGER_2_POINTING_RA_2030_ARCSEC = 4.718
# Unit: arcsec
# Status: measured V_SOURCED 2026-10-12 -- a predicted figure JPL prints
# Figures: 4 -- the sheet prints 4.718
# Read: data sheet, the uncertainty paragraph, 2026-10-12, Claude Opus 5.5
# Read+: through the chat's web-fetch tool; Claude Fable 5.1 through the
# Read+: browser pane the same day
# Source: JPL Horizons, spacecraft data sheet for Voyager 2 (-32),
# Source+: revised Aug 19, 2022 -- "Formal predicted geocentric pointing
# Source+: uncertainty on 2030-Jan-1: RA +/- 4.718 arcseconds, DEC +/- 3.715
# Source+: arcseconds"; trajectory a 2022 refit by R. Jacobson of tracking
# Source+: from the Neptune encounter to 1992.
# Ref: https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND='-32'&OBJ_DATA='YES'&MAKE_EPHEM='NO'

VOYAGER_2_POINTING_DEC_2030_ARCSEC = 3.715
# Unit: arcsec
# Status: measured V_SOURCED 2026-10-12 -- a predicted figure JPL prints
# Figures: 4 -- the sheet prints 3.715
# Read: data sheet, the uncertainty paragraph, 2026-10-12, Claude Opus 5.5
# Read+: through the chat's web-fetch tool
# Source: JPL Horizons, spacecraft data sheet for Voyager 2 (-32),
# Source+: revised Aug 19, 2022 -- "DEC +/- 3.715 arcseconds", in the same
# Source+: sentence as the RA figure above.
# Ref: https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND='-32'&OBJ_DATA='YES'&MAKE_EPHEM='NO'

# ============================================================
# COMET NUCLEUS SIZES (L-491)
# The size of each comet's nucleus that the orrery's comet hover prints,
# in the form its source gives it, a radius or a diameter. Until
# 2026-10-26 these were a table typed from memory in
# comet_visualization_shells.py (COMET_NUCLEUS_SIZES, sixteen values with
# no source). Each was looked for that day in JPL's Small-Body Database
# and in open papers (Tony, 2026-10-26: "bring the sourcing into the
# ledger and into this slice"). Nine are here. Six had no size anywhere
# that could be opened -- only upper limits, unpublished data, or agency
# pages naming no work -- and came out: NEOWISE, ISON, West, Lemmon,
# Wierzchos, PANSTARRS. Their hovers print no size. The search, with
# each figure found and what disagrees: documentation/CHECK_L491_comet_
# nucleus_sizes_20261026.md.
# ============================================================

COMET_HALLEY_NUCLEUS_RADIUS_KM = 5.5
# Unit: km
# Status: measured V_SOURCED 2026-10-26 -- open full text
# Figures: 2 -- the table prints 5.5
# Read: Table 1A, column r_n, row 1P/Halley, 2026-10-26, Claude Opus 5.5,
# Read+: twice through the chat's web-fetch tool
# Access: open, https://arxiv.org/pdf/2304.09309
# Source: Knight, M. M., Kokotanekova, R. and Samarasinha, N. H. (2023),
# Source+: "Physical and Surface Properties of Comet Nuclei from Remote
# Source+: Observations", https://arxiv.org/pdf/2304.09309 -- Table 1A gives
# Source+: 1P/Halley's nucleus radius as 5.5 km, after Lamy et al. (2004).
# Also: JPL's Small-Body Database gives an effective diameter of 11.0 km,
# Also+: after the same Lamy et al. (2004), and the axes 14.9 x 8.2 km,
# Also+: after Keller et al. (1987), not opened. The table typed before
# Also+: read "15x8x8 km", which matches neither.

COMET_HALE_BOPP_NUCLEUS_RADIUS_KM = 37
# Unit: km
# Status: measured V_SOURCED 2026-10-26 -- open full text
# Figures: 2 -- the paper prints 37 +/- 3
# Read: the abstract and section 3, 2026-10-26, Claude Opus 5.5 (a helper
# Read+: session of the comets build), through the chat's web-fetch tool
# Access: open, https://arxiv.org/pdf/1210.2785
# Source: Szabo, G. M., Kiss, L. L., Pal, A., Kiss, C., Sarneczky, K.,
# Source+: Juhasz, A. and Hogerheijde, M. R. (2012), "Evidence for Fresh
# Source+: Frost Layer on the Bare Nucleus of Comet Hale-Bopp at 32 AU
# Source+: Distance", https://arxiv.org/pdf/1210.2785 -- "The STM solution
# Source+: is centered at 37+/-3 km size and 8.1+/-0.9% albedo"; a model
# Source+: body of 37 km radius.
# Also: Knight et al. (2023), Table 1A, gives the same 37 km radius after
# Also+: this paper. JPL's Small-Body Database gives an effective diameter
# Also+: of 60 +/- 20 km, after Fernandez (2002), not opened: 30 km as a
# Also+: radius, which this paper's 37 +/- 3 does not reach.

COMET_IKEYA_SEKI_NUCLEUS_RADIUS_KM = 4.3
# Unit: km
# Status: measured V_SOURCED 2026-10-26 -- open full text, an estimate
# Figures: 2 -- the table prints 4.3
# Read: Table 1 and its note, 2026-10-26, Claude Opus 5.5 (a helper
# Read+: session of the comets build), through the chat's web-fetch tool
# Access: open, https://www.astro.umd.edu/~mmk8a/docs/knightetal2010.pdf
# Source: Knight, A'Hearn, Biesecker, Faury, Hamilton, Lamy and Llebaria
# Source+: (2010), "Photometric Study of the Kreutz
# Source+: Comets Observed by SOHO from 1996 to 2005", The Astronomical
# Source+: Journal 139:926-949,
# Source+: https://www.astro.umd.edu/~mmk8a/docs/knightetal2010.pdf --
# Source+: Table 1 gives C/1965 S1 (Ikeya-Seki), before perihelion, a
# Source+: nucleus radius of 4.3 km, estimated from its light curve after
# Source+: Sekanina (2002).

COMET_HYAKUTAKE_NUCLEUS_RADIUS_KM = 2.4
# Unit: km
# Status: measured V_SOURCED 2026-10-26 -- open full text
# Figures: 2 -- the table prints 2.4 +/- 0.5
# Read: Table 1A, column r_n, row C/1996 B2 (Hyakutake), 2026-10-26,
# Read+: Claude Opus 5.5, twice through the chat's web-fetch tool
# Access: open, https://arxiv.org/pdf/2304.09309
# Source: Knight, M. M., Kokotanekova, R. and Samarasinha, N. H. (2023),
# Source+: "Physical and Surface Properties of Comet Nuclei from Remote
# Source+: Observations", https://arxiv.org/pdf/2304.09309 -- Table 1A gives
# Source+: C/1996 B2 (Hyakutake)'s nucleus radius as 2.4 +/- 0.5 km, after
# Source+: Lisse et al. (1999).
# Also: Schleicher and Woodney (Icarus, accepted 2002; preprint
# Also+: https://ftp.lowell.edu/pub/dgs/hyadustpreprint.pdf) find "that
# Also+: Hyakutake's nucleus radius was indeed close to 2.4 km". JPL's
# Also+: Small-Body Database gives a 4.2 km diameter it marks "value
# Also+: unverified".

COMET_3I_ATLAS_NUCLEUS_RADIUS_KM = 1.3
# Unit: km
# Status: measured V_SOURCED 2026-10-26 -- open full text, albedo assumed
# Figures: 2 -- the paper prints 1.3+/-0.2
# Read: the abstract, 2026-10-26, Claude Opus 5.5 (a helper session of the
# Read+: comets build), through the chat's web-fetch tool
# Access: open, https://arxiv.org/html/2601.21569v2
# Source: Hui, Jewitt, Mutchler, Agarwal and Kim (2026), "Nucleus and Postperihelion Activity of Interstellar
# Source+: Object 3I/ATLAS Observed by Hubble Space Telescope",
# Source+: https://arxiv.org/html/2601.21569v2 -- "an effective radius of
# Source+: 1.3+/-0.2 km if assuming a comet-like albedo pV=0.04".
# Also: before perihelion only upper limits were published (Jewitt et
# Also+: al. 2025, 2.8 km; https://arxiv.org/html/2508.02934v1); Cloete,
# Also+: Loeb and Veres (2025) give a lower limit on the diameter of 5 km
# Also+: from a model (https://arxiv.org/html/2509.21408v1), which this
# Also+: measurement does not meet. The table typed before read 8 km.

COMET_MAPS_NUCLEUS_DIAMETER_KM = 0.4
# Unit: km
# Status: measured V_SOURCED 2026-10-26 -- open full text, reported
# Figures: 1 -- the paper prints 0.4
# Read: the introduction, 2026-10-26, Claude Opus 5.5 (a helper session of
# Read+: the comets build), through the chat's web-fetch tool
# Access: open, https://arxiv.org/pdf/2607.25939. The estimate's own paper,
# Access+: Zhang et al. (2026), Research Notes of the AAS 10(3):57, could
# Access+: not be opened (its publisher refused the fetch).
# Source: Sekanina and Krolikowska (2026), "Orbital Motion and
# Source+: History of Sungrazing Comet C/2026 A1 (MAPS)",
# Source+: https://arxiv.org/pdf/2607.25939 -- "the diameter of the nucleus
# Source+: was estimated at 0.4 km by Zhang et al. (2026), based on their
# Source+: infrared imaging of the comet with the James Webb Space
# Source+: Telescope (JWST) on 2026 February 6-7".
# Corrected: 2026-10-26 (L-491) -- the table typed before said "JWST,
# Corrected+: March 2026"; the imaging was February 6-7.

COMET_SCHAUMASSE_NUCLEUS_DIAMETER_KM = 2.6
# Unit: km
# Status: measured V_SOURCED 2026-10-26 -- open database page
# Figures: 2 -- JPL prints 2.6
# Read: phys_par, 2026-10-26, Claude Opus 5.5 (a helper session of the
# Read+: comets build), through the chat's web-fetch tool
# Access: open, https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=24P&phys-par=1.
# Access+: The work it names, Scotti (1994), Bulletin of the AAS
# Access+: 26:1375, could not be opened.
# Source: JPL Small-Body Database, 24P/Schaumasse,
# Source+: https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=24P&phys-par=1 --
# Source+: "effective body diameter" 2.6 km, after Scotti (1994).

COMET_HOWELL_NUCLEUS_DIAMETER_KM = 4.4
# Unit: km
# Status: measured V_SOURCED 2026-10-26 -- open database page
# Figures: 2 -- JPL prints 4.4
# Read: phys_par, 2026-10-26, Claude Opus 5.5, twice through the chat's
# Read+: web-fetch tool
# Access: open, https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=88P&phys-par=1.
# Access+: The work it names, Scotti (1994), Bulletin of the AAS
# Access+: 26:1375, could not be opened.
# Source: JPL Small-Body Database, 88P/Howell,
# Source+: https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=88P&phys-par=1 --
# Source+: "effective body diameter" 4.4 km, after Scotti (1994).
# Corrected: 2026-10-26 (L-491) -- the table typed before read 3 km.

COMET_TEMPEL_2_NUCLEUS_RADIUS_KM = 5.98
# Unit: km
# Status: measured V_SOURCED 2026-10-26 -- open full text
# Figures: 3 -- the table prints 5.98 +/- 0.04
# Read: Table 1A, column r_n, row 10P/Tempel 2, 2026-10-26, Claude Opus
# Read+: 5.5, twice through the chat's web-fetch tool
# Access: open, https://arxiv.org/pdf/2304.09309
# Source: Knight, M. M., Kokotanekova, R. and Samarasinha, N. H. (2023),
# Source+: "Physical and Surface Properties of Comet Nuclei from Remote
# Source+: Observations", https://arxiv.org/pdf/2304.09309 -- Table 1A gives
# Source+: 10P/Tempel 2's nucleus radius as 5.98 +/- 0.04 km, after Lamy et
# Source+: al. (2009).
# Also: Lamy, Toth, Fernandez and Weaver (2004), "The Sizes, Shapes,
# Also+: Albedos, and Colors of Cometary Nuclei" (open,
# Also+: https://physics.ucf.edu/~yfernandez/papers/comets2chapter/comets2reprint.pdf),
# Also+: give semi-axes of 8 to 8.15 km and 4 to 4.3 km; JPL's Small-Body
# Also+: Database an effective diameter of 10.6 km after them. The table
# Also+: typed before read "16x9 km".

# ============================================================
# SAGITTARIUS A* AND GALACTIC-SCALE CONSTANTS
# Migrated 2026-08-25 from sgr_a_star_data.py under L-247, then sourced
# and repaired the same day against three independent returns
# (documentation/CONVERGENCE_L247_sgr_a_constants.md).
#
# Epoch policy, Tony's ruling 2026-08-25: the most recent publication
# that reports a value AS A RESULT is authoritative, and the value it
# replaces is recorded rather than overwritten. A later paper that
# merely carries the quantity as a fit parameter or quotes it in
# passing does not supersede the paper that measured it.
# ============================================================

GRAVITATIONAL_CONSTANT_SI = 6.67430e-11
# Note: units m^3 kg^-1 s^-2. Measured, not exact: the relative standard
# Note+: uncertainty is 2.2e-05, so a bare literal reads as more
# Note+: precise than the quantity is.
# Source: CODATA 2022 -- Mohr, Newell, Taylor & Tiesinga (2025),
# Source+: Rev. Mod. Phys. 97, 025002,
# Source+: doi:10.1103/RevModPhys.97.025002. Published as
# Source+: 6.67430(15)e-11.
# Cross-checked: Claude 2026-08-25 -- CODATA 2022 (worksheet_claude-opus-5_L247_sgr_a_constants_20260825.md)
# Cross-checked: GPT 2026-08-25 -- CODATA 2022 (worksheet_gpt-5.6-sol_L247_sgr_a_constants_20260825.md)
# Cross-checked: Gemini 2026-08-25 -- CODATA 2018/2022 (worksheet_gemini-2.5-pro_L247_sgr_a_constants_20260825.md)
# Note: the three legs agree on the value digit for digit and differ
# Note+: only on which adjustment to name. The 2022 adjustment took in
# Note+: no new competitive datum for G, so 2018 and 2022 publish the
# Note+: same central value; 2022 is named here as the current
# Note+: authority.

SPEED_OF_LIGHT_M_S = SPEED_OF_LIGHT_KM_S * 1000
# Derived: the store already holds this quantity in km/s. Carrying a
#          second literal would put two spellings of one exact value in
#          one file, which is the failure L-247 exists to close.

GM_SUN_SI = 1.3271244e20
# Unit: m3_s2
# Status: measured V_CROSS_CHECKED 2026-09-19 -- belongs to no body's slice; it
# Status+: is visited with Earth's because the Hill sphere needs it.
# Figures: exact -- IAU 2015 Resolution B3 nominal values are exact by
# Figures+: definition and are conversion factors, not measurements.
# Read: Table 1, Prsa et al. 2016, AJ 152:41 (arXiv:1605.09788), 2026-09-19, Claude Opus 5
# Note: the nominal solar mass parameter, units m^3 s^-2. EXACT by
# Note+: definition -- it is a conversion constant, not a measurement
# Note+: of the Sun.
# Source: IAU 2015 Resolution B3, published as Prsa et al. (2016),
# Source+: AJ 152, 41, doi:10.3847/0004-6256/152/2/41.
# Cross-checked: Claude 2026-08-25 -- IAU 2015 B3 (worksheet_claude-opus-5_L247_sgr_a_constants_20260825.md)
# Cross-checked: GPT 2026-08-25 -- IAU 2015 B3 (worksheet_gpt-5.6-sol_L247_sgr_a_constants_20260825.md)
# Cross-checked: Gemini 2026-08-25 -- IAU 2015 B3 (worksheet_gemini-2.5-pro_L247_sgr_a_constants_20260825.md)

BOLTZMANN_CONSTANT_J_PER_K = 1.380649e-23
# Unit: j_per_k
# Status: measured V_SOURCED 2026-10-19 -- agency page, open
# Figures: exact -- prints 7. Exact by the definition of the kelvin.
# Read: "CODATA Recommended Values of the Fundamental Physical Constants:
# Read+: 2022", NIST wall chart PDF, 2026-10-19, Claude Opus 5.5.
# Source: NIST, "CODATA Recommended Values of the Fundamental Physical
# Source+: Constants: 2022", https://www.physics.nist.gov/cuu/pdf/wall_2022.pdf
# Source+: -- "Boltzmann constant k 1.380 649 x 10^-23 (exact) J K^-1".
# Note: belongs to no body's slice; added for the corona's density model
# Note+: (L-410), with PROTON_MASS_KG.

PROTON_MASS_KG = 1.67262192595e-27
# Unit: kg
# Status: measured V_SOURCED 2026-10-19 -- agency page, open
# Figures: 12 -- the source prints 1.672 621 925 95(52) x 10^-27, uncertainty 5.2e-37.
# Read: as BOLTZMANN_CONSTANT_J_PER_K, 2026-10-19, Claude Opus 5.5.
# Source: NIST, "CODATA Recommended Values of the Fundamental Physical
# Source+: Constants: 2022", https://www.physics.nist.gov/cuu/pdf/wall_2022.pdf
# Source+: -- "proton mass m_p 1.672 621 925 95(52) x 10^-27 kg".

M3_PER_KM3 = 1.0e9
# Unit: m3_per_km3
# Status: declared 2026-09-19 -- an exact unit conversion, 1 km^3 = 1e9 m^3.
# Status+: Belongs to no body's slice. It exists because a bare 1.0e-9
# Status+: inside the Hill sphere expression converted cubic metres to
# Status+: cubic kilometres where nothing could see that it carried a
# Status+: unit, and test_dimensions.py read the result as a MISMATCH of
# Status+: exactly 1000x. Naming the factor is the fix.
# Figures: exact -- a definition, not a measurement.

EARTH_HILL_SPHERE_KM = KM_PER_AU * (EARTH_GM_KM3_S2 * M3_PER_KM3 / (3.0 * GM_SUN_SI)) ** (1.0 / 3.0)
# Unit: km
# Status: derived -- inherits KM_PER_AU, EARTH_GM_KM3_S2, M3_PER_KM3, GM_SUN_SI
# Figures: 3 -- THE RELATION ITSELF IS THE LIMIT, not the inputs. Rule 3
# Figures+: counts measured inputs, and by that route this would be seven:
# Figures+: EARTH_GM_KM3_S2 carries nine, every other input is exact, and
# Figures+: a = 1 AU agrees with Earth's semi-major axis to seven. But the
# Figures+: Hill radius is an approximation in its own right -- using
# Figures+: Earth's perihelion distance instead of its mean distance moves
# Figures+: it by more than one percent -- so seven figures claim a
# Figures+: precision the formula cannot deliver whatever its inputs carry.
# Figures+: Corrected 2026-09-19 from 7: the old line declared seven and
# Figures+: then said in its own next sentence to report three, and the
# Figures+: gallery formats from the declared count, so a visitor was shown
# Figures+: 234.6388 Earth radii. Owed to provenance-discipline's next
# Figures+: bump: a row may declare FEWER figures than its inputs support
# Figures+: when the relation is itself approximate, with the reason in
# Figures+: words on the row. (Fable's review of C1, Finding 3.)
# Derived: r_H = a (m / 3M)^(1/3) with a = 1 AU, m/M = GM_E / GM_Sun =
# Derived+: 398600.4418 / 1.3271244e11 = 3.00349e-6; (m/3M)^(1/3) =
# Derived+: 0.0100039; x 149,597,870.7 km = 1,500,000 km, three figures.
# Derived+: Placed here, not in the Earth block above, because it needs
# Derived+: GM_SUN_SI and this file is read top-down (L-291).
# Note: a = 1 AU exactly. Earth's semi-major axis is 1.00000011 AU (NASA
# Note+: Earth Fact Sheet), agreement to seven figures, so the rounding is
# Note+: below everything else in the derivation.
# Ref: https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html
EARTH_HILL_SPHERE_RADII = EARTH_HILL_SPHERE_KM / EARTH_EQUATORIAL_RADIUS_KM
# Unit: r_earth
# Conversion: of EARTH_HILL_SPHERE_KM -- computed from that row, which carries the
# Conversion+: source and the count; the export serves this value as
# Conversion+: that row's "in" (provenance-discipline 2.22, Rule 3;
# Conversion+: L-345, patch D20).

MERCURY_HILL_SPHERE_PER_SUN_DISTANCE = (MERCURY_GM_KM3_S2 * M3_PER_KM3 / (3.0 * GM_SUN_SI)) ** (1.0 / 3.0)
# Unit: length_ratio
# Status: derived -- inherits MERCURY_GM_KM3_S2, M3_PER_KM3, GM_SUN_SI
# Figures: 3 -- THE RELATION ITSELF IS THE LIMIT, as on Earth's Hill sphere.
# Figures+: MERCURY_GM_KM3_S2 alone would carry eleven.
# Figures+: Pearce and Wyatt's formula for an eccentric orbit
# Figures+: (https://arxiv.org/abs/1406.7294, equation 9) gives a smallest size
# Figures+: about 2 percent less.
# Derived: (m / 3M)^(1/3) = 0.00381. Mercury's distance from the Sun times
# Derived+: this is its Hill sphere's radius on that date.
# Note: BepiColombo's encounter draws the sphere for each date with it (L-529).

MERCURY_HILL_SPHERE_SMALLEST_KM = MERCURY_SEMI_MAJOR_AXIS_AU * (1.0 - MERCURY_ECCENTRICITY) * KM_PER_AU * MERCURY_HILL_SPHERE_PER_SUN_DISTANCE
# Unit: km
# Status: derived -- inherits MERCURY_SEMI_MAJOR_AXIS_AU, MERCURY_ECCENTRICITY,
# Status+: KM_PER_AU, MERCURY_HILL_SPHERE_PER_SUN_DISTANCE
# Figures: 3 -- set by MERCURY_HILL_SPHERE_PER_SUN_DISTANCE.
# Derived: r_H = a (1 - e) (m / 3M)^(1/3), Mercury nearest the Sun =
# Derived+: 175,000 km, 71.9 Mercury radii.
# Note: a fixed Hill sphere is drawn at its smallest size
# Note+: (orrery-coding-conventions; Tony, 2026-12-24, 19:10). It replaces
# Note+: 94.4 radii, which matched no convention (L-177).

MERCURY_HILL_SPHERE_LARGEST_KM = MERCURY_SEMI_MAJOR_AXIS_AU * (1.0 + MERCURY_ECCENTRICITY) * KM_PER_AU * MERCURY_HILL_SPHERE_PER_SUN_DISTANCE
# Unit: km
# Status: derived -- inherits MERCURY_SEMI_MAJOR_AXIS_AU, MERCURY_ECCENTRICITY,
# Status+: KM_PER_AU, MERCURY_HILL_SPHERE_PER_SUN_DISTANCE
# Figures: 3 -- set by MERCURY_HILL_SPHERE_PER_SUN_DISTANCE.
# Derived: r_H = a (1 + e) (m / 3M)^(1/3), Mercury farthest from the Sun =
# Derived+: 266,000 km, 109 Mercury radii.
# Note: where the dashed circle is drawn (L-454, kind 4).

SOLAR_MASS_KG = GM_SUN_SI / GRAVITATIONAL_CONSTANT_SI
# Derived: 1.3271244e20 / 6.67430e-11 = 1.9884098707e30 kg.
# Derived+: Previous hardcoded value was 1.989e30, which is 0.0297%
# Derived+: high. It was not a typo. Dividing the same exact GM by the
# Derived+: CODATA 1986 G, 6.67259e-11, gives 1.98892e30 -- 1.989e30 to
# Derived+: four figures. The number moved because G moved, not because
# Derived+: the Sun did.
# Resolved: worksheet_gpt-5.6-sol_L247_sgr_a_constants_20260825.md constants_new.py::SOLAR_MASS_KG -- literal replaced by a derivation from the IAU-exact GM, value 1.989e30 to 1.9884098707e30 (L-247)
# Note: written as a derivation rather than as a corrected literal
# Note+: (Tony's ruling, 2026-08-25). The product G x M is known far
# Note+: better than either factor, and this file holds both. Carried
# Note+: as two literals, their product was 1.32751827e20 against a
# Note+: defined 1.3271244e20 -- 0.030% off a quantity the IAU declares
# Note+: exact, implicitly, where nothing watched it. Derived, the
# Note+: product is exact by construction and cannot drift when CODATA
# Note+: next moves G.
# Note: the kilogram value still inherits G's 2.2e-05 uncertainty. What
# Note+: the derivation fixes is the PRODUCT, not the precision of the
# Note+: mass.

M_PER_AU = KM_PER_AU * 1000
# Derived: 1 AU in metres, from the IAU 2012 definition above.
# Note: replaces AU_TO_METERS in sgr_a_star_data.py, renamed to match
#       this file's KM_PER_AU direction rather than the AU_TO_ one.

SGR_A_MASS_SOLAR = 4.297e6
# Source: GRAVITY Collaboration (2022), "Mass distribution in the
# Source+: Galactic Center based on interferometric astrometry of
# Source+: multiple stellar orbits", A&A 657, L12,
# Source+: doi:10.1051/0004-6361/202142465. Published as
# Source+: 4.297 +/- 0.012 (stat) +/- 0.040 (sys) e6 solar masses.
# Cross-checked: GPT 2026-08-25 -- GRAVITY Collaboration 2022 (worksheet_gpt-5.6-sol_L247_sgr_a_constants_20260825.md)
# Resolved: worksheet_gpt-5.6-sol_L247_sgr_a_constants_20260825.md constants_new.py::SGR_A_MASS_SOLAR -- advanced from the 2019 to the 2022 GRAVITY determination, 4.154e6 to 4.297e6, under the epoch policy above (L-247)
# Review-note: the value this replaces was 4.154e6, GRAVITY
#              Collaboration (2019), A&A 625, L10,
#              doi:10.1051/0004-6361/201935656, Table 1. It was held
#              here until 2026-08-25 under a source line reading only
#              "GRAVITY Collaboration 2019", which named no paper, DOI
#              or table. Recorded rather than deleted, per the epoch
#              policy above.
# Review-note: ONE cross-check leg, not two. Of the three returns, only
#              GPT reached the 2022 value; the Claude return noted that
#              a successor exists without giving its numbers, and the
#              Gemini return gave the 2022 distance in prose but not the
#              mass. A second independent leg is owed on this row.
# Note: this value and SGR_A_DISTANCE_PC below came out of the same
# Note+: orbit fit of the same stars and are strongly correlated. If
# Note+: either is ever updated, the other moves in the SAME edit and
# Note+: from the SAME paper. A newer distance beside an older mass is
# Note+: a pair no publication supports, and no single-value check
# Note+: would catch it, because each number would remain individually
# Note+: citable.

SGR_A_DISTANCE_PC = 8277.0
# Note: parsecs is what the primary publications actually report. This
# Note+: file stores the published quantity and derives the display
# Note+: one, the same shape as GM_SUN_SI above.
# Source: GRAVITY Collaboration (2022), A&A 657, L12,
# Source+: doi:10.1051/0004-6361/202142465. Published as
# Source+: R_0 = 8277 +/- 9 (stat) pc, with a stated systematic near
# Source+: 30 pc.
# Review-note: NO cross-check leg, and the absence is the honest state.
#              A cross-check line naming the GPT worksheet stood here
#              from 2026-08-25 until later the same day, when the
#              checker reported UNMATCHED: no row in that worksheet is
#              about SGR_A_DISTANCE_PC. The worksheet's row 5 is about
#              SGR_A_DISTANCE_LY and the value it examined was 26670.0.
#              This name did not exist when the request went out. The
#              line was removed rather than reworded, because an
#              annotation asserting a check that was not performed on
#              this name is the failure this apparatus exists to catch.
# Review-note: what the returns DO support: the GPT row 5 reached
#              R_0 = 8277 pc from GRAVITY 2022, and the Gemini Findings
#              prose states the same figure while attributing it to
#              "GRAVITY 2021". Neither is a verdicted row about this
#              constant. A dispatch is owed on this name.
# Note: paired with SGR_A_MASS_SOLAR -- see the note on that row.

SGR_A_DISTANCE_LY = SGR_A_DISTANCE_PC * PARSEC_TO_AU / AU_PER_LIGHT_YEAR
# Derived: 8277 pc x 3.2615637772 ly/pc = 26995.963 light-years.
# Derived+: Previous hardcoded value was 26670.0, which is the 2019
# Derived+: R_0 of 8178 pc converted (26673.07) and rounded to four
# Derived+: significant figures. Inverted, 26670.0 ly is 8177.06 pc,
# Derived+: which matches no column of the 2019 Table 1.
# Resolved: worksheet_gpt-5.6-sol_L247_sgr_a_constants_20260825.md constants_new.py::SGR_A_DISTANCE_LY -- 26670.0 literal retired; the value now derives from a sourced SGR_A_DISTANCE_PC at the 2022 R_0 (L-247)
# Note: the trailing .0 on the old literal asserted 0.1 ly against a
# Note+: real uncertainty near 100 ly, overstated by three orders of
# Note+: magnitude. Deriving removes the claim rather than restating
# Note+: it.

