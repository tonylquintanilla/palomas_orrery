<!-- Doc-Kind: hand | Build brief for the orrery's i panel (L-571), in two sittings: first the legend selects (a click lights a row's object, opens its box with a line to it; a double click hides), then the i button and its panel of words and sources. What was read in the code, what was measured, what each sitting tests first, its checks, Tony's look. Carries both starter prompts. -->
# Build brief: the orrery's i panel, in two sittings (L-571, orrery)

Built on orrery c7a9b253571ccd8e038d8e9e8bbc2ac33d0363ff at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website c840f5e8674dc48bb31e5166b988e6f48cc34b53 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 23, 2026, evening. NOT IN THAT COMMIT: this
brief, for Tony's push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Fable 5.2, no code). "Read" is
read at those commits. "Measured" was counted by script in two saved
scenes on the website, named below. Nothing here was run in a browser:
what a browser showed is the design record's, and is quoted as its.

THE DESIGN IS TONY'S: `DESIGN_L571_orrery_i_panel_20261223.md`, his words
of Dec 23 whole, its seven points, what was tried and what the build tests
first. Read it before this. Where this brief and that record differ, the
record wins and the difference is reported.

## The job, in one sentence

Make the legend the list: a click on a row selects its object, and the i
button, always there, opens a panel with that object's words and sources.
The orrery only.

## It is two sittings

AN ESTIMATE, from reading, not a measurement: too big for one. The page's
script is new work in a browser on five kinds of page, and the last build
of this kind (the hover box kept on the screen, L-608) was a 50-line
script with a 256-line check and was one part of four in its sitting.

1. THE LEGEND SELECTS: the design's points 1 to 4 and 6, and the line
   above the legend. Nothing is said about sources. Ends with Tony's look.
2. THE i BUTTON AND ITS PANEL: points 5 and 7, the sources tied to their
   rows, the old button gone from these pages. Ends with Tony's look.

The second is written here as far as today's reading reaches. Its session
reads the first's close before it starts, and says what changed.

## Read in the code, for both

- ONE WRITER. `save_utils._write_html` writes every page the orrery opens
  or saves, the plot's and the animation's. It adds four pieces before
  `</body>`: `_inject_encyclopedia` (the old i button),
  `_inject_camera_tracking`, `_inject_grid_label`, `_inject_hover_fit`
  (L-608). This work is a fifth piece, and in sitting 2 replaces the first
  on the orrery's own scenes.
- OTHER PAGES USE THE SAME WRITER: the Stars, the Earth System's charts,
  the paleoclimate pages, Sagittarius A*. They are not in this design.
  `_grid_label_unit(fig)` already tells the orrery's scenes from them, a
  3D scene whose axis is titled in AU. Use that gate, and one more: the
  legend is shown.
- THE OLD BUTTON matches a trace's whole name to a card in
  `info_dictionary.INFO`. The design session measured that it shows only
  while the pointer is on its body, so it cannot be pressed.
  `info_dictionary.py` is also read for the checkbox tooltips
  (`palomas_orrery.py`, `palomas_orrery_helpers.py`) and by six other
  modules for its two tables, the Stars' among them. None of that is
  touched.
- THE LINE ABOVE THE LEGEND is an annotation inside the figure: "Click on
  the legend items to toggle them off and back on." (`palomas_orrery.py`,
  the plot near line 6211, the animation near 8470). A SAVED SCENE IS
  BUILT FROM THE FIGURE INSIDE THE ORRERY'S PAGE: Gallery Studio
  (`tools/gallery_studio.py` in the website repository) reads the page's
  first `Plotly.newPlot(` call; failing that, `var data = [` and
  `var layout = {`, then `Plotly.react(`; and where it has no frames yet
  it looks for `var frames = [` or `Plotly.addFrames(`. In a saved scene
  Plotly's own clicks still work, so that sentence is true there.
- THE SOURCES. `EARTH_CRUST_SOURCES` (`earth_visualization_shells.py`) and
  `PHOTOSPHERE_SOURCES` (`solar_visualization_shells.py`) are handed to
  `surface_box`, which checks them and keeps nothing. `box_sources()`
  (`planet_visualization_utilities.py`) gives a panel the list resolved,
  each source once, with its address. NOTHING TIES A LIST TO ITS LEGEND
  ROW: no shell entry and no trace names one. `test_box_words.py` holds
  the two lists.
