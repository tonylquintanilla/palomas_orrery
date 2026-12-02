<!-- Doc-Kind: hand | The slip table of Dec 2 2026 (L-567, several orbits a day; L-557, the page's own miss): every body the website serves an orbit, its miss one and two days on, whether it passes 2.4 degrees, and the spacing the night would give it, from one dry run of the website's builder against real JPL. Measured; for Tony's look at Part 1's stop. -->
# The slip table: how far the page draws each body from JPL's place (L-567, L-557), December 2, 2026

Built on orrery 6bc25b19b71ab569f2c95bff7d54637e14b39e24 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 4483992a3404d1fb05327767e79004257d95d6b6 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read 2026-12-02 at the session's start, with this build's
unpushed edits in Tony's two folders (Part 1 of
`documentation/COORD_L558_jupiter_website_build_brief_20261202.md`).

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: BUILD REPORT, Claude Code session (Claude Opus 5.5), Part 1, item 4.

## The answer

Four bodies of the 78 served an orbit pass 2.4 degrees in two days, all
four of Jupiter's inner moons, and the night would give each several
orbits a day:

- Metis: 34.6 degrees off two days on with one orbit; served 13 orbits,
  every 6 hours; worst slip then 1.74 degrees.
- Adrastea: 33.6 degrees; 13 orbits every 6 hours; worst 1.66 degrees.
- Amalthea: 10.0 degrees; 7 orbits every 12 hours; worst 1.25 degrees.
- Thebe: 5.1 degrees; 7 orbits every 12 hours; worst 0.45 degrees.

No body reached the one-hour ceiling. Every other body stays under the
limit with one orbit a night; the largest of them is Phobos, 1.86
degrees two days on (the brief's forecast for it was 1.7 on a middle
night, about 2.1 on its worst). Io is 0.44 degrees (3,254 km).

## How it was made

One dry run of `tools/gallery_cache_builder.py --dry-run` (nightly
mode, every body) against real JPL on Tony's computer, 2026-12-02 at
20:43 UTC, on a COPY of the served cache in the session's scratch
folder (`--output-dir`), so Tony's served cache was never written. It
validated: the pre-swap checks passed, the new #M check among them.
The figures are the served index's `miss` and `osculating_series`
blocks; the bytes each adds are the index's size with and without that
body's two blocks.

A first dry run, an hour earlier, stopped with 38 bodies held: JPL
answers a list of moments in time order, and the first version read
the rows by their place. Fixed (`_fetch_check_vectors` matches each row
by its date), and the offline suite's stand-in JPL now answers in time
order too, so that fault fails there.

The night's cost, from that run: 403 questions asked of JPL in all, of
which 8 are the several-orbits questions (2 a body, for 4 bodies); the
miss itself asked none, riding in the accuracy test's own question. The
several-orbits work took 3.6 seconds of the run's 176. The served index
is 629,948 bytes, against 475,980 this morning (which lacks the seven
new moons); of the difference, the `miss` blocks and the four orbit
lists add about 124,500 bytes (each `miss` block about 1,230 bytes, 78
of them; each list of 13 about 8,900 more, of 7 about 4,900). Last
night's cache builder step, on GitHub's computer, took 164.6 seconds; a
different computer, so the two times are not a measure of this build.

## The table

Every body served an orbit (78), in the website's list order. Angles
are degrees of the body's own orbit, seen from its centre; the
distance figure is the miss in distance from the centre. "Spacing
served" and "worst slip" are the several-orbits answer, measured at
every 15-minute position over the 72 hours against the nearest served
orbit.

