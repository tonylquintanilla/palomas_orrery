<!-- Doc-Kind: hand | Build brief, orrery only (L-621, L-547, L-562, L-612): a past date never replaces the saved orbit; the hover's sentences in bullets and short distances in kilometers; JPL's files listed, checked, and the centers' dates stored. Carries the Code session's prompt. -->
# Brief: the saved orbits guarded, the hover's sentences, and JPL's files made visible

Built on orrery e54b1348fd968b32f9f9b3214decce7fd97828a5 at
https://github.com/tonylquintanilla/palomas_orrery and website
26d4a3ebb4dcc6279fd9be70608db2ecef46bcec at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch main),
both read live Jan 1, 2027. NOT IN THAT COMMIT when this was written: this
brief, and the ledger, Where We Are and handoff that go with it.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    website
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

ORRERY ONLY. Three parts, in this order. If the session runs long, stop after
Part 2 and close; a fresh session takes Part 3 after the push. Written by a
coordinating session (Claude Opus 5.6, no code).

## Tony's rulings (Jan 1, 2027)

- 22:17, to the session on JPL's files, Parts 1 and 3: "yes. thanks."
- 22:15: "i'm not against data files storing jpl answers, just against them
  being invisible. i would not know what small body solutions does. is there a
  checker tool to verify them periodically?"
- 23:12, of the hovers: "can we add bullets to the other sentences too?"
- 23:25: the spacecraft's two uncertainty lines, "please correct"; kilometers
  under a million, "approved"; the window's date, "please update this date
  whenever you update palomas_orrery.py"; bullets for every body's hover and
  plain kilometers under a million, "yes".

## Part 1: a past date never replaces the saved orbit

TODAY: `osculating_cache_manager.get_elements_with_prompt` saves what it
fetches for the PLOT'S date. Yes at a 1991 plot put Gaspra's 1991 orbit where
today's was, and the export carried it. Three records had to be mended on Jan 1.

BUILD: when the plot's date is more than a day from today (UTC), past or
future, a fetched orbit is used for that plot and never saved.

- The plot's other readers (the hover's period, the drawn ellipse, its markers)
  must get the same record the plot fetched. Map them first. The next plot at
  today's date must not pick it up.
- The box, for such a date (words proposed; Tony reads them at his look):
  "Your plot is for October 29, 1991. Fetch Gaspra's orbit for that date from
  JPL? It is used for this plot only. Today's saved orbit does not change."
  No keeps its present meaning. At today's date the box stays as it is.
- Map every other writer of `data/osculating_cache.json`. A comet's plot was
  seen to save a record at its perihelion date without asking: report what it
  is for, and leave it unless it can move a served record's date.
- SECOND LINE: the export refuses, by name, a served record dated more than 3
  days from the day it was fetched. All 111 pass today. Menoetius (2033-03-02,
  fetched 2026-01-30) is not served; name it, do not fail on it.

## Part 2: the hover

1. BULLETS. Every sentence of a body's hover gets one bullet, the mark "-", its
   second line indented, in every body's hover. A line of data gets none:

       Distance from Center: 2.59280414 au (387.877979 million km)
       Velocity: 60,540 km/hr (16.816 km/sec)
       - This distance is rounded to JPL's uncertainty for Gaspra's position on
         this date, at three standard deviations.
       - The speed is shown to the meter per second; JPL's uncertainty in its
         velocity is finer.
       Orbital period: 3.284 years (1199.5 days)
       - Around the Sun, from JPL Horizons, fetched 2027-01-02 UTC.

   No word changes. Use `planet_visualization_utilities.bullet_lines`. The
   sentences come from `position_accuracy` (`_distance_sentence`, `SPEED_WORDS`,
   `accuracy_lines`, `orbit_accuracy_lines`) and
   `orbital_period.period_hover_lines`; the orbits' and apsis markers' hovers
   share them (`idealized_orbits.py`, `apsidal_markers.py`) and follow. NOT
   here: a body's own words after "Horizons: <id>", which wait for L-612 (short
   boxes). The tests that match these lines change with them.
2. KILOMETERS UNDER A MILLION. A distance under 1,000,000 km prints in
   kilometers: Rosetta "1,566 km", DART "514,100 km", not "0.001566 million km".
   The number of figures does not change. The rounded figure decides: 999,960 at
   four figures is 1.000 million km. Zero prints "0 km". One place makes the
   text, `position_accuracy._million_km_text`; "0 million km" is also typed in
   `_pair_text`, `km_text` and `orbit_km_text`. This amends the display rule
   "EVERY DISTANCE IN MILLIONS OF KILOMETRES" (provenance-discipline), which is
   corrected in its skill by L-522's session, not here. The other printers stay
   on L-562.
3. A SPACECRAFT FROM AN ASTEROID. DART from Didymos prints "JPL's own
   uncertainty for this position is not yet included." Run Jan 1: that is the
   CENTER's reason (`why_name` Didymos), not DART's; `_combine` puts a figure
   not fetched first, whichever side it is on. JPL states none for the
   spacecraft, so fetching the asteroid's would not give one. So where either
   side is a spacecraft, its own approved sentence wins: "Taken from JPL's path
   and shown to four figures. JPL states no uncertainty for this distance.", and
   the speed's "JPL states no uncertainty for it." The same order for a body
   whose uncertainty JPL states as none is not ruled: name such pairs in the
   handoff.
