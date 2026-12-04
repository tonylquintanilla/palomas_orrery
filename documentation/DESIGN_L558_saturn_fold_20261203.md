<!-- Doc-Kind: hand | Design record of Saturn's fold (L-558, the folds after Mars), Dec 3 2026: the measured slip of all 13 moons (Part 1), every ruling of the talk (Part 2) with what was read for it, NASA's sentences picked, the ring moons' sentence approved and tested, the leftover text to remove, and what Parts 3 to 5 build. A Claude Code design/build session; no code yet. For the coordinating session's review before Part 3. -->
# Design record: Saturn's fold (L-558), December 3, 2026

Built on orrery 00ced0341986a74f7ee353d46ca240e808e53274 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website d5742a0014f85a097ec8853b3a1e0fd55b80ff92 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read 2026-12-03 at the session's start: each folder's HEAD
equal to GitHub's, git status clean except Tony's run record copy
(`documentation/WHERE_WE_ARE_12-3-26_1034_run_record.md`).

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: CLAUDE CODE DESIGN/BUILD SESSION (Claude Opus 5.5), held by
`documentation/COORD_L558_saturn_fold_brief_20261203.md`, Parts 1 and
2. Tony chose this way on Dec 3 ("design/build", his run record).
The skills read are the repository's copies (a Code session compares
nothing; the coordinating review of 16:19 compared all 12 installed
copies with the repository's and cleared the four reinstalled on Dec
2): provenance-discipline 2.43,
horizons-orbital-mechanics 1.22, gallery-cache-builder 1.26,
interactive-exhibit 1.48, orrery-coding-conventions 1.17,
ledger-and-session-records 1.25, safe-file-editing 1.15,
agentic-pre-test 1.4; read in the parts this talk needed, in full
before each build part.

Times are Chicago. Tony's words are quoted as typed. Rulings whose
minute was not read off the clock carry the bracket the clock gives.

## 1. The measure (Part 1)

