"""Check of L-558's rewritten surface words, Part 1: is each quotation on its page.

Written 2026-12-14 with Anthropic's Claude Opus 5.5, a check session in
Claude Code, by documentation/COORD_L558_surfaces_words_check_brief_20261214.md.

Run from the orrery folder:
    python -I -W ignore documentation/worksheets/check_L558_words_20261214.py <command>
Commands:
    rows    count the rows of the words file and list their ids
    fetch   save the (R) report's pages to the session's scratch folder
    plant   show the check can fail (one character changed in three quotations)
    check   match every quotation; write check_L558_words_20261214.json

The normalisation and matching are the second read's own functions,
imported from check_L558_quotations_20261214.py (its rules 1 to 15),
so both checks read a page the same way. That file's SHA-256 is written
into the JSON. (S) and (G) quotations are not fetched: they are looked
up in the second read's JSON, as the brief rules.
"""
import hashlib
import json
import os
import re
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_L558_quotations_20261214 as SR  # noqa: E402  the second read

ORRERY = os.path.abspath(os.path.join(HERE, '..', '..'))
WORDS = os.path.join(ORRERY, 'documentation', 'WORDS_L558_surfaces_rewrite_20261214.md')
SR_JSON = os.path.join(HERE, 'check_L558_quotations_20261214.json')
SR_PY = os.path.join(HERE, 'check_L558_quotations_20261214.py')
OUT_JSON = os.path.join(HERE, 'check_L558_words_20261214.json')
PAGES_DIR = os.environ.get(
    'L558W_PAGES',
    r'C:\Users\tonyq\AppData\Local\Temp\claude\s\233231177692\scratchpad\L558w_pages')
SR.PAGES_DIR = PAGES_DIR  # the imported loader reads this folder's manifest

# ---------------------------------------------------------------------
# R's sources, the addresses in its list "The sources, once, with addresses"
# ---------------------------------------------------------------------
R_SOURCES = {
    'GUILLOT2005': ['https://arxiv.org/pdf/astro-ph/0502068'],
    'MIGUEL2023': ['https://arxiv.org/pdf/2302.07656'],
    'JUPOCC': ['https://arxiv.org/pdf/1103.3450'],
    'NETT2013SAT': ['https://arxiv.org/pdf/1304.4707'],
    'CATLING_LAY': ['https://faculty.washington.edu/dcatling/Catling2014_tropopause_explanation_layman.pdf'],
    'NIST811': ['https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication811e2008.pdf'],
    'CGPM10R4': ['https://www.bipm.org/en/committees/cg/cgpm/10-1954/resolution-4'],
    'NOAA_PRESS': ['https://www.noaa.gov/jetstream/atmosphere/air-pressure'],
    'JPL_GENESIS': ['https://genesis.jpl.nasa.gov/background'],
    'ARCHINAL2018': ['https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/files/WGCCRE2015reprint.pdf'],
    'PJ_MERC_CRUST': ['https://science.nasa.gov/photojournal/mapping-mercurys-crust/'],
    'PADOVAN_CU': ['https://academiccommons.columbia.edu/doi/10.7916/d8-mnga-mm14'],
    'BEUTHE2020': ['https://ar5iv.labs.arxiv.org/html/2011.15066'],
    'ESA_BEPI_SCI': ['https://sci.esa.int/web/bepicolombo/-/59928-science-with-bepicolombo'],
    'TAYLOR2018': ['https://link.springer.com/article/10.1007/s11214-018-0467-8'],
    'MGN_TOPODS': ['https://pds.nasa.gov/data/mgn-v-rss-5-gravity-l2-v1.0/mg_5201/CATALOG/TOPODS.CAT'],
    'NMSU_VEN': ['https://atmos.nmsu.edu/planetary_datasets/venus_temppres.html',
                 'https://atmos.nmsu.edu/planetary_datasets/venustemppres.txt'],
    'JAMES2013': ['https://dspace.mit.edu/handle/1721.1/85638'],
    'NASA_VEN_2023': ['https://www.nasa.gov/solar-system/nasas-magellan-data-reveals-volcanic-activity-on-venus/'],
    'SULCANESE2024': ['https://www.nature.com/articles/s41550-024-02272-1'],
    'MA2026': ['https://doi.org/10.1038/s41550-026-02832-7'],
    'MA2026R': ['https://doi.org/10.1038/s41550-026-02833-6'],
    'BJONNES2012': ['https://www.d.umn.edu/dees/research/planetaryLab/documents/BjonnesEtAlMonteCarloVenus.Icarus2012.pdf'],
    'SMITH1999_REC': ['https://authors.library.caltech.edu/52119'],
    'MOLA_CAT': ['https://pds-geosciences.wustl.edu/mgs/mgs-m-mola-5-iegdr-l3-v2/mgsl_2xxx/catalog/pedrds.cat'],
    'MOLA2001_REC': ['https://authors.library.caltech.edu/27881'],
    'MOORE2016': ['https://arxiv.org/pdf/1604.05702', 'https://arxiv.org/abs/1604.05702'],
    'NIMMO2016': ['https://arxiv.org/abs/1903.05574'],
    'KEANE2016': ['https://doi.org/10.1038/nature20120'],
    'GAZ_SPUTNIK': ['https://planetarynames.wr.usgs.gov/Feature/15669'],
    'NMSU_SAT': ['https://atmos.nmsu.edu/planetary_datasets/saturn_temppres.html',
                 'https://atmos.nmsu.edu/planetary_datasets/saturntemppres.txt'],
    'NMSU_URA': ['https://atmos.nmsu.edu/planetary_datasets/uranus_temppres.html',
                 'https://atmos.nmsu.edu/planetary_datasets/uranustemppres.txt'],
    'NMSU_NEP': ['https://atmos.nmsu.edu/planetary_datasets/neptune_temppres.html',
                 'https://atmos.nmsu.edu/planetary_datasets/neptunetempprestable.txt'],
    'MILITZER2019': ['https://arxiv.org/pdf/1905.08907'],
    'FORTNEY2023': ['https://arxiv.org/pdf/2304.09215'],
    'ORTON2014': ['https://www.arxiv.org/pdf/1407.2120'],
    'FLETCHER2021': ['https://arxiv.org/pdf/2105.06377'],
    'NASA_URANUS': ['https://science.nasa.gov/uranus/facts/'],
}

