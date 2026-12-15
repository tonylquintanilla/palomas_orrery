<!-- Doc-Kind: hand | Research for the rewrite of eight planets' surface words, L-558 (the folds after Mars): the answer to Tony's question on 1 bar, and for Mercury, Venus, Mars, Pluto, Jupiter, Saturn, Uranus and Neptune up to three candidate facts for each of the five questions, each with its quotation, place, source level and year. Research only: no visitor's words, no code, no other file touched. Communication; written once. -->
# Report: research for the rewrite of the surfaces' words (L-558 (the folds after Mars))

Built on orrery ee083f3b9aa0e0fb29af224ba3006a7be8aa8653 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website d51e480e2123e66bb662aeb30c92c666cf33e0c4 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read 2026-12-14, evening Chicago, at this session's start:
`git rev-parse HEAD` equal to `git ls-remote origin HEAD` in each
folder. The brief's base (e6bdfec5) is in the orrery's history; the one
commit after it is ee083f3 "L558 surfaces draft" (the brief, the draft
words, Where We Are and Tony's run record copy). The orrery's only
waiting edit was Tony's run record copy
(`WHERE_WE_ARE_12-13-26_2222_run_record.md`); the website was clean.

Tony's two folders: the orrery at
`C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github`
and the website at
`C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io`.

Written 2026-12-14 with Anthropic's Claude Opus 5.5, a research session
in Claude Code, by the brief
`documentation/COORD_L558_surfaces_rewrite_research_brief_20261214.md`.

## The answer on 1 bar, in one paragraph

The 1 bar level is a convention, chosen the way Earth's sea level is a
reference, and not a physical boundary inside the giants. The sources
say so in those words ("By convention", GUILLOT2005; "Traditionally,
interior model calculations start at a pressure of 1 bar",
MIGUEL2023), and say the limit between atmosphere and interior "is
difficult to determine" (MIGUEL2023). It is not even the level that is
measured: radio occultations "refer directly to" the 100 mbar level,
and the 1 bar radii are extrapolated from it (JUPOCC, NETT2013SAT).
The level nearby that physics does set is the tropopause, the
temperature minimum, which thick atmospheres share "at a pressure of
about 0.1 bar (within a factor of two or three)" (CATLING_LAY): that
is about the 100 mbar level the occultations see. The number itself is
Earth's: 1 bar is 100 kPa exactly (NIST811), a little under the
standard sea-level pressure of 101 325 Pa (CGPM10R4), so about 98.7
percent of it (our arithmetic). The quotations are in "Tony's question"
below.

## The rule files read

- `CLAUDE.md` (the orrery's door; no version line) and
  `PROJECT_INSTRUCTIONS.md`, v4.1, November 25, 2026.
- `documentation/WHERE_WE_ARE.md`, whose "Do next" names the brief.
- The brief, whole.
- `skills/provenance-discipline/SKILL.md`, whole: "Skill version: 2.45
  | 2026-12-14, with Anthropic's Claude Fable 5.2, at palomas_orrery @
  66b82d1f and gallery @ d51e480e". Its source levels are used below:
  1, the work that made the measurement, or the defining body; 2, an
  authority that carries it and names its source; 3, an agency or
  university page naming no source (a source for a description, a lead
  for a figure); 4, an encyclopedia, a lead only.
- `documentation/WORDS_L558_surfaces_draft_20261214.md`, whole (the
  draft words, called "the draft" below).
- The three reports the brief names, in the parts it points to:
  `REPORT_L558_surfaces_research_20261213.md` (S),
  `REPORT_L558_giants_structure_20261214.md` (G) and
  `REPORT_L558_quotations_second_read_20261214.md`.
- `documentation/worksheets/check_L558_quotations_20261214.py`, read
  only (its fetch and text-extraction parts), not run and not edited.
- `documentation/papers/` does not exist, so no paper from Tony was
  read.

## How it was done, and the check

Each page was fetched by a small script in the session's scratch
folder (not in either repository), which saved the bytes, took the
text out (pdftotext for a PDF, the page's text for HTML) and logged
the address, the answer code, the time and the size. 72 addresses were
tried, 2026-12-15 02:22 to 02:32 UTC (Dec 14, 20:22 to 20:32 Chicago).
Nothing was installed: Python 3.13.0, pdftotext, requests and
BeautifulSoup were already there.

Every quotation below was then looked for in its page's saved text by
the same script, which ignores only the shape of quotation marks,
apostrophes and dashes, and runs of spaces. All from pages fetched
this session were found word for word, with the differences named where they stand (a symbol the PDF's
text renders as "?"; a word joined across a line break). The check can
fail: a planted sentence that is not on the page was reported NOT
FOUND. Curly quotation marks and apostrophes are written here in
ASCII; nothing else in a quotation is changed. Ellipses are not used:
a quotation is a run of the page's own words.

Facts already verified in the draft are named as "in hand", with their
handle, and not quoted again: their quotations stand in the draft
under the planet's name, and the second read found them on their
pages.

## The sources, once, with addresses

Each is named as printed on what was opened. The level is the source's
level for the use made of it here.

For the question on 1 bar:
- GUILLOT2005: Tristan Guillot, "The Interiors of Giant Planets Models
  and Outstanding Questions", Annual Review of Earth and Planetary
  Sciences, 2005; https://arxiv.org/pdf/astro-ph/0502068. Level 2 (a
  review that names its sources).
- MIGUEL2023: Yamila Miguel and Allona Vazan, "Interior and Evolution
  of the Giant Planets", Remote Sensing review, arXiv 2302.07656,
  15 Feb 2023; https://arxiv.org/pdf/2302.07656. Level 2. (The brief
  gave this lead without authors; it is not by Helled.)
- JUPOCC: Ravit Helled, "Jupiter's Occultation Radii: Implications for
  its Internal Dynamics", arXiv 1103.3450, 2011, "accepted for
  publication in GRL"; https://arxiv.org/pdf/1103.3450. Level 1 for
  its own geoids, level 2 for the Voyager radii it carries.
- NETT2013SAT: Nadine Nettelmann, Robert Puestow, Ronald Redmer,
  "Saturn layered structure and homogeneous evolution models with
  different EOSs", arXiv 1304.4707, accepted by Icarus April 2013;
  https://arxiv.org/pdf/1304.4707. Level 1 for its own choice, level 2
  for the Lindal figures it carries.
- CATLING_LAY: David C. Catling and Tyler D. Robinson, a plain account
  of their 2014 Nature Geoscience paper on why the tropopause sits
  near 0.1 bar;
  https://faculty.washington.edu/dcatling/Catling2014_tropopause_explanation_layman.pdf.
  Level 3 by form (a university page), written by the paper's own
  authors; the paper itself was not opened.
- NIST811: NIST Special Publication 811, 2008 edition, "Guide for the
  Use of the International System of Units";
  https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication811e2008.pdf.
  Level 1 (a body that defines the units' use).
- CGPM10R4: Resolution 4 of the 10th General Conference on Weights and
  Measures, 1954; https://www.bipm.org/en/committees/cg/cgpm/10-1954/resolution-4.
  Level 1 (the defining body).
- NOAA_PRESS: NOAA JetStream, "Air Pressure";
  https://www.noaa.gov/jetstream/atmosphere/air-pressure. Level 3.
- JPL_GENESIS: JPL GENESIS, "What are GNSS Radio Occultations";
  https://genesis.jpl.nasa.gov/background. Level 3, for a description.
- ARCHINAL2018: the IAU Working Group on Cartographic Coordinates and
  Rotational Elements report of 2015 (Archinal et al., printed as
  "Celest Mech Dyn Astr (2018) 130:22"), open reprint;
  https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/files/WGCCRE2015reprint.pdf.
  Level 1 as the IAU's recommended values; level 2 for the measuring
  works it names.

Mercury:
- PJ_MERC_CRUST: NASA Photojournal PIA12083, "Mapping Mercury's Crust",
  2009; https://science.nasa.gov/photojournal/mapping-mercurys-crust/.
  Level 3.
- PADOVAN_CU: Sebastiano Padovan, Mark A. Wieczorek, Jean-Luc Margot,
  Nicola Tosi, Sean C. Solomon, "Thickness of the crust of Mercury from
  geoid-to-topography ratios", Geophysical Research Letters, 2015
  (doi 10.1002/2014GL062487), record and abstract at Columbia's Academic
  Commons; https://academiccommons.columbia.edu/doi/10.7916/d8-mnga-mm14.
  Level 1.
- BEUTHE2020: Mikael Beuthe, Bernard Charlier, Olivier Namur, Attilio
  Rivoldini, Tim Van Hoolst, "Mercury's crustal thickness correlates
  with lateral variations in mantle melt production", Geophysical
  Research Letters 47 (2020) e2020GL087261, arXiv 2011.15066;
  https://ar5iv.labs.arxiv.org/html/2011.15066. Level 1.
- ESA_BEPI_OBJ: ESA, BepiColombo, "Science objectives";
  https://www.esa.int/Science_Exploration/Space_Science/BepiColombo/Science_objectives.
- ESA_BEPI_SCI: ESA Science and Technology, "Science with BepiColombo";
  https://sci.esa.int/web/bepicolombo/-/59928-science-with-bepicolombo.
  Both ESA pages: level 3 by form, and the mission's owner for what the
  mission is there to find out.

Venus:
- TAYLOR2018: Fredric W. Taylor, Hakan Svedhem and James W. Head III,
  "Venus: The Atmosphere, Climate, Surface, Interior and Near-Space
  Environment of an Earth-Like Planet", Space Science Reviews 214:35,
  2018, open access;
  https://link.springer.com/article/10.1007/s11214-018-0467-8. Level 2
  where a sentence names its source; some below name none, and are
  marked so.
- MGN_TOPODS: the Magellan topography data set's own catalog in NASA's
  Planetary Data System;
  https://pds.nasa.gov/data/mgn-v-rss-5-gravity-l2-v1.0/mg_5201/CATALOG/TOPODS.CAT.
  Level 1 (the measuring data set's description). No year printed on
  the lines read.
- NMSU_VEN: the PDS Atmospheres Node's Venus temperature and pressure
  page, https://atmos.nmsu.edu/planetary_datasets/venus_temppres.html,
  and its data file,
  https://atmos.nmsu.edu/planetary_datasets/venustemppres.txt; source
  printed: Seiff et al. 1980, "Results from the Four Pioneer Venus
  Probes, Journal of Geophysical Research, 85, 7903-7933." Level 2.
- JAMES2013: Peter B. James, Maria T. Zuber, Roger J. Phillips,
  "Crustal thickness and support of topography on Venus", Journal of
  Geophysical Research: Planets, April 2013, MIT's DSpace record and
  abstract; https://dspace.mit.edu/handle/1721.1/85638. Level 1.
- NASA_VEN_2023: NASA, "NASA's Magellan Data Reveals Volcanic Activity
  on Venus", March 15, 2023;
  https://www.nasa.gov/solar-system/nasas-magellan-data-reveals-volcanic-activity-on-venus/.
  Level 2 (names the study in Science; the study was not opened).
- SULCANESE2024: Davide Sulcanese, Giuseppe Mitri and Marco
  Mastrogiuseppe, "Evidence of ongoing volcanic activity on Venus
  revealed by Magellan radar", Nature Astronomy 8, 973-982 (2024),
  published 27 May 2024, abstract;
  https://www.nature.com/articles/s41550-024-02272-1. Level 1.
- MA2026: S. S. Bhiravarasu et al., "Challenges to detecting
  present-day volcanism on Venus", Nature Astronomy 10, 485-488 (2026),
  published 22 April 2026; https://doi.org/10.1038/s41550-026-02832-7.
  Level 1.
- MA2026R: Sulcanese, Mitri and Mastrogiuseppe, "Reply to: Challenges
  to detecting present-day volcanism on Venus", Nature Astronomy 10,
  489-492 (2026); https://doi.org/10.1038/s41550-026-02833-6. Level 1.
- BJONNES2012: E. E. Bjonnes, V. L. Hansen, B. James, J. B. Swenson,
  "Equilibrium resurfacing of Venus: Results from new Monte Carlo
  modeling and implications for Venus surface histories", Icarus 217
  (2012) 451-461;
  https://www.d.umn.edu/dees/research/planetaryLab/documents/BjonnesEtAlMonteCarloVenus.Icarus2012.pdf.
  Level 1.

Mars:
- SMITH1999_REC: David E. Smith, Maria T. Zuber, Sean C. Solomon, et
  al., "The Global Topography of Mars and Implications for Surface
  Evolution", Science, published May 28, 1999, Caltech's record and
  abstract; https://authors.library.caltech.edu/52119. Level 1.
- MOLA_CAT: the Mars Orbiter Laser Altimeter's PEDR data set catalog
  (MGS-M-MOLA-3-PEDR-L1A-V1.0) in the PDS Geosciences Node;
  https://pds-geosciences.wustl.edu/mgs/mgs-m-mola-5-iegdr-l3-v2/mgsl_2xxx/catalog/pedrds.cat.
  Level 1. No year printed on the lines read.
- MOLA2001_REC: "Mars Orbiter Laser Altimeter: Experiment summary after
  the first year of global mapping of Mars", Journal of Geophysical
  Research, published October 25, 2001, Caltech's record (creators
  listed there: Smith, David E.; Muhleman, Duane O.; Ivanov, Anton B.);
  https://authors.library.caltech.edu/27881. Level 1.

Pluto:
- MOORE2016: Jeffrey M. Moore et al., "The Geology of Pluto and Charon
  Through the Eyes of New Horizons", Science 351, 1284 (2016), arXiv
  1604.05702; https://arxiv.org/pdf/1604.05702 and
  https://arxiv.org/abs/1604.05702. Level 1.
- NIMMO2016: F. Nimmo, D. P. Hamilton, W. B. McKinnon, et al.,
  "Reorientation of Sputnik Planitia implies a Subsurface Ocean on
  Pluto", Nature 540, 94-96 (2016), arXiv 1903.05574;
  https://arxiv.org/abs/1903.05574. Level 1.
- KEANE2016: James T. Keane, Isamu Matsuyama, Shunichi Kamata, Jordan
  K. Steckloff, "Reorientation and faulting of Pluto due to volatile
  loading within Sputnik Planitia", Nature 540, 90-93, published 16
  November 2016, abstract; https://doi.org/10.1038/nature20120.
  Level 1.
- GAZ_SPUTNIK: the IAU's Gazetteer of Planetary Nomenclature (USGS),
  "Sputnik Planitia"; https://planetarynames.wr.usgs.gov/Feature/15669.
  Level 1 (the naming body's record).

The giants:
- NMSU_SAT: https://atmos.nmsu.edu/planetary_datasets/saturn_temppres.html
  and https://atmos.nmsu.edu/planetary_datasets/saturntemppres.txt;
  source printed: "Lindal, G.F., Sweetnam, D.N., Eshleman, V. R., 1985,
  The Atmosphere of Saturn: An analysis of the Voyager radio occultation
  measurements". Level 2.
- NMSU_URA: https://atmos.nmsu.edu/planetary_datasets/uranus_temppres.html
  and https://atmos.nmsu.edu/planetary_datasets/uranustemppres.txt;
  source printed: Lindal et al., 1987, "The Atmosphere of Uranus:
  Results of radio occultation measurements with Voyager 2". Level 2.
- NMSU_NEP: https://atmos.nmsu.edu/planetary_datasets/neptune_temppres.html
  and https://atmos.nmsu.edu/planetary_datasets/neptunetempprestable.txt;
  source printed: Lindal et al., 1990, "The Atmosphere of Neptune:
  Results of radio occultation measuments with the voyager 2
  spacecraft" (the page's spelling), Geophysical Research Letters.
  Level 2.
- MILITZER2019: B. Militzer et al., "Models of Saturn's Interior
  Constructed with Accelerated Concentric Maclaurin Spheroid Method",
  arXiv 1905.08907, 22 May 2019; https://arxiv.org/pdf/1905.08907.
  Level 1 for its own choice.
- FORTNEY2023: J. J. Fortney, B. Militzer, C. R. Mankovich, R. Helled,
  et al., "Saturn's Interior After the Cassini Grand Finale", a review,
  arXiv 2304.09215, 18 Apr 2023;
  https://arxiv.org/pdf/2304.09215. Level 2.
- ORTON2014: Glenn S. Orton, Leigh N. Fletcher, J. I. Moses, et al.,
  "Mid-Infrared Spectroscopy of Uranus from the Spitzer Infrared
  Spectrometer: 1. Determination of the Mean Temperature Structure of
  the Upper Troposphere and Stratosphere", arXiv 1407.2120;
  https://www.arxiv.org/pdf/1407.2120. Level 1.
- FLETCHER2021: Leigh N. Fletcher, "The Atmosphere of Uranus", arXiv
  2105.06377, 2021; https://arxiv.org/pdf/2105.06377. Level 2.
- NASA_URANUS: NASA, "Uranus: Facts"; https://science.nasa.gov/uranus/facts/.
  Level 3.
- MILHUB2024: B. Militzer and W. B. Hubbard, "Study of Jupiter's
  Interior: Comparison of 2, 3, 4, 5, and 6 Layer Models",
  arXiv 2401.12166; https://arxiv.org/html/2401.12166. Level 1.
- HELLED2022: Ravit Helled, David J. Stevenson, Jonathan I. Lunine, et
  al., "Revelations on Jupiter's Formation, Evolution and Interior:
  Challenges from Juno Results", arXiv 2202.10041, 2022 (G's year);
  https://arxiv.org/pdf/2202.10041. Level 2.
- MILITZER2022 and HELLED2025: G's sources, used here from G as the
  second read checked them;
  https://iopscience.iop.org/article/10.3847/PSJ/ac7ec8 and
  https://arxiv.org/html/2504.18219v1.

## Tony's question: is 1 bar arbitrary, like Earth's, or physically meaningful?

It is a convention. The sources, strongest first:

1. A CONVENTION, SAID IN THAT WORD.
   "By convention, these radii and gravitational moments correspond to
   the 1 bar pressure level." (GUILLOT2005, the paragraph on Table 1;
   level 2; 2005)
   "The radii and axes of the large gaseous planets, Jupiter, Saturn,
   Uranus, and Neptune in Table 4 refer to a one-bar-pressure surface."
   (ARCHINAL2018, text on Table 4; level 1; 2018)
   "Traditionally, interior model calculations start at a pressure of 1
   bar for the giants in the solar system." (MIGUEL2023, section 2.3;
   level 2; 2023)

2. NO BOUNDARY THERE. "The limit between the atmosphere and the
   interior for the giant planets is difficult to determine."
   (MIGUEL2023, section 2.3; level 2; 2023)

3. NOT EVEN THE LEVEL MEASURED. The radio occultations, which give the
   most accurate radii ("Table 1 also indicates the radii obtained with
   the greatest accuracy by radiooccultation experiments.",
   GUILLOT2005), see the 100 mbar level, a tenth of a bar:
   "The advantage in using the 100 mbar level is that radio occultation
   data refer directly to this pressurelevel." (JUPOCC; level 1; 2011;
   the page joins "pressure level" across a line)
   "Helled et al. (2009) presented the extrapolated occultation radii at
   the 1 bar pressure level by subtracting 47.82 km along the vertical
   to the geoid" (JUPOCC; level 1; 2011)
   "Generally, better agreement with the measurements, regardless of the
   rotation profile, is found for the 100 mbar pressurelevel. This is
   due to the lack of extrapolation in radius as done for the 1 bar
   pressure-level" (JUPOCC; level 1; 2011)
   "Although the Voyager I, II, and Pioneer 11 observational data refer
   to the isobar-surface at 100 mbar (Lindal et al., 1985), we prefer to
   use the 1 bar level as outer boundary." (NETT2013SAT; level 1 for the
   choice; 2013)

