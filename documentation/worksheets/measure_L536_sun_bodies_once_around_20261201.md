<!-- Doc-Kind: hand | Worksheet: fitted period against the time once around, for every body whose period the orrery takes around the Sun or the solar system's barycentre, measured read-only Dec 1 2026 for the brief of L-536 (Part 1, SCOPE). Nothing was changed for these bodies. -->
# Fitted period against once around, bodies around the Sun (L-536), December 1, 2026

Built on orrery 664d2cb92d5eb7bbe420a60f65dbcba52a2e75e3 at
https://github.com/tonylquintanilla/palomas_orrery (branch main), with
this session's once_around.measure, uncommitted. Measured December 1,
2026 with Anthropic's Claude Opus 5.5, read-only: nothing in the orrery
changed for these bodies; whether the rule reaches them is Tony's.

HOW: each record's own centre (the Sun, or the solar system's
barycentre) and target, as the orbit cache holds them; JPL's positions
(vectors) back from 2026-12-01 00:00 TDB over 80 fitted periods or, where
JPL's positions do not reach that far, over 1,000, 500, 250 or 100 years,
the first JPL answered; at least two orbits, else not measured. Steps of
an eighth of an orbit; the measure of once_around.py. The halves are the
first and second half of the span.

## Measured (40)

| Body | Centre | Fitted, days | Once around, days | Fitted minus once around | Trips | Halves, days | Span |
|---|---|---|---|---|---|---|---|
| 16 Psyche | @0 | 1817.3129 | 1824.9595 | -0.419% | 79 | 1824.892, 1824.8936 | 398 years back |
| 2023 JF | @sun | 756.67431 | 787.90382 | -3.96% | 76 | 787.52304, 787.96947 | 165.7 years back |
| 2024 DW | @sun | 1319.5293 | 1387.2801 | -4.88% | 76 | 1384.4104, 1387.455 | 289 years back |
| 2024 PT5 | @sun | 377.58134 | 349.10406 | +8.16% | 86 | 349.55331, 349.043 | 82.7 years back |
| 2024 YR4 | @sun | 1457.7772 | 1476.9797 | -1.3% | 79 | 1472.0334, 1473.0307 | 319.3 years back |
| 2025 PN7 | @sun | 364.41593 | 365.05419 | -0.175% | 79 | 364.63578, 365.43283 | 79.82 years back |
| 2025 PY1 | @sun | 425.87227 | 406.72763 | +4.71% | 83 | 404.67906, 408.88892 | 93.28 years back |
| Apophis | @sun | 323.54008 | 324.69867 | -0.357% | 79 | 325.56352, 323.67403 | 70.86 years back |
| Bennu | @sun | 436.37635 | 439.96529 | -0.816% | 79 | 440.1609, 438.68222 | 95.58 years back |
| Ceres | @sun | 1680.6585 | 1681.5659 | -0.054% | 79 | 1681.6013, 1681.5957 | 368.1 years back |
| Chariklo | @0 | 22822.892 | 22737.053 | +0.378% | 3 | 22515.681, 22484.941 | 250 years back |
| Churyumov | @sun | 2349.7371 | 3071.3966 | -23.5% | 30 | 3184.1868, 2721.2113 | 250 years back |
| Dinkinesh | @sun | 1184.7913 | 1184.9579 | -0.0141% | 79 | 1184.9782, 1184.9605 | 259.5 years back |
| Donaldjohanson | @sun | 1344.4396 | 1344.7991 | -0.0267% | 79 | 1344.702, 1344.745 | 294.5 years back |
| Earth | @sun | 365.25344 | 365.25684 | -0.000931% | 79 | 365.25772, 365.2582 | 80 years back |
| Encke | @sun | 1206.3369 | 1204.8735 | +0.121% | 80 | 1203.7596, 1205.906 | 264.2 years back |
| Eros | @sun | 643.22042 | 643.14109 | +0.0123% | 80 | 643.11288, 643.10371 | 140.9 years back |
| Eurybates | @0 | 4353.3504 | 4324.5924 | +0.665% | 21 | 4281.5668, 4300.4142 | 250 years back |
| Halley | @0 | 27562.221 | 26995.873 | +2.1% | 3 | 30218.82, 26085.846 | 250 years back |
| Howell | @sun | 2002.0581 | 2405.8047 | -16.8% | 38 | 2563.6216, 2256.6106 | 250 years back |
| Itokawa | @sun | 556.5497 | 556.52278 | +0.00484% | 80 | 555.77744, 556.83719 | 121.9 years back |
| Jupiter | @sun | 4334.8453 | 4332.7443 | +0.0485% | 21 | 4333.085, 4332.5554 | 250 years back |
| Kamo oalewa | @sun | 365.68969 | 365.27538 | +0.113% | 80 | 365.40588, 365.15079 | 80.1 years back |
| Leucus | @0 | 4469.655 | 4328.5 | +3.26% | 21 | 4339.0669, 4263.2659 | 250 years back |
| Lutetia | @sun | 1387.503 | 1388.2934 | -0.0569% | 79 | 1388.3223, 1388.3694 | 303.9 years back |
| Mars | @sun | 687.01756 | 686.97602 | +0.00605% | 80 | 686.97157, 686.96489 | 150.5 years back |
| Mercury | @sun | 87.968843 | 87.969324 | -0.000546% | 79 | 87.972195, 87.969522 | 19.27 years back |
| Orus | @0 | 4227.5492 | 4337.4664 | -2.53% | 21 | 4337.9098, 4377.7749 | 250 years back |
| Patroclus | @sun | 4338.9762 | 4334.7527 | +0.0974% | 21 | 4347.041, 4338.6471 | 250 years back |
| Pluto | @0 | 90578.396 | 90994.724 | -0.458% | 4 | 93425.031, 92351.965 | 1000 years back |
| Pluto-Charon Barycenter | @0 | 90578.39 | 90994.724 | -0.458% | 4 | 93425.031, 92351.965 | 1000 years back |
| Polymele | @0 | 4321.0195 | 4325.4195 | -0.102% | 21 | 4277.4033, 4311.8876 | 250 years back |
| Ryugu | @sun | 474.69994 | 474.86072 | -0.0339% | 79 | 475.50887, 473.89519 | 104 years back |
| Saturn | @0 | 10751.31 | 10757.74 | -0.0598% | 8 | 10748.22, 10751.742 | 250 years back |
| Schaumasse | @sun | 2985.9447 | 2868.282 | +4.1% | 31 | 2779.1657, 2980.6754 | 250 years back |
| Steins | @sun | 1327.0048 | 1327.3637 | -0.027% | 79 | 1327.3885, 1327.4007 | 290.7 years back |
| Tempel 2 | @sun | 1959.6627 | 1925.8713 | +1.75% | 47 | 1938.3564, 1931.5132 | 250 years back |
| Uranus | @0 | 30679.945 | 30674.369 | +0.0182% | 2 | 30619.801, 30797.487 | 250 years back |
| Venus | @sun | 224.70584 | 224.7009 | +0.0022% | 80 | 224.70107, 224.70121 | 49.22 years back |
| Vesta | @sun | 1325.1828 | 1325.6452 | -0.0349% | 79 | 1325.6263, 1325.6185 | 290.3 years back |