- THE WEBSITE'S FORM for sources in its i panel, ruled long since: one
  citation to a line, each web address a link (`gallery/source_list.js`).
- THE CHECKS are rows of `orrery_maintenance_run.py`'s CHECKERS; "Hover
  fit (L-608)", `test_hover_fit.py`, is the form for a check in a real
  browser: it says DID NOT RUN where there is none, which is not a pass.
- THE PAGE LOADS plotly.js 2.35.2 (Plotly 5.24.1), held below 6 since
  Dec 23 (L-611 (the orrery on a new computer)).

## Measured, in two saved scenes and one saved animation

Counted in the website's `gallery/` files, which hold the figures as the
orrery drew them. NOT MEASURED: a page from today's code, since JPL does
not answer from the coordinating session's computer. Part 1 does that.

- `solar_system_20260907_earth_shells_moon_gallery.json`: 57 traces, 27
  legend rows, EACH ROW WITH EXACTLY ONE HOVER TEXT. A shell's row is its
  drawing and one nameless cross that share a legend group; an orbit's is
  its line and one cross; a body's is one marker. The Rotation Axis has
  six traces and the Dipole Cone eight, one hover text each.
- `inner_planets_comets_solar_corona_20260207_1748.json`, older: 107
  traces, 107 rows, no legend groups. THREE ROWS HAVE NO HOVER TEXT, the
  tails marked inactive. NAMES REPEAT: "Vernal Equinox Direction (+X)"
  four times, "Borisov Closest Plotted Point" and "3I/ATLAS Closest
  Plotted Point" twice each.
- `mars_system_animation_psyche_phobos_flyby_gallery.json`: 14 traces, 11
  rows, "Psyche Closest Plotted Point" twice. EACH OF ITS 31 FRAMES
  CARRIES ALL 14 TRACES, markers included, so a frame may undo a dimming.

SO: a row is known by its place in the figure and its legend group, never
by its name. A row with no hover text must still select and hide.

## Holds, for both sittings

- THE FIGURE IN THE PAGE DOES NOT CHANGE: its data, layout and frames are
  the same to the byte with this work and without. That keeps every saved
  scene as it is, and it is checked, not assumed.
- The figure's own `Plotly.newPlot(` stays the first in the page, and
  the new script's text holds none of `var data =`, `var layout =`,
  `var frames =` or `Plotly.addFrames(`, the strings Studio searches for.
- A page outside the gate is the same to the byte: say how many kinds
  were compared, by name.
