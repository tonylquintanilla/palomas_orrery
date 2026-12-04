<!-- Doc-Kind: worksheet | The length of every single trip once around, 23 moons, measured 2026-12-04 for L-558 Part 4 (the period's figures), with JPL's table of mean periods compared. -->
# Every trip once around, 23 moons (L-558, Part 4), December 4, 2026

Built on orrery e887b2d8286a91817b962d4b953d97d4d1ce8482 at
https://github.com/tonylquintanilla/palomas_orrery (branch main), with
the website's data/objects_export.json at 44bb3c36 for the moons' ids,
centres and once-around blocks. Script:
measure_L558_once_around_trip_spread_20261204.py, beside this.

WHAT IT ASKED. Tony, of Pan's "0.5750507 days": "how can we be that
precise?" and "Does the reader care that we can read a model to 7
figures?" Whether three figures hold for any single trip, not only for
the mean of 80.

THE RUN. JPL Horizons, positions of each moon around its centre, 64 an
orbit over the 80 trips before 2026-12-04 00:00 TDB, in the plane
once_around.py measures in. "shown" is the figure the export printed
before the ruling; "by half-spread" and "by spread" are the Report test
(orbital_period.format_by_error) on half the spread and on the whole.

```
adrastea    shown 0.2982605  trips 78  shortest 0.298258  longest 0.298263  spread 0.000006 d (0.0 min)  by half-spread 0.29826  by spread 0.29826
amalthea    shown 0.498179   trips 78  shortest 0.498168  longest 0.498193  spread 0.000025 d (0.0 min)  by half-spread 0.49818  by spread 0.4982
callisto    shown 16.6890    trips 78  shortest 16.688814  longest 16.689212  spread 0.000398 d (0.6 min)  by half-spread 16.689  by spread 16.689
deimos      shown 1.262442   trips 78  shortest 1.262352  longest 1.262527  spread 0.000175 d (0.3 min)  by half-spread 1.2624  by spread 1.262
dione       shown 2.736915   trips 78  shortest 2.736835  longest 2.737030  spread 0.000194 d (0.3 min)  by half-spread 2.7369  by spread 2.737
enceladus   shown 1.37022    trips 78  shortest 1.370186  longest 1.370244  spread 0.000058 d (0.1 min)  by half-spread 1.3702  by spread 1.3702
europa      shown 3.5512     trips 78  shortest 3.550681  longest 3.551677  spread 0.000996 d (1.4 min)  by half-spread 3.551  by spread 3.551
ganymede    shown 7.1545     trips 78  shortest 7.154133  longest 7.155128  spread 0.000995 d (1.4 min)  by half-spread 7.155  by spread 7.155
hyperion    shown 21.28      trips 78  shortest 21.156050  longest 21.415879  spread 0.259829 d (374.2 min)  by half-spread 21.3  by spread 21
iapetus     shown 79.330     trips 78  shortest 79.329606  longest 79.331362  spread 0.001756 d (2.5 min)  by half-spread 79.330  by spread 79.33
io          shown 1.76914    trips 78  shortest 1.769100  longest 1.769228  spread 0.000128 d (0.2 min)  by half-spread 1.7692  by spread 1.7692
metis       shown 0.2947788  trips 78  shortest 0.294775  longest 0.294782  spread 0.000007 d (0.0 min)  by half-spread 0.29478  by spread 0.29478
mimas       shown 0.9424     trips 78  shortest 0.942492  longest 0.942512  spread 0.000020 d (0.0 min)  by half-spread 0.94250  by spread 0.9425
moon        shown 27.3216    trips 79  shortest 27.227457  longest 27.449651  spread 0.222193 d (320.0 min)  by half-spread 27.3  by spread 27
pan         shown 0.5750507  trips 78  shortest 0.575050  longest 0.575051  spread 0.000001 d (0.0 min)  by half-spread 0.575051  by spread 0.575051
pandora     shown 0.628501   trips 78  shortest 0.628476  longest 0.628508  spread 0.000031 d (0.0 min)  by half-spread 0.62849  by spread 0.6285
phobos      shown 0.318910   trips 78  shortest 0.318905  longest 0.318911  spread 0.000006 d (0.0 min)  by half-spread 0.31891  by spread 0.31891
phoebe      shown 550.3      trips 78  shortest 549.150035  longest 552.227563  spread 3.077528 d (4431.6 min)  by half-spread 550  by spread 550
prometheus  shown 0.612987   trips 78  shortest 0.612991  longest 0.613000  spread 0.000009 d (0.0 min)  by half-spread 0.61300  by spread 0.61300
rhea        shown 4.517503   trips 78  shortest 4.517274  longest 4.517822  spread 0.000549 d (0.8 min)  by half-spread 4.518  by spread 4.518
tethys      shown 1.887804   trips 78  shortest 1.887766  longest 1.887871  spread 0.000104 d (0.2 min)  by half-spread 1.8878  by spread 1.8878
thebe       shown 0.67454    trips 78  shortest 0.674552  longest 0.674622  spread 0.000071 d (0.1 min)  by half-spread 0.6746  by spread 0.6746
titan       shown 15.9455    trips 78  shortest 15.945491  longest 15.945522  spread 0.000031 d (0.0 min)  by half-spread 15.94550  by spread 15.9455
```

READING IT. Twenty moons' trips differ by under 2.5 minutes. The Moon
(27.23 to 27.45 days), Hyperion (21.16 to 21.42) and Phoebe (549.2 to
552.2) vary most, and each rounds to three figures by the Report test on
half its spread (27.3, 21.3, 550). So three figures hold for any single
trip of all 23. Tony's ruling, the same day: "Yes", a moon's period
shows three figures (orbital_period.VISITOR_PERIOD_FIGURES).

A SMALL DISAGREEMENT, NOT CHASED. The mean of the crossings and
once_around.py's slope differ in the fourth figure for Mimas (0.94250
against 0.9424), Prometheus (0.61300 against 0.612987) and Thebe
(0.6746 against 0.67454): moons with an eccentric orbit whose closest
point turns fast. Over 80 trips the closest point moves, so the place
where a trip is counted from shifts against it, and two ways of
averaging take that shift differently. At three figures neither shows.

