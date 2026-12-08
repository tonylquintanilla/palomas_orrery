"""
once_around.py -- how long a moon takes to go once around its planet,
measured from where JPL places it over many trips (L-536).

WHY IT EXISTS

    The period the orrery fetched for a moon is JPL's osculating period:
    the period of the ellipse that fits the moon's path at one instant.
    Close to a planet that ellipse is not the moon's real orbit. Io's
    fitted period runs from 1.771283 to 1.771488 days over 125 nights,
    always longer than the 1.769138 days Io actually takes to go once
    around Jupiter by JPL's own positions; Phobos's is 0.3192 against
    0.31893 (the survey of Nov 30,
    documentation/SURVEY_L557_real_miss_and_period_20261130.md). Tony's
    ruling of Dec 1, 09:33, "As recommended": a visitor is given the time
    once around, measured from JPL's positions over many orbits, in the
    orrery and on the website alike. The design record is
    documentation/DESIGN_L557_L536_period_miss_fallback_20261201.md; the
    brief documentation/COORD_L536_L558_orrery_periods_fallback_brief_v2_20261201.md.

    It is a NEW figure, stored beside the fitted one and never in its
    place: every place that draws an orbit or dates its markers keeps the
    fitted period, which belongs to the fitted orbit (the review of Dec 1,
    item 4). Only the printed period and its sentence take this one.

THE MEASURE (method, horizons-orbital-mechanics, Once Around)

    - JPL's positions of the moon around the centre its period was taken
      around (the record's own), asked of Horizons as vectors, ORBITS
      fitted periods back from the day measured, in ORBITS x PER_ORBIT
      equal steps: one eighth of an orbit, under a quarter, so whole turns
      count without doubt. Nereid, whose orbit is long and narrow, is
      asked at 32 positions a trip (PER_ORBIT_BY_TARGET, L-558).
    - The angle is the moon's longitude in the plane its orbit turns
      about (the review of Part 1, Dec 1, item 1; Tony, 15:20): the plane
      JPL's table of mean elements refers the moon to, REFERENCE_PLANES --
      the ecliptic for the Moon, each moon's Laplace plane for Mars's,
      Jupiter's and Saturn's. A moon the table gives no pole for is
      measured in its orbit's mean plane, the plane square to the average
      of r x v, and its axis stray says whether that matters. Each step
      adds the longitude moved forward, 0 to 360 degrees.
    - THE AXIS STRAY: the largest angle between the orbit's axis at a
      sample (r x v) and its mean over the span. Where it is more than
      about half a degree, the orbit's plane turns and the plane the
      longitude is taken in decides the figure: a plane the orbit does not
      turn about counts a little too fast, and both halves share that
      bias, so the halves cannot see it. The Moon's strays 4.7 degrees.
    - The once-around period is 360 degrees over the slope of a straight
      line fitted to that longitude against time. The same over each half
      of the span gives two more. The printed figures are earned by the
      Report test (provenance-discipline) on the largest difference among
      the three, unrounded: orbital_period.once_around_error, then
      orbital_period.printed, the one formatter of a period. Never the
      fit's own error, since what the fit leaves over repeats with the
      orbit and is not random.
    - The trips counted are the whole turns the longitude made.

WHICH BODIES

    Every moon: an entry of celestial_objects.py with object_type
    'satellite' whose cached period record was taken around anything but
    the Sun or the solar system's barycentre. One measure is made for each
    target and centre, and every record of that pair gets the same block
    (the Moon's two records, one for each view, read alike: the review of
    Part 1, item 3). One body that is not a moon is measured too: one whose
    entry names the centre its period is taken around (export_objects'
    period_centre), Pluto around the centre of mass it circles with
    Charon, '@9' (L-558, Pluto's fold, the review's point 1). Since that
    fold no record is taken around Pluto's own centre. A body around the
    Sun is not measured here: whether the rule reaches them is Tony's (the
    brief, Part 1), on L-536's sheet.

WHEN

    A record is due when it carries no 'once_around', when its once_around
    was measured REFRESH_DAYS or more ago, or when it was measured around
    another centre or of another target than the record now names. Most
    runs ask nothing.

WHAT MAKES IT FAIL

    Any failure to get JPL's answer is "could not reach JPL": nothing is
    saved for that body and nothing more is asked today; the verdict says
    UNREACHABLE by name. A measure whose two halves disagree by more than
    HALVES_LIMIT of its period, or that counts fewer than MIN_TRIPS trips,
    is refused by name and nothing is saved for it (FAIL). Exit 1 for
    either; 0 for PASS and NOTHING DUE.

WHAT IT WRITES

    data/osculating_cache.json, through osculating_cache_manager's
    save_cache: one 'once_around' block inside each measured period
    record. osculating_cache_manager carries it forward when the fitted
    record is fetched again around the same centre and target.

RUN COMMAND

    python once_around.py

    The maintenance run runs it as a generator just after the Period
    fetch, by day and at night. Its offline test is test_once_around.py,
    on JPL's answers recorded in
    documentation/worksheets/once_around_answers_L536.json.

Role: devtool
Domain: dev_tools

Module created: December 1, 2026 with Anthropic's Claude Opus 5.5 (L-536,
the time once around; Part 1 of the brief of Dec 1, version 2).
Module updated: December 1, 2026, afternoon, with Anthropic's Claude Opus
5.5 (L-536, the four fixes of Tony's word of 15:20, from the review of
Part 1: the longitude in the plane the orbit turns about, REFERENCE_PLANES
from JPL's table of mean elements, and each moon's axis stray recorded;
the figures by the Report test on the largest difference among the whole
and its halves, unrounded; one measure per target and centre, so every
view of a body prints one figure.)
Module updated: December 4, 2026 with Anthropic's Claude Opus 5.5 (L-574:
TABLE_TILT_DEG, each stored moon's tilt from its plane as JPL's table
prints it, read by retrograde.py; nothing here uses it.)
Module updated: December 5, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Uranus's fold, Part 3: REFERENCE_PLANES and TABLE_TILT_DEG gain Uranus's
seven moons, the five large in Jacobson and Park's pole, Portia and Mab in
JPL's table's; no code changed.)
Module updated: December 6, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Neptune's fold, Part 3: REFERENCE_PLANES and TABLE_TILT_DEG gain Neptune's
six, five in the IAU's pole of Dec 6, 2026, Nereid in the ecliptic;
PER_ORBIT_BY_TARGET and per_orbit_for ask Nereid at 32 positions a trip,
Tony's ruling of 15:57; a record measured at another count is due again.)
Module updated: December 6, 2026, night, with Anthropic's Claude Opus 5.5
(L-558, after Tony's look: TABLE_PLANE_ONLY names Nereid's ecliptic as a
plane not read as the one its orbit turns around; no measure changed.)
Module updated: December 7, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Pluto's fold, Part 3: REFERENCE_PLANES and TABLE_TILT_DEG gain the Pluto
system's six, Pluto and its five moons, in the pole of JPL's PLU060
solution; object_types names the record of a body whose entry names its
period centre, so Pluto around '@9' is measured as a moon is.)
Module updated: December 8, 2026 with Anthropic's Claude Opus 5.5 (L-558,
Pluto's fold, the review of Part 3, point 2: is_moon_record leaves out a
view's own record whose period that view never prints
(orbital_period.printed_elsewhere), so the Pluto view's '<moon>@999',
which only draw, are not measured.)
"""

