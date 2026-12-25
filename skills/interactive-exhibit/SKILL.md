---
name: interactive-exhibit
description: How an interactive exhibit (a room in interactive.html such as ?exhibit=earth) is designed, built, verified and carded for the Paloma's Orrery gallery. Covers the exhibit switch and boot path, the assembler driver spec, the JS feature handoff, the shared chrome (drawer, nav cluster, frame zoom, i-panel, HUD, consent gate, back link), what is per-body, the served-data provenance contract, what a room opens on (the arrival block) and the shell-key stamp the renderers apply, the drawer order, who may write data/objects_config.json, the Mode 5 phone sequence, and carding an exhibit through Studio. Use when adding or changing an exhibit (Earth, Jupiter, the stars), touching sun* chrome in interactive.html, deciding what an exhibit may render, or editing the served words with store_writer or exhibit_store_editor. Not for propagation math (gallery-assembler), the nightly builder (gallery-cache-builder), or the Studio/converter chain (gallery-pipeline). Do not use for projects other than Paloma's Orrery.
fires_when: a room or exhibit in interactive.html (?exhibit=); its drawer and chrome (nav cluster, frame zoom, i panel, HUD, text box, consent, back link); the served words and numbers a room prints and where they come from (store_writer, exhibit_store_editor, objects_config.json); what a room opens on; testing a room (the gallery run's checks, tools/headless); carding an exhibit in Studio; a Lagrange point's marker and box, a name's side (label_side_for); an encounter (data/encounters/, tools/encounter_fetch.py, its player); a card's fold beside a row (Scenes, Encounters, Links); a date a visitor reads (UTC); a page change's walks
---

# Interactive Exhibit

Read this file in 3 parts: lines 1-250, 251-520, 521-738.

Skill version: 1.61 | 2026-12-24, with Anthropic's Claude Opus 5.6, at
palomas_orrery @ 57e14aba and gallery @ f950adc5. v1.61 (L-610): a
planet's line speaks for the planet. 1.59 out.
Earlier: 1.60 | 2026-12-24, with Anthropic's Claude Opus 5.6, at
palomas_orrery @ f1b021a4 and gallery @ 1eb2cf4a. v1.60 (L-588): a
surface's box prints its view's part in every room.
Older entries: documentation/SKILL_HISTORIES.md, with the day each moved.

## Contents

Generated from this file's headings. skills_index.py --check fails
if this list and the headings disagree (L-418).

- What an exhibit is, and what this skill is not
- Rules
  - Design before code [QUALITY]
  - One chrome, many rooms [QUALITY]
  - Provenance is part of the build [CRITICAL]
  - What a room opens on is SERVED, not coded [QUALITY]
  - One drawer for every centre [QUALITY]
  - One picture: the folds and the view's middle [QUALITY]
  - A room's three views [QUALITY]
  - A card beside a body sits in a fold of its kind [QUALITY]
  - The Solar System room's drawer: bodies, not shells [QUALITY]
  - A point is a marker, and a name has a side [QUALITY]
  - A room's drawer lists its shells where each begins [QUALITY]
  - A shell trace carries its key [CRITICAL]
  - Only two tools write the served config [QUALITY]
  - One check reads the file the browser fetches [CRITICAL]
  - Logic that needs no browser lives in its own file [QUALITY]
  - Never mutate a plot from inside a Plotly event handler [CRITICAL]
  - Scene text is scenery [QUALITY]
  - The frame zoom and the grid agree [QUALITY]
  - Aspect is read, not assumed [QUALITY]
  - Hover text gives km and au [QUALITY]
  - Phone first, and the conditions are stated [QUALITY]
  - A guide asks for one action and waits for it [QUALITY]
  - An encounter is a package played in a room of its own [QUALITY]
  - A visitor reads UTC; JPL's dates are on JPL's clock [QUALITY]
  - The touch path is not the mouse path [QUALITY]
  - Hover text is written for the visitor [QUALITY]
  - A feature's info link: NASA if specific, else Wikipedia [QUALITY]
- Adding an exhibit: the order
- Install and verify

## What an exhibit is, and what this skill is not

An exhibit is a ROOM in `interactive.html`, chosen by `?exhibit=<key>`.
It runs the shared `assembler` package in Pyodide against the served
cache (Python assembles the scene), and JavaScript draws the body's
features (`feature_renderers.js`). The Sun (`?exhibit=sun`) is the
worked example and the template; the Solar System Explorer is the
default room and predates the pattern.

Three neighbours own the layers beneath and beside this one:
- gallery-assembler: the propagation math, resolver, cache reader,
  trust system, golden artifacts, Mode 5 as MEASUREMENT, and the rule
  never to mutate a plot from inside a Plotly event handler.
- gallery-cache-builder: how `data/solar-system/` is produced nightly.
- gallery-pipeline: Studio -> json_converter -> index.html for FIGURE
  cards. An exhibit's card is the one place this skill touches Studio.

This skill holds the rules. What the page does now, which function or
file does it and in what order, is the gallery's `INTERACTIVE_AS_BUILT.md`,
at its root beside `interactive.html` (L-522): a session reads the
section for the part it changes, and changes that page in the commit
that changes the page's code. The gallery run's "As-built names" row
holds its code names to the code.

## Rules

### Design before code [QUALITY]
An exhibit starts as a conversation with Tony, zero code: what is in
the arrival frame and what waits in the drawer; the half-range floor;
which of the body's features exist in the served entry today and which
must be added; what is Earth-specific (or Jupiter-specific) chrome, if
anything. Each round gets simpler.

### One chrome, many rooms [QUALITY]
Before adding a second room, grep interactive.html for `sun` inside the
shared pieces above and decide, piece by piece: rename, parametrize, or
leave (with a reason). A second copy of the drawer is the Parallel
Pipelines failure one page wide. When a shared piece changes, both
rooms are Mode 5 targets.

The naming carries a debt: most shared pieces are called `sun*` because
the Sun was first. Rename or parametrize them, never copy them under
`earth*`: one drawer, one nav cluster, one HUD, one i-panel, the body a
parameter through the `EXHIBITS` table; the rename is deferred (L-309).
The pieces one by one, and which are shared: the gallery's `INTERACTIVE_AS_BUILT.md`,
The anatomy of an exhibit.

### Provenance is part of the build [CRITICAL]
An exhibit renders only what its served entry carries, and every
number a visitor reads carries its provenance in the served data, not
in the page. A served number, its citation and a body's words are
copies the orrery's tools write; each changes in the orrery, never by
hand in the gallery. Its rules for new work:
- A fact about a feature is served with that feature's words, never
  typed in a renderer; the Typed facts check gates it.
- A served note (`source_note`) holds only a drawing choice; wording
  that bears on a citation goes on the store's row.
- A hover prints a unit it is served and never converts a served
  number to print it.
- A pointer is never aimed at a conversion name; a slot drawn in
  another unit is written from its row's served units, and nothing is
  multiplied in the gallery.
- A computed distance prints by the larger of two errors.
- Scattered dots are the orrery's stored drawing; the website draws
  them as given and places none itself.
- A drawn edge is fuzzy for one of three reasons (L-410, Tony,
  2026-10-17): nature thins out with no edge, a FADE, following a
  measured fall-off where one exists, else a drawing choice its hover
  names; a real edge that moves, sharp, with a drawn device for the
  motion; an edge known only as a range, a drawn choice and words, never
  a fade. A `stored_fade` is the orrery's stored dots, named by its
  `dots`; each served edge's sentence is that number's `hover_line`.
- An exhibit is done when Store drift reads MATCH for its pointers, by
  name, where the export does not serve the link; for a pointer the
  export serves (MAR099's), the checks are Config mirror and Pointer
  join. NOT IN STORE is fixed by adding the constant to the store,
  never by removing the pointer.
- Where the website and the orrery both draw an object, they agree, or
  the difference is written down (L-484, Tony's rulings of 2026-11-03;
  the check is not built yet). It is bounded by what both draw: an
  object with no orrery key is named every run, outside it. Five
  layers: the same object (JPL record, name); the same numbers, from one
  sourced row; the same span of time; the same words; the same picture
  meaning (solid flown, dashed predicted, one symbol to a kind; colour a
  chosen difference). The words have ONE HOME, the orrery's export: a
  website sentence is copied from it or is a listed exception with its
  reason, and a shorter phone text is the orrery's cut by a rule, never
  rewritten (the rule is L-511's design). An exception is CHOSEN (a
  reason and Tony's date, printed quietly, no end) or OPEN (an end
  condition and its handle, a warning every run), kept apart in a file
  the check reads; an undocumented difference fails.
- A provenance gap found elsewhere is recorded, one ledger row per
  class, not chased.
What the page does, and where: the gallery's `INTERACTIVE_AS_BUILT.md`,
Provenance is part of the build.

### What a room opens on is SERVED, not coded [QUALITY]
What a room opens on is served: a body's `arrival` block in
`data/objects_config.json`, or a room's entry in the config's `"rooms"`
section, never code. With no block nothing is hidden, and there is no
floor under the opening view. The page reads both directly, so a
change to them reaches a visitor on the push alone, while a shell's
words wait for the cache to be rebuilt; say which when telling anyone
what a change will do. Past the served window a room draws the last
day its data covers and says so; it never goes blank, and the
resolver's gate is not moved. A shared link carries the rows ticked
and the minute shown; Reset still puts back the room's own opening.
Center on opens a centre's fold with what its arrival block names, most
often its symbol alone (L-535); a body that serves views gets its World
rows instead, nothing unticked (Dec 18). The Sun's Center on is the Solar
System view. The guide's Center on Earth is any other's (Dec 19).
A front-page line opens a scene of its own (L-578, Dec 12): its main
bodies and the Sun, the list closed. THE LIST BUTTON IS TWO OVALS
(L-593, L-596; Tony, Dec 21): the name's, always, a tap opening the list
at that row or group; the count's, only where there is one, "3 not drawn,
1 outside", a tap opening it at the first of them. No count takes the
name's place. Counts are worked out, never typed; "not drawn" goes once a
row is ticked or unticked, until Reset (Dec 13). A planet's line opens
its World view, the moons a list chosen once and served, never worked
out at run time. Only the plain opening draws the inner four. Reset in a
scene puts that scene back (Tony's ruling, Dec 12, 16:06).
What the page does, and where: the gallery's `INTERACTIVE_AS_BUILT.md`,
What a room opens on is SERVED, not coded.

### One drawer for every centre [QUALITY]
The rooms are one tree: the Solar System room is its root, and a body
with something served around it is a centre. Every centre's drawer is
built by one builder from one plan, the centre's fixed row first; a
new centre adds a compose row to `EXHIBITS`, never a second drawer.
Which bodies are centres, and which objects are a centre's children,
is read from the config, never typed. Each centre's Reset puts back
what that centre opened on and never touches its fixed row.
What the page does, and where: the gallery's `INTERACTIVE_AS_BUILT.md`,
One drawer for every centre.

### One picture: the folds and the view's middle [QUALITY]
The root is one picture as well as one drawer. What is fetched around
a body folds under that body's row, read from the config's
`center_slug`, never typed. A moon is drawn at its planet's place by
ADDING the planet's position to the moon's own elements, never by the
retired subtraction. Before a centred view is drawn, the whole drawing
is shifted so the middle is the scene's origin, in 64-bit numbers,
because a phone's WebGL holds 32-bit floats. A fold is drawn, and its
stored drawings fetched, the first time it is needed. Find brings a
child's fold open under its parent's row. The trail atop the drawer is
the path down the tree to what is in focus, moved by Go To, Center on,
Home and Reset. Center on Earth draws its Sun line, one of
Earth's World rows, as `?exhibit=earth` does (Dec 18; left out before).
What the page does, and where: the gallery's `INTERACTIVE_AS_BUILT.md`,
One picture: the folds and the view's middle.

### A room's three views [QUALITY]
Earth, the Sun, the seven planets (Dec 18) and the Pluto system (Dec
22, below) each serve three
views, World, Measured and Everything: what we see, measure and infer
(L-578, L-593). `?exhibit=earth`, `?exhibit=sun` and a planet's front-page
line open on World. The body's `views` block in `data/objects_config.json`
holds them, written by `store_writer.add_views` and `restate_views`, never
typed; a step names shells and rings by served key, guides by row key and
moons as its `children`, and sits inside the next.
WORLD IS THE ONE STORE of what a planet opens on: its line's scene names
its centre alone, its arrival block no rows, and Center on reads the same
step; the Arrival check fails a second list. A view opens and Resets on
the farthest thing it draws: an orbit, or a shell around another body,
plus 20 percent; a shell around the middle one zoom tap wider than that,
1.92 times its reach (Tony, Dec 17). A shared link keeps its rows, no
view pressed. Encounters open none.
A PRESS OPENS THE WORDS (L-597): a view pressed, World again included,
opens the surface's box in that view's words; the opening and Reset open
none. A surface's box, in every room (L-588), prints its name and that
view's part; Earth's and the Sun's others grow by view, save one whose
numbers sit in its sentences; a moon's or a ring's box is whole.
A PLANET'S LINE SPEAKS FOR THE PLANET (L-610; Tony's "B", Dec 24), in
Earth's room too, not the Sun's: a press's box is titled with the planet's
name; the i panel, pressed or not, holds the planet's own text, the surface's
three parts, and both their sources. Go To the surface gives the surface's own.
A BODY WITH NO SURFACE (L-596; the Pluto system, a center of mass) names
no shell in any step; the views change its OWN box, in three parts: its
description, the orrery's `measured_note` with the figures, and its
`inferred_note`. The code asks whether a row carries its own parts, never
which body it is; every other body's own box stays whole.
THE CONTROLS EACH OWN ONE THING (L-593; Tony, Dec 17: "The 3 views are
an entry point only not a menu."):
- The three buttons set the starting body's own rows. They leave when
  the middle leaves that body, or the visitor ticks or unticks any row,
  the view's open box closing with them (Dec 19).
- A tick changes its one row.
- Center on moves the middle and unticks nothing. While the visitor has
  changed nothing, it brings a body that serves views its buttons, on
  the view last pressed. Go To is no change, save to a moon or a shell.
- Home moves the middle back to the starting body, no row changed.
- Reset alone unticks a visitor's rows; World and the buttons return.
What the page does, and where: the gallery's `INTERACTIVE_AS_BUILT.md`,
A room's three views.

### A card beside a body sits in a fold of its kind [QUALITY]
A card placed beside a row (`drawer_row`) is listed under that row in a
fold of its kind, in this order: Scenes, Encounters, Links, Saved
pictures. A fold is drawn only when it has a card. An encounter's card
is marked as one. A link's is known by its address being another
website's, by the lobby's own test, and it alone may have no place: it
is then in no fold. A tap on a scene or an encounter keeps the room's
place for Back; a link opens in a new tab and keeps nothing. Find
counts each kind by its own name. The logic is
`gallery/picture_folds.js`, held by the run's Picture folds row; the
drawer walk is a gate of the gallery run, at night too (L-545).
As built: the gallery's `INTERACTIVE_AS_BUILT.md`.

### The Solar System room's drawer: bodies, not shells [QUALITY]
It is the same drawer as every room's. The decisions rows of bodies
need are made in `gallery/solar_system_drawer.js` and checked there;
the page only touches the DOM and Plotly. Each control acts on one
thing: every group is always listed, folded shut, and there is no See
more, by Tony's ruling that it be permanent. Nothing ticks many bodies
at once, save a spacecraft or a comet and its companions. Selecting
moves nothing; only Go To moves the view. Each group is JPL's own
class for its bodies, one class to a row, save the comets: Closed and
Open orbits, each comet's JPL class a sentence on its row (L-578 part
D). A row's description_first puts its served description first in the
i panel (R7, Dec 12). Every frame the room sets
(the opening, a tick, Home, Reset, Center on, Go To) takes a body's
whole drawn orbit or path, by its reach along the widest axis, plus 20
percent; a shell by the rule above (A room's three views); no ceiling.
What the page does, and where: the gallery's `INTERACTIVE_AS_BUILT.md`,
The Solar System room's drawer: bodies, not shells.

### A point is a marker, and a name has a side [QUALITY]
A Lagrange point is its marker alone, the orrery's open square, named
beside it at the minute shown, placed around another body by ADDING, as
a moon is; the fetched centre rules the drawer. A name's side is set per
body (`presentation.label_side_for`) on Tony's look (Mode 5).

### A room's drawer lists its shells where each begins [QUALITY]
Each shell takes its place in the drawer at the distance where its
nearest part begins. The order is READ from the served rows by
`gallery/drawer_order.js`, never typed, so a new shell takes its place
with nothing else to change. A shell whose distance cannot be read
keeps its place and is named in the room's notes; it is never guessed.
The order is only as right as the drawing, so it rests on the Drawn
ends check. Naming a row opens its own feature's words, and one row is
one thing. A centre's children take their places among its shells by
strict distance, where each one's orbit as drawn comes nearest the
centre (`DrawerOrder.plan`; Earth's Moon between the magnetotail and
the Hill sphere); the centre's fixed row stays first.
What the page does, and where: the gallery's `INTERACTIVE_AS_BUILT.md`,
A room's drawer lists its shells where each begins.

### A shell trace carries its key [CRITICAL]
`gallery/feature_renderers.js` stamps `meta.shell_key` on every trace
belonging to a served shell -- the key it sits under in the object's
features, not its display name. `stampShell()` does it at nine sites,
and `stampLink()` carries an existing key across so the two stamps
cannot overwrite each other in either order.

The arrival rule tells three kinds of trace apart by that stamp: a SERVED
SHELL carries a key and is drawn only if `drawn` names it; the MOON is legend
group `moon`; a FRAME ELEMENT carries no key and is always drawn.

A FRAME ELEMENT THE RENDERERS DRAW (v1.20, L-465) says so: every trace
of it carries `meta.frame_element: true` and no shell key, as the Sun's
rotation axis does (`renderRotationAxis`). `smoke_arrival.js` FAILS on a
marked trace that carries a key, and on an unmarked one with none.
Earth's guides (`gallery/earth_geometry.js`) never pass through here.

The Earth room's Sun line, how it follows the ticks: the gallery's `INTERACTIVE_AS_BUILT.md`,
The Earth room's Sun line.

THAT IS WHY THIS IS CRITICAL. A shell trace that loses its stamp reads
as a frame element and is DRAWN -- the failure is a room opening on more
than it should, which no compiler and no page error will mention.
`documentation/smoke_arrival.js` therefore checks that EVERY trace the
feature renderers build carries a key, and names by legend group any
that does not. Add a renderer, or a branch inside one, and stamp it.

A shell is matched one way, by its key; do not add a second.

### Only two tools write the served config [QUALITY]
`data/objects_config.json` is hand-formatted and a person reads its
diffs, so nothing rewrites it wholesale. Two tools edit it IN PLACE,
sharing one scanner (`tools/mirror_constants.py`'s `parse_with_spans`)
so they cannot come to disagree about the file's layout:

- `tools/mirror_constants.py` writes the NUMBERS and, since v1.16,
  their CITATIONS (`source`), pulled from the
  orrery's export. A number changes in `constants_new.py`, never here.
- `tools/store_writer.py` writes the WORDS and the arrival settings, and
  `tools/exhibit_store_editor.py` is the window over it.

WHAT THE WRITER MAY TOUCH IS AN ALLOW LIST BUILT BY READING THE CONFIG,
not a list of exceptions: a served shell's words, its `panel_words`
among them (sentences moved from its hover to its i panel for the
hover's line limit); a belt's parallel words, its `details` (for the i
panel) among them; `drawn` and `moon`; a rooms-section room's `drawn`
and `highlight`. It edits a served number's `source_note`, the one
member it may also remove; a number's own sentence (`hover_line`) is a
word a patch writes. A refusal list must foresee every way of being
wrong; an allow list, only what is right. A surface serves its words in
three fields (L-558): `description`, what we see; `measure`, what we
measure; `about`, what we infer; and `source_items`, their sources (L-610).
`tools/surface_words.py` writes them from the orrery's `surface_box`,
each figure a mark filled from its row.

How a centre gets its opening (`add_arrival`): the gallery's
`INTERACTIVE_AS_BUILT.md`, its section A centre gets its opening.

A ROW IN THE ROOMS SECTION (a body's place in a room's list, a group's
`about`) is outside the allow list: a build session places it by an
in-place edit, checked as JSON and by the drawer walk; the objects
mirror reads those rows and never rewrites them (L-578, Dec 11).

AN OBJECT'S PARENT IS ITS FETCHED CENTRE (v1.33, L-515): the writer
accepts at `/objects/<i>/parent` only that object's own `center_slug`,
and the Tree parents check holds the config to it. Nothing the page
draws reads `parent`; the drawer reads the tree from `center_slug`.

A SERVED SHELL IS A MEMBER CARRYING A DISPLAY `name`: the rule the Cache
in step check counts by and the renderers stamp, so all three agree.

EARTH'S TWO RADIATION BELTS ARE THE EXCEPTION while served as they are:
PARALLEL LISTS under one group key, `van_allen_belts`, ticking together
as one choice, with no note and no source. Earth's word list holds 16
rows against 15 tick boxes ON PURPOSE; a change that makes them match
has probably dropped the belts from one list.

### One check reads the file the browser fetches [CRITICAL]
On 2026-09-17 both rooms broke on the live site while eleven checks
passed; none read the served cache, the file the browser fetches
(L-336).

So: for anything a visitor sees, ask WHICH FILE THE BROWSER ACTUALLY
FETCHES, and make one check read that file. Two exist now and both gate
the gallery runner. `tools/check_cache_in_step.py` compares the served
cache against the config it was built from. `gallery_maintenance_run.py
--live` fetches the served page's files and compares them with the working
copy: each file the page fetches by name, in `SERVED_FILES` (36 at gallery
`768d1c98`), a new one added in the push that adds it (L-339); and the
positions files, read from the config by the cache builder's own rule
(`positions_files`, `serves_positions`), never typed (L-423).

### Logic that needs no browser lives in its own file [QUALITY]
Tony's ruling, 2026-09-18 (L-338). His reason first, because it is his:
to limit the growing size of `interactive.html`. The second reason is
that a check can then reach the logic as a FILE, not as text cut out of
the page between two comment lines.

It is not a call for a general reorganisation. Logic moves out WHEN A
BUILD ALREADY TOUCHES IT (`gallery/arrival.js` first, then
`gallery/solar_system_figures.js` and the rest), and a file the page
loads by a script tag joins `SERVED_FILES` in the same push.

ONE SCOPE QUESTION IS OPEN and Tony should settle it the first time it
matters: his reason covers bulk that is not logic at all -- a long block
of styling, say -- and the testability reason says nothing about that.
Ask rather than assume.

### Never mutate a plot from inside a Plotly event handler [CRITICAL]
A relayout from inside `plotly_click` re-enters the update machinery
and the page dies. Defer with `setTimeout(0)`. Full record:
gallery-assembler field note, L-278. Chrome that only READS (the HUD
reads the camera each animation frame) is exempt; anything that calls
`Plotly.*` from an event is not.

### Scene text is scenery [QUALITY]
Anything that must stay legible at every zoom and angle belongs in the
page, not the scene. Text drawn in the scene shrinks with distance, is
clipped at the box boundary, and floats for edges beside the camera
(L-289, first build, failed on the phone). Labels, chips, triads,
notes: page chrome.

### The frame zoom and the grid agree [QUALITY]
`+`, `-` and Home change the range AND the dtick together through one
rule (`sunGridDtick`). The arrival layout must set dtick by the same
rule, or Plotly picks its own and the grid chip disagrees with the grid
(L-289, 2026-09-06: 0.2 vs 0.1 AU on arrival). Mouse-wheel is camera
zoom and leaves the spacing alone by design.

### Aspect is read, not assumed [QUALITY]
Chrome that projects from the camera reads `aspectratio` from the full
layout. 1:1:1 is the Sun's choice, not a law (Tony: "sometimes the ticks
are not isometric").

### Hover text gives km and au [QUALITY]
Standing convention inherited from the orrery (orrery-coding-conventions);
how both are written is provenance-discipline's display style, from the
rule's build (L-560).

### Phone first, and the conditions are stated [QUALITY]
Mode 5 runs portrait on Tony's phone before desktop. Sequence: arrival
frame (what is in view, grid = chip); rotate (triad follows; nothing
floats); + / - / Home and the four arrows (grid re-labels, chip follows;
a tap turns the same slice of screen at any zoom); drawer (the row's
left end ticks on the first try; a hidden shell draws and the view
rescales to hold it; GO on an unticked shell ticks and frames it); a
shell NAME (focus, the i-panel, and its text box -- mid-view with no
arrow on a portrait phone, pinned to the marker elsewhere; the whole box
on screen; sentences unbroken); a MARKER tap (the page's one text box
opens on the first tap, the same box naming the row opens: left-aligned,
a sentence to a bullet, the feature's colour on its border; a tap on
empty space closes it); the i panel's "Report a problem" link opens the
form with the note started; the HUD note (hover on desktop, tap on
phone); Gallery button then browser back; then desktop,
where a mouse resting on a marker opens the same box and moving off
closes it. Report each
trial with its conditions -- device, orientation, arrival or after
which action -- per gallery-assembler's Mode 5 as Measurement. A
headless run here measures the mechanism; only the phone measures
legibility.

UPRIGHT ONLY (Tony's ruling of 2026-11-12, 13:18 and 13:44, L-527): a
room is built and tested upright. Held sideways it shows one line, "This
room works best with your phone upright.", in the cards' yellow, and the
picture still turns and zooms; a guide pauses and goes on at the same
step upright. Sideways is not supported, so what it does to the drawer
is not a fault; the phone look and the walks are upright, and sideways
they check only the line and the pause. A saved picture, Earth
Science's above all, may still be landscape; a room is not.

EVERY BOX FITS THE SMALL PHONE (L-597; Tony, Dec 19: "Yes the Small
phone"): at most 19 lines at 375 x 667, held by the run's Box fit walk.
A taller box shows chosen whole sentences, the short box: their numbers
sit beside the words in the served config (`box_short`), Tony approves
the cut, no sentence is reworded, and the i panel keeps every one. A
body's lines are NUMBERED BY KIND (its class, words, distance, period,
orbit), so a number names the same kind of line on every body. The
walk counts today and on A WARNING DAY, every body held and its box
longer by that sentence, which `?hold=all` shows.

A SESSION THAT CHANGES THE PAGE READS THE WALKS (v1.46, L-545; Tony,
2026-11-21: "should this be method?"). The drawer walk and the clock
walk are the gallery run's rows `Drawer walk` and `Clock walk`
(`run_walk.py`), by day and at night, each with its dashboard button, a
scene made at the run's minute and a planted fault shown caught. Their
library, pinned whole by `walks_library/package-lock.json`, is
`WALKS_LIBRARY`; not the lock's, the row is UNREACHABLE and names the
install command; at night after a failed install, NOT RUN, not red, and
the title says so (Tony's ruling B). After a change to
`interactive.html` or a script it loads, the closing report gives both
rows' counts and any red check by name, from the gallery run on a push
copy (L-543). A NEW GALLERY-RUN ROW NEEDS A DASHBOARD BUTTON in the
orrery: the brief says who adds it, and the closing report names it as
owed (L-550).

### A guide asks for one action and waits for it [QUALITY]
L-527, Tony's rulings of 2026-11-11 and 12. A first visit's guide is
cards over a room, each asking for ONE action and moving on only when
that action is done; anything else leaves the card as it is, and a card
whose action is already done moves on at once. The cards give
instructions only: every fact stays in the text boxes, which carry
their sources, so the guide adds no claim to source. A card ends on the
page's own signal, from the function that does the thing (a box opened,
the menu, Center on, a tick), handled by a timer, never inside a Plotly
event; a turn, which Plotly does not report, is read from the live
camera each frame. A camera move the guide makes is worked out from
what is drawn (Take me there's view of Halley's orbit), never from a
typed number. The end card leads back to the front page's ways in,
`index.html#start` or a step back for a visitor who came from there, so
the phone's Back does not reopen the room (L-595). The steps, words,
setting and sums are
`gallery/first_guide.js`; a change to them changes the gallery run's
First guide row in the same commit, and a change to the room's chrome
-- a new piece a card must not cover, a renamed function a step listens
to -- is walked with `tools/headless/walk_first_guide.js` before it
ships. Where each piece is: the gallery's `INTERACTIVE_AS_BUILT.md`, A
first visit's guide.

### An encounter is a package played in a room of its own [QUALITY]
An encounter is a COMPLETED pass, opened from the fold of the body it
is centred on; craft that pass together share one. The body's Hill
sphere sets its window and opening view, a craft that loitered at its
edge entering at its last crossing inward; each view runs on an even
clock (L-529; `documentation/DESIGN_encounters_20261120.md`).
- THE PACKAGE lives under `data/encounters/`, written by hand by
  `tools/encounter_fetch.py`: JPL's positions and velocities around the
  centre, every body at the same moments, so each frame is a moment JPL
  was asked for. It refuses a body JPL names otherwise, and a second
  run with the same answer writes nothing. The night never runs, swaps
  or commits it; the run's Encounters row holds each pass to the plan's
  event on the craft's entry.
- NOTHING IS TYPED: a pass's date is read from the plan, whose moments
  are on JPL's clock (TDB) and are converted before they print as UTC
  (L-541); the card names the package, the centre and the craft.
- THE PLAYER applies each frame with `Plotly.update`; `Plotly.animate`
  redraws a 3D scene whole and resets its camera. A room with no
  Pyodide waits for the page's load before it draws. Whatever opens a
  text box pauses it. Its button answers the press, not the click.
- A NON-ASCII MARK in the page is written as its `\u` escape, and the
  file's bytes are checked: an edit tool wrote raw characters instead.
As built: the gallery's `INTERACTIVE_AS_BUILT.md`, Encounters.

### A visitor reads UTC; JPL's dates are on JPL's clock [QUALITY]
v1.45, L-541 (Tony, 2026-11-21: "Yes"). Every date a visitor reads is
UTC, and the date line is the visitor's own minute. A served `jd`, an
orbit's date and a plan's moment are on JPL's clock (TDB), about 69 s
ahead. The assembler converts once (gallery-assembler, One seam) and
hands the page `moment_utc_jd` to print and `moment_tdb_jd` for lookups
and drift; no page subtracts one from the other. A day printed from a
JPL date is taken back to UTC first (`planDay`); a served point's is
then read at the nearest minute (`SolarSystemFigures.servedDay`),
since daily points are asked 9 s before UTC midnight. Only a body's
source line names JPL's clock.

### The touch path is not the mouse path [QUALITY]
Plotly fires no camera events during a touch rotation; chrome that
follows the camera reads it directly (`scene._scene.getCamera()`) once
per frame. In a 3D scene a finger's TAP can arrive as a hover: Plotly
sends a pick as `plotly_click` only under 5 px from the finger, else as
`plotly_hover`, so a finger's hover that follows its tap is that tap
and opens what a click opens, once per press (L-523). A finger never
rests, so anything that opens on a mouse's hover opens on a tap and
closes on a tap elsewhere. A `hidden` attribute loses to a more
specific display rule; write the hidden rule at least as specific.

**A scene relayout must carry the live camera.** A 3D replot re-applies
the camera stored in the layout (`gl3d/scene.js`, `setViewport`), and a
touch rotation never updates that stored copy. So any `Plotly.relayout`
touching the scene -- opening a label, changing margins -- sends
`scene.camera`, read live, alongside whatever it came to change.
Otherwise the view snaps back to wherever the last mouse event left it.
(L-318, read from plotly.js v2.35.2.)

One text box, for a tap and for Go To: the gallery's `INTERACTIVE_AS_BUILT.md`,
One text box.

**A line break inside a sentence is soft.** Hover text is wrapped twice
-- at `HOVER_WIDTH` (70) for the desktop box and again at
`SUN_LABEL_WRAP_CHARS` (34) for the phone's text box -- so a hard `<br>`
that only keeps a desktop line short leaves an orphan word on the phone.
Write it as `GalleryFeatures.SOFT_BR` (`<br soft>`): Plotly draws it as
a break, because its text splitter reads a tag's name only up to the
first space (`src/lib/svg_text_utils.js`), and the phone's wrapper turns
it back into a space. A hard `<br>` stays for paragraph and list breaks.
`documentation/smoke_hover_budget.js` fails on a hard break inside a
sentence. (L-318 round 4.)

**A 3D tap takes the nearest drawn point from EVERY trace,** so a
shell's text-less dots win over its one info marker. For a finger or a
pen `sunTapPicking(gd)` keeps text-less traces out of the pick and
widens the search to `SUN_PICK_RADIUS_PX`; it is re-applied after every
plot. The desktop is untouched. (L-318 round 6; Tony: "always opens on
first tap." The mechanism: SKILL_HISTORIES.md.)

### Hover text is written for the visitor [QUALITY]
Tony's standing rule, 2026-09-16: "In general we should avoid compressed
language in the hovertext." It is the protocol's Register Rule -- which
governs how Claude writes to Tony -- applied to what a visitor reads.
A hover names the thing and says it plainly. Project vocabulary
("served", "sourced", "drawing choice", "trusted arc", "L shell") and
capitalised labels ("DECLARED", "A DRAWING LIMIT", "FROZEN") are
compression: a visitor has not been through the conversation that gave
them meaning. The rule changes the WORDS, not the facts or the caveats.
A caveat stays beside its number, in words a visitor can use -- "It is
not a measured distance" rather than "DECLARED -- ... Not a measurement."
Citations, equations and served caveats live in the i panel (L-231);
the hover is the glance. Reworded hovers go to Tony before they ship.
(L-331; the orrery's own hovers follow under orrery-coding-conventions
and L-321.)

**Its reach, the packed clause, and the test** (v1.48, L-558; Tony, Dec
1, 11:26: "this principle should be in the skill"). The rule reaches
every word a visitor reads: a hover, a box's sentence, a panel's line,
a period's sentence, a drawer row's words. Beside project words and
capital labels, a third compression: THE PACKED CLAUSE, ordinary words
carrying a step the reader was never given ("one orbit JPL gives each
night", "the box gives both"). The test, run before Tony sees a draft:
one thing per sentence; who does what said with a verb; every "it",
"that" and "both" with its noun in the same sentence or the one before;
a number followed by what it counts; a technical term kept, and
explained only where that helps (the rule below); then read as someone
who has seen no other page. Tony judges the words; he is not their first check.
The rule covers approved words a build REUSES for a new case, as much as
words it writes: the reused sentence is read again for the case, and a
change goes to Tony (L-566: Europa's and Ganymede's "two nights only").

**No website hover ends with a pointer to the i panel** (v1.27, L-494;
Tony's option C of 2026-10-26). A first visit is greeted by a note
under the i button, "More information and the sources for everything
you see are here.", with a Got it button; Got it, or a tap on the i
button, puts it away for good in that browser. The Hover budget check
fails on a hover ending with the old sentence; the orrery's own hovers
keep their pointer line (orrery-coding-conventions 1.12).

**A group's class is explained first** (v1.27, L-443; Tony's "Approved"
of 2026-10-26 to documentation/WORDS_L443_glosses_20261026.md). A drawer
group row serves an `about`: what its JPL or IAU class name means, in
plain words. It is the first bullet in the text box and the i panel of
every body in the group, before the body's own words
(`classAbout` in the room's compose). The class name stays JPL's; the
`about` is its gloss, by the rule below.

Readability, Tony's three asks of 2026-10-24: the gallery's `INTERACTIVE_AS_BUILT.md`,
Readability.

**A source's terms are kept** (v1.26, L-443; v1.56, L-558). Tony,
2026-10-26, of JPL's: "We should keep these correct words and explain
them when they should be explained." Dec 15, of any source's: "They're
not jargon, they're just necessary for the explanation", explained
briefly or left "up to the reader to find themselves". Plain words are
not simpler words: the term a source uses stays (perihelion, equatorial
radius, tropopause, dynamo), and a paraphrase loses the word a visitor
would search for. An explanation is optional: once, where the term is
met. No word is cut for being technical without Tony; a check's list
of such words is advice. One thing, one term: "rotation period". US
spelling in a visitor's words (Tony, Dec 15); a quotation keeps its own.

The i panel, one sentence to a bullet: the gallery's `INTERACTIVE_AS_BUILT.md`,
The i panel, one sentence to a bullet.

### A feature's info link: NASA if specific, else Wikipedia [QUALITY]
Every drawn feature carries exactly one link, its `info_url` in
`data/objects_config.json` (Earth's two belts carry the parallel list
`info_urls`), and the i panel shows it as "Read more at NASA" or "Read
more at Wikipedia". Tony's rule of 2026-09-02, until v1.10 only on the
ledger (L-265):
- A NASA page SPECIFIC to the feature; a general hub page does not count.
- Otherwise the feature's English Wikipedia article.
- One exception, by his word: the corona shells take Wikipedia's.
- Every link is a URL a search or fetch returned live on the day it was
  chosen. None is recalled.
The words a room does serve follow the hover rule above, each number
with its source.
A redrawn feature keeps its link while the page still describes what is
drawn (L-406). Choosing the link is method and
needs no ruling; whether a feature is drawn at all is Tony's.

## Adding an exhibit: the order

1. Design round with Tony (above). Record rulings in the ledger item
   before code.
2. Served data: confirm the body's entry in `data/objects_config.json`
   has every feature the design draws, each measured value with
   value / unit / source / orrery_constant; add what is missing to the
   STORE first, then to the entry; confirm the nightly builder covers
   the body (gallery-cache-builder) and `coverage_index.json` lists it.
3. Code: one row in `EXHIBITS`; a driver spec whose `center` is the body; the
   body's half-range floor; the layout builder's per-body values; i-panel copy
   with sources inline. What goes in `objects` is whatever the resolver
   accepts against that centre -- RUN it, do not infer it. The Sun room passes
   `["sun"]`. Earth as an object is rejected, because the cache stores it
   relative to the Sun, so the Earth room passes `["moon"]` and Earth's own
   shells arrive by the centre-features path (L-291). Reuse the shared chrome
   by parameter (L-309 on names).
4. Pre-test here: `node --check` on the page script; a stand-in scene
   for chrome that can run without Pyodide (the CDN is blocked in the
   sandbox, so the exhibit itself cannot start here -- say so in the
   handoff); and `documentation/smoke_hover_budget.js`, given
   `interactive.html` as well as the renderers, which counts each
   hover's lines (soft breaks count; hard breaks inside sentences fail),
   holds every hover under `CEILING` (17, a ratchet that only comes
   down), measures the phone's text boxes with the page's own wrapper,
   and fails on a hover that still ends with the old sentence pointing at
   the i panel (L-494). A checker passes on what it does not look at:
   when adding a room, add it to this suite before trusting its green.

   **THE HEADLESS RECIPE** (Claude-only, `tools/headless/` in the
   gallery repo): the gallery's `INTERACTIVE_AS_BUILT.md`, The headless recipe.

5. Push; `gallery_maintenance_run.py --live`; Store drift reads MATCH
   for the new pointers the export does not serve, by name; Config
   mirror and Pointer join hold those it serves.
6. Mode 5 on the phone, sequence above; fix; repeat.
7. Card. FIRST read `gallery/gallery_metadata.json` for a card whose
   `live` already opens `interactive.html?exhibit=<key>`: Studio refuses a
   second one, and a card made some other way may already exist. Then Studio
   -> New Interactive Card (L-288) -> pick the scene (`live_scene_urls()` in
   `tools/json_converter.py` reads the keys of the page's `EXHIBITS` table,
   and the older branch form too) -> title, placard, sources -> it lands in
   Storage -> in the editor, File > Reload from disk (an open editor does not
   see Studio's write, and its Save All would write over it) -> place it;
   featured puts it first on its hall's page (the front page shows no Featured
   since Dec 11, L-578). Never make an exhibit card with the editor's Copy
   Card to Room: the copy keeps the source card's pairing tag (field note
   2026-09-10).
8. Ledger: the exhibit's item closes on Tony's Mode 5, not on the push.

## Install and verify

Author here: `skills/interactive-exhibit/SKILL.md` in the orrery repo.
Install to the account (Plugins, in the claude.ai sidebar). Run
`skills_index.py` so the manifest in PROJECT_INSTRUCTIONS.md carries the
version. The session that installs a version cannot verify the install
(The Installed Skill Equals the Repository's Copy). Earlier installs,
1.0 to 1.46, and three field notes of September (L-334, L-288):
documentation/SKILL_HISTORIES.md, under interactive-exhibit.