JPL'S TABLE OF MEAN PERIODS IS NOT THIS PERIOD. JPL SSD, "Planetary
Satellite Mean Elements", https://ssd.jpl.nasa.gov/sats/elem/sep.html,
downloaded 2026-12-04, column P(days), against the once-around figure:

```
phobos     table 0.3187     ours 0.318910   apse-turn implied  1.325 yr   table Papsis 1.1 yr
io         table 1.762732   ours 1.76914    apse-turn implied  1.332 yr   table Papsis 1.333 yr
europa     table 3.525463   ours 3.5512     apse-turn implied  1.332 yr   table Papsis 1.394 yr
amalthea   table 0.499918   ours 0.498179   apse-turn implied  0.392 yr   table Papsis 0.196 yr
thebe      table 0.676105   ours 0.67454    apse-turn implied  0.798 yr   table Papsis 0.398 yr
prometheus table 0.615878   ours 0.612987   apse-turn implied  0.358 yr   table Papsis 0.357 yr
pandora    table 0.631369   ours 0.628501   apse-turn implied  0.379 yr   table Papsis 0.379 yr
```

The other sixteen agree with the table within 0.02 percent (Ganymede
and Hyperion the widest, 0.015 and 0.016 percent). Where they differ, 1/P(table) - 1/P(ours)
gives the period of a turning: for Io, Prometheus and Pandora it is the
table's own period of the apsides, the turning of the orbit's closest
point. So for those moons the table's P counts from the closest point to
the closest point, and the gap is a different count, not an error in
either. This explains the "0.5 percent, not explained here" of the
Saturn fold's Part 3 for Prometheus and Pandora. Europa, Amalthea and
Thebe come near the table's turning but not to it (Amalthea's and
Thebe's at twice it); not chased. The table is therefore no yardstick
for how many figures the once-around period shows.

Written December 4, 2026 with Anthropic's Claude Opus 5.5, the Saturn
fold's build session (L-558, Part 4).
