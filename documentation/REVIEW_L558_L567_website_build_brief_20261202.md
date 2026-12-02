<!-- Doc-Kind: hand | Review, Dec 2 2026, by the coordinating session, of the designer's build brief for Jupiter's website half with several orbits a day (L-558, L-567, L-557, L-536, L-566) and of its worksheet: two things to fix before the Code session starts, three to settle, two for the record, and what was checked. For the designer's session and Tony. No code. -->
# Review: the build brief for Jupiter's website half, with several orbits a day (L-558, L-567), December 2, 2026

Built on orrery 403c02c5df34fed8501f8314a061ac8f713fcb91 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 4483992a3404d1fb05327767e79004257d95d6b6 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-02, 10:48 Chicago; unmoved since 09:17.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: COORDINATING SESSION (zero code), Claude Fable 5.2. Reviewed, both
read from Tony's orrery folder at 10:50:
`documentation/COORD_L558_jupiter_website_build_brief_20261202.md`
(294 lines, 16,749 bytes) and
`documentation/worksheets/measure_L567_metis_slip_hourly_20261202.md`
(133 lines, 7,957 bytes). The website's code was read at 4483992a from
GitHub, not from his folder.

## The verdict

The design is sound and the worksheet's measure holds. The brief is not
ready for the Code session: two things in it would go wrong on the live
site as written. Both are short additions, not a redesign.

## Fix before the Code session starts

1. THE CACHE IS NEVER REBUILT BEFORE THE PUSH. The brief has the build
   "never writing Tony's served cache" and "The first night after the
   push carries both halves." gallery-cache-builder 1.25 has a
   [CRITICAL] routine for exactly this, A config change is not deployed
   until the cache is rebuilt (its line 319): change the config, run the
   builder by hand, run the maintenance run, commit the config and the
   cache together. Its story is the push of Sep 17 (L-336), when the
   live Sun's room showed 9 rows of 18. As written, from the push until
   the next night (which fires hours late, L-569) the live site has the
   new page code and a list of eight moons over a cache that holds one
   moon, no measured miss for any body, and no orbit lists. The brief
   lists that skill under "Read first" by three other sections, not
   this one. To add: Part 2 ends with the real builder run on Tony's
   computer, the maintenance run, and the config and the cache committed
   together; and the page's code says what a box prints for a body with
   no served miss (an old cache, a held body, a measure that failed).
2. PAST THE END OF THE ORBITS. The orbits cover "the orbit's moment to
   48 hours on". Io's served orbit this morning is dated Dec 2, 00:00
   TDB and the night that served it began at 10:58 UTC, so the list has
   about 37 hours left when it arrives. One missed night (Dec 1's
   stopped) and the list ends about 11 hours before the next arrives;
   by the worksheet Metis is then 7.95 degrees off, under a box still
   saying it is within the 6-hour figure. The brief's rule for this,
   "An orbit older than two days", does not fire: the list's last orbit
   is then 11 hours old. To add: the rule in the list's own terms (the
   minute shown is past the last served orbit by more than half the
   spacing: the page says so and shows no second figure), with its
   planted fault; and whether the list runs to 72 hours, which rides
   through one missed night for 24 more rows a body. The second is the
   designer's to settle.

## Settle in the brief

3. TONY'S MORNING PULL WHILE THE BUILD SITS UNPUSHED. The build edits
   `data/objects_config.json` and holds it unpushed across the stop,
   the words' approval and Part 2: days. The website's night writes
   that file too, whenever the orrery's export changes: eight of the
   night's commits touched it between Nov 20 and Dec 2 (aba9df72,
   8f58d9b5, a811d350, fafdaeb6, 95bdd6a0, 2f3e7725, 52311532,
   dd346cbe). The brief's start asks for a clean `git status`
   after his pull, and says nothing of the mornings between. To add:
   what Tony does each morning in the website folder until the push,
   and that Part 2 opens with the gates again (both HEADs, `git
   status`), since nights will have moved GitHub by then.
