<!-- Doc-Kind: hand | Build brief for the website's half of L-588: Earth's crust and the Sun's photosphere in the approved words, each view showing its own part, their sources in the i panel, the photosphere's and the chromosphere's colors, the short boxes, and the four old rows' removal. What was read in both repositories, Part 1, the checks, Tony's phone look. Carries the starter prompt. -->
# Build brief: Earth's crust and the Sun's photosphere on the website (L-588)

Built on orrery c7a9b253571ccd8e038d8e9e8bbc2ac33d0363ff at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website c840f5e8674dc48bb31e5166b988e6f48cc34b53 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 23, 2026, evening. NOT IN THAT COMMIT: this
brief and the i panel's, for Tony's push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Fable 5.2, no code). "Read" is
read at those commits. Nothing here was run on a phone or in a browser.

THE WORDS ARE READY AND IN THE ORRERY: approved and checked
(`WORDS_L588_crust_photosphere_20261223.md`,
`REPORT_L588_words_check_20261223.md`), built there and passed at Tony's
look (a40bb384). The website copies them; it writes none.

## The job, in one sentence

Carry the two approved boxes to the website with their sources and their
colors, so that in Earth's and the Sun's rooms the surface's box changes
with the view as a planet's does. Both repositories: the website mostly,
the orrery for the short boxes' numbers and, last, four old rows.

ONE SITTING, as an estimate from reading: the tool that carried seven
planets' surfaces is extended to two more, and the page already prints a
surface in three parts.

## Why, in Tony's words

Dec 18, 15:12: "I have to save 588. That's basic, so otherwise the
visitor gets thrown off." On Mars the three buttons change the surface's
box from what we see to what we measure to what we infer; on Earth and
the Sun the same buttons make the box grow. Dec 17, 11:10, "A": a box
under a views bar shows its view's own part, and "the i panel should
consistently hold all the words of the 3 views too."

## Read in both repositories

- WHAT IS SERVED TODAY (`data/objects_config.json`). Earth's crust,
  `earth_interior.crust`: `description`, `radius_note`, `about`, `note`,
  and four figures, `oceanic`, `continental`, `coldest`, `hottest`. The
  photosphere, `sun_structures.photosphere`: `description`, `about`, and
  `thickness`, `temperature`. The chromosphere is in another group,
  `solar_atmosphere.chromosphere`. Mars's crust, the form to reach:
  `description` (what we see), `measure`, `about` (what we infer),
  `box_short`, one member for each figure its words print.
- THE TRANSMITTER. `tools/surface_words.py` runs the orrery's modules,
  records each `surface_box` call, and writes a planet's surface into the
  config: its group `interior`, its key `crust` or `one_bar_level`, its
  members linked to their rows, its words through `tools/store_writer.py`,
  its color, opacity and cross border, its `box_short`. Its list,
  `SERVED`, names seven planets. Its record,
  `documentation/fixture_surface_words_L558.json`, is what the website's
  check reads at night. EARTH'S AND THE SUN'S GROUPS AND KEYS DIFFER from
  the seven's, and their entries already exist with other members.
- ITS RECORDER TAKES `**kw`, so the orrery's `sources` and `shows` reach
  it today and are dropped. `box_sources()` in the orrery resolves a list:
  each source once, text and address, a row's taken from the row.
- THE VIEWS. Earth's and the Sun's steps say `box`: `description`,
  `figures`, `whole`, one depth for every shell in the room, a box that
  grows. A planet's steps say `see`, `measure`, `infer`.
  `gallery/room_views.js` `boxText` cuts the first three by marks in the
  text and reads the last three from `meta.box_parts`. So in these two
  rooms the surface alone needs its view's own part while every other
  shell keeps the growing box. The skill's rule holds: the code asks
  whether a row carries a surface's parts, never which body it is.
- THE i PANEL'S SOURCES. `gallery/source_list.js` `panelSources` prints a
  served `source_items` list, one citation to a line, or else the
  group's one `source`. A sentence with no figure has no source served
  today (L-610 (every sentence cited in the i panel)).
