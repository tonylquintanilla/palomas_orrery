<!-- Doc-Kind: hand | The brief for one Claude Code session through the python_work door: L-536 (a moon's yearly change samples its wobble), a period's digits and sentence from a year of JPL's figures, orrery first, then the website. Carries the rulings of Nov 30, 22:00 and 22:05. Communication; written once, read by its session. -->
# Brief: a period's digits from its swing across the year (L-536)

Built on orrery d707143d8e555d74ce01360f2d319ae17645d9d6 at
https://github.com/tonylquintanilla/palomas_orrery (the night of Dec 1,
on Tony's push 2ff71b86) and website
0c7076451e8c307f75be278d67c2746a52f255d9 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (the night
of Dec 1), both read live 2026-11-30, about 22:10 Chicago. NOT YET ON
GITHUB when this was written: the L-558 orrery build of Nov 30 (Jupiter's
eight moons, the four evidence rows, sentence F), in Tony's folder,
uncommitted. This session builds on it, so it starts only after Tony has
pushed it.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: BUILD, a Claude Code session on Tony's computer, through the
python_work door; two parts with a stop and a night between them.
Written November 30, 2026 with Anthropic's Claude Opus 5.5 by the
talk-only session of Jupiter's fold (L-558), which writes no ledger and
no Where We Are; this session records its rulings (below) at its close.

## What this is, in one paragraph

A period prints JPL's osculating figure, and today its digits come from
the difference between two instants a year apart. Close moons swing
within days, so two instants can land on like points of the swing and
the figure prints digits it has not earned: tonight, Adrastea 0.302405
(earns 0.30241), Amalthea 0.50164 (0.5016), Thebe 0.6776 (0.678), Io
1.7714 (1.771), Callisto 16.68 (16.7), and earlier Phobos and Deimos
(L-536's first case) and the Moon (26.9 days). Tony ruled the cure on
Nov 19. This session builds it, before Jupiter's website session, so
the website never shows Jupiter's moons the unearned digit.

## The rulings this builds (all on L-536, except the last two)

- **Nov 19, 16:48 to 16:52** (L-536's note, quoted): "a period prints
  TODAY'S figure, the osculating period at the date shown as now, with
  only the digits its swing allows, and its sentence gives the swing's
  range, measured ... The range is read from JPL's figures across a
  year, about weekly, never typed; one rule for every body, the orrery
  and the website printing one sentence (L-535)." The year's average
  was offered and not taken. The Moon's example: "27 days. JPL's figure
  for the Moon swings between 26.9 and 27.4 days through its month,
  because the Sun pulls on it, so it is given to the whole day."
- **Nov 30, 22:00** (Tony: "Okay should we do the periods here?", to
  the talk's recommendation that L-536 be built before Jupiter's website
  session). READ BY THE TALK AS: L-536 comes before Jupiter's website
  session on the road. Record it as that reading.
- **Nov 30, 22:05, "Yes", sentence G**, for a body whose swing has no
  cause read from a source:
  "1.771 days. JPL's figure for Io swings between 1.7713 and 1.7715
  days across the year, so it is given to the thousandth of a day."
  Shown to Tony for Ganymede ("7.16 days. JPL's figure for Ganymede
  swings between 7.154 and 7.160 days across the year, so it is given
  to the hundredth of a day.") and Callisto ("16.7 days. ... between
  16.68 and 16.71 days ... to the tenth of a day."), from tonight's
  partial ranges. "Across the year" because that is what is sampled
  ("through its orbit" is wrong for Ganymede and Callisto, whose swings
  repeat every 2.4 and 3.3 days). The "because" clause only where a
  cause is read from a source: check the Moon's ("because the Sun pulls
  on it") has one; if none is on record, the Moon takes G too, and say
  so. The range prints one figure finer than the period, as in both
  examples. Every figure from JPL's samples; none typed.

## Part 1: the orrery

- MAP FIRST (Check All Parallel Pipelines): every place that fetches,
  stores, formats or prints a period, in the orrery and in what the
  export carries; name them. Start at `orbital_period.py`
  (`format_by_error`), `period_fetch.py`, the period record in
  `data/osculating_cache.json` (its `year_change_days`), and the
  export.
- THE SAMPLES: JPL's period (PR) for each body with a period, around
  the centre its period is taken around (horizons-orbital-mechanics, A
  Period Depends on Its Centre), about weekly across a year. The
  sampling is METHOD (L-536: "for horizons-orbital-mechanics when it is
  built"): choose it, write it into that skill in one bump, and say it
  in one line. It must not alias: a body whose swing repeats near a
  whole fraction of the step would land on like points each week;
  check each body's samples spread across its swing, and report any
  that do not.
- THE ERROR: the year's range in place of the yearly change, in the
  same `format_by_error`; today's figure printed, with only the digits
  the range allows.
- THE CHECK THAT CAN FAIL: tonight's measured ranges
  (`documentation/worksheets/measure_L536_jupiter_moons_period_swing_20261130.json`,
  days to four months) are lower bounds: each body's year range must
  contain its range there; a body whose year range is narrower fails.
  Plant Adrastea's case (yearly change 18 times smaller than its swing)
  and show the old rule passing it and the new one catching it.
- THE SENTENCE: Moon-style where a cause is read, G otherwise, in the
  orrery's hover; the export carries the range (low, high) and the
  sentence's parts, so the website prints the same one.
- REPORT, by name, for every body with a period: today's figure, its
  year range, the digits before and after, the sentence. Pre-test;
  maintenance run green; Tier-1 = 0 on the push gate. Stop.

## Part 2: the website (after Tony's push and a night carrying the export)

- Map the website's period printers (the mirror, the box, the panel,
  the Earth room's Moon) and name them.
- The page prints the export's sentence, never builds its own figure;
  the walk's expectations updated in the same sitting (L-545).
- Report; Tony's phone look on the Moon, Phobos and Io. Stop.

## Out of scope, recorded, not chased

Jupiter's website session (its own brief, after this). L-567 (several
element sets a day). L-562 (the other distance printers).

## Skills this fires

horizons-orbital-mechanics (periods, centres; the sampling bump);
provenance-discipline (no figure typed; the cause clause sourced or
absent); orrery-coding-conventions (hover text); gallery-cache-builder
and interactive-exhibit (Part 2); safe-file-editing; agentic-pre-test;
ledger-and-session-records for the close. Name each with its version
line. provenance-discipline must read 2.42 (Tony's reinstall of Nov 30).

## Start

1. Record the base in both folders (`git rev-parse HEAD`, `git
   ls-remote origin HEAD`, `git status`). The orrery's HEAD must contain
   the L-558 build commit of Nov 30 (Jupiter's eight moons); if it does
   not, stop. Stop also if a folder is behind a night's commit.
2. Read L-536 whole, L-535 (the period's reason) where it names the
   sentence, and this brief.
3. Say Part 1 in one sentence and wait for Tony's go-ahead.

## At the close, the records

L-536: the work, and the rulings of 22:00 (as read) and 22:05 above,
naming this brief. Where We Are: L-536 before Jupiter's website session
on the road. The handoff, and Tony's actions in one list.

Plain speech, one question per message. Commit and push are Tony's.

Brief written November 30, 2026 with Anthropic's Claude Opus 5.5.