# (S) and (G) items the second read's JSON does not hold as a quotation
# (titles in its list of sources, and one table figure): named, then
# fetched, at the address the second read used for the source.
FALLBACK = {
    'KNAPMEYER': ['https://pubmed.ncbi.nlm.nih.gov/34437117/'],
    'LINDAL1981': ['http://earthref.org/ERR/27971/'],
    'LINDAL1987': ['http://earthref.org/ERR/30306/'],
    'LINDAL1990': ['http://earthref.org/ERR/11978/'],
    'HAMMEL1989': ['https://ntrs.nasa.gov/citations/19890067149'],
}
R_SOURCES.update(FALLBACK)  # fetched by the same command; ARCHINAL2018 is already R's

# ---------------------------------------------------------------------
# The quotations, row by row, as the words file prints them.
# (row, source, report letter, kind, text). kind: quote, row (a data
# file's row, matched as a line), title (a title quoted as evidence),
# figure (a figure in a table: its parts in order on one line).
# Every text of kind quote/title is checked to stand in the words file.
# ---------------------------------------------------------------------
Q = [
    ('GI-1a', 'NASA FACTS giants', 'S', 'quote', "doesn't have a true surface"),
    ('GI-1a', 'NASA FACTS Neptune', 'S', 'quote', 'does not have a solid surface'),
    ('GI-1b', 'ARCHINAL2018', 'R', 'quote', 'The radii and axes of the large gaseous planets, Jupiter, Saturn, Uranus, and Neptune in Table 4 refer to a one-bar-pressure surface.'),
    ('GI-1c', 'NIST811', 'R', 'quote', '1 bar = 0.1 MPa = 100 kPa = 1000 hPa = 105 Pa'),
    ('GI-1c', 'CGPM10R4', 'R', 'quote', '1 standard atmosphere = 1 013 250 dynes per square centimetre, i.e., 101 325 newtons per square metre.'),
    ('GI-1c', 'NOAA_PRESS', 'R', 'quote', 'The standard pressure at sea-level is 1013.25 in both millibars (mb) and hectopascal (hPa).'),
    ('GI-1d', 'MIGUEL2023', 'R', 'quote', 'The limit between the atmosphere and the interior for the giant planets is difficult to determine.'),
    ('GI-1e', 'GUILLOT2005', 'R', 'quote', 'By convention, these radii and gravitational moments correspond to the 1 bar pressure level.'),
    ('GI-3x', 'JPL_GENESIS', 'R', 'quote', 'its phase and amplitude are affected in ways that are characteristic of the index of refraction of the propagating medium.'),
    ('GI-3x', 'JPL_GENESIS', 'R', 'quote', 'The refractivity, in turn, yields electron density in the ionosphere, and temperature and pressure in the neutral atmosphere.'),
    ('GI-3x', 'JPL_GENESIS', 'R', 'quote', 'has been a part of the planetary exploration programs to Venus, Mars and the outer planets.'),
    ('ME-1a', 'NASA FACTS Mercury', 'S', 'quote', 'Mercury has a central core, a rocky mantle, and a solid crust.'),
    ('ME-2a', 'NASA FACTS Mercury', 'S', 'quote', 'scarred by many impact craters resulting from collisions with meteoroids and comets.'),
    ('ME-2a', 'NASA FACTS Mercury', 'S', 'quote', "Mercury's surface resembles that of Earth's Moon"),
    ('ME-2b', 'PJ_MERC_CRUST', 'R', 'quote', "smooth plains are widespread and cover about 40% of Mercury's surface."),
    ('ME-2b', 'PJ_MERC_CRUST', 'R', 'quote', 'Many large areas of smooth plains also show evidence for a volcanic origin'),
    ('ME-3a', 'JPL PHYS', 'S', 'figure', 'Mercury|2439.4|0.1'),
    ('ME-3a', 'ARCHINAL2018', 'R', 'quote', 'The MESSENGER PDS products use a mean radius for Mercury of 2439.4 +/- 0.1 km, which we recommend for use in mapping projects.'),
    ('ME-3b', 'ARCHINAL2018', 'R', 'quote', 'The value for the radius is motivated by analysis of laser altimetry and radio link occultation data by Perry et al. (2015), who derived an area-averaged radius of 2439.36 +/- 0.02 km'),
    ('ME-4a', 'PADOVAN_CU', 'R', 'quote', 'we infer an average crustal thickness of 35 +/- 18 km.'),
    ('ME-4a', 'PADOVAN_CU', 'R', 'quote', 'gravity and topography data acquired by the MErcury Surface, Space ENvironment, GEochemistry, and Ranging spacecraft to calculate geoid-to-topography ratios over the northern hemisphere of the planet.'),
    ('ME-5a', 'BEUTHE2020', 'R', 'quote', "Over the first billion years of Mercury's history, mantle melting and surface volcanism produced a secondary magmatic crust varying spatially in composition and mineralogy."),
    ('ME-5b', 'BEUTHE2020', 'R', 'quote', 'For the average crustal thickness, we adopt a default value of 35 km to facilitate comparison with previous work, but we also consider models with average thickness of 25 and 45 km'),
    ('ME-5c', 'ESA_BEPI_SCI', 'R', 'quote', "Are there any signs of ongoing geological processes across Mercury's surface? Is the planet geologically active today (like Earth but unlike other terrestrial planets such as Mars)? Is it volcanically active?"),
    ('VE-1a', 'NASA FACTS Venus', 'S', 'quote', 'a rocky, exterior crust'),
    ('VE-1a', 'NASA FACTS Venus', 'S', 'quote', 'this thin skin'),
    ('VE-2a', 'TAYLOR2018', 'R', 'quote', 'Much more detail was revealed by the synthetic aperture radars on Venera 15 and 16 in 1983, followed by an improved version on Magellan in 1989, the latter achieving a resolution at the surface of features as small as 100 metres across.'),
    ('VE-2c', 'NASA FACTS Venus', 'S', 'quote', 'valleys and high mountains dotted with thousands of volcanoes'),
    ('VE-2d', 'TAYLOR2018', 'R', 'quote', 'Venera 9 obtained the first of a remarkable series of photographs of the terrain at its landing site in 1975, showing fragmented volcanic plains.'),
    ('VE-3a', 'JPL PHYS', 'S', 'figure', 'Venus|6051.8|1.0'),
    ('VE-3a', 'ARCHINAL2018', 'R', 'figure', 'Venus|6051.8|1.0'),
    ('VE-3b', 'MGN_TOPODS', 'R', 'quote', 'The topography of Venus was determined from altimetry data obtained by the Magellan spacecraft and augmented by Pioneer Venus and Venera data.'),
    ('VE-3b', 'MGN_TOPODS', 'R', 'quote', 'The mean radius of Venus was found to be 6051.448 km.'),
    ('VE-4a', 'NMSU_VEN', 'R', 'row', '0.00 .9216E+02 730.9 .6528E+02'),
    ('VE-4a', 'NMSU_VEN', 'R', 'quote', 'Altitudes are relative to the sounder probe landing site. R0=6052.0 km,'),
    ('VE-4c', 'JAMES2013', 'R', 'quote', 'The mean thickness of the crust is constrained to a range of 8-25 km, somewhat lower than previous estimates.'),
    ('VE-5a', 'NASA FACTS Venus', 'S', 'quote', 'a relatively young surface, one recently reshaped (in geologic terms)'),
    ('VE-5c', 'NASA_VEN_2023', 'R', 'quote', "A new study found one of Maat Mons' vents became enlarged and changed shape over an eight-month period in 1991, indicating an eruptive event occurred."),
    ('VE-5c', 'NASA_VEN_2023', 'R', 'quote', 'described in a new study published in the journal Science.'),
    ('VE-5d', 'SULCANESE2024', 'R', 'quote', "We suggest that these changes are most reasonably explained as evidence of new lava flows related to volcanic activities that took place during the Magellan spacecraft's mapping mission with its synthetic-aperture radar."),
    ('VE-5e', 'MA2026', 'R', 'quote', 'We argue instead that these variations are fully consistent with different viewing geometries between cycles'),
    ('VE-5e', 'MA2026R', 'R', 'quote', 'Here we show these objections do not account for our observations.'),
    ('VE-5f', 'TAYLOR2018', 'R', 'quote', 'the resurfacing occurred catastrophically, with very little volcanic or tectonic resurfacing since then'),
    ('VE-5f', 'TAYLOR2018', 'R', 'quote', 'If this is the case'),
    ('VE-5f', 'TAYLOR2018', 'R', 'quote', 'A different, competing interpretation is that Venus could have resurfaced steadily, in localised regions hundreds or perhaps thousands of km in diameter.'),
    ('VE-5f', 'TAYLOR2018', 'R', 'quote', 'Studies have shown that resurfacing at this scale fits the available crater data just as well as a catastrophic scenario'),
    ('VE-5f', 'BJONNES2012', 'R', 'quote', 'Several experiments met both constraints.'),
    ('VE-5g', 'TAYLOR2018', 'R', 'quote', 'Only about one thousand impact craters were seen in the global high-resolution analysis of Magellan data'),
    ('MA-1a', 'NASA FACTS Mars', 'S', 'quote', 'it has a central core, a rocky mantle, and a solid crust.'),
    ('MA-2a', 'SMITH1999_REC', 'R', 'quote', 'Dominant features include the low northern hemisphere, the Tharsis province, and the Hellas impact basin.'),
    ('MA-2c', 'SMITH1999_REC', 'R', 'quote', 'Material excavated from Hellas contributes to the high elevation of the southern hemisphere and to the scarp along the hemispheric boundary.'),
    ('MA-3a', 'JPL PHYS', 'S', 'figure', 'Mars|3396.19|0.1'),
    ('MA-3a', 'ARCHINAL2018', 'R', 'figure', 'Mars|3396.19|0.1'),
    ('MA-3b', 'MOLA_CAT', 'R', 'quote', 'The primary objective of the Mars Orbiter Laser Altimeter (MOLA) is to determine globally the topography of Mars'),
    ('MA-3b', 'MOLA2001_REC', 'R', 'quote', "vertical and radial accuracies of ~1 m with respect to the planet's center of mass"),
    ('MA-3b', 'ARCHINAL2018', 'R', 'quote', 'The current recommended topographic reference surface of Mars is that specified in the final MOLA Mission Experiment Gridded Data Record (MEGDR) Products (Smith et al. 2003).'),
    ('MA-4a', 'MOLA_CAT', 'R', 'quote', 'the radius of Mars at the equator varies from 3390.219 to 3411.522 km, with mean 3396.195 km, median 3396.068, and mode 3394.324 km.'),
    ('MA-4b', 'KNAPMEYER', 'S', 'title', 'Thickness and structure of the martian crust from InSight seismic data'),
    ('MA-4b', 'KNAPMEYER', 'S', 'quote', 'the average thickness of the martian crust lies between 24 and 72 kilometers'),
    ('MA-4c', 'NASA FACTS Mars', 'S', 'quote', 'Mars has no global magnetic field today'),
    ('MA-4c', 'CONNERNEY', 'S', 'quote', 'mainly confined to the ancient, heavily cratered highlands in the'),
    ('MA-4d', 'MAVEN MAP', 'S', 'quote', 'These fields either form closed loops (miniature magnetospheres) or connect with the interplanetary magnetic field'),
    ('MA-5a', 'CONNERNEY', 'S', 'quote', 'consistent with a reversing dynamo that halted early in Mars evolution.'),
    ('MA-5b', 'KNAPMEYER', 'S', 'quote', 'the thickness is 20 +/- 5 kilometers, whereas if the third interface is the boundary, the thickness is 39 +/- 8 kilometers'),
    ('PL-1a', 'NASA FACTS Pluto', 'S', 'quote', 'Interesting ices like methane and nitrogen frost coat the surface.'),
    ('PL-1a', 'NASA FACTS Pluto', 'S', 'quote', 'The mountains are big blocks of water ice, sometimes with a coating of frozen gases like methane.'),
    ('PL-2a', 'FROZEN PLAINS', 'S', 'quote', "In the center left of Pluto's vast heart-shaped feature ... lies a vast, craterless plain"),
    ('PL-2b', 'KEANE2016', 'R', 'quote', 'The interior of Sputnik Planitia is characterized by a smooth, craterless plain three to four kilometres beneath the surrounding rugged uplands'),
    ('PL-2c', 'GAZ_SPUTNIK', 'R', 'quote', 'Feature Name Sputnik Planitia'),
    ('PL-2c', 'GAZ_SPUTNIK', 'R', 'quote', 'Approval Status Adopted by IAU Approval Date Aug 08, 2017'),
    ('PL-3a', 'NIMMO', 'S', 'quote', 'The resulting mean radii of Pluto and Charon are 1188.3 +/- 1.6 km and 606.0 +/- 1.0 km, respectively (2-sigma).'),
    ('PL-3b', 'NIMMO', 'S', 'title', 'Mean radius and shape of Pluto and Charon from New Horizons images'),
    ('PL-3b', 'NIMMO', 'S', 'quote', 'The primary observations are limb locations'),
    ('PL-3b', 'NIMMO', 'S', 'quote', 'Approach images taken by the LORRI imaging system'),
    ('PL-4a', 'MOORE2016', 'R', 'quote', 'A discontinuous chain of mountains, consisting of discrete angular blocks with apparently random orientations and sizes up to 40 km across and 5 km high, extends for hundreds of km along the west margin of SP.'),
    ('PL-4b', 'MCKINNON', 'S', 'quote', 'The vast, deep, volatile-ice-filled basin'),
    ('PL-4b', 'MCKINNON', 'S', 'quote', 'a several-kilometre-thick layer of solid nitrogen'),
    ('PL-5a', 'TRILLING', 'S', 'quote', 'an order of magnitude estimate that the surface age of Sputnik Planum must be less than 10 million years'),
    ('PL-5a', 'MOORE2016', 'R', 'quote', 'with a crater retention age no greater than'),
    ('PL-5b', 'MCKINNON', 'S', 'quote', 'organized into cells or polygons ... that resemble the surface manifestation of solid-state convection'),
    ('PL-5c', 'FLOATING HILLS', 'S', 'quote', 'Because water ice is less dense than nitrogen-dominated ice, scientists believe these water ice hills are floating in a sea of frozen nitrogen and move over time like icebergs'),
    ('PL-5d', 'KEANE2016', 'R', 'quote', 'Here we report that the location of Sputnik Planitia is the natural consequence of the sequestration of volatile ices within the basin and the resulting reorientation (true polar wander) of Pluto.'),
    ('PL-5e', 'NIMMO2016', 'R', 'title', 'Reorientation of Sputnik Planitia implies a Subsurface Ocean on Pluto'),
    ('PL-5e', 'NIMMO2016', 'R', 'quote', 'if SP formed via impact and if Pluto possesses a subsurface ocean, a positive gravity anomaly would naturally result'),
    ('PL-5e', 'NIMMO2016', 'R', 'quote', 'Without a subsurface ocean a positive gravity anomaly requires an implausibly thick N2 layer (greater than 40 km).'),
    ('PL-5f', 'NIMMO2016', 'R', 'quote', 'if Pluto possesses a subsurface ocean'),
    ('PL-5f', 'KEANE2016', 'R', 'quote', 'the freezing of a possible subsurface ocean'),
    ('JU-2a', 'NASA FACTS Jupiter', 'S', 'quote', 'The dark orange stripes are called belts, while the lighter bands are called zones'),
    ('JU-2b', 'NASA FACTS Jupiter', 'S', 'quote', "Jupiter's iconic Great Red Spot is a giant storm bigger than Earth"),
    ('JU-3a', 'PRSA2016', 'G', 'quote', 'the mean (m), equatorial (e) and polar (p) radii of Jupiter correspond to the layer at 1 bar of pressure and are, respectively, RJm = 69 911 +/- 6 km, RJe = 71 492 +/- 4 km, and RJp = 66 854 +/- 10 km'),
    ('JU-3b', 'MILITZER2022', 'G', 'quote', 'a 1 bar radius of a = 71492 km from Lindal et al. (1981)'),
    ('JU-3b', 'LINDAL1981', 'G', 'title', 'The atmosphere of Jupiter: an analysis of the Voyager radio occulation measurements'),
    ('JU-4a', 'LINDAL1981', 'G', 'quote', 'At the 1000-mbar level, the temperature was 165+/-5 K'),
    ('JU-4b', 'MIGUEL2023', 'R', 'quote', 'gave a temperature at 1 bar of T1bar = 166.1 +/- 0.8 K [90]'),
    ('JU-4b', 'GUPTA2022', 'G', 'quote', 'since it is not directly provided'),
    ('JU-4c', 'SEIFF1998', 'G', 'quote', 'The deep atmosphere, which reached 429 K at 22 bars'),
    ('JU-5a', 'JUPOCC', 'R', 'quote', 'The advantage in using the 100 mbar level is that radio occultation data refer directly to this pressurelevel.'),
    ('JU-5a', 'JUPOCC', 'R', 'quote', 'This is due to the lack of extrapolation in radius as done for the 1 bar pressure-level'),
    ('JU-5a', 'NOAA_PRESS', 'R', 'quote', 'A millibar is 1/1000th of a bar'),
    ('JU-5b', 'MIGUEL2023', 'R', 'quote', 'a recent reassessment of the Voyager 1 radio occultation measurements gave a value of T1bar = 170.3 +/- 3.8 K at 12'),
    ('JU-5b', 'MIGUEL2023', 'R', 'para', '167.3 +/- 3.8 K at 0'),
    ('JU-5c', 'GUILLOT2005', 'R', 'quote', 'the 1 bar temperatures listed in table 2 are retrieved from radio-occultation measurements using a helium to hydrogen ratio which, at least in the case of Jupiter and Saturn, was shown to be incorrect. The new values of Y are found to lead to increased temperatures by'),
    ('JU-5d', 'NASA FACTS Jupiter', 'S', 'quote', 'The top cloud is probably made of ammonia ice'),
    ('JU-5d', 'IRWIN2025', 'G', 'quote', 'Main observable clouds seen in atmospheres of Jupiter and Saturn are at deeper pressures than the ammonia ice condensation level'),
    ('SA-2a', 'NASA FACTS Saturn', 'S', 'quote', 'Saturn is blanketed with clouds that appear as faint stripes, jet streams, and storms.'),
    ('SA-2b', 'FLETCHER2016', 'G', 'quote', 'a tropospheric haze from the tropopause down to the first condensation cloud deck'),
    ('SA-2c', 'NASA FACTS Saturn', 'S', 'quote', 'a six-sided jet stream. This hexagon-shaped pattern was first noticed in images taken by the twin Voyager'),
    ('SA-3a', 'ARCHINAL2018', 'G', 'figure', 'Saturn|60268|4'),
    ('SA-3a', 'ARCHINAL2018', 'G', 'figure', 'Saturn|54364|10'),
    ('SA-3a', 'ARCHINAL2018', 'G', 'quote', 'The radii correspond to a one-bar surface'),
    ('SA-3b', 'NETT2013SAT', 'R', 'quote', 'This radius is a computed one of a geoid that rotates with a solid body period (System III period) of 10h 39m 24s plus an additional, latitude'),
    ('SA-4a', 'NETT2013SAT', 'R', 'quote', "Saturn's atmospheric temperature was determined to be 135 +/- 4 K at the 1 bar level and 145 +/- 4 K at 1.3 bars (Lindal et al., 1985)."),
    ('SA-4a', 'MIGUEL2023', 'R', 'quote', 'For Saturn, Voyager occultations give T1bar = 135 +/- 5 K [27]'),
    ('SA-4a', 'NMSU_SAT', 'R', 'row', '0.0 1000.00 134.8'),
    ('SA-4b', 'ATREYA2024', 'G', 'quote', 'Only topmost clouds made up of NH3 have been identified so far, other cloud layers in the upper troposphere are based on thermochemical model predictions'),
    ('SA-5b', 'NETT2013SAT', 'R', 'quote', 'Note that the physical temperature is not a direct observable. In particular, the observational constraint T1 bar depends on an assumed composition (Lindal et al., 1985).'),
    ('SA-5c', 'FORTNEY2023', 'R', 'quote', 'Typically this is cited at 135 +/- 5K. In practice, though, Militzer et al. (2019) use 143 K after correcting the 135 K value from Lindal (1992) for a change in (very uncertain) helium abundance (Guillot 1999).'),
    ('SA-5c', 'MILITZER2019', 'R', 'quote', 'chosen to be consistent with the observed temperature 142.7 K at 1 bar'),
    ('SA-5d', 'NETT2013SAT', 'R', 'quote', 'Although the Voyager I, II, and Pioneer 11 observational data refer to the isobar-surface at 100 mbar (Lindal et al., 1985), we prefer to use the 1 bar level as outer boundary.'),
    ('UR-2a', 'FLETCHER2021', 'R', 'quote', 'revealed a greeny-blue world due to the high abundance of red-absorbing methane, with faint banding associated with methane condensation clouds, but very few discrete features'),
    ('UR-2a', 'NASA_URANUS', 'R', 'quote', 'Uranus gets its blue-green color from methane gas in the atmosphere.'),
    ('UR-2c', 'FLETCHER2021', 'R', 'quote', 'a delicately banded atmosphere punctuated by storms, waves, and dark vortices'),
    ('UR-3a', 'LINDAL1987', 'G', 'quote', 'The 1-bar isobaric surface has an equatorial radius of 25,559+/-4 km.'),
    ('UR-3a', 'ARCHINAL2018', 'R', 'figure', 'Uranus|24973|20'),
    ('UR-3a', 'ARCHINAL2018', 'R', 'quote', 'The radii correspond to a one-bar surface'),
    ('UR-3b', 'LINDAL1987', 'G', 'title', 'The atmosphere of Uranus: Results of radio occultation measurements with Voyager 2.'),
    ('UR-4a', 'MIGUEL2023', 'R', 'quote', 'Uranus and Neptune have values of T1bar = 76 +/- 2 K [28] and T1bar = 72 +/- 2 K [28], respectively.'),
    ('UR-4a', 'NMSU_URA', 'R', 'row', '0.0 1000.00 76.4'),
    ('UR-4b', 'LINDAL1987', 'G', 'quote', 'consistent with the presence of a methane cloud layer centered at the 1.2-bar level'),
    ('UR-4c', 'LINDAL1987', 'G', 'quote', 'At the tropopause, which was observed near the 100-mbar level, the temperature is 53+/-1 K.'),
    ('UR-4c', 'CATLING_LAY', 'R', 'quote', 'these tropopause turnarounds'),
    ('UR-5a', 'ORTON2014', 'R', 'quote', 'The derived global-mean temperatures are warmer by several degrees than the radio-occultation profile that corresponds to 2.3% CH4 in the deep atmosphere derived by Lindal et al. (1987)'),
    ('UR-5a', 'ORTON2014', 'R', 'quote', 'We see that the "F" profile (dotted line) matches our standard model profile at pressures between roughly 1 to 2 bars'),
    ('UR-5a', 'ORTON2014', 'R', 'title', 'the Upper Troposphere and Stratosphere'),
    ('UR-5b', 'FLETCHER2021', 'G', 'quote', 'Condensation of H2S ice therefore forms an important cloud deck near 2-4 bars.'),
    ('UR-5c', 'HELLED2025', 'G', 'quote', 'that the planets do not consist of distinct layers'),
    ('NE-2a', 'LINDAL1990', 'G', 'quote', 'consists of 77 to 85% hydrogen by number density'),
    ('NE-2a', 'LINDAL1990', 'G', 'quote', 'a CH4 mixing ratio of 1 to 2% by number density at the base of the layer'),
    ('NE-2a', 'CONRATH1991', 'G', 'quote', 'a helium mole fraction qHe=0.190+/-0.032'),
    ('NE-2b', 'NASA FACTS Neptune', 'S', 'quote', 'the methane absorbs other colors but reflects blue'),
    ('NE-2c', 'NEPTUNE CYCLE', 'S', 'quote', "Astronomers have uncovered a link between Neptune's shifting cloud abundance and the 11-year solar cycle"),
    ('NE-3a', 'LINDAL1990', 'G', 'quote', 'The 1 bar isobaric surface has an equatorial radius of 24,764+/-15 km and a polar radius of 24,341+/-30 km.'),
    ('NE-3b', 'LINDAL1990', 'G', 'title', 'The atmosphere of Neptune: Results of radio occultation measurements with the Voyager 2 spacecraft.'),
    ('NE-4a', 'MIGUEL2023', 'R', 'quote', 'T1bar = 72 +/- 2 K [28]'),
    ('NE-4a', 'NMSU_NEP', 'R', 'row', '1000.00 71.5'),
    ('NE-4b', 'HAMMEL1989', 'G', 'title', "Neptune's wind speeds obtained by tracking clouds in Voyager images"),
    ('NE-4b', 'HAMMEL1989', 'G', 'quote', 'range from 20 meters per second eastward to 325 meters per second westward'),
    ('NE-4b', 'HAMMEL1989', 'G', 'quote', 'the 16.05-hour period'),
    ('NE-5a', 'MF2022', 'G', 'quote', 'The 1-bar temperature itself is not a direct measurement'),
    ('NE-5b', 'IRWIN2022', 'G', 'quote', 'a thin layer of micron-sized methane ice particles at ~0.2 bar'),
    ('NE-5b', 'IRWIN2019H2S', 'G', 'quote', 'the principal constituent of the 2.5 - 3.5-bar cloud is likely to be H2S ice'),
]

