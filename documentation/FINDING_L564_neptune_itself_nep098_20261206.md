<!-- Doc-Kind: hand | Finding, Dec 6 2026: how well JPL's nep098_merged places Neptune itself (L-564; decision 8 of Neptune's fold, read by Tony's word of Dec 6, "A"). The served Neptune rides on DE442's barycenter, not DE441's: 352 km apart today. Neptune's centre sits 74 km from its barycenter, reproduced to about a metre. No source read here describes DE442's Neptune, so Neptune stays on the rows' "Still to be read". The row stands. No code. -->
# Finding: how well nep098_merged places Neptune itself (L-564), December 6, 2026

Built on orrery d527eb489ccd8621ef5e63ccaaada8777bf57bda at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 2f82c0d6650164942b0c5d811b2ae0cbe646ec05 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), read 2026-12-06, Tony's folders equal to them (the only edit
waiting, his run record copy). The measure ran at e30cc972; d527eb48
after it is a night's commit of data/nightly_run_record.json alone.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: CODE SESSION of L-558 (Neptune's fold, Part 2, decision 8), Claude
Opus 5.5; no repository code changed. The method is Uranus's,
`documentation/FINDING_L564_uranus_itself_ura184_20261205.md`. The
script, its input and its output:
`documentation/worksheets/measure_L564_planet_from_barycenter_20261206.py`
(the Dec 5 worksheet with Neptune added, filed new; the Dec 5 file is
left as it was run), `..._neptune_gm_20261206.json`,
`..._neptune_20261206.json`; leg 1's,
`documentation/worksheets/measure_L564_barycenter_first_leg_20261206.py`
(the Dec 5 worksheet with its two dates moved a day) and
`..._neptune_20261206.json`.

## The answer

Neptune's row stands: DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM
(10,000 km) for Neptune from the Sun as Horizons serves it. Nothing a
box prints changes. Three things are new:
- THE SERVED NEPTUNE IS DE442'S, NOT DE441'S. The barycenter inside
  `nep098_merged` is 352 km from the Neptune barycenter Horizons gives
  when asked for it alone (DE441). NAIF's comments name DE442 for it.
- NEPTUNE'S CENTRE SITS 74 KM FROM ITS BARYCENTER, nearly all of it
  Triton's pull, and the formula reproduces what JPL serves to about a
  metre.
- NO SOURCE READ HERE DESCRIBES DE442'S NEPTUNE. Uranus had Jacobson and
  Park's Figure 4; Neptune has none yet, so it stays on the rows'
  "Still to be read" (step 7 of Finding a body's evidence,
  provenance-discipline).

## What was read, and how

- READ DIRECTLY: NAIF's comment file `nep098_part-2.cmt`
  (https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/satellites/),
  read in Part 1: its opening, "Sun (10), Earth Moon barycenter (3), and
  Earth (399) from DE442"; the merge log's SOURCE_SPK_KERNEL lines,
  `de442.bsp`; "Planetary Ephemeris Number: DE-0442/LE-0442"; "Bodies on
  the File", each body's GM (km3/s2) and the system's; and its
  description of DE442: "created in May 2024 with the primary purpose of
  updating the ephemeris of the Uranus barycenter", "essentially an
  update of the planetary ephemeris DE440, incorporating Uranus
  occultation data as well as additional Mars orbiter ranging data and
  Juno ranging data spanning an additional four years".
- ASKED OF HORIZONS (the API, vectors, ecliptic of J2000, km, 00:00
  TDB, 2026-12-06 and 12-07): Neptune (899) from its barycenter (500@8);
  Triton, Naiad, Thalassa, Despina, Galatea, Larissa and Proteus (801,
  803 to 808) from Neptune (500@899); for leg 1, Neptune and its
  barycenter from the Sun. Every answer for 899 and the moons names
  `nep098_merged`; the barycenter asked alone names DE441.

## Leg 1: the Sun to the barycenter

Neptune from the Sun, less Neptune from its barycenter, gives the
barycenter `nep098_merged` carries. It differs from Horizons' own
Neptune barycenter (DE441) by 352.153 km on Dec 6 and 352.203 km on Dec
7. So the served Neptune is DE442's, as NAIF's comments say. (Uranus's
gap, the same way: 1,232.533 km on Dec 6, re-measured in Part 1.)

WHAT A SOURCE SAYS OF DE442'S NEPTUNE: nothing read here. NAIF's
description names Uranus, Mars and Juno data, and no Neptune data. That
DE442's Neptune is therefore DE440's, and no worse than it, is a reading
of that description, not a statement in it. The 352 km gap is below the
range the Report test sends to 10,000 km (1,581 to 15,811 km at three
sigma), so it cannot make the place coarser.

## Leg 2: the barycenter to Neptune's centre, worked out

THE FORMULA, Jupiter's and Uranus's. The masses are the file's own; it
prints no uncertainty for them. Nereid and Hippocamp carry GM 0 there
and are left out.

    Moon       GM, km3/s2 (NEP098)    share of the system   from Neptune, Dec 6, km   pull, km
    Triton     1428.495462910464      2.0895e-04              354,803                 74.14
    Naiad         0.008530281          1.2477e-09               48,223                  0.00
    Thalassa      0.023588732          3.4504e-09               50,065                  0.00
    Despina       0.116731840          1.7075e-08               52,543                  0.00
    Galatea       0.189898504          2.7777e-08               61,948                  0.00
    Larissa       0.254843741          3.7277e-08               73,632                  0.00
    Proteus       2.583422379          3.7788e-07              117,627                  0.04
    System  6,836,531.640925204        sum 2.0942e-04

THE CHECK, by reproducing what JPL serves:

    Date, 00:00 TDB    worked out, km    Horizons, 899 from 500@8, km    apart
    2026-12-06         74.1073           74.1073                         0.00 m
    2026-12-07         74.1133           74.1131                         1.13 m

WHAT COULD MOVE IT: the file prints no uncertainty for Triton's mass,
and none was read elsewhere. As an illustration only, not a bound: a
one per cent error in Triton's share would move the centre by 0.74 km,
against the row's 10,000 km.

## What it means

- Neptune from the Sun: the row stands; nothing printed changes, in the
  orrery or on the website. Neptune stays on "Still to be read" until a
  source describes DE442's Neptune, or documents it no worse than one
  that is described.
- Each moon from Neptune: Neptune's own centre adds well under a
  kilometre to a distance printed to four figures. Nothing changes.
- THE CLASS Uranus's finding recorded (a moon file carrying another
  planetary solution's barycenter than Horizons gives alone) now has its
  Neptune figure: 352 km today. Still not chased (The Braid).

## Limits, by name

- No source for DE442's Neptune was read. The DE440 paper (Park et al.
  2021, AJ 161:105, doi 10.3847/1538-3881/abd414, which NAIF's notes
  cite) was not opened, and is not in papers/.
- The masses carry no stated uncertainty.
- The check is two dates, a day apart.

## Owed

1. A note on L-564 (the ruled sources not yet stored): Neptune's two
   legs read; its source for DE442 still owed; Mars and Pluto from the
   Sun remain.
2. Neptune's fold, Part 3: DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM
   carries a note for Neptune as served (DE442's barycenter, 352 km
   from DE441's; the barycenter-to-centre offset, its formula and
   check). Neptune stays on the header's "Still to be read".

Finding written December 6, 2026 with Anthropic's Claude Opus 5.5, in
Neptune's fold (L-558), no repository code.
