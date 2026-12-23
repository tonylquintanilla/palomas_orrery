<!-- Doc-Kind: hand | Closing handoff of the orrery's build of Dec 23, 2026: Earth's crust and the Sun's photosphere in their approved words with their sources, two of the Sun's colors, its two crosses parted, and the script that keeps a hover box on the screen (L-588, L-608). -->
# Handoff: Earth's crust, the Sun's photosphere and the hover box (orrery)

Built on orrery 172391ada12719ed9b7e61123387e9c9e50e26e0 at
https://github.com/tonylquintanilla/palomas_orrery (branch main), with
website a086b1ed190e8091fed10aca0f8e235bd3031931 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main) read and not edited. Both read live Dec 23, 2026. NOT YET
COMMITTED at this writing; the pushed commit is in Tony's run record.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

By a Claude Code session, Claude Opus 5.6, by
`COORD_L588_L608_orrery_build_brief_20261223.md`. What was built and what
was measured is in the ledger: the notes of this hour on L-588 (Earth's
crust and the Sun's photosphere), L-608 (a hover box that runs off the
bottom) and L-509 (obsolete code).

## What the next session must check is there

- `constants_new.py`: the "L-588 block", 17 rows from PERCENT_PER_WHOLE to
  SUN_CONVECTION_ZONE_DEPTH_KM. `constants_rows.py`: `source_of`.
- `planet_visualization_utilities.py`: `surface_box(sources=, shows=)`,
  `source_problems`, `box_sources`.
- `EARTH_CRUST_SOURCES` and `PHOTOSPHERE_SOURCES`, in the two shells modules.
- `orrery_colors.py`: `MEASURED_COLORS`. `save_utils.py`:
  `_inject_hover_fit`.
- `test_box_words.py`, `test_hover_fit.py`, and a seventh planted fault in
  `test_info_crosses.py`.

## For the website's build

- The old rows leave with it: EARTH_CRUST_OCEANIC_THICKNESS_KM,
  EARTH_CRUST_CONTINENTAL_THICKNESS_KM, PHOTOSPHERE_TEMPERATURE_K and
  PHOTOSPHERE_THICKNESS_KM, once nothing on the page points at them.
- `tools/surface_words.py` there reads the eight planets' boxes only, and
  takes `sources=` and `shows=` without failing (read, not run).
- EA-5c's source is the row's, not the words file's (L-588's note).
- It carries the colors, the crosses, the short boxes and the sources in
  its i panel, and the Scene walk's time limit (L-588's note of Dec 23,
  10:20).

## Open

- Tony's look, five lines, in the brief.
- The orrery's i button (L-571), a design talk, is where these sources
  will show on the orrery's own page. Until then nothing there shows them.
