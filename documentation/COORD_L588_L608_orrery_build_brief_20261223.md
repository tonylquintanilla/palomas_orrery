<!-- Doc-Kind: hand | Build brief for the orrery's half of L-588: the approved words for Earth's crust and the Sun's photosphere, the photosphere's and the chromosphere's colors, the Sun's two crosses parted, and the script that keeps a hover box on the screen (L-608), and each box's sources stored with its words. The words are checked. Carries the starter prompt. -->
# Build brief: Earth's crust, the Sun's photosphere, two colors and the hover box (orrery)

Built on orrery 8c83647a522ddc6f3c3ce0477146f4aaa2c262d6 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website a086b1ed at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 23, 2026. NOT IN THAT COMMIT: this brief, the
corrected words file, the check's report and this close, for Tony's push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Opus 5.6, no code). "Read" is
read at those commits; "measured" was run on scratch copies.

THE WORDS ARE READY: `WORDS_L588_crust_photosphere_20261223.md`, checked by
`REPORT_L588_words_check_20261223.md`, eight sentences reworded and
approved (Tony, Dec 23, 12:18: "Yes, approved.").

## The job, in one sentence

Put two approved boxes into the orrery with their sources, give two of the
Sun's layers their true colors, part two crosses, and keep a tall hover
box on the screen. The orrery only; the website's half is a later build.

## 1. The two boxes (L-588 (Earth's crust and the Sun's photosphere))

- Built with `surface_box`, as the planets' are, every figure printed from
  its row in `constants_new.py`, none typed.
- EARTH'S CRUST has four copies of its old words, read: `hover_text` and
  `tooltip`, both written out inside `shell_configs.py`'s Earth `'crust'`
  entry; `earth_crust_info` in `earth_visualization_shells.py`, which the
  checkbox's tooltip prints; and `create_earth_crust_shell`, dead code.
  The new words have ONE home, `earth_crust_info`, and the entry reads it.
- THE PHOTOSPHERE's have one, `photosphere_info` in
  `solar_visualization_shells.py`, already read by its entry.
- EARTH'S OLD BOX also says why the crust is drawn a little inside one
  Earth radius, and to untick the crust to see inside. Neither is in the
  approved words. They go; name them in the report.
- MEASURED, at the box's usual width: the crust 25 lines, the photosphere
  28. The planets' run from 24 (Mercury) to 41 (Jupiter).

THE SOURCES GO WITH THE WORDS, AS DATA. Tony, Dec 23, 11:17: "if we are
sourcing the color let's cite that in the i panel along with the other
citations for our words"; 12:06: "all citations for the hover text in the i
panel." READ: today a sentence with a figure has a source a program can
read, its row's; a sentence without one has only a comment in the code, so
no panel can show it (Mercury's panel cites nothing for its smooth
plains).
- So `surface_box` takes the box's sources beside its words, optional, as
  it takes `short`: each source's text and address, and the sentences it
  stands behind, by part and number. The words file's Q lines and the
  research report's list give all of them. A stored row's source is taken
  from the row, never typed again.
- THE CHECK: every sentence has a source, or is on a short list of
  sentences that only say what our ball shows; every number names a
  sentence that exists. A source taken away must fail, by the sentence's
  name.