THE INSTRUMENT. A script outside both repositories
(`C:\Users\tonyq\AppData\Local\Temp\claude\s\463639958926\scratchpad\measure_saturn_slip.py`,
its output `saturn_slip.json` beside it) imports the website's
`tools/gallery_cache_builder.py` and runs its own functions on each
moon, given a row shaped like Titan's served one (`majorbody`, centre
`@699`): `fetch_elements`, `build_osculating_block`, `measure_trust`
(which asks the miss's moments in its own question) and
`add_miss_and_series` (method `page_place_vs_jpl_v1`; for a body over
2.4 degrees, the hourly orbits and 15-minute positions over 72 hours,
and the widest spacing that stays inside the limit). One orbit moment
for all: JD 2461377.5 (Dec 3, 00:00 UTC), the moment of the served
index at website d5742a00. Nothing in either repository was written;
both folders' git status was read again after the run.

THE CONTROL. Titan alone first: 28.838806434374693 km, 0.0005890061
degrees, distance 26.03480484852605 km, orbit print af6f42f7fa0de819;
the served index's Titan `miss` at d5742a00 holds the same four
values. So the instrument measures what the night measures.

THE TABLE, all 13 by name, nearest first. Degrees are of the moon's
own orbit seen from Saturn; "distance" is the miss in distance from
Saturn's centre.

| Moon | a, km | One day on | Two days on | Over 2.4? | Spacing | Worst at spacing |
|---|---|---|---|---|---|---|
| Pan | 134,264 | 16,096 km, 6.88 deg; 804 | 29,062 km, 12.4 deg; 1,316 | yes | 12 h, 7 orbits | 1.33 deg, 3,382 km; distance 1,295 |
| Daphnis | -- | JPL: "No ephemeris for target "Daphnis" after A.D. 2018-JAN-17" | | | | |
| Prometheus | 140,028 | 14,173 km, 5.79 deg; 1,153 | 25,192 km, 10.3 deg; 571 | yes | 12 h, 7 orbits | 1.07 deg, 2,862 km; distance 1,191 |
| Pandora | 142,346 | 13,318 km, 5.35 deg; 1,170 | 24,167 km, 9.78 deg; 325 | yes | 12 h, 7 orbits | 0.98 deg, 2,686 km; distance 1,150 |
| Mimas | 186,027 | 6,157 km, 1.93 deg; 73 | 12,359 km, 3.88 deg; 172 | yes | 12 h, 7 orbits | 0.22 deg, 898 km; distance 553 |
| Enceladus | 238,408 | 4,184 km, 0.997 deg; 415 | 6,703 km, 1.61 deg; 720 | no | -- | -- |
| Tethys | 294,974 | 2,146 km, 0.401 deg; 579 | 3,783 km, 0.735 deg; 36 | no | -- | -- |
| Dione | 377,652 | 831 km, 0.111 deg; 395 | 2,679 km, 0.405 deg; 275 | no | -- | -- |
| Rhea | 527,275 | 175 km, 0.0111 deg; 143 | 971 km, 0.0946 deg; 427 | no | -- | -- |
| Titan | 1,221,964 | 6 km, 3.26e-05 deg; 6 | 29 km, 0.000589 deg; 26 | no | -- | -- |
| Hyperion | 1,486,404 | 22 km, 0.000656 deg; 12 | 88 km, 0.00292 deg; 41 | no | -- | -- |
| Iapetus | 3,558,701 | 22 km, 3.62e-05 deg; 22 | 91 km, 0.000101 deg; 90 | no | -- | -- |
| Phoebe | 12,914,421 | 24 km, 0.000119 deg; 9 | 97 km, 0.000452 deg; 47 | no | -- | -- |

Four of the twelve JPL answers are over the limit, each coming inside
it at the widest spacing, 12 hours; none comes near the one-hour
ceiling. The
nearest under the limit on one orbit is Enceladus, 1.61 degrees. LIMITS:
one night; the spacing is chosen again every night. The brief's
estimate from memory came out close, and nothing rests on it.

## 2. The rulings (Part 2)

1. WHICH MOONS. Daphnis first (Tony, after the table: "I believe the
   orrery draws it from stored elements. We may do this separately
   later not in this build."). READ, and said to him: the orrery does
   not draw Daphnis from stored elements; it places one marker at a
   typed semi-major axis (`idealized_orbits.py`, line 1525, 0.0009124
   au) named "no current ephemeris", with a hover of typed facts
   (line 1529). Both stay as they are; Daphnis is out of this build.
   **RULED (by 14:44): "A"**, all twelve JPL places: Pan, Prometheus,
   Pandora, Mimas, Enceladus, Tethys, Dione, Rhea, Titan, Hyperion,
   Iapetus, Phoebe. Said to him first: the drawer lists each as its
   own row and nothing ticks several at once, and Go To fits one
   body's orbit (interactive-exhibit, The Solar System room's drawer),
   so Phoebe at 13 million km crowds no inner moon.
2. WHICH SHELLS. READ: the website serves Saturn's `ring_system` (D to
   E ring, the E ring 180,000 to 480,000 km) and `orientation`;
   Jupiter's served shells have been served since July 21, 2026
   (website c5c9ea09), so its fold added none. **RULED: "A"**, no new
   shell; Saturn's shells follow as their own step ("each opening with
   its moons, with shells after", the road's order of Nov 5).
3. THE WHISKERS. Worked out from the measure, not tried on a page:
   each side of the dot, with that moon's orbit filling a phone
   (radius about 180 pixels), Enceladus about 5 pixels, Pan 4,
   Prometheus and Pandora 3, Tethys 2, Mimas and Dione 1, the rest
   none. **RULED: "B"**: a true-size arc, drawn only when a few pixels
   long at the zoom shown, built in Part 4 as a TRIAL on a scratch copy
   of the page, looked at by Tony at phone size before he rules it in
   or out; out, it is never built into the page. In, the page says in
   plain words that it is the most the moon may be off over two days,
   along its path only. A fixed smallest size (C) was advised against
   and not chosen.