4. THE WINDOW'S DATE. `root.title("... Updated: January 26, 2026")` in
   `palomas_orrery.py` takes the day of this build, and from now on the day of
   every edit to that file. A comment above the line says so. A CHECK holds it:
   when `palomas_orrery.py` differs from the last commit, its title must carry
   today's date (Chicago); when it does not differ, the check says that it had
   nothing to compare. `star_visualization_gui.py` has the same old line; left.

## Part 3: JPL's files, visible and checked

Ten files in `data/` hold JPL's answers. Seen Jan 1:

| File | What it holds | Oldest answer |
|---|---|---|
| `osculating_cache.json` | each body's orbit and period | 2025-11-19, Voyager 1 |
| `small_body_solutions.json` | how stretched each small body's orbit is; decides path or orbit | 2026-12-05 |
| `path_plans.json` | how each spacecraft's and open comet's path is drawn | 2026-12-25 |
| `horizons_confirmations.json` | the day each served body's number, name and period were last agreed with JPL | 2026-12-10 |
| `horizons_unserved_confirmations.json` | the same for bodies the website does not serve | 2026-11-22 |
| `spacecraft_sheets.json` | each spacecraft's page at JPL | 2026-12-11 |
| `horizons_solutions.json` | which solution JPL serves, asked every run | 2027-01-02 |
| `close_approach_cache.json` | JPL's lists of close passes | 2026-03-04 |
| `earth_pole_cache.json` | Earth's axis on given dates | 2026-09-24 |
| `satellite_ephemerides.json` | moons' orbits, made by `create_ephemeris_database.py`; no reader found | 2025-06-26 |

1. THE LIST. One table in the code, a row for each file: what it is for, in
   plain words; what reads it; how often it is asked again; its age limit, or
   "none" with the reason. `data_inventory.py` prints it at the top of
   `DATA_INVENTORY.md` with each file's oldest answer, by name.
2. THE CHECK. One offline row in the maintenance run, over that table. Red by
   name for: a file past its limit; a file missing or unreadable; a JPL file in
   `data/` with no row. An old answer the website is not sent is named with its
   age, not red. It does not repeat a check that exists; it says which one holds
   each file. Its button goes on the dashboard, or Dashboard parity goes red.
3. THE CENTERS' DATES, in a file of their own, with a row in the table. First
   and last date for each of the 84 centers, asked of JPL again on the 30-day
   cycle, a few each run. METHOD: the Sun asked from each center far outside its
   dates; JPL's refusal names the limit. The five typed `center_dates` move into
   the file and off the entries. A center that stops answering, or whose last
   date is within 30 days, is named red (Didymos ends June 30, 2027). The red
   line under the menu shows only where the span is under about 150 years; the
   refusal in words holds for every center.
   MEASURED JAN 1, to hold the first run to: Leucus, Orus, Eurybates, Polymele,
   Dinkinesh, Donaldjohanson 2021-10-17 to 2033-03-12; Eris, Dysnomia, Orcus,
   Vanth, Quaoar, Weywot 2000-01-01 to 2030-01-01; the Orcus-Vanth center
   1999-12-02 to 2030-01-31; Arrokoth 1993-12-26 to 2034-01-07; Patroclus,
   Menoetius and their center 2000-01-02 to 2050-11-30; Pan, Prometheus, Pandora
   1949-12-27 to 2050-01-09. Longer than 150 years: Portia, Bennu, the Lagrange
   points, the other moons and planets. No limit found near the years 1400 and
   2900: the Sun, Mercury, Venus, Earth, the Moon, 3 and 9.
4. JPL'S REASON. When JPL refuses a center for a reason the dates do not
   explain, the box and the status line give JPL's own words.
5. "ORBITAL PARAMETER VISUALIZATION" asks with the center's `id`, not its
   `center_id` (`open_orbital_param_visualization`); mend it.

The center numbers and dates do not go in the export yet: that comes with the
first asteroid encounter (L-529 (guided encounters)).

## Checks

- A planted fault for each, caught by name: a 1991 orbit saved; a served record
  dated 1991 in the export; a sentence with no bullet, and a data line with one;
  "0.001566 million km"; DART from Didymos with "not yet included"; the file
  edited and the title's date old; a JPL file with no row; one past its limit; a
  center past its last date.
- The maintenance run, the throwaway copy and the live dispatch
  (agentic-pre-test). The export changes only by its ordinary refreshes.
- EVERY new sentence a person can read is listed in the handoff.
- TONY'S LOOK: Gaspra with Galileo, October 29, 1991, answering YES, then
  today's date, where Gaspra's period still reads 1199.5 days; a planet, a moon
  and an asteroid's hover; DART from Didymos and Rosetta from Steins; the
  window's date; the top of `DATA_INVENTORY.md`.

No skill is bumped here: the two rules this makes are on L-423 (the maintenance
list) for their skills' next versions. Skills: orrery-coding-conventions,
horizons-orbital-mechanics, provenance-discipline (A Computed Position, What a
Visitor Reads), safe-file-editing, agentic-pre-test.

Ledger review, Jan 1, 2027: L-621 (JPL's files), L-547 (centers unchecked),
L-562 (the other distance printers), L-612 (short boxes). Searched: "data file",
DATA_INVENTORY, close_approach_cache, "million km", center_id. Left out: L-512
(the old path cache, its own job), L-580 (only names a data file).

## Starter prompt

> The work is in the orrery repository. Read CLAUDE.md, then build
> documentation/COORD_L621_hover_and_jpl_files_brief_20270101.md, orrery only,
> its three parts in order. Map every writer and reader of the saved orbits
> before you change Part 1. If the session runs long, stop after Part 2. Write a
> closing handoff, and do not commit.

Written January 1, 2027 with Anthropic's Claude Opus 5.6.
