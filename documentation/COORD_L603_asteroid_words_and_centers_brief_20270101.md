<!-- Doc-Kind: hand | Build brief, orrery only (L-603, L-547): the five asteroids' words in clear text and first in their hover, Didymos and Steins as centers, and the centers JPL cannot serve taken off the list. Carries the Code session's prompt. -->
# Brief: the asteroids' words first in the hover, and centers that work (L-603, L-547)

Built on orrery 8d4289ffbfbfda1947c7a0d781417b72cbfc35d7 at
https://github.com/tonylquintanilla/palomas_orrery and website
26d4a3ebb4dcc6279fd9be70608db2ecef46bcec at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Jan 1, 2027. NOT IN THAT COMMIT when this was
written: this brief, and the ledger and Where We Are that go with it.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    website
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

One Code sitting, ORRERY ONLY. The website needs no code: its night mirrors
the words from the export into its i panel, where they stay a paragraph.
Written by a coordinating session (Claude Opus 5.6, no code).

## Tony's rulings (Jan 1, 2027)

- 21:07, at his look: "yes, but apply the clear text guidelines." And "we
  should add Gaspra and Ida as center objects (and others) if JPL serves
  them."
- 21:13, to the five descriptions below: "Yes approved."
- 21:16: "I do t want to lose our text just make it readable in the orrery.
  The website is fine. These paragraphs are good first paragraph for the i
  panel."
- 21:18, to bullets in the hover: "Yes and I would put the paragraph at the
  top as the first thing read. And yes on the seven centers."

## Part 1: the words, to the letter

They replace each entry's words in `celestial_objects.py` (`mission_info`,
after its "Horizons: <id>." opening, which stays) and the same five
tooltips in `info_dictionary.py`. The sources on the entries still stand:
no fact is new and none is dropped.

- DIDYMOS: Didymos has a small moon, Dimorphos. Astronomers call such a
  pair a binary asteroid. On September 26, 2022, NASA's DART spacecraft
  struck Dimorphos and changed its orbit. It was the first time people had
  measurably changed the orbit of anything in the solar system. ESA's Hera
  spacecraft reached the pair in November 2026.
- TORIFUNE: Torifune is shaped like two bodies stuck together. Astronomers
  call that a contact binary. Japan's Hayabusa2 spacecraft flew past it on
  July 5, 2026. In Japanese mythology, Ame-no-torifune is the name of a god
  and also of his ship. The asteroid is named for them.
- 1998 KY26: This asteroid is tiny, only about 11 meters across. It spins
  once in about five minutes. Japan's space agency, JAXA, planned for its
  Hayabusa2 spacecraft to arrive in 2031, but gave up the visit in 2026
  after engine trouble.
- GASPRA: Gaspra was the first asteroid any spacecraft flew past. NASA's
  Galileo did it on October 29, 1991, on its way to Jupiter. The asteroid's
  discoverer named it for a resort on the coast of Crimea.
- IDA: Ida was the first asteroid found to have a moon. NASA's Galileo
  spacecraft flew past on August 28, 1993, and its pictures showed the
  moon, now called Dactyl.

## Part 2: the hover's layout, for these five

Name; the words, one sentence to a bullet; a blank line; then everything
the hover prints today, unchanged and in its order; "Horizons: <id>" last.

    Gaspra
    - Gaspra was the first asteroid any spacecraft flew past.
    - NASA's Galileo did it on October 29, 1991, on its way to Jupiter.
    - The asteroid's discoverer named it for a resort on the coast of
      Crimea.

    Position at: ...
    ... distance, speed, period and JPL's notes, as now ...
    Horizons: A916 OJ

- `visualization_utils.format_detailed_hover_text` adds the words last
  today. Its three callers in `palomas_orrery.py` are the plot and two in
  the animation; confirm the new order in both.
- A bullet layout exists: `surface_box`, used by `celestial_objects.body_box`
  (L-596). Reuse its wrapping, without its headings.
- The stored text stays ONE paragraph with no line breaks: the export
  carries it, and the website prints it as it is.
