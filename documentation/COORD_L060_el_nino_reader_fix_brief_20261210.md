<!-- Doc-Kind: hand | Brief for El Nino's reader fix (L-060 (El Nino)), written by the coordinating session of Dec 10 2026, night (Claude Opus 5.5): the night reads only NOAA's dates, the page quotes NOAA's sentence whole, a night that cannot read the dates says EL NINO UNREAD. One Code session, the orrery only. No code here. -->
# Brief: El Nino's reader fix (L-060 (El Nino))

Built on orrery bda08e0737ce1d157796ebb011e4ac1300d0821c at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 5f1d714eef00c74ce126b8dd922c403ac5af1d32 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-10, about 20:35 Chicago. Every fact
below was read from the orrery at that commit unless it says otherwise.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

This file is ASCII: in the quotes, [deg] stands for NOAA's degree
sign (U+00B0), and Tony's n-tilde is written n.

Type: BRIEF for one Code session, direct, in the orrery folder only.
The website is touched only by Tony's rebuild after the push. Written
by a coordinating session (zero code), Claude Opus 5.5. By
METHOD_MODEL_EFFORT.md: a build with tests, Opus, standard effort.

## What this is

NOAA's discussion of 10 December 2026 reworded its "historic event"
sentence. As `enso_page_generator.py` extracts it from the saved copy
`data/earth/noaa_enso_reads/2026-12-10/ensodisc.html` (run here):

    While the odds in the ENSO strength outlook are nearly unchanged
    compared to last month, chances of a historic event reaching or
    exceeding +2.5[deg]C in RONI have decreased to 1 in 4 in the
    November-January season.

`parse_discussion` wants a chance as "~N%", a threshold ending "or more
for a 3-month RONI value" and two seasons ("for the A-B and C-D
periods"). All three changed at once, so it raises EnsoBuildStop.
Reproduced here on the Dec 10 copy. Two consequences:

- THE NIGHT WENT SILENT. `night_check` calls `parse_discussion` whole,
  so the stop is caught as "UNREACHABLE -- NOAA's files were read but
  no longer read as expected", a reported row, green, nothing in the
  title (night daf2b7b). Yet `newer_than_page` uses only three dates:
  `disc["issued"]`, the RONI file's newest season, and
  `probs["issued"]`. The sentence was never needed to say EL NINO DUE.
- THE PAGE IS WRONG AND CANNOT BE REBUILT. It still says about 60
  percent, for two seasons; Tony's rebuild of Dec 10, 20:09, stopped
  on the same sentence.

## Tony's rulings (verbatim)

- Dec 10, 20:46: "Yes proceed with the El Nino fix and changes in
  NOAA's words should not create a fail, as I understand it."
- Dec 10, 21:19, on step 4's paragraph, shown to him in this form
  from the Dec 10 copy: "approved". The paragraph:

      In its discussion of 10 December 2026, NOAA writes: "While the
      odds in the ENSO strength outlook are nearly unchanged compared
      to last month, chances of a historic event reaching or
      exceeding +2.5[deg]C in RONI have decreased to 1 in 4 in the
      November-January season."

  Put to him with it, and approved as one: the sentence quoted whole,
  and LEFT OUT in a month whose discussion has none.
- Proposed by this session, under his 20:46 rule, and not objected to:
  a night that cannot read NOAA's DATES says "EL NINO UNREAD" in its
  title, not red. Tony may overrule at his look; build it so the flag
  is one entry in one tuple.

## What this build does

1. THE NIGHT READS ONLY ITS DATES. `night_check` reads from each file
   only what `newer_than_page` and its verdict line use: the
   discussion's issue date, the RONI file's newest season, the chances'
   issue date. Split what is needed (for example a
   `discussion_issued(words)`, which `parse_discussion` then calls, so
   there is one reader of the date). The status line, the next date and
   the historic sentence are the page's, not the night's.
   - Survey `parse_roni` and `parse_probabilities` the same way: if
     either can stop on a part of its file the night does not use,
     report it by name in the plan, with a proposal. Do not widen this
     build to change them without Tony's word.