import ast
import datetime
import math
import os
import sys

import utc_clock   # L-504: the clock read as UTC
from utc_clock import HORIZONS_CACHE

LINE = "=" * 70

ORBITS = 80
# Source: the design record of Dec 1 (DESIGN_L557_L536_period_miss_fallback_20261201.md),
# Source+: section 1, Tony's ruling of 09:33, "measured from JPL's
# Source+: positions over many orbits", and sentence P's example "80
# Source+: trips"; the survey's Io was 80 orbits of stored nights. A
# Source+: count we chose, method, not a measurement.

PER_ORBIT = 8
# Source: the review of Dec 1 (REVIEW_L536_L558_orrery_brief_20261201.md),
# Source+: item 6, "at a step under a quarter of an orbit"; one eighth
# Source+: is our choice inside it. Method, not a measurement.

REFRESH_DAYS = 30
# Source: the Horizons check's 30-day cycle (horizons-orbital-mechanics,
# Source+: Where the Check Lives), followed here; a count we chose.

MIN_TRIPS = 40
# Source: our choice, method: half of ORBITS. A measure that counts fewer
# Source+: whole turns did not follow the moon over many orbits and is
# Source+: refused.

HALVES_LIMIT = 1.0e-3
# Source: our choice, method: the two halves of a measure must agree to
# Source+: within a thousandth of the period, or the measure is refused
# Source+: as not a steady once-around (the widest seen on Dec 1,
# Source+: Europa's, 1.7e-5 of its period over 80 orbits).

PER_ORBIT_BY_TARGET = {'802': 32}
# Source: documentation/worksheets/measure_L558_nereid_once_around_sampling_20261206.py
# Source+: and .json: at 8 positions a trip Nereid's two halves differed by
# Source+: 0.96 of HALVES_LIMIT over the span ending Dec 6, 2026, and by
# Source+: 1.11 (refused) over the span ending 1825 days earlier; at 32
# Source+: by 0.00 to 0.07 on every date. Eight positions a trip are 45 days
# Source+: apart, and Nereid (e 0.75) passes its periapsis faster than
# Source+: that, so the gap was the measure's, not the orbit's. Tony's
# Source+: ruling of Dec 6, 15:57 ("A"): Nereid at 32 positions a trip, the
# Source+: refusal kept as it is for every moon (the design record,
# Source+: documentation/DESIGN_L558_neptune_fold_20261206.md, section 4,
# Source+: point 1). By Horizons id; every other moon takes PER_ORBIT.

HELIO_CENTRES = ("@sun", "@10", "sun", "10", "@0", "0", "@ssb", "ssb")

