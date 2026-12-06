<!-- Doc-Kind: hand | Finding, Dec 5 2026: how well JPL's sat441l places Saturn itself (Tony's ruling of Dec 1, 18:36; L-564's class row; read in Uranus's fold by Tony's word of Dec 5, 16:35, "Yes"). Both legs are documented: the barycenter is DE441's, and Saturn's centre from it is worked out from Jacobson (2022) and checked against Horizons to a centimetre. Saturn's row stands. No code. -->
# Finding: how well sat441l places Saturn itself (L-564), December 5, 2026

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

Type: CODE SESSION of L-558 (Uranus's fold, Part 2), Claude Opus 5.5;
no repository code changed. The method is the one of
`documentation/FINDING_L564_jupiter_itself_jup365_20261202.md`.
Companion: `documentation/FINDING_L564_uranus_itself_ura184_20261205.md`
and the fold's design record,
`documentation/DESIGN_L558_uranus_fold_20261205.md`.
The script and its output:
`documentation/worksheets/measure_L564_planet_from_barycenter_20261205.py`,
`..._saturn_20261205.json`.

## The answer

Saturn's row stands: DE430_JUPITER_SATURN_POSITION_PLACE_KM (100 km)
for Saturn from the Sun as Horizons serves it. Nothing a box prints
changes, in the orrery or on the website. Saturn's centre sits about
275 km from its system's barycenter, nearly all of it Titan's pull,
and that offset is known to a few meters.

## Why it was asked

Horizons serves "Saturn from Sun" from `sat441l`
(`data/horizons_solutions.json`) while its row's source describes
DE430. Step 7 of Finding a body's evidence (provenance-discipline
2.43) needs a source for the solution served, or for an older one the
served one is documented to be no worse than. Saturn from the Sun is
two legs: the Sun to Saturn's system barycenter, and the barycenter to
Saturn's centre. Saturn's design record and its review (Dec 3) named
the reading as owed; it was not put to Tony then, and Saturn's
website half went ahead without it.

## What was read, and how

- READ DIRECTLY: Jacobson (2022), AJ 164:199, Tony's copy
  `papers/Jacobson_2022_AJ_164_199.pdf`, its text pulled with Python's
  zlib (no PDF reader on this machine): Table 4, "Saturnian System
  GMs", the "Current" column, with its note: "GM sys includes the
  rings; quoted uncertainties are 3" [sigma; the symbol is lost in the
  extraction]. Table 13, "Satellite Orbit 1 [sigma] Uncertainties".
  Section 2: "JPL planetary ephemeris DE440 ... provides the positions
  of the perturbing planets and Sun."
- READ DIRECTLY: JPL's description of DE440, in Tony's
  `papers/JUP365 Satellite Ephemeris with Jupiter barycenter.txt`,
  lines 212 to 220: "The orbit of Saturn has been improved by radio
  range and VLBA data of the Cassini spacecraft, with improved
  estimation of the spacecraft orbit," against DE430.
- ASKED OF HORIZONS (the API, vectors, ecliptic of J2000, km, 00:00
  TDB, 2026-12-05 and 12-06): Saturn (699) from its barycenter
  (500@6); the nine classical moons (601 to 609) from Saturn (500@699);
  Saturn from the Sun (500@10); Saturn's barycenter (6) from the Sun.
  Every answer for 699 and the moons names `sat441l`; the barycenter
  asked alone names DE441.

## Leg 1: the Sun to the barycenter

The barycenter inside `sat441l` is Horizons' DE441 barycenter: Saturn
from the Sun, less Saturn from its barycenter, equals the barycenter
from the Sun to 0.000 km on both dates. JPL's own words say Saturn's
orbit in DE440 improved on DE430, and JPL's page puts DE441 within one
meter of DE440 (already on the rows' header in `constants_new.py`).
So the served leg is documented no worse than the row's: the rule's
second case, as for Jupiter. JPL prints no figure in km for DE440's
Saturn, so the row is not made finer: no source, no number.

## Leg 2: the barycenter to Saturn's centre, worked out

THE FORMULA, Jupiter's: Saturn's centre lies from the barycenter at
minus the sum, over the moons, of (the moon's GM / the system's GM)
times the moon's position from Saturn. The rings are centred on Saturn
and pull it nowhere; the small moons are left out.

    Moon        GM, km3/s2 (Table 4)    share of the system   from Saturn, Dec 5, km   pull, km
    Mimas          2.50349 +- 0.00042     6.598e-08                182,288                0.01
    Enceladus      7.21037 +- 0.00027     1.900e-07                237,238                0.05
    Tethys        41.21353 +- 0.00094     1.086e-06                294,666                0.32
    Dione         73.11607 +- 0.00016     1.927e-06                376,807                0.73
    Rhea         153.94175 +- 0.00123     4.057e-06                527,608                2.14
    Titan       8978.13710 +- 0.00074     2.366e-04              1,206,616              285.53
    Hyperion       0.37049 +- 0.00015     9.765e-09              1,529,049                0.01
    Iapetus      120.51511 +- 0.00727     3.176e-06              3,659,950               11.63
    Phoebe         0.55479 +- 0.00325     1.462e-08             10,748,621                0.16
    System  37,940,584.920 +- 0.178       sum 2.4716e-04, 1 part in 4,046

THE CHECK, by reproducing what JPL serves:

    Date, 00:00 TDB    worked out, km    Horizons, 699 from 500@6, km    apart
    2026-12-05         274.8131          274.8131                        0.01 m
    2026-12-06         278.1271          278.1271                        0.00 m

WHAT COULD MOVE IT, each at three sigma:
- The masses: Table 4's errors are three sigma already. All nine wrong
  in the same sense, all lined up: 1.7 m.
- The moons misplaced: Table 13 (one sigma) gives Titan's largest
  figure in 2033 as 1.8 km downtrack; at three sigma, 5.4 km, times
  Titan's share, 1.3 m. Iapetus's 24.2 km in 2033, tripled, 0.23 m;
  Rhea's 15.0 km, 0.18 m; the rest less.
Together a few meters: a ten-thousandth of the row's 100 km, and under
the whole kilometre that is the floor for every box but a lander's or a
sample taker's.

## What it means

- Saturn from the Sun: the row stands for Saturn's centre as served.
  Nothing printed changes.
- Each moon from Saturn: Saturn's own centre adds meters to a distance
  printed to four figures. Nothing changes.
- Saturn's website half, built, has nothing to rebuild.

## Limits, by name

- The check is two dates, a day apart.
- Table 4's sigma symbol and Table 13's are lost in the text pulled from
  the PDF; the words around them ("are 3", "Orbit 1") are read as three
  sigma and one sigma, the reading Saturn's stored rows already rest on.
- The small moons and the rings are left out of the formula; the
  centimetre agreement says nothing left out matters.

## Owed

1. A note on L-564 (the ruled sources not yet stored): Saturn read.
2. In Uranus's fold, Part 3 (Tony, Dec 5, 16:35: "Yes" to "Read Saturn and
   Uranus now, and put all three row notes (Jupiter, Saturn, Uranus)
   into Part 3"): the rows' header in `constants_new.py` drops Saturn
   from "Still to be read", and DE430_JUPITER_SATURN_POSITION_PLACE_KM
   carries a note with this bound, the formula and its check, beside
   Jupiter's of Dec 2.

Finding written December 5, 2026 with Anthropic's Claude Opus 5.5, in
Uranus's fold (L-558), no repository code.