ROW_RE = re.compile(r'^\s+([A-Z]{2}-\d[a-z])\s+V:', re.M)


def words_text():
    with open(WORDS, encoding='utf-8') as f:
        return f.read()


def row_ids():
    ids = [m.group(1) for m in ROW_RE.finditer(words_text())]
    return [i for i in ids if i != 'XX-0a']  # the "How to read a row" example


def cmd_rows():
    ids = row_ids()
    print('rows in the words file:', len(ids))
    print(' '.join(ids))


def check_transcription():
    """Every quoted text in Q stands in the words file, so the table is
    the file's quotations and not a retyping. Returns the misses."""
    flat = SR.norm_quote(re.sub(r'\s+', ' ', words_text()))
    miss = []
    for r, src, rep, kind, text in Q:
        if kind in ('quote', 'title', 'row', 'para'):
            if SR.norm_quote(text) not in flat:
                miss.append((r, text))
    return miss


# ---------------------------------------------------------------------
# FETCH, the (R) pages only
# ---------------------------------------------------------------------
UA = 'L558-words-check/1.0 (a one-off check of quotations; python-requests)'


def cmd_fetch(only=None):
    import requests
    os.makedirs(PAGES_DIR, exist_ok=True)
    man_path = os.path.join(PAGES_DIR, 'manifest.json')
    man = json.load(open(man_path)) if os.path.exists(man_path) else {}
    for key in sorted(R_SOURCES):
        if only and key not in only:
            continue
        for n, url in enumerate(R_SOURCES[key]):
            mk = '%s#%d' % (key, n)
            if mk in man and man[mk].get('ok') and not only:
                continue
            rec = {'key': key, 'url': url, 'route': 'download',
                   'fetched_utc': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}
            try:
                r = requests.get(url, headers={'User-Agent': UA}, timeout=90,
                                 allow_redirects=True)
                ctype = r.headers.get('Content-Type', '')
                ext = 'pdf' if r.content[:5] == b'%PDF-' else ('txt' if url.endswith(('.txt', '.CAT', '.cat')) else 'html')
                fn = '%s__%d.%s' % (key, n, ext)
                with open(os.path.join(PAGES_DIR, fn), 'wb') as f:
                    f.write(r.content)
                rec.update({'status': r.status_code, 'final_url': r.url,
                            'content_type': ctype, 'file': fn, 'bytes': len(r.content),
                            'sha256': hashlib.sha256(r.content).hexdigest()})
                ok = r.status_code == 200
                if ok:
                    texts, _ = page_texts(os.path.join(PAGES_DIR, fn), ctype)
                    words = max(len(t.split()) for t in texts)
                    rec['words'] = words
                    if words < 40:
                        ok = False
                        rec['reason'] = 'the page holds only %d words of text' % words
                else:
                    rec['reason'] = 'HTTP %d' % r.status_code
                rec['ok'] = ok
            except Exception as e:  # reported, never dropped
                rec.update({'ok': False, 'reason': '%s: %s' % (type(e).__name__, str(e)[:160])})
            man[mk] = rec
            print('%-16s %-4s %8s %s' % (mk, 'ok' if rec['ok'] else 'FAIL',
                                         rec.get('bytes', '-'), rec.get('reason', '')))
            json.dump(man, open(man_path, 'w'), indent=1)
            time.sleep(1.0)