STRAY_NAMED_DEG = 0.5
# Source: Tony's word of Dec 1, 15:20, from the review of Part 1, item 1:
# Source+: "where it is more than about half a degree, name the plane used
# Source+: and why". A threshold for what the report names, not a
# Source+: measurement.

# The plane each moon's longitude is taken in: the reference plane of
# JPL's table of mean elements, by the moon's Horizons id, as (pole's
# right ascension, pole's declination, both ICRF degrees, or None for the
# ecliptic; the plane's words).
# Source: JPL Solar System Dynamics, "Planetary Satellite Mean Elements",
# Source+: https://ssd.jpl.nasa.gov/sats/elem/sep.html, read 2026-12-01
# Source+: by this session (urllib, the page's own text): "Satellites of
# Source+: Earth mean ecliptic orbital elements" (Moon, DE405/LE405);
# Source+: "Satellites of Mars mean orbital elements referred to the local
# Source+: Laplace planes" (MAR099) and the same for Jupiter (JUP365) and
# Source+: Saturn (SAT441), whose R.A. and Dec. columns are the "right
# Source+: ascension [and] declination of the Laplace-plane pole postion
# Source+: w.r.t. ICRF", in degrees: Phobos 317.7 52.9, Deimos 316.6 53.5,
# Source+: Io, Europa, Metis, Adrastea, Amalthea, Thebe 268.1 64.5,
# Source+: Ganymede 268.2 64.6, Callisto 268.7 64.8, Titan 36.4 84.0. The
# Source+: Laplace plane, the page's words: "the plane in which the
# Source+: satellite's nodal precession is contained (on average)".
# Source+: "Satellites of Pluto mean equatorial orbital elements" gives
# Source+: Charon i = 0.0 and no pole; until Dec 7, 2026 Charon was
# Source+: measured in its own orbit's mean plane. Read again 2026-12-07 by
# Source+: the Pluto fold's sessions (L-558): the table (PLU060, epoch
# Source+: 2000-01-01.5) is "mean equatorial", so its plane is Pluto's
# Source+: system's equator, and it prints no pole. The pole stored for
# Source+: Pluto and its five moons is the one JPL's paper on PLU060 fits:
# Source+: Brozovic and Jacobson (2024), AJ 167:256,
# Source+: https://doi.org/10.3847/1538-3881/ad39f0, Section 3.4, Charon's
# Source+: orbit pole fitted over 5000 years: "R.A. = 133.0073 + 0.0036 T
# Source+: deg" and "decl. = -6.2449 + 2.5 x 10^-5 T deg", T in Julian
# Source+: centuries from J2000 (the rates, under four thousandths of a
# Source+: degree by 2100, are not modelled); NAIF's plu060.cmt carries the
# Source+: same pole as ZACPL9 and ZDEPL9 (documentation/worksheets/
# Source+: read_L558_plu060_cmt_20261207.txt, its line 78).
# Source+: It is 0.083 degrees from the IAU's pole of Pluto,
# Source+: constants_new.planet_poles['Pluto']; the small moons' tilts
# Source+: from it are JPL's table's, below. Tony's "Yes" of Dec 7 to the figures
# Source+: (documentation/DESIGN_L558_pluto_fold_20261207.md, rulings 7 and
# Source+: 11, section 4, point 7).
# Source+: Read again 2026-12-03 by the Saturn fold's session (L-558,
# Source+: urllib, the page's own text), for Saturn's twelve: the SAT441
# Source+: table ("mean orbital elements referred to the local Laplace
# Source+: planes", Ref. 36) gives Mimas, Enceladus, Tethys, Dione, Rhea
# Source+: 40.6 83.5, Titan 36.4 84.0, Hyperion 40.2 83.6, Iapetus 288.7
# Source+: 78.9, Phoebe 276.0 67.5; the SAT415 table (the same words,
# Source+: Ref. 17) gives Prometheus, Pandora, Pan 40.6 83.5.
# Source+: Read again 2026-12-05 by the Uranus fold's session (L-558,
# Source+: urllib, the page's own text), for Uranus's seven: the URA184
# Source+: table ("mean orbital elements referred to the local Laplace
# Source+: planes", Ref. 10) gives Portia and Mab 77.3 15.2. The URA182
# Source+: table, "Satellites of Uranus mean equatorial orbital elements",
# Source+: prints no pole: its plane is Uranus's equator. For Miranda,
# Source+: Ariel, Umbriel, Titania and Oberon the pole stored is Uranus's
# Source+: as JPL's paper on URA182 gives it at J2000, 77.311258 and
# Source+: +15.171977 degrees: Robert A. Jacobson and Ryan S. Park, "The
# Source+: Orbits of Uranus, Its Satellites and Rings, the Gravity Field of
# Source+: the Uranian System, and the Orientation of the Poles of Uranus
# Source+: and Its Satellites", AJ 169:65 (2025),
# Source+: https://doi.org/10.3847/1538-3881/ad99d1, the pole equation,
# Source+: read from the equation's image (NAIF's ura184 kernels carry
# Source+: ZACPL7 77.31186 and ZDEPL7 15.17140, a second reading). URA182
# Source+: is the solution JPL's table takes the five moons' elements
# Source+: from, and NAIF's notes on ura184 show Horizons serves 701 to
# Source+: 705 from it unchanged. It is the end opposite the IAU's north,
# Source+: alpha0 257.311, delta0 -15.175 (Archinal et al. 2018, Table 1;
# Source+: constants_new.planet_poles['Uranus']), 0.003 degrees from that
# Source+: pole turned over. Measured Dec 5, each moon's tilt from it
# Source+: agrees with the table's within 0.1 degrees (Oberon 0.09 the
# Source+: widest; documentation/worksheets/
# Source+: measure_L558_uranus_planes_once_around_20261205.json). Tony's
# Source+: ruling of Dec 5, 15:57 ("A"; the fold's design record,
# Source+: documentation/DESIGN_L558_uranus_fold_20261205.md, item 4).
# Source+: Read again 2026-12-06 by the Neptune fold's session (L-558,
# Source+: urllib, the page's own text), for Neptune's six: "Satellites of
# Source+: Neptune mean equatorial orbital elements" (NEP098, epoch
# Source+: 2000-01-01.5) prints no pole: its plane is Neptune's equator.
# Source+: For Despina, Galatea, Larissa, Proteus and Triton the pole
# Source+: stored is constants_new.planet_poles['Neptune'], 299.505 and
# Source+: 42.961, the IAU's pole worked at 2026-12-06 from NAIF's
# Source+: pck00011.tpc (the IAU 2015 values; the report itself not
# Source+: opened); typed here, as Uranus's are, and held equal to that
# Source+: row by test_retrograde.py. Measured Dec 6, each moon's tilt from
# Source+: it agrees with the table's within 0.06 degrees (Proteus's
# Source+: 0.540 for 0.6 the widest; documentation/worksheets/
# Source+: measure_L558_neptune_planes_once_around_20261206.json). Tony's
# Source+: ruling of Dec 6, 10:36 ("A"; the fold's design record,
# Source+: documentation/DESIGN_L558_neptune_fold_20261206.md, Decision 4).
# Source+: Nereid: the NEP105 table, "Satellites of Neptune mean ecliptic
# Source+: orbital elements", gives the ecliptic, so Nereid is measured in
# Source+: the ecliptic, as JPL's table has it. Three facts the record
# Source+: carries (its section 4, point 2): the table's Nereid is NEP105's
# Source+: row while Horizons serves NEP098's Nereid; NEP098's Nereid
# Source+: measured 5.023 degrees from the ecliptic; and whether the
# Source+: ecliptic is the plane Nereid's orbit turns around was not read.
ECLIPTIC = None
REFERENCE_PLANES = {
    '301': (ECLIPTIC, "the ecliptic, the plane the Moon's orbit turns about"),
    '401': ((317.7, 52.9), "Phobos's Laplace plane"),
    '402': ((316.6, 53.5), "Deimos's Laplace plane"),
    '501': ((268.1, 64.5), "Io's Laplace plane"),
    '502': ((268.1, 64.5), "Europa's Laplace plane"),
    '503': ((268.2, 64.6), "Ganymede's Laplace plane"),
    '504': ((268.7, 64.8), "Callisto's Laplace plane"),
    '505': ((268.1, 64.5), "Amalthea's Laplace plane"),
    '514': ((268.1, 64.5), "Thebe's Laplace plane"),
    '515': ((268.1, 64.5), "Adrastea's Laplace plane"),
    '516': ((268.1, 64.5), "Metis's Laplace plane"),
    '601': ((40.6, 83.5), "Mimas's Laplace plane"),
    '602': ((40.6, 83.5), "Enceladus's Laplace plane"),
    '603': ((40.6, 83.5), "Tethys's Laplace plane"),
    '604': ((40.6, 83.5), "Dione's Laplace plane"),
    '605': ((40.6, 83.5), "Rhea's Laplace plane"),
    '606': ((36.4, 84.0), "Titan's Laplace plane"),
    '607': ((40.2, 83.6), "Hyperion's Laplace plane"),
    '608': ((288.7, 78.9), "Iapetus's Laplace plane"),
    '609': ((276.0, 67.5), "Phoebe's Laplace plane"),
    '616': ((40.6, 83.5), "Prometheus's Laplace plane"),
    '617': ((40.6, 83.5), "Pandora's Laplace plane"),
    '618': ((40.6, 83.5), "Pan's Laplace plane"),
    '701': ((77.311258, 15.171977), "Uranus's equator, Jacobson and Park's pole"),
    '702': ((77.311258, 15.171977), "Uranus's equator, Jacobson and Park's pole"),
    '703': ((77.311258, 15.171977), "Uranus's equator, Jacobson and Park's pole"),
    '704': ((77.311258, 15.171977), "Uranus's equator, Jacobson and Park's pole"),
    '705': ((77.311258, 15.171977), "Uranus's equator, Jacobson and Park's pole"),
    '712': ((77.3, 15.2), "Portia's Laplace plane"),
    '726': ((77.3, 15.2), "Mab's Laplace plane"),
    '801': ((299.505, 42.961), "Neptune's equator, the IAU's pole"),
    '805': ((299.505, 42.961), "Neptune's equator, the IAU's pole"),
    '806': ((299.505, 42.961), "Neptune's equator, the IAU's pole"),
    '807': ((299.505, 42.961), "Neptune's equator, the IAU's pole"),
    '808': ((299.505, 42.961), "Neptune's equator, the IAU's pole"),
    '802': (ECLIPTIC, "the ecliptic, the plane JPL's table measures Nereid from"),
    '999': ((133.0073, -6.2449), "the plane of Charon's orbit, JPL's PLU060 pole"),
    '901': ((133.0073, -6.2449), "the plane of Charon's orbit, JPL's PLU060 pole"),
    '902': ((133.0073, -6.2449), "the plane of Charon's orbit, JPL's PLU060 pole"),
    '903': ((133.0073, -6.2449), "the plane of Charon's orbit, JPL's PLU060 pole"),
    '904': ((133.0073, -6.2449), "the plane of Charon's orbit, JPL's PLU060 pole"),
    '905': ((133.0073, -6.2449), "the plane of Charon's orbit, JPL's PLU060 pole"),
}

