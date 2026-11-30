<!-- Doc-Kind: hand | The facts for the design talk on Jupiter's fold (L-558, the folds after Mars): what the orrery holds, what the website serves, what Mars's fold set as standard, and what is not measured. Rules nothing. -->
# Survey: Jupiter's fold, the facts before its design talk (L-558)

Built on orrery 638401f9b5f910ac937f111b9e4ab149394e3fb7 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 5f714b25528810bf5e93d93552f5fe5aee0ccfae at
https://github.com/tonylquintanilla/tonyquintanilla.github.io, both read
live on November 30, 2026, 08:40 Chicago.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written November 30, 2026 by a coordinating session (Anthropic's Claude
Fable 5.2), no code. Every figure below was read from a file this
session, and the file is named. This session could not reach JPL, so
nothing here is a fresh answer from JPL; section 6 names what was not
measured.

## 1. The short of it

- The orrery's list holds eight moons of Jupiter. None is prepared for
  the website: the website can only serve an entry that has a `'key'`,
  and none of the eight has one.
- The website serves Io alone under Jupiter, as an orbit with no words,
  no link, no period and no accuracy row.
- "To standard" has a worked example: Phobos and Deimos (L-514 (the Mars
  room)), two sessions, the orrery first and the website after.
- The talk has to rule which moons, and NASA's sentence for each.

## 2. What the orrery holds

Read from `celestial_objects.py` (the Jupiter block, lines 1392 to 1433)
and `data/osculating_cache.json`. The distance is JPL's osculating
semi-major axis around Jupiter's centre (@599), as cached; a Jupiter
radius is `JUPITER_EQUATORIAL_RADIUS_KM` = 71,492 km (`constants_new.py`).

| Moon | Horizons id | Distance, km | In Jupiter radii | JPL last asked | Period typed in the entry |
|---|---|---|---|---|---|
| Metis | 516 | 128,879 | 1.80 | 2026-06-04 | 0.295 days |
| Adrastea | 515 | 129,873 | 1.82 | 2026-06-04 | 0.298 days |
| Amalthea | 505 | 181,993 | 2.55 | 2026-06-04 | 0.498 days |
| Thebe | 514 | 222,392 | 3.11 | 2026-06-04 | 0.675 days |
| Io | 501 | 422,033 | 5.90 | 2026-11-29 | 1.77 days |
| Europa | 502 | 671,322 | 9.39 | 2026-06-04 | 3.55 days |
| Ganymede | 503 | 1,070,560 | 14.97 | 2026-06-04 | 7.15 days |
| Callisto | 504 | 1,883,367 | 26.34 | 2026-06-04 | 16.69 days |

- These eight are the only Jupiter moons in the list (a search for every
  id from 500 to 599 finds Jupiter and these eight).
- No `'key'` and no `'horizons_name'` on any of the eight. The orrery's
  export (`data/objects_export.json`, 110 objects) carries three moons
  only: the Moon, Phobos and Deimos.