4. THE LEVEL PHYSICS DOES SET, NEARBY: the tropopause, where the
   temperature stops falling with height.
   "these tropopause turnarounds all appear at roughly the same level in
   these atmospheres as in Earth's, at a pressure of about 0.1 bar
   (within a factor of two or three), which can be compared to Earth's
   surface at a pressure of 1 bar." (CATLING_LAY; level 3 by form, the
   paper's authors; account of 2014)
   "a planet like Jupiter that has no surface" (CATLING_LAY)
   So the physically set level, about 0.1 bar, and the measured level,
   100 mbar, are about the same height; the 1 bar level lies below both.

5. THE NUMBER IS EARTH'S.
   "1 bar = 0.1 MPa = 100 kPa = 1000 hPa = 105 Pa" (NIST811, its table
   of other units, the bar's row; level 1; 2008; "105" is 10 to the 5th,
   the superscript flattened in the PDF's text)
   "1 standard atmosphere = 1 013 250 dynes per square centimetre,
   i.e., 101 325 newtons per square metre." (CGPM10R4; level 1; 1954;
   the resolution itself does not say "sea level")
   "The standard pressure at sea-level is 1013.25 in both millibars (mb)
   and hectopascal (hPa)." and "A millibar is 1/1000th of a bar"
   (NOAA_PRESS; level 3)
   "With increasing altitude from a pressure level of about 1 bar (which
   is the pressure at Earth's surface)" (CATLING_LAY)
   Our arithmetic from these: 100 000 Pa / 101 325 Pa = 0.987, so 1 bar
   is about 98.7 percent of standard sea-level pressure.