4. THE RING MOONS' PREDICTION, found during the talk. READ: JPL's
   satellite page (https://ssd.jpl.nasa.gov/sats/ephem/ and its
   `files.html`, read 2026-12-03 by a web tool) lists SAT415 (file
   `180927AP_RE_90165_18018.bsp`, 1990-06-14 to 2018-01-18) for Pan,
   Prometheus, Pandora and Daphnis among others; its reference 17,
   R. A. Jacobson (2018), "Rock ephemeris file from fit to all Cassini
   data -- SAT415", personal communication to Horizons/NAIF. JPL still
   answers the three for 2026, labelled `{source: sat415_merged_DE437}`
   (asked 2026-12-03); Pan's header: "Solution fit to Voyager and
   Cassini data." Neither the page nor the header says how JPL carries
   them past 2018, or how well. SAT441 (file `sat441l.bsp`, 1749-12-30
   to 2250-01-06) covers Mimas, Enceladus, Tethys, Dione, Rhea, Titan,
   Hyperion, Iapetus and Phoebe, reference 36, Jacobson (2022), AJ
   164:199; Horizons names `sat441l` for all nine. That settles the
   question L-564 carried for Titan's row: the file JPL serves is the
   one its page lists under SAT441. **RULED (about 15:14): "A and (1)
   as recommended"**: the three stay, each box carrying the sentence of
   item 7; and in the whisker trial they get NO whisker, since a
   whisker would show only the page's part of the error and could be
   read as the whole. Worked out for him first with the website's own
   box code (`gallery/solar_system_figures.js`, `earnedCount`,
   `pairText`, `aboutKm`) at today's miss: Pan "0.134 million km
   (0.000897 au)" with "drawn within about 3,400 km", Prometheus 0.140
   and about 2,900, Pandora 0.142 and about 2,700; three figures each,
   set by the page's own miss, so the four-figure fallback never
   governs. The same code gives Metis two figures and no second
   number, as the website shows today (the check on the working).
5. THE ACCURACY ROWS. Tony asked whether Titan's 10 km reading of Nov
   28 is what this session would recommend, or too coarse. Answered:
   it is right and errs the cautious way; Table 13's radial 261 m at
   one sigma (2033) earns about 1 km at three, and Figure 14's up to
   about 20 km along the orbit against an independent ephemeris (read
   by eye on Nov 28; not of the distance) says the table may be
   optimistic, so the step to 10 km is a judgment, made coarse. It
   changes nothing printed: at 1,221,964 km the page's own miss (26 km
   on Dec 3, 38 on Dec 2) gives five figures, "1.2220 million km";
   10 km alone would give six, 1 km seven (the website's own code).
   **RULED: "A"**: Titan's row is built as ruled Nov 28 (L-564), and
   each of the other eight SAT441 moons gets a row read the same way:
   Table 13's radial figure at three sigma, the later column (about
   2033), one place coarser (amended in section 4: the larger of the
   two columns). Section 4.8 notes that Mimas's, Hyperion's
   and Phoebe's radial figures vary more; the later column is taken
   for them as for the rest. READ IN PART 3 AND SHOWN TO TONY, EACH
   FIGURE, BEFORE IT IS STORED. Pan, Prometheus and Pandora have no
   row; they print on the page's miss with item 7's sentence.
   For nearly every moon the page's miss sets the figures; a row's
   work is that the box cites JPL's published paper instead of saying
   no source was read.
6. NASA'S SENTENCES. Each page read 2026-12-03 by a web tool, the
   sentence quoted as it returned it; the build reads each again, word
   for word, before typing it. Curly apostrophes become plain ones; the
   one em dash becomes " -- " (ASCII only). Sentences giving a
   distance, a period or a size, or leaning on the sentence before,
   were not offered. Rhea's 2008 ring sentence was not offered: from
   memory, not checked, later observations did not confirm the ring.
   Picks, each moon's link its own page:

