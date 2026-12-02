<!-- Doc-Kind: hand | Finding and ruling, Dec 1 2026 20:26: the website's night stopped at the Objects mirror because the orrery's export names seven Jupiter moons the website's list does not hold yet; Tony ruled the mirror names such a body in the night's title and goes on. For the designer and the build session that changes the mirror. No code. -->
# Finding: the website's night stopped at the Objects mirror (L-558), December 1, 2026

Built on orrery 00e6a459f71eb405b657964c29111be297152129 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 0c7076451e8c307f75be278d67c2746a52f255d9 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io, both
read live 2026-12-01, 20:30 Chicago. The log of the website's run #75
was read whole, as Tony uploaded it.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written December 1, 2026 by a coordinating session (Anthropic's Claude
Fable 5.2), no code. L-558 is the folds after Mars; this is Jupiter's.

## 1. What happened

- Tony ran both nights by hand on the evening of Dec 1, because no
  scheduled night had run that day in either repository. The orrery's
  ended green (00e6a459). The website's, run #75, ended red: "NIGHT
  RUN: RED -- a pull from the orrery failed: 1 of 5 FAILED -- Objects
  mirror".
- The Objects mirror (`tools/mirror_objects.py`) is the website tool
  that copies each body's facts from the orrery's export into the
  website's list of bodies, `data/objects_config.json`. It refused
  seven names, each with the same reason, "a key in the orrery's
  export with no object of that slug in the config": metis, adrastea,
  amalthea, thebe, europa, ganymede, callisto.
- That refusal is the tool's own rule, in its docstring under WHAT IT
  REFUSES. Nothing in it is broken.
- The website's list holds Io and none of the other seven (read at
  0c707645).
- A red night commits nothing. The site keeps serving the build made
  Dec 1, 02:28 UTC (Nov 30, 8:28 pm Chicago), one day older with each
  red night.

## 2. Why that night and not before

- The seven moons entered `data/objects_export.json` with Tony's push
  of Nov 30, 23:01 Chicago (aa275a6, "L558 build"). The commit before
  it, 2ff71b8, has none of the eight.
- The last website night before run #75 committed at Dec 1, 02:30 UTC,
  which is Nov 30, 8:30 pm Chicago, before that push. No website night
  ran on Dec 1. Run #75 was the first to meet the seven names.

## 3. What the plan missed

- The design (`DESIGN_L558_jupiter_fold_20261130.md`, section 7) puts
  the website session "after a night has carried the export". A
  website night cannot carry it while the website's list lacks the
  seven moons: it stops at the mirror first.
- Neither the design talk nor this coordinating session's reviews
  caught that. Mars did not meet it, because the website already held
  Phobos and Deimos when the orrery keyed them.
- The same stop waits at every later fold whose moons the website does
  not hold yet.

## 4. Tony's ruling

Asked, Dec 1, a few minutes before: "Do you approve changing the
mirror so it names a body the website does not hold yet in the night's
title and goes on?"

Tony, Dec 1, 20:26: "yes"

The two other ways were put to him and not chosen: bringing the
website session forward (the nights stay red until it lands, and the
next fold stops again), and taking the seven names back out of the
orrery's export (it undoes checked work, and the next fold repeats
it). The cost of the chosen way was said to him: a name mis-spelled in
the orrery would then show as a title line he must notice, not as a
red night.

## 5. What the build must hold (a review, not a design)

- One refusal changes and no other: a key in the export with no object
  of that slug in the config. It is named, every one, on every night
  it is true, and the night goes on. The six other refusals in the
  docstring stay as they are.
- The night's title carries it, the way "JPL NEW SOLUTION (...)" does,
  with the count first and the names after. The words are the
  designer's and Tony's. Not red.
- The same rule in the tool's check form (`python
  tools/mirror_objects.py` with no `--write`, run among the offline
  checks), so the check and the night agree.
- The check must still be able to fail. Two planted faults in the
  fixture checks (`daily_run.py` reported "37 of 37 fixture checks"):
  a key the list does not hold, expecting the title line with that
  name and a night that goes on; and a drawer row whose slug has no
  key in the export, expecting red as before.
- What still catches a mis-spelled key: for a body with a drawer row,
  the drawer-row refusal. For a body in the list with no drawer row,
  only the title line. The designer may want the line to say that in
  a few words.
- The tool's docstring (WHAT IT REFUSES) and any skill that states
  this refusal (gallery-cache-builder covers "a failed pull") are
  updated in the same sitting. A changed skill is reinstalled by Tony,
  and the next session's comparison settles it.
- The line goes away by itself when the website session adds the seven
  moons. No list of expected names is typed anywhere.

## 6. What the first green night will change for a visitor

Measured by comparing the export at 00e6a459 with the website's list
at 0c707645, over the 111 bodies the mirror links.

- Io, and only Io, changes on the page. It gains NASA's sentence, its
  NASA link, and a period. The other 110 bodies' printed periods are
  unchanged.
- The period Io's box will print is 1.7714 days, the fetched figure,
  not the measured 1.76914. The export carries both (the measured one
  in the new "once_around" block), and the website's code does not
  read "once_around" anywhere yet (none found in `gallery/`,
  `interactive.html` or `tools/`).
- That puts Io where the Moon, Phobos and Deimos already are on the
  live site: each prints its fetched figure (27.0, 0.3192, 1.2626)
  while the export now carries a measured one (27.3216, 0.318910,
  1.262442). The website session cures all four together.
- The mirror reported 71 fields ready to write. They are Io's four and
  period blocks for bodies whose printed text does not change.

## 7. Owed

- A note on L-558 (the folds after Mars) in the ledger, with the
  ruling of section 4, by the session that writes the build's brief.
  This session did not edit the ledger: Tony's working copy is one
  night's commit behind GitHub until he pulls, and the designer's
  session may write there next.
- After the build: Tony pushes the website, runs the website's night
  by hand, and the night is expected green with a title naming the
  seven moons. That night is the check (L-554: a build is not checked
  until a whole night has run on it).
- `NOTES_coordinating_owed_20261201.md` still holds what the website
  session needs; this finding adds to it and replaces nothing there.
