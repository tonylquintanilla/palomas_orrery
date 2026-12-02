<!-- Doc-Kind: hand | Review, asked by Tony Dec 1 2026 18:01, of the designer's comments on the orrery build's Part 3 (the watch on the solution Horizons serves): the watch and its title accepted; the DE441 finding half right, because JPL does state how far DE441 is from DE440. For the designer and the build session. No code. -->
# Review: Part 3, the solution watch, and the DE441 finding (L-558), December 1, 2026

Built on orrery 664d2cb92d5eb7bbe420a60f65dbcba52a2e75e3 at
https://github.com/tonylquintanilla/palomas_orrery (branch main), read
live 2026-12-01, 18:02 Chicago; the build's work is uncommitted in
Tony's folder and was not read. The designer's comments were read as
Tony relayed them.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written December 1, 2026 by a coordinating session (Anthropic's Claude
Fable 5.2), no code.

## What holds

- The quotation is in Tony's file: `papers/JUP365 Satellite Ephemeris
  with Jupiter barycenter.txt`, in its DE440 description: "DE441 is less
  accurate than DE440 for the current century".
- The rows' header in `constants_new.py` (PLANETARY EPHEMERIS ACCURACY)
  does say DE440 is "the ephemeris Horizons uses now". If Horizons
  names DE441, that sentence is wrong and the build found a real gap.
- The watch as described, and the title "JPL NEW SOLUTION", not red.

## What does not hold: "by an amount JPL doesn't give"

JPL gives it, on its own page for the ephemeris files,
https://ssd.jpl.nasa.gov/planets/eph_export.html (dated there 21
December 2020), read Dec 1 through a web search that returned the
page's text; the build re-reads it before citing:
- the planets: DE441's positions "agree with the positions on DE440 to
  within one meter" over the time DE440 covers;
- the Moon: DE441 differs from DE440 along the Moon's orbit by about 10
  meters 100 years from the present, growing as the square of the time
  beyond that.

Against the rows:
- DE430_TERRESTRIAL_POSITION_PLACE_KM = 1.0 (Mercury, Venus, Earth). One
  meter is a thousandth of the row's place.
- DE430_MOON_POSITION_PLACE_KM = 0.001, one meter. THIS SESSION'S
  ARITHMETIC, not JPL's: if the gap grows as the square of time from
  about 2020, it is a few centimeters in 2026, and reaches the row's one
  meter about 30 years either side of 2020. JPL states the 10 meters at
  100 years; the square law inside 100 years is this session's
  assumption.
- CORRECTED Dec 1, 18:14, on Tony's word ("except as I noted landers
  and samplers"): the whole kilometer is the floor for a box EXCEPT a
  lander or sample taker where a source earns finer (Tony, Nov 28,
  19:08; L-560 (a digit is earned)). So the Moon's row can set a
  printed digit, for a lander or sampler on or near the Moon. For one
  shown today the gap is centimeters and the row holds. For one shown
  at a past date it must be worked out for that date: by the same
  arithmetic Apollo 11's July 1969 is about 2.5 meters, more than the
  row. That case is to be read when such a body is built, not assumed.

So for Mercury, Venus, Earth and the Moon the rule's "no worse" case CAN
be shown, by JPL's own words. It is not Jupiter's case: there the source
said "much larger" and gave no number.

## What to do

1. In the build's close: correct the header's sentence. It names DE441
   as what Horizons serves (as the watch's first run found), and cites
   JPL's page for how far DE441 is from DE440, with the day read.
2. The ledger's class row covers only the bodies that remain "to be
   read" after that, each named.
3. Three things for the watch itself:
   - The title when several bodies change in one night (JPL would move
     Jupiter's eight together): a count and the names, tested.
   - A "(do)" line for Where We Are's "Needs you now", as "JPL REFIT"
     has: what Tony does when the title appears.
   - A night when JPL does not answer the watch's question: reported
     by name, not red (Tony's ruling of Oct 25, L-485 (the nightly
     run)). Say which it is today.
