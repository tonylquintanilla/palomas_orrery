<!-- Doc-Kind: hand | The design record of BepiColombo's arrival at Mercury as a guided encounter: Tony's rulings of December 24, 2026, the explanatory card's settled words, JPL's figures behind it, and what is owed before the build. -->
# Design record: BepiColombo's arrival at Mercury (L-529 (guided encounters))

Built on orrery `092c265c` at https://github.com/tonylquintanilla/palomas_orrery
and website `7a08faab` at https://github.com/tonylquintanilla/tonyquintanilla.github.io
Tony's local folders: orrery
C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
website
C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

AMENDED Dec 25, 2026, 13:05, at orrery e90e997a and website f1cdbffc: the
card's sentences checked, items 3 and 4 in ESA's words, the order moved.

Type: DESIGN SESSION (zero code). Tony Quintanilla, PE | Claude Opus 5.6 | 2026-12-24
Companion: L-555 (orbiters in general) holds the long stay, which this leaves out.

## What Tony ruled, in his words

1. The place in the order: "yes, but bepi colombo before the orrery i
   panel." It follows the two sittings of L-600 (a store row resting on a
   fact sheet alone) and L-610 (every sentence cited in the i panel).
2. The story runs from about October 12, 2026, when the craft first comes
   inside the Hill sphere, to December 9, when Mio is released: "B".
3. The distance chart is a card of its own: "I think the 2d chart would be
   better as a separate explanatory card not part of the 3d chart." The 3D
   view keeps a plain slider, like ESCAPADE's.
4. On a visitor's first time the card opens first: "yes A". Afterwards the
   3D view opens directly, with a button that brings the card back.
5. The Hill sphere changes size with Mercury's distance from the Sun: his
   question, "can we show the varying hill sphere".
6. The first build draws Mercury's surface, the Hill sphere and the sodium
   tail. The magnetosphere comes with the close views, a second build (the
   burn and the small loops): "Yes."
7. The card's design, its words and its chart: "yes, nice design. thanks."
   (17:09), and of the button, "i like the set up with the see it in 3D
   button".
8. The row's name in Mercury's part of the list is "BepiColombo's arrival":
   "Yes" (17:46). It leaves room for a later row on the long stay.

Proposed by this session in the talk and not objected to, with no words of
his to quote: Mio gets a mark where it was released, and a sentence saying
that JPL has no path for it yet.

## The card, settled

The drawing: https://claude.ai/artifact/F1QEasvpbbAmQLcMZrUBbw (private to
Tony). A build session cannot open it, so its two source files travel with
this record: `DESIGN_L529_card_phone_20261224.html` and
`DESIGN_L529_card_computer_20261224.html`. They are a picture of the design,
not code to paste into the website.

Title: How BepiColombo reached Mercury

Opening line: BepiColombo, a European and Japanese mission, did not fly
straight into orbit.

1. On October 26, 2026, it passed about 88,000 km from Mercury's center and
   kept going.
2. It drifted past the edge of the Hill sphere, about where Mercury's hold on
   a craft ends. The Sun pulls on Mercury and the craft almost equally, so
   they travel together. But that small difference grows with distance, and
   past the edge it wins over Mercury's pull.
3. Then it fell back, and on November 21 it fired its thrusters and stayed.
4. More burns tightened its loops, and on December 9 Japan's orbiter, Mio,
   separated.

Items 3 and 4 as amended by Tony's rule of Dec 24, 23:35: "yes, use ESA's
words where applicable." The two drawings still show the older words; THESE
are the words.

Sources line: Sources: NASA's JPL for the distances, ESA for the events.
Button: See it in 3D

On the chart: "Distance from Mercury's center, 2026"; "Edge of the Hill
sphere"; "Each loop dips to about 600 km above the surface"; the dates
Oct 26, Nov 6, Nov 21 and Dec 9, numbered 1 to 4 to match the sentences.
The stretch outside the Hill sphere is gold, and so is number 2.

Links, each in a new tab, on two words of the opening line:
- European: https://www.esa.int/articles/about-us/directorates/science/bepicolombo/what-is-bepicolombo
- Japanese: https://global.jaxa.jp/projects/sas/bepi/

The i panel still gives the source behind each sentence, with its address.

Why three of the words are as they are:
- Item 2 explains the mechanism at Tony's asking: "it explains the mechanism
  not just the result. or maybe a combination. this is a key concept that is
  likely unfamiliar." An earlier draft said Mercury's gravity wins over the
  Sun's inside the sphere. It does not: at the edge the Sun's pull on the
  craft is about 87 times Mercury's (worked out here). What Mercury's pull
  beats is the difference between the Sun's pull on Mercury and on the craft.
  "That small difference" also takes in the effect of the two circling the
  Sun together (one part in three of the Hill formula); the Hill sphere's
  own box can say so.
