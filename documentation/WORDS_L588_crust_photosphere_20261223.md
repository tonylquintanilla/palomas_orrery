<!-- Doc-Kind: hand | The words for Earth's crust and the Sun's photosphere in three parts (L-588), approved by Tony Dec 23, 2026, checked by a session that did not write them, and eight of them reworded and approved the same day: each sentence with the quotations it rests on, and the two layers' measured colors. The build reads this file. -->
# Words: Earth's crust and the Sun's photosphere (L-588)

Built on orrery 9ae417bb61a358efb943d7b6baa6eed99712b9fe at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 5671c148 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 23, 2026; corrected the same day on orrery
8c83647 (this file's first version is in 19ae0fc1).

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Opus 5.6, no code). The names
in capitals (HUANG2013) are the sources of
`REPORT_L588_crust_photosphere_research_20261222.md` ("the report"),
which has each one's address and level. V is what a visitor reads. Q is
the quotation or stored row it rests on.

## The approvals

- Dec 24, 2026 (L-600): a comma from 1,000 up in rows EA-3a, SU-2b and SU-4b, and EA-3a's figure is JPL's, 6,371.0084 km (Tony, 12:17: "1"); nothing else changed.
- Earth's crust: Tony, Dec 23, 10:18: "Approved."
- The photosphere: Tony, 10:29: "I approve the words, but can you add
  parenthetically black body radiation? Because that's what you're
  referring to with this perfect radiator phrase." Added in SU-4a.
- The color, the same message: "I would like to change the color that we
  show. You said it's cream. Let's change it to an accurate color. I don't
  know if it's perfect white or what it is. I assume it's perfect white,
  but whatever it is, let's change the color in the orrery to the correct
  color." At 10:36, offered the same for the chromosphere: "Yes, please,
  let's do that too." See "The two colors", below.
- THE CHECK: `REPORT_L588_words_check_20261223.md`. No figure wrong, 27 of
  27 quotations on their live pages; 8 sentences said more than their
  sources, and 11 needed more printed beside them. The eight new wordings
  below (marked REWORDED), Tony, 12:18: "Yes, approved."
- THE CITATIONS: Tony, 11:17: "if we are sourcing the color let's cite that
  in the i panel along with the other citations for our words"; 12:06:
  "all citations for the hover text in the i panel." So every source named
  under a Q below goes with the words, as data a panel can read.

## EARTH'S CRUST

WHAT WE SEE
- EA-1a V: Earth has an inner core, an outer core, a mantle and a solid
  crust. This ball shows the crust.
  Q: NASA, "Facts About Earth", https://science.nasa.gov/earth/facts/ :
  "Earth is composed of four main layers, starting with an inner core at
  the planet's center"; "enveloped by the outer core, mantle, and
  crust"; "a rocky mantle, and a solid crust". Read live.
- EA-2a V: From space we see ocean, land, sea ice and clouds.
  Q: SVSBLUE: "Using a collection of satellite-based observations";
  "months of observations of the land surface, oceans, sea ice, and
  clouds into a seamless, true-color mosaic".