| Moon | Pick | Sentence | Page, last updated |
|---|---|---|---|
| Pan | 1 | "Pan creates stripes, called "wakes," in the ring material on either side of it." | https://science.nasa.gov/saturn/moons/pan/, Nov 03, 2024 |
| Prometheus | 1 | "Prometheus acts as a shepherding moon, constraining the extent of the inner edge of Saturn's F Ring." | https://science.nasa.gov/saturn/moons/prometheus/, Nov 03, 2024 |
| Pandora | 2 | "Pandora is interesting because it tends to disrupt the F ring, while Prometheus helps to keep the primary ring in place." | https://science.nasa.gov/saturn/moons/pandora/, Nov 03, 2024 |
| Mimas | 1 (was 4; section 4) | "Crater-covered Mimas is the smallest and innermost of Saturn's major moons." | https://science.nasa.gov/saturn/moons/mimas/, May 07, 2025 |
| Enceladus | 1 | "Saturn's moon Enceladus is a small, icy world that has geyser-like jets spewing water vapor and ice particles into space." | https://science.nasa.gov/saturn/moons/enceladus/, Nov 04, 2024 |
| Tethys | 2 | "Tethys has gravitationally locked two smaller moons into its own subsystem -- Telesto and Calypso." | https://science.nasa.gov/saturn/moons/tethys/, Nov 03, 2024 |
| Dione | 1 (was 2; section 4) | "Very fine ice powder (equivalent to smoke) from Saturn's E-ring constantly bombards Dione." | https://science.nasa.gov/saturn/moons/dione/, Nov 03, 2024 |
| Rhea | 1 | "Rhea appeared as a tiny dot to astronomers until the Voyager (1 and 2) encounters in 1980 and 1981." | https://science.nasa.gov/saturn/moons/rhea/, Nov 03, 2024 |
| Titan | 2 | "Titan is the only place besides Earth known to have liquids on its surface." | https://science.nasa.gov/saturn/moons/titan/, Apr 28, 2025 |
| Hyperion | 1 | "Hyperion rotates chaotically, tumbling unpredictably through space as it orbits Saturn." | https://science.nasa.gov/saturn/moons/hyperion/, Nov 03, 2024 |
| Iapetus | 2 | "Iapetus may be sweeping up particles from the more-distant dark moon, Phoebe." | https://science.nasa.gov/saturn/moons/iapetus/, Nov 03, 2024 |
| Phoebe | 2 | "Some scientists think Phoebe could be a captured Centaur." | https://science.nasa.gov/saturn/moons/phoebe/, Nov 03, 2024 |

   Said before he picked: Tethys 2 names two moons the website does not
   show; Phoebe 2's "Centaur" is not explained by the sentence (JPL's
   class word: by provenance-discipline's What a Visitor Reads, a plain
   gloss follows where a visitor first meets it, so the build proposes
   one, sourced, for his word).
7. THE RING MOONS' SENTENCE, drafted, tested on a reader with no
   context (two drafts; the reader understood "a forecast from old
   spacecraft data, and nobody says how good it is", found no
   contradiction with the drawn-within sentence, and preferred the
   second draft), changed on two points it raised. **RULED: "Yes"**:

       "JPL's place for Pan today is a prediction based on Voyager and
       Cassini observations that ended in 2017; JPL does not say how
       far off that prediction may be."

   Prometheus and Pandora take their own names. TO SOURCE BEFORE
   TYPING, on the row the visitor sees: "Voyager and Cassini", JPL's
   header and its reference 17 (item 4); "ended in 2017", NASA's own
   page for the end of Cassini's mission, read in Part 3.
