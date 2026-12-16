<!-- Doc-Kind: hand | The survey of the website's half of eight planets' surfaces (L-558, the folds after Mars), Part 1 of the build brief, run on throwaway copies before the orrery's half is built, on Tony's word. Three of the brief's stops are reached: the box, Pluto, and Mercury's and Venus's buttons. Written by a Code session, Claude Opus 5.5. No code changed. -->
# Survey: the website's half of eight planets' surfaces (L-558), Part 1

Built on website 115d679e69aadd850590ad4feda4050eae589228 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main) and orrery b9da4c11cbefd3d93bd37e3a2f0199280dd80b28 at
https://github.com/tonylquintanilla/palomas_orrery (branch main), both
read 2026-12-16 in Tony's folders, each equal to GitHub. The website's
folder is clean. The orrery's has one edit waiting, in Tony's own run
record copy (`WHERE_WE_ARE_12-15-26_1135_run_record.md`).

The brief: `documentation/COORD_L558_surfaces_build_brief_20261213.md`,
Half 2, Part 1. Run BEFORE Half 1, on Tony's word ("Run the survey
now", Dec 16), after he was told the orrery's half is not built.

## How it was run

- Two throwaway copies of the page's files in the session's scratch
  folder, never in Tony's: A as it stands; B with a stand-in group
  `interior` on each of the eight planets, written where the night
  writes it (the config, the cache's `feature_configs.json`, and the
  index's records, which is where the room's driver reads a body's
  features), and `"interior"` added to `SHELL_SET_KEYS` in B's
  `gallery/feature_renderers.js` (the brief's schema, step 1).
- Each member as Earth's crust is served: `name` ("Crust", or "1 bar
  level" for a giant), `radius` in km from the orrery's row as it
  stands at b9da4c11 (Mercury 2439.7, Mars 3396.2 equatorial: Half 1
  changes both), `planet_radius`, the orrery's colour, `opacity` 1.0,
  `n_points` 40, `marker_size` 3.0. Citations are marked SURVEY
  STAND-IN.
- MERCURY carries its approved words (ME-1a to ME-5c), stored the way
  Earth's crust's are: `description` what we see (questions 1 and 2);
  `radius_note` the radius sentences (question 3, its figure from the
  served radius); `about` what we infer (question 5, its 35 km from a
  stand-in member). Mercury has no question 4. The other seven carry a
  one-sentence stand-in.
- Both rooms' scenes made with `run_room_driver.py` at 2026-12-16
  17:56 UTC; the page booted by `page_harness.js` in jsdom. Measured:
  the mechanism, never what a visitor sees. The phone has not seen it.

## The answers

1. THE BOX. STOP: it needs a new stored shape and new drawing code.
   - Stored as Earth's crust is, the box a tap opens prints the name,
     the `description`, the shell's own radius line ("Radius: 2,439.7
     km (0.0000163 AU)") and the `radius_note`, one sentence to a
     bullet (`GalleryTextBox.bullets`). The `about` and the `note` are
     not in the box: the i panel prints them (`renderSunInfo`), with
     the link and the sources, and not the `description`.
   - So Mercury's box shows what we see and the radius sentences, 13
     lines; what we infer shows only in the i panel. No stored field
     prints a part's heading.
   - The radius prints twice: the shell's own line and ME-3a's
     sentence.
   - Printed whole, Mercury's box would be about 24 lines (13, a blank
     line, and question 5's sentences wrapped at the hover's 70
     characters: 10). The Hover budget check holds every hover at 17
     or fewer (`CEILING` in `documentation/smoke_hover_budget.js`, a
     ratchet that only comes down). The other seven were not measured.
2. A ONE-MEMBER GROUP IN KM. `renderShellSet` draws it: 1601 points
   for `n_points` 40, stamped with its shell key (`crust` or
   `cloud_layer`), its box as above. It needs `interior` in
   `SHELL_SET_KEYS`; without it the group falls to the dispatcher's
   warning.
3. MERCURY AND VENUS. The surface reaches the page (the driver hands
   features to every drawn body that has its own orbit). Its row,
   "Mercury: Crust", sits in Mercury's fold directly under Mercury's
   row, unticked; Venus's the same. Serving it changes what the list
   offers: Mercury's and Venus's rows gain "Center on Mercury" and
   "Center on Venus", because a body with something served around it
   is a centre. The drawer walk's check that Venus, with no centre,
   shows a label where Center on would be, will turn red.
4. PLUTO. STOP: the build serves seven. The room's driver hands a
   body's features to the page only for a drawn body with its own
   orbit (`_drawn_parents`, then `_fold_features`, in the Solar System
   driver in `interactive.html`). Pluto is drawn as a child of the
   Pluto system, so its served surface never reaches the page: no row
   in the Pluto system's scene, none from the Sun's. Drawing it needs
   new code in the driver.
5. THE BUTTONS. STOP: two differ.
   - Mercury's scene: "Mercury" before, "Mercury: Crust (not drawn)"
     after. Venus's: "Venus", then "Venus: Crust (not drawn)". The row
     in focus moves from the planet to its unticked surface; a tap
     still opens the list at the planet. Why the opening's focus lands
     there is not traced.
   - Unchanged, words and landing: Mars "Mars"; Jupiter "Jupiter";
     Saturn "3 not drawn", landing on Hyperion; Uranus "Uranus";
     Neptune "1 not drawn", on Nereid; the Pluto system "4 not drawn",
     on Styx.
   - The Scene walk (`walk_line_scenes.js`): A, 292 checks, all pass;
     B, 16 of 292 fail. Two are the two buttons. Fourteen are
     "listed and not drawn: <planet>: <surface>" in
     the seven scenes the surface reaches, on arrival and after Reset:
     the walk holds R4 of Dec 12, "a planet's line also draws every
     feature served in its fold", and the page leaves the surface
     undrawn, as the brief wants (Dec 13). The walk's rule needs the
     surfaces set apart in Part 2.
6. THE POINTS. On arrival, A and B the same in every scene: the plain
   opening 1473; Mercury 369; Venus 369; Mars 1105; Jupiter 14360;
   Saturn 10688; Uranus 2945; Neptune 2209; the Pluto system 1105.
   A surface ticked adds 1601. The frame: Mercury and Venus go to the
   shell times 1.100 (0.0000188 and 0.0000465 au); Mars and the four
   giants keep the frame on their moons (the frame 7.9 to 30.4 times
   the shell), by the fold's frame rule, so "the shell whole plus 10
   percent" holds only where nothing larger is ticked in the fold.
   Untick: the view kept in all seven.

## Recorded, not chased

- The shell's radius line prints "AU" in capitals; the display style
  of L-560 (a digit is earned) says "au". Every served shell prints it
  so today.

## Not done

- No file in either repository was changed by the survey. Its scripts
  (`make_b.py`, `make_b_index.py`, `probe.js`, `probe_rows.js`,
  `probe_scene_rows.js`, `probe_lines.js`) stayed in the scratch
  folder and are not kept.
- Not measured: the other planets' box lengths; a phone.

Session written December 2026 with Anthropic's Claude Opus 5.5.
