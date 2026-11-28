<!-- Doc-Kind: hand | Working record: Bennu's distance from the Sun today and how well it is known, from ESA's independent orbit and published covariance, carried forward 172 days by us (Tony's ruling, Nov 28, 2026, 16:09). With the inputs as read, the method, both results, the limits and the rough third route. -->
# Bennu from ESA's orbit: the working (November 28, 2026)

Tony Quintanilla, PE | Claude Opus 5.5, the design talk | November 28, 2026

Built on orrery b7c911678cffd042ef958018af2ac2739298e14f at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
gallery 2f3e772516af26ffd3d8c7b4632b33ab3dfe1668 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-11-28, about 12:27 Chicago. By 16:30 both
had moved by a night's commit only (orrery eb1f0604, gallery fe29932f).

Tony's local folders: orrery
C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
gallery
C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: WORKING RECORD (zero code in the build path). The script beside
it, `check_L560_bennu_esa_distance_20261128.py`, redoes every number
below with the standard library and prints its inputs. The ledger wins
on status: L-560 (a digit is earned), its note of Nov 28, 16:40.

## The ruling

Tony, 16:09: "Bennu takes ESA's figure: 11.5 km at three sigma for its
distance from the Sun today, a place of 10 km. Under my ruling of 13:07
it prints what that and the page's working-out earn." Recorded as an
INDEPENDENT source, not JPL's. The page never calls it JPL's accuracy.

## Why not JPL's own

- Horizons serves Bennu as a special pre-computed trajectory, "See
  Farnocchia et al. 2021", and says "Statistical uncertainties not
  available for object". JPL's database (SBDB) holds the same solution,
  orbit 118 of 2021-01-07, with 1-sigma figures for its epoch of
  1 January 2011 and none for today.
- Farnocchia et al. 2021 (Icarus 369, 114594; read through the web tool
  from the co-author's copy at astro.troja.mff.cuni.cz) gives position
  uncertainties only "for the time frame of the OSIRIS-REx mission"
  (Dec 2018 to Oct 2020, from Earth), and 3,769 km on the 2135 encounter
  plane. Nothing for today. Its Table 2 does not list the semi-major
  axis.
- Pisa's NEODyS answered with a bot-protection page; not read.

## The source: ESA's NEO Coordination Centre

- Page: https://neo.ssa.esa.int/search-for-asteroids?tab=summary&des=101955
  (the Summary tab), read through the web tool on Nov 28, about 15:58
  Chicago. The covariance is printed on the page itself, under
  "Covariance Matrix"; no separate file link is given. ESA's automated
  access offers the same as OEF files,
  `https://neo.ssa.esa.int/PSDB-portlet/download?file=101955.eq1` and
  `.ke1` ("1" = an epoch near the current date); not fetched.
- Orbit computed 2026-07-30 09:40 UTC; elements at epoch MJD 61200.0
  (JD 2461200.5, 9 June 2026); no time scale stated on the page.
- Data: optical 1999-09-11 to 2025-04-28, 603 observations (10
  discarded); radar 1999-09-21 to 2011-09-29, 29 observations; arc 9,361
  days; normalized RMS 0.417466. Ground-based: no spacecraft tracking.
- Elements, 1-sigma: a 1.125951 au (2.093E-10); e 0.203682 (2.027E-8);
  i 6.0330 deg (2.574E-6); node 1.9666 deg (3.600E-6); peri 66.4106 deg
  (5.278E-6); M 72.45176 deg (2.943E-6); A2 -46.04765 (0.24055), in
  1e-15 au/d^2.
- Covariance, as printed (order a, e, i, node, peri, M, A2; units as
  the elements above, which the square roots of the diagonal reproduce):

  a     4.38261E-20  2.37778E-18 -3.71787E-16 -4.59870E-17  7.22601E-16 -4.89847E-16  4.49765E-11
  e     2.37778E-18  4.10778E-16 -5.10313E-14  3.59463E-14  6.66579E-14 -5.46552E-14  6.50608E-10
  i    -3.71787E-16 -5.10313E-14  6.62507E-12 -4.09023E-12 -8.79665E-12  7.16061E-12 -1.89127E-7
  node -4.59870E-17  3.59463E-14 -4.09023E-12  1.29626E-11 -7.09737E-12 -1.62013E-12 -3.03905E-7
  peri  7.22601E-16  6.66579E-14 -8.79665E-12 -7.09737E-12  2.78604E-11 -1.30504E-11  5.84001E-7
  M    -4.89847E-16 -5.46552E-14  7.16061E-12 -1.62013E-12 -1.30504E-11  8.66056E-12 -3.25784E-7
  A2    4.49765E-11  6.50608E-10 -1.89127E-7  -3.03905E-7   5.84001E-7  -3.25784E-7   5.78666E-2

## The method

- Carried from ESA's epoch to JD 2461372.959, 172.5 days, as a
  two-body orbit around the Sun (Gaussian constant 0.01720209895).
- The distance from the Sun r = a(1 - e cos E) depends on a, e and M
  only; i, node and peri do not change it.
- Its partial derivatives in a, e and M taken numerically; then
  sigma_r = sqrt(J C J^T) with the a-e-M block of ESA's covariance, so
  the correlations are kept. The same for the true anomaly, times r, for
  the error along the orbit.
- A2 (the push of Bennu's own warmth, the Yarkovsky effect) left out:
  over 172 days its uncertainty moves Bennu about a metre along the
  orbit ((3/4) n adot t^2, adot = 2 A2 / (r^2 n)).

## The results

- Distance from the Sun: 3.8 km at one sigma, 11.5 km at three sigma.
  By the Report test, a place of 10 km.
- Along the orbit: 10.15 km at one sigma, 30.45 km at three sigma.
  The box prints a distance, so this one is not used.

## Limits

- AN UPPER FIGURE. ESA's orbit is ground-based. JPL's, with the
  spacecraft's tracking, is much tighter (JPL's eccentricity is known
  about 300 times better), and JPL's is the orbit the page draws.
- THE MARGIN IS THIN. 11.5 km sits just above the 10 km place; a little
  growth moves it to the next.
- THE READING IS DATED. The error grows with the days since ESA's epoch
  until ESA fits the orbit again; this is the figure for Nov 28, 2026.
- NOT CHECKED: whether ESA's orbit and JPL's agree to within 11.5 km
  today. One observation for whoever checks it: the two-body
  carry-forward of ESA's rounded printed elements lands at 198,430,909
  km, while the served distance at the cache's minute is 198,512,708 km,
  82,000 km apart. The planets, left out of the carry-forward, or a
  matter of epoch or time scale may explain it; it is not evidence
  either way until checked.
- The carry-forward is ours, not ESA's: ESA's ephemeris service gives
  only sky-plane uncertainties, from Earth, with no range uncertainty
  and no heliocentric ephemeris.

## The third route: rough agreement only

- JPL's database, orbit 118: sigma a = 1.9673E-10 au, 29 m, at the epoch
  of 1 January 2011, 15.9 years ago.
- Along the orbit: r x [(3/2)(sigma_a / a) n t + sigma_M0] = 4.51 km at
  one sigma, 13.5 km at three sigma.
- The distance from the Sun, the error bars added by size
  (|dr/da| sigma_a + |dr/de| sigma_e + |dr/dM| sigma_M0): 0.34 km at one
  sigma, about 1 km at three sigma.
- WHAT IT LEAVES OUT: the correlations (JPL's covariance is not used;
  adding the bars is an upper bound only in a straight-line
  approximation); the planets over 16 years (the two-body orbit lands
  600,000 km from the served position, so the figures are good only to
  their order); the uncertainty of the Yarkovsky drift (about 0.2 km
  along the orbit); formal against real errors (the paper says its
  formal errors may not catch every source).
- It agrees with ESA's route in kind: both put the error well below the
  page's own drift for Bennu, about 6 km a day by the night's measure.
  It is not a source.

## What the box prints

Under the ruling of 13:07, what ESA's figure and the page's working-out
earn, not four figures. Not designed here: the style, the box's words
and the panel's line wait on the points of
`DESIGN_L560_four_figures_as_fallback_20261128.md`.

Written November 2026 with Anthropic's Claude Opus 5.5.
