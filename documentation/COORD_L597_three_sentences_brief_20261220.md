<!-- Doc-Kind: hand | Build brief, from the coordinating session of Dec 20, 2026, afternoon: Jupiter's two "higher level" sentences and Saturn's one, reworded on Tony's phone look of L-597's second build. Three strings in the orrery, carried to the website. Carries the one starter prompt. -->
# Build brief: L-597, the three sentences (orrery, then website)

> SUPERSEDED Dec 20, 2026, 16:05, before any session ran it, by
> `COORD_L597_boxes_and_sentences_brief_20261220.md`: Tony's words of
> 15:37 to 15:42 added a fourth sentence and the tall boxes. Do not
> start a session from the prompt at the end of this file.

Built on orrery 3117fba7aa8a9abe860704214675f5d9099813db at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 18872863a4640def0ee58a6e031d5581fcab8f63 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 20, 2026, 15:15 Chicago. NOT IN THAT COMMIT
when this was written: this brief and the close of Dec 20, 15:20 (the
ledger, Where We Are, a handoff), in Tony's orrery folder for his push.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Opus 5.5, no code). Tony's
look and his words are on L-597 (a press opens the words), its note of
Dec 20, 15:20; this brief does not repeat them. Every "read" below was
read at the commits above.

## The job, in one sentence

Put three approved sentences in place of three built ones, in the
orrery's words, and carry them to the website.

## The three sentences, approved

Tony, line 3 of his look: "drop "at a higher level". it's unclear what
the referent is and confusing." Put to him at 14:58; his answer at
15:02, read by the coordinating session as approving all three:

| Row | Built now (orrery 7eaad8f4) | Replace with |
|---|---|---|
| JU-5a, 1 | "Radio signals passing through Jupiter's atmosphere give its radius directly at a higher level, where the pressure is 100 millibar, a tenth of a bar." | "Radio signals passing through Jupiter's atmosphere give its radius directly where the pressure is 100 millibar, a tenth of a bar." |
| JU-5a, 2 | "The radius at the 1 bar level, lower down, is worked out from the radius at that higher level, not measured directly." | "The radius at the 1 bar level, lower down, is worked out from the radius at 100 millibar, not measured directly." |
| SA-5d, 1 | "The Voyager and Pioneer 11 data on Saturn's size are for a higher level, where the pressure is 100 millibar, a tenth of a bar." | "The Voyager and Pioneer 11 data on Saturn's size are for the level where the pressure is 100 millibar, a tenth of a bar." |

The check of Dec 19 stands, done again on these words: Helled (2011),
"refer directly to this pressure-level"; Nettelmann and others (2013),
"refer to the isobar-surface at 100 mbar". Each sentence names the
level by its pressure, as the sources do.

Every figure stays a stored row, never typed: "100" is
`row_text('GIANT_OCCULTATION_LEVEL_MBAR')` and "1" is
`row_text('GIANT_RADIUS_LEVEL_BAR')`, as now. JU-5a's second sentence
gains the first of these.

## What was read

- The orrery, at 3117fba7: the three sentences in
  `jupiter_visualization_shells.py` (the `infer` list, from line 353,
  comment "L-597 (Dec 19, 2026): the two sentences of row JU-5a") and
  `saturn_visualization_shells.py` (from line 346, comment "row SA-5d's
  first sentence"). Rows JU-5a and SA-5d in
  `documentation/WORDS_L558_surfaces_rewrite_20261214.md`.
- Jupiter's short Everything box keeps sentences 1, 2, 10 and 11; the
  two changed sentences are its first two. Saturn's sentence is not in
  its short box (2, 3, 4), so it shows in the i panel and the orrery.
  The numbers do not change: no sentence is added or removed.

## The build

The same arrangement as L-597's last build (Tony's "Yes as
recommended", Dec 19, 22:06): this website session makes the orrery's
edit. Name that at the start, and ask Tony once before writing in his
orrery folder.

1. The orrery: the three strings, each with a comment naming Tony's
   words of Dec 20; rows JU-5a and SA-5d in the WORDS file marked
   reworded Dec 20, with the line-3 quotation. The orrery's checks
   that read these files (its maintenance run, or the rows that cover
   the shells and `check_short`).
2. Tony commits and pushes the orrery.
3. The website: `python tools/surface_words.py` carries the words into
   the config; `--record` makes the Surface walk's record at Tony's
   orrery commit (it refuses before); the served cache rebuilt, as in
   the last build; the website's whole run (`gallery_maintenance_run.py`).

## Checks

- The Surface walk passes against the new record.
- The Box fit walk passes; Jupiter's Everything box is shorter.
- No other sentence changed: compare the config's surface words before
  and after, and name the three that differ.

## Tony's phone look

- Jupiter's line, Everything: the first two bullets read as above.
- Saturn's line, its 1 Bar Level row, the i panel: the sentence reads
  as above.

## Not in this build, by name

The rest of L-597's Gap stays where it is: the dashboard buttons and
the skills' sentence (slice 4's orrery session), and the 27 other tall
boxes (recorded). L-562's Galactic Tide kilometres and L-600's fact
sheet row are not this build's.

## Closing

A note on L-597 with the build, the checks as read and Tony's run
order. Where We Are by section. Tony's look closes L-597.

Written December 2026 with Anthropic's Claude Opus 5.5.

## The one starter prompt

```
This is a build session in the website, tonyquintanilla.github.io,
that also edits three sentences in the orrery. Read the website's
CLAUDE.md and follow it from its first step. The job is in the
orrery's documentation/COORD_L597_three_sentences_brief_20261220.md:
Jupiter's two sentences and Saturn's one, reworded on my phone look,
in the orrery's words and then on the website. Ask me once before you
write in my orrery folder. Stop and tell me if anything in the brief
disagrees with the code.
```
