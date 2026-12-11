<!-- Doc-Kind: hand | Brief for the Sun's three views (L-578, visitors may stop at the opening view), push 2 of the lobby build, written by the coordinating session of Dec 11 2026 (Claude Opus 5.5): the Sun cut by how we know it, on the pattern of Earth's views, with Tony's rulings verbatim. One Code session in the website, survey first. No code here. -->
# Brief: the Sun's three views (L-578), push 2 of the lobby build

Built on orrery 97f0facfcee773d1925232084a94db8d52e88ec8 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website f37e393d82973a37db8f4434a722b095f630db3c at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-11, about 10:30 Chicago. The website's
facts below were read at that commit; push 1 (the `?me` switch and
Earth's three views for every visitor) will move some of them, so the
survey reads them again after push 1 lands.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: BRIEF for one Code session, direct, in the website folder; read
the orrery too. Written by a coordinating session (zero code), Claude
Opus 5.5. Companions: `BRIEF_L578_lobby_build_20261209.md` with both
amendments of Dec 10, the survey
`SURVEY_L578_lobby_build_20261211.md` (Code's scratch folder, to be
filed at its close), and the design record
`DESIGN_L578_rooms_in_the_tree_20261208.md`, "A room's three views".

## The order of pushes, changed by this brief

1. `?me` and Earth's three views for every visitor (the survey's push
   1, under way).
2. THE SUN'S THREE VIEWS (this brief). Starts only after push 1 is
   pushed and the website's next night is green.
3. The front page, with the Spacecraft move; its Sun row opens the
   Sun's World view (the survey's finding B: today `?exhibit=sun`
   opens the Solar System view, the same as the main button).
4. The comets.

## Tony's rulings (verbatim, Dec 11)

- 10:10, on the survey's note that the Sun would have no three views:
  "we should build the 3 views for the sun in the same way. The first
  view is what we can see, the second view is what we can measure, and
  the third view is what we can infer with respect to the sun's actual
  structure. I'm not talking about the Oort cloud and features like
  that, but the sun itself."
- 10:22, on the cut drafted below: "Yes, I approve."
- 10:29, moving the termination shock and the heliopause from
  Everything to Measured (both crossed and measured by the Voyagers):
  "Yes, I agree they're enmeshed."
- 10:26 and 10:29, for the Sun's SECOND PASS, not this push: the Oort
  cloud leaves the Sun's fold ("Keep it where it is now, but move it
  out on the second pass ... I don't think you can argue that the Oort
  cloud is that. It's something else."); and the zodiacal dust
  likewise, "arguably" ("So arguably it moves out of the sun too.").
  In this push both stay where they are, in Everything.

## The cut (approved)

The Sun's features as served today, `objects.sun.features` in
`data/objects_config.json` at f37e393d (the survey confirms each key
against the real scene, as Earth's check does):

| View | Draws |
| --- | --- |
| World (seen) | `photosphere`; `chromosphere` |
| Measured (detected) | World's, plus `corona` (to 19.7 solar radii, Parker Solar Probe's crossing, its served source); `alfven_surface` and `alfven_surface_range`; `streamer_belt`; `termination_shock`; `heliopause` |
| Everything (inferred, and all the rest) | Measured's, plus `core` and `radiative`; `roche_limit`; `zodiacal_dust`; the Oort cloud's shells; the Hill sphere |

Each step sits inside the next, as Earth's do. Border judgments, as
ruled: the corona and the streamer belt are Measured (seen only a few
solar radii out at an eclipse; the shells drawn are their measured
extent); the radiative zone and the core are Everything (helioseismology
and models, as Earth's interior went to Everything on earthquake
evidence).

The Sun's orientation (its pole, rotation, differential rotation) is a
guide, not a shell: the survey says which guides the Sun's scene builds,
and proposes which views draw them; Tony rules on the plan.

## What this build does (the survey proposes how)

1. THE SERVED STEPS. A `views` block on the Sun's entry, written by
   `store_writer.add_views`, with the three steps above, the same fields
   as Earth's (`label`, `drawn`, `guides`, `moon` false, `grid`, `box`)
   and the same labels, World, Measured, Everything. Its `_declared`
   cites Tony's rulings of Dec 11 and this brief.
2. THE SUN'S CLOSE-UP. `?exhibit=sun` opens the Sun's World view,
   centred on the Sun and framed by the room's one rule (the farthest
   thing drawn plus 20 percent), with the views control.
   - THE SURVEY FIRST LISTS EVERY LINK THAT OPENS `?exhibit=sun` today
     (the lobby, the gallery's cards and scenes, the guide, Centre on
     the Sun, the shared-link reader, saved scenes with `show=`) and
     what each would open after the change. A link with `show=` keeps
     its rows, opening on Everything, as the survey proposed for
     Earth's.
   - What L-535 (the Sun's own opening, retired Nov 15) removed and
     why: the survey reads its ledger notes and says whether anything
     it retired comes back, or conflicts.
3. THE BOX AT THREE DEPTHS. The Sun's shell boxes carry `meta.box_cut`
   as Earth's do (`markBox`, `feature_renderers.js`): World shows the
   name and the description, Measured adds the figures, Everything the
   box whole. The survey names any Sun box that cannot be cut so, by
   name.
4. NO NEW WORDS WITHOUT TONY. A step's label, the control and the
   boxes reuse served words. Any sentence a visitor would read that is
   new (for example a line on the World view saying the Sun's corona is
   seen only at a total eclipse) is a draft for Tony on the plan, with
   its source.
5. THE SKILL. interactive-exhibit's section on a room's three views
   gains the Sun beside Earth, in the same push.
6. EARTH'S `_declared`, LEFT FROM PUSH 1. Earth's `views` block in
   `data/objects_config.json` still says it is read "only behind
   ?views=pilot"; since push 1 every Earth visit reads it. Correct the
   sentence through `store_writer.py`, the only tool that may write that
   block (push 1's report, Dec 11).

## Checks

- `smoke_arrival.js`'s views section, extended to the Sun: every name
  against the real Sun scene, the nesting, the cuts, a planted break for
  the Sun (a misspelt key) caught by name.
- `test_store_writer.py`: `add_views` on the Sun, and a refusal.
- The walks (`tools/headless/`), the guide walk and the drawer walk, on
  the changed page; whatever they hold about `?exhibit=sun` moves in the
  same push, or the night is red.
- `gallery_maintenance_run.py` whole, every row not PASS named.
- Tony's phone look, upright: the Sun's World view on arrival; Measured
  and Everything by the control; one box at each depth.

## Stops

- The survey and plan first; wait for Tony's word.
- Anything that changes the Solar System room's own opening, the main
  button's view, or the orrery: stop and say so.
- A Sun feature whose key or evidence does not fit the cut as served:
  name it and ask, never place it by judgment.

## Close

- L-578: what changed, the checks by name and count, Tony's look.
- The Sun's second pass (the road's item 16) carries the two moves out
  of the Sun's fold, with Tony's words above: record them on the ledger
  where the second pass will find them.
- Where We Are by section, within its cap.
- The final report in the form the doors set, with the token count.
  Commit and push are Tony's.

## Tony's actions

- (decide) On the plan: which guides each view draws; any new sentence.
- (look) The phone look above.
- (do) Commit and push the website.

Written December 2026 with Anthropic's Claude Opus 5.5.