# The stored planes not read as the plane the moon's orbit turns around,
# by Horizons id, each with the name a hover gives it: the hover says only
# that the tilt is from this plane, in JPL's table, and not that the orbit
# turns around it (retrograde._hover_lines).
# Source: the source lines above REFERENCE_PLANES, Nereid's third fact:
# Source+: whether the ecliptic is the plane Nereid's orbit turns around
# Source+: was not read. Tony's ruling of Dec 6, 2026 ("A", after his look
# Source+: at the orrery; documentation/DESIGN_L558_neptune_fold_20261206.md,
# Source+: section 6).
TABLE_PLANE_ONLY = {
    '802': "the ecliptic",
}

# Each stored moon's tilt from the plane above, as JPL's table prints it,
# by Horizons id; read by retrograde.py (L-574), which says "retrograde"
# when it is over 90 degrees. Kept as the table's own text, so the hover
# prints what JPL printed. Only the moons with a plane above have one.
# Source: JPL Solar System Dynamics, "Planetary Satellite Mean Elements",
# Source+: https://ssd.jpl.nasa.gov/sats/elem/sep.html, read 2026-12-04 by
# Source+: the L-574 session (urllib, the page's own text), the column
# Source+: "i (deg)", the page's words "inclination with respect to the
# Source+: reference plane"; the same tables as REFERENCE_PLANES (Moon
# Source+: DE405/LE405, Mars MAR099, Jupiter JUP365, Saturn SAT441, and
# Source+: SAT415 for Prometheus, Pandora, Pan). The worksheet is
# Source+: documentation/worksheets/measure_L574_retrograde_by_rule_20261204.md,
# Source+: where each moon's figure is also measured again from JPL's
# Source+: positions (all within 0.5 degrees but Hyperion's, 0.92 for 0.6).
# Source+: Uranus's seven, read 2026-12-05 by the Uranus fold's session
# Source+: (L-558, urllib, the page's own text): "Satellites of Uranus mean
# Source+: equatorial orbital elements" (URA182) gives Miranda 4.4, Ariel
# Source+: 0.0, Umbriel 0.1, Titania 0.1, Oberon 0.1; the URA184 table
# Source+: ("mean orbital elements referred to the local Laplace planes")
# Source+: gives Portia 2.7, Mab 1.8. Measured again from JPL's positions:
# Source+: documentation/worksheets/
# Source+: measure_L558_uranus_planes_once_around_20261205.json.
# Source+: Neptune's six, read 2026-12-06 by the Neptune fold's session
# Source+: (L-558, urllib, the page's own text): "Satellites of Neptune
# Source+: mean equatorial orbital elements" (NEP098) gives Triton 157.3,
# Source+: Despina 0.0, Galatea 0.0, Larissa 0.2, Proteus 0.6; "Satellites
# Source+: of Neptune mean ecliptic orbital elements" (NEP105) gives
# Source+: Nereid 5.1, from the ecliptic. Measured again from JPL's
# Source+: positions: documentation/worksheets/
# Source+: measure_L558_neptune_planes_once_around_20261206.json (Triton
# Source+: 157.333, Proteus 0.540, Larissa 0.258, Galatea 0.022, Despina
# Source+: 0.051 from the stored pole; Nereid 5.023 from the ecliptic).
# Source+: The Pluto system's six, read 2026-12-07 by the Pluto fold's
# Source+: sessions (L-558, urllib, the page's own text): "Satellites of
# Source+: Pluto mean equatorial orbital elements" (PLU060) gives Charon
# Source+: 0.0, Styx 0.0, Nix 0.0, Kerberos 0.4, Hydra 0.3. Pluto has no
# Source+: row there; it circles the centre of mass opposite Charon, in
# Source+: Charon's plane, so it takes Charon's 0.0 (Tony's "Yes" of Dec 7
# Source+: to the figures; the design record's ruling 7).
TABLE_TILT_DEG = {
    '301': "5.16",
    '401': "1.1", '402': "1.8",
    '501': "0.0", '502': "0.5", '503': "0.2", '504': "0.3", '505': "0.4",
    '514': "1.1", '515': "0.0", '516': "0.0",
    '601': "1.6", '602': "0.0", '603': "1.1", '604': "0.0", '605': "0.3",
    '606': "0.3", '607': "0.6", '608': "7.6", '609': "175.2",
    '616': "0.0", '617': "0.0", '618': "0.0",
    '701': "0.0", '702': "0.1", '703': "0.1", '704': "0.1", '705': "4.4",
    '712': "2.7", '726': "1.8",
    '801': "157.3", '805': "0.0", '806': "0.0", '807': "0.2", '808': "0.6",
    '802': "5.1",
    '999': "0.0", '901': "0.0", '905': "0.0", '902': "0.0", '904': "0.4",
    '903': "0.3",
}
MEAN_PLANE_WORDS = "its orbit's mean plane (JPL's table gives no pole)"