WHAT WE MEASURE
- EA-3a V: This ball is drawn at Earth's mean radius: 6,371.0084 km.
  Q: the stored row EARTH_MEAN_RADIUS_KM; settled, not reopened.
  CORRECTED Dec 23, by the orrery's build, on Tony's word ("Print 6371.000
  km, what the stored row prints"); was: "6371.0 km". The row counts seven
  figures because its source, NASA's fact sheet, prints 6371.000, and a
  box never prints fewer figures than its row counts.
- EA-3b V: Laser pulses timed from the ground to satellites and back
  help measure changes in Earth's size.
  Q: JPLSMALL: "gives scientists tools they can use to estimate changes
  in Earth's radius. These include: Satellite laser ranging"; "measures,
  with millimeter-level precision, the time it takes for ultrashort
  pulses of light to travel from the ground stations to satellites
  specially equipped with retroreflectors and back again."
  REWORDED Dec 23, 12:18; was: "help measure Earth's size."
- EA-4a V: The ocean covers about 71 percent of the surface.
  Q: OCEANVOL's and CHARETTE2010's areas, over the sphere of the mean
  radius: 70.95 and 70.94 percent (the report's 2b). NASA's page says it
  too: "which covers about 71% of the planet's surface".
- EA-4b V: Earthquake waves speed up sharply at the bottom of the crust.
  This boundary is called the Moho.
  Q: USGSINT: "it can be detected by a sharp increase downward in the
  speed of earthquake waves there."; "The boundary between the crust and
  mantle is called the Mohorovicic discontinuity (or Moho)" (the page
  prints the accents).
- EA-4c V: The crust averages 34.4 km thick under the continents, give
  or take 4.1 km, and 8.0 km under the oceans, give or take 2.7 km,
  counting the sediment on top.
  Q: HUANG2013: "yields an average crustal thickness of 34.4+/-4.1 km in
  the continents and 8.0+/-2.7 km in the oceans"; "(ice and water
  excluded, sediment included)", said of land and ocean both, for CRUST
  2.0, one of the three models averaged.
- EA-4d V: The coldest weather temperature on record is 184.0 kelvin, in
  Antarctica. The hottest is 329.8 kelvin, in California.
  Q: the stored rows EARTH_SURFACE_COLDEST_K and EARTH_SURFACE_HOTTEST_K
  (the World Meteorological Organization's table of weather records:
  "Lowest temperature" and "Highest temperature").
  REWORDED Dec 23, 12:18; was: "The coldest temperature measured at the
  surface".

WHAT WE INFER
- EA-5a V: What kind of rock lies on each side of the Moho is assumed,
  not tested. As of 2013, no one had drilled that deep. The deepest hole
  reaches 12.3 km.
  Q: MOHOLE2010 (2010): "It is generally assumed that the Moho also
  represents the boundary between mafic igneous rocks (crystallized from
  magmas that form the crust) and residual peridotites of the upper
  mantle. However, this interpretation has never been tested". PHYSTODAY
  (Aug 1, 2013): "no one has yet managed to reach the Moho." and "The
  deepest hole ever drilled, on the Kola Peninsula in Russia, reaches
  12.3 km underground."
- EA-5b V: As of 2001, the oldest known piece of crust was a mineral
  grain from Australia, about 4.4 billion years old.
  Q: WILDE2001: "the discovery of a detrital zircon with an age as old
  as 4,404 +/- 8 Myr"; "evidence of an even older crust is provided by
  detrital zircons"; "Yilgarn Craton, Western Australia"; "about 130
  million years older than any previously identified on Earth".
  REWORDED Dec 23, 12:18; was: "The oldest known piece of crust is",
  with no date.
- EA-5c V: When the movement of Earth's plates took hold is disputed.
  One study says it became dominant worldwide about 3 billion years ago.
  Another says its modern episode began within the last 1 billion years.
  Q: HAWKESWORTH2020: "The reduction in crustal growth at ~3 Ga" taken
  "to reflect the onset of plate tectonics as the dominant global
  regime". STERN2018: "the modern episode of plate tectonics began in
  Neoproterozoic time". That era's start, 1,000 million years ago, is a
  definition: International Commission on Stratigraphy,
  https://stratigraphy.org/gssps/ , row "Tonian": "1000", "Ratified 1990",
  read live by the build. Disputed: PALIN2020: "Papers published
  in the past few decades have suggested ages of onset that encompass
  almost all of geological time". PALIN2020's "c. 1.0-0.8 Ga" is for
  other papers by Stern, and is not used.
  REWORDED Dec 23, 12:18; was: "When the plates began to move is
  disputed. One study says about 3 billion years ago, another less than
  1 billion."

LEFT OUT: "mostly basalt" and "mostly granite", served today with NASA's
page as the source; the check read the page live, and it says neither.

## THE SUN'S PHOTOSPHERE

WHAT WE SEE
- SU-1a V: The Sun has no solid surface. The photosphere is the layer of
  gas from which most of its light escapes into space. This ball shows
  it.
  Q: NASASUN: "The Sun doesn't have a solid surface like Earth and the
  other rocky planets and moons."; "The part of the Sun commonly called
  its surface is the photosphere." MSFC: "Since the Sun is a ball of
  gas, this is not a solid surface but is actually a layer".
  NORDLUND2009: "the layer from which most photons can escape to space."
  REWORDED Dec 23, 12:18; was: "from which its light escapes into
  space."
- SU-2a V: Sunlight is all colors mixed together, which our eyes see as
  white.
  Q: STANFORDCOLOR: "the Sun is essentially all colors mixed together,
  which appear to our eyes as white".
- SU-2b V: Close up, the photosphere is covered with grains called
  granules. The regular ones average about 1,050 km across, and they
  typically last 5 to 10 minutes.
  Q: RINCON2018: "granulation, which paves the entire surface of the
  quiet Sun"; "a typical lifetime/renovation time of 5 to 10 minutes".
  ABRAMENKO2012: "The regular granules display a Gaussian (normal) size
  distribution with a mean diameter of 1050 km."
  REWORDED Dec 23, 12:18; was: "granules, about 1050 km across on
  average. Each lasts about 5 to 10 minutes."
- SU-2c V: Sunspots look darker because they are cooler.
  Q: BORRERO2011, p. 37: "Variations in the observed intensity can be
  related to a change in the temperature"; "The observed brightness of a
  sunspot umbra at visible wavelengths is about 5 - 25% of the observed
  brightness of the granulation at the same wavelength". It gives about
  4800 K for the dark middle, taking the quiet Sun as about 6050 K.
- SU-2d V: The Sun's edge looks dimmer because there we see only the
  upper, cooler gas. This is called limb darkening.
  Q: MSFC, the whole sentence from "When we look at the limb, or edge,
  of the solar disk" to "we only see through the upper, cooler and
  dimmer regions.", and the next: "This explains the 'limb darkening'".

WHAT WE MEASURE
- SU-3a V: This ball is drawn at 695,700 km, the Sun's nominal radius.
  Astronomers agreed on that value in 2015; it is close to the
  measurements but is not one of them.
  Q: the stored row SUN_RADIUS_KM. IAUB3: "The XXIXth International
  Astronomical Union General Assembly", dated August 13, 2015; "chosen
  to be close to the current commonly accepted estimates (see table
  below) - not as the true solar properties."
- SU-3b V: Timing Mercury as it crossed the Sun gave a radius of 696,342
  km, give or take 65 km.
  Q: EMILIO2012: "observed the transits of Mercury on 2003 May 7 and
  2006 November 8. Contact times between Mercury and the solar limb have
  been used"; "From the MDI transit data we find the solar radius to be"
  696,342 +/- 65 km.
- SU-4a V: The Sun's effective temperature is 5,772 kelvin. That is how
  hot a perfect radiator (a black body) of the Sun's size would have to
  be to give off the same amount of light.
  Q: PRSA2016: "derived from the Stefan-Boltzmann law, using the current
  best estimates for the solar photospheric radius and solar radiative
  luminosity"; the value, IAUB3's 5772 K and PRSA2016's 5772.0 +/- 0.8.
  JILA (address under "The two colors"): "a blackbody at 5780 K with the
  same total flux as the Sun".
  REWORDED Dec 23, 12:18; was: "to give off the same light (black body
  radiation)."
