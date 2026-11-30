<!-- Doc-Kind: hand | Gemini's return to the short relay of the design talk on Jupiter's fold (L-558), 2026-11-30, saved verbatim below this header as Tony pasted it. Gemini named no effort tier. -->
# Worksheet: Gemini, L-558 (how well Jupiter's moons are known), 2026-11-30

Return to the short prompt given in chat at 14:12 (the long prompt, documentation/prompts/RELAY_L558_gemini_jupiter_moons_accuracy_20261130.md, did not go out). Pasted by Tony 14:29 Chicago. Every figure below is a LEAD until re-opened at its source.

---

Model & effort level: Gemini (the exact model build and effort-level setting aren't exposed to me in this environment).
Here are the results from standard web search and open-access page reading, without using the live browser.
1. S. Fayolle (2025) TU Delft PhD thesis — Chapter 3, Section 3.4.2, page 75
Status: I could not open the TU Delft repository record ([https://repository.tudelft.nl/record/uuid:667192b7-5555-49df-b2c6-2479942fc5f2](https://repository.tudelft.nl/record/uuid:667192b7-5555-49df-b2c6-2479942fc5f2)) or the 14.8 MB thesis PDF via standard web reading, and web searches for "Fayolle" "jup380" "NOE-5-2023" and "3.4.2" returned no indexed text from page 75.
What I could verify from the open TU Delft Research Portal metadata page is that the dissertation exists: Sam Fayolle (awarded 24 January 2025), Natural satellites ephemerides: The Galilean moons' dynamics in the JUICE-Europa Clipper era, Delft University of Technology, 329 pages, DOI 10.4233/uuid:667192b7-5555-49df-b2c6-2479942fc5f2 (CC BY-NC). Because I couldn't read the PDF itself, I cannot verify the 10–15 km / 40 km jup380 vs. NOE-5-2023 wording or whether Fayolle calls it solution difference rather than absolute accuracy. If you download and upload the PDF here, I can check page 75 word-for-word.
2. arXiv:1104.0042 — Eclipses of J5 Amalthea
Verified from the open full text at arXiv:1104.0042v1 (abstract page):
 * Authors: A. A. Christou, F. Lewis, P. Roche, M. G. Hidas, and T. M. Brown
 * Year: Published in Astronomy & Astrophysics (Vol. 522, id. A6) in 2010 (received 19 April 2010, accepted 24 June 2010; posted to arXiv on 31 March 2011)
 * Ephemeris: JPL Ephemeris JUP230 (citing the legacy JPL Solar System Dynamics page [http://ssd.jpl.nasa.gov/?sat_ephem](http://ssd.jpl.nasa.gov/?sat_ephem))
 * What it measures: Formal 1σ ephemeris uncertainties reported by JPL for JUP230
Verbatim quotes:
 * Section 1 (Introduction) (with Footnote 1: JPL Ephemeris JUP230; [http://ssd.jpl.nasa.gov/?sat_ephem](http://ssd.jpl.nasa.gov/?sat_ephem).):
   > "Consequently the uncertainties in the ephemerides of these moons are large, 0.''1-0.''2 or several hundred km at Jupiter's distance from Earth, compared to a few tens of km for the Galilean satellites"
   > 
 * Section 4 (Model fits) (with Footnote 6: [http://ssd.jpl.nasa.gov/?sat_ephem](http://ssd.jpl.nasa.gov/?sat_ephem)):
   > "Amalthea's 1σ ephemeris uncertainties within JUP230 as reported in the JPL Solar System Dynamics website are 400 km along the direction of motion, 200 km in the radial direction and 100 km in the out-of-orbit plane direction. Io's and Europa's are 5 km in all directions."
   > 
3. Post-2010 open sources on Metis, Adrastea, Amalthea, and Thebe
Formal ephemeris uncertainty in a current ephemeris (NOE-5-2023)
 * Denk et al. (2026), Space Science Reviews 222:27 — "Io and the Minor Jovian Moons – Prospects for JUICE" (published online 5 March 2026; open-access PDF at DLR elib)
   * Ephemeris: IMCCE/Paris Observatory NOE-5-2023
   * Moons covered: All four small inner moons (Metis, Adrastea, Amalthea, Thebe)
   * What it measures: Formal 3-D position uncertainty (1σ and 3σ) from 2000 to 2030 / JUICE arrival (2031)
   * Verbatim quote — Section 3.4.4 ("Astrometry of Inner Moons"), page 46:
     > "Thanks to the New Horizons and Cassini astrometric data, the ephemerides of the inner moons are globally constrained within about 70 km (200 km at a 3σ level) at the time of JUICE arrival."
     > 
   * Verbatim quote — Fig. 19 caption, Section 3.4.4, page 46:
     > "Uncertainty (1−σ) of the 3-D position of the inner Jovian satellites (EME2000 and initial epoch J2000 – 01 Jan 2000 at 12:00 UTC) from year 2000 to 2030. These uncertainties were derived from the last ephemerides kernel NOE-5-2023 provided by IMCCE/Paris Observatory, and derived from ground and space based astrometric data (including New Horizons and Cassini)"
     > 
Post-2010 observation precision and O−C residuals against JPL JUP365 and JUP310
JPL's current Planetary Satellite Ephemerides table confirms that JUP365 (jup365.bsp, R. A. Jacobson 2021, "personal communication to Horizons/NAIF") is the active JPL ephemeris for Metis, Adrastea, Amalthea, and Thebe, though that page does not publish per-moon km uncertainty figures (and the NAIF .cmt file at naif.jpl.nasa.gov could not be opened directly via web reading). The following post-2010 open-access papers report observational precision and/or O−C offsets for Amalthea and Thebe against JUP365 and JUP310:
 * Catani et al. (2023), MNRAS 526(4), 6145 — "The 2021 mutual phenomena involving the Galilean satellites of Jupiter and the inner satellite Thebe" (arXiv:2310.00807v1)
   * Ephemeris: JPL DE440 + JUP365
   * Moon: Thebe (eclipse by Ganymede on 18 July 2021)
   * What it measures: Observation precision (relative-position uncertainty of the light-curve fit); Table 7 also reports O−C offsets against DE440 + JUP365 of ΔX = −9.17 mas and ΔY = +8.28 mas (within 1σ of the observational error).
   * Verbatim quote — Abstract:
     > "The average uncertainty of the relative positions of the Galilean satellites was 5 mas (15 km) and for the inner Thebe satellite 32 mas (96 km)."
     > 
   * Verbatim quote — Section 8.2 ("Eclipse of Thebe"):
     > "It is noteworthy that the errors σX and σY in the topocentric positions were, respectively, 39 mas (∼117 km) and 51 mas (∼153 km)."
     > 
 * Robert, Saquet, Colas, & Arlot (2017), MNRAS 467(1), 694–698 — "CCD astrometric observations of Amalthea and Thebe in the Gaia era" (MNRAS open HTML)
   * Ephemeris: JPL JUP310 (with IMCCE INPOP13c)
   * Moons: Amalthea and Thebe (2015 Pic du Midi CCD astrometry)
   * What it measures: Observation precision (rms O−C scatter, which the authors explicitly note corresponds to their observation accuracy)
   * Verbatim quote — Abstract:
     > "We compared the observed positions of both satellites with the theoretical positions from JPL JUP310 satellite ephemerides and from the IMCCE INPOP13c planetary ephemeris. The values of rms (O−C) in equatorial positions are ±112 mas for the Amalthea observations, or 330 km at Jupiter, and ±90 mas for the Thebe observations, or 270 km at Jupiter."
     > 
   * Verbatim quote — Section 3 ("Positioning Results"):
     > "The key point is that the JUP310/INPOP13c rms (O−C) for all observations of Amalthea is 112.1 and 90.4 mas for Thebe. These average rms (O−C) correspond to our observation accuracies and could be compared to the most precise astrometric observations."
     > 
 * Saquet, Emelyanov, Colas, Arlot, Robert, Christophe, & Dechambre (2016), A&A 591, A42 — "Eclipses of the inner satellites of Jupiter observed in 2015" (arXiv:1605.06935v1)
   * Ephemeris: JPL JUP310 (compared alongside Avdyushev & Ban'shikova 2008)
   * Moons: Thebe and Amalthea (2015 mutual eclipses)
   * What it measures: Both observation precision and O−C residuals against JUP310
   * Verbatim quote — Section 4.2.1 ("Thebe"):
     > "The precision of the astrometric results is about 50 mas along the X-axis and 45 mas along the Y-axis, or 150 km and 135 km at the distance of Jupiter, respectively. We measure a difference of 73 mas with JUP310 (∼220 km) along the X-axis and 120 mas (∼360 km) along the Y-axis."
     > 
   * Verbatim quote — Section 4.2.2 ("Amalthea"):
     > "For the long event 4E5 on 2015 Jan 7, there is a great difference between the theory and our astrometric results. We observe a difference of -95 mas along the apparent trajectory of the satellite. Furthermore, our accuracy is much smaller since we achieved 1 mas."
     > 
No open-access post-2010 paper turned up giving formal km ephemeris uncertainties specifically for JPL JUP365 or a standalone post-2010 Emelyanov formal-uncertainty table covering Metis and Adrastea. If you want to verify Item 1 verbatim, upload Fayolle's TU Delft PDF here and I'll read Chapter 3, Section 3.4.2, page 75 directly.