def page_texts(path, ctype):
    """A plain-text file (a data file, a PDS catalog) is its own text;
    everything else goes through the second read's extractor."""
    if path.endswith('.txt'):
        with open(path, 'rb') as f:
            t = f.read().decode('utf-8', 'replace')
        return [t], []
    return SR.extract_texts(path, ctype)


SR.extract_texts_orig = SR.extract_texts


def _extract(path, ctype):
    return page_texts(path, ctype) if path.endswith('.txt') else SR.extract_texts_orig(path, ctype)


SR.extract_texts = _extract

# ---------------------------------------------------------------------
# MATCH
# ---------------------------------------------------------------------


def match_row(text, key):
    """A data file's row: its tokens, in order, as one whole line of the file."""
    pages = SR.load_pages().get(key) or []
    toks = text.split()
    pat = re.compile(r'(?:^|\s)' + r'\s+'.join(re.escape(t) for t in toks) + r'(?:\s|$)')
    for p in pages:
        if not p['ok']:
            continue
        for line in p['rows']:
            if pat.search(line):
                return {'outcome': 'FOUND', 'source': key, 'address': p['url'], 'line': line}
    reached = [p for p in pages if p['ok']]
    if not reached:
        return {'outcome': 'NOT REACHED', 'source': key,
                'address': pages[0]['url'] if pages else None,
                'reason': pages[0]['reason'] if pages else 'no page fetched'}
    return {'outcome': 'NOT FOUND', 'source': key, 'address': reached[0]['url']}


