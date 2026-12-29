<!-- Doc-Kind: hand | Build brief for Claude Code: Sudan's page gains IPC's alert of October 12, 2026, in words Tony approved on December 28, and its card goes on the front page. Small; no new map. A second part, added December 29: two labels on BepiColombo's picture. -->
# BUILD BRIEF: Sudan's new words, and its front page card

Built on orrery 138dde396080a7b7fd051c05f37d8e54102d9fe4 at
https://github.com/tonylquintanilla/palomas_orrery and website
cf6597d16763864d09f15949214c9380cefe81d8 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch main).
Read both again at the start: the night fix and the front page repairs came
before this job, and are pushed. Part 2 (section 8) was added on December 29, on
orrery 84eef72c and website f14d439a.
Local folders, under `C:\Users\tonyq\OneDrive\Desktop\python_work\`:
`palomas_orrery_for_github\` and `tonyquintanilla.github.io\`.
Type: BUILD, one short session, the orrery first and then the website.
Skills: earth-system-pipeline (its Human-Cost section in full),
provenance-discipline, gallery-pipeline (The Editor's Cards), agentic-pre-test;
for part 2, interactive-exhibit.

## 1. The job

IPC has published no newer analysis of Sudan, so the map, its pictures' content
and the Google Earth file do not change. Two steps of the page gain words about
IPC's alert, one sentence that would go out of date comes out, and Sudan's card
goes on the front page.

## 2. The page's words

In `food_insecurity_generator.py`, `walk_steps()`. APPROVED by Tony,
December 28, 2026, 16:18 and 16:21 Chicago, to the letter:

STEP 4 (October 2026 - January 2027)
- OUT: "This is the period under way now."
- IN ITS PLACE, first in the step: "This period ends on January 31, 2027."
- AFTER the paragraph ending "is expected to decline to 59 percent.", two
  paragraphs:
  1. On October 12, 2026, IPC issued an alert: "The risk of Famine is growing
     in many conflict-affected areas of Sudan." IPC says the risk is driven by
     conflict, displacement, severe drought brought by El Nino, and inadequate
     funding.
  2. The alert gives no new classification and no new population figures, so
     this map has not changed.
- The dashed box sentence stays last.

STEP 6 (Risk of Famine), added as the last paragraph:
- IPC's October alert reports that most of the areas at risk are still of
  extreme concern.

El Nino is printed with its tilde. The code stays ASCII (an escape), and the
page's writer already turns the letter into an HTML reference.

"This period ends on ..." is always true, so it needs no test of today's date:
`_period_is_now` goes, if nothing else calls it, and with it one of the two
local-clock readings L-504 (the orrery's clock) counts in this file. Take the
end date from `IPC_PERIODS`, not typed a second time.

THE FOOTER, one line after "Report:", not yet seen by Tony, so show it to him:
"Alert: IPC's alert of October 12, 2026 (PDF)", linked.

## 3. The source

https://www.ipcinfo.org/fileadmin/user_upload/ipcinfo/docs/IPC_Alert_Sudan_Oct2026.pdf
(3 pages, "Published on 12 October 2026"). The coordinating session read these
in the PDF itself, at a small size, on December 28. OPEN IT AGAIN and copy each
from the page before writing its # Source line:

| On the page | In the alert |
|---|---|
| "The risk of Famine is growing ..." | Page 1, first sentence of the text. It goes on: ", with the impact of El Nino-induced drought compounding already dire conditions." |
| the four drivers | Page 1: "Conflict, displacement, severe drought, and inadequate funding are driving a growing risk of Famine in parts of Greater Darfur and Greater Kordofan." |
| drought brought by El Nino | Page 1: "severe El Nino-induced drought conditions" |
| no new classification or figures | Page 3, "What is an IPC Alert?" |
| still of extreme concern | Page 1: the areas classified at risk in the May 2026 analysis; "most areas", not all |

If any does not read so, stop and show Tony. Do not mend an approved sentence.
The poor harvest is NOT among IPC's drivers; it was in a first draft and came
out.

## 4. The front page card

The card exists: `food_insecurity_sdn` in `gallery/gallery_metadata.json`, with
its picture and alt text. Set in the gallery editor's way: `front_page` true,
`front_until`, `front_line`. Plain, by Tony's ruling: no "new", nothing that
moves.

| Field | APPROVED by Tony, December 28, 2026, 16:38 Chicago |
|---|---|
| Line | IPC's analysis of acute food insecurity, area by area, to January 2027. |
| Last day | January 31, 2027 |

It will stand third, after BepiColombo and El Nino, because the page puts the
newest card first and this one was made on November 13.

## 5. Checks

- The generator run on a throwaway copy first, then for real. Its KMZ check
  passes, and the map file's `doc.kml` is byte-identical to the pushed one, so
  Tony has nothing to import into Google Earth. If it differs, stop.
- `data/earth/` copied to the website's `earth/`. Only the page should differ;
  name any picture that does.
- Each approved sentence is found on the built page, word for word; "under way
  now" is not. Plant one changed word and show the check catches it.
- No sideways scroll at 360 and 375 px.
- The provenance scanner: Tier-1 stays 0 on the active build path.
- "Front page" and "Front page editor" pass with three cards.
- Then the website's offline run and the orrery's run. Known red: the Box fit
  walk, on the Moon's box alone (L-612 (short boxes)).
- TONY SEES EACH RUN'S REPORT (added December 29, 11:51: "the part I miss about
  that is that I don't see the report"). After each maintenance run, put the
  report at the bottom of its output in your message to him, word for word and
  whole, not a summary of it. Both runs, the website's and the orrery's.

## 6. Records

- Open L-001 (food insecurity), L-615 (the front page's cards) and, for part 2,
  L-529 (guided encounters), and no others. In each, rewrite Now and add rulings and findings; delete nothing.
- Do not edit Where We Are. A short handoff in the orrery's `documentation/`,
  naming each item written in.
- NOT THIS JOB: South Sudan (L-070), whose analysis IPC released on December
  21, 2026; the old Sudan map in Storage,
  stamped "API KEY REQUIRED" (L-616); IPC's terms of use, still not verified
  (L-086, the credits page); the other local-clock reading (L-504).

## 7. Tony's look

The page on his phone, steps 4 and 6 and the footer, and the front page with
its third card.

## 8. Part 2: two labels on BepiColombo's picture (website, added December 29)

Built after Sudan's part is finished and checked, in the same session. A friend
of Tony's asked "what are the yellow dots?" and took them for satellites. The
picture names the tail nowhere; "Sodium tail" is only a button below it.

| Where | APPROVED by Tony, December 29, 2026, 10:18 Chicago |
|---|---|
| On the sodium tail | Mercury's tail of sodium gas |
| When the view is inside the Hill sphere, at the story's end | Inside the Hill sphere |

- In `gallery/encounter_story.js`: `WORDS`, and `names()`, which places every
  label at every picture so that none covers another, the craft, the box or a
  button. The two join the labels there; no second way of placing one.
- THE TAIL'S LABEL stands on the dots or right beside them, and from the opening
  picture on, since that is where the question comes up. It gives way when there
  is no free place, as the others do; "This blue sphere is not the planet" goes
  before it if a phone has room for one only. How many of the pictures show it
  is counted and told to Tony.
- THE SECOND LABEL shows only while the eye of the picture is inside the sphere,
  measured from the camera and the sphere's size at that moment, not by date.
  A visitor who zooms out sees the ball from outside, and the label goes.
- The Hill sphere's own box, when open, keeps its three sizes and no other name.
- The button "Sodium tail" and every other word stay.
- Checks: the Story walk (`tools/headless/walk_encounter_story.js`) looks at both
  on every picture, upright phone and computer, each with a planted fault seen
  red. At the slowest setting the 40-second story still ends on time.
- The words are typed in the website, beside "This blue sphere is not the
  planet"; the orrery's version of the arrival will need all three (L-529).
- Tony's look: the story on his phone, its opening and its end.

Planning search: December 28, 2026, at orrery 138dde39; searched "Sudan",
"food_insecurity", "IPC", "gallery_metadata", "earth/food"; named L-001, L-615,
L-612, L-504, L-616, L-086, L-070; left out L-530 (the other layers on the web),
L-531 (the Earth Science room) and L-060 (El Nino), which touch other pages. For part 2,
December 29: L-529 was read whole.

Written December 28, 2026 with Anthropic's Claude Opus 5.6, coordinating.