| Body | Centre | Orbit size, km | One day on: position, km and degrees; distance, km | Two days on: the same | The worse of the two days | Over 2.4 degrees? | Spacing served | Worst slip at that spacing | Served bytes it adds |
|---|---|---|---|---|---|---|---|---|---|
| Earth | sun | 149,611,647 | 125 km, 4.73e-05 deg; 27 km | 493 km, 0.000184 deg; 136 km | 493 km, 0.000184 deg; 136 km | no | -- | -- | 1,240 |
| Jupiter | sun | 778,276,574 | 71 km, 2.08e-06 deg; 65 km | 83 km, 4.71e-06 deg; 52 km | 83 km, 4.71e-06 deg; 65 km | no | -- | -- | 1,236 |
| Saturn | sun | 1,426,285,363 | 28 km, 4.37e-07 deg; 26 km | 103 km, 1.13e-06 deg; 100 km | 103 km, 1.13e-06 deg; 100 km | no | -- | -- | 1,244 |
| Mercury | sun | 57,908,955 | 0 km, 7.86e-09 deg; 0 km | 0 km, 2.43e-08 deg; 0 km | 0 km, 2.43e-08 deg; 0 km | no | -- | -- | 1,257 |
| Venus | sun | 108,209,107 | 0 km, 7.47e-08 deg; 0 km | 1 km, 2.97e-07 deg; 1 km | 1 km, 2.97e-07 deg; 1 km | no | -- | -- | 1,248 |
| Mars | sun | 227,952,886 | 1 km, 1.11e-07 deg; 0 km | 2 km, 4.38e-07 deg; 1 km | 2 km, 4.38e-07 deg; 1 km | no | -- | -- | 1,238 |
| Uranus | sun | 2,881,313,772 | 8 km, 1.66e-07 deg; 1 km | 26 km, 5.17e-07 deg; 2 km | 26 km, 5.17e-07 deg; 2 km | no | -- | -- | 1,244 |
| Neptune | sun | 4,495,508,865 | 40 km, 3.99e-07 deg; 26 km | 147 km, 1.73e-06 deg; 59 km | 147 km, 1.73e-06 deg; 59 km | no | -- | -- | 1,243 |
| Moon | earth | 380,090 | 64 km, 0.00687 deg; 44 km | 267 km, 0.0354 deg; 114 km | 267 km, 0.0354 deg; 114 km | no | -- | -- | 1,232 |
| Phobos | mars | 9,379 | 152 km, 0.929 deg; 0 km | 307 km, 1.86 deg; 2 km | 307 km, 1.86 deg; 2 km | no | -- | -- | 1,226 |
| Deimos | mars | 23,458 | 11 km, 0.0272 deg; 1 km | 14 km, 0.0325 deg; 3 km | 14 km, 0.0325 deg; 3 km | no | -- | -- | 1,240 |
| Metis | jupiter | 128,878 | 36,514 km, 16.3 deg; 1,413 km | 76,620 km, 34.6 deg; 1,201 km | 76,620 km, 34.6 deg; 1,413 km | YES | 6 h, 13 orbits | 1.74 deg, 4,255 km; distance 1,689 km | 10,149 |
| Adrastea | jupiter | 129,873 | 35,601 km, 15.8 deg; 1,214 km | 74,915 km, 33.6 deg; 1,586 km | 74,915 km, 33.6 deg; 1,586 km | YES | 6 h, 13 orbits | 1.66 deg, 4,117 km; distance 1,662 km | 10,148 |
| Amalthea | jupiter | 181,995 | 15,821 km, 5.01 deg; 14 km | 31,622 km, 10 deg; 21 km | 31,622 km, 10 deg; 21 km | YES | 12 h, 7 orbits | 1.25 deg, 4,173 km; distance 1,269 km | 6,119 |
| Thebe | jupiter | 222,414 | 9,622 km, 2.44 deg; 998 km | 19,670 km, 5.13 deg; 154 km | 19,670 km, 5.13 deg; 998 km | YES | 12 h, 7 orbits | 0.45 deg, 1,952 km; distance 880 km | 6,107 |
| Io | jupiter | 422,023 | 2,170 km, 0.287 deg; 516 km | 3,254 km, 0.44 deg; 75 km | 3,254 km, 0.44 deg; 516 km | no | -- | -- | 1,228 |
| Europa | jupiter | 671,314 | 399 km, 0.0249 deg; 275 km | 1,722 km, 0.142 deg; 453 km | 1,722 km, 0.142 deg; 453 km | no | -- | -- | 1,231 |
| Ganymede | jupiter | 1,070,387 | 60 km, 0.00126 deg; 55 km | 58 km, 0.00111 deg; 54 km | 60 km, 0.00126 deg; 55 km | no | -- | -- | 1,233 |
| Callisto | jupiter | 1,883,058 | 81 km, 0.000712 deg; 78 km | 128 km, 0.000262 deg; 128 km | 128 km, 0.000712 deg; 128 km | no | -- | -- | 1,242 |
| Titan | saturn | 1,221,981 | 11 km, 0.000112 deg; 11 km | 42 km, 0.000847 deg; 38 km | 42 km, 0.000847 deg; 38 km | no | -- | -- | 1,236 |
| Pluto-Charon Barycenter | sun | 5,886,103,603 | 1 km, 5.79e-10 deg; 1 km | 3 km, 2.31e-09 deg; 3 km | 3 km, 2.31e-09 deg; 3 km | no | -- | -- | 1,241 |
| Pluto | pluto_barycenter | 2,132 | 0 km, 0.00182 deg; 0 km | 0 km, 0.00626 deg; 0 km | 0 km, 0.00626 deg; 0 km | no | -- | -- | 1,249 |
| Charon | pluto_barycenter | 17,464 | 0 km, 6.54e-05 deg; 0 km | 1 km, 0.00122 deg; 0 km | 1 km, 0.00122 deg; 0 km | no | -- | -- | 1,245 |
| Apophis | sun | 137,977,898 | 0 km, 1.05e-07 deg; 0 km | 1 km, 4.23e-07 deg; 0 km | 1 km, 4.23e-07 deg; 0 km | no | -- | -- | 1,253 |
| Encke | sun | 331,771,418 | 0 km, 7.42e-08 deg; 0 km | 1 km, 2.97e-07 deg; 1 km | 1 km, 2.97e-07 deg; 1 km | no | -- | -- | 1,247 |
| Halley | sun | 2,671,771,786 | 1 km, 2.71e-09 deg; 1 km | 3 km, 1.08e-08 deg; 3 km | 3 km, 1.08e-08 deg; 3 km | no | -- | -- | 1,244 |
| Tempel 2 | sun | 458,465,673 | 0 km, 8.2e-08 deg; 0 km | 2 km, 3.26e-07 deg; 1 km | 2 km, 3.26e-07 deg; 1 km | no | -- | -- | 1,241 |
| Schaumasse | sun | 607,092,807 | 1 km, 4.46e-08 deg; 0 km | 2 km, 1.78e-07 deg; 1 km | 2 km, 1.78e-07 deg; 1 km | no | -- | -- | 1,247 |
| Ikeya-Seki | sun | 12,845,728,664 | 1 km, 2.68e-09 deg; 1 km | 3 km, 1.07e-08 deg; 3 km | 3 km, 1.07e-08 deg; 3 km | no | -- | -- | 1,244 |
| Churyumov | sun | 517,454,877 | 1 km, 3.28e-08 deg; 0 km | 2 km, 1.31e-07 deg; 2 km | 2 km, 1.31e-07 deg; 2 km | no | -- | -- | 1,249 |
| Howell | sun | 465,054,930 | 1 km, 5.25e-08 deg; 0 km | 2 km, 2.09e-07 deg; 2 km | 2 km, 2.09e-07 deg; 2 km | no | -- | -- | 1,244 |
| Hale-Bopp | sun | 27,131,172,160 | 1 km, 5.71e-09 deg; 0 km | 3 km, 2.29e-08 deg; 1 km | 3 km, 2.29e-08 deg; 1 km | no | -- | -- | 1,245 |
| Hyakutake | sun | 349,273,885,069 | 1 km, 5.79e-09 deg; 0 km | 3 km, 2.32e-08 deg; 1 km | 3 km, 2.32e-08 deg; 1 km | no | -- | -- | 1,249 |
| NEOWISE | sun | 61,206,367,034 | 1 km, 1.64e-08 deg; 0 km | 3 km, 6.57e-08 deg; 0 km | 3 km, 6.57e-08 deg; 0 km | no | -- | -- | 1,246 |
| Lemmon | sun | 17,979,473,365 | 1 km, 1.6e-08 deg; 1 km | 3 km, 6.36e-08 deg; 3 km | 3 km, 6.36e-08 deg; 3 km | no | -- | -- | 1,242 |
| SWAN | sun | 12,763,615,975 | 1 km, 2.15e-08 deg; 1 km | 4 km, 8.61e-08 deg; 3 km | 4 km, 8.61e-08 deg; 3 km | no | -- | -- | 1,242 |
| MAPS | sun | 22,826,137,298 | 1 km, 8.34e-08 deg; 1 km | 5 km, 3.32e-07 deg; 4 km | 5 km, 3.32e-07 deg; 4 km | no | -- | -- | 1,234 |
| Eros | sun | 218,156,037 | 0 km, 2.66e-08 deg; 0 km | 2 km, 1.05e-07 deg; 2 km | 2 km, 1.05e-07 deg; 2 km | no | -- | -- | 1,243 |
| Bennu | sun | 168,435,977 | 0 km, 5.66e-08 deg; 0 km | 1 km, 2.25e-07 deg; 1 km | 1 km, 2.25e-07 deg; 1 km | no | -- | -- | 1,246 |
| Ryugu | sun | 178,158,397 | 0 km, 2.46e-08 deg; 0 km | 1 km, 9.65e-08 deg; 1 km | 1 km, 9.65e-08 deg; 1 km | no | -- | -- | 1,241 |
| Itokawa | sun | 198,090,419 | 0 km, 5.3e-08 deg; 0 km | 1 km, 2.06e-07 deg; 1 km | 1 km, 2.06e-07 deg; 1 km | no | -- | -- | 1,241 |
| Kamo oalewa | sun | 149,708,148 | 3 km, 1.31e-06 deg; 0 km | 13 km, 5.19e-06 deg; 0 km | 13 km, 5.19e-06 deg; 0 km | no | -- | -- | 1,251 |
| 2025 PN7 | sun | 149,369,228 | 1 km, 1.73e-07 deg; 1 km | 3 km, 6.99e-07 deg; 2 km | 3 km, 6.99e-07 deg; 2 km | no | -- | -- | 1,244 |
| 2024 PT5 | sun | 152,945,315 | 1 km, 1.63e-07 deg; 0 km | 3 km, 6.6e-07 deg; 2 km | 3 km, 6.6e-07 deg; 2 km | no | -- | -- | 1,239 |
| 2025 PY1 | sun | 165,721,120 | 0 km, 7.72e-08 deg; 0 km | 1 km, 3.03e-07 deg; 0 km | 1 km, 3.03e-07 deg; 0 km | no | -- | -- | 1,248 |
| 2023 JF | sun | 243,110,353 | 1 km, 1.46e-07 deg; 0 km | 3 km, 5.83e-07 deg; 1 km | 3 km, 5.83e-07 deg; 1 km | no | -- | -- | 1,245 |
| 2024 DW | sun | 352,215,067 | 1 km, 9.81e-09 deg; 1 km | 3 km, 3.91e-08 deg; 3 km | 3 km, 3.91e-08 deg; 3 km | no | -- | -- | 1,237 |
| 2024 YR4 | sun | 376,405,579 | 1 km, 4.41e-08 deg; 0 km | 2 km, 1.76e-07 deg; 1 km | 2 km, 1.76e-07 deg; 1 km | no | -- | -- | 1,244 |
| Ceres | sun | 413,856,680 | 1 km, 1.46e-07 deg; 0 km | 4 km, 5.86e-07 deg; 0 km | 4 km, 5.86e-07 deg; 0 km | no | -- | -- | 1,240 |
| Vesta | sun | 353,215,048 | 1 km, 7.25e-08 deg; 0 km | 2 km, 2.9e-07 deg; 1 km | 2 km, 2.9e-07 deg; 1 km | no | -- | -- | 1,242 |
| 16 Psyche | sun | 437,695,759 | 3 km, 1.76e-07 deg; 3 km | 12 km, 7.09e-07 deg; 10 km | 12 km, 7.09e-07 deg; 10 km | no | -- | -- | 1,235 |
| Lutetia | sun | 364,207,173 | 0 km, 5.27e-09 deg; 0 km | 2 km, 2.23e-08 deg; 2 km | 2 km, 2.23e-08 deg; 2 km | no | -- | -- | 1,244 |
| Steins | sun | 353,544,969 | 0 km, 6.07e-08 deg; 0 km | 2 km, 2.43e-07 deg; 1 km | 2 km, 2.43e-07 deg; 1 km | no | -- | -- | 1,242 |
| Donaldjohanson | sun | 356,632,184 | 1 km, 6.74e-09 deg; 1 km | 2 km, 2.69e-08 deg; 2 km | 2 km, 2.69e-08 deg; 2 km | no | -- | -- | 1,244 |
| Dinkinesh | sun | 327,806,070 | 0 km, 7.19e-08 deg; 0 km | 2 km, 2.87e-07 deg; 0 km | 2 km, 2.87e-07 deg; 0 km | no | -- | -- | 1,246 |
| Eurybates | sun | 780,665,407 | 1 km, 3.78e-08 deg; 0 km | 2 km, 1.52e-07 deg; 1 km | 2 km, 1.52e-07 deg; 1 km | no | -- | -- | 1,248 |
| Patroclus | sun | 778,844,946 | 1 km, 8.05e-09 deg; 1 km | 4 km, 3.22e-08 deg; 4 km | 4 km, 3.22e-08 deg; 4 km | no | -- | -- | 1,244 |
| Polymele | sun | 776,795,594 | 1 km, 3.76e-08 deg; 0 km | 2 km, 1.5e-07 deg; 1 km | 2 km, 1.5e-07 deg; 1 km | no | -- | -- | 1,241 |
| Leucus | sun | 794,851,460 | 1 km, 3.27e-08 deg; 0 km | 2 km, 1.31e-07 deg; 2 km | 2 km, 1.31e-07 deg; 2 km | no | -- | -- | 1,248 |
| Orus | sun | 766,422,247 | 1 km, 1.35e-08 deg; 1 km | 3 km, 5.41e-08 deg; 3 km | 3 km, 5.41e-08 deg; 3 km | no | -- | -- | 1,248 |
| Chariklo | sun | 2,353,382,747 | 1 km, 6.96e-09 deg; 1 km | 3 km, 2.78e-08 deg; 3 km | 3 km, 2.78e-08 deg; 3 km | no | -- | -- | 1,243 |
| Orcus | sun | 5,894,773,581 | 1 km, 4.99e-09 deg; 1 km | 3 km, 2e-08 deg; 2 km | 3 km, 2e-08 deg; 2 km | no | -- | -- | 1,243 |
| Haumea | sun | 6,448,204,101 | 1 km, 6.5e-09 deg; 0 km | 3 km, 2.6e-08 deg; 0 km | 3 km, 2.6e-08 deg; 0 km | no | -- | -- | 1,246 |
| Eris | sun | 10,155,631,945 | 1 km, 3.35e-09 deg; 0 km | 3 km, 1.34e-08 deg; 1 km | 3 km, 1.34e-08 deg; 1 km | no | -- | -- | 1,246 |
| Makemake | sun | 6,823,675,243 | 1 km, 5.78e-09 deg; 0 km | 3 km, 2.31e-08 deg; 1 km | 3 km, 2.31e-08 deg; 1 km | no | -- | -- | 1,246 |
| Gonggong | sun | 10,001,797,328 | 1 km, 1.9e-09 deg; 1 km | 3 km, 7.59e-09 deg; 3 km | 3 km, 7.59e-09 deg; 3 km | no | -- | -- | 1,242 |
| Quaoar | sun | 6,458,418,835 | 1 km, 3.04e-09 deg; 1 km | 3 km, 1.22e-08 deg; 3 km | 3 km, 1.22e-08 deg; 3 km | no | -- | -- | 1,243 |
| Sedna | sun | 80,519,972,734 | 1 km, 3.49e-09 deg; 0 km | 3 km, 1.4e-08 deg; 2 km | 3 km, 1.4e-08 deg; 2 km | no | -- | -- | 1,245 |
| Mani | sun | 6,222,018,394 | 1 km, 2.67e-09 deg; 1 km | 3 km, 1.07e-08 deg; 3 km | 3 km, 1.07e-08 deg; 3 km | no | -- | -- | 1,243 |
| Ixion | sun | 5,886,927,039 | 1 km, 3.93e-09 deg; 1 km | 3 km, 1.58e-08 deg; 3 km | 3 km, 1.58e-08 deg; 3 km | no | -- | -- | 1,238 |
| Varuna | sun | 6,463,802,406 | 1 km, 1.44e-09 deg; 1 km | 3 km, 5.72e-09 deg; 3 km | 3 km, 5.72e-09 deg; 3 km | no | -- | -- | 1,242 |
| GV9 | sun | 6,268,715,165 | 1 km, 7.18e-09 deg; 0 km | 3 km, 2.88e-08 deg; 1 km | 3 km, 2.88e-08 deg; 1 km | no | -- | -- | 1,241 |
| Leleakuhonua | sun | 193,694,283,783 | 1 km, 4.07e-09 deg; 0 km | 3 km, 1.62e-08 deg; 1 km | 3 km, 1.62e-08 deg; 1 km | no | -- | -- | 1,237 |
| 2017 OF201 | sun | 121,153,153,637 | 1 km, 3.53e-09 deg; 0 km | 3 km, 1.41e-08 deg; 0 km | 3 km, 1.41e-08 deg; 0 km | no | -- | -- | 1,248 |
| Ammonite | sun | 37,225,524,321 | 1 km, 4.14e-09 deg; 0 km | 3 km, 1.66e-08 deg; 1 km | 3 km, 1.66e-08 deg; 1 km | no | -- | -- | 1,245 |
| Arrokoth | sun | 6,590,651,154 | 1 km, 1.03e-09 deg; 1 km | 3 km, 4.16e-09 deg; 3 km | 3 km, 4.16e-09 deg; 3 km | no | -- | -- | 1,241 |
| 2026 ED138 | sun | 6,429,214,886 | 1 km, 3.93e-09 deg; 1 km | 3 km, 1.58e-08 deg; 3 km | 3 km, 1.58e-08 deg; 3 km | no | -- | -- | 1,248 |
| C/2025_K1-C | sun | 955,661,746,169 | 1 km, 5.02e-08 deg; 0 km | 3 km, 2e-07 deg; 1 km | 3 km, 2e-07 deg; 1 km | no | -- | -- | 1,246 |

