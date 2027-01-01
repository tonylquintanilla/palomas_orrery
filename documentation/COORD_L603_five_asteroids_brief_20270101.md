<!-- Doc-Kind: hand | Build brief for L-603 (the missing symbols), its first step: five asteroids that missions visit -- Didymos, Torifune, 1998 KY26, Gaspra, Ida -- added to the orrery and then the website. Words approved by Tony Jan 1, 2027. Carries two starter prompts, one per sitting. -->
# Build brief: five asteroids the missions visit (L-603)

Built on orrery ac060458c44250487328b8ae0af6330d39599706 at
https://github.com/tonylquintanilla/palomas_orrery and website
92f757c2074dc1cd06916de8eeb43271feb9a490 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Jan 1, 2027, 11:05 Chicago. NOT IN THAT COMMIT
when this was written: this brief, the ledger and Where We Are, in
Tony's orrery folder for his push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    website
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Opus 5.6, no code). JPL was
asked through the browser on Tony's computer; the code was read, not run.

## The job, in one sentence

Add five asteroids, each a symbol on its orbit, to the orrery and then
to the Solar System room, the way 2026 ED138 was added (L-501, in
LEDGER_HISTORY.md: read its Built lines, orrery and gallery, first).

TWO SITTINGS, THE SAME DAY: the orrery, Tony's push, then the website.
Once the orrery is pushed, its export names five bodies the website's
config lacks, and the objects mirror refuses the whole pull until the
second push. A website night in between goes red and commits nothing.

## The five, as JPL gives them (Lookup and elements, read Jan 1, 2027)

Each is found once in the small-body index by its designation, and not
at all in the major-body index. `id_type` 'smallbody', `object_type`
'orbital', symbol 'circle-open', like Steins. Read the Lookup again the
day the entry is keyed; the name is JPL's, never typed from here.

| key and slug | name | id | horizons_name | a, au | e | year, days | group |
|---|---|---|---|---|---|---|---|
| didymos | Didymos | 1996 GT | 65803 Didymos | 1.643 | 0.383 | 769.0 | apollo |
| torifune | Torifune | 2001 CC21 | 98943 Torifune | 1.032 | 0.219 | 383.1 | apollo |
| asteroid_1998_ky26 | 1998 KY26 | 1998 KY26 | (1998 KY26) | 1.229 | 0.200 | 497.6 | apollo |
| gaspra | Gaspra | A916 OJ | 951 Gaspra | 2.209 | 0.174 | 1199.5 | belt |
| ida | Ida | A884 SB | 243 Ida | 2.861 | 0.046 | 1767.9 | belt |

- The elements are around the Sun, at 2027-Jan-02 TDB. They are here for
  the menu's order and the website's test stand-in only. None is typed
  into orbital_elements.py, and no period into constants_new.py: the
  period fetch gets both, as it did for 2026 ED138.
- Apollo by its rule, a above 1.0 au and perihelion under 1.017 au:
  Didymos 1.013, Torifune 0.806, 1998 KY26 0.983. Didymos is close to
  the line; JPL's class in the Small-Body Database was not read. Read it.
- JPL states an uncertainty for all five (VEC_TABLE 2xr answered).
- Didymos's small-body record follows the pair's center of mass, which
  is right for an orbit around the Sun. Its bodies 920065803 and
  120065803 (Dimorphos) wait for the moons' step.

## The words, approved by Tony Jan 1, 2027, 10:54 ("Approved"), to the letter

One sentence to a bullet. The group's own sentence ("Apollo: ...", "Main
belt: ...") already comes first on the website; do not repeat it.

DIDYMOS. "A small moon, Dimorphos, circles this asteroid, so astronomers
call the pair a binary asteroid." "NASA's DART spacecraft struck the moon
on September 26, 2022." "No object in the solar system had ever had its
orbit measurably changed by people before." "ESA's Hera spacecraft
reached the pair in November 2026."
- Read: NASA Science, "Didymos & Dimorphos",
  https://science.nasa.gov/solar-system/asteroids/didymos (binary, the
  date); ESA, "Hera's first close-up view of Didymos asteroids", 5
  November 2026 (first object "measurably changed by human action"; the
  arrival).
- Link: NASA's page.

TORIFUNE. "It is two pieces of rock held together by gravity, called a
contact binary." "Japan's Hayabusa2 flew past it on July 5, 2026." "Its
name comes from Ame-no-torifune, a god in Japanese mythology and also his
ship."
- Read: JAXA's press release of July 6, 2026,
  https://global.jaxa.jp/press/2026/07/20260706-3_e.html (the flyby); MIT
  Lincoln Laboratory, "Torifune: New Name for Asteroid 2001 CC21" (the
  name; a search excerpt, not opened).
- TO SETTLE FIRST: the contact binary rests on Space.com's report of July
  19, 2026 on JAXA's team. Find JAXA's own page or the team's paper. If
  none can be opened, THAT SENTENCE COMES OUT (told to Tony).
- Link: Wikipedia, "98943 Torifune" (no NASA page found).

1998 KY26. "It is only about 11 meters across and turns once in about
five minutes." "Hayabusa2 is due there in July 2031, the last stop of its
journey."
- Read: ESO press release eso2515, 18 September 2025,
  https://eso.org/public/news/eso2515/ (both figures). The measurement is
  the paper's, Santana-Ros et al., Nature Communications,
  10.1038/s41467-025-63697-4, its PDF open at
  https://www.eso.org/public/archives/releases/sciencepapers/eso2515/eso2515a.pdf:
  open it and cite it. JAXA's page on the Torifune campaign,
  https://www.hayabusa2.jaxa.jp/en/topics/2026_TorifuneCamp2s_e/ (July
  2031, "final destination"; an excerpt).