6. WHAT THE 1 BAR FIGURES CARRY WITH THEM. The temperature at 1 bar is
   measured, but locally, and leans on an assumed composition:
   "all these measurements provide local estimations of the
   temperature, and it is unclear how representative of the mean values
   in the entire planet they are" (MIGUEL2023, section 2.3; level 2;
   2023)
   "Note that the physical temperature is not a direct observable. In
   particular, the observational constraint T1 bar depends on an assumed
   composition (Lindal et al., 1985)." (NETT2013SAT; level 2; 2013)

For question 3, what a radio occultation is, in an agency's plain
words, of a radio signal passing through an atmosphere: "its phase and
amplitude are affected in ways that are characteristic of the index of
refraction of the propagating medium."; "The refractivity, in turn,
yields electron density in the ionosphere, and temperature and
pressure in the neutral atmosphere."; "The radio occultation technique
has a 30 year tradition in NASA's planetary program and has been a
part of the planetary exploration programs to Venus, Mars and the
outer planets." (JPL_GENESIS; level 3; no year printed on the lines
read. The first quotation begins mid-sentence on the page.)

## Mercury

1. WHAT IS THIS
   a. In hand: a solid crust (NASA FACTS; the draft, Mercury).

2. WHAT DOES IT LOOK LIKE
   a. In hand: craters, like the Moon (NASA FACTS; the draft).
   b. "This global mapping study has indicated that smooth plains are
      widespread and cover about 40% of Mercury's surface."
      (PJ_MERC_CRUST, the caption; level 3, so the 40 percent is a lead
      and not a figure to print; MESSENGER; image added 06/30/2009)
   c. "Many large areas of smooth plains also show evidence for a
      volcanic origin, leading to the conclusion that volcanism may have
      been extensive in Mercury's history." (PJ_MERC_CRUST; level 3, a
      description; 2009)
   The mapping paper behind the fraction (Denevi et al. 2013) was not
   reached; see the pages not reached.