The bodies, by name (78): Earth, Jupiter, Saturn, Mercury, Venus, Mars, Uranus, Neptune, Moon, Phobos, Deimos, Metis, Adrastea, Amalthea, Thebe, Io, Europa, Ganymede, Callisto, Titan, Pluto-Charon Barycenter, Pluto, Charon, Apophis, Encke, Halley, Tempel 2, Schaumasse, Ikeya-Seki, Churyumov, Howell, Hale-Bopp, Hyakutake, NEOWISE, Lemmon, SWAN, MAPS, Eros, Bennu, Ryugu, Itokawa, Kamo oalewa, 2025 PN7, 2024 PT5, 2025 PY1, 2023 JF, 2024 DW, 2024 YR4, Ceres, Vesta, 16 Psyche, Lutetia, Steins, Donaldjohanson, Dinkinesh, Eurybates, Patroclus, Polymele, Leucus, Orus, Chariklo, Orcus, Haumea, Eris, Makemake, Gonggong, Quaoar, Sedna, Mani, Ixion, Varuna, GV9, Leleakuhonua, 2017 OF201, Ammonite, Arrokoth, 2026 ED138, C/2025_K1-C.

## Limits, by name

- One night, one run. The miss rises and falls from night to night
  (the survey of Nov 30); the spacing is chosen again every night.
- A spacecraft, a comet on an open path and a Lagrange point are served
  positions, not an orbit, and are not in this table.
- For Metis the worst miss in distance at its spacing, 1,689 km, is
  larger than its one-orbit two-day figure, 1,413 km: the 15-minute
  positions catch the peak the two daily moments miss.
- Nothing was looked at on a page or a phone; the page does not read
  these blocks until Part 2.

Report written December 2, 2026 with Anthropic's Claude Opus 5.5, a
Claude Code build session.