- WARNING: NASA's picture of the day of 2002 still says 30 meters and
  just under 11 minutes. The 2025 measurement replaces both.
- Link: Wikipedia, "1998 KY26"
  (https://en.wikipedia.org/wiki/1998_KY26; no NASA page of its own).

GASPRA. "Galileo made the first flyby of any asteroid here, on October
29, 1991, on its way to Jupiter." "Its discoverer named it for a resort
on the coast of Crimea."
- Read: NASA Science, "Galileo Science",
  https://science.nasa.gov/mission/galileo/galileo-science/ (the first,
  the date); ESO press release eso9110, https://eso.org/public/news/eso9110/
  (Neujmin's dedication; an excerpt).
- Link: Wikipedia, "951 Gaspra" (NASA has no page of its own, as far as
  was found).

IDA. "Galileo flew past on August 28, 1993, and its pictures showed the
first moon ever found around an asteroid, Dactyl."
- Read: NASA Science, "243 Ida",
  https://science.nasa.gov/solar-system/asteroids/243-ida/.
- Link: that page.

NO SIZES for Didymos or Torifune, Tony told why: NASA prints 805 m for
Didymos and ESA 730; Torifune is given as about 400, 450 and 465 m. JPL
has no record of Dactyl.

Any page marked "excerpt" is opened before its sentence is pushed. A
sentence that cannot be supported comes back to Tony, never reworded.

## Sitting 1: the orrery

- `celestial_objects.py`: five entries, the sources above in each one's
  comments. `palomas_orrery.py`: five IntVars and five checkboxes, each in
  its group by semi-major axis. `info_dictionary.py`: five tooltips, the
  words above. Check `apsidal_markers.py`, `position_accuracy.py` and any
  list of names the suites hold; map them before editing.
- COLORS are a drawing setting, in `orrery_colors.py`: Didymos cyan,
  Torifune green, 1998 KY26 pink, Gaspra pink, Ida white. A first choice,
  for Tony's look.
- ED138 took no color because the table then stood in `constants_new.py`.
  It has moved since (L-432); confirm the Constants change check stays
  green.
- The maintenance run fetches their orbits, periods and JPL's e, confirms
  them and writes the export. Expect 154 served objects, from 149.
- Skills: orrery-coding-conventions, provenance-discipline (What a Visitor
  Reads), horizons-orbital-mechanics (Which Record Serves a Body;
  Checking an Entry), safe-file-editing, agentic-pre-test.
- TONY'S LOOK: tick the five in a Sun-centered plot; each has its symbol,
  its orbit, its box with the words.

## Sitting 2: the website, right after the orrery's push

- `data/objects_config.json`: five object blocks with only the fields no
  tool writes, as Steins has (category asteroid, availability analytic,
  parent sun, and the rest), and five drawer rows: three `"in": "apollo"`,
  two `"in": "belt"`. The mirror fills the words, links and periods.
- `tools/test_gallery_cache_builder_offline.py`: five ELEMS stand-ins, and
  the count of served objects if it is still typed.
- Colors: the website draws every asteroid but Apophis in one default
  color. Leave it so.
- The cache is rebuilt by the builder, by hand or by the night. Until then
  two checks are red for that one reason: Cache in step and Solar System
  figures.
- Skills: gallery-cache-builder (Adding a new object), interactive-exhibit
  (the drawer order; a box that fits), safe-file-editing.
- TONY'S LOOK, on his phone after the cache is built: find each by name;
  three stand under Apollo asteroids and two under Main asteroid belt; the
  box fits; Go To fits the orbit.

## Not in this build

The small bodies' moons, the spacecraft and the telescopes (L-603's other
steps). Tony, Jan 1, 2027, 10:44: "For now let's interject the asteroids
in the schedule. We can decide after that."

## The ledger review

Jan 1, 2027, at the commits above. Searched, both files: Hayabusa2,
OSIRIS-REx, Perseverance, Hera, Tianwen, MMX, missing symbols,
path_plan.py, objects_export, 2026 ED138. Named for this build: L-603 and
L-501 (2026 ED138), closed, as the precedent. Left out: L-612 (short
boxes), since these boxes are short already; L-605 (2015 BZ509) and L-604
(a Kuiper belt cloud), each with its own turn.

## Starter prompt, sitting 1

> The work is in the orrery repository. Read its CLAUDE.md, then
> `documentation/COORD_L603_five_asteroids_brief_20270101.md`, and build
> Sitting 1: five asteroids added to the orrery, as L-501 added 2026
> ED138. Open the pages marked as excerpts first, and settle Torifune's
> contact binary. Tell me in a few lines what you found, then build it
> through. End with my run order.

## Starter prompt, sitting 2 (only after the orrery's push)

> The work is in the website repository. Read its CLAUDE.md, then, in the
> orrery repository, `documentation/COORD_L603_five_asteroids_brief_20270101.md`
> and the handoff of Sitting 1. Build Sitting 2: the same five asteroids on
> the website. End with my run order.

Written January 1, 2027 with Anthropic's Claude Opus 5.6.
