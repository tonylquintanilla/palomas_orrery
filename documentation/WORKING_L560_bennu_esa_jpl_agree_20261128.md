<!-- Doc-Kind: hand | Working record: whether ESA's orbit and JPL's agree for Bennu's distance from the Sun today, the check owed before the rule's build relies on ESA's figure (L-560). With the inputs, the method, the result, what the earlier 82,000 km gap was, and the limits. -->
# Bennu: do ESA's orbit and JPL's agree today? (November 28, 2026)

Tony Quintanilla, PE | Claude Opus 5.5, the design talk on the six points | November 28, 2026

Built on orrery be1f9fcaabad03dc93c58efb2793448e7463d5e8 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
gallery fe29932ff30bf0098bd5269a99cf6c3d94cdc0b6 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-11-28, 17:18 Chicago, and equal to Tony's
folders (his orrery `.git/refs/heads/main`, read the same hour).

Tony's local folders: orrery
C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
gallery
C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: WORKING RECORD (zero code in the build path). The script beside
it, `check_L560_bennu_esa_jpl_agree_20261128.py`, redoes every number
below with the standard library and prints them. Companion to
`WORKING_L560_bennu_esa_20261128.md` (ESA's figure, 11.5 km at three
sigma, Tony's ruling of 16:09). The ledger wins on status: L-560 (a
digit is earned), its note of Nov 28, 19:10.

## The answer

YES, JUST. Carried by the same method from the same date, ESA's orbit
puts Bennu 11.0 km farther from the Sun than JPL's at the cache's minute
(JD 2461372.500694, Nov 28, 00:01 TDB), inside the 11.5 km of the
ruling. Both 11.0 and 11.5 km give a place of 10 km by the Report test;
the place moves to 100 km only past 15.8 km. The ruling of 16:09 stands.

## Inputs, read 2026-11-28, about 18:30 Chicago, through the web tool

- ESA: `https://neo.ssa.esa.int/PSDB-portlet/download?file=101955.eq1`,
  OEF2.0, ECLM J2000, epoch MJD 61200.0 TDT. Its six equinoctial
  elements, as printed: 1.1259507302149667E+00, 1.8934899141848965E-01,
  7.5055956417364567E-02, 0.001808347052741, 0.052665162746330,
  140.828902365193. Turned into ordinary elements they reproduce the
  rounded figures on ESA's Summary page (e 0.203682, i 6.0330, node
  1.9666, peri 66.4106, M 72.45176): the file and the page are the
  same orbit.
- JPL: the Horizons API, Bennu, "soln ref.= JPL#118", "{source:
  ORX_merged_DE424}", centre 500@10 (the Sun's body centre), "Ecliptic
  of J2000.0"; vectors at JD 2461200.5 TDB, and at the cache's minute
  (198,512,708.3 km from the Sun, the served distance).

## The method and the result

- At ESA's epoch: distance from the Sun, ESA minus JPL, -3.65 km; whole
  position 38.8 km apart (mostly along the orbit).
- Both carried 172.000694 days as two-body orbits around the Sun, the
  same way; the difference is what is read: +11.00 km.
- Leaving the planets out moves each orbit by about 11,000 km (JPL's
  two-body against Horizons' own answer: 10,991.8 km). They move both
  orbits nearly alike, so they change the difference far less than a
  kilometre: OUR REASONING, NOT MEASURED.

## What the 82,000 km was

The method's, not a disagreement. The earlier record's carry-forward
was to JD 2461372.959, 11 hours after the served minute; Bennu is
falling toward the Sun at about 2.3 km/s, about 93,000 km in that time;
the planets, left out, add 11,000 km back. ESA two-body at JD
2461372.959: 198,430,879 km, the earlier record's figure to the
kilometre's order.

## The route Tony suggested, and why it cannot settle this

ESA's ephemeris service prints the distance from Earth to 0.001 au
(about 150,000 km). Its sky position, against Horizons' (astrometric,
extra precision) for 2026-11-28 00:00 UTC, differs by about 0.026
arcsec, about 43 km across the line of sight at 2.25 au: a different
direction from the one the box prints (seen from Bennu, the Sun and
Earth are 11.6 degrees apart, ESA's phase angle, so the line of sight
lies nearly along its distance from the Sun, and the sky position says
little about that distance).

## Limits

- 11.0 km is about three times ESA's own one-sigma figure (3.8 km).
  ESA's semi-major axis differs from JPL's by 0.55 km, about 18 of ESA's
  stated one-sigma (31 m): ESA's formal figures look optimistic, and
  JPL's orbit, with the spacecraft's tracking, is the better one. So the
  11 km is mostly ESA's own error, and 11.5 km stays an upper figure
  for JPL's position.
- Dated: the difference grew from 10.4 km (150 days) to 11.1 km (190
  days) and is read for Nov 28.
- Under step 4 of the proposed rule (a shown comparison that differs by
  more takes the next coarser place), this comparison is ours, not the
  authors', and it does not differ by more than the figure used.

Written November 2026 with Anthropic's Claude Opus 5.5.