- THE COLORS SERVED: the photosphere rgb(255, 244, 214), the chromosphere
  rgb(30, 144, 255). The orrery's since a40bb384: rgb(255, 242, 239) and
  rgb(255, 0, 82), in `orrery_colors.MEASURED_COLORS`, each with its
  source. Earth's crust is rgb(70, 120, 160) in both; not touched.
- THE CROSSES. The orrery stepped the chromosphere's cross 20 degrees and
  gave it a white border. `gallery/feature_renderers.js` reads a served
  `info_polar_deg` and `info_border`. Where the Sun's two crosses stand on
  the page was NOT READ: Part 1 measures it.
- THE FOUR OLD ROWS: `EARTH_CRUST_OCEANIC_THICKNESS_KM`,
  `EARTH_CRUST_CONTINENTAL_THICKNESS_KM`, `PHOTOSPHERE_TEMPERATURE_K`,
  `PHOTOSPHERE_THICKNESS_KM`. Searched in both repositories' code and
  data: only `constants_new.py`, the two copies of the export, and the
  website's config name them. The 17 new rows are in the website's export
  since its night of Dec 24, 01:46 UTC.
- THE SCENE WALK stops a pass at 600 seconds (`WALK_TIMEOUT_SECONDS`,
  `tools/headless/run_walk.py`); measured Dec 23 at 470 alone and 544 in
  company on Tony's computer, 443 at night (L-588's note).

## The work

1. THE TWO BOXES, by the transmitter, extended to Earth's crust and the
   Sun's photosphere where they are served today: same keys, same places
   in the config. Their words become `description`, `measure`, `about`,
   to the letter as the orrery prints them; one member for each figure,
   linked to its row; the old members and the fields `radius_note` and
   `note` leave. Name in the report every sentence a visitor loses, whole.
   The record gains the two; the comparison holds them at night.
2. EACH VIEW ITS OWN PART. In Earth's and the Sun's rooms the surface's
   box shows what we see in World, what we measure in Measured, what we
   infer in Everything; with no view pressed, the box as a planet's is:
   its name, what we see, the radius line. EVERY OTHER SHELL IN THOSE
   ROOMS READS AS TODAY. The i panel holds all three parts.
3. THE SOURCES IN THE i PANEL. The transmitter carries each box's list,
   resolved by the orrery's `box_sources()`, never typed again, and the
   panel prints it in its present form, one citation to a line, each
   address a link. A figure's source is not printed twice. The
   photosphere's color's source is in its list; the chromosphere's is
   carried to its panel too (Tony, Dec 23, 11:17).
4. TWO COLORS AND TWO CROSSES, read from the orrery's entries, not typed:
   the photosphere's and the chromosphere's colors; the chromosphere's
   white border and its 20 degree step, if Part 1 finds the crosses one
   on the other here as they were in the orrery.