- The words are typed, not NASA's. Each entry says "Horizons: <id>.
  Jupiter orbital period: <figure> Earth days", with no source for the
  figure. For Mars the typed periods came out (Tony's rulings of Nov 14).
- The links: Io, Europa, Ganymede and Callisto each point at their own
  NASA page. The four inner moons share one page,
  https://science.nasa.gov/jupiter/jupiter-moons/.
- Each of the four large moons carries a stray code comment asking
  "instead of 501 use 59901?" (and the like). Nothing answers it.
- Only Io has a period fetched from JPL: 1.7713729 days around Jupiter's
  centre, fetched Nov 29, changing by 0.000039 days over a year
  (`data/osculating_cache.json`, Io's `period`). The typed 1.77 agrees
  with it. The other seven have typed periods only.
- JPL answered all eight around Jupiter's centre when each was last
  asked (the cache's `fetched` dates in the table).

## 3. What the website serves

Read from `data/objects_config.json` and
`data/solar-system/coverage_index.json` at website 5f714b25.

- Jupiter: its symbol, its period (11.87 years), NASA's sentence, and
  three features (`ring_system`, `radiation_belts`, `orientation`). Its
  opening is set: nothing drawn but the symbol, moons off.
- Io: the only entry whose parent is Jupiter. Its orbit is fetched each
  night around @599 (last: 2026-11-29, 22:55 UTC). It has no
  description, no link, no period and no accuracy pointer. This is the
  leftover on Where We Are's Deferred list (L-515 (one nested tree)).
- Spacecraft served that bear on Jupiter: Juno, JUICE, Europa Clipper
  and Galileo. Juno's entry is centred on the Sun in the config.
  Europa Clipper is served; Europa is not.

## 4. How finely a box could print (L-560 (a digit is earned))

- The four large moons: Tony ruled class evidence of 10 km for them
  together (L-560's note of Nov 28, 10:36). It is not stored on a row
  yet (L-564 (the ruled sources not yet stored)). `constants_new.py` has
  rows for Jupiter itself and for Phobos and Deimos, none for a moon of
  Jupiter.
- The page's own error. The night measures how fast each served orbit
  drifts from JPL (the coverage index's `trust`, built Nov 29):

  | Moon | Drift, degrees a day | Trusted either side of its elements |
  |---|---|---|
  | Phobos | 0.096 | 0.040 days |
  | Moon | 0.0268 | 3.37 days |
  | Io | 0.0262 | 0.22 days |
  | Deimos | 0.0047 | 0.158 days |
  | Titan | 0.00049 | 1.99 days |
  | Charon | 0.00026 | 0.80 days |

  The ledger records that drift takes Io to three figures a day after
  its elements (L-564, from L-560's note of Nov 28, 23:20).
- The seven moons not served have no drift measured. The night measures
  it when a body is added. Phobos, whose period is 0.3192 days (7.66
  hours), is the nearest served comparison to Metis and Adrastea;
  whether Jupiter's inner moons drift faster is not known.
- JPL's ephemeris file for Jupiter's moons, JUP365 (Tony's copy,
  `papers/JUP365 Satellite Ephemeris with Jupiter barycenter.txt`),
  lists bodies 501 to 505, 514, 515, 516 and 599: all eight moons are in
  the one file. A search of it for "accuracy" and "uncertainty" finds
  only a remark about the planets' file DE441. So no evidence is in hand
  for the four inner moons, and by the rule they would print on the
  fallback: four figures, or fewer where the drift takes them.

## 5. What "to standard" meant for Mars

From `COORD_L514_orrery_moons_brief_20261114.md` and
`COORD_L514_website_moons_brief_20261115.md`.

The orrery session, per moon:
- a `'key'`, and JPL's name as JPL's lookup answers it;
- NASA's own sentence in the NASA: "..." form, with the moon's NASA page
  as the link. Tony picked each sentence himself, from numbered choices;
- the typed period out; the period fetched around the planet's centre
  (L-150 (trusting a near-equal pair) is why not the barycentre);
- one accuracy row in `constants_new.py`, cited to its source;
- the export and the maintenance run, green.

The website session, after a night carried the export:
- an entry in `data/objects_config.json` in Io's shape; the mirror
  writes name, sentence, link and period;
- an accuracy pointer to the row; the cache built for the new bodies;
- the fold lists the moons nearest first, all off at opening;
- the checks and the walk updated; a tap near the planet measured;
- Tony's phone look.

Two lines every fold's brief carries (L-558's note of Nov 27): the
walk's expectations are updated in the same sitting (L-545 (checks that
wait to be remembered)); a build split across both repositories is not
checked until a whole night has run on a copy holding both halves
(L-554 (JPL's sentence when a path is a prediction)).

## 6. Not measured, by name

- JPL was not asked today: each moon's lookup name, its period around
  @599, and which ephemeris Horizons now serves it from.
- The drift of the seven moons not served.
- NASA's pages for the eight moons: no sentence was read or proposed.
- How far each moon's marker sits from Jupiter's on a phone, and what a
  tap picks there.
- The radii of Jupiter's drawn rings and belts, so where each moon's row
  falls among the shells is not worked out.

## 7. For the talk to rule

1. Which moons. The four large ones; all eight; or the four large now
   and the four inner with Jupiter's rings at the build-out. Bearing on
   it: the inner four sit at 1.80 to 3.11 Jupiter radii, have no page of
   their own in the orrery's entries, and have no accuracy evidence.
2. NASA's sentence for each moon chosen, as for Phobos and Deimos.
3. Whether Io's 10 km row (L-564) is built with this fold.
4. What rides along: L-565 (the drawer's fold arrows, larger); "velocity"
   over "speed" (L-562 (the other distance printers)); the view centred
   on Jupiter missing from the shared link (L-515 (one nested tree)).
5. Two sessions as Mars had, or another shape.
