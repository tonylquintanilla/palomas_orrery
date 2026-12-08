<!-- Doc-Kind: hand | Coordinating review of the fix to Part 3 of Pluto's fold (L-558) as it stands in Tony's folder, not yet committed, and of the visitor-counting tag pushed Dec 7 (L-578), Dec 8 2026, morning (Claude Fable 5.2): the fix holds; four things for Tony's look or the ledger; one sentence on the room page that the tag made untrue. No code. -->
# Review: the fix to Pluto's Part 3, and the counting tag (L-558, L-578)

Built on orrery 91e6271815919d17d17d3ed6d90410c7b90a4176 at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website b306cfec2c3bdae619558696372c58d72130a652 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live 2026-12-08, 10:05 Chicago. THE FIX IS NOT ON
GITHUB: it was read from Tony's orrery folder, twelve files copied at
about 10:10 Chicago and compared with the commit above. No night has
committed on either repository since the website's of Dec 7, 20:18.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by: the coordinating session of Dec 7 and 8 (zero code), Claude
Fable 5.2. It follows
`documentation/REVIEW_L558_pluto_part3_build_20261207.md`; the fix's own
account is section 6 of `documentation/DESIGN_L558_pluto_fold_20261207.md`.

THE VERDICT. The fix holds as read, and is ready for Tony's look and
push. Nothing below stops it.

## The fix: what was checked, and holds

- ONE RECORD FOR ONE BODY AND CENTRE, by a general rule and not by
  name: `osculating_cache_manager.view_record_centre` gives a view the
  body's own record when the body's default centre
  (`orbit_data_manager.default_elements_centre`, the old rule moved
  into one function, its map unchanged) is already the view's centre.
  Both of `palomas_orrery.py`'s pre-fetches call it, for the Pluto
  system and for Earth and the Moon.
- THE STORE in the folder, 135 records, grouped here by body and
  centre: none stored twice. The nine records of a view's own are
  'Pluto@9', the five '<moon>@999', 'Moon@3', 'Earth@3' and
  'Orcus@20090482'. Charon, Styx, Nix, Kerberos and Hydra are each one
  plain record around '@9', renewed Dec 8, each with its measure kept;
  'Moon' is one record around '@399', renewed, its measure kept.