3. HOW BIG, AND MEASURED HOW
   a. In hand: mean radius 2439.4 +/- 0.1 km (JPL PHYS; the draft).
   b. "The MESSENGER PDS products use a mean radius for Mercury of
      2439.4 +/- 0.1 km, which we recommend for use in mapping
      projects. The value for the radius is motivated by analysis of
      laser altimetry and radio link occultation data by Perry et al.
      (2015), who derived an area-averaged radius of 2439.36 +/- 0.02
      km" (ARCHINAL2018, its paragraph on Mercury's mapping radius;
      level 2 for Perry et al., who were not opened; 2018)
   So the radius rests on MESSENGER's laser altimeter and its radio
   occultations.

4. ONE OR TWO MEASURED FACTS
   a. Crust: "we infer an average crustal thickness of 35 +/- 18 km."
      from "gravity and topography data acquired by the MErcury
      Surface, Space ENvironment, GEochemistry, and Ranging spacecraft
      to calculate geoid-to-topography ratios over the northern
      hemisphere of the planet." (PADOVAN_CU, abstract; level 1; 2015)
      It is a model figure from measured gravity, so it also belongs to
      question 5.
   b. "For the average crustal thickness, we adopt a default value of
      35 km to facilitate comparison with previous work, but we also
      consider models with average thickness of 25 and 45 km"
      (BEUTHE2020, its model section; level 1; 2020): the range used in
      2020.
   c. Day and night temperatures: NO CANDIDATE. No measuring work
      opened (see the gaps).

5. WORKED OUT, AND NOT KNOWN
   a. "Over the first billion years of Mercury's history, mantle melting
      and surface volcanism produced a secondary magmatic crust varying
      spatially in composition and mineralogy." (BEUTHE2020, abstract;
      level 1; 2020)
   b. What BepiColombo is there to find out, in ESA's words: "Are there
      any signs of ongoing geological processes across Mercury's
      surface? Is the planet geologically active today (like Earth but
      unlike other terrestrial planets such as Mars)? Is it volcanically
      active?" and "BepiColombo will map Mercury's surface
      features--craters in particular--and explore surface deposits."
      (ESA_BEPI_SCI; level 3 by form, the mission's owner; no year on
      the lines read)
   c. "Surface processes, such as cratering, tectonics, polar deposits
      and volcanism" (ESA_BEPI_OBJ, its list of science objectives;
      level 3 by form, the mission's owner)

## Venus