8. THE LEFTOVER TEXT. Each line read today. **RULED (by 16:12): "A"**,
   both groups removed in Part 3, nothing rewritten from memory; where
   the website has sourced words for the body, the orrery takes them
   from the export or goes without; the gap noted.
   THIS FOLD'S OWN: Phoebe's orbit note (`idealized_orbits.py`, line
   1588: "Period: ~550 days | Discovered: 1899"; NASA's Phoebe page
   gives "August 1898"); the note on every Saturn moon's osculating
   orbit (line 1603, "pole RA=40.58 deg"); the typed periods in each of
   the twelve moons' `mission_info` (the settled rule: the time once
   around). NOT TOUCHED: Daphnis's marker and hover (1525, 1529);
   Saturn's shells, the molecular hydrogen layer's Tier-1 among them
   (`saturn_visualization_shells.py`, line 217).
   LEFT BY BUILT ROOMS: (1) the Sun's hover, `hover_text_sun`
   (`solar_visualization_shells.py`, line 814): its figures go; Tony's
   line "I've colored it chlorophyll green in our plot!" stays, a
   drawing choice, not a claim; (2) `perturbation_notes`
   (`idealized_orbits.py`, line 182), the whole dict as one class; (3)
   the Pluto-Charon barycentre's hover (line 2651, "~2,035 km" and
   more); (4) the analytical note on Jupiter's eight moons (line 3956);
   (5) the Moon's osculating note (line 4433, Earth's bulge given as
   the cause of "~19.3 deg/yr"; from general knowledge, the Sun's pull
   is the main cause). Every line set aside as a false alarm is read
   first (L-570's twelve; three were found holding typed figures).
   WITH IT, Tony's "we should do this" (his run record of Dec 3): the
   scanner prints each display string's first words beside its line,
   so a reviewer reads the finding without opening the file (A Report
   Names Its Items: "a coordinate is not a name").
   WHAT TELLS US IT WORKED: the scanner's next run no longer names
   these lines, by file and first words, and names no new one.

## 3. What is built (Parts 3 to 5)

PART 3, THE ORRERY. The twelve moons keyed, nearest first, each with
its NASA sentence and own page, its once-around period (`once_around.py`,
around Saturn's centre), its accuracy row (Titan's of Nov 28; the
eight of item 5, each figure shown to Tony before storing) or, for the
three ring moons, item 7's sentence with its sources; the solution
watch extended to the twelve (`sat441l`, `sat415_merged_DE437`); the
removals of item 8 and the scanner's first words; the export; the
scanner and `orrery_maintenance_run.py`, read green; the report with
its file list. STOP. Tony commits and pushes.
- The website's night with this half alone: it names the new moons in
  its title, "NOT YET ON THE WEBSITE (n): ...", not red (Tony, Dec 1,
  20:26). Titan was served before it was keyed: Part 3's report says
  what the mirror does with it, read from the code.
- Table 13 must be read from `papers/Jacobson_2022_AJ_164_199.pdf`.
  This computer's Python has no PDF reader, and the app's PDF viewer
  would not page to it reliably. Part 3 reads it by rendering the page
  or asks Tony before installing a reader (a download).
PART 4, THE WEBSITE, after a night carries the export: the mirror, the
fold in the drawer under Saturn, the boxes, the panel's citations; the
served cache rebuilt against JPL BEFORE the push (Dec 2's first
review); the whisker trial on a scratch copy, for Tony's look (item 3,
the ring moons without). STOP.
PART 5: Tony's look on his phone; then the coordinating session's
review and close.

## For the coordinating session's review and the ledger

- Daphnis: Tony's "We may do this separately later not in this
  build"; it sits with L-549 (four moons JPL cannot place). Its orrery
  marker is a typed figure.
- JPL carries SAT415's moons past the solution's own stated span with
  no stated accuracy: a class (the moons served from a merged
  prediction), not only these three.
