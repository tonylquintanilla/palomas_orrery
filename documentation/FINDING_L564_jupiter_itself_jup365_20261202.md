<!-- Doc-Kind: hand | Finding, Dec 2 2026: how well JPL's jup365 places Jupiter itself (Tony's ruling of Dec 1, 18:36; L-564's class row). No JPL statement was found; a bound is worked out from the masses in JPL's own file and checked against JPL's own answer on two dates. Jupiter's row stands. For the ledger's writer and the orrery's small build. No code. -->
# Finding: how well jup365 places Jupiter itself (L-564), December 2, 2026

Built on orrery 403c02c5df34fed8501f8314a061ac8f713fcb91 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 4483992a3404d1fb05327767e79004257d95d6b6 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-02, 09:17 Chicago, and again at 09:31.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: COORDINATING SESSION (zero code), Claude Fable 5.2, linked to
Tony's orrery folder with no shell on it. Companion:
`documentation/COORD_L558_jupiter_website_session_brief_20261202.md`.

## The answer

JPL states no accuracy for where jup365 puts Jupiter's centre around
its system's balance point. Worked out from the masses in JPL's own
file, that place is good to tens of meters. Nothing a box prints
changes: Jupiter from the Sun keeps its row,
DE430_JUPITER_SATURN_POSITION_PLACE_KM (100 km), and the moons' four
figures from Jupiter are untouched.

## What was asked

Horizons serves "Jupiter from Sun" from jup365_merged
(`data/horizons_solutions.json`), and prints by a row whose source
describes DE430. Step 7 of Finding a body's evidence
(provenance-discipline 2.43) needs a source for the solution served, or
for an older one the served one is documented to be no worse than.
Jupiter from the Sun is two legs: the Sun to the balance point of
Jupiter and its moons, and the balance point to Jupiter's centre.

## What was read, and how