1. WHAT IS THIS
   a. In hand: a thin, rocky skin (NASA FACTS; the draft, Venus).
   b. "Venus seems to have a single lithospheric plate that was losing
      heat conductively and advectively." (TAYLOR2018, on the surface
      and interior; level 2, no source on the sentence; 2018)

2. WHAT DOES IT LOOK LIKE (radar, since cloud hides the ground)
   a. "Much more detail was revealed by the synthetic aperture radars
      on Venera 15 and 16 in 1983, followed by an improved version on
      Magellan in 1989, the latter achieving a resolution at the surface
      of features as small as 100 metres across." (TAYLOR2018, its
      history of exploration; level 2; 2018)
   b. In hand: thousands of volcanoes (NASA FACTS; the draft).
   c. From the ground: "Venera 9 obtained the first of a remarkable
      series of photographs of the terrain at its landing site in 1975,
      showing fragmented volcanic plains." (TAYLOR2018, same passage;
      level 2; 2018)

3. HOW BIG, AND MEASURED HOW
   a. In hand: mean radius 6051.8 +/- 1.0 km (JPL PHYS; the draft); the
      same in ARCHINAL2018's Table 4, whose text read here names no
      mission for it.
   b. "The topography of Venus was determined from altimetry data
      obtained by the Magellan spacecraft and augmented by Pioneer Venus
      and Venera data." and "The mean radius of Venus was found to be
      6051.448 km." (MGN_TOPODS; level 1)
   The two agree within the IAU's +/- 1.0 km (our arithmetic: they
   differ by 0.35 km). The paper behind the Magellan value (Rappaport
   and Plaut 1994, cited on a Magellan help page) was not opened.

4. ONE OR TWO MEASURED FACTS (the Pioneer Venus probes)
   a. At the sounder probe's landing site, the data file's lowest row,
      in km of altitude, bar, kelvin and kg per cubic metre:
      `0.00 .9216E+02 730.9 .6528E+02`, that is 92.16 bar and 730.9 K;
      "Altitudes are relative to the sounder probe landing site.
      R0=6052.0 km," (NMSU_VEN data file; level 2, Seiff et al. 1980;
      1980)
   b. The range across the probes' lowest rows: the north probe
      `-0.65 .9583E+02 738.5 .6708E+02` (95.83 bar, 738.5 K) and the
      night probe `0.98 .8658E+02 729.3 .6148E+02` (86.58 bar, 729.3 K)
      (NMSU_VEN data file; level 2; 1980). The file gives no
      uncertainty and does not say how its lowest rows were obtained.
   c. Crust: "The mean thickness of the crust is constrained to a range
      of 8-25 km, somewhat lower than previous estimates." (JAMES2013,
      abstract; level 1; 2013)
   Weaker, for comparison only: "with a surface pressure about 90 times
   higher" (than Earth's) and "consistent with the modern value of 760
   K" (TAYLOR2018; level 2 with no source on either sentence; the 760 K
   is a "mean surface temperature" in a history passage, higher than the
   probes' 729 to 739 K at their sites).

5. WORKED OUT, AND DISPUTED
   a. ACTIVE TODAY, FOR: "A new study found one of Maat Mons' vents
      became enlarged and changed shape over an eight-month period in
      1991, indicating an eruptive event occurred." and "The search and
      its conclusions are described in a new study published in the
      journal Science." (NASA_VEN_2023; level 2; 2023)
      "We suggest that these changes are most reasonably explained as
      evidence of new lava flows related to volcanic activities that
      took place during the Magellan spacecraft's mapping mission with
      its synthetic-aperture radar." (SULCANESE2024, abstract; level 1;
      2024)
   b. ACTIVE TODAY, AGAINST, AND THE REPLY: "We argue instead that these
      variations are fully consistent with different viewing geometries
      between cycles" (MA2026, the comment's summary; level 1; 2026);
      "Here we show these objections do not account for our
      observations." (MA2026R; level 1; 2026). Open as of April 2026.
   c. RENEWED ALL AT ONCE, OR PIECE BY PIECE: "the resurfacing occurred
      catastrophically, with very little volcanic or tectonic
      resurfacing since then" (TAYLOR2018, given as a condition, "If
      this is the case"); "A different, competing interpretation is that
      Venus could have resurfaced steadily, in localised regions
      hundreds or perhaps thousands of km in diameter." and "Studies
      have shown that resurfacing at this scale fits the available
      crater data just as well as a catastrophic scenario" (TAYLOR2018;
      level 2; 2018). The modelling paper: "Catastrophic resurfacing
      obviously meets these constraints, but equilibrium resurfacing
      histories require a balance between crater distribution and
      modification to be viable." and "Several experiments met both
      constraints." (BJONNES2012; level 1; 2012). The crater count both
      views start from: "Only about one thousand impact craters were
      seen in the global high-resolution analysis of Magellan data"
      (TAYLOR2018; level 2; 2018).
   Also in hand: subduction "could be operating" (NASA FACTS; the
   draft).

## Mars

1. WHAT IS THIS
   a. In hand: a solid crust (NASA FACTS; the draft, Mars).

2. WHAT DOES IT LOOK LIKE
   a. "Elevations measured by the Mars Orbiter Laser Altimeter have
      yielded a high-accuracy global map of the topography of Mars.
      Dominant features include the low northern hemisphere, the Tharsis
      province, and the Hellas impact basin." (SMITH1999_REC, abstract;
      level 1; 1999)
   b. "Material excavated from Hellas contributes to the high elevation
      of the southern hemisphere and to the scarp along the hemispheric
      boundary." (SMITH1999_REC, abstract; level 1; 1999)
   The canyons are not named in the abstracts read (see the gaps).

3. HOW BIG, AND MEASURED HOW
   a. In hand: equatorial radius 3396.19 +/- 0.1 km (JPL PHYS; the
      draft); ARCHINAL2018's Table 4 gives the same, with mean 3389.50
      +/- 0.2 km.
   b. "the radius of Mars at the equator varies from 3390.219 to
      3411.522 km, with mean 3396.195 km, median 3396.068, and mode
      3394.324 km." and "The choice of 3396 km is convenient but
      somewhat arbitrary" (MOLA_CAT; level 1). Its purpose: "The primary
      objective of the Mars Orbiter Laser Altimeter (MOLA) is to
      determine globally the topography of Mars" (MOLA_CAT).
   c. "The current recommended topographic reference surface of Mars is
      that specified in the final MOLA Mission Experiment Gridded Data
      Record (MEGDR) Products (Smith et al. 2003)." (ARCHINAL2018, on
      Mars; level 1; 2018). With the MOLA mapping's "vertical and radial
      accuracies of ~1 m with respect to the planet's center of mass"
      (MOLA2001_REC, abstract; level 1; 2001).
   So the radius rests on Mars Global Surveyor's laser altimeter, MOLA;
   ARCHINAL2018's text does not tie its Table 4 figure to MOLA in a
   sentence (see the gaps).