2. EL NINO UNREAD. When NOAA's files are fetched but one of the three
   dates cannot be read, the verdict says `EL NINO UNREAD` with what
   could not be read, exit 0 (reported in the title, never red).
   `NIGHT_TITLE_FLAGS` in `orrery_maintenance_run.py` gains
   `('El Nino check', 'EL NINO UNREAD')`. A fetch that fails stays
   UNREACHABLE, exit 1, reported (R4), as today. Check against
   `night_gate` that neither turns the night red.
3. THE PAGE QUOTES NOAA'S SENTENCE WHOLE. `parse_discussion` keeps the
   sentence as NOAA printed it (the existing extraction and its
   closing-mark cleanup) and reads no figure out of it; a missing
   sentence is `None`, not a stop. In `page_steps`, step 4's second
   paragraph becomes Tony's approved form above: the discussion's date
   in the page's day words, then NOAA's sentence in quotation marks,
   HTML-escaped and otherwise unchanged (no `page_words` replacement
   inside the quote). Its mark stays "read from the discussion". The
   degree sign reaches the page as an entity through the existing
   `xmlcharrefreplace`; confirm it on the built file.
   - No sentence: the paragraph is left out, and the build's report
     says so in one line, naming the discussion's date.
   - Remove what read figures out: `historic_pct`,
     `historic_threshold`, `historic_periods`, the `periods` line in
     `page_steps`, and the "read out" line in `report_data`, which then
     prints the sentence only, or says none was found.
4. WHAT STILL STOPS THE REBUILD is unchanged and is data, not words:
   files that describe different months (`check_across_files`), RONI
   past the record (step 3's own sentence contradicted), and a missing
   issue date, status line or next date. Say in the plan if any of
   these depends on NOAA's prose in a way the night or the page should
   not.
5. WORDS. The module's docstring (its list of what the discussion
   supplies, and "A file that does not read as expected stops the
   build") and the comment at the sentence's extraction are brought to
   the new behaviour. Grep the module and the suite for "historic" and
   account for every hit in the report.

## Checks (in `test_enso_night_check.py`, each with its count)

- Case 6 today asserts that a reworded sentence makes the night
  UNREACHABLE. It is turned around: a reworded or removed sentence,
  with a newer date planted, gives EL NINO DUE, exit 0.
- A new case on NOAA's real Dec 10 copy, committed at
  `data/earth/noaa_enso_reads/2026-12-10/`: against the page's current
  state the night says EL NINO DUE, naming the discussion of
  10 December.
- A new case: a discussion whose issue date cannot be read gives
  EL NINO UNREAD, exit 0; the runner part (case 7) shows the flag in
  the title and the night not red.
- A page-side check, in the suite or a check of its own: built from
  the Dec 10 copies, step 4 carries NOAA's sentence character for
  character, between quotation marks, with the degree sign as an
  entity; with the sentence removed, the build completes, step 4 has
  no such paragraph, and the report says so.
- The planted fault (case 0) still caught. Run the suite before the
  change too, and report both counts.
- Agentic pre-test; the orrery maintenance run whole, every row not
  PASS named; the provenance scan, Tier-1 = 0 on the gate path.
- DO NOT rebuild the page or copy it to the website. That is Tony's,
  after the push, from the dashboard, so NOAA is read fresh.

## Stops

- The plan first: the functions to change, the suite's cases, and the
  survey of item 1. Wait for Tony's word.
- Anything that would change another night row, the gate's rules
  beyond one tuple entry, or the website: stop and say so.

## Close

- L-060 (El Nino): what changed, the checks by name and count. It
  stays OPEN for Tony's rebuild, his phone look at step 4, and one
  orrery night after the push whose El Nino row reads CURRENT.
- L-060's Gap of Dec 10 is replaced: part 3 (R4) is settled by the
  rulings above; record them verbatim.
- earth-system-pipeline, if any of its rules names the old behaviour
  (grep it for "historic" and "stops the build"): the change and the
  bump, else say none.
- Where We Are by section, within its cap: the Settled line on
  El Nino's monthly update says the night reads only NOAA's dates and
  the page quotes NOAA's sentence.
- The final report in the form the doors set, with the token count.
  Commit and push are Tony's.

## Tony's actions, after the push

- (do) Rebuild El Nino's page from the dashboard's Earth System group.
- (do) Phone look at step 4: NOAA's sentence, quoted, 1 in 4.
- (do) Push both repositories.

Written December 2026 with Anthropic's Claude Opus 5.5.