def match_fig(text, key):
    """A table's figure: label, value and uncertainty, in order, on one line."""
    label, val, unc = text.split('|')
    pages = SR.load_pages().get(key) or []
    pat = re.compile(re.escape(label) + r'[a-z,]{0,4}\s.*?(?<![\d.])' + re.escape(val) +
                     r'(?![\d]).{0,40}?\+/-\s?' + re.escape(unc) + r'(?![\d])')
    for p in pages:
        if not p['ok']:
            continue
        for line in p['rows']:
            m = pat.search(line)
            if m:
                return {'outcome': 'FOUND', 'source': key, 'address': p['url'], 'line': line[:300]}
    return {'outcome': 'NOT FOUND', 'source': key,
            'address': pages[0]['url'] if pages else None}


def sr_index():
    d = json.load(open(SR_JSON, encoding='utf-8'))
    recs = [r for r in d['records'] if r.get('kind') == 'SOURCE']
    return recs, d['figures']


def lookup_sr(text, kind, recs, figs):
    """An (S) or (G) quotation in the second read's JSON: the records
    whose quotation holds this one."""
    if kind == 'figure':
        label, val, unc = text.split('|')
        hits = [f for f in figs if f.get('label') == label and
                f['figure'].startswith(val + ' +/-' + unc)]
        return [{'id': f['id'], 'source': f['source'], 'outcome': f['outcome'],
                 'line': f['line']} for f in hits]
    qn = SR.norm_quote(text)
    parts = [p.strip() for p in qn.split('...') if p.strip()]
    hits = []
    for r in recs:
        rn = SR.norm_quote(r['text'])
        if all(p in rn for p in parts):
            hits.append({'id': r['id'], 'source': r.get('sources'), 'outcome': r['outcome'],
                         'report': r['report'], 'line': r['line']})
    return hits


