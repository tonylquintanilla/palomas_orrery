<!-- Doc-Kind: hand | Where the project is and what is next, in plain words. Tony's run record sits below the marker; no patch edits it. -->
# Where We Are

Last updated: January 1, 2027, 11:20. Five asteroids come next; you decide what follows them.

## Do next

*Five asteroids your missions visit, added to the orrery and then the website: Didymos, Torifune, 1998 KY26, Gaspra and Ida. The brief and its two prompts are in `COORD_L603_five_asteroids_brief_20270101.md`.*

## Needs you now

- *By about January 10: a short talk on El Nino, before NOAA's update of January 14.*
- *By January 31: decide whether Sudan's card on the front page is replaced, kept longer or let go.* South Sudan's, by March 31.
- At Porkbun, check that the card on file is still good. Auto-renew is on, and it is charged February 11: L-516 (the Porkbun renewal).
- Each morning, Pull origin on both, orrery then website.

## Changed since you last read this

- You moved the missing symbols up, with bodies before spacecraft: L-603 (the missing symbols).
- The words for the five asteroids are approved and the build is briefed.
- Hayabusa2 is still flying, so it will stand with the working spacecraft. Tianwen-2 waits, since JPL has no record of it.
- Sudan's page waits for your decision on its card. South Sudan's is rewritten first.

## The road

Done: the rooms, every planet's moons, the planets' surfaces, two encounters, the document talk, the front page, both Sudans.