4. THE DISTANCE'S ROUNDING FOR A BODY GIVEN SEVERAL ORBITS. Part 2,
   item 2 takes N, the miss in position, from the worst slip at the
   body's spacing. It does not say the same of the miss in distance,
   which the printed distance is rounded to. Left to Part 1's item 2,
   Metis's distance would round to its one-and-two-day miss (1,413 km
   on Dec 2) while the dot is drawn from an orbit at most 3 hours old.
5. WHERE THE SLIP IS SAMPLED. The spacing is tested at the half-way
   times only, and the trigger at one and two days only. On Metis the
   slip only grows over 12 hours (the worksheet's own script, run here:
   4.94, 5.09, 5.14, 5.58 degrees at 6, 7, 8, 9 hours), so half-way is
   the worst there. No other body has been measured hour by hour. The
   worst over every sampled time up to the half-way point costs
   nothing more to fetch and cannot be fooled by a body whose slip
   rises and falls.

## For the record

6. READERS OF AN ORBIT THE MAP DOES NOT NAME. `interactive.html` lines
   3561, 3595 to 3599, 3732 and 3746 to 3747 hand the boxes an orbit's
   source, size and shape from `osculating`, tonight's. Under the
   nearest-orbit rule a box could describe one orbit while its dot is
   drawn from another. The brief's start tells the build to name any
   other reader found; these are lines to start from.
7. PHOBOS WAS MEASURED. "Not verified" says Phobos was not measured,
   "the finding's estimates only". The finding gave no figure for
   Phobos. The 1.7 degrees told to Tony at 10:01 is the survey's
   (`documentation/SURVEY_L557_real_miss_and_period_20261130.md`,
   section 2): 277 km two days on, over 15 nights, which is 1.69
   degrees of an orbit 9,379 km in size (the served orbit at 4483992a).
   Its worst night one day on was 159 km against a median of 130; if
   two days on runs the same, about 2.1 degrees: an estimate. So "Mars
   stays as it is" is a forecast. Item 3 of Part 1 is a general rule,
   and on a night Phobos measures over 2.4 it is given several orbits
   by that rule. Tony should know the margin is that narrow.

## What was checked, and found right

- THE WORKSHEET. Its script was run here on its own 13 rows: the
  control (a 128,878.0 km, e 0.006296, 0.298930 days) and every line
  of its table came out as printed, the two formulas 0.000 km apart at
  12 hours. Its first row equals, to every digit, the Dec 2 row this
  session fetched for the finding.
- THE LIMIT'S ARITHMETIC. Every 6 hours is at most 3 hours from an
  orbit, 1.74 degrees; every 8 is 4 hours, 3.11. As the brief says.
- THE MAP. Fifteen of the brief's file-and-line references were
  opened at 4483992a and each holds what it says (`distanceLine` 423,
  856; `periodLine` 608, 875; line 444; `childBox` 827;
  `fetch_elements` 682; `process_object` 1609; `groupArrow` 587;
  `require_orbit_payload` 87; `interactive.html` 4745, 4775;
  `earth_geometry.js` 526, 773, 796).
- THE ENTRIES WRITTEN BY HAND, THE MIRROR FILLING THE REST: as
  gallery-cache-builder's Adding a new object has it.
- A MOON IS NOT HELD for a trust figure over the limit
  (`tools/gallery_cache_builder.py`, the L-525 comment after line
  1160), so leaving the trust block and the hold alone does not hold
  the inner four.
- The rulings are quoted with their times; this session cannot check
  them against the design session's conversation.

## Not checked

- The rest of the brief's line references, and its sections of the
  earlier records, beyond what the coordinating brief already cited.
- The drawing shown to Tony at 10:15.
- Nothing was run against JPL for this review.

## On the designer's question to Tony

Whether to draft the four sentences now: three of them (Morgado's
line, sentence 8's rewrite, "JPL" explained once) do not depend on
Part 1's table and can be drafted and tested now. The first, the line
for a moon given several orbits, says what the table will show, so it
is better drafted at the stop.

Review written December 2, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