4. ONE OR TWO MEASURED FACTS
   a. In hand: crust 24 to 72 km thick on average; magnetized crust in
      the south (KNAPMEYER, CONNERNEY; the draft).
   b. The equator's range above, 3390.219 to 3411.522 km (MOLA_CAT), if
      a range is wanted.

5. WORKED OUT, AND DISPUTED
   a. In hand: an early dynamo that halted (CONNERNEY); 20 or 39 km of
      crust at the lander (KNAPMEYER) (the draft).
   No new search was asked for here.

## Pluto

1. WHAT IS THIS
   a. In hand: ices over water-ice mountains (NASA FACTS; the draft,
      Pluto).

2. WHAT DOES IT LOOK LIKE
   a. In hand: the heart, a craterless plain (FROZEN PLAINS; the draft).
   b. "The interior of Sputnik Planitia is characterized by a smooth,
      craterless plain three to four kilometres beneath the surrounding
      rugged uplands" (KEANE2016, abstract; level 1; 2016)
   c. Its name, as the IAU holds it: "Feature Name Sputnik Planitia" and
      "Approval Status Adopted by IAU Approval Date Aug 08, 2017"
      (GAZ_SPUTNIK; level 1). The papers of 2016 say "Sputnik Planum",
      written before the name was approved.

3. HOW BIG, AND MEASURED HOW
   a. In hand: mean radius 1188.3 +/- 1.6 km, from images (NIMMO; the
      draft).

4. ONE OR TWO MEASURED FACTS
   a. The mountains: "A discontinuous chain of mountains, consisting of
      discrete angular blocks with apparently random orientations and
      sizes up to 40 km across and 5 km high, extends for hundreds of km
      along the west margin of SP." (MOORE2016, its text on the
      mountains at the plain's edge; level 1; 2016)
   b. In hand: nitrogen ice several km thick; under 10 million years
      (MCKINNON, TRILLING; the draft). MOORE2016's abstract agrees in
      its own words: "with a crater retention age no greater than"
      about 10 Ma (the abstract writes "$\approx$10 Ma") (level 1;
      2016).
   c. The plain's depth, 3 to 4 km below the uplands (KEANE2016, under
      2b).

5. WORKED OUT, AND NOT KNOWN (what lies under the ice)
   a. AN OCEAN, FROM THE GRAVITY ARGUMENT: "Here we argue that if SP
      formed via impact and if Pluto possesses a subsurface ocean, a
      positive gravity anomaly would naturally result because of shell
      thinning and ocean uplift, followed by later modest N2
      deposition." and "Without a subsurface ocean a positive gravity
      anomaly requires an implausibly thick N2 layer (greater than 40
      km)." (NIMMO2016, abstract; level 1; 2016)
   b. THE SAME TURN OF THE PLANET, A DIFFERENT EMPHASIS: "Here we report
      that the location of Sputnik Planitia is the natural consequence
      of the sequestration of volatile ices within the basin and the
      resulting reorientation (true polar wander) of Pluto." with
      "global expansion due to the freezing of a possible subsurface
      ocean" (KEANE2016, abstract; level 1; 2016). Both papers infer an
      ocean as possible or likely; neither sees one.
   c. The moving ice: "apparent transport and rotation of large buoyant
      water-ice crustal blocks" (MOORE2016, abstract; level 1; 2016);
      in hand, the floating hills (FLOATING HILLS; the draft).

## Jupiter

1. WHAT IS THIS
   a. In hand: no true surface; the 1 bar level (the draft). The answer
      on 1 bar above applies, with JUPOCC's comparison of 100 mbar and 1
      bar shapes as Jupiter's own case.

2. WHAT DOES IT LOOK LIKE
   a. In hand: belts, zones, the Great Red Spot (NASA FACTS; the
      draft).

3. HOW BIG, AND MEASURED HOW
   a. In hand: 71,492 +/- 4 km, poles 66,854 +/- 10 km (PRSA2016), from
      Voyager (LINDAL1981) (the draft).
   b. "The polar radii for the 100 mbar and 1 bar pressure levels are
      66,896+/-4 km and 66,854+/-4 km, respectively (Lindal et al., 1981;
      Lindal, 1992)." (JUPOCC, where its geoids are set up; level 2;
      2011). The same polar radius with a different uncertainty (+/- 4
      here, +/- 10 in the IAU's table); ARCHINAL2018 warns that "The
      uncertainties in the values for the radii and axes in Tables 4 and
      5 are generally those of the authors, and frequently have
      different meanings." The two radii also show the 1 bar level lies
      42 km below the 100 mbar level at the pole (our arithmetic).

4. ONE OR TWO MEASURED FACTS
   a. In hand: 165 +/- 5 K at 1 bar (LINDAL1981); the probe to 22 bar,
      429 K (SEIFF1998) (the draft).
   b. "gave a temperature at 1 bar of T1bar = 166.1 +/- 0.8 K [90]"
      (the Galileo probe; [90] is Seiff et al. 1998) and "a recent
      reassessment of the Voyager 1 radio occultation measurements gave
      a value of T1bar = 170.3 +/- 3.8 K at 12" degrees S (ingress) and
      167.3 +/- 3.8 K at 0 degrees N (egress) (MIGUEL2023, section 2.3;
      level 2; 2023; the degree sign renders as "?" in the PDF's text)
   c. Why the Voyager value moved: "the 1 bar temperatures listed in
      table 2 are retrieved from radio-occultation measurements using a
      helium to hydrogen ratio which, at least in the case of Jupiter and
      Saturn, was shown to be incorrect. The new values of Y are found to
      lead to increased temperatures by" about 5 K in Jupiter and about
      10 K in Saturn "(see Guillot 1999a)" (GUILLOT2005, the paragraph
      on Table 2, before section 3.2; level 2; 2005; the PDF's text
      renders the symbol before each number as "?")

5. WORKED OUT, AND DISPUTED (from G, no new search)
   a. In hand: ammonia ice on top (NASA FACTS) against deeper main
      clouds (IRWIN2025) (the draft).
   b. THE DILUTE CORE'S EDGE, SOURCES DISAGREE: "distributed as far out
      as 63% of the planet's radius" (MILITZER2022 abstract; level 1;
      2022; checked by the second read); "may extend up to 60% of the
      planet's radius" (MILHUB2024, section I; level 1; 2024; found
      again this session); "Several models indicate the existence of a
      density discontinuity at" about "50-60 % of the planetary total
      radius." (HELLED2022, Figure 1's caption; level 2; 2022; the
      PDF's text renders the symbol before "50-60" as "?", where G
      wrote "~")
   c. AND NOT SETTLED: "At the same time, structure models with a small
      compact core cannot be excluded." (HELLED2022, same caption)

