<!-- Doc-Kind: hand | Design record of the museum entrance (L-578, visitors may stop at the opening view; reopens L-517, the lobby), Dec 8 2026, with the front page ruled Dec 9 (design A3) and a room's three views ruled Dec 9, divided by how we know (seen, measured, inferred), with the Earth room cut that way as the trial, then a pilot of the three views in the Earth room ruled the same evening after Fable's review: why newcomers get lost, rooms as labelled views onto the one tree, the halls and their floor plans, a room's three layers, the tree scoped inside a room, first-draft labels for every room, its place beside the road, open rulings, and the first build. A talk-only session in the claude.ai app; no repository code changed. The live copy, with its diagram and comment threads, is the Claude doc linked below; this file is its export. -->
# Design record: Rooms in the Tree, a museum entrance for Paloma's Orrery (L-578), December 8, 2026

Built on orrery 406b9ed27d1bb3d6707ea5013ec03f0f19dc5573 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website fda2f3657ff3fbcf1f1c732c50535532d947d59c at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (both HEADs
read 2026-12-08). Talk-only session: no code written.
Updated 2026-12-09 at orrery f9f1422b3b9ce78187ba1e38894b3b1834b18991
(website unchanged, fda2f365): the views by how we know, and Earth's cut;
then Fable's review and a pilot in the Earth room, before the lobby build.

Tony's local folders: orrery
C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
gallery
C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Live copy (Claude doc, with the diagram and comment threads):
https://claude.ai/artifact/6oCBWMuG8RofEPr7BfPufT

The website will greet a newcomer like a museum: an entrance, halls, and rooms that are labelled views onto branches of the one tree, with the full tree kept as the catalogue one tap away.

## Why

Newcomers don't know where to go. Three findings on Dec 8 agree:

- **Friends' test.** Tony's friends, shown the site on a phone, did not know where to go until he explained what they were looking at.
- **Cold review.** A fresh agent with no knowledge of the project toured the site at phone width. Its verdict: the site promises a picture, then shows a newcomer its workings. A planet view opened on a grid of axes and a dot, and the words beside it explained how the numbers are checked, not what was on screen.
- **Analytics.** 27 active users from Nov 9 to Dec 6, so the counts cannot judge a redesign for months. Design judgment and watching people decide this, not the numbers.

The accuracy work was right and stays. It moved too far forward: it is what a visitor meets first, where a museum puts the story first and the catalogue record behind it.

## The model: one collection, two ways through it

The tree stays the single structure. Rooms are curated, labelled views onto its branches, so nothing is duplicated and nothing breaks.

This returns to the original gallery idea of exhibit rooms, without its flaw. The first rooms were built unconnected, so Tony replaced them with one integrated tree. The tree is right, but a newcomer meets all of it at once. Now each room is a branch of that tree, zoomed in and interpreted.

A museum works the same way: galleries for visitors, a catalogue for anyone who wants everything, both describing one collection.

- **The visitor's path:** entrance, then a hall, then a room. Back to the hall, then another room.
- **The catalogue's path:** the tree, which connects every room and holds everything. One tap from any room.

A room is mostly settings, not new code (written Dec 8, before the three views; the pilot sizes it): which branch, where the view is centred, how far it is zoomed, what is ticked on arrival, and its words. The exhibit rooms that exist today (`?exhibit=earth`) already work this way, so this likely extends what is there.

## The building

Every room is a branch of the one tree (the diagram is in the live copy):

```
                    Entrance: the front page
          /                    |                     \
Solar System hall      Earth System hall          Stars hall
 (rooms live now)   (pictures today, rooms later)  (pictures today, rooms later)
        |
Rooms in the Solar System hall:
  Sun (complete) | Earth (built first) | Jupiter (now) | Every other planet (now, with moons)
        :
The tree: the whole collection, one tap from every room
```

Only the Solar System hall has live rooms today. The Earth System and Stars halls show saved pictures until their rooms are built, and every room sits on the same tree.

## Each hall's floor plan

Each hall opens on one compelling graphic that organises its subject: the tree drawn as a picture, with every feature a door into its room. The lobby is redesigned around these pictures (Tony, Dec 8).