- SU-4b V: The sunlight reaching Earth's distance is 1,361 watts per square
  meter, give or take 1.
  Q: IAUB3, note 3: 1361 W per square meter, +/- 1 at two sigma.

WHAT WE INFER
- SU-5a V: The photosphere is about 500 km thick, counted up to its
  coolest level.
  Q: HOOD2011: "The thickness of the photosphere is only 500 km"; "the
  top is where the temperature reaches its minimum value". A new row.
  The stored PHOTOSPHERE_THICKNESS_KM (100 km, MSFC) is another
  definition and is not printed here.
  REWORDED Dec 23, 12:18; was: "Most of the light comes from a layer
  about 100 km thick. The whole photosphere, as usually defined, is
  about 500 km thick." No source says the first.
- SU-5b V: The gas cools with height, to about 4,000 kelvin where the
  chromosphere begins.
  Q: the stored row CHROMOSPHERE_BOTTOM_TEMPERATURE_K (Carlsson, 2007: a
  minimum around 4000 K about 500 km above the visible surface). One home
  for the figure; VERNAZZA1981's 4170 K is not printed.
- SU-5c V: Beneath the photosphere, hot gas churns to a depth of about
  200,000 km. We know this from sound waves inside the Sun, which make
  its surface rise and fall.
  Q: JCD1991: "the depth of the solar convection zone is (0.287 +/-
  0.003) solar radii." (0.287 of 695,700 is 199,666); "from an analysis
  of observed frequencies of solar oscillation". NASASUN: "large bubbles
  of hot plasma". JCD2002: "the observations resulted from standing
  acoustic waves in the solar interior."; "oscillations of the solar
  surface were made by Leighton et al. (1962)".
