<!-- Doc-Kind: hand | Build brief for the orrery: slice 4's one session of small things (L-558): the Pluto system's words in three parts (L-596), the Moon's crust cross (L-590), the magnetic cross of Mercury and Jupiter (L-591), three dashboard buttons and the skills' sentences. Ruled Dec 18 and 21, 2026. Carries the one starter prompt. -->
# Build brief: slice 4's orrery session (L-558, L-596, L-590, L-591)

Built on orrery 2166899fdadf4bbebc1d2b877fbd727acaf2ecee at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 80ab386fc0a34df5c87e3f3b9cae3c49caecc904 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 21, 2026, 22:05 Chicago. NOT IN THAT COMMIT
when this was written: this brief and its close (the ledger, Where We
Are, a handoff), in Tony's orrery folder for his push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Opus 5.6, no code). "Read" is
read at the two commits above, not run; "measured" was run on a scratch
copy, the window library (tkinter) replaced by a stand-in. Tony's words
are on the ledger items named.

## The job, in one sentence

Give the Pluto system's box its three parts in the orrery and in the
export, put two info crosses where they can be used, add three
dashboard buttons, and make three skills say what the website now does.

ONE SITTING. The three-part box is small, for the reason in item 1. The
slowest part is item 4, since all three skills stand at their caps.

## 1. The Pluto system's words in three parts (L-596)

THE WORDS, approved by Tony Dec 21, 16:57 ("Approved as worded."), to
the letter:

- What we see, today's four sentences in today's order: "Pluto is one of
  the five dwarf planets the International Astronomical Union (IAU)
  recognizes." "The center of mass of Pluto and Charon (barycenter)."
  "The Pluto system is tipped over: Pluto and Charon circle their center
  of mass backward compared with their path around the Sun." "Each spins
  in step with that circling, so the two always keep the same faces
  turned toward each other."
- What we measure: "Pluto and Charon each take 6.387222 days to go once
  around their center of mass."
- What we infer: "Their center of mass lies outside Pluto, because
  Charon has about one eighth of Pluto's mass."

