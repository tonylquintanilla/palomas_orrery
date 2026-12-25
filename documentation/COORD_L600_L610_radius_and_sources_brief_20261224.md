<!-- Doc-Kind: hand | Build brief in two sittings. Sitting 1: Earth's mean radius to JPL's digits, the other rows resting on a fact sheet (L-600), one comma rule in the surfaces' sentences, US spelling, and four quotations kept whole in the i panel. Sitting 2: the eight planets' boxes, every sentence with its source (L-610). What was read, the checks, Tony's looks, a starter prompt for each sitting. -->
# Build brief: Earth's radius, the fact-sheet rows, and the planets' sources (L-600, L-610)

Built on orrery 5ea5d33eac93b2269403200bc91161c3c2dd186c at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 1eb2cf4a5f29a924f9715dc8e4e1dbe2b21417b9 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 24, 2026, 12:04 Chicago. NOT IN THAT COMMIT:
this brief and its session's records, for Tony's push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Opus 5.6, no code). "Read" is
read at those commits; "run" is the page's own code run outside a
browser. Nothing was seen on a phone.

AMENDED Dec 24, 2026, 20:45, at orrery add7a84d and website 7a08faab, both
read live: SITTING 1 IS DONE, pushed and looked at. Its item 5 (quotations
kept whole) is replaced by Sitting 2's item 6, and Sitting 2 gains item 5,
both from Tony's look.

## The job, in one sentence

Give every radius and every sentence of the surfaces' boxes a source that
meets provenance-discipline 2.45, and print them one way, in both
repositories, in TWO SITTINGS, each a fresh Code session: the figures and
small fixes first, the planets' source lists second.

The order of the two: a planet's list takes a row's source from the row
(`box_sources()`), so the rows are put right first.

## Tony's words, Dec 24

- On the phone: "6,371.000 km can easily be confused with 6,371,000 km. we
  might be better off removing the trailing zeroes, or adding real digits
  instead of places."
- Shown three ways as the box would read, 12:17: "1" -- JPL's real
  digits, 6,371.0084 km.
- 12:17: "what else can we include in this build."
- 12:26, on the planets' source lists: "Consider L610 because it is
  sourcing".
- 12:35, to two sittings holding all that is below: "yes, but bepi
  colombo before the orrery i panel."

## Sitting 1: the figures and four small fixes

### 1. Earth's mean radius: 6371.0 to 6371.0084 km

READ:
- `EARTH_MEAN_RADIUS_KM = 6371.0`, "Figures: 7", rests on NASA's Planetary
  Fact Sheet, which names no source for it. By 2.45 that is a lead, not a
  source. Mercury's row left its fact sheet for the same reason Dec 16.
- JPL's Planetary Physical Parameters: Earth's mean radius 6371.0084 +/-
  0.0001 km, its reference [D], Archinal and others (2018). That report's
  Table 4: "6371.0084 +/- 0.0001", with a footnote that its values for
  Earth are "for comparison only". Both read this session through a
  web-fetch tool's stored copy: THE BUILD OPENS THEM ITSELF before it
  writes `# Read:`.
- `EARTH_EQUATORIAL_RADIUS_KM`, 6378.1366 at eight figures, has the same
  uncertainty. Mercury's and Mars's rows are the form to follow.

RUN, with the new value: World's radius line reads "Radius: 0.99888240
Earth radii = 6,371.0084 km (0.0000426 AU)". The drawn ball grows by 8.4
meters. By arithmetic, to be confirmed by the checks: the lower mantle
stays 5,710 km, the ocean cover 71 percent, the outer core's and the
upper mantle's depths in the orrery's hovers as printed today.

THE ROW'S FRAME NOTE says PREM and the depth scale use a mean Earth of
6371.0 km. That stays true of PREM and is reworded where it calls this row
that sphere.

TYPED COPIES that hold the old figure: the website's
`documentation/smoke_display_figures.js`, line 611, "6,371.000 km", and
its record `documentation/fixture_surface_words_L558.json`; the orrery's
`shell_configs.py` docstring; the skill's `references/figures.md`, which
uses 6371.000 as its worked example of a trailing zero. The example is
true of the sheet and may stand; say so or change it, one or the other.

### 2. The other rows resting on a fact sheet alone (L-600)

Every row of `constants_new.py` whose Source line names a fact sheet was
listed by script: nine. Five name no work behind the figure: Earth's mean
radius above, and these four.

