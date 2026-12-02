<!-- Doc-Kind: hand | Second review, Dec 2 2026, by the coordinating session, of the designer's revised build brief for Jupiter's website half (L-558, L-567): the first review's seven points are taken; three new things to fix, all from what the revision added; one thing Tony does before the build starts; what was checked. For the designer's session and Tony. No code. -->
# Second review: the revised build brief for Jupiter's website half (L-558, L-567), December 2, 2026

Built on orrery 403c02c5df34fed8501f8314a061ac8f713fcb91 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 4483992a3404d1fb05327767e79004257d95d6b6 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-02, 13:13 Chicago; unmoved since 09:17.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: COORDINATING SESSION (zero code), Claude Fable 5.2. Reviewed:
`documentation/COORD_L558_jupiter_website_build_brief_20261202.md` as
it stood in Tony's orrery folder at 13:13 (440 lines, 25,898 bytes),
compared line by line with the copy reviewed at 10:50 (294 lines). The
first review: `documentation/REVIEW_L558_L567_website_build_brief_20261202.md`.
The website's and the orrery's code were read at the commits above,
from GitHub.

## The verdict

The first review's seven points are all taken, and taken well. Three
things remain, each from what the revision added. One needs a ruling
from Tony, because it changes words he approved.

## Fix before the Code session starts

1. SENTENCE 8 PROMISES A LIST THE PAGE DOES NOT HAVE. The words
   approved at 12:32 end: "they are listed under the i button." The
   brief says eight bodies print the sentence, and that for five of
   them whether the panel lists a check "was not read"; a body without
   one is "a gap for L-566, recorded, not built here." Read now, at
   4483992a: the website holds no check for Titan, Bennu, Halley or
   Ikeya-Seki. Their entries in `data/objects_config.json` carry no
   accuracy block, and a search of `gallery/` and `interactive.html`
   for the words a check would use (astrometry, occultation, Morgado,
   Giotto) found nothing; a check worded otherwise would be missed.
   What each rests on in the orrery was not read. Charon has an
   accuracy block, a worked-out figure, and was not settled here. So
   after this
   build the live page would tell a visitor, for at least four bodies,
   that something is under the i button which is not. FOR TONY'S
   RULING, two ways: the last clause prints only for a body whose check
   the panel lists; or all eight are listed in this build. This
   session's lean is the first: it is true on the day it ships and
   adds no work.
2. THE MORGADO FIGURES CROSS BOTH REPOSITORIES, AND THE BRIEF DOES NOT
   SAY HOW. The words section (line 316) has Part 1 store the five
   offsets in the orrery, export them and mirror them to the website.
   Part 1's own numbered items, 1 to 5, do not carry it, so a session
   doing "Part 1 and STOP" from that list would miss it. And the route
   cannot work as the push sequence stands: the website's pull takes
   the orrery's export from GitHub at the orrery's HEAD, never from
   Tony's folder (`tools/pull_objects_export.py`, lines 60 to 80; the
   constants pull was not read and is taken to be the same). With
   nothing pushed, the figures can reach the website's folder only by a
   copy made by hand, and step 3's run cannot use the real pulls. To
   add: the item, numbered, in the part it belongs to; and the order.
   One order that works: the orrery's half is pushed first (the figures
   stored, its export written by `export_objects.py` or its own night),
   then the website's last run on Tony's computer uses the real pulls,
   which is a rehearsal of the night that Dec 1's offline run could not
   give. If so, the brief says what the website's night does on meeting
   the orrery's new export before the website's own half is pushed
   (`tools/mirror_objects.py` copies only its named fields, lines 225
   to 227; `tools/mirror_constants.py` was not read for this). That is
   the question the handoff of Dec 2 asks every brief across two
   repositories to answer.
3. "AT LEAST EIGHT SAMPLES EACH SIDE" CANNOT BE MET. Part 1, item 3
   asks for at least eight samples from an orbit's moment to the
   half-way time, and fetches positions every 15 minutes. At a spacing
   of 1, 2 or 3 hours the half-way time is 30, 60 or 90 minutes on:
   2, 4 and 6 samples. The build would fail its own rule or fetch
   more without saying. Either drop the count (every 15-minute sample
   to the half-way time), or set a finer step and say its rows.

## Before the Code session starts (Tony)

The build's first gate is a clean `git status` in both folders, "else
stop and say so." The orrery folder is not clean: this morning's close
(the ledger, Where We Are, the Dec 2 handoff) and today's documents
(two briefs, two findings, two reviews, the worksheet) are unpushed.
So: Commit and Push the orrery's documents first. It also keeps the
build's own orrery edits apart from the documents in later commits.

## Checked, and found right

- THE SEVEN POINTS, each found in the revised text: the push sequence
  with the cache rebuilt; 72 hours and the rule past the end of a
  list; Tony's mornings; a fast moon's distance rounded at its own
  spacing; the slip tested at every sampled time; the box's readers of
  an orbit; Phobos, as a forecast.
- THE 72 HOURS. Worked again here from the website's commits by the
  night's account, Nov 1 to Dec 2: 56 commits; landing 0.0 to 23.0
  hours after 00:00 UTC, 16.5 on average; from one night's 00:00 to
  the next night's arrival over 48 hours 4 times (89, 66, 53 and 52
  hours) and over 72 once (89, Nov 14 to 17). As the brief says.
- JPL GIVES ORBITS AT A STEP IN ONE QUESTION. Asked now through the
  web tool: Metis (516) from Jupiter (500@599), elements, 2026-12-02
  to 2026-12-05, step 1 hour. One answer, "Step-size: 60 minutes", 73
  records, source jup365_merged; its first record (EC
  6.296268680563540E-03, A 1.288779881071196E+05 km) equals the
  elements read this morning. The build still confirms it through its
  own caller.
- NO NEW QUESTION FOR THE DAILY MISS. `_fetch_check_vectors` already
  asks by a list of moments, two of them
  (`tools/gallery_cache_builder.py`); two more ride in it.
  CAPTURE_ROWS_PER_QUESTION is 40,000 (line 2639).
- THE MORGADO LINES' FIGURES match the orrery's record
  (`position_accuracy.py`, lines 246 to 250): Io 2021, 25.5 km; Europa
  2019 and 2017, 16.0 and 1.2; Ganymede 2020 and 2016, 18.0 and 26.3.

## Not checked

- Juno's 35 questions a night, and the list refused past a few
  hundred (both given as measured Nov 24).
- The words' test, as run by the design session.
- Nothing was looked at on a page or a phone.

Review written December 2, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