THE ORRERY'S BOX uses the three headings, a bullet to each sentence, as
the planets' surfaces do, below the position, distance and period lines,
which stay as they are (Tony, Dec 21, 21:42, to that question: "Yes on
Plutos three buttons."). The opening "Horizons: 9." stays, on a line of
its own above the first heading. "Shown as a white square" stays in
Pluto's and Charon's boxes. No other body's box changes.

THE SHAPE, as read; the names are the session's to choose:

- The first part stays where it is, in the entry's `mission_info`
  (`celestial_objects.py`), so the export's `description` does not change
  by a letter. The entry gains two optional fields, plain literals, one
  for what we measure and one for what we infer. A body without them is
  untouched. The precedents are `end_note` and `cutoff_note`.
- THE FIGURE IS NEVER TYPED. The field holds a marker where 6.387222
  goes, filled from the once-around records of Pluto (`Pluto@9`) and
  Charon in `data/osculating_cache.json`, through
  `orbital_period.once_around_text`, the one formatter. Both read
  6.387222 (measured). The sentence says "each", so the two must print
  alike: where they differ, or one is missing, the export stops by name,
  and the hover leaves the sentence out and names it in the console.
- ONE JOIN FOR EVERY HOVER: `build_objects_list` already adds the
  "retrograde" sentence to `mission_info` as the program starts, so
  every hover that prints the field prints it (L-574 (retrograde by
  rule)). The three parts join there, laid out by `surface_box()`, whose
  headings are the one home for those words.
  `format_detailed_hover_text` wraps again at 80 characters, so the
  join's own width must sit under that. `celestial_objects.py` imports
  only `datetime` and `retrograde` today; the nights read it too, so an
  added import must not bring a window or the drawing library to them.
- THE EXPORT (`export_objects.py`) writes the two parts as filled
  sentences, only where the entry has them. The schema stays 4. Do NOT
  name either field `measure`: the page already reads a body's `measure`
  as something else (`interactive.html`, the figures it prints by). The
  `numbers` list counts the new sentences' figures too.
- SOURCES, beside the entry: "one eighth" and "outside" are on Pluto's
  comment there already (the mass ratio 0.1220; the point 2,131 km from
  Pluto's center); the days are measured from JPL's positions
  (`once_around.py`).
- THE WEBSITE DOES NOT CHANGE when this is pushed. Its mirror copies
  only the fields it names (`INSERTED`, `tools/mirror_objects.py`), read.
  Prove it: the mirror's check on a scratch copy holding the new export
  says nothing would change.

## 2. The Moon's crust cross (L-590)

THE LEDGER POINTED AT DEAD CODE. `moon_visualization_shells.py`'s
builders are imported by `planet_visualization.py` and called by nobody.
The live Moon is `SHELL_CONFIGS['Moon']` in `shell_configs.py`, through
`build_sphere_shell`, like every other body.

MEASURED, crust alone, in Moon radii: the crust's cross at (0, 0, 1.050)
and the axis's at (0, 0, 1.100). The Moon's pole stands almost exactly
up in the orrery's frame, so the pole and the axis line are one place.

THE FIX is `info_polar_deg`, by the skill's rule (Marker Separation for
Near-Equal Radii: the inner shell keeps the pole, each next one steps):
the crust 10 degrees and the exosphere (1.06 radii) 20, Earth's own
steps. The mantle keeps the pole.

SHOW TONY TWO MORE, CHANGE NEITHER: Venus's and Jupiter's surface
crosses sit within 0.02 and 0.04 of a radius of their axis lines
(measured). If he wants them stepped at his look, it is the same key.

## 3. The magnetic cross of Mercury and Jupiter (L-591)

THE CAUSE, measured with the surface alone ticked, in planet radii. The
view ends at 1.200. Mercury's magnetic center is drawn 0.19 of a radius
north, so its line's tip, where the cross goes, stands 1.29 out, its
highest coordinate 1.280: outside. Jupiter's, 0.12 north, reaches 1.201:
outside by a hair. Earth's, Saturn's, Uranus's and Neptune's are inside.

TONY'S RULING, Dec 21, 22:03, on a picture of both ways: "Yes, A." The
line and its cross end just inside the view; the view does not grow, so
the farthest thing drawn plus 20 percent holds.

- In `build_dipole_cone_traces` (`planet_visualization_utilities.py`):
  for the plot's center body, where `max_half_len_au` is given, the tip,
  measured from the PLANET's center and not from the shifted apex, is
  held to 1.16 times the farthest shell drawn. The picture he saw was
  drawn at 1.16: between the gold axis's 1.10 and the view's edge at
  1.20. A tip already inside that is not touched, so no other body moves.
- NOT 1.10: Mercury's magnetic axis lies on its rotation axis, so the
  two crosses would land on one another.
- Jupiter's cone, rim and arrows shorten with the line; the offset
  stays.
- 1.16 is a rendering setting: beside where it is used, not in
  `constants_new.py`.
- The still plot and the animation both (The Opening View, The parallel
  paths).

## 4. The skills' sentences

Each skill takes ONE version for the whole session. All three are AT
their caps (interactive-exhibit 738 lines, orrery-coding-conventions
726, provenance-discipline 1,512), so every line added moves one out
first, to `documentation/SKILL_HISTORIES.md`. Correct a wrong sentence in
place before adding one.

INTERACTIVE-EXHIBIT (1.56), sentences now WRONG, each against the
website's `INTERACTIVE_AS_BUILT.md`:
- "Center on opens a centre on its symbol alone, never a shell": since
  Dec 18 a body that serves views gets its World rows, nothing
  unticked; since Dec 19 its three buttons too, on the view last
  pressed, while the visitor has changed nothing.
- "so does the guide's Center on Earth, the Moon held back": the
  exception is gone (Dec 19).
- "Center on Earth from the Solar System view draws no Sun line": it
  does, with Earth's World rows (Dec 18).
- "a shell ticked or Gone To in the Solar System room keeps 10", and "a
  shell whole, plus 10": a shell around the middle is framed one zoom
  tap wider than 20 percent; a shell around another body as a body is.
- "`?exhibit=earth` and `?exhibit=sun` open on three served views", and
  "Center on and encounters open none": the seven planets' lines open on
  them too, and Center on may.

INTERACTIVE-EXHIBIT, sentences OWED: the five controls (the three
buttons are an entry aid and leave when the middle leaves the starting
body or a row is ticked or unticked; only Reset unticks; Home moves the
middle alone); a planet's three views, World the one store of what its
line opens on; a press on a view opens that view's words; the surfaces'
served field `measure` beside `description` and `about`; the short box
(19 lines, `box_short`, chosen whole sentences, the i panel keeping
every word); a body's lines numbered by kind; the warning day and
`?hold=all`; the guide's end and the front page's `#start`.

NOT YET: the two ovals for the "not drawn" lines (L-596, its note of Dec
21, 22:10) are ruled and not built. Their sentence goes with their
build.

PROVENANCE-DISCIPLINE (2.45), What a Visitor Reads: a box's three parts,
what we see, what we measure and what we infer, and the cut between
them, in Tony's words of Dec 17: "what we can see vs what we can measure
should center on visual whether by telescope or eye. Measured are other
sensors than visual, infrared, temperature, etc.", a camera counting as
seeing. The short box does NOT go here: it is the page's layout, and
interactive-exhibit has it.

ORRERY-CODING-CONVENTIONS (1.17): a body's own box in three parts (item
1); under The Opening View, where a magnetic axis's tip ends (item 3).