def run_all(qs):
    recs, figs = sr_index()
    out = []
    for r, src, rep, kind, text in qs:
        item = {'row': r, 'source': src, 'report': rep, 'kind': kind, 'text': text}
        if rep in ('S', 'G'):
            hits = lookup_sr(text, kind, recs, figs)
            item['second_read'] = hits
            found = [h for h in hits if h['outcome'] == 'FOUND']
            if found:
                item['outcome'] = 'FOUND (second read)'
            elif hits:
                item['outcome'] = 'SECOND READ: ' + hits[0]['outcome']
            else:
                # not there: named, then fetched and matched here
                item['not_in_second_read'] = True
                res = match_fig(text, src) if kind == 'figure' else SR.match_one(SR.norm_quote(text), src)
                item['result'] = res
                item['outcome'] = res['outcome']
        else:
            if kind == 'row':
                res = match_row(text, src)
            elif kind == 'figure':
                res = match_fig(text, src)
            else:
                res = SR.match_one(SR.norm_quote(text), src)
            item['result'] = res
            item['outcome'] = res['outcome']
        out.append(item)
    return out


PLANTS = [
    # (row, source, letter, kind, as given, changed by one character)
    ('ME-4a', 'PADOVAN_CU', 'R', 'quote', 'we infer an average crustal thickness of 35 +/- 18 km.',
     'we infer an average crustal thickness of 35 +/- 19 km.'),
    ('MA-4a', 'MOLA_CAT', 'R', 'quote', 'the radius of Mars at the equator varies from 3390.219 to 3411.522 km, with mean 3396.195 km, median 3396.068, and mode 3394.324 km.',
     'the radius of Mars at the equator varies from 3390.219 to 3411.523 km, with mean 3396.195 km, median 3396.068, and mode 3394.324 km.'),
    ('SA-4a', 'NMSU_SAT', 'R', 'row', '0.0 1000.00 134.8', '0.0 1000.00 134.9'),
]


