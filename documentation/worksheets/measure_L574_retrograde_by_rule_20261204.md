<!-- Doc-Kind: hand | L-574 Part 1, the measure: every moon against the plane of JPL's table, every body around the Sun by the database's i and today's, read 2026-12-04 evening (Chicago). -->
# Measure: "retrograde" by rule (L-574), Part 1

Built on orrery 1f58b47a34646cef55fba83621a894ce80faef57 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 29ce0b2104510a81d37e30b825b0bf1f67e3b250. Measured 2026-12-05
04:26 to 05:10 UTC by a Code session, Claude Opus 5.5. Nothing in
either repository was changed by the measure.

## How

- JPL's table: https://ssd.jpl.nasa.gov/sats/elem/sep.html, read whole
  (421,514 bytes; 20 tables; 461 rows; the legend). Legend: an
  equatorial table is "with respect to the planet's equatorial plane";
  R.A. and Dec. are "of the Laplace-plane pole postion w.r.t. ICRF".
- A moon's angle: JPL Horizons vectors (refplane frame, ICRF) around
  the planet's centre, 20 of the table's periods ending 2026-12-05 00:00
  TDB, 321 positions; the angle of each r x v from the plane's pole; the
  median printed. Laplace pole: the table's R.A. and Dec.; ecliptic: the
  pole from EARTH_OBLIQUITY_J2000_DEG; equator: constants_new.planet_poles
  and its opposite end.
- A body around the Sun: the Small-Body Database (sbdb.api, full-prec,
  asked by path_or_orbit.search_of) and Horizons elements around @sun in
  the ecliptic at 2026-12-05 00:00 TDB, asked as the orrery asks.

## Moons