## Saturn

1. WHAT IS THIS
   a. In hand: the same as Jupiter (the draft, Saturn). NETT2013SAT is
      Saturn's own case of the 100 mbar data and the 1 bar boundary
      (quoted in the answer on 1 bar).

2. WHAT DOES IT LOOK LIKE
   a. In hand: faint stripes, haze, the hexagon (NASA FACTS,
      FLETCHER2016; the draft).

3. HOW BIG, AND MEASURED HOW
   a. In hand: 60,268 +/- 4 km, poles 54,364 +/- 10 km (ARCHINAL2018;
      the draft).
   b. What the 60,268 is: "This radius is a computed one of a geoid that
      rotates with a solid body period (System III period) of 10h 39m
      24s plus an additional, latitude" dependent wind component, and
      "The exact difference at the 1 bar level is not provided (see
      Lindal et al., 1985 for details)" (NETT2013SAT, its section on the
      observational constraints; level 2; 2013). The measuring work,
      Lindal, Sweetnam and Eshleman 1985 (Voyager's radio occultations),
      was not reached.

4. ONE OR TWO MEASURED FACTS (the temperature at 1 bar)
   a. As measured: the data file's 1 bar row, height km, mbar, K:
      `0.0 1000.00 134.8` (NMSU_SAT, Lindal, Sweetnam and Eshleman
      1985; level 2; 1985). "Saturn's atmospheric temperature was
      determined to be 135 +/- 4 K at the 1 bar level and 145 +/- 4 K at
      1.3 bars (Lindal et al., 1985)." (NETT2013SAT; level 2; 2013).
      "For Saturn, Voyager occultations give T1bar = 135 +/- 5 K [27]"
      (MIGUEL2023, section 2.3; level 2; 2023; [27] is Lindal,
      Sweetnam and Eshleman 1985, Astronomical Journal). The two carry
      +/- 4 and +/- 5 K for the same work.
   b. As corrected: "The entropy of the outer envelope adiabat Smol is
      chosen to be consistent with the observed temperature 142.7 K at 1
      bar [33]." (MILITZER2019; level 1 for its choice; 2019)
   c. Why the two: "Typically this is cited at 135 +/- 5K. In practice,
      though, Militzer et al. (2019) use 143 K after correcting the 135
      K value from Lindal (1992) for a change in (very uncertain) helium
      abundance (Guillot 1999)." (FORTNEY2023; level 2; 2023).
      GUILLOT2005's correction of about 10 K for Saturn (Jupiter, 4c) is
      the same correction. Note FORTNEY2023 names Lindal (1992) where the others
      name Lindal et al. (1985) for the 135 K.

5. WORKED OUT, AND DISPUTED
   a. In hand: helium 3 to 13 percent; only the top cloud identified
      (ATREYA2024; the draft).
   b. The 1 bar temperature itself leans on the helium assumed (NETT2013SAT,
      quoted in the answer on 1 bar, point 6).

## Uranus

1. WHAT IS THIS
   a. In hand: the same as Jupiter (the draft, Uranus).

2. WHAT DOES IT LOOK LIKE
   a. Voyager 2's images "revealed a greeny-blue world due to the high
      abundance of red-absorbing methane, with faint banding associated
      with methane condensation clouds, but very few discrete features"
      (FLETCHER2021, its introduction; level 2; 2021)
   b. Since then: "a delicately banded atmosphere punctuated by storms,
      waves, and dark vortices" (FLETCHER2021, abstract; level 2; 2021)
   c. "Uranus gets its blue-green color from methane gas in the
      atmosphere." (NASA_URANUS; level 3, a description)

3. HOW BIG, AND MEASURED HOW
   a. In hand: 25,559 +/- 4 km, Voyager 2 radio occultation (LINDAL1987;
      the draft).
   b. Polar radius at 1 bar: 24973 +/- 20 km (ARCHINAL2018, Table 4,
      whose note (c) reads "The radii correspond to a one-bar surface";
      level 1; 2018).

4. ONE OR TWO MEASURED FACTS (the temperature at 1 bar)
   a. Voyager 2: the data file's 1 bar row `0.0 1000.00 76.4` (NMSU_URA,
      Lindal et al. 1987; level 2; 1987); "Uranus and Neptune have values
      of T1bar = 76 +/- 2 K [28] and T1bar = 72 +/- 2 K [28],
      respectively." (MIGUEL2023, section 2.3; level 2; 2023)
   b. The 2014 finding: "The derived global-mean temperatures are warmer
      by several degrees than the radio-occultation profile that
      corresponds to 2.3% CH4 in the deep atmosphere derived by Lindal et
      al. (1987)" (ORTON2014; level 1; 2014). Where it meets 1 bar: "We
      see that the "F" profile (dotted line) matches our standard model
      profile at pressures between roughly 1 to 2 bars" (ORTON2014).
      So the warmer finding is for the upper troposphere and
      stratosphere, above 1 bar; at 1 to 2 bar one of Lindal's profiles
      matches.
   c. In hand: a methane cloud at 1.2 bar; 53 +/- 1 K near 100 mbar
      (LINDAL1987; the draft).

5. WORKED OUT, AND DISPUTED
   a. In hand: "do not consist of distinct layers" (HELLED2025; the
      draft).

## Neptune

1. WHAT IS THIS
   a. In hand: no solid surface; the same as Jupiter (the draft,
      Neptune).

2. WHAT DOES IT LOOK LIKE
   a. In hand: blue from methane; clouds that follow the Sun's cycle
      (NASA FACTS, NEPTUNE CYCLE; the draft).

3. HOW BIG, AND MEASURED HOW
   a. In hand: 24,764 +/- 15 km, poles 24,341 +/- 30 km (LINDAL1990;
      the draft); the same two in ARCHINAL2018's Table 4.