def cmd_plant(quiet=False):
    res = []
    for r, src, rep, kind, good, bad in PLANTS:
        g = run_all([(r, src, rep, kind, good)])[0]
        b = run_all([(r, src, rep, kind, bad)])[0]
        caught = g['outcome'] == 'FOUND' and b['outcome'] != 'FOUND'
        res.append({'row': r, 'source': src, 'as_given': good, 'as_given_outcome': g['outcome'],
                    'changed': bad, 'changed_outcome': b['outcome'],
                    'changed_detail': b.get('result', {}).get('differs') or b.get('result', {}).get('nearest'),
                    'caught': caught})
        if not quiet:
            print('%s %s: as given %s; changed %s -> %s' % (
                r, src, g['outcome'], bad[-30:], b['outcome']), '' if caught else '  NOT CAUGHT')
    # wrong page: Mercury's (R) quotations against Pluto's pages
    wrong = []
    for r, src, rep, kind, text in Q:
        if r.startswith('ME-') and rep == 'R' and kind == 'quote':
            for k in ('MOORE2016', 'KEANE2016'):
                o = SR.match_one(SR.norm_quote(text), k)['outcome']
                wrong.append({'row': r, 'against': k, 'outcome': o})
    if not quiet:
        bad = [w for w in wrong if w['outcome'] == 'FOUND']
        print('wrong page: %d tries, FOUND %d' % (len(wrong), len(bad)))
    return res, wrong