| Row | Value | What is known |
|---|---|---|
| `EARTH_POLAR_RADIUS_KM` | 6356.752 | Archinal's Table 4: 6356.7519 +/- 0.0001. Not on the website |
| `MOON_SEMI_MAJOR_AXIS_KM` | 384400 | JPL's satellite elements page: 384400, ephemeris DE405, its reference "n/a": go one layer down |
| `MOON_RADIUS_KM` | 1737.4 | names Archinal and others (2011) beside the sheet; not looked up |
| `SUN_ADOPTED_PERIOD_LATITUDE_DEG` | 16 | the sheet says which latitude ITS OWN period is for; decide whether that is a description of itself, and write which |

The other four, not this class: the Sun's pole (two rows) and rotation
rate come from NAIF's kernel, and Hubble's altitude from NASA, whose
craft it is.

For each: open the source, apply 2.45, write the row whole. A VALUE THAT
WOULD MOVE is shown to Tony in Part 1 with old and new. If no work is
found behind a figure, STOP: taking one out is his to hear first.
`MOON_RADIUS_KM` carries three cross-check lines; if its citation goes,
they go with it (A Cross-Check Retires With Its Value or Its Citation).

### 3. One comma in the surfaces' sentences

READ: a number from 1,000 up has a comma on every radius line and in the
giants' sentences, and none in the sentences of Mercury, Venus, Earth,
Mars and the orrery's Pluto: "2439.4 km" beside "2,439.4". The orrery
prints them by `row_text(ROW)`; the giants by `row_text(ROW,
grouping=True)`. The website writes `{key_plain}` for the first and
`{key}` for the second, by `tools/surface_words.py`.

DO: the comma in those sentences too, in the orrery; the tool carries it.
No other character of an approved sentence changes. The two words files
(`WORDS_L558_...`, `WORDS_L588_...`) get one line each saying so.

### 4. US spelling in a visitor's words

Tony, Dec 15: "please use USA spelling."
- The website's served words, six texts: "centre" in the galactic
  plane's `description`, `note` and `centre_hover`, in the
  magnetopause's `about`, and in the terminator's `hover`; "centimetre" in
  the geocorona's `about`. A key name (`centre_hover`) is code and stays.
- The orrery: "metre per second" in three sentences of
  `position_accuracy.py`; "cubic centimetre" in one hover of
  `earth_visualization_shells.py`.
- Search once more for others, in the words a visitor reads only. A
  quotation or a title keeps its own spelling.
This takes the spelling line off L-612 (every hover box short and
bulleted).

### 5. Four quotations kept whole in the i panel (built; replaced by Sitting 2's item 6)

The panel gives each sentence a bullet, and cuts a quotation of two
sentences in the middle: the descriptions of Venus, Earth's L4 and L5,
and Phoebe. `sentences(text, quotesWhole)` in `gallery/source_list.js`
already keeps a quotation whole; only the citations ask it to.

RUN: with it on for every served paragraph, 308 of them, exactly those
four change. The panel's paragraphs go through `sunSentenceList` in
`interactive.html`. `bodyBoxParts` there and `gallery/text_box.js` also
call `sentences`, and the panel's "already printed" test compares the two
cuts, so the box and the panel must agree: Part 1 says which calls change
and shows the four, box and panel.

### Sitting 1, Part 1: before any edit

On scratch copies, reported in plain sentences:
- each row's old and new value, source and figures, and every box whose
  printed text changes, old line and new, whole;
- the sentences that gain a comma, listed;
- the spelling changes, listed;
- the four descriptions, before and after.

### Sitting 1: Tony's look

Phone:
1. Earth's room, World: tap the crust. Look for: 6,371.0084 km. --
2. Measured. Look for: the same figure, with its comma, in the first
   sentence. --
3. The crust's i panel. Look for: JPL or the IAU report as the radius's
   source, not the fact sheet. --
4. Mercury, Measured. Look for: "2,439.4 km" in the sentence. --
5. Phoebe's i panel. Look for: NASA's two sentences in one bullet. --
In the orrery, restarted:
6. Earth's crust. Look for: 6,371.0084 km. --

## Sitting 2: the planets' sources (L-610)

THE GAP. A surface's i panel prints the source of each stored figure. A
sentence with no figure has none shown. Counted by script in the
orrery's eight `surface_box` calls:

| Planet | Sentences | Of them, with a stored figure |
|---|---|---|
| Mercury | 17 | 3 |
| Venus | 18 | 3 |
| Mars | 19 | 6 |
| Pluto | 24 | 5 |
| Jupiter | 29 | 12 |
| Saturn | 26 | 8 |
| Uranus | 24 | 8 |
| Neptune | 23 | 8 |

180 sentences, 53 with a stored figure and 127 without.

