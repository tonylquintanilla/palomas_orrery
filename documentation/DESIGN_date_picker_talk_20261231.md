<!-- Doc-Kind: hand | A talk on a date to choose in the website's rooms (L-556), Dec 31, 2026: the ways talked through, what was measured, the session's recommendation. Nothing was ruled. -->
# DESIGN RECORD: a date to choose, talked through on Dec 31, 2026

Built on orrery 7c22330cefc67c667e90a1a1e6dbee256d4b1486 at
https://github.com/tonylquintanilla/palomas_orrery and website
e34bfa71b6efdec815e8b0ca15a7c1410e630251 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch main).
Both read live on GitHub; Tony's folders were not compared with them
(this session had no shell on his computer).
Local folders, under `C:\Users\tonyq\OneDrive\Desktop\python_work\`:
`palomas_orrery_for_github\` and `tonyquintanilla.github.io\`.
Type: COORDINATING, a talk, no code. December 31, 2026, 18:19 to 19:15
Chicago time. Tony Quintanilla, PE | Claude Fable 5.2.
It adds to L-556 (a date to choose in the rooms) and L-557 (the error
away from today). It replaces nothing.

## What this is

- A brainstorm Tony opened "as a challenge". It is not the design
  session L-556 waits for.
- NOTHING WAS RULED. His ruling of Dec 6 stands: the picker waits until
  the orrery is well built out. The road is unchanged.
- Where We Are was not edited: the picture did not change.

## Tony's words

- His test for any way forward: "that's not tremendously costly in terms
  of memory that has to be served, or what we would fetch daily from the
  night fetch routine."
- On the need: "it's not indispensable. I don't know how many people
  really would want or need to use date picking".
- 18:30: "I'm not really ready for a design talk. I was just thinking we
  could brainstorm a little bit and kind of think about the options."
- On NASA: "maybe the simplest solution would be to, instead of trying
  to recreate the wheel, to offer a date picker, but then basically send
  the user to the NASA page."
- On the kept nights: "we've been accumulating daily nights for a long
  time now, and we're going to continue to do that. So doesn't that
  actually stretch the range that we have?"
- 18:55: "I'm not even sold on doing this at this point. You know, we may
  just have to decide that our project doesn't include an open-ended
  date picker."
- On visitors: "nobody's asked a visitor because we don't get too many
  visitors." And: "I keep talking about the mythical user." And: "no
  artist wants to make an object that nobody sees".
- On an installer: "an installer that, once they understand what they're
  installing, would just run through the whole requirement setup and
  give them a simple dashboard".
- 19:15: "let's document this conversation. I think it was a good
  review. I don't know if we'll do anything in terms of date picking."

## Measured tonight

1. A WEB PAGE CANNOT READ JPL HORIZONS' ANSWER. Tested from
   https://palomasorrery.com in the browser pane on Tony's computer,
   about 18:45 Chicago time. A request to
   `https://ssd.jpl.nasa.gov/api/horizons.api` for Mars's position was
   refused by the browser, whose console said: "No
   'Access-Control-Allow-Origin' header is present on the requested
   resource." What says the test worked: a second request, sent in the
   mode that only checks the connection, reached JPL; and the page
   carries no rule of its own that would block it. Two requests were
   sent. Tony: "We've tested that before". No record of the earlier test
   was found in the ledger under "CORS" or "cross-origin".
2. THE SERVED FOLDER, website e34bfa71, `data/solar-system/`: 16 MB in
   589 files. `coverage_index.json` 899,541 bytes, `feature_configs.json`
   405,201 bytes, `positions/` 1.2 MB, `raw/` 13 MB, `drawings/` 584 KB.
3. ONE BODY'S ORBIT RECORD (`osculating`, Earth's, in
   `coverage_index.json`) is 375 bytes as written; the index holds 149
   objects. So one night's orbits are at most about 56 KB, and a year of
   nights about 20 MB, before any trimming. Not every object has an
   orbit, so this is an upper figure.
4. THE ORRERY'S PYTHON FILES, orrery 7c22330c: 795 in the repository,
   597 of them in `documentation/` and 198 at the root. 568 of the 795
   are patch scripts. Of the root's 198, 156 are not named as a test, a
   patch or a check. `MODULE_ATLAS.md` of Dec 30: 198 modules, 2,243
   functions, 162,626 lines. Not measured: how many the dashboard needs.
