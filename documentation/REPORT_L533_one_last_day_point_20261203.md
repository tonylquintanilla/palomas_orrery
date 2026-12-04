<!-- Doc-Kind: hand | The website's night #83 (Dec 3 2026), red on Curve error: why Comet West failed, the fix Tony ruled (each comet on an open path serves one point on its span's last day), and the runs that show it green. Under L-533 (every path to its last day). Build report, Claude Code session. -->
# Night #83: one point on each comet's last day (L-533), December 3, 2026

Built on orrery 1deb5b4d04ae10e621be7b715c69fe5c10013542 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website d5742a0014f85a097ec8853b3a1e0fd55b80ff92 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read 2026-12-03 at the session's start, clean and equal to
GitHub, with this build's unpushed edits in Tony's website folder.

Type: BUILD REPORT, Claude Code session (Claude Opus 5.5). Ledger and
Where We Are are the coordinating session's.

## The answer

The night went red because one check, Curve error, found Comet West's
point of 23 November 2027 missed by 0.8295 km against a printed error of
0.8222 km (1.009 of it). The cause was the pair of points one minute
apart on the last day of every path (L-533), not anything in Saturn's
push. Each comet on an open path now serves one point on its span's
last day, the later minute. West is 0.519, the other twelve are
unchanged near half their figure, and a night run on a throwaway copy of
the folder as it would be committed went green.

## Why West, and not the other twelve

- JPL prints each point's time to nine decimals of a day, about a tenth
  of a millisecond. Across two points a minute apart, that rounding
  tilts the curve the room draws through them
  (`render_spacecraft.position_at`), and at the point two days before
  the tilt is magnified about three thousand times.
- West is 78 AU out, slow and nearly straight, so the curve's own
  printed error at that point is under a kilometre (0.82 km). Half a
  kilometre of tilt was enough. The other twelve comets' figures there
  are 17 km to 4,700 km, and the same tilt hid under them.
- Measured: with the served times set to their exact minutes, West's
  miss there falls from 0.83 km to 0.29 km (0.34 of its figure); no
  other comet's moves by more than a few percent.
- It crept a few percent a night because each night's new daily point
  sits a day nearer the end; left alone, West reached 2.0 within 60
  nights (JPL's own daily answers, rolled forward).
- Points inside the year-long gap made it worse, which is why the rule
  is not that: a point every 7, 28 or 91 days took West to 3.8 to 9.0
  and McNaught, Oumuamua, Borisov 2I and ATLAS 3I past 1 as well. Gap
  points shrink the figure; the pair's magnification stays.

## What changed (website folder, unpushed)

- `tools/gallery_cache_builder.py` (3 edits): `served_last_day`, called
  in `build_position_file`, serves one point on an open-path comet's
  span's last day, the later of the two minutes, and prints each drop
  ("[LAST DAY] west: served one point on its span's last day; the minute
  before (2027-11-25 00:00) stays in the raw archive only"); the module
  docstring stamped.
- JPL'S SAVED ANSWER STAYS WHOLE: the raw archive
  (`data/solar-system/raw/vectors/<slug>.json`) keeps both minutes; only
  the served positions file drops the earlier. `path_has_last_day` reads
  the archive, so the day is not asked again. No new question to JPL.
- `tools/test_gallery_cache_builder_offline.py` (3 edits): four checks.
  A first build answered by the minute: each of the 13 comets serves one
  point on its last day and its archive keeps two; Voyager 1 keeps its
  pair. A stand-in shaped like Comet West, its times printed as JPL
  prints them, passes Curve error's own test (0.503). PLANTED FAULT: with
  the rule off, Curve error catches the pair's rounding by name (1.683;
  "JD 2461732.5007: missed by 0.3482 km, printed by 0.2069 km").
- `CACHE_BUILDER_AS_BUILT.md` (1 edit): a new paragraph under A
  Spacecraft Is Fetched by Its Plan.
- The check (`tools/test_curve_error.py`) and `position_at` are not
  touched, by Tony's ruling.

Each comet, raw points, served points, worst held-out miss over its
printed error, on the rebuilt cache:

| Comet | Raw | Served | Worst |
|---|---|---|---|
| west | 65 | 64 | 0.519 |
| mcnaught | 62 | 61 | 0.524 |
| tsuchinshan_atlas | 59 | 58 | 0.516 |
| wierzchos | 60 | 59 | 0.510 |
| atlas_2024_g3 | 53 | 52 | 0.512 |
| c2025_k1 | 59 | 58 | 0.510 |
| c2025_k1_b | 57 | 56 | 0.528 |
| c2025_k1_d | 57 | 56 | 0.528 |
| panstarrs_2025_r3 | 61 | 60 | 0.508 |
| borisov_2025_v1 | 59 | 58 | 0.511 |
| oumuamua | 52 | 51 | 0.540 |
| borisov_2i | 44 | 43 | 0.512 |
| atlas_3i | 39 | 38 | 0.542 |

## The runs

1. The builder's offline suite: PASS, 668 checks, 0 failures (664
   before, plus the four above).
2. Tony's served cache rebuilt against JPL: builder exit 0, the swap ok,
   13 "[LAST DAY]" lines.
3. The website's maintenance run: 55 of 55 gating checkers passed. Its
   pull rows brought the orrery's export at 1deb5b4d (Saturn's) into the
   folder after the build, so the builder ran again from that config and
   the maintenance run again (pulls "no change", 55 of 55, Cache in step
   passing), the config and the cache built from it together.
   Curve error: comets on open paths 13 files, 662 points held out,
   worst 0.54 of the figure.
4. The night form on a throwaway copy of the folder as it would be
   committed (a local commit in the copy, pushing disabled):
   "NIGHT RUN: CLEAN -- orrery 1deb5b4d pulled and matched, ... 55 of
   55 gating checkers passed", where night #83 went red. Its commit
   title would start "NOT YET ON THE WEBSITE (11): pan, prometheus,
   pandora, mimas, enceladus, tethys, dione, rhea, hyperion, iapetus,
   phoebe".

## For the ledger, not this build

- SPACECRAFT KEEP THEIR ONE-MINUTE PAIR, so the same magnification sits
  at their paths' last days, where Curve error does not hold them
  (it holds the Lagrange points and the comets on open paths to the
  curve's figure, and capture craft to the chord's).
- A warning in the night's title when a check passes close to its
  limit (West sat at 0.93 to 0.98 from Nov 25 to Dec 3 before it failed, by
  the coordinating session's measurement of the committed nights).
- A failed check holding one body instead of stopping the night.