1. [next] Five asteroids: L-603 (the missing symbols), its first step. Then you decide the order of 2 to 6.
2. South Sudan's page in the plain style: L-620 (the pages in plain style).
3. El Nino: the talk by January 10, the page on January 14: L-060 (El Nino).
4. The Selected exhibits page, before January 31: L-615 (the front page's cards).
5. Sudan's page: replaced, or rewritten if it stays: L-620 (the pages in plain style).
6. The rest of the symbols: the small bodies' moons, five spacecraft, the telescopes: L-603 (the missing symbols).
7. The guest book alert, L-613 (guest book messages waiting), with the maintenance, L-423 (the maintenance list).
8. The orrery's i panel: L-571 (the i button).
9. The hover boxes made short: L-612 (short boxes).
10. The second pass, planet by planet, Mercury first: L-558 (the planets' folds).
11. Bodies past Neptune with moons, the Sun, the stars.
12. [goal] Today, plus encounters on their dates.

In the gaps: the two READMEs (L-522 (document caps)); the GitHub release (L-611 (a new computer)).

## Deferred

- L-485 (the nightly run): the website honoring the orrery's hold, a short one.
- L-587 (Pluto's surface): waits for the first moon's surface.
- L-529 (ESCAPADE near L2): the encounters' second slice.
- L-489 (compositions, Artemis II first): the same slice.
- L-483 (a comet room): after that slice.
- L-556 (a date to choose): until the orrery is well built out.
- L-561 (a speed in the website's box): your choice of three ways.
- L-602 (a room's load time): one reading on your computer.
- L-530 (the other Earth System layers): no date yet.
- The smaller ones: L-618 (the deferred list).

## Details

Search the ledger: `python ledger_index.py --find WORDS`. This page as it was: `HANDOFF_coord_20261227_where_we_are_short_close.md`.

--- Your run record below this line. No patch edits it; the length cap
--- stops here; the close reads your timestamped copy.

**Tony**: Run record:

**Session: OPEN: 1-1-27 0950: Opus: Coordinator: L603 Asteroids**

I read that as a yes to placing the files. I'll first check that nothing in the folder has changed since last night, in case another session is at work.

**All three files are in your orrery folder, and I read each one back to confirm it matches.** Nothing in the folder's main directory had changed since last night, so I overwrote nobody's work.

**Your run order, in GitHub Desktop**
1. **Orrery, Pull origin.** It brings in this morning's nightly run, which doesn't touch these three files. -- Nightly run 2027-01-01 UTC: data/horizons_confirmations.json data/horizo…
…ns_solutions.json data/horizons_unserved_confirmations.json data/nightly_run_record.json data/objects_export.json

Written by .github/workflows/nightly.yml (L-485): the night set ran clean, and these are the files its tools wrote.
ac06045

2. **Commit these three files:**
   - `LEDGER_CONSOLIDATED.md`
   - `documentation/WHERE_WE_ARE.md`
   - `documentation/COORD_L603_five_asteroids_brief_20270101.md`
3. **Push the orrery.** -- a253be65b67ed9b1276c708753eb415742a4ad45
4. **Website:** nothing to commit. -- Nightly run 2027-01-01 UTC: data/cache_swap_log.jsonl data/constants_exp…
…ort.sha data/drawings/pulled_at.sha data/nightly_run_record.json data/objects_export.json data/objects_export.sha  and 291 files under data/solar-system/

Written by .github/workflows/nightly.yml (L-485, the gallery half): the night ran clean, and these 297 files are what its tools wrote.
f06144b0

Tell me when it's pushed. I'll confirm it on GitHub and give you the prompt for the first build session. -- done; all green

**Where this leaves us**
- The five asteroids are first on the road, and the other steps wait for your decision after them.
- The orrery sitting can start as soon as the push is confirmed. The website sitting should follow the same day.

========================

**Coordinator:**

Let me check your folder for it.

The check is under way. I'll tell you what's there as soon as I have it.

**No, it isn't in your folder. The brief exists only in your Fable chat, as a file you can download from there.** I searched the orrery folder and your Claude outputs folder. Fable's own note says it changed nothing in your folder.

It's called `COORD_L522_rulebook_review_approach.md`, and I read parts of it in that chat. It says:
- The next session that changes a skill also trims it. There is no separate trimming program.
- The first time, the whole skill is trimmed. After that, a change may not leave it longer than it was, counted in characters.
- Before the first trim, an exact copy of the old skill is saved in your documentation folder.
- The first job would be the ledger skill, because the rule has to be written there. Fable is waiting for your yes on that.

I like the approach, especially saving a copy first. But I'd finish the asteroids before you say yes. The orrery build is still uncommitted, and a second session changing files there could get mixed in with it.

**One change to the run order I gave you earlier**

Another nightly run reached GitHub at one o'clock. It updated a file that your build also updated, so pulling first could be refused. The contents are identical, so nothing is lost. When you're back at your computer:
1. Look at the five asteroids in the orrery.
2. Commit everything in the orrery's list.
3. Pull origin.
4. Push. -- Nightly run 2027-01-01 UTC: data/horizons_confirmations.json data/horizo…
…ns_solutions.json data/horizons_unserved_confirmations.json data/nightly_run_record.json data/objects_export.json

Written by .github/workflows/nightly.yml (L-485): the night set ran clean, and these are the files its tools wrote.
ac06045

**Where this leaves us**
- The asteroids come first: your look, the push, then the website's half.
- Fable's brief can wait until both halves are pushed. Then I can put a copy in your folder, and you decide on the first job.

===================

**Coordinator:**

I'll check that nothing has changed in your folder, then place the three files.

Your folder matches GitHub exactly, so I'm placing them now.

The known refusal; it clears after about a minute.

**All three files are in your orrery folder.** I read them back and they match what I sent, byte for byte:
- the brief, `documentation/COORD_L522_clear_text_and_trimming_brief_20270101.md` (new)
- the ledger
- Where We Are

**Your actions**
1. In GitHub Desktop, commit and push the orrery: "Brief for clear text and trimming (L-522); ledger and Where We Are updated". If it says to pull first, pull and then push. -- 
2. After the next website night, do your two looks at the asteroids. It hasn't run since you pushed, so they aren't on the site yet. Tell me here what you see, and I'll close those records.
3. When you're ready for the bundle, open a new session in this Project and paste this:

> You are the coordinating session for the bundle on clear text and trimming (L-522, L-620, L-060): planner and lead, no code. Read documentation/WHERE_WE_ARE.md, then documentation/COORD_L522_clear_text_and_trimming_brief_20270101.md, and open those three items in the ledger. Read El Nino's live page. Ask me whether El Nino's page is the test. Then bring me its step 1, old beside new, in the clear-text rule. Nothing is built until I approve every sentence. Before you write in my orrery folder, ask me whether another session is working there.

**Where this leaves us**
- The bundle can start as soon as you've pushed. It doesn't have to wait for the asteroids.
- If it does start first, tell me before I close the asteroid records, because both sessions write in the ledger and Where We Are.
- The one fixed date is January 13, for El Nino's new words on the page.
