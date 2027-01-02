<!-- Doc-Kind: hand | The close of the asteroid words and centers build (L-603, L-547): what the orrery did with a refused center, what it does now, and Tony's look. -->
# HANDOFF: the asteroids' words first, and centers that work (L-603, L-547)

Built on orrery 5a413e2588c2fc942dec63020fca04dd5247dc0c at
https://github.com/tonylquintanilla/palomas_orrery (branch main); the website,
https://github.com/tonylquintanilla/tonyquintanilla.github.io, was not touched.
Local folders, under `C:\Users\tonyq\OneDrive\Desktop\python_work\`:
`palomas_orrery_for_github\` and `tonyquintanilla.github.io\`.
Type: BUILD. January 1, 2027, from
`documentation/COORD_L603_asteroid_words_and_centers_brief_20270101.md`, all three parts.
Not committed.

## What the orrery did when a center was refused

Run before any change, in a throwaway copy. Eros and Itokawa on January 2, 2027: the plot opened
with the center's own dot and nothing else, and the status line said "Plotting complete." The
animation did the same. JPL's reason was only in the console. A plot that began inside Eros's dates
and ended after them drew the bodies and dropped every orbit, in silence.

## What was built

1. THE WORDS. The five descriptions are in `celestial_objects.py`, to the letter of the brief, each
   one paragraph after its "Horizons: <id>." opening, and in the five tooltips of
   `info_dictionary.py`. The sources on the entries stand.
2. THE HOVER. The field 'words_first' on an entry puts its words at the top, one sentence to a
   bullet, then everything else in its order, then "Horizons: <id>". The bullets are
   `surface_box`'s own wrapping, now `bullet_lines`. Lines are 72 characters, the width that breaks
   Gaspra's as the brief drew them.
3. THE CENTERS. 84 are offered, where 100 were. The 18 carry 'center_refused', with the reason and
   the day; their ids and center_ids are unchanged. Five carry 'center_dates', JPL's own moments,
   read again that night. Picking one shows its dates under the center menu. A plot or an animation
   outside them is not drawn, and a box and the status line say why.

## The new sentences a person reads, for Tony

- Under the menu: "JPL can center on Eros only from January 2, 1996 to the start of December 31,
  2009." JPL's last moment is 00:00 that day, so "the start of".
- In the box, that sentence, then: "Your plot runs from January 2, 2027 to January 30, 2027, so it
  was not drawn. Choose dates inside JPL's, or another center."
- For a refused body typed in by hand: "JPL cannot center on Itokawa, so your plot was not drawn.
  Choose another center."

## Beyond the brief

- A plot that starts inside the dates and ends outside is refused too, for the reason above.
- `test_centers.py` is a new check, "Centers", in the maintenance run and on the dashboard: eight
  faults planted, each caught by name, the brief's three among them.

## What Tony will see that differs from the brief

- DART from Didymos on September 26, 2022, 12:00 stands 514,100 km away, not 249,060. An ended
  mission's marker holds at 00:00 of its last day (L-476), and DART's last day is that one.
- Rosetta from Steins on September 5, 2008, 18:38 stands 1,566 km away; the brief has 1,505. JPL,
  asked directly for 18:38:00 on its own clock, says 1,566. The brief's moment is not recorded.

## Checked

- Run live in a throwaway copy, plot and animation: the cases above before and after; Eros in 2001,
  which draws whole; Didymos with DART; Steins with Rosetta; the five hovers, and every animation
  frame's. In the same plot no other body's position hover changed.
- The maintenance run of January 1, 2027, late evening: 47 of 47 gating checkers passed, 0 Tier-1 on
  the gate path. It ran before this line was written in.
- RUN AGAIN after the repair of the three old-dated records below: 47 of 47, 0 Tier-1 on the gate
  path. In the export only Gaspra, Ida and Earth changed. All 111 served bodies with a fetched period
  now have a record dated within 3 days of its fetch. This line was written in after the run.
- THE EXPORT: this build changed five descriptions in it. The same run also asked JPL again, as every
  run does, so the periods and confirmation days of some bodies and Solar Orbiter's path moved too.
- FOUND THERE, not from this build, AND MENDED THE SAME NIGHT: the records of Gaspra (1991), Ida and
  Earth (1993) were of old dates. Plotting a past date and answering Yes to "Update Orbital
  Elements?" saves that date's record, and the export carries it. JPL was asked again for the three
  at that day's date. Answering No saves nothing (tried, in a throwaway copy). At the look below,
  answer No. The guard against it is the next session's. In L-603.
- Not done here: Tony's look.
- Items written in: L-547 (centers unchecked) and L-603 (the missing symbols). No skill changed.

## Tony's look

Open `palomas_orrery.py` with Run. Answer No to every "Update Orbital Elements?" box.
1. Today's date, center Sun, the five asteroids checked. Plot. Hover each: its words come first, one
   sentence to a bullet.
2. Check Eros and pick it as the center. Its dates appear under the menu. Plot: a box says why not.
3. Check Didymos and DART, center Didymos, September 26, 2022, 12:00, 1 day. Plot.
4. Check Steins and Rosetta, center Steins, September 5, 2008, 18:38, 1 day. Plot.
5. Check Itokawa: it is not in the center menu.

## Left open

- L-547: the monthly question to JPL; the other 79 centers' own dates; the Orbital Parameter
  Visualization button, which asks JPL with the wrong number for an asteroid center.
- L-603: DART's marker on its impact day; the guard against old-dated records, next session, with
  the check on JPL's files.

Session written January 2027 with Anthropic's Claude Opus 5.6.
