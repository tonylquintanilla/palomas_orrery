<!-- Doc-Kind: hand | Claude Fable's answer, word for word, to the review request of Dec 28, 2026 on how the ledger is written, trimmed and planned from (L-522). A record, never edited. -->
# Claude Fable: review of the ledger's trim and planning, December 28, 2026 (RETURN)

Built on ea00707d615f5d3efed31f754e52312325cecba7 (after) and
f4c54937b83a469c0d93d5798c7f7d13d457d98e (before) at
https://github.com/tonylquintanilla/palomas_orrery, the commits the reviewer
read. Carried by Tony, December 28, 2026. Everything below the line is the
reviewer's.

---

I'll read the four sources at the commits you named, starting with what GitHub's main branch holds now, since the "after" commit arrived as the unfilled placeholder PASTE-COMMIT-HERE.

Now the same four items as they stood before the trim, to see what left.

**Files read, all from GitHub (not your folder)**
- The "after" commit: your message still says PASTE-COMMIT-HERE. I read `ea00707d`, the only commit after `f4c54937`; tell me if you meant another.
- At both commits: PROJECT_INSTRUCTIONS.md (v4.1 and v4.2), skills/ledger-and-session-records/SKILL.md (1.27 and 1.28), documentation/WHERE_WE_ARE.md.
- L-522, L-423, L-396 and L-506, before and after, in LEDGER_CONSOLIDATED.md and LEDGER_HISTORY.md.
- For B: L-001 and L-070 whole, the matching lines of other items, the front page brief, the Dec 28 handoff, the Dec 10 design record's step list, both CLAUDE.md files.
- Not read: the rest of the ledger. Installed skills were not compared. Nothing was written to your folders.

**Keep the plan, with four small changes.**

**1. The trim settled three things you had not ruled.**
- Checked, L-522 (document caps): before, "5, the open items triaged by theme". After, it is gone, with no line saying you struck it. The design record still lists it.
- Checked: before, "Nothing below is ruled, and nothing was changed." After, that same list is in Now as work "with its next version". One fault also lost "by design".
- Checked: before, "Not yet put to Tony: a cap for the website's as-built pages." After, it is a finding, "No cap", with no words of yours.
- Checked, L-396 (your page): "The doc indexer should know a copy by its `_run_record` ending" was dropped; `doc_index.py` does not do it.
- L-423 (the maintenance list) and L-506 (token economy) lost nothing a later session needs.
- Fix: the method's step 4 names each dropped line marked open, owed or not ruled, and where it went. Add one line on L-522 saying what became of step 5.

**2. The weakest rule is "trim the whole item in the same edit".**
- Checked: 3 of 320 open items have a Now. 38 items are dated Dec 21 or later, 349,881 characters together, eight of them over 10,000.
- Checked: the front page build writes in L-578 (visitors at the opening view), which is 32,120 characters.
- I think a build session at its close will write a Now and leave the rest.
- The three checks on L-396 are not enough. Check 3 reads only the Now, so it passes a Now sitting on an untrimmed diary.
- Fix: check 3 also goes red, by handle, on an item dated after Dec 28 that still holds a session-stamped note. You would know from the red row.

**3. The planning search for Sudan misses what the skill's wording does not reach.**
- Checked: I ran `--find` on 24 words (subject, sources, files) and it hit 70 items.
- These belong in the brief:
  - L-001 (food insecurity) and L-070 (other countries).
  - L-615 (front page cards): "Sudan's card waits for its page's words".
  - L-616 (the hall's cleanup): the old Sudan map "is stamped 'API KEY REQUIRED'".
  - L-504 (the orrery's clock): it counts two places in `food_insecurity_generator.py`, and the page's "now" sentence expires January 31.
  - L-086 (credits page): IPC's terms are unverified, and it "gates any wide release".
- The existing Sudan prompt of Dec 25 names only the first two of these.
- Missed by "the stage's subject and each file": L-086, found only by searching the source's name, IPC. L-504 was found only by file name.
- L-001's two warnings sit in its notes, not its Gap, so "titles, then Now or Gap" does not reach them.
- Fix: search the data sources too. The brief ends with one line: date, commit, words searched, items named, items seen and left out.

**4. "It does not search the ledger" contradicts the same skill.**
- Checked, skill 1.28: "Before raising a question, search both ledger files"; an observation goes "in the item that already covers it"; a broken check's handle is written on L-423 "in the same session". Each of these needs a search.
- I think sessions will either break the rule or ask you again about settled rulings.
- A brief also ages: 534 items in six months is about three a day.
- Fix: one sentence. A build does not review the ledger for work, but it still runs `--find` before asking you a question or opening an item, and reads the titles numbered above the brief's newest handle.

**5. The pile will keep growing, because nothing in the plan closes items.**
- Checked: 1.28 removed the section that said "clear them in the same patch".
- Checked: L-521 (the drawer walk) is open and says "When L-544 closes, this closes". L-544 (L4 and L5 tie) closed Nov 23.
- I think that with nobody reading the tail, finished items will stay open.
- None of the three ideas you turned down was better. The missing piece is step 5, or a smaller form of it: the planning review closes what it finds finished, by name.

**The whole**
- It does reduce reading. The four items went from 36,799 to 10,429 characters, and not reading the ledger as a routine saves more than the trim does.
- Sound: the fresh session after each push, both CLAUDE.md files, the priorities, and the index, which regenerates with no change.