THE FORM IS BUILT: `EARTH_CRUST_SOURCES` beside its words, `sources=` and
`shows=` on `surface_box`, `source_problems()` refusing a sentence with
neither, `box_sources()` resolving the list; on the website,
`tools/surface_words.py` carrying it for the two surfaces on its HELD
table, and the panel printing `source_items`.

THE SOURCES ARE ON FILE, so this is matching and not research:
`documentation/WORDS_L558_surfaces_rewrite_20261214.md` gives each
sentence's quotation and its source's short name; the four reports it
names give the addresses. A script found an address near each of the 71
short names, by a loose match: not proof that each is the right one.

THE WORK:
1. Each planet's list beside its words. A figure's source is its row,
   never typed again. `shows=` only for a sentence that says what our
   ball shows ("This ball shows the crust.").
2. Each address opened once, to see that it answers and is that work.
   One that a person can open and a session cannot is said so, not
   dropped.
3. The website: the tool carries the seven served planets' lists. PLUTO
   IS THE ORRERY'S ONLY: its surface is not on the website (L-587 (a
   feature of a body drawn at another's place)).
4. The Surface walk holds each planet's list to the orrery's.
5. A PLANET'S LINE SPEAKS FOR THE PLANET (the website; below).
6. A QUOTATION OF TWO SENTENCES IS TWO BULLETS (the website; below).

### 5. A planet's line speaks for the planet

WHAT TONY SAW, on Mars's line: the list says Mars, the box says "Mars:
Crust", and the i panel holds neither set of the surface's words. RUN on the
page's own code, website 7a08faab, on the lines of Mercury, Venus, Mars,
Jupiter, Saturn, Uranus and Neptune: a press on Measured opens the surface's
box and leaves the i panel on the planet, because `roomViewSurfaceShow` calls
`sunLabelShow` and the panel follows `sunFocusIdx`. A tap on the globe shows
all three texts (`ssSelect`). The Surface walk names the row first, so it
never met this.

TONY'S RULING, Dec 24, 20:26, for all the planets: "B", and in his words "so
basically this is a special view with a unique text box set and i panel."
While a planet is in the middle with its three buttons up:
- THE BOX a button opens is titled with the planet's name, "Mars". Its words,
  its radius line and its short form are today's, to the letter.
- THE I PANEL holds the planet's own text first, as today, then the
  surface's three texts whole under their headings, the sentences a short
  box leaves out included, then the sources of both. It holds them as the
  line opens, before any press, and after each press.
- A TAP ON THE PLANET'S NAME opens its own box, distance, period and orbit,
  as today. The surface's row, a tap on the globe and Go To the surface stay
  as they are, "Mars: Crust".