5. THE DESKTOP ORRERY WAS ALREADY PACKAGED. `documentation/BUILD_README.md`
   (Nov 26, 2025) and `documentation/DISTRIBUTION_README.md` (Nov 29,
   2025) describe a Windows package that needs no Python. The Releases
   page, read in the browser pane: v1.0.0 (Sep 24, 2025), v2.0.0 (Nov 16,
   2025), v2.1.0 (Dec 18, 2025, "Osculating Orbits and Windows
   Executable"), v2.2.0 (Jan 10, 2026, "Cross-Platform Support & Update
   Scripts"), the last with `palomas_orrery_2_2_zip.zip`, 129 MB. The zip
   was not opened. The README at 7c22330c sends a newcomer to the
   website, or to a clone with Python.
6. ALL 12 INSTALLED SKILLS EQUAL THE REPOSITORY'S COPIES at 7c22330c.

From L-557, measured there on Nov 25 and only quoted tonight: 123 nights
of history from 2026-07-11; Mercury, Venus and Mars then had 56 days;
Earth's two-body miss 6,629 km at 8 days and 24,825 km at 30.

## Not measured (estimates, named as such)

- The size of JPL's planet file cut to a decade: about 1 MB, worked from
  a remembered size for the whole file. Remembered, not read.
- How heavy the orrery's full libraries would be in a phone's browser.
- Whether the page's Python loads NumPy today.
- How far a giant planet's centre sits from the balance point of the
  planet and its moons, which is what JPL's planet file gives.
- Whether a kept file of nights exists already. None was looked for.

## How others do it (read on the web tonight)

- FORMULAS IN THE PAGE. Stellarium uses the published VSOP87 formulas,
  not a JPL file (https://launchpad.net/bugs/1126981). Astronomy Engine,
  made for browsers, states an accuracy of 1 arcminute and under 120K of code
  (https://github.com/cosinekitty/astronomy). One arcminute at Earth's
  distance from the Sun is about 43,500 km, the session's arithmetic;
  "44,000" was said in the talk.
- TWO-BODY ORBITS AND A WARNING. JPL's own Orbit Viewer counts only the
  Sun's pull, offers dates from 1600 to 2200, and sends anyone needing
  accuracy to Horizons (https://ssd.jpl.nasa.gov/ov/index.html).
- A SERVER. NASA's WebGeocalc computes on a server; the browser is the
  client (https://naif.jpl.nasa.gov/naif/WGC_About_WebGeocalc.html).
- Not found: how NASA's Eyes on the Solar System delivers its data.
- The session's reading: no site found runs in the page, offers a free
  date and prints digits held to JPL. That standard is ours, L-560 (a
  digit is earned), and it is what makes a picker hard.

## The ways talked through

The four ways of Dec 6 are on L-556 and are not repeated. Added tonight:

1. ORBITS KEPT AT INTERVALS, built once. Spacing sets the error.
2. POINTS KEPT AT INTERVALS, built once, drawn as a path is.
3. JPL'S PLANET FILE, CUT INTO DECADES, with a small reader in the page.
   The error is JPL's own; only the Sun, planets, Pluto and Earth's Moon.
   The jplephem library cuts such a file by date and by body and needs
   only NumPy (https://pypi.org/project/jplephem).
4. ALL THE PLANETS PULLING, worked out in the browser from tonight's
   positions. Processing, not serving, against Tony's ruling of Nov 25.
5. A RELAY outside GitHub that asks Horizons for the visitor.
6. A DIFFERENT ANSWER FOR EACH KIND OF BODY.
7. TONY'S: HAND OTHER DATES TO NASA. Eyes on the Solar System takes a
   body and a time in its address, and NASA tells museums to link that
   way
   (https://science.nasa.gov/wp-content/uploads/2024/08/nasa-eyes-for-museums-relevant-links.pdf).
   Its range is 1950 to 2050 (https://science.nasa.gov/?p=281063).
8. TONY'S OLD AIM: SERVE THE PYTHON ITSELF. The calculations and drawing
   can run in a browser; the desktop's windows cannot; asking Horizons
   is blocked (Measured, 1). So it needs a rented server, or a relay.
9. TONY'S: THE KEPT NIGHTS. Each night's orbits are dated that night, so
   a past date could use its own night's orbit, with nothing more asked
   of JPL. Past only, back to the first night; uneven by body; moons and
   spacecraft paths left out; today the nights sit in the repository's
   past versions, where the page cannot reach them.
10. TONY'S: AN INSTALLER FOR THE DESKTOP ORRERY. Built once already
    (Measured, 5). What was talked of: GitHub's computers build the
    package at each release; one thing to double-click, opening the
    dashboard; a link from the rooms. Its costs: the warning screens for
    software from an unknown maker, and upkeep.

## The session's recommendation (a recommendation; not ruled)

If anything is built: a bounded picker, not an open-ended one.

1. A date box in the Solar System room; the date goes into the address.
2. From the site's first night to today: our own room, from that
   night's own orbits, at that orbit's own minute. No error to work out,
   so L-557 does not stand in the way.
3. Any other date: the room says it does not hold that date and offers
   a link to NASA's Eyes with the body and date filled in.
4. The night keeps tonight's orbits in a file, and tests the NASA link.
5. At a past date, bodies on orbits only.
6. Today's view is untouched.

The session first leaned to the planet file (3 above) and changed its
mind: the kept nights need no new way of working out a position. The
smallest honest version is the link alone. Waiting loses nothing while
the repository's history is kept.

The session's criticism, unasked: an installer or a picker changes who
CAN use the orrery, not who knows it exists. Being seen is a matter of
showing it.

## Said in the talk and corrected in it

- "Fewer printed digits" for a far date: with JPL's planet file the
  digits would be kept.
- "795 Python files" as the desktop orrery's size: it is at most 156.
- "One question to JPL": two were sent.

## Owed

- A note on L-556 (a date to choose in the rooms) naming this record,
  so its design session finds it. Not written tonight.
- On L-556 or L-557, the test of Measured 1, so it is not run a third
  time.

Record written December 2026 with Anthropic's Claude Fable 5.2.