| Hall | Floor plan | What a tap opens |
| --- | --- | --- |
| Solar System | A lineup, not to scale: the Sun at the top, then the planets in order outward, with the asteroid belt, Kuiper belt and Pluto, and a "much farther" edge | That body's room |
| Earth System | The planetary boundaries chart: each boundary a segment | That boundary's room, holding its layers (heatwaves, coral bleaching) |
| Stars | Still open. Today two lists: by distance to 100 light-years, and by brightness to magnitude 9 | To be decided |

What each floor plan must honour:

- **The science stays.** A museum never trades accuracy for a better picture; its catalogue and references stand behind every display. Every claim the picture makes (the order of the planets, which boundary is crossed) comes from the data and its sources, styled, not invented.
- **Not to scale, said on the picture.** The lineup shows order; the rooms show true scale. The label says which is which.
- **Travellers don't sit at one distance.** Comets, spacecraft and interstellar visitors cross the whole system, so they run beside the lineup, not inside one band.
- **The boundary status is dated data.** Which boundaries are crossed comes from a published assessment that is revised. It is cited and dated like any value, and drawn by us from the data rather than copying the published graphic, which carries its own licence.
- **Human cost has its own place.** Layers such as food insecurity are consequences for people, not boundaries. They need a deliberate place in the Earth System hall, under the project's restraint rules for human cost.
- **No Python to arrive.** A floor plan appears without Python: the Solar System lineup as plain page rows, a dot, a name, a line and a chevron each (Tony, Dec 9, as design A3 drew it); the other halls' floor plans as 2D Plotly charts drawn by Plotly alone, as the front page's saved pictures already are. Python loads only when a visitor enters a room.
- **Plotly charts throughout.** The site delivers Plotly charts, not 3D models or photographs (Tony, Dec 8). The lineup is the exception, plain page rows; the boundaries wheel is a polar bar chart, the stars two scatter charts. Each feature's hover is its label and a tap opens its room. The orrery makes them like every other chart, so their sources travel with them.

## A room's three layers

Every hall and room carries the same three layers, read from the top down. The visitor chooses how deep to go.

| Layer | What the visitor meets | Earth room example |
| --- | --- | --- |
| 1. The label | A title, one big idea, a few lines read standing up, and the view that shows what the words say | "Earth, right now" over Earth at a zoom that shows it whole |
| 2. Look closer | The boxes that open on a tap: layers, moons, orbits, each opening with a plain sentence | The crust: "Earth's thin, solid outer skin: the ground we live on, the ocean floors, and everything that has ever lived." |
| 3. How we know | Sources, JPL fetch dates, nightly checks, definitions and precision | Mean against equatorial radius, the IAU convention, the figure to seven places |

Three rules keep the layers honest:

- **One big idea per room.** One sentence the whole room serves, written before any label. Anything that does not serve it waits behind a tap.
- **Short labels.** A label is read standing up: about 50 words at most.
- **Nothing is removed, only moved.** Every figure and source now shown stays, in layer 3. The accuracy promise is kept; it stops being the first thing a newcomer reads.

## A room's three views (ruled Dec 9)

Every room can be seen three ways, and the visitor moves between them. Tony, Dec 9: "I think all three have a role", the beauty and the facts being connected, not distinct.

| View | What it shows | Who it serves | On the canvas |
| --- | --- | --- | --- |
| 1. The world (the opening view) | The body, its moons or layers with names, the room's label | Every visitor; many will stop here, and that is fine | R2 |
| 2. With measurements | The world plus the basic instruments, quieted and named in plain words: a faint grid, one direction arrow, a scale bar, a short key | The curious: the basic facts | R3 |
| 3. All the instruments | Everything the room has: every axis, mark, shell, note and control, all that has been built and documented | Returning and expert visitors | R1, today's room |