def cmd_check():
    miss = check_transcription()
    if miss:
        for r, t in miss:
            print('NOT IN THE WORDS FILE:', r, t[:80])
        sys.exit('stopped: the table is not the words file')
    ids = row_ids()
    out = run_all(Q)
    plants, wrong = cmd_plant(quiet=True)
    man = json.load(open(os.path.join(PAGES_DIR, 'manifest.json')))
    with open(SR_PY, 'rb') as f:
        sr_sha = hashlib.sha256(f.read()).hexdigest()
    doc = {'built_on': 'orrery 6e4a5c6df5a4f9e87cfac369d7d42052428a24d8, website d51e480e2123e66bb662aeb30c92c666cf33e0c4',
           'words_file': os.path.basename(WORDS), 'rows': len(ids), 'row_ids': ids,
           'pages_dir': PAGES_DIR, 'rules': 'the second read\'s rules 1 to 15, imported',
           'second_read_script_sha256': sr_sha,
           'quotations_compared': len(out), 'plants': plants, 'wrong_page': wrong,
           'results': out, 'pages': man}
    with open(OUT_JSON, 'w', encoding='ascii', newline='\n') as f:
        json.dump(doc, f, indent=1, ensure_ascii=True)
        f.write('\n')
    from collections import Counter
    print('rows:', len(ids), ' quotations compared:', len(out))
    print('by report:', dict(Counter(o['report'] for o in out)))
    print('outcomes:', dict(Counter(o['outcome'] for o in out)))
    for o in out:
        if o['outcome'] not in ('FOUND', 'FOUND (second read)'):
            print(' ', o['row'], o['source'], o['report'], o['kind'], '->', o['outcome'],
                  json.dumps(o.get('result', o.get('second_read')))[:400])
    print('plants caught: %d of %d; wrong page FOUND: %d of %d' % (
        sum(p['caught'] for p in plants), len(plants),
        sum(w['outcome'] == 'FOUND' for w in wrong), len(wrong)))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'rows'
    if cmd == 'rows':
        cmd_rows()
    elif cmd == 'fetch':
        cmd_fetch(sys.argv[2:] or None)
    elif cmd == 'plant':
        cmd_plant()
    elif cmd == 'check':
        cmd_check()
    else:
        sys.exit('unknown command ' + cmd)