- The loop label gives one height only. Tony: "its a bit confusing to say
  3,000 km, 600 km above the surface ... or drop the 3,000."
- The mission is named in the opening line, not the sources line, so it is
  not taken for NASA's. ESA leads it; JAXA is its partner.

The phone card is full at 390 by 844. A word added is a word taken out.

## The figures behind it

JPL Horizons, record -121, center 500@199 (Mercury's center), read
2026-12-24 through the chat's web-fetch tool. Its fit to tracking data runs
through December 14, 2026; after that the path is a prediction.

| Loops from | Closest, km | Farthest, km | Period, hours |
|---|---|---|---|
| Nov 21 | 3,078 | 65,400 | 74.5 |
| Nov 27 | 3,048 | 33,300 | 28.8 |
| Dec 1 | 3,042 | 24,000 | 18.5 |
| Dec 4 | 3,032 | 18,200 | 12.9 |
| Dec 7 | 3,030 | 14,100 | 9.3 |

- Distances are from Mercury's center: QR and AD of its orbital elements,
  one a day. The periods and the start dates are worked out here.
- Closest first pass: 88,204 km, October 26, 12:57 TDB. Farthest after it:
  about 222,200 km, November 6. Closest at the burn: 3,071 km, November 21.
- 600 km above the surface is 3,030 to 3,078 km less MERCURY_RADIUS_KM.
- Hill sphere, r x 0.0038107 with r Mercury's distance from the Sun: about
  249,000 km October 12, 175,000 km November 10, 250,000 km December 9. The
  craft is outside it from about November 1 to November 15.
- The orbit changes at the low point each time, which fits burns made there.
  That is a reading of JPL's numbers; ESA's word is needed before any page
  says it.

The drawing's loops are worked out from that table and agree with JPL's
positions within 55 km after November 27 and about 300 km before. The daily
points before November 20 make its line slightly angular at October 26. The
build takes its positions from JPL at finer steps, and does not copy the
drawing's line.

## Owed before the build

1. DONE Dec 24: each of the card's sentences checked (next section).
2. The sodium tail: its research and its words. It swings about 274 degrees
   over the story.
3. The Hill sphere's box: a guide and not a wall, since the formula assumes a
   round orbit.
4. A new look at Mio's record at JPL.

## What each sentence rests on (read Dec 24, 2026, night)

Read through the chat's web-fetch tool, which gives a page's summary: THE
BUILD OPENS EACH ITSELF before it writes `# Read:`.

- Item 1, and "fell back" in item 3: JPL's positions (above). ESA's arrival
  pages do not describe the October pass.
- Item 2: "Non-Keplerian Dynamics", https://arxiv.org/pdf/1006.3834, section
  3.5: the Hill sphere is where the planet's gravity is comparable to the
  star's tidal gravity, with a differential centrifugal force added. The
  place and the dates of the crossing are worked out here from JPL.
- Item 3: ESA, https://www.esa.int/articles/about-us/directorates/operations/bepicolombo-safely-in-mercury-orbit-despite-unexpected-challenge
  "Four axial thrusters", never "engine"; the burn began 18:24 UTC, 635 km
  above the surface.
- Item 4: ESA, https://www.esa.int/articles/about-us/directorates/science/bepicolombo/arrival-bepicolombo-becomes-first-two-spacecraft-mission-at-mercury
  The last of the burns was completed on December 7; the two orbiters
  separated on December 9, 23:47 CET, 8,847 km from Mercury's surface. That
  is where Mio's mark goes.

FOR THE I PANEL, the card being full:
- ESA calls the arrival a "weak stability capture", the first at another
  planet.
- A software fault ended the burn of November 21 early, and the orbit came
  out wider than planned. The chart already draws the real one.

## Found on the way

- THE ORRERY DRAWS MERCURY'S HILL SPHERE AT 94.4 RADII, about 230,000 km,
  under a citation naming the perihelion convention, which gives 71.85 radii,
  about 175,000 km. It is on the ledger since August as L-177 (Mercury's Hill
  sphere size). A fixed drawing takes the smallest size, by
  orrery-coding-conventions (Hill Sphere Documentation Standard); the
  encounter draws it changing.
- A CARD ON THE WEBSITE says "Now tick Earth's Hill Sphere, where Earth's
  gravity outweighs the Sun's." Tony approved those words on December 19
  (L-597 (the first visit's cards)). They say what item 2's early draft said.
  Whether to change them is his, with the first visit's card (L-578 (visitors
  may stop at the opening view)). The Hill sphere's own box has it right: a
  body can orbit there "without being pulled away by the Sun". Mercury's box
  in the orrery says "the dominant gravitational force", which is the same.

## Left out on purpose

- The sunshield that would not come off (ESA's next news by mid-January 2027).
- The long stay in orbit: L-555 (orbiters in general).

Session written December 2026 with Anthropic's Claude Opus 5.6.