class Unreachable(Exception):
    """JPL could not be reached, or gave no usable answer."""


# ------------------------------------------------------------- the measure

def ask_positions(target, centre, start_jd, stop_jd, intervals):
    """[(jd, x, y, z, vx, vy, vz)] of target around centre, from JPL
    Horizons, in `intervals` equal steps from start_jd to stop_jd. Raises
    Unreachable on any failure."""
    try:
        from astroquery.jplhorizons import Horizons
        table = Horizons(id=str(target), id_type=None, location=centre,
                         epochs={"start": "JD%.6f" % start_jd,
                                 "stop": "JD%.6f" % stop_jd,
                                 "step": str(int(intervals))}
                         ).vectors(refplane="frame", cache=HORIZONS_CACHE)
        rows = [(float(table["datetime_jd"][i]), float(table["x"][i]),
                 float(table["y"][i]), float(table["z"][i]),
                 float(table["vx"][i]), float(table["vy"][i]),
                 float(table["vz"][i])) for i in range(len(table))]
    except Exception as exc:          # any failure is JPL not reached
        raise Unreachable(str(exc))
    if len(rows) < 8:
        raise Unreachable("JPL gave %d positions" % len(rows))
    return rows


def _slope(ts, ys):
    mt, my = sum(ts) / len(ts), sum(ys) / len(ys)
    den = sum((t - mt) ** 2 for t in ts)
    return sum((t - mt) * (y - my) for t, y in zip(ts, ys)) / den