This changes his ruling of Dec 18 (a press opens the surface's box) in its
title and its panel only.

EARTH opens in its own room, where the three views draw different shells. It
is one of "all the planets", so Part 1 shows Tony how Earth's box and panel
read before and after; STOP there if the guide's cards would change. THE
PLUTO SYSTEM opens its own row's box already; hold it to the same reading.
THE SUN was not asked about: leave it, and say how it reads.

The check: each line opened as a visitor does, the panel read before any
press and after each, the box's title with it, and a planted panel that stays
on the planet's own text caught by name.

### 6. A quotation of two sentences is two bullets

Tony's look at Phoebe's panel, Dec 24: "two bullets would be better", and
"yes" to each bullet carrying its own quotation marks, on all four: Venus,
Earth's L4 and L5, Phoebe. So Phoebe reads:
- NASA: "Some scientists think Phoebe could be a captured Centaur."
- "Centaurs are believed to be Kuiper Belt bodies that migrated into the
  inner solar system."
A SOURCE'S TITLE STAYS WHOLE, as since L-588. The served words do not change;
the panel closes and opens the marks where it cuts (`sentences` in
`gallery/source_list.js`; its check `documentation/smoke_source_list.js`).

NO WORD OF ANY SENTENCE CHANGES. A sentence that no source on file
supports is a finding: STOP and show Tony the sentence and what was
found. MERCURY: two sentences may change later, on Sori (2018) and
Denevi (2013), in `papers/` (L-558 (the folds after Mars)); its list is
built for the words as they stand.

Part 1, before any edit: Mercury's whole list as its i panel will print
it, for Tony to see the length; the count of sources for each planet; and
every sentence that needed a judgment.

Tony's look, phone: 1. Mercury's i panel. Look for: a source for each
statement, one to a line, each a link. -- 2. Jupiter's, the longest. Look
for: the same, and that it can still be read. -- 3. Mars's line from the
front page, the i button before any press. Look for: Mars's own sentence,
then What we see, What we measure and What we infer. -- 4. Measured. Look
for: the box titled "Mars", the words as before. -- 5. The i button again.
Look for: the three equator figures, 3390.219, 3411.522 and 3396.195 km; the
short box leaves that sentence out on purpose. -- 6. Go To Mars's crust. Look
for: the box "Mars: Crust", closer in. -- 7. Phoebe's i panel. Look for: two
bullets, each in its own quotation marks. --

## Holds, both sittings

- ONE WRITER IN A FOLDER AT A TIME: ask Tony before the first edit.
- The words and figures have one home, the orrery. Only the website's
  tools write `data/objects_config.json`; a config change is not on the
  page until the cache is rebuilt (gallery-cache-builder).
- TWO PUSHES EACH SITTING, the orrery's first: `tools/surface_words.py`
  refuses an orrery that is not committed.
- A NIGHT BETWEEN THE TWO PUSHES CAN GO RED, since the website's checks
  hold the old text until its push. So the website's half is built and
  checked on scratch copies FIRST, against a scratch clone of the orrery
  committed there; then the orrery is pushed, then the website's half is
  put in place and pushed in the same sitting. Look for a scheduled
  night before asking for the first push. If one lands between and is
  red for that reason alone, the site keeps its last good data; say so.
- A panel not named here stays the same to the letter: compare before and
  after, say how many were compared, name each that changed.

## Checks, both sittings

Each new check with a planted fault caught by name. The orrery's
maintenance run whole, Tier-1 0 on the push gate; the website's whole,
its walks included; `surface_words.py`'s comparison; Store drift and
Pointer join clean. The first nights after the pushes, named as owed.

## Not in this build, by name

The card on a first visit, which comes next (L-578 (visitors may stop at the
opening view)). BepiColombo's arrival, after it (L-529 (guided encounters)). The orrery's i panel, after it (L-571 (the orrery's i
button)). Short hover boxes (L-612). Mercury's two sentences (L-558). The
guest book check (L-613 (a guest book message waiting)). Pluto's surface
on the website (L-587).

## Closing, each sitting

The checks as read; every file changed, by name, in each repository; the
run order, the orrery's push first; Tony's look; the token count.
Sitting 1's records: notes on L-600, L-588, L-558 and L-612; L-600 closes
if all five rows are settled. Sitting 2's: a note on L-610, which closes
when the nights are clean. Where We Are is AT its cap of 130 lines:
replace, do not add. Any skill sentence made untrue is corrected in the
session, one version.

## Starter prompt, sitting 1

```
This is a build session in both repositories, palomas_orrery_for_github
(the orrery) and tonyquintanilla.github.io (the website): Earth's mean
radius to JPL's digits, the other rows resting on a fact sheet, and three
small fixes to a visitor's words. Start from the orrery's
documentation/WHERE_WE_ARE.md, then read
documentation/COORD_L600_L610_radius_and_sources_brief_20261224.md, all
but its Sitting 2, and L-600 and L-588's newest notes in the ledger. First
the session-start gates on both repositories, that the orrery's HEAD holds
this brief, and the nights since. Ask me whether another session is
working in either folder before you edit. Then Part 1 on scratch copies;
report it before any edit, and stop at the brief's stops. Two pushes, the
orrery's first, in one sitting. Tell me in a sentence what you are doing
as you go. Close with the checks as read, the files changed in each
repository, my run order, my look, and the token count.
```

## Starter prompt, sitting 2, after sitting 1 is pushed and looked at

```
This is a build session in both repositories, palomas_orrery_for_github
(the orrery) and tonyquintanilla.github.io (the website): a source for
every sentence of the eight planets' boxes, in the i panel; a planet's line
that speaks for the planet; and a quotation of two sentences as two bullets
(the brief's Sitting 2, items 5 and 6). Start from
the orrery's documentation/WHERE_WE_ARE.md, then read
documentation/COORD_L600_L610_radius_and_sources_brief_20261224.md, all
but its Sitting 1, documentation/WORDS_L558_surfaces_rewrite_20261214.md
as each planet needs it, and L-610 in the ledger. First the session-start
gates on both repositories, that HEAD holds sitting 1, and the nights
since. Ask me whether another session is working in either folder before
you edit. Then Part 1 on scratch copies; report it before any edit, and
stop at the brief's stops. No word of any sentence changes. Two pushes,
the orrery's first, in one sitting. Tell me in a sentence what you are
doing as you go. Close with the checks as read, the files changed in each
repository, my run order, my look, and the token count.
```

Brief written December 2026 with Anthropic's Claude Opus 5.6.