- Only these five change now. The choice belongs on the entry, so that
  other bodies can follow with L-612 (short boxes).

## Part 3: the centers

Every center the orrery offers, 100 of them, was asked of JPL for January
2, 2027, on Jan 1: the Sun's position seen from each. 79 answered. Of the
other 21:

- NO SUCH CENTER AT JPL, on any date (15): Itokawa, Ryugu, Haumea, Gonggong,
  Makemake; the comets Tempel 2, Schaumasse, Howell, Churyumov, Halley and
  Encke; the moons MK2, Xiangliu, Hi'iaka and Namaka. TAKE THEM OFF THE
  CENTER LIST. They are drawn as before around every other center.
- JPL'S OWN FAULT (2): Mab (726) and Styx (905) answer "getbody() cannot find
  station file", in both forms of the question and in 2015 too. Off the
  list, with that reason and date beside them, since JPL may mend it.
- 16 PSYCHE: our number, 20000016, is not a center. JPL's, 2000016, covers
  only October 11 to 13, 2023. Off the list. (Tony's yes was to keeping it
  with its dates, before the two days were known; he was told Jan 1.)
- KEEP, WITH THEIR DATES (3): Eros, January 2, 1996 to December 31, 2009;
  Apophis, January 2, 2029 to December 31, 2030; Daphnis, June 15, 1990 to
  January 17, 2018.
- ADD (2): Didymos, 920065803, January 2, 2000 to June 30, 2027; Steins,
  2002867, January 2, 2000 to December 31, 2019. Tried at their visits:
  from Didymos JPL places DART 249,060 km away on September 26, 2022, 12:00,
  and from Steins it places Rosetta 1,505 km away on September 5, 2008,
  18:38.
- CANNOT BE ADDED: Gaspra and Ida, tried under three forms of number and at
  Galileo's dates too; Lutetia likewise. Torifune, 1998 KY26 and the rest
  without a number are not on JPL's list of bodies (COMMAND='MB').

Picking a center with dates, at a plot date outside them, says so in plain
words with the dates, instead of drawing an empty plot. What the orrery
shows today was not looked at: look first.

`palomas_orrery.can_be_horizons_center` decides the list. It says yes to any
number, and Haumea, Gonggong, Makemake, the comets and the moons have one as
their own `id`, which must not change: other questions use it. So the
refusal needs its own mark on the entry, with reason and date.
`spacecraft_encounters.py` also reads `center_id`; map it before editing.

## Checks

- A planted fault for each: an entry of the 18 offered as a center; a dated
  center accepted outside its dates; a hover with the words not first.
- The maintenance run, the throwaway copy and the live dispatch
  (agentic-pre-test). The export changes five descriptions and nothing else.
- TONY'S LOOK: the five hovers in the orrery. Center on Didymos on September
  26, 2022, 12:00 with DART, and on Steins on September 5, 2008, 18:38 with
  Rosetta. Pick
  Eros today and read what it says.

## Not in this build

- A monthly check that each center still answers: L-547 keeps it. The test
  above, the Sun asked from each center, is its method.
- Dactyl: JPL has no record, by name or number (asked Jan 1).
- The orrery's i panel: L-571. These paragraphs open it, for these five.
- No skill is bumped here.

Skills: orrery-coding-conventions, horizons-orbital-mechanics (Horizons
Center Body Rules), provenance-discipline (What a Visitor Reads),
safe-file-editing, agentic-pre-test.

Ledger review, Jan 1, 2027: L-603 (the missing symbols), L-547 (centers
unchecked), L-571 (the i button), L-612 (short boxes). Searched: center_id,
the 21 names, "central body".

## Starter prompt

> The work is in the orrery repository. Read CLAUDE.md, then build
> documentation/COORD_L603_asteroid_words_and_centers_brief_20270101.md,
> all three parts, orrery only. Look first at what the orrery does today
> when a center is refused. Write a closing handoff, and do not commit.

Written January 1, 2027 with Anthropic's Claude Opus 5.6.
