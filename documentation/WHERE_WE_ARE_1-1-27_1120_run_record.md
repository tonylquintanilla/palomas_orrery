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
1. In GitHub Desktop, commit and push the orrery: "Brief for clear text and trimming (L-522); ledger and Where We Are updated". If it says to pull first, pull and then push. -- done
2. After the next website night, do your two looks at the asteroids. It hasn't run since you pushed, so they aren't on the site yet. Tell me here what you see, and I'll close those records. -- nightly 168; green. 
3. When you're ready for the bundle, open a new session in this Project and paste this:

> You are the coordinating session for the bundle on clear text and trimming (L-522, L-620, L-060): planner and lead, no code. Read documentation/WHERE_WE_ARE.md, then documentation/COORD_L522_clear_text_and_trimming_brief_20270101.md, and open those three items in the ledger. Read El Nino's live page. Ask me whether El Nino's page is the test. Then bring me its step 1, old beside new, in the clear-text rule. Nothing is built until I approve every sentence. Before you write in my orrery folder, ask me whether another session is working there.

**Where this leaves us**
- The bundle can start as soon as you've pushed. It doesn't have to wait for the asteroids.
- If it does start first, tell me before I close the asteroid records, because both sessions write in the ledger and Where We Are.
- The one fixed date is January 13, for El Nino's new words on the page.

=========================

**Coordinator:**

I'll check what last night's website run actually served, then write the two checks from that.

**Mode 5 check: the five asteroids.** Tonight's website night finished clean at 18:52, and all five are in the data it served. I haven't looked at either picture, so your eyes are the check. You can answer beside each line.

## The orrery (your computer)

Center on the Sun, today's date, and tick all five.

1. **They're in the list.** Torifune, 1998 KY26 and Didymos are under Near-Earth Asteroids, Apollo-type. Gaspra and Ida are under Main Belt Asteroids.
2. **Each has an open circle sitting on its own orbit.**
3. **The colors work for you:** -- yes
   - Didymos: cyan
   - Torifune: green
   - 1998 KY26: pink
   - Gaspra: pink
   - Ida: white

   If two pinks bother you, name another color for one.
4. **The orbits look right.** -- yes
   1. Gaspra and Ida stay outside Mars's orbit. 
   2. Torifune and 1998 KY26 cross Earth's orbit. 
   3. Didymos just touches it, then swings out past Mars.
5. **The hover shows the approved words.** Check these two, because they changed: -- yes, but apply the clear text guidelines. 
   - **1998 KY26:** JAXA gave up the 2031 visit.
   - **Torifune:** "shaped like two bodies stuck together".
6. **Optional, a real test of position.** Set the date to October 29, 1991 and tick Galileo and Gaspra. They should sit together. Then try August 28, 1993 with Galileo and Ida. -- yes; we should add Gaspra and Ida as center objects (and others) if JPL serves them.

## The website (your phone)

Open the Solar System room and reload it first.

1. **Find each one by name.** Typing "Ida" also brings up 2026 ED138. That's known and harmless. -- yes
2. **Each is in its group.** Three are under Apollo asteroids and two under Main asteroid belt. --yes
3. **Go To shows the whole orbit.** -- yes
4. **The box fits the screen,** with nothing cut off. -- yes
5. **The distance from the Sun is about right for tonight:** -- correct

| Asteroid | Distance (au) |
|---|---|
| Didymos | 1.015 |
| 1998 KY26 | 1.168 |
| Torifune | 1.252 |
| Gaspra | 2.593 |
| Ida | 2.874 |

6. **The i button shows the words,** and the link opens. The words aren't in the box itself. -- yes
7. **The color is the website's shared asteroid color,** not the orrery's five. That's intended. -- yes

**Where this leaves us**
- Your push is on GitHub (8d4289ff), and it matches what I placed.
- Send me your answers and I'll close the asteroid records. If the clear-text session is already open, tell me, so we don't both write in the ledger.

====================

**Coordinator:**

**All three files are in your orrery folder.** I read them back and they match what I sent, byte for byte:
- the brief, `documentation/COORD_L603_asteroid_words_and_centers_brief_20270101.md` (new)
- the ledger
- Where We Are

**Your run order**
1. In GitHub Desktop, commit and push the orrery: "L603 asteroid words and centers brief". Your run record will be in the list too, and it can go in the same commit. -- 5a413e2588c2fc942dec63020fca04dd5247dc0c
2. website: Nightly run 2027-01-02 UTC: data/cache_swap_log.jsonl data/constants_exp…
…ort.sha data/drawings/pulled_at.sha data/nightly_run_record.json data/objects_export.sha  and 309 files under data/solar-system/

Written by .github/workflows/nightly.yml (L-485, the gallery half): the night ran clean, and these 314 files are what its tools wrote.
26d4a3eb

3. Open a Code session in `python_work`, on Opus at standard effort, and paste this: -- OPEN: 1-1-27 2142: Opus: Code: Orrery coordinate documentation

> The work is in the orrery repository. Read CLAUDE.md, then build documentation/COORD_L603_asteroid_words_and_centers_brief_20270101.md, all three parts, orrery only. Look first at what the orrery does today when a center is refused. Write a closing handoff, and do not commit.