def _unit(v):
    size = math.sqrt(sum(c * c for c in v))
    return [c / size for c in v]


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0]]


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def pole_vector(pole):
    """The unit pole of a reference plane in ICRF: (ra, dec) in degrees,
    or ECLIPTIC, the pole of JPL's ecliptic frame, from the obliquity row
    its frame is defined by."""
    if pole is ECLIPTIC:
        from constants_new import EARTH_OBLIQUITY_J2000_DEG
        eps = math.radians(EARTH_OBLIQUITY_J2000_DEG)
        return [0.0, -math.sin(eps), math.cos(eps)]
    ra, dec = (math.radians(x) for x in pole)
    return [math.cos(dec) * math.cos(ra), math.cos(dec) * math.sin(ra),
            math.sin(dec)]


def axes(rows):
    """(mean axis, axis stray in degrees): the unit mean of r x v over the
    samples, and the largest angle any sample's r x v makes with it."""
    hs = [_unit(_cross(r[1:4], r[4:7])) for r in rows]
    mean = _unit([sum(h[i] for h in hs) for i in range(3)])
    stray = max(math.degrees(math.acos(max(-1.0, min(1.0, _dot(h, mean)))))
                for h in hs)
    return mean, stray


def angles(rows, pole=None):
    """(times, longitude in degrees counted forward) of the moon around its
    centre, in the plane square to `pole` (a unit vector), or in the
    orbit's mean plane when pole is None."""
    mean, _stray = axes(rows)
    h = mean if pole is None else list(pole)
    if _dot(h, mean) < 0:
        h = [-c for c in h]      # count the way the moon goes
    seed = [1.0, 0.0, 0.0] if abs(h[0]) < 0.9 else [0.0, 1.0, 0.0]
    ex = _unit([a - _dot(seed, h) * b for a, b in zip(seed, h)])
    ey = _cross(h, ex)
    times, turned, last, total = [], [], None, 0.0
    for t, x, y, z, _vx, _vy, _vz in rows:
        a = math.degrees(math.atan2(_dot((x, y, z), ey), _dot((x, y, z), ex)))
        if last is not None:
            total += (a - last) % 360.0
        last = a
        times.append(t)
        turned.append(total)
    return times, turned