- SU-5d V: How fast the deep gas moves is not settled. Studies still
  disagree widely.
  Q: STEFAN2025: "recently revised estimates of the power spectra
  obtained from"; estimates "still differ by several orders of
  magnitude"; "measurements of deep convection in the Sun also have
  their own challenges". The measurements are at about 30,000 km down,
  and the spread is in the flow's power, not its speed; no figure is
  printed.

LEFT OUT, from the orrery's own hover: about 5,500 K, the peak at 527.32
nm, "yellowish-white" and "a smooth, yellow disk".

## The two colors

THE PHOTOSPHERE. It is not pure white. On a screen, whose white is the
standard daylight D65, the Sun's light above the atmosphere is a very
slightly warm white:

    rgb(255, 242, 239)      today's cream is rgb(255, 244, 214)

- WORKED OUT HERE, Dec 23, with the colour-science library 0.4.7 (CIE
  1931 observer, sRGB, brightest channel at 255), from the measured solar
  spectrum above the atmosphere in ASTM G173: x 0.3234, y 0.3327.
- AGREES (JILA): a University of Colorado page gives x 0.3233, y 0.3326
  from Kurucz and others' Solar Flux Atlas of 1984, the same screen color:
  https://jila.colorado.edu/%7Eajsh/colour/Tspectrum.html
- AGREES CLOSELY: Hollands, Gansicke, Tremblay and Koester, "Any
  colour you like: The diverse chromaticities of white dwarfs", 2026,
  section 2.4, for a model of the Sun: (255, 241, 236).
  https://arxiv.org/pdf/2610.18966
- THE CHECK read both pages live and worked the screen color out again
  from x and y. It did not redo the step from the spectrum to x and y.
- It stands for the whole disk's light; it does not show the dimmer edge.

THE CHROMOSPHERE. The color of hydrogen's H-alpha line, 656.28 nm, with
white added until a screen can show it, a pinkish red:

    rgb(255, 0, 82)         today's blue is rgb(30, 144, 255)

- WORKED OUT HERE, Dec 23, the same way: x 0.7288, y 0.2712, outside what
  a screen can show. ONE LINE'S COLOR, not a measured mix of the layer's
  light; its other lines are left out, and the citation says so.
- WHY THIS LINE: NASA Marshall,
  https://solarscience.msfc.nasa.gov/chromos.shtml , a reddish color from
  H-alpha emission; NASA Goddard, "red and pinkish" at an eclipse,
  https://science.gsfc.nasa.gov/attic/eclipse2017.gsfc.nasa.gov/chromosphere.html
  BOTH READ IN SEARCH EXCERPTS ONLY; the build reads them live first.

WHERE THEY GO. A small table of its own in `orrery_colors.py`, for colors
worked out from a measurement, each with its source beside it (Tony, Dec
23, 12:06: "the orrery has the color map ... The source can go there."). It
is not in the store: the color map left `constants_new.py` on Nov 19
(L-432), and it holds one color for each body, none for a shell. The
shells' entries in `shell_configs.py` read the two from there. NOT
CHANGED: the Sun's symbol, chlorophyll green in the same file, Tony's own
choice.

Words written December 2026 with Anthropic's Claude Opus 5.6.
