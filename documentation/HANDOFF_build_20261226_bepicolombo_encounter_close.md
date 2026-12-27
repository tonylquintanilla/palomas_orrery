# HANDOFF: BepiColombo's encounter is finished; stage 2 next

Built on orrery 494b3c93b2f2190c43475d8a121481b0cbeb503e at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 6810100e672f312e914cf77678c26e57dc8fc85e at
https://github.com/tonylquintanilla/tonyquintanilla.github.io.
Local folders, under `C:\Users\tonyq\OneDrive\Desktop\python_work\`:
`palomas_orrery_for_github\` and `tonyquintanilla.github.io\`.
Type: BUILD. December 26, 2026, L-529 (guided encounters).
Follows `HANDOFF_build_20261226_bepicolombo_stage1_close.md`, whose "Worth
knowing" still holds; where the two differ, this one is right.

## Where it stands

The encounter is live and passed on Tony's phone: "Looks great! Thanks. We
can close." Both repositories are pushed and the live run is clean. The
records of this close are his to push; the next session's base is the
commit after 494b3c93 that holds this file.

## The job: stage 2, and nothing else

Tony: "THEN stage 2, item 9a of the brief: Mercury's Hill sphere and sodium
tail as rows in the live rooms. One question at a time, in plain words."
And: "If building it raises a question about how something should look or
read, that session asks me directly."

Item 9a, `COORD_L529_bepicolombo_build_brief_20261225.md`: the Hill sphere
at its smallest size, with a dashed circle at its largest; the tail away
from the Sun; Mercury's line on the front page opens on its globe with the
tail; the opening view stays framed on the globe, and the tail runs out of
the picture.

## Read first

1. Both CLAUDE.md files, then `documentation/WHERE_WE_ARE.md`.
2. L-529's notes of Dec 25 and 26, and the brief's item 9a.
3. The skills interactive-exhibit and gallery-cache-builder: a room's row
   and `data/objects_config.json` are changed only by the ways they name.
4. The website's `INTERACTIVE_AS_BUILT.md`, for the rooms' rows and "A
   story: BepiColombo's arrival".

## What is ready for it

- The words, approved: `room_words.mercury` in `data/objects_export.json`,
  from the orrery's `encounter_words.py`. They are true on any date; the
  story's dated ones, in `encounter_words`, are not for the rooms.
- The sizes: the MERCURY_HILL_SPHERE_ and MERCURY_SODIUM_TAIL_ rows in
  `data/constants_export.json`.
- The drawing's rules: in the orrery, `mercury_visualization_shells.py`; on
  the website, `tailWidthKm` and `tailDots` in `gallery/encounter_story.js`.

## Watch for

- The tail's room box is 19 lines by the orrery's count (34 characters to a
  line), the limit itself. Measure it in the room before anything is added.
- The Box fit walk is already red, on the Moon's box: 20 lines against 19,
  40 of 17,184 checks. Not this work's; do not mend it without his word.
- `?scene=mercury` is Mercury's address; `?exhibit=mercury` is no room.
- If words change, the orrery is pushed first, then the website's pull
  (`python gallery_maintenance_run.py --pull`), then the website.
- Sources in an i panel are listed by name, never numbered (his ruling).

## Open, not stage 2's

- Mio's release: ESA 8,847 km up, JPL's path 8,489. Not explained; the i
  panel says so.
- Mio's sunshield: still attached at ESA's last word, Dec 18; more promised
  by mid-January 2027. The page does not mention it.

Handoff written December 2026 with Anthropic's Claude Opus 5.6.