4. ONE OR TWO MEASURED FACTS (the temperature at 1 bar)
   a. Voyager 2: the data file's 1 bar row, pressure in mbar and
      temperature in K, `1000.00 71.5` (NMSU_NEP, Lindal et al. 1990;
      level 2; 1990).
   b. "T1bar = 72 +/- 2 K" (MIGUEL2023, section 2.3, in the sentence
      quoted under Uranus; level 2; 2023). Its reference list makes
      [29] Lindal 1992 on Neptune, but the sentence cites [28], the
      Uranus paper, for both (see not chased).
   c. In hand: winds 20 m/s east to 325 m/s west (HAMMEL1989; the
      draft). The measuring work for the temperature, Lindal 1992, was
      not reached.

5. WORKED OUT, AND DISPUTED
   a. In hand: the 1 bar temperature "not a direct measurement" (MF2022;
      the draft), which NETT2013SAT says of Saturn in nearly the same
      words (the answer on 1 bar, point 6).

## The gaps that stayed open (11)

1. Mercury's surface temperatures by day and by night, from a measuring
   work: none opened (Vasavada et al. 1999 and Vasavada's thesis did not
   open).
2. Mercury's crust from Sori 2018: not reached; Padovan et al. 2015
   stands in.
3. Mercury's kinds of ground from MESSENGER's mapping paper (Denevi et
   al. 2013): refused; only NASA's 2009 caption (smooth plains, about
   40 percent, a lead) was read.
4. Venus's radius from its own paper (Rappaport and Plaut 1994): not
   opened; only the Magellan data set's catalog line.
5. Venus's surface temperature and pressure from Seiff et al. 1980
   itself: only the PDS data file and its page; no uncertainties.
6. Venus's activity in Science, 2023 (the search led by Robert
   Herrick of the University of Alaska Fairbanks, as NASA's page
   describes it): the paper not opened; NASA's page only.
7. Venus's crust from Jimenez-Diaz et al. 2015: not tried; James, Zuber
   and Phillips 2013 stands in.
8. Mars's canyons: not named in the two abstracts read, so question 2
   has the hemispheres, Tharsis and Hellas, and no canyons.
9. Mars's radius: ARCHINAL2018 does not tie its Table 4 figure to MOLA
   in a sentence; the tie rests on MOLA's own catalog giving 3396.195 km.
10. Saturn's 1 bar radius from its measuring work (Lindal, Sweetnam and
    Eshleman 1985) and Neptune's 1 bar temperature from Lindal 1992:
    neither reached.
11. Uncertainties for the Lindal and Seiff rows: the PDS data files
    carry none, so the +/- figures come only from the reviews that cite
    them (MIGUEL2023, NETT2013SAT).

## The pages not reached (16 addresses, 13 works)

No human check was completed. Only Sori 2018 stops at one, as the
second read found; it was not tried again.
- Denevi et al. 2013, Mercury's terrains: 403 at
  https://repository.si.edu/server/api/core/bitstreams/217c0969-a48f-41eb-a098-612d8e3d595f/content,
  https://repository.si.edu/items/bcc4f759-5e08-4324-b414-9cf04f0fe2b9/full
  and https://doi.org/10.1002/jgre.20075.
- Denevi et al. 2009, its record: 403 at
  https://repository.si.edu/items/ac7fddc5-3e9a-455d-9bbe-6cd7f14ddd9b.
- Vasavada et al. 1999, Mercury's temperatures: 404 at
  https://www.lpl.arizona.edu/~shane/PTYS_395_MOON/reading/vasavada_etal_icarus_1999.pdf.
- Vasavada's thesis: no answer (connection timed out) at
  https://thesis.library.caltech.edu/7447/1/Vasavada_ar_1998.pdf.
- Sori 2018, "A thin, dense crust for Mercury", Mercury's crust: a
  human check at https://scixplorer.org/abs/2018E&PSL.489...92S/abstract
  and a redirect with no text at
  https://doi.org/10.1016/j.epsl.2018.02.033 (the second read's
  finding; for Tony).
- JPL's two news pages on Venus's volcanoes: 403 at
  https://www.jpl.nasa.gov/news/nasas-magellan-data-reveals-volcanic-activity-on-venus/
  and https://www.jpl.nasa.gov/news/ongoing-venus-volcanic-activity-discovered-with-nasas-magellan-data/
  (NASA's own copies were read instead).
- JPL's PIA21944, Pluto's first official names: 403 at
  https://www.jpl.nasa.gov/images/pia21944-first-official-pluto-feature-names/.
- The IAU's press release iau1704: 502 at
  https://iauarchive.eso.org/news/pressreleases/detail/iau1704/
  (the gazetteer's own record was read instead).
- Lindal, Sweetnam and Eshleman 1985 (Saturn) and Lindal 1992
  (Neptune): 503 at https://doi.org/10.1086/113820 and
  https://doi.org/10.1086/116119.
- ESA's image "The radio occultation principle": 404 at
  https://www.esa.int/ESA_Multimedia/Images/2002/03/The_radio_occultation_principle
  (JPL GENESIS was read instead).
- The U.S. Standard Atmosphere 1976: opened at
  https://ntrs.nasa.gov/api/citations/19770009539/downloads/19770009539.pdf
  but its text layer is unreadable scanning output, so nothing is
  quoted from it (NOAA's page was used instead).

## Not chased (6)

- MIGUEL2023 cites [28], Lindal et al. on Uranus, for Neptune's 72 K;
  its list has [29], Lindal 1992 on Neptune. A citation slip, probably.
- NASA's Uranus facts page has: "While Voyager 2 saw only a few discrete
  clouds, a Great Dark Spot, and a small dark spot during its flyby in
  1986". Not used and not checked against a paper.
- NIST811 lists the "standard atmosphere" among units not to be used
  with the SI, while giving its value in pascals.
- ESA's BepiColombo pages may be older than the arrival; their dates
  were not read.
- NASA's 2024 page on Venus's volcanoes, and the University of Alaska
  Fairbanks's 2023 story, were fetched but not needed.
- NASA Technical Reports 19940011907 is "Tectonic resurfacing of
  Venus", not Strom et al. 1994, as a search led; not used.

## The size

This report: written once, its size given at the session's close in
the message to Tony. Read: the rule files and reports named above, 72
fetched addresses (58 with text; 13 refused or unanswered; 1, the
1976 Standard Atmosphere, unreadable), and the
quotations checked twice against the pages' saved text: 102 one by
one while researching, then the 95 of 20 characters or more taken
back out of this report (91 found on pages fetched this session; 3
stand from the draft and G, found there by the second read; 1 was my
own wording in quotation marks, caught and corrected; the rerun
after the fix took 94 and found the same 91). A planted sentence was
reported not found.
