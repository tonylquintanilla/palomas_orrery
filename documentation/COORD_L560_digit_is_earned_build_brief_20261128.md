<!-- Doc-Kind: hand | Brief for the rule's build, L-560 (a digit is earned): every computed distance on the website and in the orrery's position hover prints the figures its errors earn, in millions of kilometres, with the box words Tony approved; Pluto's and Charon's row; two Code sessions, the orrery first, the website the next morning. -->
# Brief: the rule's build, a digit is earned (L-560)

Tony Quintanilla, PE | Claude Opus 5.5 (coordinating session) | November 28, 2026, late evening, Chicago

Built on orrery 6a649d5090833d67624d5407c52aa58df82533a7 at
https://github.com/tonylquintanilla/palomas_orrery and gallery
fe29932ff30bf0098bd5269a99cf6c3d94cdc0b6 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io, both read
live on Nov 29, 2026, 08:40 Chicago and equal to Tony's folders.
Revised Nov 29 on a second review (relayed by Tony, 08:37) and two
rulings (08:43, 08:50); the revision is in sections 2, 3, 4, 5 and 7.

Tony's local folders: orrery
`C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\`,
gallery `C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\`.

Type: BRIEF for TWO Claude Code sessions, each opened through the
python_work door in one repository. Part A, the orrery, first. Part B,
the website, once the website carries Part A's row (section 5 says how).
Opus, high effort (provenance, by `METHOD_MODEL_EFFORT.md`). Each
report ends with its token count as Claude Code prints it.

The rule is provenance-discipline 2.39's section "A Computed Position
Prints What Its Errors Earn"; the words are
`documentation/WORDS_L560_box_words_20261127.md`. This brief does not
restate either. Read both whole, and L-560's notes of Nov 28 from 19:10
on, before editing anything.

## 1. Why, in two sentences

Every box and hover today prints a distance by "the largest of drift,
the source's accuracy and the curve", which can claim more figures
than anything earns; the rule replaces that with four figures as the
fallback and the source's own count where a source exists. Tony ruled
that the change reaches every box at once (Nov 27, 16:28: "I agree").

## 2. The rulings of Nov 28 and 29, which the words file and the skill do not yet carry

Rulings 1 to 5 are on L-560's note of Nov 28, 23:20; 6 and 7 on its
note of Nov 29, 08:55.
1. SCOPE: the orrery's four other printers and the website's
   encounters are OUT (section 3). Tony: "Confirmed." and "yes".
2. EVERY SPACECRAFT IN A ROOM (none has a source) carries: "Taken
   from JPL's path and shown to four figures. JPL states no
   uncertainty for this distance." It replaces "JPL's own uncertainty
   for this position is not yet included." JPL's prediction
   sentence (L-554, ruled Nov 28, 10:58) stays in the source line where
   it is served. The tracking evidence goes in no box.
3. A SPEED prints four figures unless JPL states an error for the
   speed itself (a small body's velocity sigma); never finer than 1 m/s;
   nothing where its distance prints nothing. Reading 1 (the distance's
   relative precision, Oct 11) retires. Tony: "yes".
4. ONE SENTENCE, THE ONE FOR WHAT SET THE ROUNDING THAT MINUTE: sentence
   8 while four figures stand on the fallback, sentence 6 once drift
   takes figures away (Io today, a day after its elements), never both;
   on a path, the sentence of ruling 2, and sentence 4 if the working-out
   between points costs figures. Tony: "approved as recommended."
5. THE ORRERY'S HOVER, which has no panel, carries one distance line
   and one speed line: the box's sentence where the box has one;
   otherwise the panel's line as one sentence (7 or 11, "This distance";
   Mercury's case keeps today's "is finer" wording; Pluto and Charon say
   the rounding matches the published uncertainty in the masses of Pluto
   and Charon, never "JPL's published accuracy"); for the speed, "The
   speed is rounded to JPL's uncertainty in its velocity." where JPL
   states one, otherwise "The speed is shown to four figures; JPL states
   no uncertainty for it." Tony: "approved as recommended".
6. THE LAGRANGE POINTS keep their rounding (the whole kilometre, or
   the page's working-out between served points: the ruling of Nov 28,
   16:40) and their present sentence, "JPL states no accuracy for this
   position."; only their display form changes, to millions of km with
   au beside. Not the craft sentence. Tony, Nov 29, 08:43: "yes".
7. THE ORBIT LINE (`orbitLine`, q and Q) stays at three figures, or
   fewer where the body's position error is coarser, as today; only
   its form changes, au first (it is from the Sun) with millions of km
   beside. The position's error does not fit an orbit's far ends
   (statement 3); what would earn more is on L-564. Tony, Nov 29,
   08:50: "yes, as recommended."
The words file's spelling ("kilometre") is the spelling printed.

## 3. The map: where a position reaches a viewer, and what this build touches

The six consumers (orrery-coding-conventions, Check All Parallel
Pipelines), each IN or OUT:
- Static plot, animation and social export (`palomas_orrery.py`): IN,
  through `position_accuracy.py`, which four files call
  (`palomas_orrery.py`, `apsidal_markers.py`, `idealized_orbits.py`,
  `visualization_utils.py`). Map every call before editing.
- Gallery Studio and the JSON converter (website repository): OUT. They
  carry the words a picture was saved with; a saved picture keeps its
  old digits until it is saved again (L-520 (old pictures carry old
  words)). Say so in the handoff; change nothing.
- The rooms (`interactive.html`, `gallery/*.js`): IN, as listed below.

The distance printers both searches found, at the SHAs above:
- IN, orrery: `position_accuracy.py` -- `au_text`, `km_text`,
  `distance_text`, `surface_text`, `speed_text`, `_distance_sentence`,
  `_speed_sentence`, and the light-time and km/hr lines of
  `distance_speed_lines`. Every unit takes the rule.
- IN, website: `gallery/solar_system_figures.js` -- `distanceLine`,
  `pathDistanceLine`, `orbitLine` (q and Q), `childBox`, `pointBox`,
  `NO_SOURCE_ACCURACY`, `JPL_STATES_NONE` (its sentence kept for the
  Lagrange points, ruling 6);
  `gallery/earth_geometry.js` -- the Moon's box (lines 773 to 810) and
  the Earth room's "Earth-Sun distance" line (`kmAndAu`, lines 173 and
  538), which goes through `SSF.distanceLine` with Earth's row.
- OUT, recorded on L-562 (the other distance printers), each to be
  built later with its own check shown failing first: the orrery's
  `spacecraft_encounters.py` (the encounter hover),
  `close_approach_data.py` (JPL's close-approach figures),
  `shared_utilities.py` (the Sun Direction marker),
  `orbital_param_viz.py` (periapsis and apoapsis); the website's older
  orbit view in `interactive.html` (lines 2924 to 2945) and the
  assembler's two Python hovers (`render_orbits.py` `_au_km_hover`,
  `render_objects.py` `_marker_hover`). Part B finds whether each of
  the last three ever reaches a visitor and writes the answer on
  L-562; it edits none of them.
- OUT, recorded on L-563 (an encounter's figures): `gallery/encounter.js`
  whole -- its distance, its speed and its sentence. An encounter is a
  package fetched once for a fixed window, not the room's now (Tony).
- OUT, not a position: the ruler's grid labels (`sunGridLength`) and
  the Earth room's "Axis drawn to ..." (`earth_geometry.js` line 461,
  a drawing length; `kmAndAu` stays for it).
- An element repeated from JPL (a, e, i ...) stays as JPL gave it.

## 4. Part A, the orrery (one Code session)

1. Base and skills, by the door's CLAUDE.md. Read provenance-discipline
   whole, orrery-coding-conventions in its hover and pipeline parts,
   safe-file-editing, agentic-pre-test.
2. THE CHECK FIRST: change `test_position_digits.py` to expect the
   rule's output (section 2's words; millions of kilometres; four on
   the fallback; the source's count otherwise; the speed of ruling 3)
   and run it against today's `position_accuracy.py`. It must FAIL, and
   the report names the cases that failed. Then the code.
3. `position_accuracy.py`: the count by the rule and the display style
   (a) to (f); au first from the Sun, kilometres first near a body.
   The Voyagers' pointing rows stop setting their distance's figures
   (ruling of 19:16: the angle does not fit the distance); the rows
   stay in `constants_new.py` as the evidence held, and the
   `SPACECRAFT_SHEET_ROWS` branch of `_distance_sentence` goes.
4. PLUTO'S AND CHARON'S ROW, one row for the pair, as MAR099's serves
   Phobos and Deimos: 10 km, from Brozovic and Jacobson (2024), AJ
   167:256, https://doi.org/10.3847/1538-3881/ad39f0, Section 3.2, p.
   7, mc/mp = 0.1220 +/- 0.0003; the formula s dq/(1+q)^2 on the row
   (step 1a), its check by reproducing the served distances (L-560's
   note of Nov 28, 11:10, has the numbers). It attaches to each body's
   distance FROM THE PLUTO SYSTEM BARYCENTRE only, as a local pair;
   Pluto from the Sun keeps `DE430_URANUS_NEPTUNE_PLUTO_POSITION_PLACE_KM`;
   Charon from the Sun has no source (statement 3). Status, Figures,
   Read and Source lines by provenance-discipline; the scanner's Tier-1
   count on the active build path stays 0.
5. provenance-discipline to 2.40 and back to its cap of 1,512 lines (it
   is 1,528): the section's NOT BUILT YET sentence and its "As built"
   paragraph move to `documentation/SKILL_HISTORIES.md` word for word,
   with a pointer; the five rulings of section 2 go in, and leave the
   OPEN list, with rulings 6 and 7. `DOCUMENT_CAPS.md`: the row back to 1512, its note of the
   raise removed. skills_index.py and doc_index.py --caps pass.
6. `documentation/WORDS_L560_box_words_20261127.md` brought to the
   seven rulings of section 2, their words copied from it, each with
   its ruling's time; the file's own cap honoured.
7. The agentic pre-test on a throwaway copy, then
   `orrery_maintenance_run.py`, all green read from its output.
8. Tony's look, on his screen, before he pushes: the hover of Mercury,
   Pluto and Charon (around their barycentre), Voyager 1, Halley and Io.

## 5. Part B, the website (one Code session, the next morning)

WHY THE WAIT: Part A's row reaches the website only by the orrery's
night (the constants export) and then the website's night (the pull).
Their schedules say 01:17 and 02:17 Chicago, but their commits have
landed between 10:59 and 23:26, so the clock decides nothing; step 1's
stop does. Pushed before, Pluto prints four figures on the fallback,
more than ruled.
1. Base and skills; read interactive-exhibit (the text box, the served
   config's writers) and gallery-cache-builder in its config part.
   STOP if `data/constants_export.json` does not carry Part A's row.
2. THE CHECKS FIRST: `documentation/smoke_solar_system_figures.js` and
   `documentation/smoke_earth_geometry.js` changed to the rule's output
   and run against today's code; they must FAIL, cases named.
3. The printers marked IN in section 3, the sentences of section 2 and
   of the words file. Pluto's and Charon's `position_accuracy` link in
   `data/objects_config.json`, as Phobos's was made (L-514), its number
   and source written by `tools/mirror_constants.py`, never by hand.
4. The daily run's checks on Tony's computer, green read from output;
   the headless walk of the rooms.
5. The answers for L-562 (section 3).
6. Tony's phone look, after the push: Mercury, Phobos, Pluto and
   Charon, the Moon and the Earth-Sun line in the Earth room, Voyager
   1, Halley, Io, a Lagrange point.

## 6. Done when

- Each check was shown failing on the old code, then passing; the
  report names what it compared and how many cases.
- Every printer marked IN prints by the rule; nothing marked OUT was
  edited.
- Tony's look and his phone look, in his words, on L-560.

## 7. Records, in the same session

The ruled sources this build does not store (Titan, Bennu's ESA
figure, Io's class evidence, the Lagrange points' worked-out error and
panel words, the orbit line's evidence) are owed on L-564 (the ruled
sources not yet stored), which stays open when L-560 closes.
Part A: L-560's note (as built, the orrery), Where We Are by section,
the handoff with its anchor; Tony's actions: commit, push, reinstall
provenance-discipline; Part B waits for the morning. Part B: L-560's
note (as built, the website), L-562's answers, Where We Are, the
handoff; the next session compares the reinstalled skill. L-560 closes
on the phone look.

Written November 28, 2026 with Anthropic's Claude Opus 5.5.