5. THE SHORT BOXES (L-597's rule). Where a part is taller than the small
   phone's box, 19 lines at 375 by 667, its kept sentences are chosen by
   number in the ORRERY's `surface_box(short=...)`, beside the words, and
   carried across. WHICH SENTENCES ARE KEPT IS TONY'S: shown to him whole
   in Part 1, before any edit.
6. THE FOUR OLD ROWS LEAVE `constants_new.py`, last, once nothing on the
   website points at them. TWO PUSHES IN ORDER: the website's first, then
   the orrery's. The other order leaves the website pointing at rows the
   export no longer has.
7. THE SCENE WALK'S LIMIT is raised, to a figure Part 1 proposes from the
   three measured times, with the reason beside it.

## Holds

- The words have one home, the orrery. No sentence is typed or reworded
  on the website; a difference fails the comparison, by its sentence.
- Only `tools/mirror_constants.py` and `tools/store_writer.py` write
  `data/objects_config.json`, in place; a row a tool cannot reach is
  placed by an in-place edit and named in the report.
- A config change is not on the page until the cache is rebuilt
  (gallery-cache-builder): the session rebuilds it, and one check reads
  the files the browser fetches.
- Every other shell's box and panel in both rooms the same to the letter:
  say how many compared.
- The seven planets' surfaces unchanged: the comparison says so.
- NO OUTSIDE MODEL is asked, as for the planets' slice (Tony, on Where We
  Are's Settled list: "Our sourcing is robust. None of this is code.").
  ASKED OF TONY Dec 23 for this slice, since L-588 records it as not
  ruled; if he says otherwise this line is amended before the build.

## Part 1: before any edit

On scratch copies, reported to Tony in plain sentences:

- Both boxes as the page will print them, in each of the three views and
  with none pressed, with each part's line count on the small phone.
- THE SHORT WORDS, where a part is over the limit: the kept sentences,
  whole, for his yes.
- Each panel's list of sources, counted against `box_sources()`.
- Every sentence the website loses, whole: the crust's `radius_note` and
  `note`, "mostly basalt" and "mostly granite", and the rest.
- The Sun's two crosses: how far apart on the page, in the Sun's radii.
- The four old rows: that nothing but the config and the exports names
  them, searched again.
- The walk's new limit, as a number.

STOP and tell Tony if a sentence would have to differ from the orrery's,
if another shell's box changes, or if a source cannot cross without being
typed again.

## Checks

- `tools/surface_words.py`'s comparison: nine surfaces, the two new ones
  held to the orrery's words, a changed word planted and caught by name.
- The views: a check that the crust's box differs in the three views and
  that another Earth shell's grows as before, one fault planted.
- The sources: each panel's count equal to the orrery's list, one source
  taken away and caught.
- The website's maintenance run whole, its walks included; the orrery's
  whole; Tier-1 0 on the push gate; Store drift and Pointer join clean
  with the four rows gone, in both working copies.
- THE FIRST NIGHTS after the two pushes: named in the close as owed.

## Tony's phone look

1. Earth's room, World: tap the crust. Look for: what we see, short. --
2. Press Measured, then Everything. Look for: the box changes to what we
   measure, then what we infer; it does not grow. --
3. Tap another Earth shell in each view. Look for: as before. --
4. The crust's i panel. Look for: all three parts, and its sources, one
   to a line. --
5. The Sun's room: the same three steps on the photosphere. Look for:
   a white ball, very slightly warm. --
6. Measured: the chromosphere. Look for: pinkish red, its cross apart
   from the photosphere's. --

## Not in this build, by name

The orrery's i panel (L-571, its own brief of this date). The planets'
source lists (L-610). Pluto's surface (L-587 (a feature of a body drawn
at another's place)). Any other shell of Earth or the Sun. Any drawing's
size. The orrery's short hover boxes (L-612 (every hover box short and
bulleted)). Mercury's two sentences (L-558 (the folds after Mars)).

## With the i panel's sittings

Both builds open `shell_configs.py` and the two shells' files in the
orrery. ONE WRITER IN A FOLDER AT A TIME: this build starts only when no
sitting of the i panel is open, and says which of them HEAD already holds.

## Closing

The checks as read; every file changed, by name, in each repository; two
commits, the website's pushed first; his phone look; what is owed.
Records: notes on L-588 and L-610; interactive-exhibit's sentence on
Earth's and the Sun's boxes ("grow by view") corrected in this session,
with its version; Where We Are, AT its cap of 130 lines: replace, do not
add. Ask Tony whether another session is working in either folder before
the first edit.

## The one starter prompt

```
This is a build session in both repositories, tonyquintanilla.github.io
(the website) and palomas_orrery_for_github (the orrery): Earth's crust
and the Sun's photosphere on the website, in the approved words, each
view showing its own part, with their sources and colors. Start from the
orrery's documentation/WHERE_WE_ARE.md, then read
documentation/COORD_L588_website_crust_photosphere_build_brief_20261223.md
whole, documentation/WORDS_L588_crust_photosphere_20261223.md whole, and
L-588 and L-610 in the ledger. First the session-start gates on both
repositories, and that the orrery's HEAD holds all of them. Ask me whether
another session is working in either folder before you edit. Then Part 1
on scratch copies; report it before any edit, with the short words for my
yes, and stop at the brief's stops. Tell me in a sentence what you are
doing as you go. Close with the checks as read, the files changed in each
repository, my run order with the website pushed first, my phone look,
and the token count.
```

Brief written December 2026 with Anthropic's Claude Fable 5.2.
