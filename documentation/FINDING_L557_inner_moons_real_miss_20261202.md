<!-- Doc-Kind: hand | Finding, Dec 2 2026: how far the page would draw Jupiter's moons from JPL's place a day and two days after an orbit's date, measured on one night for Metis and the four large moons. Metis is about ten times further off than the figure Tony ruled on, Nov 30, 18:16. For the designer's session of Jupiter's website half, before the inner four's entries go live. No code. -->
# Finding: the inner moons' real miss is about ten times the counted one (L-557, L-558), December 2, 2026

Built on orrery 403c02c5df34fed8501f8314a061ac8f713fcb91 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 4483992a3404d1fb05327767e79004257d95d6b6 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-02, 09:17 Chicago.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Type: COORDINATING SESSION (zero code), Claude Fable 5.2. A review
finding, measured first and placed as a file (L-557's note of Dec 1).
Named in `documentation/COORD_L558_jupiter_website_session_brief_20261202.md`.

## The answer

Worked out as the page works it out, from JPL's orbit of Dec 2, Metis
is 36,514 km from where JPL puts it one day on, and 76,620 km two days
on. That is 16 and 35 degrees of its orbit, on an orbit 128,878 km in
radius. The website's builder counted Metis's drift at 1.72 to 1.74
degrees a day (L-558's note of Nov 30), which is about 3,900 km a day.
Tony's ruling to key the four inner moons was given on that counted
figure. Whether it stands on the measured one is his to rule, before
their entries go live.

## Why this was looked at

On Dec 1 Io was measured: 2,151 km off a day on where the page counted
196 (L-557's note). Its note ends: "Jupiter's seven new moons have no
stored nights yet." The inner four were keyed on Nov 30, before that
measure, by Tony at 18:16: "Okay leave as is but explain the known
drift. It's our honesty policy. We can create a ledger item too. If we
ever do a date picker this will come up again." The design talk had
held them back for this; L-558's note of Nov 30 records "the inner
four built only on his word after their figures." The figures he had
were the counted ones.

## What was measured, and how

JPL's Horizons, asked through the web tool, which returned header and
data lines as text: position and velocity of Io, Europa, Ganymede,
Callisto and Metis from Jupiter (500@599), ecliptic of J2000, km and
km/s, at 2026-12-02 00:00 TDB; their positions at 2026-12-03; Metis's
at 2026-12-04 and 2026-12-05; and Metis's orbital elements at
2026-12-02. All from jup365_merged.

Each moon's orbit was taken from its Dec 2 position and velocity, with
the GM Horizons itself uses (Jupiter's plus the moon's; Horizons'
"Keplerian GM" line for Metis reads 1.2668653190287140E+08), carried
forward as a fixed ellipse, and compared with JPL's later position.
Worked twice, by two different formulas, with the same results.

TWO CHECKS THAT THIS IS THE PAGE'S OWN WORKING.
- Io's orbit so worked out equals the one the website serves for the
  same date (`data/solar-system/coverage_index.json` at 4483992a,
  epoch 2461376.5): a 422,023.5 km, e 0.003882, 203.238930 degrees a
  day, each to every digit compared.
- Metis's equals Horizons' own elements for the date: a 128,878.0 km,
  e 0.006296, a period of 0.298930 days, the figure the export prints
  as fetched (0.29893).

    Orbit of Dec 2, 00:00 TDB      position off, km           distance from Jupiter off, km
    Io, one day on                   2,170                       516
    Europa, one day on                 399                       275
    Ganymede, one day on                60                        55
    Callisto, one day on                81                        78
    Metis, one day on               36,514 (16.3 degrees)      1,413
    Metis, two days on              76,620 (34.6 degrees)      1,201
    Metis, three days on           109,590 (50.7 degrees)         66

Io agrees with the survey of Nov 30, made over 125 stored nights: 2,151
km in position and 509 km in distance.

## The other three inner moons: estimates, not measured

Not fetched. From the two periods the export carries for each, the
fetched one and the measured time once around, Metis comes out at 17.0
degrees a day against the 16.3 measured above, so the estimate is
fair:

    Moon        fetched, days    once around, days    estimate, degrees a day    counted by the builder
    Adrastea    0.302405         0.2982605            16.5, about 37,000 km      1.68 to 1.69
    Amalthea    0.50164          0.498179              5.0, about 16,000 km      0.509 to 0.513
    Thebe       0.6776           0.67454               2.4, about 9,000 km       0.224 to 0.278

The kilometers use each moon's distance as the orrery's hover prints
it (0.1289, 0.1808 and 0.2203 million km, L-558's note of Dec 1). The
build measures all four; these are named estimates and are not offered
for a ruling.

## What it touches

- THE RULING OF NOV 30, 18:16 (above). It was given on 1.7 degrees a
  day.
- THE BOX (ruling Q, Dec 1, 11:15). On this one night Metis's box
  would read about: "128,000 km from Jupiter. The moon is drawn within
  about 77,000 km of where JPL puts it." An illustration, not the
  page's words: the build fills both numbers.
- THE PANEL LINE (E2, Dec 1, 11:26). It says the worked-out place
  "slowly slips away" from JPL's. For Io, over two days, that is fair.
  For Metis, 35 degrees around its orbit in two days, it is not. Its
  last sentence, that the distance from Jupiter is off by much less,
  holds for Metis (1,413 km against 76,620).
- THE CAUSE is not stated: no source has been read for it. What is
  measured is that the fitted ellipse's period is 1.39 percent longer
  than the time Metis takes to go once around.

## A lead for the design talk, measured roughly on one night

If the page kept JPL's ellipse but stepped the moon along it at the
measured once-around rate, which the export already carries, the
one-day miss on this night would be: Metis 1,971 km in place of 36,514;
Io 576 in place of 2,170. But Europa 625 in place of 399, Callisto 285
in place of 81, Ganymede 56 in place of 60. So it helps the two
closest moons most and makes two of the others worse. One night, this
session's own working, no source read: a question for the talk, not a
recommendation. The other route on record is L-567 (several element
sets a day).

## Limits, by name

- One night. The survey of Nov 30 found Io's miss rises and falls from
  night to night; Metis's will too.
- Read through the web tool. The two checks above, to every digit
  compared, are what shows no digit was altered.
- The two-day and three-day figures are Metis's only.
- The page's rounding of either number was not worked out.

## Owed

1. The designer's session puts this to Tony at Part 1's stop, with the
   build's own measure of all seven moons, before the inner four's
   entries go live.
2. A note on L-557 (the error away from today) and L-558 (the folds
   after Mars). This session's close writes it.

Finding written December 2, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
