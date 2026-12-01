<!-- Doc-Kind: hand | Brief for one design talk before L-536's build and Jupiter's website session: what period the site gives a visitor, how the page counts its own miss, and what the four large moons' rows may claim. Carries the measurements of SURVEY_L557_real_miss_and_period_20261130.md. No code. -->
# Brief: one talk before the periods and Jupiter's website session (L-557, L-536, L-558)

Tony Quintanilla, PE | Claude Fable 5.2, a coordinating session | November 30, 2026, 23:30 Chicago

Built on orrery a842a0eff65ab88bdc8788e8ee31e4dd99d21bb3 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 0c7076451e8c307f75be278d67c2746a52f255d9 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-11-30, 23:10 Chicago. In Tony's orrery
folder and not yet committed: this brief, the survey and its script.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: DESIGN TALK (zero code). For the design session of Jupiter's fold
(Claude Opus 5.5), still open, or a new one.

## What this is, in one paragraph

Two builds are next on the road: L-536 (a moon's yearly change), by its
brief of Nov 30, and Jupiter's website session. A measurement made late
Nov 30, from JPL's orbits the website has stored night after night,
shows that both would print figures finer than they have earned. This
talk puts three questions to Tony before either build. It also carries
a finding that did not reach the orrery build: this session's review of
17:09 was never relayed (Tony, 23:24: "i think this was my error. i did
not relay it."), and the session had left it in chat, not in a file.

## Read first

1. `documentation/SURVEY_L557_real_miss_and_period_20261130.md`, whole.
   If you have a shell on the website's folder, run its script and say
   so; if not, say you read the tables and did not rerun them:
   `python <orrery>\documentation\check_L557_real_miss_from_nights_20261130.py data/solar-system/raw/elements io phobos deimos moon titan charon`
   from the website's root. It reads only; it writes nothing.
2. L-557 (the error away from today), whole; L-536 (a moon's yearly
   change), whole, and `COORD_L536_period_swing_brief_20261130.md`.
3. L-558's build note of Nov 30 and L-567 (several element sets a day).
4. The thesis in `papers/Fayolle_2025_TUDelft_thesis.pdf`, printed pages
   75 to 77, read from the file, not through a web tool.

## The facts, in seven lines (the survey has the tables)

- By JPL's own positions over 125 stored nights, Io goes once around
  Jupiter in 1.769138 days.
- The fetched period (JPL's PR, the period of each night's fitted
  ellipse) ran from 1.771283 to 1.771488 days over the same nights. It
  never holds 1.769138; it sits to one side, steadily.
- Phobos: once around in 0.318928 days; fetched 0.319123 to 0.319197.
  Deimos the same way, smaller. The Moon, Titan and Charon: no offset.
- A night's orbit carried forward a day, as the page does, against the
  next night's JPL position: Io is 2,151 km off in position (worst
  2,252) and 509 km off in its distance from Jupiter (worst 567).
- The page counts 196 km a day for Io, from a drift rate measured over
  the first eighth of an orbit. Phobos: 130 km real, 21 counted.
- The Moon (88 km real, 218 counted), Titan and Charon are counted
  fairly or generously.
- Jupiter's seven new moons have no stored nights: NOT MEASURED.

## What is settled; do not reopen unless Tony does

- All eight moons are keyed, the inner four with one orbit a night:
  "Okay leave as is but explain the known drift. It's our honesty
  policy." (Tony, Nov 30, 18:16). The NASA sentences, the fetched
  periods' place in the entries, the export's evidence field.
- The page's own error lowers a box's count, said as the page's own
  (Nov 27; L-560 (a digit is earned)). JPL's orbital elements are never
  rounded. The orrery matches the website unless an exception is ruled
  (Nov 30, 19:43).
- Several orbits a day is its own item, discovery first (L-567).

WHAT THE MEASUREMENT REOPENS, and only Tony can change: his rule of Nov
19 for periods ("a period prints TODAY'S figure, the osculating period
at the date shown as now, with only the digits its swing allows"). It
was ruled on the Moon's case, where the fetched figure swings around
the real period. Say plainly to him that this is new, not a mistake in
that ruling.

## The questions for Tony, one per message, in this order

1. WHICH PERIOD A VISITOR IS GIVEN. Show him Io's two figures and
   Phobos's first. The choices and what each costs:
   - a. The time once around, measured from JPL's own positions. It is
     what a visitor means by a period and what NASA's linked page gives.
     It costs a new measure (stored nights, or one ask of JPL across
     many orbits for a body with none) and a new sentence.
   - b. The fetched figure, as ruled Nov 19, with words saying it is the
     period of the ellipse fitted today and not the time once around.
     Nothing new to measure. For a close moon it prints a figure that
     differs from NASA's linked page in its third or fourth digit.
   - c. Both, where they differ in a printed digit.
   This session leans to a, and says so only as a lean.
2. HOW THE PAGE COUNTS ITS OWN MISS. Two parts, asked separately.
   - 2a. WHERE IT IS MEASURED. Today: over the first eighth of an
     orbit, carried forward as a straight line. The choices: measure it
     at the ages the page is really read (JPL's positions a day and two
     days after the orbit, asked in the same night's run; or each night
     against the next from the stored nights); or leave it and say in
     the box that the count is a lower bound. The first makes the count
     true; neither makes the miss smaller. L-567 is what makes it
     smaller.
   - 2b. WHICH MISS SETS A DISTANCE'S DIGITS. The box prints a distance
     from the planet. Io's miss in that distance is 509 km a day on;
     its miss in position is 2,151 km. Phobos's are 1 km and 130 km.
     The rule's title speaks of a computed position. Ask which one the
     digits follow, and which one the panel's line E states.
   Line E as approved works [N] out from the served drift. Tell him it
   would say about 8 km an hour for Io where the measured miss a day on
   averages about 90.
3. THE FOUR LARGE MOONS' ROWS. The thesis, printed page 76: jup365,
   which Horizons serves, was fitted without tidal dissipation,
   "leading to much larger differences" with the Paris Observatory's
   than Fig. 3.4's 10 to 15 km. It gives no number for jup365 in its
   text; its Fig. 3.5 is a plot and is not read by eye. The choices:
   keep the rows and change the panel's words to say they describe
   JPL's newer solution; put the four back on the fallback until a
   source for jup365 is read; or search for that source first. Tell him
   what it changes in practice: on the website Io's own miss will set
   its digits whatever the row says; in the orrery, which asks JPL for
   each position, the row is what lets Io print to the nearest 10 km.
4. THE ORDER. What is built before Jupiter's website session, and
   whether L-557 moves ahead of Saturn's fold.

## Not measured, by name

- The real miss and the time once around for Metis, Adrastea, Amalthea,
  Thebe, Europa, Ganymede and Callisto. A Code session can ask JPL for
  their positions a day and two days after one orbit; it is a few
  requests. This session's expectation for the inner four, from the
  fetched periods against JPL's mean-elements table, is a slip of some
  17 degrees a day for Metis: an expectation, not a figure.
- The cause. Jupiter's and Mars's flattening fits the pattern; no
  source has been read for it. No "because" is offered to Tony as fact.
- JPL's mean-elements table was read through a web tool once and is not
  to be quoted until re-read.

## What this talk writes

- A design record, each ruling in Tony's words with its time.
- A new brief for the periods' build, naming the Nov 30 one as
  superseded where the rulings change it; the website session's brief
  when it is next.
- New files only. Tony has three sessions open and has not closed
  them (23:26); ask him which one writes the ledger and Where We Are
  before any of them does.

## Skills this fires

provenance-discipline (A Computed Position Prints What Its Errors Earn;
Finding a body's evidence), horizons-orbital-mechanics (A Period
Depends on Its Centre), gallery-cache-builder (the trust measure),
ledger-and-session-records for the records. Each in the parts needed.

## Start

1. Record both HEADs and say which copy of each file you read.
2. Read the list above. Say the talk's plan in one sentence and wait.
3. Plain text, one ask per message, short bullets, every handle with
   its label.