## Not measured (38)

An open orbit has no period. For the rest, two orbits reach further back
than JPL's positions answered from 2026-12-01: the years named are two
fitted periods.

- 1I/Oumuamua (@sun): open orbit: no period
- 2017 OF201 (@0): two orbits need 47665 years, beyond what JPL answered
- 2026 ED138 (@0): two orbits need 565 years, beyond what JPL answered
- 2I/Borisov (@sun): open orbit: no period
- 3I/ATLAS (@sun): open orbit: no period
- ATLAS (@0): two orbits need 711549 years, beyond what JPL answered
- Ammonite (@0): two orbits need 8001 years, beyond what JPL answered
- Arrokoth (@0): two orbits need 588 years, beyond what JPL answered
- Borisov (@sun): open orbit: no period
- C/2025_K1 (@sun): open orbit: no period
- C/2025_K1-B (@sun): open orbit: no period
- C/2025_K1-C (@0): two orbits need 196157 years, beyond what JPL answered
- C/2025_K1-D (@sun): open orbit: no period
- Eris (@0): two orbits need 1117 years, beyond what JPL answered
- GV9 (@0): two orbits need 543 years, beyond what JPL answered
- Gonggong (@0): two orbits need 1098 years, beyond what JPL answered
- Hale-Bopp (@0): two orbits need 4799 years, beyond what JPL answered
- Haumea (@0): two orbits need 566 years, beyond what JPL answered
- Hyakutake (@0): two orbits need 144350 years, beyond what JPL answered
- Ikeya-Seki (@0): two orbits need 1590 years, beyond what JPL answered
- Ixion (@0): two orbits need 496 years, beyond what JPL answered
- Leleakuhonua (@0): two orbits need 84349 years, beyond what JPL answered
- Lemmon (@0): two orbits need 2337 years, beyond what JPL answered
- MAPS (@sun): two orbits need 3791 years, beyond what JPL answered
- Makemake (@0): two orbits need 613 years, beyond what JPL answered
- Mani (@0): two orbits need 539 years, beyond what JPL answered
- McNaught (@0): two orbits need 184782 years, beyond what JPL answered
- NEOWISE (@0): two orbits need 13661 years, beyond what JPL answered
- Neptune (@0): two orbits need 330 years, beyond what JPL answered
- Orcus (@0): two orbits need 492 years, beyond what JPL answered
- PANSTARRS (@sun): open orbit: no period
- Quaoar (@0): two orbits need 570 years, beyond what JPL answered
- SWAN (@sun): two orbits need 1578 years, beyond what JPL answered
- Sedna (@0): two orbits need 22779 years, beyond what JPL answered
- Tsuchinshan (@sun): open orbit: no period
- Varuna (@0): two orbits need 563 years, beyond what JPL answered
- West (@sun): open orbit: no period
- Wierzchos (@0): two orbits need 206981 years, beyond what JPL answered

Worksheet written December 1, 2026 with Anthropic's Claude Opus 5.5.