## 5. Three dashboard buttons

"Scene Walk", "Surface Walk" and "Box Fit Walk", after Encounter Walk, in
the pattern of the five walks there: `tools/headless/run_walk.py` with
`["scene"]`, `["surface"]` and `["fit"]`, each with its card's line of
twelve words or fewer. Measured: Dashboard parity is red on these three
and on nothing else.

## 6. One record

`documentation/COORD_L558_surfaces_build_brief_20261213.md`: the Half 2
starter prompt still reads "NEXT, after a clean night on both". Mark it
done: built Dec 16, pushed and passed on Tony's phone Dec 17.

## Part 1: on a scratch copy, reported to Tony before any edit

Plain sentences, one finding to a line.

- The barycenter's hover as it will read, whole, in the still plot and
  in the animation, and any other hover that prints its words.
- The Moon, Mercury and Jupiter before and after, as pictures.
- STOP for anything in this brief that the code contradicts.

If the sitting runs long, items 1 to 3, 5 and 6 are one push, and item 4
may follow as its own. Say so; do not thin item 4 to fit.

## Checks

- The orrery's whole maintenance run, read from its output, Dashboard
  parity green in it.
- The export: `description` unchanged for every body, byte for byte; the
  two new fields on the Pluto system alone. Each planted and refused by
  name in `test_objects_export.py`: the figure typed in place of the
  marker, a part that is not a sentence, Pluto's and Charon's figures
  unlike.
- The hover: the three headings once each, six bullets, no line over 98
  characters, every sentence to the letter.
- The crosses, by position: the Moon's crust and exosphere off the axis
  line; Mercury's and Jupiter's magnetic crosses inside the view; every
  other body's crosses where they were, each named.
- Each new check shown red once on a planted fault.
- `skills_index.py --check` and `doc_index.py --caps`.

## Tony's look, on his computer

A checklist of numbered lines, each with a "Look for:" and a "--". At
least: the Pluto system's box; Pluto's and Charon's boxes unchanged; the
Moon's crust cross, and the exosphere's; Mercury's magnetic cross seen
and hovered beside the gold one, and its red outline, a look owed since
Dec 16; Jupiter's; Venus's and Jupiter's surface crosses beside their
axis lines, for his word; Mars's crust cross, white in the orrery; the
three buttons.

## Not in this build, by name

Mars's crust cross (L-594): the orrery has drawn it white since May 29
(49dfd593); the website's half goes with the Pluto system's website
build. The two ovals (L-596), the same build. Any website file. L-588
(Earth's crust and the Sun's photosphere). The dead Moon builders:
listed on L-509 (obsolete code), not removed.

## Closing

The checks as read; every file changed, by name; Tony's run order (one
commit on the orrery; then the three skills reinstalled to his account:
interactive-exhibit, provenance-discipline, orrery-coding-conventions);
his look; what is owed, by name; the token count as the environment
prints it. The ledger: notes on L-558, L-596, L-590, L-591 and L-509,
each note's first line its stamp; run `python ledger_index.py
LEDGER_CONSOLIDATED.md`, then `--check`. Where We Are is AT its cap of
130 lines: replace lines, do not add. One writer in a folder: ask Tony
whether another session is working before the first edit.

## The one starter prompt

```
This is a build session in the orrery repository,
palomas_orrery_for_github: slice 4's small things (L-558, the folds
after Mars). Start from documentation/WHERE_WE_ARE.md, then read
documentation/COORD_L558_slice4_orrery_session_brief_20261221.md whole,
and L-596, L-590 and L-591 in the ledger. First the session-start
gates, that HEAD holds this brief, and the orrery's last night. Ask me
whether another session is working in the folder before you edit. Then
Part 1 on a scratch copy; report it before any edit, and stop at the
brief's stops. Tell me in a sentence what you are doing as you go.
Close with the checks as read, the files changed, my run order and my
look, and the token count.
```

Brief written December 2026 with Anthropic's Claude Opus 5.6.
