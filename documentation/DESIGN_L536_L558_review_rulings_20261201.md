<!-- Doc-Kind: hand | Tony's rulings of Dec 1 2026, 11:15 to 13:44, given in the coordinating session's review of the orrery brief: the box's two figures (Q), the panel line (E2), two plainer sentences (P and 6), the four evidence rows, and which sentence Jupiter's eight moons carry, with the check found for three of them. For the brief's author to fold in. No code. -->
# Design record: the review's rulings (L-536, L-557, L-558), December 1, 2026

Built on orrery 664d2cb92d5eb7bbe420a60f65dbcba52a2e75e3 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 0c7076451e8c307f75be278d67c2746a52f255d9 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-01, 11:05 Chicago.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: COORDINATING SESSION (zero code), Claude Fable 5.2. It follows
`documentation/DESIGN_L557_L536_period_miss_fallback_20261201.md` (the
talk's rulings, Claude Opus 5.5) and settles the three items that record
marks "not ruled", and two more. Read with
`documentation/REVIEW_L536_L558_orrery_brief_20261201.md`. Times are
Chicago, Dec 1. Every quotation of Tony is whole.

## 1. Q, the box's two figures

- **RULED, 11:15: "approved as recommended"**, with the review's two
  changes. The second figure shows only when it is larger than the
  place the distance is rounded to (today Io, Phobos and Deimos; not
  the Moon, Titan or Charon). The figure is the worse of the night's
  one-day and two-day checks.
- The box, for Io, as shown to him: "422,000 km from Jupiter. The moon
  is drawn within about 3,400 km of where JPL puts it." Both numbers
  filled by the page, never typed.

## 2. E2, the panel line

- **RULED, 11:25: "yes, but we must make sure not to use compressed
  language in visitor facing text. it is hard enough for me, and
  unreadable to a visitor."** On the wording then before him, which
  this session found compressed in four places.
- **RULED, 11:26: "yes, and please review the other words we approved
  too. this principle should be in the skill."** The plainer wording,
  which replaces the one of 11:25:
  "Each night this page gets [Io]'s orbit from JPL and works out from
  it where [Io] is at every moment until the next night. That worked-out
  place slowly slips away from where JPL itself would put [Io]: by up to
  about [N] km over two days. We check this slip every night. [Io]'s
  distance from [Jupiter] is off by much less than that, which is why
  the box shows two numbers."
- It shows only for a body whose box shows the second figure. It gives
  no cause; none has been read from a source.

## 3. Two plainer sentences

- **RULED, 11:36: "Yes"**, to both.
- P, the period, replacing the wording approved at 10:43:
  "1.7691 days. This is how long Io takes to go once around Jupiter. We
  measured it by following where JPL places Io through 80 trips around
  the planet." The period and the count of trips filled by the build.
- Sentence 6, in the box, replacing "This distance is rounded to how far
  this page's working-out from JPL's orbit may have drifted by the
  minute shown.", which ruling 2a of the talk makes untrue (the
  rounding now comes from the night's check, not the minute):
  "This distance is rounded. This page works it out from the latest
  orbit it got from JPL, and shows only the figures our nightly check
  supports."
- Read and passed as they stand: Q's two sentences; sentence 5.
- Sentence 8's second half ("the checks we could make put it well
  within four figures") is compressed. NOT REWRITTEN: a plain version
  must say what each body's check was. Owed. "Well" should come out
  then; see section 5.

## 4. The four evidence rows

- **RULED, 12:23: "Yes"**: FAYOLLE2025_IO_GANYMEDE_, FAYOLLE2025_EUROPA_,
  FAYOLLE2025_CALLISTO_ and DENK2026_INNER_JOVIAN_MOONS_POSITION_PLACE_KM
  are removed from `constants_new.py`. What was read stays in the design
  records and the skill's history. If JPL moves Horizons to jup380, the
  thesis is read again (the talk's ruling of 10:29).

## 5. Which sentence the eight carry

- Put to him at 12:26: sentence 5 for all eight, since sentence 8 claims
  a check and the only checks on record were the thesis family.
  **RULED, 12:26: "Reluctantly, yes. I still find it difficult to
  believe."**
- On that doubt this session searched and found Morgado et al. (2022),
  "Milliarcsecond Astrometry for the Galilean Moons Using Stellar
  Occultations", AJ 163:240, arXiv 2203.11711. Tony supplied the paper
  (13:33); it is in `papers/Morgado_2022_AJ_163_240.pdf`. Read from the
  file, its Table 5, "Offsets in mas between the obtained positions for
  each event and different ephemerides", column O - C1, whose note
  reads "C1 is using ephemeris de440 and jup365". Events from its
  Tables 3 and 4. (mas: a milliarcsecond, a thousandth of an arcsecond;
  an arcsecond is 1/3600 of a degree.)

  | Event | Moon, date | Measurement's error, RA and Dec, mas | Observed minus JPL, RA and Dec, mas |
  |---|---|---|---|
  | a | Io, 2021-04-02 | 1.1, 0.7 | +5.5, -2.9 |
  | b | Ganymede, 2020-12-21 | 0.9, 1.7 | -4.2, -0.1 |
  | c | Europa, 2019-06-04 | 1.1, 1.1 | -4.1, -3.1 |
  | d | Europa, 2017-03-31 | 1.9, 1.6 | -0.2, -0.3 |
  | e | Ganymede, 2016-04-13 | 4.1, 4.7 | -2.3, +7.5 |

  The paper: "1 mas correspond to ~3 km at opposition" (its sign for
  "about" written here as ~). THIS SESSION'S
  WORKING, not the paper's: the five offsets are 6.2, 4.2, 5.1, 0.4 and
  7.8 mas; at the paper's 3 km they are 19, 13, 15, 1 and 24 km. A bound
  of 4.69 km a mas, from an Earth-to-Jupiter distance of 6.47 au taken
  from memory and NOT SOURCED, puts all five under 40 km. The build
  works each out from JPL's Earth-to-Jupiter distance on the night.
- **RULED, 13:44: "Yes and thanks for the find. What does mas stand
  for?"** Sentence 8 for Io,
  Europa and Ganymede, with this paper named in the panel; sentence 5
  for Callisto and the four inner moons. This replaces the ruling of
  12:26 for those three.
- THE CHECK'S LIMITS, for the panel's words when they are drafted: three
  moons; one or two nights each, 2016 to 2021, not today; across the
  sky only; Jupiter's own position error is in it. For Ganymede the
  offsets are well within four figures; for Io and Europa within, by
  less than a factor of two.
- It meets the talk's rule of 10:29: it describes the solution Horizons
  serves.

## What this changes in the orrery brief, for its author

- Part 1: sentence P in its plainer wording (section 3). The review's
  items 1, 4 and 6.
- Part 2: Io, Europa and Ganymede print sentence 8; Callisto, Metis,
  Adrastea, Amalthea and Thebe sentence 5. Callisto leaves the checked
  names. The four rows are removed, with what pins them in the tests.
  The review's item 3 for the skill's sentence.
- Part 3: the review's item 5.
- For Jupiter's website session's brief: Q, E2 and sentence 6 as worded
  here; the panel's line naming the Morgado check, to be drafted in
  plain words and shown to Tony; an orbit older than two days.

## The skill: what "this principle should be in the skill" adds

The principle is already in orrery-coding-conventions and
interactive-exhibit as "Hover text is written for the visitor" (Tony,
2026-09-16), and provenance-discipline points at it. It did not catch
this morning's line. Three additions, for one bump of each of the two
skills, by the build that next touches visitor words:

1. ITS REACH, BY NAME: every word a visitor reads. A hover, a box's
   sentence, a panel's line, a period's sentence, a drawer row's words.
2. A THIRD KIND OF COMPRESSION, beside project words and capital
   labels: THE PACKED CLAUSE. Ordinary words carrying a step the reader
   was never given. This morning's four: "one orbit JPL gives each
   night", "in the two days that orbit is used", "checked each night
   against JPL", "the box gives both". Each makes a thing of something
   that happens, or points ("both", "that orbit") at what the sentence
   has not named.
3. A TEST THE SESSION RUNS BEFORE TONY SEES A DRAFT. One thing per
   sentence. Who does what is said with a verb ("this page gets Io's
   orbit from JPL each night"). Every "it", "that" and "both" has its
   noun in the same sentence or the one before. A number is followed by
   what it is a number of. A unit or a term that is not everyday
   English is explained where it first appears. Then read it as someone
   who has seen no other page of the site. Tony judges the words; he is
   not the first check on them (11:25: "it is hard enough for me").

Record written December 1, 2026 with Anthropic's Claude Fable 5.2.