- THE PLUTO-CENTRED VIEW: the dispatch's Mode 2 restored, drawing from
  the view's '<moon>@999' record; Tony's sentence of Dec 8, 08:52,
  word for word, with one line break; `BINARY_PARAMS` and both
  barycentre marks not back; the period printed from the record around
  '@9' (`PRINT_PERIOD_FROM`, now read ahead of the view's own record).
- THE '@999' RECORDS ARE NOT MEASURED and not watched
  (`orbital_period.printed_elsewhere`, read by
  `once_around.is_moon_record`).
- THE EXPORT in the folder, 149 objects, none added or removed: the
  six once-around figures unchanged, the Moon 27.3 around '@399'.
- THE CHECKS, read, not run: check 11 covers all six in both views as
  the store stands after a renewal, a planted fault for each body;
  check 12 holds the whole store to one record for one body and
  centre.
- THE RECORDS: the ledger in the folder keeps L-578 and its index row,
  with notes of Dec 8 on L-558, L-509 and L-576.

## For Tony's look, and the ledger

1. THE PLUTO-CENTRED VIEW OPENS WIDE, AND WILL CHANGE FROM PLOT TO PLOT.
   From the '@999' records in the folder (Dec 8, 15:19 UTC): JPL's
   orbit of Hydra around Pluto's centre has an eccentricity of 0.64
   and reaches 305,627 km at its far end; Nix's, 0.59 and 195,393 km.
   Hydra's place never passed 67,190 km from Pluto in Tony's plot of
   Dec 8. So the view frames about 367,000 km, and the moons, Pluto and
   its shells sit in the inner fifth. In the store of May 21 the same
   orbit of Hydra had an eccentricity of 0.24: the ellipse swings as
   Charon goes around. This is what the ruling asks for and the
   sentence says; whether such an orbit should set the frame is his to
   see at the look. It joins the one line on the frame (the earlier
   review's point 3).
2. THE DATED PERIAPSIS MARKS in that view stand far from the orbits
   they name: Styx's 11,022 km off, Kerberos's 21,928 (section 6's
   own measure). On his look list already.
3. A PLOT NOW RENEWS THE RECORD THE EXPORT READS. Before the fix a view
   wrote its own copy ('Moon@399') and left the plain record to the
   maintenance run's fetch. Now Tony's plot renews the plain record, so
   the export's fitted period under a moon moves when he plots: the
   Moon's went from 26.9956 days (Nov 20) to 27.6245 (Dec 8) in the
   folder's export, its two-figure text from "27.0" to "28". No box
   prints it where a measure exists, and the Moon's prints 27.3. One
   line for L-558, and for Part 4's brief: the website reads the
   measure, never the fitted figure, for these moons.
4. THE FITTED PERIOD'S SENTENCE DOES NOT HOLD FOR THE MOON. It says
   "only the digits that stay the same over a year are shown", and two
   fetches eighteen days apart print "27.0" and "28". It still prints
   wherever a body has no measure (Earth's dot in the Earth-Moon
   barycentre's view, "28 days", section 6's "seen and left"; Styx's
   "21 days" was the same sentence). A class, for L-536 (a moon's
   yearly change) or L-568 (once around, bodies around the Sun): where
   that sentence still prints, and whether its claim is true there.
5. WHERE WE ARE is at 130 of its 130 lines in the folder. The next
   edit moves a line out first (Document Caps).

## The counting tag (L-578), pushed Dec 7

- READ at website b306cfec: ten lines in the head of
  `interactive.html`, the same tag and property as `index.html`
  (G-X7HYWBWNG8), and one row in `INTERACTIVE_AS_BUILT.md`. L-578 is in
  the ledger and its index at the orrery commit above. The item is
  plain about what it could not verify.
- THE ROOM PAGE NOW SAYS SOMETHING UNTRUE. Its opening gate, lines
  1922 to 1926, reads (its dash written "--" here): "This exhibit uses
  Pyodide -- a Python
  computation engine that runs entirely in your browser via
  WebAssembly. No data leaves your device. First load downloads
  approximately 10 MB." The tag sits in the head, loads before the gate
  is answered, and sends Google a page view. The sentence was written
  about the Python; a visitor reads it about the page. L-578 does not
  name it, and Where We Are still lists "Whether the site counts
  visits, and tells visitors" as a talk not yet had (L-531 (the Earth
  Science room)). FOR TONY'S RULING, his words. One proposal: "The
  orbital calculations run on your device. This site counts page
  visits with Google Analytics. First load downloads approximately 10
  MB."
- THE PAGE WAS CHANGED AND PUSHED WITH NO CHECK RUN. The session had no
  shell, and by the protocol such a session does not build; no website
  night has run since. Ten lines in the head are a small risk, and the
  walks are what would show it. Until a night runs, the website's
  maintenance run from Tony's dashboard is the check.

## Not verified by this review

- No code, test, walk or maintenance run was run: "24 of 24" and "40
  of 40" are the build session's. The plots the session drew were not
  seen; its table of six periods in two views is its own.
- The files were copied from Tony's folder at one moment; anything the
  open session wrote after 10:10 Chicago is not in this review.
- How often a plot renews a record (every plot, or only a stale one)
  was not read.
- The live site was not opened: that the tag is served is not
  confirmed here.

## Owed at the next coordinating write to the ledger

Points 3 and 4 above; the gate's sentence on L-578, with Tony's ruling;
the line owed since Dec 7 that the website's `INTERACTIVE_AS_BUILT.md`
still says "by its far end".

Review written December 8, 2026 with Anthropic's Claude Fable 5.2, a
coordinating session, no code.