- **The views and the layers are two axes, not one** (Fable's review, Dec 9; until then this line said they match). The layers are how deep the words go; the views are which features are drawn. The box a view opens follows the layers; what a view draws is the room's. The accuracy work lives in view 3, complete, and is never removed.
- **View 3 still gets its defects fixed.** Names drawn on top of each other, the header saying "The Solar System" twice, and the unexplained "ticked bodies" note are faults, not instruments, so they are fixed in all three views.
- **One control moves between the views,** in place of R2's single switch. Its words are still to be chosen.
- **The newcomer reviews of Dec 8 and Dec 9** (Claude twice, Gemini once, REVIEW_L578_newcomer_gemini_return_20261209.md) are why: all three readers were lost when a room opened on view 3.
- **The three steps of the control are World, Measured and Everything** for now (a second Gemini review, REVIEW_L578_rooms_gemini_return_20261209.md, read them as a set; "World" reads as poetic). Zoom is by the + and - buttons: Plotly takes no finger zoom (Tony, Dec 9).
- **Everything explains itself through its hover text** (Tony, Dec 9: "The hover text explains the triad, explains the scale."), and says "Tap any mark to learn what it is".
- **The hover text follows the views** (Tony, Dec 9: "the introductory page should have a simple hover. The second page should have a fuller hover to represent what is showing, and then the third page should have a complete hover, the way we wrote it."). World: a simple hover, a plain sentence or two. Measured: a fuller hover that explains what is showing, the measuring marks included. Everything: the complete hover as written today, file names removed, with every source. On a phone there is no hover: a finger's tap opens the marker's text box (L-523, tapping on the phone), so the three depths are three depths of that box. Each hover is written once, as three nested parts, each view showing its part and the parts before it, so the three depths cannot drift apart.

**What each view shows: divided by how we know (ruled Dec 9).** Tony, Dec 9: "Yes, I think that makes sense." The views differ in their features, not only in their instruments:

- **World: what can be seen.** What an eye, a telescope or a spacecraft's camera shows: the body, its rings, its moons, the Sun's direction.
- **Measured: what instruments detect but eyes cannot.** Atmospheres' layers, magnetospheres, radiation belts, with the scale and grid that make the measurements readable.
- **Everything: what is inferred, and all the rest.** Interiors worked out from earthquakes or gravity, every remaining shell, every mark, every full hover.

Each feature carries one tag, seen, measured or inferred, set when its room is completed; the views read the tags. A feature on the border is a judgment for its room, and goes to Tony.

**The Earth room cut three ways (the trial; approved Dec 9, Tony: "Yes.").** Read from data/solar-system/feature_configs.json at website fda2f365, under the names the room serves:

| View | Earth's features |
| --- | --- |
| World (seen) | The globe (the crust's surface, drawn in dots); the Moon and its orbit; the Sun's direction |
| Measured (detected) | Upper Atmosphere (to the thermopause); Exosphere / Geocorona; Magnetopause, Bow Shock, Magnetotail; the Van Allen belts, inner and outer, with the magnetic tilt |
| Everything (inferred, and all) | Inner Core, Outer Core, Lower Mantle, Upper Mantle, the Crust as a layer; the Hill Sphere (worked out from masses, not observed); every mark |

Three borders, the first two ruled with the table:

- **Lower Atmosphere (to the stratopause):** the thin blue edge is seen in photographs from orbit, but its layers are measured. Measured.
- **Low Earth Orbit (inner and outer edge) and the Geostationary Belt:** made by people, not found in nature, so none of the three fits. Measured, because they give the scale a visitor knows (where satellites fly).
- **The World view's frame:** the globe close up (Tony's earlier opening, zoomed out one tick) leaves the Moon off the frame, and a frame holding the Moon shrinks the globe to a dot. The trial is to show which reads better.

Today the room opens on Earth with no shells ticked and the Moon unticked, plus the frame the page always builds (an axis, the Sun's direction, the day-night line): Earth's arrival block in data/objects_config.json at fda2f365, `"drawn": [], "moon": false`. So today's opening is already near a World view, short of the Moon. (A comment in interactive.html still speaks of "eight arrival shells"; the served list overrides it.)

**The Sun line returns, in the pilot** (Tony, Dec 9 evening: "the terminator line is great but unseen in most views and not obvious about what it is. A line is more clear."). This reverses, for the pilot, his ruling of Nov 10 that Earth's fold draws no Sun line ("leave it out"; it stood for a Sun the room could not draw, and the day-night line was to show the Sun's side). The line's machinery is still in the page (INTERACTIVE_AS_BUILT.md, "The Earth room's Sun line": it reaches 1.1 times the farthest shell or orbit drawn, growing and shrinking with the ticks). Under the pilot link only, in all three views; whether it returns for every visitor is decided after the pilot. It also makes true again the day-night line's served words, which name a yellow Sun line.

**Open, for the pilot to answer** (Fable's review, Dec 9). Seen, measured and inferred may be a stand-in: the satellite zones were placed by their use to a newcomer, and the split has little to sort in the Earth System and Stars halls. Fable's alternative: keep the tag on each feature as information, and let the room's big idea choose what each view draws. Earth's draft label ("Tap a layer to look inside") already pulls against the interior sitting in Everything.

**No program file names in anything a visitor reads, in any view** (Tony, Dec 9: "I don't know why we have a file name at all. That doesn't belong even in the so-called expert field."). Read at website fda2f365, two places do it today:

- interactive.html, the frame note: "The renderer rotates every pole into this frame (feature_renderers.js, poleBasis)."
- gallery/earth_geometry.js, the source line of Earth's Sun-direction marker: "propagated to the epoch by the assembler's Kepler solver (render_orbits.py)".

The sources stay; the method is said in plain words or left to the documentation. The build adds a check that fails on a program file name in visitor text, so the rule cannot pass while blind.

## The tree inside a room

Inside a room, the tree shows only that room's branch. This is the change that makes the tree manageable for a newcomer.

- **Scoped.** In the Earth room the menu shows Earth, its layers and the Moon, not the whole collection.
- **The whole orrery, one tap away.** A quiet link at the foot of the menu opens the full tree, unchanged, for returning visitors.
- **Doorways from the structure.** Hall to room, room back to hall, and neighbouring branches as "next room" doors (Earth to Mars), the way one gallery opens into the next.
- **One source for the words.** A room's label belongs to its branch, so the room and the tree show the same words and cannot drift apart.
- **Arrival state.** A room opens with the tree closed, only the room's own bodies ticked, and no status notes (such as "3 ticked bodies are outside this view").

## First-draft labels

Drafts for Tony's pen. Every planet gets a room now (Tony, Dec 8). Each factual sentence is checked against a source before it reaches the page, under the project's provenance rules. A moon count is the moons this site shows, not the planet's total, and the label says so.

**The entrance (front page).** Keep what is there: "An orrery is a model of the solar system that moves. This one shows the Sun, the planets, moons, comets and spacecraft where they are today, from JPL's (NASA) data, updated every night." The cold review said these two sentences made it want to stay.

**The Solar System hall.**

- Title: The solar system today
- Big idea: Everything here is where it really is right now, worked out from NASA's own data.
- Label: "The Sun, the planets and their moons, placed where they are today. Turn it, tap a planet, or step into a room to see one world up close."

**The Earth room.**

- Title: Earth, right now
- Big idea: Our planet as it sits at this moment, turning on a tilted axis.
- Label: "Earth, right now. Our planet as it sits at this moment, turning once a day on a tilted axis. The tilt gives us our seasons. Tap a layer to look inside."

**The Sun room.** Our star, the source of the light and warmth every world here depends on. "The Sun today, with the layers that reach out from it into space. Everything else in this orrery moves around it. Tap a layer to see how far the Sun reaches."

**The Mercury room.** The smallest planet and the closest to the Sun. "Mercury today, on its tight path around the Sun, the quickest of all the planets. It has no moons."

**The Venus room.** Earth's near-twin in size, turning the other way. "Venus today. Close to Earth in size, it spins the opposite way to most planets, and it has no moons."

**The Mars room.** War and its companions. "Mars and its two small moons, Phobos and Deimos: Fear and Panic, the companions of the god of war. Tap a moon to follow its path."

**The Jupiter room.** A solar system in miniature. "Jupiter, the largest planet, with the eight moons shown here. The four large ones, Io, Europa, Ganymede and Callisto, were the first moons ever found around another planet. Tap one to see its world."

**The Saturn room.** The ringed planet. "Saturn, its rings, and the twelve moons shown here, led by Titan, the only moon with a thick atmosphere."

**The Uranus room.** A planet on its side. "Uranus and the seven moons shown here. The planet is tipped over on its side, so its moons' orbits stand nearly upright as it travels around the Sun."

**The Neptune room.** The farthest planet. "Neptune and the six moons shown here. Its largest moon, Triton, goes around backwards, a sign it was probably captured."

**The Pluto room.** A double world. "Pluto and Charon are a double system: they circle a point between them, with four small moons going around both."

## Place on the road

The museum entrance runs beside the road; it does not replace it. The road completes the collection (the folds, then the second pass); this track builds the visitor's way into what is already complete. Both stand on the same tree.

- **A beside item, like the cleanup and document tracks.** It touches only what the road has already built, so it never waits on the road and the road never waits on it (The Braid: the artifact orders the work).
- **Every planet gets its room now (Tony, Dec 8).** The first pass's moon folds already built each planet-and-moons view. A room is that view as its opening, plus its label. Mercury and Venus open on the planet and its orbit, since they have no moons.
- **The second pass deepens rooms; it adds no doors.** The floor plan is whole from the start. Each second-pass fold (rings, belts, features) revises its room's label as it closes.
- **It reopens a closed ruling.** L-517 (the lobby) closed Nov 8 with the one-door ruling. A lobby of floor plans with many doors replaces it, so that ruling is retired or re-made explicitly, not quietly overridden.
- **It answers an open item.** "The front page, and where a visitor goes from it" (Waiting on you, at the next design talk; L-578 (visitors may stop at the opening view)) is settled by this record once ruled.

## The front page (ruled Dec 9)

Tony chose concept A2 on the design canvas "Paloma's Orrery front page ideas" (https://claude.ai/artifact/V15CELWXufQDr3d55kjZ5X), refined it to A3 after a second newcomer review the same day, and approved A3 ("Approved", Dec 9). The lineup is the page, with one clear way in at the top.

- **At the top:** the name with About; the two served lines; "Also here: Earth's changing climate, and our nearest stars."; the line about Paloma (moved up, so the doves make sense from the first screen); "Show me around" as the main button, saying where it goes ("Opens the Solar System with a short guided tour."); then "Everything in the orrery" (the full tree) as a second button, once.
- **The Tutorial switch** shows only for returning visitors, who see "Explore the solar system" in place of the tour, as today. The second review found that on a first visit it made three ways in look like rivals.
- **What to expect inside:** a short card that prepares visitors for the Plotly rooms: each world has its own room; a room is a live 3D chart to turn, zoom and tap; distances are real, so space looks empty; the first room can take 10 to 15 seconds to load (the first review's measurement; the loading screen says about 10).
- **Then the lineup** ("The solar system today", order true, not to scale), Travellers, More to explore (the Earth System and the Stars, with their pictures), the guest book and the footer.
- **Kept from today:** the menu and Share buttons; the About panel; the moon-and-doves wall behind the page, with the see-through cards over it; "today" in every label, to match the served line.
- **Featured leaves the lobby.** Each saved picture moves into its own hall (Tony, Dec 9: "approved as recommended").

## Sequencing (ruled Dec 9)

The full view is the standard; the World and Measured views are written from it, so they wait until a body's full view is complete (Tony, Dec 9). This replaces "First build and how it is tested" below, written before the sequencing.

1. **Now, the lobby build:** front page A3 on the website, its doors opening what exists today (the Sun and Earth rooms; each other planet in its first-pass planet-and-moons view), Featured moved into the halls, and Tony's own visits left out of the analytics. Brief: BRIEF_L578_lobby_build_20261209.md.
2. **The second pass, on the road:** each body's full view completed, with the reviews' faults folded in (overlapping names, the doubled header, "ticked bodies", program file names and their check) and a Sun-direction indicator every planet room keeps at every zoom.
**Changed Dec 9 evening: a pilot first.** Tony, Dec 9: "Before we do the build let's do a pilot of the 3 views using the earth room. Then I can test it at full scale." The three views go into the real Earth room behind a pilot-only link (his choice, "Yes A"), before the lobby build. Then Tony's phone look, then a silent friends' test on Earth's World view, which is the gate before World views reach the other rooms (Fable's review: three of the four readers so far were language models). Brief: BRIEF_L578_earth_views_pilot_20261209.md. The order is now: the pilot; the friends' test; the lobby build with World views for the other rooms; then the second pass, as below.

**Changed Dec 9: World views go ahead.** A World view shows only what is seen, and the first pass already serves that for every planet (the planet and its moons), so World views need not wait for the second pass. Tony, Dec 9: "We basically already have the first view for all the planets ... if we have it properly, delineated, we can proceed with the introductory views." Earth is the trial of all three views, cut as above. Steps 2 and 3 below stand for the Measured and Everything views; the second pass tags each feature seen, measured or inferred as it completes it.

3. **The third pass:** each body's Measured view (its World view having gone ahead, as above), the three-depth hover text, its label and opening angle. Each World view keeps the one reference its big idea needs, the Sun's direction for a planet: Uranus's tilt means something only against the Sun (Tony, Dec 9).

## Open rulings for Tony

- [ ] **Whole branch or a chosen subset?** The tree is arranged by what orbits what. Recommendation: a room shows a chosen subset on arrival (for Earth: Earth, its layers, the Moon), and "Look closer" reveals the rest of its branch.
- [x] **Hall or gallery?** Tony called the Solar System a hall. Ruled Dec 9, with A3's approval: "hall" stays a design word; the page says "More to explore", as today, and introduces rooms once.
- [x] **Which rooms get front-page cards first?** Ruled Dec 8: every planet now, as a planet-and-moons view, with the Sun and Earth.
- [ ] **The header names the room.** Today the Earth room's header reads "The Solar System". Recommendation: the header names the room the visitor is in.
- [ ] **The Earth System hall** (Fable's review, Dec 9). Its floor plan has nine doors and one furnished room: heatwaves and coral bleaching sit behind climate change, and food insecurity sits behind none. The front page files the hall under "Also here". Outside the current slice: recorded, not chased.
- [ ] **Deimos's gloss.** The Mars label and the protocol's storytelling line say "Panic"; Fable notes "dread" or "terror" as the usual gloss. Settled by sourcing at the lobby brief's labels step.
- [ ] **The guide.** "Show me around" is the one set path today. Does it become the hall's tour, walking through the rooms, or stay as it is?

## First build and how it is tested (superseded Dec 9, kept as history)

Do not build from this section. The lineup is plain page rows ("Each hall's floor plan"), not the 2D Plotly chart below, and the order of the work is "Sequencing".


The Earth room goes first, because it is already complete and shows its body at a visible scale.

1. **Survey (Code, read only).** Name each coloured line in the opening views, and find where a room's arrival state, header and tree scope are set.
2. **Earth as the pattern.** Build the Earth room whole first: its label, the opening zoomed out one tick from the crust view, the header naming the room, the tree scoped to Earth's branch with the link to the whole orrery, and the crust box's precision notes moved to "How we know".
3. **Your look, on your phone.** Then the newcomer agent through Earth, cold.
4. **Every other room, by the same pattern, in one build:** the Sun, Mercury, Venus, Mars, Jupiter, Saturn, Uranus, Neptune and the Pluto system, each with its label.
5. **Opening-view fixes the screenshots of Dec 8 show:** names piling up where bodies sit close (only the largest body's name until zoomed in, the Nov 19 talk item); the Sun opening on fewer layers, the rest under "Look closer"; no "ticked bodies are outside this view" notes in an opening view.
6. **The Solar System floor plan:** the lineup as a 2D Plotly chart, each dot a door into its room, on the front page.

**The test.** Send the same newcomer agent through again, cold, with the same instructions as on Dec 8, and compare its report with the first. Then hand the phone to friends and say nothing.

**Out of scope for now.** How Earth is drawn (the dots, a globe with coastlines) waits until the scheme works. The analytics changes (excluding Tony's own visits, `scene_ready`, `tree_open`) go ahead separately.
