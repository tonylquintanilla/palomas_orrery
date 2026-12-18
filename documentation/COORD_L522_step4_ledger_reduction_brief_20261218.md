<!-- Doc-Kind: hand | Build brief for the orrery: step 4 of the document caps (L-522), the ledger reduced. A tool moves the closed items, the header stamps and the oldest notes of any item over 300 lines to a companion history file under the same handles, and every item keeps its row in the index. From Tony's rulings of Nov 10 and Dec 18, 2026. It runs beside the website's Build 3. Carries the one starter prompt. -->
# Build brief: step 4 of the document caps, the ledger reduced (orrery; L-522)

Built on orrery 51c3d399b166c56e0c5b604ae9cd84274e1df7fd at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 47259cba at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 18, 2026, 15:20 Chicago. NOT IN THAT COMMIT
when this was written: this brief and the closes of Dec 18, 15:40 and
16:25 (the ledger, Where We Are, Build 3's brief, a handoff), in
Tony's orrery folder for his push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Fable 5.2, no code). Every
"measured" and "read" below was done on the ledger as it stood after
the close of 15:40, on a copy of the orrery at the commit above.

## The job, in one sentence

Cut the ledger to what a session works from: its closed items, its
header stamps and the oldest notes of any item over 300 lines go to a
companion history file under the same handles, with nothing lost and
every item still named in the ledger's index.

## Tony's rulings

- NOV 10, the design record
  `documentation/DESIGN_document_caps_rulings_20261110.md`, its words:
  "The ledger is the special case. A line count does not suit it. It
  needs its closed items in a companion file under the same handles,
  and a size limit for one item." And of this step: "One Code
  session. A tool moves closed items to the companion file and drops
  the 777 lines of stamps at the top." The size limit for one item
  was left for him.
- DEC 18, 15:16, his words: "one offhand thought on the ledger, we
  could put the closed section in a history file."
- WHEN. 15:27: "This puts the ledger cleanup 3 slices down the road.
  Should we promote it to be included in slice 3, following this idea
  of using the gap to do this kind of work?" To "Do you want step 4 as
  its own orrery session, run while Build 3 builds?", 15:30: "Yes".
- THE STAMPS. Asked A, no stamps at the top of the ledger from now
  on, each note's own first line being its stamp, or B, a stamp at
  every close again: 15:32, "A".
- THE LIMIT FOR ONE ITEM. To 300 lines, the session's pick of four
  measured choices, 16:01: "Yes, as recommended."
- THE INDEX. His question, 16:01: "Are we retaining them in the index,
  or is the index also being cleared out? The reason I'm asking is
  because if you're doing research on what's already been done, how
  are you going to do it? I mean, you have to search 2 files." To
  "Do you want the closed items kept in the index, one line each?",
  16:03: "Yes".

## What was measured

- The ledger: 3,668,401 bytes, 56,414 lines.
- Before the index: 944 lines, 188 of them "Module updated:" stamps.
  The newest is of Nov 10; no session has added one since.
- Closed (status DONE): 278 items, 1,651,648 bytes, 25,629 lines, 45
  percent of the file.
- The index: 677 lines, 562 rows. All 278 closed items have a row.
  Thirteen of them are written with an old number beside the handle,
  as "L-026 (#9)". (The session first told Tony these thirteen had no
  row; its search missed that spelling. Corrected to him.)
- Not closed: 311 items, half of them 34 lines or shorter. Eighteen
  are over 300 lines: L-558 3,033; L-515 1,407; L-578 1,266; L-485
  955; L-522 932; L-322 702; L-554 578; L-192 558; L-533 551; L-363
  467; L-060 459; L-484 383; L-401 339; L-507 324; L-191 314; L-512
  313; L-529 308; L-181 307. At 300 lines, 7,796 lines would move.
- So the ledger afterward is about 22,000 lines: the session's
  arithmetic, the index's own shrinking not counted.

## What was read, and what was not

- `ledger_index.py`, 832 lines: `CLOSED_STATUSES` is DONE alone;
  `CLOSED_SECTIONS` is C and the tracks' done buckets;
  `reconcile_closed_buckets` moves a DONE block under its bucket's
  heading; `build_index` writes the rows; `check` is `--check`. No
  test file of its own was found at the root.
- The run's row "Ledger index" (`orrery_maintenance_run.py`);
  `doc_index.py --caps` prints "no cap yet: LEDGER_CONSOLIDATED.md";
  the ledger's row on `DOCUMENT_CAPS.md` reads "none until step 4".
- The ledger's name also appears in `palomas_orrery_dashboard.py`,
  `provenance_scanner.py` and two planets' shells files.
- NOT READ: what each of those does with the ledger; every sentence
  in the protocol and the skills that names section C or the ledger's
  stamps (ledger-and-session-records has several; safe-file-editing's
  "Stamp What You Change" has a row for the ledger).

## What to build

1. THE COMPANION FILE. Propose its name and place in Part 1. The
   session's suggestion: `LEDGER_HISTORY.md` at the root beside the
   ledger, where the tools already read.
2. CLOSED ITEMS. A DONE item's detail block lives in the history
   file, word for word, under its handle. The ledger's index keeps its
   row, one line, and the row says the detail is in the history file.
   An item that closes later moves there at the tool's next run, in
   place of today's move to section C.
3. THE LIMIT. An item over 300 lines loses whole notes, oldest first,
   to the history file under the same handle, until it is at or under
   300. Never part of a note. The item keeps its title, its metadata
   line, its opening, its newest notes, its current Gap and Ref, and
   one line saying where its older notes are and up to which date. An
   item that whole notes cannot bring under 300 is named in the
   output and left whole.
4. THE STAMPS. The 188 stamps move to the history file. The ledger's
   top keeps what a cold reader needs and one line saying where the
   stamps went. No stamp is added from now on.
5. NOTHING LOST, PROVED. A check that can fail: every block and note
   that left the ledger is in the history file byte for byte, counted
   and named; a handle's detail is in one file, or split only at a
   note's edge. `--check` covers both files from now on.
6. ONE SEARCH FOR BOTH FILES. A way to search the two at once that
   prints its hits by handle and file, so no session searches one and
   reports "never ruled". Propose its form in Part 1.
7. THE CAP. The ledger's row on `DOCUMENT_CAPS.md` gets its home and
   its cap at its new size, with the 300-line limit for one item;
   `doc_index.py --caps` goes red, by name, on an item over the limit.
8. THE SKILLS. ledger-and-session-records and safe-file-editing say
   where closed items and old notes live, that both files are
   searched, the limit, and that the ledger takes no stamp at its top.
   One bump each; `skills_index.py`. Tony reinstalls both.

## Part 1: on a scratch copy, reported to Tony before any edit

Report in plain sentences, one finding to a line.

- The tool run on a scratch copy: both files' sizes and line counts;
  the items trimmed, by handle, with the notes each loses and the
  date of the oldest note kept; any item left whole, and why.
- The proof of item 5, as its output reads.
- What each other reader of the ledger does with it, by file.
- Every sentence in the protocol and the skills that must change, by
  file. STOP if the protocol must change: that is a new version and
  Tony's to ratify.
- STOP if any moved block or note differs by a byte, or if a tool
  reads a closed item's detail from the ledger.

## The order with Build 3

Build 3 is a Code session in the website folder at the same time.
Its close writes notes into this ledger. One writer in a folder at a
time:
- The real run happens on a ledger equal to GitHub's, at a moment
  Tony names, after he says nothing else is writing in the orrery
  folder.
- Tony commits and pushes it before Build 3's session writes there.
- Any session open across that push reads the ledger again before it
  writes; its copy is stale.

## Checks

The orrery's whole run, read from its output; `ledger_index.py
--check`; `doc_index.py --caps`; `skills_index.py --check`. Each of
these planted on a copy and caught by name: a block dropped, a note
cut partway, a handle whole in both files, an item over the limit. A
dashboard button for any new run row.

## Tony's look

On his computer, not his phone: the ledger's top is short; the index
names a closed item (L-592) and says where its detail is; L-558 is at
or under 300 lines with its pointer line; the history file holds
L-592 whole and L-558's older notes.

## Not in this build, by name

Step 5, the open items triaged by theme; step 6, the READMEs; a cap
for the website's as-built pages; the split of the
horizons-orbital-mechanics skill; token counting.

## Closing

The checks as read; the files changed, by name; both files' sizes
before and after; Tony's run order and his look; the two skills to
reinstall; what is owed, by name; the token count as the environment
prints it. The ledger: a note on L-522.

## The one starter prompt

```
This is a build session in the orrery repository,
palomas_orrery_for_github: step 4 of the document caps, the ledger
reduced (L-522). Start from documentation/WHERE_WE_ARE.md, then read
documentation/COORD_L522_step4_ledger_reduction_brief_20261218.md
whole, and L-522's notes of Dec 18 in the ledger. First the
session-start gates. Build 3 is running in the website folder: do not
change the ledger in my folder until I tell you nothing else is
writing there. Then Part 1 on a scratch copy; report it before any
edit, and stop at the brief's stops. Tell me in a sentence what you
are doing as you go. Close with the checks as read, the files
changed, my run order and my look, and the token count.
```

Brief written December 2026 with Anthropic's Claude Fable 5.2.