| Moon | id | JPL's plane (ephemeris) | JPL i | Measured | Other end | From ecliptic |
|---|---|---|---|---|---|---|
| Moon | 301 | ecliptic (DE405/LE405) | 5.16 | 5.13 | - | 5.13 |
| Phobos | 401 | Laplace pole 317.7, 52.9 (MAR099) | 1.1 | 1.07 | - | 25.67 |
| Deimos | 402 | Laplace pole 316.6, 53.5 (MAR099) | 1.8 | 1.78 | - | 24.11 |
| Metis | 516 | Laplace pole 268.1, 64.5 (JUP365) | 0.0 | 0.01 | - | 2.21 |
| Adrastea | 515 | Laplace pole 268.1, 64.5 (JUP365) | 0.0 | 0.02 | - | 2.21 |
| Amalthea | 505 | Laplace pole 268.1, 64.5 (JUP365) | 0.4 | 0.36 | - | 1.86 |
| Thebe | 514 | Laplace pole 268.1, 64.5 (JUP365) | 1.1 | 1.05 | - | 2.45 |
| Io | 501 | Laplace pole 268.1, 64.5 (JUP365) | 0.0 | 0.03 | - | 2.23 |
| Europa | 502 | Laplace pole 268.1, 64.5 (JUP365) | 0.5 | 0.47 | - | 2.07 |
| Ganymede | 503 | Laplace pole 268.2, 64.6 (JUP365) | 0.2 | 0.25 | - | 2.34 |
| Callisto | 504 | Laplace pole 268.7, 64.8 (JUP365) | 0.3 | 0.22 | - | 1.95 |
| Pan | 618 | Laplace pole 40.6, 83.5 (SAT415) | 0.0 | 0.04 | - | 28.05 |
| Daphnis | 635 | Laplace pole 40.6, 83.5 (SAT415) | 0.0 | 0.04 (JPL ends 2018-01-17; its last weeks) | - | - |
| Prometheus | 616 | Laplace pole 40.6, 83.5 (SAT415) | 0.0 | 0.03 | - | 28.06 |
| Pandora | 617 | Laplace pole 40.6, 83.5 (SAT415) | 0.0 | 0.06 | - | 28.02 |
| Mimas | 601 | Laplace pole 40.6, 83.5 (SAT441) | 1.6 | 1.56 | - | 29.38 |
| Enceladus | 602 | Laplace pole 40.6, 83.5 (SAT441) | 0.0 | 0.05 | - | 28.04 |
| Tethys | 603 | Laplace pole 40.6, 83.5 (SAT441) | 1.1 | 1.11 | - | 28.30 |
| Dione | 604 | Laplace pole 40.6, 83.5 (SAT441) | 0.0 | 0.07 | - | 28.03 |
| Rhea | 605 | Laplace pole 40.6, 83.5 (SAT441) | 0.3 | 0.30 | - | 28.28 |
| Titan | 606 | Laplace pole 36.4, 84.0 (SAT441) | 0.3 | 0.35 | - | 27.71 |
| Hyperion | 607 | Laplace pole 40.2, 83.6 (SAT441) | 0.6 | 0.92 | - | 27.05 |
| Iapetus | 608 | Laplace pole 288.7, 78.9 (SAT441) | 7.6 | 7.56 | - | 17.03 |
| Phoebe | 609 | Laplace pole 276.0, 67.5 (SAT441) | 175.2 | 175.15 | - | 173.07 |
| Ariel | 701 | equator (URA182) | 0.0 | 179.87 | 0.13 | 97.72 |
| Umbriel | 702 | equator (URA182) | 0.1 | 179.90 | 0.10 | 97.71 |
| Titania | 703 | equator (URA182) | 0.1 | 179.88 | 0.12 | 97.76 |
| Oberon | 704 | equator (URA182) | 0.1 | 179.89 | 0.11 | 97.91 |
| Miranda | 705 | equator (URA182) | 4.4 | 175.47 | 4.53 | 97.83 |
| Portia | 712 | Laplace pole 77.3, 15.2 (URA184) | 2.7 | 2.70 | - | 99.15 |
| Mab | 726 | Laplace pole 77.3, 15.2 (URA184) | 1.8 | 1.80 | - | 95.92 |
| Triton | 801 | equator (NEP098) | 157.3 | 156.82 | 23.18 | 129.13 |
| Despina | 805 | equator (NEP098) | 0.0 | 0.48 | 179.52 | 28.50 |
| Galatea | 806 | equator (NEP098) | 0.0 | 0.52 | 179.48 | 28.54 |
| Charon | 901 | equator (PLU060) | 0.0 | 0.09 | 179.91 | 112.89 |
| Styx | 905 | equator (PLU060) | 0.0 | 0.06 | 179.94 | 112.86 |
| Nix | 902 | equator (PLU060) | 0.0 | 0.07 | 179.93 | 112.88 |
| Kerberos | 904 | equator (PLU060) | 0.4 | 0.49 | 179.51 | 113.27 |
| Hydra | 903 | equator (PLU060) | 0.3 | 0.21 | 179.79 | 112.62 |
| Dysnomia | 120136199 | not in the table | - | - | - | 61.61 |
| Xiangliu | 120225088 | not in the table | - | - JPL gives no positions (id unknown) | - | - |
| Vanth | 120090482 | not in the table | - | - | - | 89.78 |
| Weywot | 120050000 | not in the table | - | - | - | 154.32 |
| Hi'iaka | 120136108 | not in the table | - | - JPL gives no positions (id unknown) | - | - |
| Namaka | 220136108 | not in the table | - | - JPL gives no positions (id unknown) | - | - |
| MK2 | 120136472 | not in the table | - | - JPL gives no positions (id unknown) | - | - |
| Menoetius | 120000617 | not in the table | - | - | - | 152.53 |

Horizons' own body-equator elements, 2026-12-05: Ariel 179.981, Umbriel
179.922, Titania 179.960, Oberon 179.806, Miranda 175.575, Portia 177.321,
Mab 178.174 (Uranus); Triton 156.823, Despina 0.479, Galatea 0.519
(Neptune); Charon 0.082, Nix 0.060, Hydra 0.248, Kerberos 0.440, Styx
0.063 (Pluto).