def measure(rows, pole=None):
    """The once-around measure of one set of positions, in the plane square
    to `pole` (a unit vector; None, the orbit's mean plane): a dict with
    days, halves [first, second], error_days (the largest difference
    among the three, unrounded), trips (whole turns), samples, start_jd,
    stop_jd and axis_stray_deg."""
    _mean, stray = axes(rows)
    times, turned = angles(rows, pole)
    whole = 360.0 / _slope(times, turned)
    k = len(times) // 2
    first = 360.0 / _slope(times[:k], turned[:k])
    second = 360.0 / _slope(times[k:], turned[k:])
    three = (whole, first, second)
    return {"days": whole, "halves": [first, second],
            "error_days": max(three) - min(three),
            "trips": int(math.floor((turned[-1] - turned[0]) / 360.0)),
            "samples": len(times), "start_jd": times[0],
            "stop_jd": times[-1], "axis_stray_deg": stray}


def refused(result):
    """Why a measure is not saved, or None."""
    if result["trips"] < MIN_TRIPS:
        return "only %d whole trips counted" % result["trips"]
    first, second = result["halves"]
    if abs(first - second) > HALVES_LIMIT * result["days"]:
        return ("its two halves disagree: %.7f and %.7f days"
                % (first, second))
    return None


def plane_for(target):
    """(unit pole or None, the plane's words) a target is measured in."""
    found = REFERENCE_PLANES.get(str(target))
    if found is None:
        return None, MEAN_PLANE_WORDS
    return pole_vector(found[0]), found[1]


def per_orbit_for(target):
    """How many positions a trip a target is asked at: PER_ORBIT, or its
    own count in PER_ORBIT_BY_TARGET (Nereid's 32, L-558)."""
    return PER_ORBIT_BY_TARGET.get(str(target), PER_ORBIT)


def measure_body(target, centre, fitted_days, stop_jd, ask=ask_positions):
    """The once-around block for one target and centre: the measure, with
    what it was asked of, the plane it was taken in, and when. Raises
    Unreachable."""
    per_orbit = per_orbit_for(target)
    rows = ask(target, centre, stop_jd - ORBITS * float(fitted_days),
               stop_jd, ORBITS * per_orbit)
    pole, words = plane_for(target)
    result = measure(rows, pole)
    result.update({"target": str(target), "center": centre,
                   "plane": words,
                   "orbits_asked": ORBITS, "per_orbit": per_orbit,
                   "source": "JPL Horizons vectors (positions), around %s"
                             % centre})
    return result


# ------------------------------------------------------------- which moons

CENTRED_KIND = "period taken around its entry's period_centre"


def object_types(root):
    """{name: object_type} for every entry of celestial_objects.py, read
    by its syntax, as the export reads it; and, for an entry that names
    its period centre (L-558: Pluto, '@9'), {that record's key:
    CENTRED_KIND}, so is_moon_record takes it."""
    import export_objects
    with open(os.path.join(root, export_objects.SOURCE), "rb") as handle:
        text = handle.read().decode("utf-8").replace("\r\n", "\n")
    out = {}
    for node in export_objects.definitions(text).elts:
        fields = {}
        for k, v in zip(node.keys, node.values):
            if isinstance(k, ast.Constant) and k.value in ("name",
                                                             "object_type"):
                try:
                    fields[k.value] = ast.literal_eval(v)
                except ValueError:
                    fields[k.value] = None
        if fields.get("name"):
            out.setdefault(fields["name"], fields.get("object_type"))
    for name, centre in export_objects.period_centres(text).items():
        out[export_objects.period_key(name, centre)] = CENTRED_KIND
    return out


def is_moon_record(key, rec, types):
    """True for a moon's period record taken around a body, not the Sun
    or the solar system's barycentre; and for the record of a body whose
    entry names its period centre (object_types, CENTRED_KIND)."""
    if not isinstance(rec, dict) or rec.get("days") is None:
        return False
    if str(rec.get("center", "")).lower() in HELIO_CENTRES:
        return False
    # L-558, Dec 8, 2026: a view's own record whose period that view never
    # prints only draws an orbit, and is not measured (the Pluto view's
    # '<moon>@999'; orbital_period.printed_elsewhere).
    import orbital_period
    if orbital_period.printed_elsewhere(key):
        return False
    return (types.get(key.split("@")[0]) == "satellite"
            or types.get(key) == CENTRED_KIND)


def due_reason(rec, today):
    """Why a moon's record is due a measure, or None."""
    oa = rec.get("once_around")
    if not isinstance(oa, dict):
        return "never measured"
    if "plane" not in oa or "axis_stray_deg" not in oa:
        return "measured before its plane was named"
    if oa.get("plane") != plane_for(oa.get("target"))[1]:
        return "measured in %s, now %s" % (oa.get("plane"),
                                           plane_for(oa.get("target"))[1])
    if oa.get("per_orbit", PER_ORBIT) != per_orbit_for(oa.get("target")):
        return "measured at %s positions a trip, now %d" % (
            oa.get("per_orbit"), per_orbit_for(oa.get("target")))
    if oa.get("center") != rec.get("center"):
        return "measured around %s, now %s" % (oa.get("center"),
                                               rec.get("center"))
    if rec.get("target") and oa.get("target") != str(rec.get("target")):
        return "measured of %s, now %s" % (oa.get("target"),
                                           rec.get("target"))
    try:
        age = (today - datetime.date.fromisoformat(oa.get("measured"))).days
    except (TypeError, ValueError):
        return "its measured date cannot be read"
    if age >= REFRESH_DAYS:
        return "measured %d days ago" % age
    return None