- L-564: SAT441 is the solution served (`sat441l`), Jacobson (2022) its
  reference; Saturn itself from the Sun is served from `sat441l` too
  (the solution watch's record), against the DE430 row.
- Rhea's ring sentence on NASA's page: not checked against a later
  source; recorded only.
- RETROGRADE BY RULE (Tony, Dec 3, after Part 3: "I would prefer the
  general rule"; "yes" to building it as its own piece after Saturn's
  push). "Retrograde" is said wherever JPL's fetched inclination is
  over 90 degrees, and nowhere it is typed. Measured Dec 3: about 20
  orbit hovers in `idealized_orbits.py` print i (Phoebe's and Triton's
  type "retrograde"); 13 descriptions in `info_dictionary.py`, three
  Neptune moons' `mission_info` and about ten comet descriptions in
  `celestial_objects.py` type it; the website's boxes get words through
  the export. Precedent: `orbital_param_viz.py`, line 1007, derives it
  from i. Phoebe's description lost its typed "Retrograde" in Part 3;
  its orbit hover keeps "retrograde" beside i = 172.9 deg.

## 4. After the coordinating review (Dec 3, 16:19 to 17:09)

The review: `documentation/REVIEW_L558_saturn_design_record_20261203.md`.
Tony confirmed to it that the eight rulings read as he gave them
(16:31, "Yes"). He asked this session to put its three points needing
his word to him one at a time, to settle the rest, and to bring only
what changes a ruling.

TONY'S WORD ON THE THREE POINTS
- POINT 1, THE RING MOONS' SECOND NUMBER. **RULED: "A"**: Pan,
  Prometheus and Pandora keep "The moon is drawn within about N km of
  where JPL puts it." WHY THE NUMBER STAYS WHERE THE WHISKER MAY NOT:
  the number says in words what it measures ("of where JPL puts it"),
  and the sentence after it says JPL's place is a prediction whose
  error JPL does not state; the test reader read the pair that way. A
  whisker is a picture with no words on it.
- POINT 2, ITEM 7'S SENTENCE AND SENTENCE 5. **RULED: "A"**: for the
  three, item 7's sentence REPLACES sentence 5's second half ("We have
  not yet read a source for how finely this position is known."),
  website and orrery alike; where four figures print, sentence 5's
  first half stays ("Worked out from JPL's orbit and shown to four
  figures."). Read for it: on the website the three's figures are set
  by the page's miss, so their box prints sentence 6 (`WORDS_DRIFT`,
  `gallery/solar_system_figures.js` line 266), which stays; sentence 5
  (`WORDS_UNREAD`, line 262; the orrery's `position_accuracy.py` line
  383) prints in the orrery's hover, and on the website only on a
  night whose miss allows four figures.
- POINT 6, THE SCANNER'S FIRST WORDS. **RULED: "A"**: in this build,
  first, as its own step. Said to him: removing text shifts every later
  line number in `idealized_orbits.py`, so a comparison by "display
  string @ line N" cannot name what left; the scanner already matches
  exceptions by a string's first 40 characters
  (`data/provenance_exceptions.json`).

RULINGS CHANGED, ON WHAT THE READINGS FOUND
- MIMAS: pick 4 said "until Voyagers I and II imaged it in 1980". NASA's
  Voyager pages (read 2026-12-03 by a web tool): Voyager 1, "closest
  approach to Saturn was at 23:46 UT on Nov. 12, 1980"
  (https://science.nasa.gov/mission/voyager/voyager-1/); Voyager 2,
  "The closest encounter to Saturn was at 01:21 UT Aug. 26, 1981"
  (https://science.nasa.gov/mission/voyager/voyager-2/; its Key Dates
  table says Aug 25). **RULED: "1"** (the table in item 6).
- DIONE: pick 2's Mimas half is not supported elsewhere. NASA's
  Enceladus page: "Enceladus orbits Saturn twice every time Dione, a
  larger moon, orbits once"; NASA's Mimas page names no resonance; the
  general list of resonances (Wikipedia, "Orbital resonance", read
  through a tool's summary, not verbatim) pairs Mimas with Tethys and
  has no Dione-Mimas entry. **RULED: "1"** (the table in item 6).
- PROMETHEUS AND PANDORA'S SENTENCE: JPL's headers, read 2026-12-03:
  Pan's "Solution fit to Voyager and Cassini data."; Prometheus's and
  Pandora's name no observations; JPL's page gives all three one
  reference, a fit "to all Cassini data". **RULED: "A"**: each says
  what its source says. Pan, as approved in item 7. Prometheus (and
  Pandora, by name):

       "JPL's place for Prometheus today is a prediction based on
       Cassini observations that ended in 2017; JPL does not say how
       far off that prediction may be."

SETTLED HERE (method; no ruling changed)
- REVIEW POINT 3: the headers read (above). "Ended in 2017" is NOT read
  again: the orrery already holds NASA's "Sept. 15, 2017" for
  Cassini's end with its source (`celestial_objects.py`, line 1079,
  https://science.nasa.gov/mission/cassini/); the moons' row cites
  that store (One Value, One Home).
- REVIEW POINT 4: each of the eight rows takes the LARGER of Table 13's
  two columns, not the later; for Mimas, Hyperion and Phoebe Tony is
  shown both columns when the figures come to him.
- REVIEW POINT 5: the measure is filed:
  `documentation/worksheets/measure_L558_saturn_moons_slip_20261203.py`
  (the script, byte for byte as run) and `..._20261203.json` (its
  output, line endings made LF, parsed again). Run as
  `python measure_L558_saturn_moons_slip_20261203.py <website folder>
  2461377.5 <out.json>`; JPL answers a past moment the same way, so
  the Titan control reproduces.
- REVIEW POINT 6, THE ORDER: (a) the scanner's first-words change
  alone; (b) a run whose Tier-1 findings equal the run before by file
  and line, each now with its first words; (c) the removals; (d) a run
  that names what left, by file and first words, and names no new one.
- REVIEW POINT 7, TONY'S LOOK BEFORE HE PUSHES PART 3 (Mode 5): the
  report lists what he opens in the orrery and what each should read:
  the Sun's marker hover (the chlorophyll line, no figures); a planet's
  orbit hover (the general `default_note`, `idealized_orbits.py` line
  250, in place of `perturbation_notes`); the Moon's and Jupiter's
  moons' orbit notes; the Pluto-Charon barycentre's hover; the twelve
  Saturn moons, Phoebe's and a ring moon's hover among them.
- FOR PART 3'S REPORT: the planets falling to `default_note`; Phoebe's
  backward orbit measured by `once_around.py`, against the typed
  550.56 days removed; the token count as the app allows; L-566 (the
  five checks sentence 8 does not yet list) is not taken up and waits.
- FOR PART 4, settled: the whisker trial draws EVERY body with a served
  miss by the one rule (the brief's "one rule for every room": Jupiter's
  moons and Phobos too), the three ring moons excepted; Tony rules for
  all at once. The look is first in the app's browser at phone size;
  on his own phone only if he asks, by a page served from his computer
  on his own Wi-Fi, explained then before anything is started. The
  drawer's expected order, moons among rings, is written out for that
  look, as for Jupiter.
- FOR THE COORDINATING CLOSE: the review's four ledger lines stand
  (Saturn itself from `sat441l` against its DE430 row; Daphnis with
  L-549, JPL's 2018-JAN-17 against the orrery's 1-16-2018; the class
  of moons served from a merged prediction; L-570's fourth false alarm
  holding a typed figure). Add: NASA's Dione page names a resonance
  with Mimas that no other source read supports; NASA's Voyager 2 page
  gives its Saturn flyby as Aug 26 in its text and Aug 25 in its
  table.

## 5. Part 3 as built (Dec 3, evening)

In the order built, each read back or run in this session:
- (a, b) The scanner's first words (`provenance_scanner.py`), alone,
  then a run: 1,194 findings before and after, the same by name.
- (c) The removals of item 8; (d) the run after: nine findings left by
  name (four `perturbation_notes` entries, Phoebe's note, the Saturn
  moons' osculating note, the Pluto-Charon barycentre's hover, Jupiter's
  analytical note, the Moon's osculating note), none new; the Sun's
  hover stays a finding, 2 claims of 12 (its comparison lines, 1 Lsun,
  1 Msun, 0 pc, true by definition). Gate path 0.
- The twelve keyed (`celestial_objects.py`): JPL's Lookup read for each
  name (each one natural satellite with its SPKID; Pan, Prometheus,
  Pandora, Dione and Rhea are also asteroid names); each NASA sentence
  re-read on its page word for word by a script, all twelve found, the
  last-updated dates as in item 6 (a planted change was not found, so
  the check can fail). Phoebe's line also lost "Retrograde." and
  "Retrograde (left-handed) orbit.", typed, unsourced. Phoebe's gloss
  (Tony, "Yes"): NASA's page's next sentence, "Centaurs are believed to
  be Kuiper Belt bodies that migrated into the inner solar system."
- Periods: `period_fetch.py` fetched all twelve around @699;
  `once_around.py` measured all twelve, each in its Laplace plane from
  JPL's sep.html (read Dec 3: SAT441 table, and SAT415's for Pan,
  Prometheus, Pandora, all 40.6/83.5 except Titan 36.4/84.0, Hyperion
  40.2/83.6, Iapetus 288.7/78.9, Phoebe 276.0/67.5). Against JPL's own
  table of mean periods: ten agree to the printed figures; Phoebe 550.3
  days against 550.303910 (the measure counts the way the moon goes, so
  the backward orbit is measured right; the removed typed 550.56 was
  off); PROMETHEUS 0.612987 and PANDORA 0.628501 days, about 0.0029 days
  (0.5%) shorter than the table's 0.615878 and 0.631369, each steady over
  80 orbits (halves agree to a millionth). Not explained here; for the
  ledger, not chased.
- The ring moons' sentence (`position_accuracy.py`, WORDS_PREDICTED,
  PREDICTED_PAST_SPAN): the three headers re-read from JPL (Pan's names
  Voyager and Cassini; Prometheus's and Pandora's name no data, so
  reference 17's "Cassini"); the year read at run time from Cassini's
  `mission_end` in `celestial_objects.py`, not typed again.
- Table 13 read from the PDF with Python's own zlib (no reader
  installed). The nine rows (`constants_new.py`,
  SAT441_<MOON>_POSITION_PLACE_KM), shown to Tony first with both columns
  and what each prints: "Yes, store all nine". Mimas 100, Enceladus 10,
  Tethys 100, Dione 100, Rhea 100, Titan 10, Hyperion 1,000, Iapetus 100,
  Phoebe 1,000 km. Titan leaves CHECKED_AROUND_PARENT. The solution
  watch: each row describes `sat441l`.
- Tests: `test_position_digits.py`, 35 of 35 planted faults caught by
  name, five new (a ring moon given sentence 5; the year not Cassini's;
  Triton given the ring moons' sentence; Titan's row dropped and
  sentence 8 back; and the first Mimas plant, which could not fail
  until a Mimas fixture was added, then moved to Triton when Mimas got
  its row).
- The website's night with this half (read from
  `tools/mirror_objects.py`): Titan is held, so it is linked, its name,
  number and id_type kept, and its description, NASA link and period
  inserted; the other eleven are named "NOT YET ON THE WEBSITE (11)",
  not red. The website's own CHECKED_NAMES still names Titan until
  Part 4.
- `orrery_maintenance_run.py`, after every edit above: "39 of 39 gating
  checkers passed -- 794.4s total"; the scanner "0 TIER-1 -- the push
  gate holds", "No file's Tier-1 count rose since the previous run";
  the solution watch "35 bodies watched, 35 asked today; no solution
  changed"; the objects export 130 bodies, the twelve each with NASA's
  sentence and its once-around period around @699, Daphnis absent. The
  pre-test (agentic-pre-test) on a throwaway copy of palomas_orrery.py:
  exit 124, the healthy timeout, no traceback. Not looked at on a
  screen: that is Tony's look, before his push.

## Not verified by this record

- Nothing was drawn or looked at on a page.
- Table 13's figures for the eight moons are not yet read.
- NASA's sentences are as a web tool returned them; the build re-reads
  each.
- One night's miss; the figures in item 4 move nightly.
- The Mimas-Tethys pairing is from a tool's summary of a general page,
  not its exact words; it moved no pick by itself.

Record written December 3, 2026 with Anthropic's Claude Opus 5.5, a
Claude Code design/build session.