## Bodies around the Sun

| Body | Database i | Today's i | Stored i |
|---|---|---|---|
| Mercury | - (not a small body) | 7.0034 | 7.0034 |
| Venus | - (not a small body) | 3.3945 | 3.3944 |
| Earth | - (not a small body) | 0.0034 | 0.0040 |
| Mars | - (not a small body) | 1.8474 | 1.8474 |
| Jupiter | - (not a small body) | 1.3035 | 1.3042 |
| Eurybates | 8.0515 | 8.0505 | 8.0506 |
| Patroclus | 22.0636 | 22.0623 | 22.0623 |
| Polymele | 12.9774 | 12.9759 | 12.9760 |
| Leucus | 11.5434 | 11.5429 | 11.5429 |
| Orus | 8.4686 | 8.4687 | 8.4687 |
| Saturn | - (not a small body) | 2.4876 | 2.4882 |
| Uranus | - (not a small body) | 0.7755 | 0.7755 |
| Neptune | - (not a small body) | 1.7682 | 1.7754 |
| Chariklo | 23.4319 | 23.4313 | 23.4314 |
| Pluto | - (not a small body) | 16.9600 | 17.3222 |
| Ceres | 10.5880 | 10.5865 | 10.5866 |
| Haumea | 28.2085 | 28.2085 | 28.2085 |
| Eris | 43.9258 | 43.9711 | 43.9672 |
| Gonggong | 30.8991 | 30.9190 | 30.9176 |
| Makemake | 29.0279 | 29.0233 | 29.0242 |
| Mani | 17.6999 | 17.6968 | 17.6970 |
| Orcus | 20.5568 | 20.5582 | 20.5581 |
| Quaoar | 7.9916 | 7.9918 | 7.9918 |
| Sedna | 11.9253 | 11.9249 | 11.9250 |
| Leleakuhonua | 11.6789 | 11.6788 | 11.6788 |
| 2017 OF201 | 16.2210 | 16.2231 | 16.2230 |
| 2026 ED138 | 24.4710 | 24.4745 | 24.4744 |
| 2025 PN7 | 1.9769 | 1.9682 | 1.9681 |
| 2024 PT5 | 1.7134 | 1.7132 | 1.7132 |
| 2025 PY1 | 4.3333 | 4.3333 | 4.3333 |
| 2023 JF | 3.4354 | 3.4348 | 3.4349 |
| 2024 DW | 1.1764 | 1.1764 | 1.1764 |
| 2024 YR4 | 3.4081 | 3.4079 | 3.4079 |
| Kamo oalewa | 7.8026 | 7.8061 | 7.8061 |
| 16 Psyche | 3.0987 | 3.1021 | 3.1020 |
| Apophis | 3.3410 | 3.3411 | 3.3411 |
| Bennu | 6.0349 | 6.0330 | 6.0330 |
| Eros | 10.8285 | 10.8286 | 10.8286 |
| Dinkinesh | 2.0931 | 2.0934 | 2.0934 |
| Itokawa | 1.6209 | 1.6209 | 1.6209 |
| Lutetia | 3.0645 | 3.0643 | 3.0643 |
| Ryugu | 5.8664 | 5.8664 | 5.8664 |
| Steins | 9.9247 | 9.9244 | 9.9245 |
| Donaldjohanson | 4.4252 | 4.4248 | 4.4248 |
| Vesta | 7.1439 | 7.1439 | 7.1439 |
| Arrokoth | 2.4506 | 2.4514 | 2.4514 |
| Ixion | 19.6625 | 19.6553 | 19.6559 |
| GV9 | 22.0288 | 22.0193 | 22.0202 |
| Varuna | 17.1405 | 17.1439 | 17.1436 |
| Ammonite | 11.0007 | 10.9960 | 10.9964 |
| Tempel 2 | 12.0337 | 12.0271 | 12.0271 |
| Schaumasse | 11.5023 | 11.5011 | 11.5013 |
| Howell | 4.3836 | 4.3820 | 4.3820 |
| Churyumov | 7.0403 | 3.8659 | 3.8659 |
| Hale-Bopp | 89.2876 | 89.7263 | 89.7290 |
| Halley | 162.1905 | 162.1975 | 162.1968 |
| Encke | 11.3420 | 11.3478 | 11.3478 |
| Hyakutake | 124.9220 | 124.4600 | 124.4751 |
| Lemmon | 143.6637 | 143.6637 | 143.6637 |
| Ikeya-Seki | 141.8642 | 140.2287 | 140.2948 |
| NEOWISE | 128.9375 | 128.9426 | 128.9498 |
| Wierzchos | 75.2386 | 75.1754 | 75.1755 |
| SWAN | 4.4730 | 4.4729 | 4.4729 |
| 6AC4721 | not asked: no JPL id ('none') | | |
| MAPS | 144.4937 | 144.5220 | 144.5220 |
| West | 43.0740 | 44.9370 | 44.9371 |
| McNaught | 77.8370 | 79.1012 | 79.1017 |
| Tsuchinshan | 139.1121 | 139.0965 | 139.0965 |
| ATLAS | 116.8511 | 116.8334 | 116.8334 |
| C/2025_K1 | 147.8648 | 147.8689 | 147.8689 |
| C/2025_K1-B | 147.9172 | 147.9218 | 147.9218 |
| C/2025_K1-C | 147.8531 | 147.8575 | 147.8575 |
| C/2025_K1-D | 147.9348 | 147.9391 | 147.9391 |
| PANSTARRS | 124.7310 | 124.7293 | 124.7293 |
| Borisov | 112.7095 | 112.6963 | 112.6964 |
| 1I/Oumuamua | 122.7417 | 123.1953 | 123.1946 |
| 2I/Borisov | 44.0526 | 44.2826 | 44.2826 |
| 3I/ATLAS | 175.2403 | 175.2402 | 175.2402 |