- NOTHING SHOWS THEM YET IN THE ORRERY. The panel there is L-571 (the
  orrery's i button), after its design talk; the website's build prints
  them in its i panel, from this same list. The eight planets' lists are
  L-610 (every sentence cited in the i panel), not this build.

ROWS. New rows for the new figures, by provenance-discipline, each with
its source from the words file and the report it names. THE OLD ROWS STAY:
`EARTH_CRUST_OCEANIC_THICKNESS_KM`,
`EARTH_CRUST_CONTINENTAL_THICKNESS_KM`, `PHOTOSPHERE_TEMPERATURE_K`. The
website's words point at them, and changing one would change the page's
numbers under its old sentences on the next night. They leave with the
website's build; record that on L-588.
- `PHOTOSPHERE_THICKNESS_KM` (100 km) stays for the same reason and is no
  longer printed here: the new words use another definition, about 500 km
  (HOOD2011), a row of its own whose name says which it is.
- ONE HOME for figures already stored: the 4,000 kelvin
  (`CHROMOSPHERE_BOTTOM_TEMPERATURE_K`), the radius (`SUN_RADIUS_KM`), and
  the churning gas's depth, worked out from `RADIATIVE_ZONE_RADII`
  (0.713), not typed as 200,000.

## 2. Two colors (L-588)

TONY, Dec 23, 10:29, of the photosphere: "whatever it is, let's change the
color in the orrery to the correct color." 10:36, offered the same for the
chromosphere, whose box says it glows red and which is drawn blue: "Yes,
please, let's do that too."

| Layer | Today | New |
|---|---|---|
| Photosphere | rgb(255, 244, 214) | rgb(255, 242, 239) |
| Chromosphere | rgb(30, 144, 255) | rgb(255, 0, 82) |

- THE PHOTOSPHERE'S is in the words file, with its working and sources.
- THE CHROMOSPHERE'S is worked out the same way from one line of light,
  hydrogen's H-alpha at 656.28 nm. A screen cannot show so pure a red, so
  white is added until it can: (255, 0, 82), a pinkish red. NASA calls the
  layer "red and pinkish" at an eclipse
  (https://science.gsfc.nasa.gov/attic/eclipse2017.gsfc.nasa.gov/chromosphere.html)
  and names H-alpha as the cause
  (https://solarscience.msfc.nasa.gov/chromos.shtml), both from search
  excerpts, to be read live. IT IS ONE LINE'S COLOR AND NOT A MEASURED
  MIX: its other lines are left out. Say so beside the row.
- THEIR HOME (Tony, Dec 23, 12:06: "the orrery has the color map ... The
  source can go there."): a small table of its own in `orrery_colors.py`,
  for colors worked out from a measurement, each with its source and, for
  the chromosphere, that it is one line's color. Not `constants_new.py`,
  which the color map left on Nov 19 (L-432). `color_map` keeps one color
  for each body and is not changed. The photosphere's list of sources
  carries its color's, from that table; the chromosphere's box is not
  rewritten here, so its color's source waits there for the panels.
- WHERE THEY ARE DRAWN. The live code is `shell_configs.py`, the Sun's
  `'photosphere'` and `'chromosphere'` entries; they read the
  table. `create_sun_photosphere_shell` and `create_sun_chromosphere_shell`
  are imported or defined and called nowhere (read). Leave them, and add
  them to L-509 (obsolete code).
- THE CHROMOSPHERE'S CROSS has the default red border, which will not show
  on a red shell: `'info_border': 'white'`, as Mars's crust has.
- LEFT BLUE: the radiative zone, the same blue today. No light leaves it,
  so it has no color to match.
- NOT TOUCHED: the Sun's symbol, chlorophyll green, Tony's choice.

## 3. The Sun's two crosses, one on the other

FOUND while writing this, measured in the Sun's radii: with both ticked,
the photosphere's cross and the chromosphere's stand 0.003 apart, one on
top of the other. The dead function steps the chromosphere's 20 degrees
and says why; the live entry never got it. `'info_polar_deg': 20.0` on the
chromosphere's entry: then 0.365 from the photosphere's and 0.251 from the
rotation axis's. `test_info_crosses.py` holds it, planted back and caught.

## 4. A hover box stays on the screen (L-608)

TONY, Dec 23, 10:10: "A", a small script on the orrery's page that moves
a hover box up when its bottom would run off, for every body.

- THE CAUSE, read in plotly.js 4.1.1 (`loneHover`) and measured in Chrome:
  the box is centered on its point; its top is held on the screen, its
  bottom is not.
- WHERE. `_write_html` in `save_utils.py` writes every page the orrery
  opens or saves, and already adds three pieces: `_inject_encyclopedia`,
  `_inject_camera_tracking`, `_inject_grid_label`. This is a fourth.
- TRIED on test pages: a watcher on the box's `transform` that lifts it by
  what runs off the bottom, never past the top. Boxes of 31, 35 and 37
  lines ended on the screen. NOT TRIED: the orrery's own page, an
  animation while it plays, and a box after the view is turned.
- HOLD: a box that fits is not moved. A box taller than the window keeps
  its top. It works with no network, since a page can be saved offline.
- THE CHECK runs a real browser where there is one: a tall box on a low
  point, with the script and with it taken out, which must fail. Where
  there is no browser it says that it did not run, and is not counted as a
  pass.

## Part 1: before any edit

First read live: the two NASA pages behind the chromosphere's color, and
the page for the start of the Neoproterozoic era (EA-5c). Then, on scratch
copies, reported to Tony in plain sentences: both boxes as they will read,
whole, and each one's list of sources; the new rows by name, each with its
figure; the four sites of the crust's words; the crosses' distances; and
the hover box on the orrery's own page, the Pluto system with the Sun at
the center, before and after. STOP if the code contradicts anything here,
or a sentence would have to differ from the approved words.

## Checks

- `documentation/check_L558_surface_words.py` holds the eight planets'
  boxes to their words file, to the letter. The two new boxes are held the
  same way to theirs, a changed word planted and caught.
- The sources' check, above, with its planted fault.
- Every other body's hover the same, to the byte: say how many compared.
- Tier-1 is 0 on the push gate, and the orrery's maintenance run is whole.
- THE WEBSITE'S NIGHT with this half alone: nothing on the page should
  change. Show it from the export: no row the website points at changed.

## Tony's look

1. The Pluto system, the Sun at the center, the square low on the screen.
   Look for: the whole box. --
2. 2026 ED138, the Sun at the center. Look for: the same. --
3. Earth's crust. Look for: the new words, in three parts. --
4. The Sun's photosphere. Look for: the new words; a white ball, very
   slightly warm. --
5. The chromosphere, ticked with it. Look for: pinkish red, and two
   crosses apart, each easy to see. --

## Not in this build, by name

The orrery's i button (L-571). The planets' sources (L-610). The website's
half: its words, colors, crosses, short boxes, and the sources in its i
panel. The other
shells of the Sun and of Earth. Any drawing's size. Mercury's two
sentences (L-558 (the folds after Mars)).

## Closing

The checks as read; every file changed, by name; one commit; his look;
what is owed. Records: notes on L-588, L-608 and L-509 (obsolete code);
Where We Are, AT its cap of 130 lines: replace, do not add. Ask Tony
whether another session is working before the first edit.

## The one starter prompt

```
This is a build session in the orrery repository,
palomas_orrery_for_github: the new words for Earth's crust and the Sun's
photosphere with their sources, two of the Sun's colors, and a script that
keeps a hover box on the screen. Start from documentation/WHERE_WE_ARE.md,
then read documentation/COORD_L588_L608_orrery_build_brief_20261223.md
whole, documentation/WORDS_L588_crust_photosphere_20261223.md whole,
documentation/REPORT_L588_words_check_20261223.md, and L-588 and L-608 in
the ledger. First the session-start gates on both repositories, and that
the orrery's HEAD holds all of them. Ask me whether another session is
working in the folder before you edit. Then Part 1 on scratch copies;
report it before any edit, and stop at the brief's stops. Tell me in a
sentence what you are doing as you go. Close with the checks as read, the
files changed, my run order with one commit, my look, and the token count.
```

Brief written December 2026 with Anthropic's Claude Opus 5.6.
