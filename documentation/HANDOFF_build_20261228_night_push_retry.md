<!-- Doc-Kind: hand | The close of the build that lets a night try again when its push is refused (L-485), with the website's pulls trying a passing fault again. What Tony should see in the first night's log is inside. -->
# HANDOFF: a refused night tries again

Built on orrery be5e341d5ae780ce33ecb3e656fa31beed964a86 at
https://github.com/tonylquintanilla/palomas_orrery and website
14d26ec6d77fd912cea0a9ed5ec0ad550beedf78 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch main).
Local folders, under `C:\Users\tonyq\OneDrive\Desktop\python_work\`:
`palomas_orrery_for_github\` and `tonyquintanilla.github.io\`.
Type: BUILD. December 28, 2026, L-485 (the nightly run), by Tony's prompt
in his run record of that day, item 7.

## Where it stands

Built and tested on this computer, not committed. No test here can show
the workflow running on GitHub: that waits for the first night after the
push.

- Each `nightly.yml` now ends by calling `night_push.py` (the orrery's at
  the root, the website's in `tools/`, the same file) in place of
  `git push`. The commit's title and allow-list are unchanged.
- On a push refused because main moved, it fetches main, names every file
  that arrived, and replays the night's commit on top, at most three
  times; or yields, green, when an arrived file is one of the night's (on
  the website, anything under `data/`). Any other failure is red at once.
- The website's three pulls ask again after 5, 15 and 45 seconds on an
  HTTP 5xx, a 429 or a timeout. A 404 still fails at once.
- New row "Night push" in both maintenance runs, a "Night Push" button for
  each, and more cases in "Pull failures".

## What Tony should see in the first night's log

On GitHub: the Actions tab, the newest "Nightly run", the job "night", the
step "Commit and push the night's files" (on the orrery, "... data files").

An ordinary night ends:

    NIGHT PUSH: the night's commit is 1a2b3c4d, 5 file(s), made on 5e6f7a8b
    NIGHT PUSH: first push: accepted
    NIGHT COMMIT: pushed 1a2b3c4d...: (the files)

A night that met a push of his says "first push: refused, because another
push reached main first", lists the files that arrived, and then either
"try 1 of 3: accepted" and "NIGHT COMMIT: pushed ...", or
"NIGHT COMMIT: YIELDED to a push that carried the same data" and the names
of those files. Both are green.

A red one says "NIGHT COMMIT: NOT PUSHED" and why. If the first night's log
shows a Python error in that step instead, the script did not run there as
it does here: paste the step's text to a session.

A pull that had to ask again prints lines starting "PULL RETRY:" in the
step "The night".

## For the coordinating session

- Written in: L-485 only (a Now, Tony's approval, one finding). Nothing
  deleted; its Tony-action (decide) of December 14 is settled by this.
- Where We Are was not edited, as the prompt says.
- "Three refusals" was read with "refused four times: red": the first push,
  then three tries, so the fourth refusal ends it.
- NOT TESTED: a push of Tony's landing in the very seconds GitHub is taking
  the night's. Git may word that otherwise than "[rejected]"; it would then
  end red with git's words, as today. The experiment was refused by the
  settings' rule against commits and pushes, and was not in the prompt.
- After a yield the night's data is not on GitHub until the next night;
  the website keeps serving what Tony's push carried.

## The runs, read from their output

- Night push: 17 of 17 planted faults caught; 19 cases right on the
  orrery, 18 on the website (the orrery's extra one holds the two copies
  equal). About 22 seconds each.
- Pull failures: all 31 checks passed, 10 of them planted faults.
- Dashboard parity: PASS, 140 steps matched to their buttons.
- Orrery maintenance run: 46 of 46 gating checkers passed, 0 Tier-1.
- Website maintenance run, offline: one red, the Box fit walk, on the
  Moon's box, 20 lines where 19 fit. It is not this build's: the website's
  own nights have named the same 40 boxes since c82c7f8a (December 26),
  and the ledger has it. Every other row passes.
- Both runs rewrote their usual generated and data files, which go in the
  same pushes. The website's three .sha files moved to be5e341d; no number
  it serves changed.

Written December 2026 with Anthropic's Claude Opus 5.6.
