<!-- Doc-Kind: hand | Finding, Dec 5 2026: how well JPL's ura184_merged places Uranus itself (Tony's ruling of Dec 1, 18:36; L-564's class row; decision 7 of Uranus's fold, read by Tony's word of Dec 5, 16:35, "Yes"). The served Uranus rides on DE442's barycenter, not DE441's: 1,232 km apart today. Jacobson & Park (2025) describe DE442's Uranus; read by eye, it gives the row's own place. Uranus's row stands. No code. -->
# Finding: how well ura184_merged places Uranus itself (L-564), December 5, 2026

Built on orrery 364dda5a5ba5168033e86ca746d3e96f0bbddefb at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 68aa8f6b3260f3b8f1b376db438d223aa4f7ec45 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-05 (local equal to GitHub, nothing
waiting).

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: CODE SESSION of L-558 (Uranus's fold, Part 2, decision 7), Claude
Opus 5.5; no repository code changed. The method is the one of
`documentation/FINDING_L564_jupiter_itself_jup365_20261202.md`.
Companion: `documentation/FINDING_L564_saturn_itself_sat441l_20261205.md`;
the fold's design record,
`documentation/DESIGN_L558_uranus_fold_20261205.md`. The script and
its output:
`documentation/worksheets/measure_L564_planet_from_barycenter_20261205.py`,
`..._uranus_20261205.json`.

## The answer

Uranus's row stands: DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM
(10,000 km) for Uranus from the Sun as Horizons serves it. Nothing a
box prints changes. Two things are new:
- THE SERVED URANUS IS DE442'S, NOT DE441'S. The barycenter inside
  `ura184_merged` is 1,232 km from the Uranus barycenter Horizons gives
  when asked for it alone (DE441). NAIF's comments name DE442 for it,
  and Jacobson and Park (2025) built DE442 with this solution.
- A SOURCE NOW DESCRIBES THE SOLUTION SERVED: Jacobson and Park's
  Figure 4 gives DE442's formal uncertainty for Uranus, and the authors
  ask for it to be tripled. Read by eye, it gives 10,000 km by the
  Report test: the row's own place.
Uranus's centre sits about 35 km from its system's barycenter, and
that offset is known to about a kilometre at worst.

## Why it was asked

Horizons serves "Uranus from Sun" from `ura184_merged`
(`data/horizons_solutions.json`) while its row's source describes
DE430 (Folkner et al. 2014, "several thousand kilometers"). Step 7 of
Finding a body's evidence (provenance-discipline 2.43) needs a source
for the solution served, or for an older one the served one is
documented to be no worse than. The brief's decision 7; Tony, Dec 5:
"Yes" to reading it in this fold.

## What was read, and how

- READ DIRECTLY: Jacobson and Park (2025), AJ 169:65,
  https://doi.org/10.3847/1538-3881/ad99d1, the journal's HTML page
  (this session's scratch copy): the abstract, "Our new orbit for
  Uranus is an update of that in ephemeris DE440 incorporating the
  occultation data and Gaia astrometry"; Section 1, "we also updated
  planetary ephemeris DE440"; Section 5, "The planet ephemeris
  designation is DE442 and that of the satellite ephemeris is URA182";
  Table 2, "Uranus Gravity Parameters", "Current" column, "formal 1
  sigma"; Table 7, "Satellite Orbit Uncertainties for the Period
  2025-2075"; Section 3.4's paragraph on Uranus's orbit (quoted
  below); Figure 4, "Uranus orbit formal uncertainties", the journal's
  high-resolution image, read by eye.
- READ DIRECTLY: NAIF's comment files for `ura184_part-1`, `-2` and
  `-3` (https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/satellites/),
  each opening "with Uranus barycenter (7), Sun (10), Earth Moon
  barycenter (3), and Earth (399) from DE442", and each merge log
  taking bodies 7, 10, 3 and 399 from `de442.bsp`.
- ASKED OF HORIZONS (the API, vectors, ecliptic of J2000, km, 00:00
  TDB, 2026-12-05 and 12-06): Uranus (799) from its barycenter
  (500@7); Ariel, Umbriel, Titania, Oberon, Miranda and Puck (701 to
  705, 715) from Uranus (500@799); Uranus from the Sun (500@10);
  Uranus's barycenter (7) from the Sun; Uranus from Earth (500@399),
  for the distance. Every answer for 799 and the moons names
  `ura184_merged`; the barycenter asked alone names DE441.

## Leg 1: the Sun to the barycenter

WHICH BARYCENTER IS SERVED. Uranus from the Sun, less Uranus from its
barycenter, gives the barycenter `ura184_merged` carries. It differs
from Horizons' own Uranus barycenter (DE441):

    Date, 00:00 TDB    carried minus DE441's (x, y, z), km      apart
    2026-12-05         -1105.038, -543.673, +42.007            1,232.256 km
    2026-12-06         -1105.270, -543.830, +42.015            1,232.533 km

So the served Uranus is DE442's, as NAIF's comments say. (Saturn's
`sat441l`, asked the same way, carries DE441's barycenter to 0.000 km.)

WHAT THE SOURCE SAYS OF DE442'S URANUS. Section 3.4: "Figure 4 shows
the formal uncertainty in the geocentric position (R.A., decl., and
range) of Uranus; this uncertainty is optimistic ... Therefore, we
recommend adopting a realistic uncertainty equal to triple the formal
uncertainty."

FIGURE 4, READ BY EYE at December 2026 (the curves carry a yearly
ripple; the middle of the ripple read):

    Component     formal 1 sigma    in km at 18.457 au     tripled (realistic 1 sigma)
    R.A.          about 27 mas      about 360 km           about 1,080 km
    Decl.         about 7 mas       about 94 km            about 280 km
    Range         about 260 km      about 260 km           about 780 km

(Uranus was 18.457 au from Earth on Dec 5, Horizons; one milliarcsecond
there is 13.39 km.) The realistic one-sigma position: about 1,370 km.
At three sigma (step 2), about 4,100 km; its largest component alone,
about 3,250 km. The Report test gives 10,000 km for any three-sigma
figure from 1,581 to 15,811 km, so the eye's reading would have to be
off by a factor of 2.6 one way or 3.9 the other to move the place.

FITTING THE DISTANCE PRINTED (step 3). Figure 4 is geocentric; the box
prints Uranus from the Sun. Earth's own place is known to meters, so
the geocentric error is Uranus's own; the Sun-Uranus and Earth-Uranus
lines are three degrees apart at most. Read as fitting.

A COMPARISON, SHOWN (step 4 needs one that differs by more): DE441's and
DE442's Uranus are 1,232 km apart today, about one realistic sigma.
It does not differ by more than the three-sigma figure, so the place
is not made coarser.

## Leg 2: the barycenter to Uranus's centre, worked out

THE FORMULA, Jupiter's. The small inner moons are left out (no GM in
Table 2 but Puck's).

    Moon       GM, km3/s2 (Table 2)    share of the system   from Uranus, Dec 5, km   pull, km
    Ariel        83.43 +- 0.56          1.440e-05               190,860              2.75
    Umbriel      85.40 +- 0.68          1.474e-05               266,818              3.93
    Titania     222.80 +- 1.45          3.845e-05               436,331             16.78
    Oberon      214.21 +- 2.14          3.697e-05               583,127             21.56
    Miranda       4.11 +- 0.11          7.093e-07               129,975              0.09
    Puck        0.1275 +- 0.0425        2.200e-08                85,230              0.00
    System  5,794,560.69 +- 2.18        sum 1.0528e-04, 1 part in 9,498

THE CHECK, by reproducing what JPL serves:

    Date, 00:00 TDB    worked out, km    Horizons, 799 from 500@7, km    apart
    2026-12-05         38.3373           38.3359                         1.53 m
    2026-12-06         31.9502           31.9531                         3.07 m

(A few meters apart where Jupiter's and Saturn's agreed to centimetres:
the small inner moons left out, read as the reason, not shown.)

WHAT COULD MOVE IT, each at three sigma:
- The masses: Table 2's are formal one sigma. All six wrong in the
  same sense by three sigma, all lined up: 1.13 km.
- The moons misplaced: Table 7 states no sigma (its figures are
  "larger than the formal ones"); its largest downtrack figures (Ariel
  600, Miranda 800, the other three 200 km) times the shares, all lined
  up: 27 m; tripled, 82 m.
About a kilometre at the very worst: a ten-thousandth of the row's
10,000 km.

## What it means

- Uranus from the Sun: the row stands, and for Uranus a source now
  describes the solution served (step 7's first case), by eye. Nothing
  printed changes, in the orrery or on the website.
- Each moon from Uranus: Uranus's own centre adds about a kilometre at
  worst to a distance printed to four figures. Nothing changes.
- RECORDED AS A CLASS, not chased (The Braid): a planet's barycenter
  asked of Horizons alone comes from DE441, while a moon file may carry
  another planetary solution's barycenter. For Uranus the two are
  1,232 km apart today. Anything that draws Uranus's barycenter (7)
  beside Uranus (799) or its moons would show that gap as a jump. No
  such drawing was looked for. Neptune's `nep098_merged` was not asked.

## Limits, by name

- Figure 4 is read by eye (step 6), from the journal's image, at one
  date; the paper prints no table of it.
- The check is two dates, a day apart.
- Table 7's figures carry no stated sigma.
- Neptune and Pluto share the row and are not read here; Mars, with
  its own fold.

## Owed

1. A note on L-564 (the ruled sources not yet stored): Uranus read;
   Mars, Neptune and Pluto from the Sun remain.
2. Uranus's fold, Part 3 (Tony, Dec 5, 16:35: "Yes" to the three row notes in
   Part 3): the rows' header in `constants_new.py` drops Uranus from
   "Still to be read", and DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM
   carries a note for Uranus as served: DE442's barycenter, Jacobson
   and Park's Figure 4 by eye, tripled, at three sigma, the same place;
   the barycenter-to-centre bound, the formula and its check.

Finding written December 5, 2026 with Anthropic's Claude Opus 5.5, in
Uranus's fold (L-558), no repository code.
