# Brief: cut Where We Are back to a page Tony reads

Built on 90079adaf301536a36cbdca1f318aa060fd57000 at
https://github.com/tonylquintanilla/palomas_orrery (branch main); website
22ded13d49b87ad603c1b878b96f943334d06b90. Written Dec 27, 2026 by Claude
(Sonnet) in a claude.ai chat. Records only; no code.

## Why

Tony, Dec 27: "I see this wall of text and I basically ignore it."

Above the run-record marker the page is about 98,700 characters in 130
lines. The cap counts lines only, so it stayed green. Approximate size by
part:

| Part | Characters |
|---|---|
| Header and Read This First box | 5,400 |
| The road | 15,800 |
| Settled | 28,100 |
| Deferred | 6,200 |
| Signals | 800 |
| Waiting on you | 9,700 |
| Where the details are | 32,800 |

The skill already asks for each fact once, short bullets, no paragraphs,
done stages folded, and a last section that is "short". The page does not
follow it.

## The test for done

Tony can read everything above the marker on his phone in two minutes,
and says so. Target about 3,000 characters.

## The new page, in order

1. Last updated: date and one sentence.
2. Do next: one job, one or two sentences, and the brief's file name.
3. Needs you now: one short line per action.
4. Changed since you last read this: at most five bullets.
5. The road: one line per coming stage; all done work in one line.
6. Deferred: one short line per item and what it waits behind (his
   ruling of Oct 22 keeps this list prominent).
7. One line saying where the details are.
8. The run-record marker. Nothing below it is touched.

Settled, Signals, Waiting on you and Where the details are leave the page.

## Before deleting anything

- Read Tony's latest run-record copy first.
- Copy every line above the marker into this session's handoff (the
  skill's rule for a whole-page rewrite).
- Settled: each ruling must be in the ledger or a skill. Add what is not.
- Waiting on you: move every open question to the ledger, with Tony's
  words verbatim, under one findable design-talk list.
- Road and Deferred: any ruling or order found only here goes to the
  ledger first.
- Where the details are: keep nothing the ledger or a file already says.
- Report by name anything that had no other home.

## Rule changes, same session

- skills/ledger-and-session-records: rewrite "A FIXED SHAPE that does
  not grow" to the list above, and say where design-talk items now live.
  Bump its version. Tony then reinstalls it in his account.
- Do not change a number in DOCUMENT_CAPS.md without Tony's word.

## Tony rules before the session starts

1. Is the eight-part page right?
2. A size limit beside the 130 lines. Proposed: 4,000 characters above
   the marker.

## A second, separate session (build)

doc_index.py (check_caps) counts lines only. Teach it the character limit
for this page, with a test that fails on an over-size page. Until then the
new limit is not enforced by anything.

## Instrument

Coordinating session, Opus, standard effort (METHOD_MODEL_EFFORT.md).