def carry_forward(previous, new):
    """osculating_cache_manager's rule: a period record fetched again
    keeps the once-around block of the last one when both were taken
    around the same centre, of the same target. Returns new."""
    if (isinstance(previous, dict) and isinstance(new, dict)
            and isinstance(previous.get("once_around"), dict)
            and previous.get("center") == new.get("center")
            and str(previous.get("target")) == str(new.get("target"))):
        new["once_around"] = previous["once_around"]
    return new


# ------------------------------------------------------------- the run

def _load():
    from osculating_cache_manager import load_cache
    return load_cache()


def _save(cache):
    from osculating_cache_manager import save_cache
    save_cache(cache)


def run(root, when, ask=ask_positions, load=_load, save=_save, echo=print):
    """The whole step. Returns (exit code, summary dict)."""
    import orbital_period as op
    echo(LINE)
    echo("  ONCE AROUND -- %s" % when.strftime("%Y-%m-%d"))
    echo(LINE)
    types = object_types(root)
    cache = load()
    moons = sorted(k for k, v in cache.items()
                   if isinstance(v, dict) and is_moon_record(k, v.get("period"),
                                                             types))
    echo("Moons with a period taken around a body (%d): %s"
         % (len(moons), ", ".join(moons) or "none"))
    due = [(k, due_reason(cache[k]["period"], when.date())) for k in moons]
    due = [(k, why) for k, why in due if why]
    if not due:
        echo("")
        echo("ONCE AROUND: NOTHING DUE -- %d moons examined, no query asked"
             % len(moons))
        return 0, {"verdict": "NOTHING DUE", "measured": [], "moons": moons}
    echo("Due (%d):" % len(due))
    for k, why in due:
        echo("  %-12s %s" % (k, why))
    from astropy.time import Time
    stop_jd = Time(when.strftime("%Y-%m-%d") + " 00:00:00", scale="tdb").jd
    measured, problems, down = [], [], None
    # One measure per target and centre (the review of Part 1, item 3):
    # every record of the pair gets the same block. The span is set by
    # the first record of the pair, in key order.
    groups = {}
    for k in moons:
        rec = cache[k]["period"]
        target = op.record_target(rec, (cache[k].get("metadata") or {}).get(
            "horizons_id"))
        groups.setdefault((str(target), rec["center"]), []).append(k)
    due_keys = set(k for k, _w in due)
    for (target, centre), keys in sorted(groups.items()):
        if not due_keys.intersection(keys):
            continue
        first = cache[keys[0]]["period"]
        try:
            got = measure_body(target, centre, first["days"], stop_jd, ask)
        except Unreachable as exc:
            echo("  %s: could not reach JPL (%s); nothing saved"
                 % (", ".join(keys), exc))
            down = keys[0]
            break
        why_not = refused(got)
        if why_not:
            problems.append("%s: %s" % (", ".join(keys), why_not))
            echo("  FAIL: %s" % problems[-1])
            continue
        got["measured"] = when.strftime("%Y-%m-%d")
        for k in keys:
            cache[k]["period"]["once_around"] = dict(got)
            measured.append(k)
        echo("  %-20s %s days once around %s (fitted %s), %d trips; halves "
             "%.7f and %.7f; in %s, its axis straying %.2f deg"
             % (", ".join(keys), op.once_around_text(got), centre,
                op.format_by_error(first["days"], first.get("error_days")),
                got["trips"], got["halves"][0], got["halves"][1],
                got["plane"], got["axis_stray_deg"]))
    if measured:
        save(cache)
        again = load()
        for k in measured:
            back = ((again.get(k) or {}).get("period") or {}).get(
                "once_around")
            if not isinstance(back, dict) or back.get("days") != \
                    cache[k]["period"]["once_around"]["days"]:
                problems.append("%s: saved but did not read back" % k)
    echo("")
    if down is not None:
        verdict = "UNREACHABLE"
        line = ("ONCE AROUND: UNREACHABLE -- JPL could not be reached for %s"
                % down)
        if measured:
            line += "; measured before it: %s" % ", ".join(measured)
    elif problems:
        verdict = "FAIL"
        line = "ONCE AROUND: FAIL -- %s" % "; ".join(problems)
    else:
        verdict = "PASS"
        line = "ONCE AROUND: PASS -- measured %d: %s" % (
            len(measured), ", ".join(measured))
    if problems and down is not None:
        line += "; also FAILED: %s" % "; ".join(problems)
    echo(line)
    return (0 if verdict == "PASS" else 1), {
        "verdict": verdict, "measured": measured, "problems": problems,
        "moons": moons}


def main(argv):
    root = os.path.dirname(os.path.abspath(__file__))
    code, _ = run(root, utc_clock.utc_now())
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