- Nothing is fetched: a page saved to work offline has all of it.
- The hover box kept on the screen (L-608) still works, its check green.
- Python stays ASCII with LF endings, the script's text included.
- Words a visitor reads go to Tony before they are built (L-566 (the
  panel's words)). The proposed ones are below, each marked.

## Sitting 1: the legend selects

BY THE DESIGN'S POINTS:

1. A click on a row: its object stays bright and all else dims; the row's
   name is marked; its box opens, a line running to its cross.
2. A click on it again: all as before. A click on another: it moves.
3. A double click: the object is hidden, its box with it; the row stays
   and a second double click brings it back. Plotly's own two (one click
   hides, a double click hides all others) no longer happen on this page.
4. The box stays inside the plot area, off the legend, at every turn of
   the view.
6. Pointing at a cross shows its hover as today and selects nothing.

- THE BOX IS THE PAGE'S OWN, not Plotly's (L-571's note of Dec 23, 17:59):
  it holds the row's hover words as they are today, all of them. Short
  words are L-612 (every hover box short and bulleted), after the panel;
  leave one place where the box takes its words, so that build changes
  one place.
- THE LINE ABOVE THE LEGEND. The figure keeps its sentence, for the saved
  scenes. On the orrery's page the script hides that one annotation and
  shows its own line in its place. PROPOSED, for Tony's yes in Part 1:
  "Click a name to select it. Click it again to let go. Double-click a
  name to hide it or bring it back."
- A ROW WITH NO HOVER TEXT is selected and hidden like any other, and no
  box opens.
- WHAT HOLDS A SELECTION: turning and zooming the view; the Fly To
  buttons; an animation while it plays, and after it stops; the camera
  following a body (`_inject_camera_tracking`). A row hidden by a double
  click stays hidden while other rows are selected. Hiding the selected
  row lets the selection go.
- FROM THE DESIGN RECORD, to meet again on the orrery's own pages: a
  click's redraw can move the view slightly unless the camera is handed
  back in the same call; a double click also reports its two single
  clicks, so the box may flash; a press on a cross reported nothing, so
  nothing is built on it.

### Part 1 of sitting 1: before any edit

On scratch copies, on Tony's computer, in a hidden browser, reported to
him in plain sentences:

- THE ROWS OF TODAY'S PAGES, counted as above: rows; rows with no hover
  text, with one, with more than one; repeated names; rows whose traces
  share no legend group. On five pages: the inner planets with the Sun at
  the center; Earth at the center with every shell; Jupiter at the center
  with its moons and shells; a plot of many objects; an animation. A ROW
  WITH MORE THAN ONE HOVER TEXT IS A STOP: the design gives it one box.
- THE DESIGN'S FIVE TESTS, each tried with a first script: the crowded
  field; the many objects, with the time one click takes; the animation
  while it plays; a window 600 pixels high; a page saved for no network.
- THE DOUBLE CLICK: whether the box flashes, and what waiting for the
  second click would cost each single click, as a time.
- THE PROPOSED LINE above the legend, shown in its place.

STOP and tell Tony if the code or a page contradicts this brief, if a
test fails in a way the design did not foresee, or if a click on a plot
of many objects takes longer than a second.

### Checks of sitting 1

- A NEW CHECK IN A REAL BROWSER, in `test_hover_fit.py`'s form, a row of
  the maintenance run after "Hover fit": a click selects and a second lets
  go; a click on another row moves it; a double click hides and another
  brings back; the box inside the plot area after a turn of the view; two
  rows of one name told apart. PLANTED: the script taken out, which must
  fail by name; one more of the session's choosing. Where there is no
  browser it says DID NOT RUN, which is not a pass.
- The figure the same to the byte; the pages outside the gate the same.
- The orrery's maintenance run whole; Tier-1 0 on the push gate.

### Tony's look, sitting 1

1. Earth at the center, every shell: click "Earth: Crust". Look for: the
   crust bright, the rest dim, its name marked, its box with a line. --
2. Turn the view all the way round. Look for: the box never on the
   legend, the line still at the cross. --
3. Click it again, then another row. Look for: back as it was; then the
   other row lit. --
4. Double-click a row, then again. Look for: gone, its row still there;
   then back. --
5. Point at any cross. Look for: its hover as before, nothing selected. --
6. Jupiter with its moons, and one animation while it plays. Look for:
   the same, and no stutter you mind. --

## Sitting 2: the i button and its panel

5. THE i BUTTON IS ALWAYS THERE. With a row selected its panel shows that
   row's name, its words whole, and its sources. With nothing selected it
   says how to use the legend.
7. A ROW WITH NO SOURCE LIST shows its words and "Sources not listed yet."
   (Tony, Dec 23, 13:59).

- THE OLD BUTTON LEAVES THE ORRERY'S OWN SCENES: inside the gate,
  `_inject_encyclopedia` is not added. Nothing a visitor can reach is
  lost, since the old button could not be pressed; say so in the report.
  Outside the gate it stays as it is. THE OLD CARDS' WORDS ARE NOT SHOWN
  in the new panel: their move is L-571's own later list, by the design
  record.
- THE WORDS in the panel are the row's hover words, from the page itself,
  not a second copy. A row with none: PROPOSED, for Tony's yes, "Nothing
  is written for this row yet."
- THE SOURCES. Tie each list to its row where the row is defined: the
  crust's and the photosphere's entries in `shell_configs.py` name their
  lists, and the writer resolves them with `box_sources()` for the rows
  in the figure, beside the figure and not inside it. Printed in the
  website's form, one citation to a line, each address a link that opens
  in a new tab. A CHECK: a box built with a list whose entry does not
  name it fails, by the box's name. Only two rows have a list today; the
  planets' are L-610 (every sentence cited in the i panel).
- THE PANEL WITH NOTHING SELECTED. PROPOSED, for Tony's yes in Part 1:
  "Click a name in the list at the right to select it. Its object stays
  bright and the rest dims. A box opens with a line to its place in the
  drawing, and this panel shows its words and their sources. Click the
  name again to let go. Double-click a name to hide it or bring it back.
  Pointing at a cross in the drawing still shows its box."
- WHERE THE BUTTON AND THE PANEL SIT is for Tony's eye: show him the page
  in Part 1 before the rest is built. The panel must not cover the
  legend, which is the list, and must fit a window 600 pixels high.

### Part 1 of sitting 2: before any edit

Read sitting 1's close and its notes on L-571, and say what differs from
this brief. Then on scratch copies: the panel for "Earth: Crust" and "Sun:
Photosphere" with their sources, for a body with none, for a row with no
words, and with nothing selected; the three proposed texts in their
places. STOP if a source list cannot be tied to its row without changing
the figure.

### Checks of sitting 2

- Sitting 1's check, extended: the button is there with nothing selected;
  the panel names the selected row; the crust's panel lists every source
  `box_sources(EARTH_CRUST_SOURCES)` gives, counted; a row with no list
  says "Sources not listed yet." PLANTED: a source taken from the list
  must change the count and fail.
- The figure the same to the byte; the pages outside the gate the same,
  the old button still on them.
- The maintenance run whole; Tier-1 0 on the push gate.

### Tony's look, sitting 2

1. Any plot, nothing selected: press i. Look for: how to use the legend. --
2. Click "Earth: Crust", press i. Look for: its words whole, and its
   sources, one to a line, each a link that opens. --
3. Click "Sun: Photosphere". Look for: the panel follows the row. --
4. Click a planet's row. Look for: its words, "Sources not listed yet." --
5. A Stars page. Look for: nothing changed. --

## Not in this work, by name

The old cards' words (`info_dictionary.py`, 182 of them) and their move,
the Stars' two tables first. The Stars' and the Earth System's pages. The
saved scenes and Gallery Studio's own copy of the old button. The short
hover boxes (L-612). The planets' source lists (L-610). The checkbox
tooltips. The website.

## Records, at each close

- A note on L-571 with what was built and measured; in sitting 2, a line
  on L-612 and L-610 saying where the box and the panel take their words
  and sources.
- orrery-coding-conventions says a cross shares its drawing's legend
  group "so it toggles with it" (its lines 128 and 144), still true of
  the double click. Whether the skill gains the legend's new behavior is
  for sitting 2's close; the skill is AT ITS CAP, 726 lines, so something
  moves out first, to `documentation/SKILL_HISTORIES.md`.
- Where We Are, AT its cap of 130 lines above the marker: replace, do not
  add. The ledger near its cap, 22,500 lines: read its row first.
- Ask Tony whether another session is working before the first edit.

## Starter prompt, sitting 1

```
This is a build session in the orrery repository,
palomas_orrery_for_github: the legend becomes the list. A click on a
legend row selects its object, a double click hides it. It is sitting 1 of
two for the orrery's i panel. Start from documentation/WHERE_WE_ARE.md,
then read documentation/DESIGN_L571_orrery_i_panel_20261223.md whole,
documentation/COORD_L571_orrery_i_panel_build_brief_20261223.md whole, and
L-571 and L-612 in the ledger. First the session-start gates on both
repositories, and that the orrery's HEAD holds all of them. Ask me whether
another session is working in the folder before you edit. Then Part 1 of
sitting 1 on scratch copies; report it before any edit, with the proposed
line above the legend for my yes, and stop at the brief's stops. Build
sitting 1 only. Tell me in a sentence what you are doing as you go. Close
with the checks as read, the files changed, my run order with one commit,
my look, and the token count.
```

## Starter prompt, sitting 2

```
This is a build session in the orrery repository,
palomas_orrery_for_github: the i button and its panel, with each row's
words and sources. It is sitting 2 of two; sitting 1, the legend that
selects, is built and looked at. Start from documentation/WHERE_WE_ARE.md,
then read documentation/DESIGN_L571_orrery_i_panel_20261223.md whole,
documentation/COORD_L571_orrery_i_panel_build_brief_20261223.md whole,
sitting 1's notes on L-571 in the ledger, and L-610 and L-612. First the
session-start gates on both repositories. Ask me whether another session
is working in the folder before you edit. Then Part 1 of sitting 2 on
scratch copies: say what differs from the brief since sitting 1, show me
where the button and the panel sit, and the three proposed texts for my
yes; stop at the brief's stops. Tell me in a sentence what you are doing
as you go. Close with the checks as read, the files changed, my run order
with one commit, my look, and the token count.
```

Brief written December 2026 with Anthropic's Claude Fable 5.2.