- READ DIRECTLY, from Tony's folder: `papers/JUP365 Satellite Ephemeris
  with Jupiter barycenter.txt`, all 1,325 lines searched for accuracy,
  uncertainty, error, sigma and km; its first file summary and lines
  194 to 275 read. Its first lines: the Jupiter barycenter (5), Sun,
  Earth-Moon barycenter and Earth are taken from DE440. Its table of
  the bodies on the file gives a GM for each of the eight moons, for
  Jupiter and for the System. It
  states no accuracy for any body. Its one error figure, a Chebyshev
  interpolation error of 16.00 meters (lines 126 and 193), is how
  closely the file's curves follow JPL's own integration.
- READ DIRECTLY, in the same file, lines 216 to 217, JPL's description
  of DE440: "The orbit of Jupiter has improved substantially", against
  DE430, by fitting Juno's range and VLBA data.
- READ THROUGH THE WEB TOOL, which answers questions about a page and
  does not hand over its text; each is the tool's report, not this
  session's own reading:
  - JPL's copy of Park et al. (2021), AJ 161:105,
    https://ssd.jpl.nasa.gov/doc/Park.2021.AJ.DE440.pdf, asked twice:
    it gives no figure in km for Jupiter's orbit and none against
    DE430; Section 5.1 gives residuals (Juno's ranges about 13 m rms;
    VLBA about 0.4 and 0.6 mas), which are how well the fit matches
    the data, not a stated accuracy; it names no satellite ephemeris.
  - JPL's list of satellite ephemeris files,
    https://ssd.jpl.nasa.gov/sats/ephem/files.html: reference 29, for
    JUP365, is R. A. Jacobson (2021), a personal communication to
    Horizons/NAIF. No accuracy on the page.
  - NAIF's comment file for the solution before,
    https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/satellites/a_old_versions/jup310.cmt:
    its four large moons' GMs (used below), and Jacobson's comment
    that jup310's fit was made more accurate for the vector from the
    balance point to Jupiter, at Juno Radio Science's request. No
    accuracy figure.
- JPL's Horizons, asked through the same tool, which returned the
  header and data lines as text (the agreement below, to a quarter of
  a meter, is the check that no digit was altered): Jupiter (599) from
  its barycenter (500@5), and Io, Europa, Ganymede and Callisto (501
  to 504) each from Jupiter (500@599), vectors, ecliptic of J2000, km,
  at 2026-12-02 and 2026-12-03, 00:00 TDB. Every answer names its
  source as jup365_merged.

## Leg 1: the Sun to the balance point

The file takes it from DE440. The row's source (Folkner et al. 2014)
puts Jupiter's orbit in DE430 at tens of kilometers. JPL's own words
for DE440 are that Jupiter's orbit improved substantially on DE430, and
JPL's page puts DE441 within one meter of DE440 (already on the rows'
header in `constants_new.py`). So the served leg is documented no worse
than the row's: the rule's second case. JPL prints no accuracy figure
for DE440's Jupiter, so the row is not made finer: no source, no
number.

## Leg 2: the balance point to Jupiter's centre, worked out

THE FORMULA. Jupiter's centre lies from the balance point at minus the
sum, over the moons, of (the moon's GM / the System's GM) times the
moon's position from Jupiter. The four inner moons are left out: the
largest, Amalthea, has a GM of 0.16 against Io's 5,960.

    Moon       GM, km3/s2 (the file)    share of the System    from Jupiter, Dec 2, km
    Io          5,959.915466180539       4.7035e-05               422,734
    Europa      3,202.712099607295       2.5275e-05               673,998
    Ganymede    9,887.832752719638       7.8033e-05             1,068,881
    Callisto    7,179.283402579837       5.6658e-05             1,886,157
    System    126,712,761.8414429        sum 2.0700e-04, 1 part in 4,831

THE CHECK, by reproducing what JPL serves:

    Date, 00:00 TDB    worked out, km    Horizons, 599 from 500@5, km    apart
    2026-12-02         50.5925           50.5923                         0.24 m
    2026-12-03         24.7754           24.7754                         0.27 m

Horizons' vector on Dec 2: 26.24327339953757, -43.24931645649859,
-0.6104581353543672 km. So the formula is the one JPL's file uses, and
Jupiter's centre is never far from the balance point: each moon's share
times its distance is 19.9, 17.0, 83.4 and 106.9 km, 227 km if all four
lined up.

WHAT COULD MOVE IT. The file gives no error for any mass or position,
so this is a bound by what it would take, not a three-sigma figure.
- The moons misplaced. Jupiter's centre moves by 1 part in 4,831 of the
  moons' error. All four off by 26.3 km the same way (the largest of
  the five offsets the build worked out from Morgado et al. (2022),
  L-558's note of Dec 1): 5.4 m. All four off by 100 km: 21 m. By
  1,000 km: 207 m. For one kilometer, all four would have to be 4,831
  km out in the same direction.
- The masses wrong. Between jup310 and jup365 JPL's own GMs for the
  four changed by 1.4, 8.7, 1.3 and 3.0 parts per million (Io, Europa,
  Ganymede, Callisto), which moves Jupiter's centre by 0.6 m with all
  four lined up. For one kilometer, all four masses would have to be
  wrong by 0.44 percent in the same sense.
- The file's curves: 16 meters, by its own figure.
The largest of the three is tens of meters: a ten-thousandth of the
row's 100 km, and under the whole kilometer that is the floor for
every box but a lander's or a sample taker's.

## What it means

- Jupiter from the Sun: the row stands for Jupiter's centre as served.
  Nothing printed changes, in the orrery or on the website.
- Each moon from Jupiter: Jupiter's own centre adds meters to a
  distance printed to four figures. Nothing changes.
- Jupiter's website session has nothing to build from this.

## Limits, by name

- The check is two dates, a day apart.
- The Park paper and the two JPL pages were read through the web tool
  (above). The quotation from JPL's DE440 description was read
  directly, in Tony's file.
- Jacobson (2021) is unpublished and was not read. Morgado's five
  offsets are taken as the build recorded them, not worked again.
- A lead, not read and not chased: a 2023 paper in Astronomy and
  Astrophysics compares another group's planetary solution (INPOP21)
  with DE440 for Jupiter, seen only in a search result. It is other
  researchers' work and would be class evidence, never JPL's.
- Saturn shares the row and is still to be read (sat441l), with its
  fold. Mars, Uranus, Neptune and Pluto from the Sun also remain.

## Owed

1. A note on L-564 (the ruled sources not yet stored): Jupiter read,
   five remain. This session's close writes it.
2. A small orrery build, when Tony names it (L-564's Gap: "its check
   shown failing"): the rows' header in `constants_new.py` drops
   Jupiter from "Still to be read", and Jupiter's row carries this
   bound, the formula and its check.
3. One question for Tony when that build is taken up, not before. His
   ruling of Dec 1, 18:36 said the bound is "stored as a worked-out
   figure the way Pluto's is". Pluto's is a row of its own because a
   box prints Pluto from its balance point. No box prints Jupiter from
   its balance point, so a new row would be a number nothing prints
   by. This session's lean: a note on the existing row. His to rule.

Finding written December 2, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