Over 90 by both: Halley, Hyakutake, Lemmon, Ikeya-Seki, NEOWISE, MAPS,
Tsuchinshan, ATLAS, C/2025_K1, C/2025_K1-B, C/2025_K1-C, C/2025_K1-D,
PANSTARRS, Borisov, 1I/Oumuamua, 3I/ATLAS (16). Within 5 of 90:
Hale-Bopp. No body on two sides of 90 by the two figures. Largest gaps:
Churyumov 3.17 (the database's solution is at epoch 2015; the orrery
draws record 90000703), West 1.86, Ikeya-Seki 1.64, McNaught 1.26.

## Far-out moons against the ecliptic and the spin

Asked by Tony in Part 2. Two orbits of JPL positions each; the spin
axis is the stored pole for Saturn and Neptune and its opposite end for
Uranus, the end its regular moons go around (Ariel 0.13). Over 90 from
the ecliptic and from the spin agree for Saturn's Ymir, Paaliaq, Tarvos,
Suttungr, Kiviuq, Skathi, Narvi, Bergelmir, Bestla, Tarqeq and Neptune's
Nereid, Halimede, Psamathe, Sao, Laomedeia, Neso. They differ for
Uranus's Caliban (139.6 / 42.3), Sycorax (154.1 / 83.8), Setebos
(148.8 / 81.5), Stephano (141.7 / 47.5), Trinculo (166.2 / 70.6), Francisco
(147.5 / 69.6), Margaret (50.9 / 136.6), Ferdinand (168.0 / 76.4); they
agree for Prospero (144.1 / 114.6).

Saturn's planes, from its equator and from its path around the Sun
(26.7 apart): Mimas to Rhea 0.0 and 26.8; Titan 0.6 and 26.1; Hyperion
0.1 and 26.7; Iapetus 14.8 and 12.0; Phoebe 26.7 and 0.1. Phoebe's orbit
is 152.0 from Saturn's spin axis and 152.4 from Titan's; Triton's 156.8
from Neptune's.