3. When it finishes, paste its closing report here before you commit, and I'll check the work.
4. Then look at it in the orrery:
   - the five hovers, with the words first
   - centered on Didymos, September 26, 2022 at 12:00, with DART
   - centered on Steins, September 5, 2008 at 18:38, with Rosetta
   - centered on Eros with today's date, to read what it tells you
5. Commit and push. The website's next night picks up the new words.

**Where this leaves us**
- While Code is building, keep the El Nino session from writing in the orrery folder. It can go on drafting words with you.
- The El Nino session read the ledger and Where We Are before tonight's changes. Tell it to read both again before it writes.
- After this build, the asteroids are finished, and you decide what follows in the missing symbols (L-603).

=====================

**Coordinator:**

I'll check the repair in the files themselves.

**The repair is right. It's ready for your look.** I checked the files themselves:
- Gaspra, Ida and Earth are back to today's records: 1,199.5, 1,768 and 365.26 days.
- All 111 periods the website is sent are dated within 3 days of when they were fetched.
- Only the five asteroids' descriptions changed, and the code hasn't moved since I reviewed it.
- Apart from that, the one printed period that differs is Mars's, 687.1 days instead of 687.0. That's JPL's current figure.

**One mistake in Code's run order:** step 2 says Didymos, Eros and Steins are among the five asteroids. The five are **Didymos, Torifune, 1998 KY26, Gaspra and Ida**. Eros and Steins are for the later steps.

**Your run order**

Run `palomas_orrery.py`, and answer **No** to every "Update Orbital Elements?" box.

1. **The five hovers.** Today's date, centered on the Sun. Check the five and plot. In each hover, the words come first as bullets, then the numbers, and "Horizons: ..." last. The five are **Didymos, Torifune, 1998 KY26, Gaspra and Ida**. -- can we add bullets to the other sentences too? 
2. **Eros.** Check Eros and pick it as the center. Read the red line under the menu, then plot and read the box. Tell me if either sentence is unclear. -- correct; i plotted with mars both in and out of the window. 
3. **Didymos with DART.** Center on Didymos, September 26, 2022, 12:00, 1 day. DART should be about 514,100 km away. -- correct. looks great. 
4. **Steins with Rosetta.** Center on Steins, September 5, 2008, 18:38, 1 day. Rosetta should be about 1,566 km away. -- correct. i noticed that the program did not ask if i wanted to save the elements. 
5. **Itokawa.** Check it, and confirm it isn't in the center menu. -- correct
6. **If it all looks right, commit and push the orrery.** In GitHub Desktop, commit everything in the list: "L603 L547 asteroid words and centers". There's nothing newer on GitHub as of now, so you shouldn't need to pull first. If it asks, pull and then push. -- e54b1348fd968b32f9f9b3214decce7fd97828a5
7. **After the next website night,** open the i button on your phone for one of the five and read the new words.

The website repository has nothing to commit.

**Where this leaves us**
- Send me your answers and the pushed commit, and I'll close the records.
- Then I'll write the brief for the session on JPL's files, and record tonight's rulings: the rule for distances under 10 km, and Dimorphos next after that session.

===============

**Coordinator:**

Your folder matches GitHub exactly, so I'm placing the four files.

All four files are in your orrery folder, and I read them back: they match what I sent, byte for byte. This coordinating session is closed.

**Your steps**
1. **Commit and push the orrery:** "L621 brief; L603 L547 closed out". If GitHub Desktop asks you to pull first, pull and then push. -- f747009729f08182b2376e4fa6d959556b7036a7
2. **After the next website night,** read the five asteroids' new words behind the i button on your phone.
3. **When you want the next orrery build,** pull first and make sure nothing else is writing in the orrery folder. Then open a Code session in `python_work`, on Opus at standard effort, and paste this:

> The work is in the orrery repository. Read CLAUDE.md, then build documentation/COORD_L621_hover_and_jpl_files_brief_20270101.md, orrery only, its three parts in order. Map every writer and reader of the saved orbits before you change Part 1. If the session runs long, stop after Part 2. Write a closing handoff, and do not commit.

4. **In the El Niño chat,** paste this line, so that its skill update picks up tonight's rulings:

> When you open provenance-discipline, add the two distance rules of January 1, 2027. They are on L-562 in the ledger.

**Where this leaves us**
- The five asteroids are finished in both repositories. Only your phone look at their new words is left.
- Until the new build is in, answer No to "Update Orbital Elements?" for any date but today's.
- El Niño's new words are due on the page by January 13.

Thank you, Tony. Your questions tonight are what turned up the hidden JPL files and the risk to the saved orbits. Happy New Year.

================

Good, that settles it. I searched the code, and nothing reads that file anymore. All that's left is:
- the file itself, `satellite_ephemerides.json`
- the small script that makes it, `create_ephemeris_database.py`
- that script's button on the dashboard

I'd have the next orrery build remove all three, since git keeps every old version. The list of JPL files would then have nine rows instead of ten. You've ruled the same way before, when obsolete test functions were removed during the Uranus and Neptune work. -- approved

Nothing in your folder needs to change for this. Just add this line to the end of the Code prompt I gave you:

> Also remove what Tony ruled obsolete on January 1, 2027: data/satellite_ephemerides.json, create_ephemeris_database.py and its dashboard button. It was from modeling the moons before the osculating orbits. Confirm first that nothing reads them, leave Part 3's table at nine files, and record the removal on L-621 and L-509.

If you'd rather keep them and only mark them obsolete, leave that line out and tell me.