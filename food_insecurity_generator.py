"""
food_insecurity_generator.py - IPC acute food-insecurity KMZ layers (a country's three periods, for Google Earth on the web).

Dedicated vector/categorical generator for the Earth System family. Holds no
country's facts: each country has its own module, named beside its scenario in
scenarios_food_insecurity.py (Sudan: scenarios_food_insecurity_sdn.py; South
Sudan: scenarios_food_insecurity_ssd.py), with its periods, transcribed
figures, words and sources. Builds, for one country, ONE KMZ holding the three
periods of its IPC analysis, one folder each, opening on the period its module
names.
Per-area figures for all three periods are read at run time from the IPC
Mapping Tool's Excel export; outlines and the camps' points come from its
GeoJSON (whose features hold the Current period only). The two are joined by
area name, and the run stops, naming the area, if the Excel's Current figures
differ from the GeoJSON's, if an area carries a phase this module does not
know, or if the areas' phases differ from the report's. Every pop-up carries the full phase 1-5
breakdown (so a smaller Catastrophe population never hides behind a
Phase-4 color), the camps (IDP settlements) are drawn as circles in their
phase color, and Phase 5 (Catastrophe) populations as dark red dots (L-069).

Written for Google Earth on the web (L-001, Nov 2026): every style is shared
at Document level, there is no ScreenOverlay (the title and the legend live in
the "i" pin's pop-up), and pop-ups write one <div> per line, with no <table>
and no <br>. The KML is written as text, not through simplekml, which puts
styles inside Folders, where the web loses them.

IPC's two markings beyond a plain phase, "Famine with Reasonable Evidence"
(stripes) and "Areas with inadequate evidence" (gray), are drawn where a
country's data has them (L-070).

Stance (from MANIFEST_food_insecurity_sudan_v2.md): synthesize nothing,
transcribe everything, attribute to IPC, defer causation to the reader.
National totals are TRANSCRIBED from the IPC report, NEVER summed from polygons.

Its page on the website, earth/[scenario id].html, is a guided walk
(L-001, Nov 14, 2026): a short scroll of steps in season order, each a
picture drawn here at every build and a few sentences in IPC's figures and
words, with the page each was read from; Google Earth is the last step's
button, and its line promises only what Google Earth does.

Key functions:
    run() - end-to-end for one scenario id: join Excel + GeoJSON -> build KMZ, the page and its
        pictures (+ optional teaser).
    load_country() - the country's module; every function takes it as `c`.
    walk_pictures() - the walk's pictures; its words are the module's.
    check_web_kmz() - every area drawn, held to IPC's data by name.
    join_ipc_periods() - read both IPC files, join by name, check, stop on a
        difference.
    build_web_kml() - the three period folders, shared styles, "i" pin.
    build_geojson_records() - the GeoJSON's polygons, for the Plotly teaser.

Consumed by: Earth System GUI (registration snippet in the build handoff);
runnable standalone via __main__ (the Run button opens the scenario picker).

Role: devtool
Domain: earth_science

Module updated: November 2026 with Anthropic's Claude Opus 5.5
Module updated: December 2026 with Anthropic's Claude Opus 5.6 (L-001: IPC's
alert of October 12, 2026, in steps 4 and 6 and the footer; step 4 gives the
period's last day, so no word on the page depends on the day it is built)
Module updated: December 29, 2026 with Anthropic's Claude Opus 5.6 (L-001: the
words Tony approved after the back-check against IPC, on the page and in the
map's pop-ups; the Google Earth button carries its own view in its address,
one for a computer and one for a phone)
Module updated: December 30, 2026 with Anthropic's Claude Opus 5.6 (L-070:
South Sudan. Each country's facts and words in a module of its own; the
stripes, the gray and the stop on an unknown phase; the Risk of Famine symbol
lifted clear of the dots; L-615: IPC's license on the page and in the map)
Module updated: December 30, 2026 with Anthropic's Claude Opus 5.6 (L-001,
L-070: what IPC is and what its phases mean for people, on every page; the
map's symbols about half as large, so they do not hide the striped areas)
Module updated: December 31, 2026 with Anthropic's Claude Opus 5.6 (L-001,
L-070: IPC's partners in the words of IPC's page; a footer line can hold more
than one link)
Module updated: December 31, 2026 with Anthropic's Claude Opus 5.6 (L-001,
L-070: the page and the map point to each other; every area's pop-up names its
state, read from IPC's Excel, and the build stops if an area has none; a star
in each state, with its name)
Module updated: December 2026 with Anthropic's Claude Opus 5.6 (L-001, L-070,
part K of the words file: the "i" pop-up is a key and no more, one idea to a
line; each period's findings stay in its folder's pop-up and on the page)
"""
import io
import os
import json
import math
import zipfile
import html

from earth_system_common import ScenarioPicker

DATA_DIR = "data"
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)


# ==========================================================================
#   SOURCED CONSTANTS -- every numeric/quoted claim carries a # Source: within
#   the provenance scanner's 60-line lookback. Transcribe, do not recall.
# ==========================================================================

# --- IPC phase ramp -------------------------------------------------------
# IPC carries no color in the GeoJSON; these RGB values were SAMPLED from the
# report's own "Key for the Map" legend swatches (a true in-document source),
# so they are the colors IPC used in THIS report rather than recalled hex.
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027 (publ. 2026-06-03),
# Source+: page 7 "Key for the Map / IPC Acute Food Insecurity Phase Classification"
# Source+: legend swatches, sampled at 200 dpi (anti-alias +/-2; see build handoff).
PHASE_COLORS_RGB = {
    1: "#D0E7C7",   # Phase 1 - Minimal     (light green)
    2: "#F8E303",   # Phase 2 - Stressed    (yellow)
    3: "#E27826",   # Phase 3 - Crisis      (orange)
    4: "#C52127",   # Phase 4 - Emergency   (red)
    5: "#621012",   # Phase 5 - Famine/Catastrophe (dark red)
}
# Source: same legend, page 7 -- "Areas not analysed" (white) and "Areas with
# Source+: inadequate evidence" (grey) are distinct legend categories, not a phase.
# Source: IPC South Sudan Report, July 2026-July 2027 (publ. 2026-12-21), PDF
# Source+: pages 7 and 9, "Key for the Map": the same five phase colors and the
# Source+: same grey, sampled Dec 30, 2026 (page 9 within 3 of 255); and "Famine
# Source+: with Reasonable Evidence", the Famine color with thin white stripes
# Source+: rising to the right.
NOT_ANALYSED_RGB = "#FFFFFF"        # Abyei PCA in Sudan's export
INADEQUATE_EVIDENCE_RGB = "#BBBCBE"
STRIPE_RGB = "#FFFFFF"

# How an area is mapped, by the id of the style that draws it: "phase1" to
# "phase5", and the three markings that are not a plain phase (L-070).
FAMINE_RE = "famine_re"             # IPC: Famine with Reasonable Evidence
INADEQUATE = "inadequate"           # IPC: Areas with inadequate evidence
NOT_ANALYSED = "not_analysed"
MAPPING_RGB = {FAMINE_RE: PHASE_COLORS_RGB[5],
               INADEQUATE: INADEQUATE_EVIDENCE_RGB,
               NOT_ANALYSED: NOT_ANALYSED_RGB}
MAPPING_RGB.update({"phase%d" % _pv: _rgb
                    for _pv, _rgb in PHASE_COLORS_RGB.items()})
# The stripes: lines cut to each area's outline, all on one grid, so they run
# on from one area into the next as on IPC's map. Drawing choices, no figure.
STRIPE_SPACING = 0.13               # degrees between two stripes
STRIPE_ANGLE = 52.0                 # degrees above the east
STRIPE_WIDTH = 1.4                  # in Google Earth

# Phase labels. Phase 5 is "Catastrophe" at the population level (used in the
# per-area breakdown) and "Famine" only as an area classification (none this round).
# Source: IPC Sudan Special Report page 1 / page 7 phase classification key.
PHASE_LABELS = {
    1: "Minimal",
    2: "Stressed",
    3: "Crisis",
    4: "Emergency",
    5: "Catastrophe",   # area-classification term is "Famine"
}

# Draping / opacity. The temperature family uses ~0x66 (40%) fill for OVERLAY
# circles; this is the PRIMARY data layer, so it reads more opaque. Tunable;
# Mode-5 visual call. (Family reference: earth_system_generator.build_impact_kml.)
POLY_FILL_ALPHA = "CC"   # ~80%
POLY_LINE_ALPHA = "FF"   # opaque hairline borders
LINE_RGB = "#5A5A5A"

# --- Phase 5 (Catastrophe) population dots (L-069) ------------------------
# Graduated proportional symbols: one maroon dot per area carrying a mapped
# Phase 5 (Catastrophe) population, sized by phase5_population (icon area ~
# population via sqrt scaling). The dot is pure IPC passthrough -- it carries
# field values read at runtime; no value is hardcoded or summed. Scale
# endpoints and the icon are Mode-5 visual tunables, NOT data claims.
P5_DOT_RGB = PHASE_COLORS_RGB[5]   # maroon; same source as the legend swatch
# THE SYMBOLS ARE SMALL ON PURPOSE (L-070; Tony, Dec 30, 2026: "the symbols are
# too large for the initial view but okay for the zoomed in view"). A symbol
# keeps its size on the screen at every zoom, so at a phone's opening view the
# larger ones, 0.5 to 1.8, covered IPC's striped Famine areas almost whole.
P5_DOT_MIN_SCALE = 0.3
P5_DOT_MAX_SCALE = 0.9
P5_DOT_ICON = "http://maps.google.com/mapfiles/kml/shapes/placemark_circle.png"

# IPC's rule for the mapped phase, said plainly.
# Source: IPC Sudan Special Report page 7 legend, "Key for the Map": "mapped
# Source+: Phase represents highest severity affecting at least 20% of the population".
TWENTY_PCT_RULE = ("An area takes the color of the worst phase that affects at "
                   "least 20% of its people. Tap or click the area to see how "
                   "many people are in each phase.")
# The first sentence says IPC's legend rule in plain words; the second is OURS
# (Tony, Dec 31, 2026, night). Numeric token (20%):
# Source: IPC Sudan Special Report page 7 legend wording (above).

# C3 -- the closing line, on the page and in the map's "i" pop-up. COMPOSED
# (ours), no numeric token; approved by Tony, Dec 29, 2026 (L-001).
CAUSAL_RESTRAINT = ("The data, the classifications and the causes named here "
                    "are IPC's. We add no conclusion of our own.")

# --- IPC's license (L-001, L-070) -----------------------------------------
# The two lines Tony approved, Dec 30, 2026, 14:51 (part F of the words file).
# Line 1 is the credit IPC asks for, in its own format, the date as day-month-
# year; each country's module holds the day IPC published its analysis.
# Source: IPC, privacy policy, section C, read Dec 30, 2026:
# Source+: https://www.ipcinfo.org/ipcinfo-website/privacy-policy/ ; and IPC's
# Source+: "DataLicensing-CC.pdf", read the same day:
# Source+: https://www.ipcinfo.org/fileadmin/user_upload/ipcinfo/docs/communication_tools/DataLicensing-CC.pdf
LICENSE_NAME = "CC BY-NC-SA 3.0 IGO"
LICENSE_URL = "https://creativecommons.org/licenses/by-nc-sa/3.0/igo/"
IPC_SITE_NAME, IPC_SITE_URL = "www.ipcinfo.org", "https://www.ipcinfo.org/"
LICENSE_LINE = "IPC, License: %s, %s. %s"
LICENSE_OURS_PAGE = ("Paloma's Orrery redrew IPC's maps and added the parts "
                     "named under \"About this map\". This page and its map are shared "
                     "under the same license.")
# A pop-up has no "About this map" and is not a page, so its line differs.
LICENSE_OURS_MAP = ("Paloma's Orrery redrew IPC's maps and added the parts "
                    "named under \"About this map\" on our page at palomasorrery.com. "
                    "This map is shared under the same license.")

# --- What IPC is, and what its phases mean (L-001, L-070) ------------------
# Part G of the words file, numbers 1 and 2, approved by Tony, Dec 30, 2026,
# 21:29, and part H, number 1, Dec 31, 11:07 (the partners in the words of
# IPC's own page): the same on every country's page, so they live here.
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 37: "The IPC is
# Source+: a set of tools and procedures to classify the severity and
# Source+: characteristics of food and nutrition crises based on international
# Source+: standards."; "the IPC protocols, which are developed and implemented
# Source+: worldwide by the IPC Global Partnership". IPC's page at the UN's
# Source+: Humanitarian Data Exchange, https://data.humdata.org/organization/ipc ,
# Source+: opened Dec 30, 2026: "The IPC global partnership is comprised of 19
# Source+: organizations and inter-governmental institutions", each named there.
WHAT_IPC_IS = (
    "IPC is the Integrated Food Security Phase Classification: \"a set of "
    "tools and procedures to classify the severity and characteristics of "
    "food and nutrition crises based on international standards.\" The IPC "
    "Global Partnership, made up of \"19 organizations and inter-governmental "
    "institutions\", develops it.")
# The footers' link to that page: its address, and the link's words.
IPC_PARTNERS_LINK = ("https://data.humdata.org/organization/ipc",
                     "IPC's page at the UN's data exchange")
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 45, "Acute Food
# Source+: Insecurity Phase name and description": Phase 3, "have food
# Source+: consumption gaps that are reflected by high or above-usual acute
# Source+: malnutrition; or are marginally able to meet minimum food needs but
# Source+: only by depleting essential livelihood assets or through crisis-coping
# Source+: strategies."; Phase 4, "have large food consumption gaps that are
# Source+: reflected in very high acute malnutrition and excess mortality; or are
# Source+: able to mitigate large food consumption gaps but only by employing
# Source+: emergency livelihood strategies and asset liquidation"; Phase 5,
# Source+: "Households have an extreme lack of food and/or other basic needs even
# Source+: after full employment of coping strategies."
PHASE_MEANINGS_TITLE = "What the phases mean for people:"
PHASE_MEANINGS = [
    "Phase 3 (Crisis): households \"have food consumption gaps that are "
    "reflected by high or above-usual acute malnutrition\", or meet minimum "
    "food needs \"only by depleting essential livelihood assets or through "
    "crisis-coping strategies.\"",
    "Phase 4 (Emergency): households \"have large food consumption gaps that "
    "are reflected in very high acute malnutrition and excess mortality\", or "
    "reduce those gaps \"only by employing emergency livelihood strategies "
    "and asset liquidation.\"",
    "Phase 5 (Catastrophe): households \"have an extreme lack of food and/or "
    "other basic needs even after full employment of coping strategies.\"",
]

# The "i" pin's label, both countries (Tony, Dec 30, 2026, 14:33: "Yes,
# please."). Google Earth on the web cannot hold a legend; the pin's pop-up
# holds the key, and on a phone a longer label ran off the screen.
INFO_PIN_LABEL = "Tap for the color key"

# --- The page and the map point to each other (L-001, L-070) ---------------
# Part I of the words file, approved by Tony, Dec 31, 2026, 20:18: the same for
# every country, so they live here. COMPOSED, no numeric token. The page's
# paragraph names the Google Earth map in full, since the page's own pictures
# are maps too (Tony, Dec 31, 2026, night).
# The link in the pop-up opens on Tony's phone and in his computer's browser
# (his test on South Sudan's map, Dec 31, 2026).
PAGE_AND_MAP = ("This page explains IPC's findings, in IPC's words where we "
                "can. The Google Earth map you can access below gives IPC's "
                "figures for each area: tap or click an area to see how many "
                "of its people are in each phase.")
SITE_NAME = "palomasorrery.com"
OUR_PAGE_LINE = "For what these figures mean, see our page: "
STATE_LABEL = "State:"
# A star in each state, so a visitor can find Darfur (L-001; Tony, Dec 31, 2026,
# night: names written across the map would crowd the small states; "maybe a
# star?"). Its pop-up is the state's name and STATE_LINES, and no figure:
# WARNING, IPC's file has a total for each state, and a total would mislead. In
# Sudan's two later periods it counts a state's whole population and nobody in
# Phase 3 or above where IPC analysed none of its areas (Khartoum: 5,410,683
# people, 0); four states have two rows; West Kordofan's total holds Abyei.
# Source: the IPC Mapping Tool's Excel exports named in the countries' modules,
# Source+: sheet "Population Table", the state rows: none has a phase.
STATE_FOLDER = "States"
STATE_LINES = ("State", "IPC gives phases to areas, not to whole states. Tap "
               "or click an area to see how many of its people are in each "
               "phase.")

# --- The color key's lines, the same for every country ---------------------
# Each is (what it is about, the words). COMPOSED, no numeric token; the style
# is Tony's choice, Dec 31, 2026, night (part K of the words file).
KEY_DOT = ("Dark red dot", "people in Phase 5 (Catastrophe). A bigger dot means "
           "more people.")
# Source: IPC's own designation, as FAMINE_RISK_WORDS below carries it.
# It credits IPC as the symbol's source (Tony's ruling, Nov 13, 2026, 20:49).
KEY_TRIANGLE = ("Dark red triangle with a white X", "IPC's symbol for an area "
                "at Risk of Famine, in what IPC calls a \"reasonable worst-case "
                "scenario.\"")
KEY_STAR = ("Dark star", "a state. Tap or click it for the name.")
KEY_WHOSE = ("IPC's", "the data, the phases and the causes. We add no "
             "conclusion of our own.")

# Provenance / attribution lines.
# Source: data is the IPC Mapping Tool no-key GeoJSON download.
PROVENANCE_DATA = "IPC, IPC Mapping Tool"
# IPC's words for the designation, carried as written in both countries' reports
# (each country's module has the page beside its list).
FAMINE_RISK_WORDS = "Risk of Famine (reasonable worst-case scenario)"


# ==========================================================================
#   THE COUNTRIES (L-070, Dec 30, 2026): each a module of its own
# ==========================================================================

# What a country's module must have. load_country() stops on a missing one.
COUNTRY_NAMES = (
    "SCENARIO_ID COUNTRY GEOJSON EXCEL IPC_PERIODS OPEN_PERIOD FOLDER_ORDER "
    "PAGE_PERIOD FAMINE_RISK_REPORT_TO_DATA FAMINE_RISK_BY_PERIOD "
    "FAMINE_RISK_COUNTS MAPPED_NAMES MAPPED_COUNTS LICENSE_DATE CITATION DRIVERS DRIVER_NOTES MAP_DOCUMENT_NAME "
    "MAP_TITLE INFO_LAT INFO_LON IDP_FOLDER IDP_POPUP_LINE "
    "KEY_CIRCLE KEY_EXTRA_ROWS KEY_EXTRA_LINES NOT_ANALYSED_LINE MAP_NOTES area_notes "
    "famine_risk_lines period_lines GE_PROJECT_URL GE_VIEW_COMPUTER "
    "GE_VIEW_PHONE GE_VIEW_DATA IPC_MAP_URL RELATION_NOT_SHOWN PAGE_NOTES "
    "PAGE_TITLE "
    "PAGE_SUB IPC_PAGE_WORDS IPC_MAP_WORDS SOURCE_LINKS TEASER PICTURES "
    "SYMBOL_LIFT SYMBOL_X_LIFT WHOLE_SYMBOL_LIFT WHOLE_SYMBOL_X_LIFT "
    "PICTURE_LINE POINT_AT_CENTRE CUT_OUT NO_STATE_LINE CLOSE_UP_PAD in_close_up picture_labels "
    "walk_steps").split()


def load_country(scenario_id):
    """The module holding one country's facts and words, named beside its
    scenario in scenarios_food_insecurity.py. Every function below that needs
    a country takes it as `c`; nothing is set on this module at run time."""
    import importlib
    from scenarios_food_insecurity import SCENARIOS
    named = [s["module"] for s in SCENARIOS if s["scenario_id"] == scenario_id]
    if len(named) != 1:
        raise ValueError("scenario %r is named %d times in "
                         "scenarios_food_insecurity.py" % (scenario_id,
                                                           len(named)))
    c = importlib.import_module(named[0])
    missing = [n for n in COUNTRY_NAMES if not hasattr(c, n)]
    if missing:
        raise ValueError("%s has no %s" % (named[0], ", ".join(missing)))
    if c.SCENARIO_ID != scenario_id:
        raise ValueError("%s is %s, not %s" % (named[0], c.SCENARIO_ID,
                                               scenario_id))
    return c


def period_end_words(periods, code):
    """A period's last day as a visitor reads it: "January 31, 2027"."""
    import datetime
    end = datetime.date.fromisoformat(
        [p[4] for p in periods if p[0] == code][0])
    return "%s %d, %d" % (end.strftime("%B"), end.day, end.year)


def no_area_mapped_famine(joined, code):
    return not any(a["periods"][code]["phase_value"] == 5
                   for a in joined["areas"].values())


# ==========================================================================
#   COLOR HELPERS
# ==========================================================================

def rgb_to_kml(rgb_hex, alpha_hex):
    """Convert #RRGGBB + alpha byte to KML aabbggrr (alpha, blue, green, red)."""
    rgb_hex = rgb_hex.lstrip("#")
    r, g, b = rgb_hex[0:2], rgb_hex[2:4], rgb_hex[4:6]
    return (alpha_hex + b + g + r).lower()


# ==========================================================================
#   GEOJSON PARSING (transcribe per-area fields; compute nothing national)
# ==========================================================================

def _pct(frac):
    """IPC percentages are 0-1 fractions; render as a rounded percent string."""
    if frac is None:
        return "-"
    return "%.1f" % (float(frac) * 100.0)


def _intpop(v):
    if v is None:
        return "-"
    try:
        return "{:,}".format(int(round(float(v))))
    except (ValueError, TypeError):
        return str(v)


def build_geojson_records(geojson_path):
    """Parse the IPC GeoJSON into per-area records (polygons only).

    Returns (records, meta). Point features (call-out overlays) are skipped
    this cut. Nothing national is summed here -- headline figures are
    transcribed constants, not derived from these records.
    """
    with open(geojson_path, "r", encoding="utf-8") as f:
        gj = json.load(f)

    records = []
    meta = {}
    for feat in gj.get("features", []):
        geom = feat.get("geometry") or {}
        gtype = geom.get("type")
        if gtype not in ("Polygon", "MultiPolygon"):
            continue  # skip the 39 call-out points (deferred)
        p = feat.get("properties", {})
        if not meta:
            meta = {
                "analysis_name": p.get("analysis_name", ""),
                "from_date": p.get("from_date", ""),
                "thru_date": p.get("thru_date", ""),
                "country": p.get("country", ""),
                "export_timestamp": p.get("export_timestamp", ""),
            }
        records.append({
            "area_name": p.get("area_name") or p.get("name") or "(unnamed)",
            # 0, "P0" or missing is not analysed, never "Phase 0".
            "phase_value": (p.get("overall_phase_value")
                            if p.get("overall_phase_value") in (1, 2, 3, 4, 5)
                            else None),
            "phase_label": p.get("overall_phase_label"),
            "population": p.get("population", p.get("estimated_population")),
            "phase_pop": {i: p.get("phase%d_population" % i) for i in range(1, 6)},
            "phase_pct": {i: p.get("phase%d_percentage" % i) for i in range(1, 6)},
            "p3plus_pop": p.get("phase3_plus_population"),
            "p3plus_pct": p.get("phase3_plus_percentage"),
            "confidence_level": p.get("confidence_level"),
            "hfa_value": p.get("hfa_value"),
            "risk_of_famine": p.get("risk_of_famine"),
            "geometry": geom,
        })
    return records, meta


# ==========================================================================
#   IPC EXCEL READER AND THE JOIN (L-001, Nov 2026; all three periods)
# ==========================================================================
# The IPC Mapping Tool's GeoJSON download gives the Current (February-May
# 2026) features whatever period is selected; only its header's "active"
# flag changes. The Excel export of the same analysis holds all three
# periods, area by area. So the per-area figures for every period are read
# from the Excel at run time, and the GeoJSON supplies only the outlines
# (polygons) and the camps' points. Nothing is typed in; nothing is summed.

def _excel_int(v):
    """An Excel population cell -> int. Some Est Pop cells are text."""
    if v is None or v == "":
        return None
    return int(round(float(str(v).replace(",", "").strip())))


def _excel_float(v):
    if v is None or v == "":
        return None
    return float(v)


def read_mapping(code, name):
    """IPC's phase code for one area -> how it is mapped (a style id above).
    "P0", 0 and a missing code are all 'not analysed', never 'Phase 0'. A
    code this reader does not know STOPS the build, naming the area: read as
    'not analysed', Famine would be drawn white (L-070)."""
    s = "" if code is None else " ".join(str(code).split())
    if s in ("", "0", "P0"):
        return NOT_ANALYSED
    if s in ("P1", "P2", "P3", "P4", "P5"):
        return "phase" + s[1]
    # Source: the IPC Mapping Tool's Excel export for South Sudan, 2026-12-30,
    # Source+: sheet "Population Table", the Phase columns: these two, as written.
    if s == "P5 - Famine (with reasonable evidence)":
        return FAMINE_RE
    if s == "Inadequate evidence":
        return INADEQUATE
    raise ValueError("IPC Excel: %s has a phase this reader does not know: %r"
                     % (name, code))


def mapping_phase(mapping):
    """The area's phase, 1-5, or None where IPC gives it none."""
    if mapping == FAMINE_RE:
        return 5
    return int(mapping[5:]) if mapping.startswith("phase") else None


def mapped_words(mapping):
    """The mapped phase as a pop-up says it."""
    if mapping == NOT_ANALYSED:
        return "Not analyzed"
    if mapping == INADEQUATE:
        return "Inadequate evidence"
    if mapping == FAMINE_RE:
        return "Phase 5 (Famine with Reasonable Evidence)"
    pv = mapping_phase(mapping)
    return "Phase %d (%s)" % (pv, "Famine" if pv == 5 else PHASE_LABELS[pv])


def read_ipc_excel(c, xlsx_path=None):
    """Read the IPC Excel export's "Population Table" sheet.

    Returns (areas, meta). areas maps the area name (the Excel's leading
    spaces stripped, the inner spelling kept, e.g. "Um Durein  IDPs") to
    {period_code: record} for the three periods in IPC_PERIODS. Rows
    indented by two spaces are areas; unindented rows are state totals and
    "ANALYSIS TOTALS", which are not read (they are not shown on the layer).
    meta carries the export date from the "Analysis Overview" sheet.
    """
    import openpyxl
    xlsx_path = xlsx_path or c.EXCEL
    wb = openpyxl.load_workbook(xlsx_path, read_only=True, data_only=True)
    ws = wb["Population Table"]
    rows = list(ws.iter_rows(values_only=True))
    header = [str(h) if h is not None else "" for h in rows[0]]
    col = {h: i for i, h in enumerate(header)}

    def cell(row, prefix, field):
        key = "%s - %s" % (prefix, field)
        if key not in col:
            raise ValueError("IPC Excel: column %r not found in %s"
                             % (key, xlsx_path))
        return row[col[key]]

    areas = {}
    state_of = {}     # area name -> the state row it sits under
    state = None
    for row in rows[1:]:
        raw = row[0]
        if not isinstance(raw, str) or not raw.startswith("  "):
            # state totals, ANALYSIS TOTALS, blank rows: not read as areas,
            # but a state row names the state of the areas under it. A group
            # row with no name leaves its areas with no state, never with the
            # state before it: join_ipc_periods() then stops, naming them.
            state = raw.strip() if isinstance(raw, str) else ""
            if state == "ANALYSIS TOTALS":
                state = ""
            continue
        name = raw.lstrip(" ")
        if name in areas:
            raise ValueError("IPC Excel: area %r appears twice" % name)
        state_of[name] = state
        per = {}
        for code, prefix, _label, *_dates in c.IPC_PERIODS:
            phase_code = cell(row, prefix, "Phase")
            mapping = read_mapping(phase_code, "%s, %s" % (name, prefix))
            per[code] = {
                "phase_code": phase_code,
                "mapping": mapping,
                "phase_value": mapping_phase(mapping),
                "population": _excel_int(cell(row, prefix, "Est Pop")),
                "phase_pop": {i: _excel_int(cell(row, prefix, "Phase %d" % i))
                              for i in range(1, 6)},
                "phase_pct": {i: _excel_float(cell(row, prefix, "Phase %d %%" % i))
                              for i in range(1, 6)},
                "p3plus_pop": _excel_int(cell(row, prefix, "Phase 3+")),
                "p3plus_pct": _excel_float(cell(row, prefix, "Phase 3+ %")),
                "from_date": str(cell(row, prefix, "From Date") or "")[:10],
                "thru_date": str(cell(row, prefix, "Thru Date") or "")[:10],
            }
        areas[name] = per

    meta = {"state_of": state_of}
    if "Analysis Overview" in wb.sheetnames:
        for r in wb["Analysis Overview"].iter_rows(values_only=True):
            if r and r[0] == "Export Date":
                meta["export_date"] = str(r[1])[:10]
            elif r and r[0] == "Analysis Title":
                meta["analysis_name"] = str(r[1])
    wb.close()
    return areas, meta


def read_geojson_features(c, geojson_path=None):
    """The GeoJSON's features grouped by area name: polygon outlines and
    points. Two identical points for one camp (IPC repeats some) count once.

    Returns (by_name, meta): by_name[name] = {"polygons": [feature...],
    "points": [feature...]}.
    """
    geojson_path = geojson_path or c.GEOJSON
    with open(geojson_path, "r", encoding="utf-8") as f:
        gj = json.load(f)
    by_name = {}
    seen_points = set()
    meta = {}
    for feat in gj.get("features", []):
        p = feat.get("properties", {})
        geom = feat.get("geometry") or {}
        name = p.get("area_name") or p.get("name") or "(unnamed)"
        if not meta:
            meta = {
                "analysis_name": p.get("analysis_name", ""),
                "export_timestamp": p.get("export_timestamp", ""),
            }
        slot = by_name.setdefault(name, {"polygons": [], "points": []})
        if geom.get("type") in ("Polygon", "MultiPolygon"):
            slot["polygons"].append(feat)
        elif geom.get("type") == "Point":
            key = (name, tuple(geom.get("coordinates", [])))
            if key in seen_points:
                continue
            seen_points.add(key)
            slot["points"].append(feat)
    return by_name, meta


# Current columns of the Excel that must equal the GeoJSON, field by field.
_CURRENT_CHECK_FIELDS = (
    ["population", "p3plus_pop"]
    + ["phase%d_population" % i for i in range(1, 6)]
)


def _geojson_current_value(props, field):
    if field == "population":
        return props.get("population", props.get("estimated_population"))
    if field == "p3plus_pop":
        return props.get("phase3_plus_population")
    return props.get(field)


def _excel_current_value(rec, field):
    if field == "population":
        return rec["population"]
    if field == "p3plus_pop":
        return rec["p3plus_pop"]
    i = int(field[5])
    return rec["phase_pop"][i]


def join_ipc_periods(c, xlsx_path=None, geojson_path=None):
    """Join the Excel's three periods to the GeoJSON's outlines by area name.

    Stops (ValueError, the areas named) when:
      - a name is in one file and not the other;
      - any Current figure in the Excel differs from the GeoJSON's (every
        feature of the area is checked, the camps' points included), or
        the mapped phase differs;
      - a famine-risk name in FAMINE_RISK_REPORT_TO_DATA does not resolve
        to exactly one area;
      - an area has no state in the Excel, other than those the country's
        NO_STATE_LINE names.

    Returns a dict:
      areas      name -> {"periods": {code: rec}, "polygons": [...],
                          "points": [...], "kind": "polygon"|"camp"}
      analysed   code -> sorted names IPC analysed in that period
      camps      sorted names drawn only as points (no polygon)
      famine     code -> sorted data names at risk of Famine
      meta       export date, analysis name
    """
    xl, xl_meta = read_ipc_excel(c, xlsx_path)
    gj, gj_meta = read_geojson_features(c, geojson_path)

    only_xl = sorted(set(xl) - set(gj))
    only_gj = sorted(set(gj) - set(xl))
    if only_xl or only_gj:
        raise ValueError("IPC join: names do not match. Only in the Excel: %s. "
                         "Only in the GeoJSON: %s." % (only_xl, only_gj))

    differences = []
    for name in sorted(xl):
        cur = xl[name]["current"]
        for feat in gj[name]["polygons"] + gj[name]["points"]:
            props = feat.get("properties", {})
            for field in _CURRENT_CHECK_FIELDS:
                a = _excel_current_value(cur, field)
                b = _geojson_current_value(props, field)
                b = None if b is None else int(round(float(b)))
                # Not-analysed: the Excel may leave a cell empty where the
                # GeoJSON writes 0 (Abyei PCA); both mean no people counted.
                if (a or 0) != (b or 0):
                    differences.append("%s: %s Excel %s, GeoJSON %s"
                                       % (name, field, a, b))
            gv = props.get("overall_phase_value")
            gv = gv if gv in (1, 2, 3, 4, 5) else None
            if gv != cur["phase_value"]:
                differences.append("%s: phase Excel %s, GeoJSON %s"
                                   % (name, cur["phase_code"],
                                      props.get("overall_phase_label")))
    if differences:
        raise ValueError("IPC join: the Excel's Current figures differ from "
                         "the GeoJSON in %d place(s):\n  %s"
                         % (len(differences), "\n  ".join(differences)))

    # Each period's dates in the Excel must be IPC's dates for that period.
    wrong_dates = []
    for name in sorted(xl):
        for code, _prefix, _label, from_d, thru_d in c.IPC_PERIODS:
            rec = xl[name][code]
            if (rec["from_date"], rec["thru_date"]) != (from_d, thru_d):
                wrong_dates.append("%s %s: %s to %s" % (
                    name, code, rec["from_date"], rec["thru_date"]))
    if wrong_dates:
        raise ValueError("IPC join: period dates differ from IPC_PERIODS: %s"
                         % "; ".join(wrong_dates))

    areas = {}
    for name in sorted(xl):
        kind = "polygon" if gj[name]["polygons"] else "camp"
        areas[name] = {"periods": xl[name],
                       "polygons": gj[name]["polygons"],
                       "points": gj[name]["points"],
                       "kind": kind,
                       "at_centre": c.POINT_AT_CENTRE,
                       "state": xl_meta["state_of"].get(name)}

    # Every pop-up names its area's state (L-001, L-070).
    unknown = sorted(set(c.NO_STATE_LINE) - set(areas))
    if unknown:
        raise ValueError("IPC join: NO_STATE_LINE names what IPC's file does "
                         "not have: %s" % "; ".join(unknown))
    stateless = [n for n in sorted(areas)
                 if not areas[n]["state"] and n not in c.NO_STATE_LINE]
    if stateless:
        raise ValueError("IPC join: %d area(s) with no state in the Excel: %s"
                         % (len(stateless), "; ".join(stateless)))

    for around, inside in c.CUT_OUT.items():
        geoms = [areas[n]["polygons"][0]["geometry"] for n in (around, inside)]
        areas[around]["polygons"] = [dict(
            areas[around]["polygons"][0],
            geometry={"type": "Polygon",
                      "coordinates": [cut_along_shared_border(
                          geoms[0]["coordinates"][0],
                          geoms[1]["coordinates"][0])]})]

    analysed = {code: sorted(n for n in areas
                             if areas[n]["periods"][code]["mapping"]
                             != NOT_ANALYSED)
                for code, *_rest in c.IPC_PERIODS}
    camps = sorted(n for n in areas if areas[n]["kind"] == "camp")

    famine = {}
    bad = []
    for code, report_names in c.FAMINE_RISK_BY_PERIOD.items():
        resolved = []
        for rn in report_names:
            dn = c.FAMINE_RISK_REPORT_TO_DATA.get(rn)
            hits = [n for n in areas if n == dn]
            if len(hits) != 1:
                bad.append("%s -> %r (%d matches)" % (rn, dn, len(hits)))
            elif not areas[hits[0]]["periods"][code]["phase_value"]:
                bad.append("%s -> %r is not analysed in %s" % (rn, dn, code))
            else:
                resolved.append(hits[0])
        if len(resolved) != c.FAMINE_RISK_COUNTS[code]:
            bad.append("%s: %d areas resolved, the report counts %d"
                       % (code, len(resolved), c.FAMINE_RISK_COUNTS[code]))
        famine[code] = sorted(resolved)
    if bad:
        raise ValueError("IPC join: famine-risk names that do not resolve to "
                         "exactly one area: %s" % "; ".join(bad))

    # How many areas the report puts in each phase, and by name the markings
    # that are not a plain phase, where the country's module transcribes them.
    wrong = []
    for code, *_rest in c.IPC_PERIODS:
        got = {}
        for n in areas:
            got.setdefault(areas[n]["periods"][code]["mapping"], []).append(n)
        for mapping, names in c.MAPPED_NAMES.get(code, {}).items():
            have = got.get(mapping, [])
            for n in sorted(set(names) - set(have)):
                wrong.append("%s %s: the report has it %s, the map has it %s"
                             % (code, n, mapping,
                                areas[n]["periods"][code]["mapping"]
                                if n in areas else "nowhere"))
            for n in sorted(set(have) - set(names)):
                wrong.append("%s %s: mapped %s, which the report does not say"
                             % (code, n, mapping))
        want = c.MAPPED_COUNTS.get(code)
        have = {m: len(v) for m, v in got.items()}
        if want and want != have:
            wrong.append("%s: areas by phase %s, the report's are %s"
                         % (code, have, want))
    if wrong:
        raise ValueError("IPC join: the map differs from the report:\n  %s"
                         % "\n  ".join(wrong))

    meta = {"export_date": xl_meta.get("export_date")
            or (gj_meta.get("export_timestamp") or "")[:10],
            "analysis_name": gj_meta.get("analysis_name")
            or xl_meta.get("analysis_name", "")}
    return {"areas": areas, "analysed": analysed, "camps": camps,
            "famine": famine, "meta": meta}


def _rings_from_polygon(coords):
    """GeoJSON Polygon coords -> (outer, [holes]) as (lon,lat) tuples."""
    outer = [(pt[0], pt[1]) for pt in coords[0]]
    holes = [[(pt[0], pt[1]) for pt in ring] for ring in coords[1:]]
    return outer, holes


def _representative_point(geom):
    """Interior-ish point for a dot: centroid of the largest outer ring's
    vertices. Placement only -- not a claim about the area."""
    if geom["type"] == "Polygon":
        ring = geom["coordinates"][0]
    else:  # MultiPolygon -> largest outer ring by vertex count
        ring = max((poly[0] for poly in geom["coordinates"]), key=len)
    xs = [pt[0] for pt in ring]
    ys = [pt[1] for pt in ring]
    return sum(xs) / len(xs), sum(ys) / len(ys)


def cut_along_shared_border(outer, inner):
    """`outer` without `inner`, for an area IPC's file draws whole on top of
    its neighbour: the two outlines share one run of the same points, and the
    result follows `inner` the other way round there. Every point is IPC's.
    Raises where there is no such run."""
    ring = [tuple(p[:2]) for p in outer[:-1]]
    cut = [tuple(p[:2]) for p in inner[:-1]]
    shared = [i for i, p in enumerate(cut) if p in ring]
    first, last = (shared[0], shared[-1]) if shared else (0, 0)
    a, b = ((ring.index(cut[first]), ring.index(cut[last])) if shared
            else (0, 0))
    if (len(shared) < 2 or cut[first:last + 1] != ring[a:b + 1]
            or len(shared) != last - first + 1):
        raise ValueError("two outlines share no single run of points; the "
                         "one cannot be cut out of the other")
    other_way = (cut[last:] + cut[:first + 1])[::-1]
    new = ring[:a] + other_way + ring[b + 1:]
    return [list(p) for p in new + new[:1]]


def _centre_point(area):
    """The middle of an area's largest outline: its centre of area, or, where
    that falls outside a bent outline, the middle of the widest stretch of the
    outline at the same latitude. Placement only."""
    ring = max(outer_rings(area), key=lambda r: abs(ring_area_centroid(r)[0]))
    _a, (x, y) = ring_area_centroid(ring)
    cuts = sorted(x0 + (y - y0) * (x1 - x0) / (y1 - y0)
                  for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1])
                  if (y0 <= y) != (y1 <= y))
    spans = list(zip(cuts[::2], cuts[1::2]))
    if any(a < x < b for a, b in spans):
        return x, y
    a, b = max(spans, key=lambda s: s[1] - s[0])
    return (a + b) / 2.0, y


def dot_point(area):
    """Where an area's dot, symbol and name stand: placement only."""
    if area["kind"] == "polygon":
        if area["at_centre"]:
            return _centre_point(area)
        return _representative_point(area["polygons"][0]["geometry"])
    return tuple(area["points"][0]["geometry"]["coordinates"][:2])


def stripe_segments(area):
    """The stripes over one area: straight lines on one grid, cut to its
    outline and its holes (even-odd rule). [((lon, lat), (lon, lat)), ...]"""
    ca = math.cos(math.radians(STRIPE_ANGLE))
    sa = math.sin(math.radians(STRIPE_ANGLE))
    out = []
    for feat in area["polygons"]:
        g = feat["geometry"]
        polys = ([g["coordinates"]] if g["type"] == "Polygon"
                 else g["coordinates"])
        for poly in polys:
            # turned so that a stripe is a line of constant v
            rings = [[(p[0] * ca + p[1] * sa, p[1] * ca - p[0] * sa)
                      for p in ring] for ring in poly]
            vs = [v for _u, v in rings[0]]
            for k in range(int(math.ceil(min(vs) / STRIPE_SPACING)),
                           int(math.floor(max(vs) / STRIPE_SPACING)) + 1):
                v = k * STRIPE_SPACING
                cuts = []
                for ring in rings:
                    for (u0, v0), (u1, v1) in zip(ring, ring[1:] + ring[:1]):
                        if (v0 <= v) != (v1 <= v):
                            cuts.append(u0 + (v - v0) * (u1 - u0) / (v1 - v0))
                cuts.sort()
                for a, b in zip(cuts[::2], cuts[1::2]):
                    out.append(tuple(
                        (round(u * ca - v * sa, 6), round(u * sa + v * ca, 6))
                        for u in (a, b)))
    return out


# ==========================================================================
#   THE WEB FILE (L-001, Nov 2026): one KMZ, three periods, for Google Earth
#   on the web
# ==========================================================================
# Written as KML text here, not through simplekml: simplekml writes a
# feature's style inside the Folder that holds the feature, and Google Earth
# on the web loses every style referenced from inside a Folder (every area
# plain yellow; tested 2026-11-13). The rules this builder keeps, each from
# that test:
#   - every style is a shared Style at Document level, referenced by id;
#   - no ScreenOverlay (unsupported on the web): the title and the legend
#     live in the "i" pin's pop-up, as lines;
#   - pop-ups write one <div> per line and <b> for labels; no <table>, no
#     <br> (the web strips <br> and turns <table> into "TABLE SECTION").
# Every figure in a pop-up is read from the IPC Excel at run time; national
# figures are the transcribed constants above; nothing is summed.

CAMP_ICON = P5_DOT_ICON      # a plain circle, tinted by phase
CAMP_SCALE = 0.45            # Mode-5 visual tunable, not a data claim
P5_DOT_CLASSES = 8           # shared dot sizes; Mode-5 visual tunable
INFO_ICON = "http://maps.google.com/mapfiles/kml/shapes/info-i.png"

# --- IPC's Risk of Famine symbol (Tony's ruling, Nov 13, 2026, 19:31) -----
# Drawn at each at-risk area, in its period, as well as the pop-up line.
# The shape and colour are IPC's: a dark red triangle with a white X.
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 21, "Key for
# Source+: the Map": the "Risk of Famine" symbol; its fill sampled at 400 dpi
# Source+: as RGB (96, 13, 15) (anti-alias +/-6), the same way PHASE_COLORS_RGB was.
FAMINE_SYMBOL_RGB = (96, 13, 15)
FAMINE_SYMBOL_WORDS = "a small dark red triangle with a white X"
FAMINE_ICON_FILE = "famine_risk.png"   # packed inside the KMZ
# THE SYMBOL STANDS CLEAR OF OUR DOTS (L-001; Tony, Dec 30, 2026: "yes"). In
# the phone's Google Earth app our dark red dot covered most of IPC's X: the
# app does not follow a <hotSpot> as a browser does. So the symbol has no
# <hotSpot>, symbol and dot are placed by the same rule, and the lift is drawn
# into the picture: a square, transparent canvas with the triangle in its
# upper part, its base above the largest dot's top. Canvas and scale grow
# together, so the triangle keeps its size. Tried on South Sudan's map: on
# Tony's phone and in his browser each symbol stands whole and clear of the
# dots, and symbol and dot each open their own pop-up (Dec 30, 2026).
FAMINE_TRIANGLE_SCALE = 0.6            # the triangle's size; a visual tunable
FAMINE_ICON_SCALE = 1.745              # the whole canvas, in proportion
# The circle in P5_DOT_ICON is 16 of the icon's 32 pixels across (measured
# Dec 30, 2026), so a dot's top stands this far above its point.
P5_DOT_TOP = 0.5 * 0.5 * P5_DOT_MAX_SCALE


def famine_risk_icon_png(size=64):
    """IPC's Risk of Famine symbol as PNG bytes, in the upper part of a
    transparent canvas: the triangle `size` pixels across, drawn 4x and
    scaled down for smooth edges. Pure drawing; it carries no figure."""
    from PIL import Image, ImageDraw
    big = size * 4
    canvas = int(round(size * FAMINE_ICON_SCALE / FAMINE_TRIANGLE_SCALE))
    pad = big * 0.06
    base = FAMINE_ICON_SCALE / 2.0 - FAMINE_TRIANGLE_SCALE * (1 - 0.06)
    if base <= P5_DOT_TOP:
        raise ValueError("the Risk of Famine symbol's base (%.2f) is not above "
                         "the largest dot's top (%.2f)" % (base, P5_DOT_TOP))
    im = Image.new("RGBA", (canvas * 4, canvas * 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0 = (canvas * 4 - big) / 2.0
    tri = [(x0 + big / 2.0, pad), (x0 + big - pad, big - pad),
           (x0 + pad, big - pad)]
    d.polygon(tri, fill=FAMINE_SYMBOL_RGB + (255,),
              outline=(255, 255, 255, 255))
    cx, cy, r = x0 + big / 2.0, big * 0.66, big * 0.15
    w = int(big * 0.07)
    d.line([(cx - r, cy - r), (cx + r, cy + r)], fill=(255, 255, 255, 255),
           width=w)
    d.line([(cx - r, cy + r), (cx + r, cy - r)], fill=(255, 255, 255, 255),
           width=w)
    im = im.resize((canvas, canvas), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    return buf.getvalue()


STAR_ICON_FILE = "state_star.png"      # packed inside the KMZ
STAR_RGB = (26, 26, 26)                # no phase's color; a drawing choice
STAR_SCALE = 0.6      # Tony's look, Dec 31, 2026: "yes, this works"
STAR_CLEAR = 0.45     # degrees kept from every dot, circle and symbol; ours
STAR_GRID = 0.05      # degrees between the places tried; ours


def state_star_png(size=64):
    """The star that marks a state: dark, with a white edge so that it shows
    on every phase's color. Pure drawing; it carries no figure."""
    from PIL import Image, ImageDraw
    big = size * 4

    def star(r):
        return [(big / 2.0 + r * k * math.sin(math.pi * i / 5),
                 big * 0.53 - r * k * math.cos(math.pi * i / 5))
                for i in range(10) for k in [1.0 if i % 2 == 0 else 0.42]]
    im = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon(star(big * 0.50), fill=(255, 255, 255, 255))
    d.polygon(star(big * 0.38), fill=STAR_RGB + (255,))
    im = im.resize((size, size), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    return buf.getvalue()


def _inside(ring, x, y):
    """Is the point inside the ring? (even-odd rule)"""
    odd = False
    for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1]):
        if (y0 <= y) != (y1 <= y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            odd = not odd
    return odd


def state_points(c, joined):
    """{state: (lon, lat)}: where each state's star stands. The place nearest
    the middle of the state's areas that is inside one of them and STAR_CLEAR
    from every dot, circle and symbol of any period, and twice that from the "i"
    pin, which is larger; where a state has no such place, the one farthest from
    them. Never on an area IPC stripes in any period, nor within STAR_CLEAR of
    its outline, so a star cannot hide the stripes. Placement only. The areas the
    country's NO_STATE_LINE names belong to no state here."""
    rings, stand, busy = {}, {}, []
    for name, area in joined["areas"].items():
        if (area["kind"] == "camp"
                or any(rec["phase_pop"][5] for rec in area["periods"].values())
                or any(name in v for v in joined["famine"].values())):
            busy.append(dot_point(area))
        if area["kind"] == "polygon" and name not in c.NO_STATE_LINE:
            state = state_name(area["state"])
            rings.setdefault(state, []).extend(outer_rings(area))
            if all(rec["mapping"] != FAMINE_RE
                   for rec in area["periods"].values()):
                stand.setdefault(state, []).extend(outer_rings(area))
            else:
                busy.extend(p for r in outer_rings(area) for p in r)
    out = {}
    for state in sorted(rings):
        parts = [ring_area_centroid(r) for r in rings[state]]
        total = sum(abs(a) for a, _p in parts)
        mx = sum(abs(a) * p[0] for a, p in parts) / total
        my = sum(abs(a) * p[1] for a, p in parts) / total
        xs = [p[0] for r in rings[state] for p in r]
        ys = [p[1] for r in rings[state] for p in r]
        tried = []
        for i in range(int((max(xs) - min(xs)) / STAR_GRID) + 1):
            for k in range(int((max(ys) - min(ys)) / STAR_GRID) + 1):
                x, y = min(xs) + i * STAR_GRID, min(ys) + k * STAR_GRID
                clear = min([math.hypot(x - a, y - b) for a, b in busy]
                            + [math.hypot(x - c.INFO_LON,
                                          y - c.INFO_LAT) / 2.0])
                tried.append((max(0.0, STAR_CLEAR - clear),
                              math.hypot(x - mx, y - my), x, y))
        for _short, _far, x, y in sorted(tried):
            if any(_inside(r, x, y) for r in stand.get(state, [])):
                out[state] = (round(x, 4), round(y, 4))
                break
        else:
            raise ValueError("no place for a star inside %s" % state)
    return out


STRIPED_CIRCLE_FILE = "famine_idps.png"   # packed where a country needs it


def striped_circle_png(size=64):
    """The circle of a group of displaced people mapped Famine with
    Reasonable Evidence: P5_DOT_ICON's circle, dark red with IPC's stripes.
    Google Earth cannot tint stripes, so it is a picture of its own."""
    from PIL import Image, ImageDraw
    big = size * 4
    r = big * 0.25
    mid = big / 2.0
    disc = Image.new("L", (big, big), 0)
    ImageDraw.Draw(disc).ellipse([mid - r, mid - r, mid + r, mid + r],
                                 fill=255)
    fill = Image.new("RGBA", (big, big),
                     tuple(int(round(v * 255)) for v in _rgb01(P5_DOT_RGB))
                     + (255,))
    d = ImageDraw.Draw(fill)
    for k in range(-3, 4):
        off = k * r * 0.55
        d.line([(mid - r + off, mid + r), (mid + r + off, mid - r)],
               fill=(255, 255, 255, 255), width=int(big * 0.025))
    im = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    im.paste(fill, (0, 0), disc)
    ImageDraw.Draw(im).ellipse([mid - r, mid - r, mid + r, mid + r],
                               outline=(255, 255, 255, 255),
                               width=int(big * 0.02))
    im = im.resize((size, size), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    return buf.getvalue()


def state_name(state):
    """A state as we write it: the Excel's state row, IPC's spelling kept, a
    closing word "State" dropped."""
    return state[:-6] if state.endswith(" State") else state


def name_lines_html(c, name, area):
    """A pop-up's first lines: the area's name, and under it its state, for
    every area but those the country's NO_STATE_LINE names: under those, the
    words it gives instead."""
    head = _div("<b>%s</b>" % _x(name))
    if name in c.NO_STATE_LINE:
        return head + _div(_x(c.NO_STATE_LINE[name]))
    return head + _labelled(STATE_LABEL, state_name(area["state"]))


def famine_risk_popup_html(c, name, area, code, meta):
    rec = area["periods"][code]
    return (name_lines_html(c, name, area)
            + _labelled("Period:", _period_label(c, code))
            + _div("<b>%s</b>" % _x(FAMINE_RISK_WORDS))
            + _labelled("Mapped IPC Phase:", mapped_words(rec["mapping"]))
            + _footer(meta))

# Plain colour names for the "i" pop-up's key, now that the legend card is
# gone. COMPOSED: everyday names for the swatches sampled in PHASE_COLORS_RGB.
PHASE_COLOR_WORDS = {1: "light green", 2: "yellow", 3: "orange",
                     4: "red", 5: "dark red"}
# The key's names: Phase 5 is "Famine" for an area and "Catastrophe" for
# people (PHASE_LABELS above), so the key, which colours areas, names both.
PHASE_KEY_NAMES = {pv: ("Famine / Catastrophe" if pv == 5 else PHASE_LABELS[pv])
                   for pv in range(1, 6)}

FOOTER_STYLE = "font-size:11px;color:#555"

# What Google Earth does with the periods, and nothing more (Tony's ruling of
# Nov 14, 2026, 10:15, and that day's tests): on the web, a visitor can
# switch the period folders in the list on the left; the phone app shows an
# import as one page ("1/1") and offers no way to switch, so the words say
# nothing about the app. COMPOSED, no numeric token.
GE_SWITCH_LINE = ("In a web browser, use the list on the left: turn one period "
                  "on and the others off.")


def _x(text):
    """Escape text for XML element content or for HTML inside CDATA."""
    return html.escape(str(text), quote=True)


def _cdata(inner):
    return "<![CDATA[" + inner.replace("]]>", "]]]]><![CDATA[>") + "]]>"


def _div(inner_html, style=""):
    if style:
        return '<div style="%s">%s</div>' % (style, inner_html)
    return "<div>%s</div>" % inner_html


def _labelled(label, value):
    return _div("<b>%s</b> %s" % (_x(label), _x(value)))


def _period_label(c, code):
    return [p[2] for p in c.IPC_PERIODS if p[0] == code][0]



# --------------------------------------------------------------------------
#   Styles (all at Document level)
# --------------------------------------------------------------------------

def _poly_style_xml(style_id, rgb, fill_alpha):
    return ('<Style id="%s"><LineStyle><color>%s</color><width>1</width>'
            '</LineStyle><PolyStyle><color>%s</color><fill>1</fill>'
            '<outline>1</outline></PolyStyle></Style>\n'
            % (style_id, rgb_to_kml(LINE_RGB, POLY_LINE_ALPHA),
               rgb_to_kml(rgb, fill_alpha)))


def _icon_style_xml(style_id, rgb, scale, href, label_scale=0):
    color = ("<color>%s</color>" % rgb_to_kml(rgb, "FF")) if rgb else ""
    return ('<Style id="%s"><IconStyle>%s<scale>%s</scale><Icon><href>%s'
            '</href></Icon></IconStyle><LabelStyle><scale>%s</scale>'
            '</LabelStyle></Style>\n'
            % (style_id, color, scale, _x(href), label_scale))


def _p5_dot_scales():
    span = P5_DOT_MAX_SCALE - P5_DOT_MIN_SCALE
    return [round(P5_DOT_MIN_SCALE + span * k / (P5_DOT_CLASSES - 1), 3)
            for k in range(P5_DOT_CLASSES)]


def _p5_dot_class(p5, p5_max):
    """1..P5_DOT_CLASSES: icon area ~ population (sqrt), one scale for all
    three periods so a dot of one size means the same people in each."""
    frac = math.sqrt(float(p5) / float(p5_max)) if p5_max else 0.0
    return 1 + int(round(frac * (P5_DOT_CLASSES - 1)))


def web_styles_xml(joined):
    """The shared styles; the two markings beyond a plain phase only where
    this country's data has them."""
    used = {rec["mapping"] for a in joined["areas"].values()
            for rec in a["periods"].values()}
    out = []
    for pv in range(1, 6):
        out.append(_poly_style_xml("phase%d" % pv, PHASE_COLORS_RGB[pv],
                                   POLY_FILL_ALPHA))
    out.append(_poly_style_xml("not_analysed", NOT_ANALYSED_RGB, "66"))
    for pv in range(1, 6):
        out.append(_icon_style_xml("camp_phase%d" % pv, PHASE_COLORS_RGB[pv],
                                   CAMP_SCALE, CAMP_ICON))
    out.append(_icon_style_xml("camp_not_analysed", NOT_ANALYSED_RGB,
                               CAMP_SCALE, CAMP_ICON))
    if FAMINE_RE in used:
        out.append(_poly_style_xml(FAMINE_RE, MAPPING_RGB[FAMINE_RE],
                                   POLY_FILL_ALPHA))
        out.append('<Style id="stripes"><LineStyle><color>%s</color>'
                   "<width>%s</width></LineStyle></Style>\n"
                   % (rgb_to_kml(STRIPE_RGB, "CC"), STRIPE_WIDTH))
        out.append(_icon_style_xml("camp_" + FAMINE_RE, None, CAMP_SCALE,
                                   STRIPED_CIRCLE_FILE))
    if INADEQUATE in used:
        out.append(_poly_style_xml(INADEQUATE, MAPPING_RGB[INADEQUATE],
                                   POLY_FILL_ALPHA))
        out.append(_icon_style_xml("camp_" + INADEQUATE,
                                   MAPPING_RGB[INADEQUATE], CAMP_SCALE,
                                   CAMP_ICON))
    for k, s in enumerate(_p5_dot_scales(), 1):
        out.append(_icon_style_xml("p5dot_%d" % k, P5_DOT_RGB, s,
                                   P5_DOT_ICON))
    out.append(_icon_style_xml("info", None, 1.3, INFO_ICON, label_scale=0.9))
    out.append(_icon_style_xml("famine_risk", None, FAMINE_ICON_SCALE,
                               FAMINE_ICON_FILE))
    out.append(_icon_style_xml("state", None, STAR_SCALE, STAR_ICON_FILE))
    return "".join(out)


# --------------------------------------------------------------------------
#   Pop-ups
# --------------------------------------------------------------------------

def _footer(meta):
    return (_div("Analysis: %s" % _x(meta["analysis_name"]), FOOTER_STYLE)
            + _div("Source: %s" % _x(PROVENANCE_DATA), FOOTER_STYLE)
            + _div("Data retrieved: %s" % _x(meta["export_date"]),
                   FOOTER_STYLE))


def area_popup_html(c, name, area, code, meta, famine_names):
    """One area's (or camp's) pop-up for one period: the FULL phase 1-5
    breakdown, people and percent, then Phase 3+, IPC's evidence and
    assistance levels where the export carries them, and the source."""
    rec = area["periods"][code]
    lines = [name_lines_html(c, name, area)]
    if area["kind"] == "camp":
        lines.append(_div(_x(c.IDP_POPUP_LINE)))
    lines.append(_labelled("Period:", _period_label(c, code)))
    lines.append(_labelled("Mapped IPC Phase:", mapped_words(rec["mapping"])))
    if rec["mapping"] == NOT_ANALYSED:
        if code != "current":
            lines.append(_div(_x(c.NOT_ANALYSED_LINE)))
    else:
        for s in c.area_notes(name, code):
            lines.append(_div(_x(s)))
        if name in famine_names:
            lines.append(_div("<b>%s</b>" % _x(FAMINE_RISK_WORDS)))
        lines.append(_labelled("Population (area):",
                               _intpop(rec["population"])))
        lines.append(_div("<b>Phase breakdown (people, percent):</b>"))
        for i in range(1, 6):
            lines.append(_div(_x("Phase %d %s: %s (%s%%)"
                                 % (i, PHASE_LABELS[i],
                                    _intpop(rec["phase_pop"][i]),
                                    _pct(rec["phase_pct"][i])))))
        lines.append(_labelled("Phase 3+ (Crisis or worse):",
                               "%s (%s%%)" % (_intpop(rec["p3plus_pop"]),
                                              _pct(rec["p3plus_pct"]))))
        if code == "current":
            # IPC's evidence and assistance levels: the GeoJSON carries them
            # for the Current period only; the Excel carries none.
            props = (area["polygons"] + area["points"])[0]["properties"]
            conf = props.get("confidence_level")
            hfa = props.get("hfa_value")
            lines.append(_labelled("Evidence level (IPC):",
                                   "-" if conf is None else conf))
            lines.append(_labelled("Assistance (HFA) level:",
                                   "-" if hfa is None else hfa))
    return "".join(lines) + _footer(meta)


def p5_dot_popup_html(c, name, area, code, meta):
    rec = area["periods"][code]
    return (name_lines_html(c, name, area)
            + _labelled("Period:", _period_label(c, code))
            + _labelled("Mapped IPC Phase:", mapped_words(rec["mapping"]))
            + _labelled("In Phase 5 (Catastrophe):",
                        "%s people (%s%% of the area)"
                        % (_intpop(rec["phase_pop"][5]),
                           _pct(rec["phase_pct"][5])))
            + _labelled("Population (area):", _intpop(rec["population"]))
            + _footer(meta))


def _p5_range(joined, code):
    vals = [a["periods"][code]["phase_pop"][5] for a in
            joined["areas"].values()
            if (a["periods"][code]["phase_pop"][5] or 0) > 0]
    return (min(vals), max(vals)) if vals else (None, None)


def period_description_html(c, code, joined):
    lines = [_div("<b>%s</b>" % _x(_period_label(c, code)))]
    if code == c.OPEN_PERIOD:
        lines.append(_div(_x("The map opens on this period.")))
    else:
        lines.append(_div(_x(
            "In a web browser, switch this folder on in the list on the left, "
            "and the open period's folder off, to see this period.")))
    for s in c.period_lines(code, joined):
        lines.append(_div(_x(s)))
    lo, hi = _p5_range(joined, code)
    if hi:
        lines.append(_div(_x(
            "Dark red dots: people in Phase 5 (Catastrophe), by area. The "
            "largest dot in this period is %s people, the smallest %s."
            % (_intpop(hi), _intpop(lo)))))
    for s in c.famine_risk_lines(code):
        lines.append(_div(_x(s)))
    return "".join(lines)


def our_page_line_html(c):
    """The "i" pop-up's line to this country's page, the address the link."""
    address = "%s/%s/%s.html" % (SITE_NAME, PAGE_FOLDER, c.SCENARIO_ID)
    return _div('%s<a href="https://%s" target="_blank">%s</a>'
                % (_x(OUR_PAGE_LINE), _x(address), _x(address)))


def _key_line(lead, words):
    """One line of the color key: what it is about, in bold, then the words."""
    return _div("- <b>%s:</b> %s" % (_x(lead), _x(words)))


def info_popup_html(c, joined):
    """The "i" pin: a KEY and no more. The title, the link to the page, each
    color and symbol, the 20-percent rule, how to change the period, IPC's
    drivers, and whose work it is. One idea to a line, its point first, in
    bold (Tony, Dec 31, 2026, night: the key was "a word wall"). Each period's
    findings are in its own folder's pop-up and on the page, not here."""
    meta = joined["meta"]
    # An empty line before each heading: a line of its own, not a margin,
    # since how Google Earth treats a margin has not been tested.
    h = lambda t: _div("&nbsp;") + _div("<b>%s</b>" % _x(t))
    lines = [_div("<b>%s</b>" % _x(c.MAP_TITLE), "font-size:16px"),
             our_page_line_html(c)]

    lines.append(h("What the colors mean"))
    for pv in range(1, 6):
        lines.append(_key_line(
            PHASE_COLOR_WORDS[pv].capitalize(), "Phase %d, %s" % (
                pv, "Famine" if pv == 5 else PHASE_LABELS[pv])))
    for lead, words in c.KEY_EXTRA_LINES:
        lines.append(_key_line(lead, words))

    lines.append(h("A color can hide people in a worse phase"))
    lines.append(_div(_x(TWENTY_PCT_RULE)))

    lines.append(h("What the symbols mean"))
    for lead, words in (KEY_DOT, c.KEY_CIRCLE, KEY_TRIANGLE, KEY_STAR):
        lines.append(_key_line(lead, words))

    lines.append(h("How to change the period"))
    lines.append(_div(_x("The map opens on %s. %s" % (
        _period_label(c, c.OPEN_PERIOD).split(": ", 1)[1], GE_SWITCH_LINE))))

    lines.append(h("What is driving this, according to IPC"))
    for name, _text in c.DRIVERS:
        lines.append(_div("- " + _x(name)))
    for s in c.DRIVER_NOTES:
        lines.append(_div("- " + _x(s)))

    lines.append(h("Whose work this is"))
    lines.append(_key_line(*KEY_WHOSE))
    for s in c.MAP_NOTES:
        lead, words = s.split(": ", 1)
        lines.append(_key_line(lead, words))
    lines.append(_key_line("Source", "%s. %s Data retrieved: %s" % (
        PROVENANCE_DATA, c.CITATION, meta["export_date"])))
    lines.append(_key_line("Credit", LICENSE_LINE % (   # IPC's own format
        LICENSE_NAME, c.LICENSE_DATE, IPC_SITE_NAME)))
    lines.append(_key_line("Our part", LICENSE_OURS_MAP))
    return "".join(lines)


# --------------------------------------------------------------------------
#   Geometry and placemarks
# --------------------------------------------------------------------------

def _coords_xml(ring):
    return " ".join("%r,%r" % (pt[0], pt[1]) for pt in ring)


def _polygon_xml(coords):
    rings = ["<outerBoundaryIs><LinearRing><coordinates>%s</coordinates>"
             "</LinearRing></outerBoundaryIs>" % _coords_xml(coords[0])]
    for hole in coords[1:]:
        rings.append("<innerBoundaryIs><LinearRing><coordinates>%s"
                     "</coordinates></LinearRing></innerBoundaryIs>"
                     % _coords_xml(hole))
    return "<Polygon><tessellate>1</tessellate>%s</Polygon>" % "".join(rings)


def _geometry_xml(geom):
    if geom["type"] == "Polygon":
        return _polygon_xml(geom["coordinates"])
    return ("<MultiGeometry>%s</MultiGeometry>"
            % "".join(_polygon_xml(c) for c in geom["coordinates"]))


def _stripes_xml(area):
    return "<MultiGeometry>%s</MultiGeometry>" % "".join(
        "<LineString><tessellate>1</tessellate><coordinates>%r,%r %r,%r"
        "</coordinates></LineString>" % (a + b)
        for a, b in stripe_segments(area))


def _point_xml(lon, lat):
    return ("<Point><altitudeMode>clampToGround</altitudeMode>"
            "<coordinates>%r,%r,0</coordinates></Point>" % (lon, lat))


def _placemark(name, style_id, description, geometry_xml):
    return ("<Placemark><name>%s</name><styleUrl>#%s</styleUrl>"
            "<description>%s</description>%s</Placemark>\n"
            % (_x(name), style_id, _cdata(description), geometry_xml))


def _folder(name, children, visibility=None, open_=False, description=None):
    head = "<Folder><name>%s</name>" % _x(name)
    if visibility is not None:
        head += "<visibility>%d</visibility>" % visibility
    if open_:
        head += "<open>1</open>"
    if description:
        head += "<description>%s</description>" % _cdata(description)
    return head + "\n" + "".join(children) + "</Folder>\n"


def _period_folder_xml(c, code, joined, p5_max):
    meta = joined["meta"]
    famine_names = set(joined["famine"].get(code, []))
    areas, camps, dots, risk = [], [], [], []
    for name in sorted(joined["areas"]):
        area = joined["areas"][name]
        rec = area["periods"][code]
        mapping = rec["mapping"]
        dot_at = dot_point(area)
        popup = area_popup_html(c, name, area, code, meta, famine_names)
        if area["kind"] == "polygon":
            for feat in area["polygons"]:
                areas.append(_placemark(name, mapping, popup,
                                        _geometry_xml(feat["geometry"])))
            if mapping == FAMINE_RE:
                areas.append(_placemark(name, "stripes", popup,
                                        _stripes_xml(area)))
        else:
            for feat in area["points"]:
                lon, lat = feat["geometry"]["coordinates"][:2]
                camps.append(_placemark(name, "camp_" + mapping, popup,
                                        _point_xml(lon, lat)))
        if name in famine_names:
            risk.append(_placemark(
                name, "famine_risk",
                famine_risk_popup_html(c, name, area, code, meta),
                _point_xml(dot_at[0], dot_at[1])))
        p5 = rec["phase_pop"][5] or 0
        if mapping != NOT_ANALYSED and p5 > 0:
            dots.append((p5, _placemark(
                name, "p5dot_%d" % _p5_dot_class(p5, p5_max),
                p5_dot_popup_html(c, name, area, code, meta),
                _point_xml(dot_at[0], dot_at[1]))))
    dots = [x for _p, x in sorted(dots, key=lambda t: -t[0])]
    children = [_folder("Areas", areas),
                _folder(c.IDP_FOLDER, camps),
                _folder("Phase 5 (Catastrophe) populations", dots)]
    if risk:
        children.append(_folder(FAMINE_RISK_WORDS, risk))
    return _folder(_period_label(c, code), children,
                   visibility=1 if code == c.OPEN_PERIOD else 0,
                   open_=(code == c.OPEN_PERIOD),
                   description=period_description_html(c, code, joined))


def build_web_kml(c, joined):
    """The whole web document: shared styles, the "i" pin, three period
    folders (Projected 2 visible, the other two switched off)."""
    p5_max = max((a["periods"][k]["phase_pop"][5] or 0)
                 for a in joined["areas"].values()
                 for k, *_rest in c.IPC_PERIODS)
    info = _placemark(INFO_PIN_LABEL, "info", info_popup_html(c, joined),
                      _point_xml(c.INFO_LON, c.INFO_LAT))
    stars = [_placemark(state, "state", _div("<b>%s</b>" % _x(state))
                        + "".join(_div(_x(s)) for s in STATE_LINES),
                        _point_xml(*at))
             for state, at in state_points(c, joined).items()]
    body = [_folder("Framing (read this first)", [info]),
            _folder(STATE_FOLDER, stars)]
    for code in c.FOLDER_ORDER:
        body.append(_period_folder_xml(c, code, joined, p5_max))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<kml xmlns="http://www.opengis.net/kml/2.2">\n<Document>\n'
            "<name>%s</name>"
            "<open>1</open>\n" % _x(c.MAP_DOCUMENT_NAME)
            + web_styles_xml(joined) + "".join(body)
            + "</Document>\n</kml>\n")


def package_kmz(c, kml_str):
    """Write the KMZ: doc.kml plus the Risk of Famine symbol, drawn at build
    time (no card images; the web shows none). The filename is unchanged,
    so links by name keep working."""
    kmz_path = os.path.join(DATA_DIR, "%s_blockbuster.kmz" % c.SCENARIO_ID)
    with zipfile.ZipFile(kmz_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("doc.kml", kml_str.encode("utf-8"))
        zf.writestr(FAMINE_ICON_FILE, famine_risk_icon_png())
        zf.writestr(STAR_ICON_FILE, state_star_png())
        if STRIPED_CIRCLE_FILE in kml_str:
            zf.writestr(STRIPED_CIRCLE_FILE, striped_circle_png())
    return kmz_path


# ==========================================================================
#   THE SHORT PAGE AND ITS PICTURE (L-001, Nov 2026; brief's amendment of
#   Nov 13, 16:05, and Tony's ruling of Nov 13, 19:49)
# ==========================================================================
# The layer's one home on the website: written here, from the same constants
# and data as the KMZ, so its words and their sources live in one place.
# Phone-first and upright. It links out to Tony's shared Google Earth
# project: Google Earth web will not show inside another site's page (every
# earth.google.com address answers X-Frame-Options SAMEORIGIN; checked by
# the coordinator, Nov 13, 2026).

# THE BUTTON'S VIEW is in the address: latitude, longitude and the distance in
# metres. Each country's module holds its own two, and its project (L-001).
GE_VIEW_ADDRESS = ("https://earth.google.com/web/@%s,%s,446a,%sd,30y,0h,0t,0r"
                   "/data=%s")


def ge_view_url(c, view):
    """The Google Earth address that opens the project on one view."""
    import base64
    if not c.GE_PROJECT_URL or not c.GE_VIEW_DATA:
        raise ValueError("%s has no Google Earth link yet (GE_PROJECT_URL and "
                         "GE_VIEW_DATA): the page is not written without it"
                         % c.SCENARIO_ID)
    project = c.GE_PROJECT_URL.split("/d/", 1)[1].split("?", 1)[0]
    held = base64.urlsafe_b64decode(
        c.GE_VIEW_DATA + "=" * (-len(c.GE_VIEW_DATA) % 4))
    if project.encode("ascii") not in held:
        raise ValueError("the button's view address does not hold the Google "
                         "Earth project %s" % project)
    return GE_VIEW_ADDRESS % (view + (c.GE_VIEW_DATA,))


# Source: Tony gave this address, Nov 14, 2026, in the Code session, when
# none was recorded in the repo. It opens the tool, not the analysis.
IPC_MAPPING_TOOL_URL = ("https://www.ipcinfo.org/ipc-country-analysis/"
                        "ipc-mapping-tool/")


# The button's one line: it promises only what Google Earth does (Tony's
# ruling of Nov 14, 2026, 10:15, and the tests of that day: the project opens
# on OPEN_PERIOD; on the web, a visitor can switch folders in the list; the
# phone app offers no way to). COMPOSED, no numeric token beyond the period's
# name.
def google_earth_line(c):
    return ("It opens in a new tab, on %s. In a web browser, the list on the "
            "left switches periods."
            % _period_label(c, c.OPEN_PERIOD).split(": ", 1)[1])


# How this map relates to IPC's (Tony's ruling of Nov 13, 2026, 19:49).
# COMPOSED, no numeric token; every item is either read from IPC (named as
# IPC's) or a drawing choice of this layer (named as ours).
# RELATION_IPC_OWN: approved by Tony, Dec 29, 2026 (L-001), since not all the
# words are IPC's.
RELATION_IPC_OWN = ("From IPC: the data, the phases and their colors, the "
                    "Risk of Famine symbol, the figures, and the words in "
                    "quotation marks. The other sentences restate IPC's "
                    "findings or explain the map.")
RELATION_ADDED = [
    "Dark red dots for people in Phase 5 (Catastrophe), who can be hidden "
    "under a lower phase's color.",
    "The three periods side by side, one folder each.",
    "Google Earth's satellite globe beneath them.",
]
RELATION_AUTHORITY = "IPC's own map is the authority:"

PAGE_CSS = """
:root{--bg:#0a0a0f;--panel:#12121a;--line:#2a2a3a;--text:#e8e6e3;
--dim:#9a9a9a;--accent:#c9a84c}
*{box-sizing:border-box}
html,body{margin:0;background:var(--bg);color:var(--text);
font-family:'DM Sans',-apple-system,Helvetica,Arial,sans-serif;
font-size:16px;line-height:1.5}
main{max-width:640px;margin:0 auto;padding:16px 16px 40px}
a{color:var(--accent)}
.back{font-size:14px;display:inline-block;margin-bottom:12px}
h1{font-family:'Cormorant Garamond',Georgia,serif;font-weight:600;
font-size:30px;line-height:1.15;margin:0 0 4px}
h2{font-size:17px;margin:22px 0 6px;color:var(--accent)}
.sub{color:var(--dim);margin:0 0 14px}
figure{margin:0 0 14px;background:#fff;border-radius:10px;padding:6px}
figure img{display:block;width:100%;height:auto}
figcaption{color:#333;font-size:13px;padding:4px 6px 2px}
.go{display:block;text-align:center;background:#2d6a2d;
border:1px solid #4ade80;color:#f8fafc;text-decoration:none;
font-weight:600;border-radius:10px;padding:14px 12px;margin:6px 0 4px;
font-size:17px}
.go-phone{display:none}
@media (max-width:767px){.go-computer{display:none}.go-phone{display:block}}
.note{color:var(--dim);font-size:14px;margin:4px 0 0}
ul{padding-left:20px;margin:4px 0}
li{margin:3px 0}
.key{list-style:none;padding:0}
.sw{display:inline-block;width:16px;height:16px;border:1px solid #888;
vertical-align:-3px;margin-right:8px;border-radius:2px}
.src{color:var(--dim);font-size:13px;border-top:1px solid var(--line);
margin-top:24px;padding-top:10px}
.step{border-top:1px solid var(--line);margin-top:26px;padding-top:4px}
.step h2{font-size:19px;margin:14px 0 10px}
.step p{margin:0 0 10px}
.n{color:var(--dim);font-weight:400;margin-right:6px}
.hint{color:var(--dim);font-size:14px;margin:0 0 6px}
"""


def _rgb01(hexstr):
    h = hexstr.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def outer_rings(area):
    """Every outer ring of an area's polygons, as (lon, lat) lists."""
    rings = []
    for feat in area["polygons"]:
        g = feat["geometry"]
        polys = ([g["coordinates"]] if g["type"] == "Polygon"
                 else g["coordinates"])
        for poly in polys:
            rings.append([(pt[0], pt[1]) for pt in poly[0]])
    return rings




def close_up_bounds(c, joined):
    """The walk's close-up: the extent of the dot points of the areas the
    country's in_close_up() names, padded by CLOSE_UP_PAD degrees, so the
    frame is read from the data, never typed in. Returns (lon_min, lon_max,
    lat_min, lat_max)."""
    xs, ys = [], []
    for area in joined["areas"].values():
        if not c.in_close_up(area):
            continue
        at = dot_point(area)
        xs.append(at[0])
        ys.append(at[1])
    if not xs:
        raise ValueError("walk: no area answers %s's in_close_up(); the "
                         "close-up has no extent" % c.SCENARIO_ID)
    pad = c.CLOSE_UP_PAD
    return (min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad)


def ring_area_centroid(ring):
    """Signed area and centroid of one ring (shoelace), in degrees."""
    a = cx = cy = 0.0
    for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1]):
        c = x0 * y1 - x1 * y0
        a += c
        cx += (x0 + x1) * c
        cy += (y0 + y1) * c
    a *= 0.5
    if a == 0:
        return 0.0, ring[0]
    return a, (cx / (6.0 * a), cy / (6.0 * a))



def walk_picture_png(c, joined, code, bounds=None, dots=False, famine=False,
                     labels=None, box=None, width_px=1000):
    """A still picture of one period's map, drawn from the same joined data
    as the KMZ at every build (never a screenshot): areas in their phase
    colours or IPC's other markings, the camps as circles; and, as asked,
    the Phase 5 dots, IPC's Risk of Famine symbol, names as
    (label, lon, lat), and a dashed box (the next step's close-up). bounds crops
    the picture to (lon_min, lon_max, lat_min, lat_max); None is the
    whole country. Returns PNG bytes."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.patheffects as pe
    from matplotlib.patches import Polygon as MplPolygon, Rectangle
    from matplotlib.collections import LineCollection, PatchCollection

    alpha = int(POLY_FILL_ALPHA, 16) / 255.0
    patches, faces, stripes = [], [], []
    xs, ys = [], []
    for name, area in joined["areas"].items():
        mapping = area["periods"][code]["mapping"]
        face = _rgb01(MAPPING_RGB[mapping])
        if mapping == FAMINE_RE:
            stripes += stripe_segments(area)
        for ring in outer_rings(area):
            patches.append(MplPolygon(ring, closed=True))
            faces.append(face + (1.0 if mapping == NOT_ANALYSED else alpha,))
            xs += [p[0] for p in ring]
            ys += [p[1] for p in ring]

    lift, x_lift = c.SYMBOL_LIFT, c.SYMBOL_X_LIFT
    line_rgb, line_width = c.PICTURE_LINE
    if bounds is None:
        lift, x_lift = c.WHOLE_SYMBOL_LIFT, c.WHOLE_SYMBOL_X_LIFT
        pad = 0.3
        bounds = (min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad)
    x0, x1, y0, y1 = bounds
    fig_w = width_px / 100.0
    fig = plt.figure(figsize=(fig_w, fig_w * (y1 - y0) / (x1 - x0)), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    fig.patch.set_facecolor("white")
    pc = PatchCollection(patches, facecolors=faces,
                         edgecolors=_rgb01(line_rgb), linewidths=line_width)
    ax.add_collection(pc)
    if stripes:
        ax.add_collection(LineCollection(stripes, colors=_rgb01(STRIPE_RGB),
                                         linewidths=1.3, zorder=1.5))

    p5_max = max((a["periods"][k]["phase_pop"][5] or 0)
                 for a in joined["areas"].values()
                 for k, *_rest in c.IPC_PERIODS)
    famine_names = set(joined["famine"].get(code, [])) if famine else set()
    for name, area in joined["areas"].items():
        rec = area["periods"][code]
        mapping = rec["mapping"]
        at = dot_point(area)
        if area["kind"] != "polygon":
            ax.plot([at[0]], [at[1]], "o", ms=7,
                    mfc=_rgb01(MAPPING_RGB[mapping]),
                    mec="#333333", mew=0.8, zorder=3)
        p5 = rec["phase_pop"][5] or 0
        if dots and mapping != NOT_ANALYSED and p5 > 0:
            # the KMZ's dot classes, as marker sizes (visual only)
            k = _p5_dot_class(p5, p5_max)
            ax.plot([at[0]], [at[1]], "o", ms=4 + 1.6 * k,
                    mfc=_rgb01(P5_DOT_RGB), mec="white", mew=0.6, zorder=4)
        if name in famine_names:
            fam = tuple(c / 255.0 for c in FAMINE_SYMBOL_RGB)
            ax.plot([at[0]], [at[1] + lift], "^", ms=13, mfc=fam,
                    mec="white", mew=0.8, zorder=5)
            ax.plot([at[0]], [at[1] + x_lift], "x", ms=5, mec="white",
                    mew=1.4, zorder=6)
    if labels:
        # Under the dots and symbols (zorder 3.5), so a name never hides one;
        # a name whose centre falls outside the picture is not drawn.
        halo = [pe.withStroke(linewidth=3.5, foreground="white")]
        for label, lx, ly in labels:
            if not (x0 < lx < x1 and y0 < ly < y1):
                continue
            ha, edge = "center", 0.12 * (x1 - x0)
            if lx - x0 < edge:          # a name near an edge is kept inside
                ha, lx = "left", x0 + 0.01 * (x1 - x0)
            elif x1 - lx < edge:
                ha, lx = "right", x1 - 0.01 * (x1 - x0)
            ax.text(lx, ly, label, ha=ha, va="center", fontsize=15,
                    fontweight="bold", color="#1a1a1a", zorder=3.5,
                    path_effects=halo, clip_on=True)
    if box:
        bx0, bx1, by0, by1 = box
        ax.add_patch(Rectangle((bx0, by0), bx1 - bx0, by1 - by0, fill=False,
                               edgecolor="#1a1a1a", linewidth=2.2,
                               linestyle=(0, (6, 4)), zorder=8))
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_aspect("equal")
    buf = io.BytesIO()
    fig.savefig(buf, format="png", facecolor="white")
    plt.close(fig)
    return buf.getvalue()


def page_picture_png(c, joined, width_px=1000):
    """The Featured board's picture (gallery_metadata.json names it): one
    period's whole map with the Phase 5 dots and IPC's Risk of Famine
    symbol, as before the walk. Returns PNG bytes."""
    return walk_picture_png(c, joined, c.PAGE_PERIOD, dots=True, famine=True,
                            width_px=width_px)


def phase_key_png(c, width_px=1000):
    """The walk's first picture: IPC's five phase colours and the country's
    KEY_EXTRA_ROWS, each with its name. Drawn from PHASE_COLORS_RGB
    (sampled from IPC's own key); it carries no figure. Returns PNG bytes."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle

    rows = [("phase%d" % pv, "Phase %d  %s" % (pv, PHASE_KEY_NAMES[pv]))
            for pv in range(1, 6)]
    rows += c.KEY_EXTRA_ROWS
    row_h = 0.82
    fig_w = width_px / 100.0
    fig = plt.figure(figsize=(fig_w, row_h * len(rows) + 0.3), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    fig.patch.set_facecolor("white")
    n = len(rows)
    for i, (mapping, text) in enumerate(rows):
        y = n - 1 - i
        ax.add_patch(Rectangle((0.3, y + 0.12), 1.6, 0.76,
                               facecolor=_rgb01(MAPPING_RGB[mapping]),
                               edgecolor="#555555", linewidth=1.2))
        if mapping == FAMINE_RE:
            clip = Rectangle((0.3, y + 0.12), 1.6, 0.76,
                             transform=ax.transData)
            for k in range(-3, 9):
                x = 0.3 + 0.28 * k
                ax.plot([x, x + 0.62], [y + 0.12, y + 0.88], color="white",
                        linewidth=2.2, clip_path=clip)
        ax.text(2.3, y + 0.5, text, va="center", fontsize=30,
                color="#1a1a1a")
    ax.set_xlim(0, 10)
    ax.set_ylim(-0.2, n + 0.1)
    buf = io.BytesIO()
    fig.savefig(buf, format="png", facecolor="white")
    plt.close(fig)
    return buf.getvalue()


def _swatch(rgb_hex):
    return '<span class="sw" style="background:%s"></span>' % rgb_hex


def _famine_svg():
    r, g, b = FAMINE_SYMBOL_RGB
    return ('<svg width="18" height="16" viewBox="0 0 18 16" '
            'style="vertical-align:-3px;margin-right:6px" aria-hidden="true">'
            '<polygon points="9,1 17,15 1,15" fill="rgb(%d,%d,%d)" '
            'stroke="#fff" stroke-width="1"/><path d="M6.5,8.5 L11.5,13.5 '
            'M11.5,8.5 L6.5,13.5" stroke="#fff" stroke-width="1.8"/></svg>'
            % (r, g, b))



def walk_pictures(c, joined):
    """{picture key: PNG bytes} for the walk's pictures, as the country's
    PICTURES asks for them."""
    close = close_up_bounds(c, joined)
    out = {}
    for spec in c.PICTURES:
        key = spec["key"]
        if "period" not in spec:
            out[key] = phase_key_png(c)
            continue
        out[key] = walk_picture_png(
            c, joined, spec["period"],
            bounds=close if spec.get("close") else None,
            dots=spec.get("dots", False), famine=spec.get("famine", False),
            labels=c.picture_labels(joined, key) if spec.get("labels") else None,
            box=close if spec.get("box") else None)
    return out


def _source_line_html(pieces):
    """One of the footer's source lines, from a country's SOURCE_LINKS: a
    string is plain words, a pair is (address, the link's words)."""
    q = lambda s: _x(s).replace("&#x27;", "&#39;")
    return "<div>%s</div>" % "".join(
        q(p) if isinstance(p, str)
        else '<a href="%s" target="_blank" rel="noopener">%s</a>'
             % (_x(p[0]), q(p[1]))
        for p in pieces)


def _walk_picture_file(c, key):
    return "%s_%s.png" % (c.SCENARIO_ID, key)


def build_short_page_html(c, joined):
    """A country's page, the guided walk: the title, then the steps of the
    country's walk_steps(), each a picture and a few sentences, then the last
    step, about this map: what is IPC's, what this map adds, what it does not
    show, IPC's own map as the authority, and the button to the Google Earth
    project (two addresses, one shown by the screen's width, by CSS alone),
    with one line that promises only what Google Earth does. Every number is
    a sourced constant or read from the data."""
    meta = joined["meta"]
    e = _x
    # An apostrophe in a title or a link, as this page has always written it.
    q = lambda s: _x(s).replace("&#x27;", "&#39;")
    parts = [
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, '
        'initial-scale=1, viewport-fit=cover">\n'
        "<title>%s</title>\n"
        '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '<link href="https://fonts.googleapis.com/css2?family=Cormorant+'
        'Garamond:wght@600&family=DM+Sans:wght@400;600&display=swap" '
        'rel="stylesheet">\n'
        "<style>%s</style>\n</head>\n<body>\n<main>\n"
        % (c.PAGE_TITLE, PAGE_CSS),
        '<a class="back" href="/">&larr; Paloma\'s Orrery</a>\n',
        "<h1>%s &mdash; Acute Food Insecurity</h1>\n" % e(c.COUNTRY),
        '<p class="sub">%s</p>\n' % q(c.PAGE_SUB),
        '<p class="hint">Scroll down, one step at a time.</p>\n',
        "<p>%s</p>\n" % e(WHAT_IPC_IS),
        "<p>IPC is the authority on this analysis. This page only shows its "
        'work: <a href="%s" target="_blank" rel="noopener">%s</a>.'
        "</p>\n" % (e(c.IPC_MAP_URL), q(c.IPC_PAGE_WORDS)),
    ]
    steps = c.walk_steps(joined)
    for n, step in enumerate(steps, 1):
        parts.append('<section class="step">\n<h2><span class="n">%d.</span>%s'
                     "</h2>\n" % (n, e(step["title"])))
        if step["picture"]:
            parts.append('<figure><img src="%s" alt="%s" loading="lazy">'
                         "</figure>\n"
                         % (e(_walk_picture_file(c, step["picture"])),
                            e(step["alt"])))
        for s in step["paras"]:
            parts.append("<p>%s</p>\n" % e(s))
        if step["picture"] == "key":     # step 1, under IPC's key
            parts.append("<p>%s</p>\n<ul>\n%s</ul>\n"
                         % (e(PHASE_MEANINGS_TITLE),
                            "".join("<li>%s</li>\n" % e(s)
                                    for s in PHASE_MEANINGS)))
        parts.append("</section>\n")

    # 7. About this map, and the one way into Google Earth. Its line promises
    # only what Google Earth does (tested Nov 14, 2026): the project opens on
    # OPEN_PERIOD; in a web browser the list on the left switches periods.
    parts.append('<section class="step">\n<h2><span class="n">%d.</span>'
                 "About this map</h2>\n" % (len(steps) + 1))
    parts.append("<p>%s</p>\n" % e(RELATION_IPC_OWN))
    parts.append("<p>This map adds:</p>\n<ul>\n")
    for s in RELATION_ADDED:
        parts.append("<li>%s</li>\n" % e(s))
    parts.append("</ul>\n<p>It does not show:</p>\n<ul>\n")
    for s in c.RELATION_NOT_SHOWN:
        parts.append("<li>%s</li>\n" % e(s))
    parts.append("</ul>\n")
    for s in c.PAGE_NOTES:
        parts.append("<p>%s</p>\n" % e(s))
    parts.append('<p>%s <a href="%s" target="_blank" rel="noopener">'
                 "%s</a>.</p>\n"
                 % (e(RELATION_AUTHORITY), e(c.IPC_MAP_URL),
                    q(c.IPC_MAP_WORDS)))
    parts.append("<p>%s</p>\n" % e(PAGE_AND_MAP))
    for css, view in (("go-computer", c.GE_VIEW_COMPUTER),
                      ("go-phone", c.GE_VIEW_PHONE)):
        parts.append('<a class="go %s" href="%s" target="_blank" '
                     'rel="noopener">Explore the map in Google Earth</a>\n'
                     % (css, e(ge_view_url(c, view))))
    parts.append('<p class="note">%s</p>\n' % e(google_earth_line(c)))
    parts.append("</section>\n")

    parts.append('<div class="src"><div>Source: %s</div><div>%s</div>'
                 "<div>Analysis: %s</div><div>Data retrieved: %s</div>"
                 "%s"
                 '<div>Data: <a href="%s" target="_blank" rel="noopener">'
                 "the IPC Mapping Tool</a>; in it, choose the analysis "
                 "named above</div>"
                 "<div>%s</div><div>%s</div><div>%s</div></div>\n"
                 % (e(PROVENANCE_DATA), e(c.CITATION), e(meta["analysis_name"]),
                    e(meta["export_date"]),
                    "".join(_source_line_html(line)
                            for line in c.SOURCE_LINKS),
                    e(IPC_MAPPING_TOOL_URL),
                    LICENSE_LINE % tuple(
                        ['<a href="%s" target="_blank" rel="noopener">%s</a>'
                         % (e(LICENSE_URL), e(LICENSE_NAME)),
                         e(c.LICENSE_DATE),
                         '<a href="%s" target="_blank" rel="noopener">%s</a>'
                         % (e(IPC_SITE_URL), e(IPC_SITE_NAME))]),
                    e(LICENSE_OURS_PAGE), e(CAUSAL_RESTRAINT)))
    parts.append("</main>\n</body>\n</html>\n")
    return "".join(parts)


# Where an Earth System layer's one-home page lives (Tony's ruling of Nov 13,
# 2026): a folder of its own at the website's top level, earth/, with the
# page and its picture side by side, both named by the layer's scenario id --
# earth/<scenario_id>.html and earth/<scenario_id>.png -- the same stable id
# that names its KMZ (<scenario_id>_blockbuster.kmz). Every later layer
# follows the same pattern. The generator writes them into data/earth/, the
# same layout, so the folder is copied to the website as it is.
PAGE_FOLDER = "earth"


def write_short_page(c, joined):
    """Write the page, its walk's pictures and the Featured board's picture
    into data/earth/: <scenario_id>.html, <scenario_id>_<step>.png for each
    of the country's PICTURES, and <scenario_id>.png. Returns (page path, Featured
    picture path, [walk picture paths])."""
    # Built first: a page that cannot be built leaves no empty file behind.
    # ASCII on disk: a character from IPC's data (an en dash in the analysis
    # name) is written as an HTML character reference.
    page = build_short_page_html(c, joined).encode("ascii",
                                                   "xmlcharrefreplace")
    folder = os.path.join(DATA_DIR, PAGE_FOLDER)
    if not os.path.exists(folder):
        os.makedirs(folder)
    pic_name = "%s.png" % c.SCENARIO_ID
    page_path = os.path.join(folder, "%s.html" % c.SCENARIO_ID)
    pic_path = os.path.join(folder, pic_name)
    with open(pic_path, "wb") as f:
        f.write(page_picture_png(c, joined))
    walk_paths = []
    for key, png in walk_pictures(c, joined).items():
        path = os.path.join(folder, _walk_picture_file(c, key))
        with open(path, "wb") as f:
            f.write(png)
        walk_paths.append(path)
    with open(page_path, "wb") as f:
        f.write(page)
    return page_path, pic_path, walk_paths


# ==========================================================================
#   OPTIONAL PLOTLY TEASER (web gallery; guarded so KMZ never depends on it)
# ==========================================================================

def generate_plotly_teaser(c, records):
    """2D choropleth teaser for the web gallery. Returns path or None."""
    try:
        import plotly.graph_objects as go
    except Exception:
        print("plotly not available; skipping teaser.")
        return None

    feats = []
    for i, rec in enumerate(records):
        feats.append({"type": "Feature", "id": i,
                      "geometry": rec["geometry"], "properties": {}})
    fc = {"type": "FeatureCollection", "features": feats}

    ids, z, text = [], [], []
    for i, rec in enumerate(records):
        pv = rec["phase_value"]
        ids.append(i)
        z.append(pv if pv is not None else 0)
        p5 = _intpop(rec["phase_pop"].get(5))
        text.append("%s<br>Mapped: %s<br>Phase 5 (Catastrophe): %s"
                    % (rec["area_name"],
                       "Not analyzed" if pv is None else "Phase %s" % pv, p5))

    colorscale = [
        [0.0, NOT_ANALYSED_RGB], [0.124, NOT_ANALYSED_RGB],
        [0.125, PHASE_COLORS_RGB[1]], [0.30, PHASE_COLORS_RGB[1]],
        [0.30, PHASE_COLORS_RGB[2]], [0.50, PHASE_COLORS_RGB[2]],
        [0.50, PHASE_COLORS_RGB[3]], [0.70, PHASE_COLORS_RGB[3]],
        [0.70, PHASE_COLORS_RGB[4]], [0.90, PHASE_COLORS_RGB[4]],
        [0.90, PHASE_COLORS_RGB[5]], [1.0, PHASE_COLORS_RGB[5]],
    ]
    fig = go.Figure(go.Choroplethmapbox(
        geojson=fc, locations=ids, z=z, zmin=0, zmax=4,
        colorscale=colorscale, marker_opacity=0.8, marker_line_width=0.4,
        text=text, hoverinfo="text", showscale=False))
    fig.update_layout(
        mapbox_style="carto-positron", mapbox_zoom=c.TEASER["zoom"],
        mapbox_center=c.TEASER["center"],
        margin={"r": 0, "t": 30, "l": 0, "b": 0},
        title=c.TEASER["title"])
    out = os.path.join(DATA_DIR, "%s_teaser.html" % c.SCENARIO_ID)
    fig.write_html(out, include_plotlyjs="cdn")
    return out


# ==========================================================================
#   ENTRY POINT
# ==========================================================================

def check_web_kmz(c, kmz_path, joined):
    """The KMZ byte checks for Google Earth on the web. Prints what it
    examined and raises ValueError, naming each failure, if any rule fails:
      - no Style inside a Folder (every Style a child of the Document);
      - no ScreenOverlay;
      - no <table> and no <br> in any description;
      - every styleUrl resolves to a Document-level Style id;
      - the period folders in FOLDER_ORDER, visibility 1/0/0;
      - each area drawn once per outline in the style its phase asks for,
        stripes on every Famine with Reasonable Evidence outline and no
        other, a dot on each area with people in Phase 5, and the Risk of
        Famine symbol on each area IPC lists: each failure by name;
      - every one of those pop-ups opens with its area's name and then IPC's
        state for it, or with no state where NO_STATE_LINE says so;
      - one star for each state of IPC's Excel, inside an area of that state
        and on no area that IPC stripes.
    Prints the areas per period by phase name. Returns the counts.
    """
    import xml.etree.ElementTree as ET
    ns = {"k": "http://www.opengis.net/kml/2.2"}
    with zipfile.ZipFile(kmz_path) as zf:
        names = zf.namelist()
        raw = zf.read("doc.kml")
    root = ET.fromstring(raw)
    doc = root.find("k:Document", ns)
    failures = []

    doc_styles = {st.get("id") for st in doc.findall("k:Style", ns)}
    all_styles = root.findall(".//k:Style", ns)
    nested = len(all_styles) - len(doc_styles)
    if nested:
        failures.append("%d Style element(s) not at Document level" % nested)
    n_overlay = len(root.findall(".//k:ScreenOverlay", ns))
    if n_overlay:
        failures.append("%d ScreenOverlay element(s)" % n_overlay)
    descs = [d.text or "" for d in root.iter("{%s}description" % ns["k"])]
    bad_desc = [d for d in descs
                if "<table" in d.lower() or "<br" in d.lower()]
    if bad_desc:
        failures.append("%d description(s) with <table> or <br>"
                        % len(bad_desc))
    urls = [u.text for u in root.iter("{%s}styleUrl" % ns["k"])]
    unresolved = sorted({u for u in urls
                         if not u or u.lstrip("#") not in doc_styles})
    if unresolved:
        failures.append("styleUrl not resolved: %s" % unresolved)

    top = doc.findall("k:Folder", ns)
    period_names = [_period_label(c, k) for k in c.FOLDER_ORDER]
    periods = [f for f in top if f.findtext("k:name", "", ns) in period_names]
    got = [(f.findtext("k:name", "", ns), f.findtext("k:visibility", "1", ns))
           for f in periods]
    want = [(_period_label(c, k), "1" if k == c.OPEN_PERIOD else "0")
            for k in c.FOLDER_ORDER]
    if got != want:
        failures.append("period folders %s, expected %s" % (got, want))

    counts = {}
    for f in periods:
        tally = {}
        for pm in f.iter("{%s}Placemark" % ns["k"]):
            sid = (pm.findtext("k:styleUrl", "", ns) or "").lstrip("#")
            if sid == "stripes":
                key = "Stripes"
            elif sid == FAMINE_RE or sid == "camp_" + FAMINE_RE:
                key = "Famine with Reasonable Evidence"
            elif sid == INADEQUATE or sid == "camp_" + INADEQUATE:
                key = "Inadequate evidence"
            elif sid == "famine_risk":
                key = "Risk of Famine symbol"
            elif sid.startswith("p5dot_"):
                key = "Phase 5 dot"
            elif sid.endswith("not_analysed"):
                key = "Not analyzed"
            elif sid[-1:].isdigit() and int(sid[-1]) in PHASE_LABELS:
                pv = int(sid[-1])
                key = "Phase %d %s" % (pv, PHASE_LABELS[pv])
            else:
                key = "Unknown style %r" % sid
            if sid.startswith("camp_"):
                key += " (camp)"
            tally[key] = tally.get(key, 0) + 1
        counts[f.findtext("k:name", "", ns)] = tally

    print("KMZ check: %s (%d bytes, files %s)" % (kmz_path,
                                                   os.path.getsize(kmz_path),
                                                   names))
    print("  Document styles: %d; Styles anywhere: %d; ScreenOverlays: %d"
          % (len(doc_styles), len(all_styles), n_overlay))
    print("  descriptions examined: %d; with <table> or <br>: %d"
          % (len(descs), len(bad_desc)))
    print("  styleUrls examined: %d; unresolved: %d"
          % (len(urls), len(unresolved)))
    for name, vis in got:
        print("  folder %r visibility %s" % (name, vis))
        for key in sorted(counts[name]):
            print("    %-28s %d" % (key, counts[name][key]))
    n_drawn = 0
    n_state = n_no_state = 0
    for f in periods:
        code = [k for k in c.FOLDER_ORDER
                if _period_label(c, k) == f.findtext("k:name", "", ns)][0]
        drawn = {}
        for pm in f.iter("{%s}Placemark" % ns["k"]):
            sid = (pm.findtext("k:styleUrl", "", ns) or "").lstrip("#")
            area_name = pm.findtext("k:name", "", ns)
            drawn.setdefault(area_name, []).append(
                "p5dot" if sid.startswith("p5dot_") else sid)
            opens = (pm.findtext("k:description", "", ns) or "").split(
                "</div>")[:2]
            want_o = "<div><b>%s</b>" % _x(area_name)
            state_o = "<div><b>%s</b> " % STATE_LABEL
            if area_name in c.NO_STATE_LINE:
                n_no_state += 1
                right = opens == [want_o, "<div>" + _x(
                    c.NO_STATE_LINE[area_name])]
            else:
                n_state += 1
                right = opens == [want_o, state_o + _x(state_name(
                    joined["areas"][area_name]["state"]))]
            if not right:
                failures.append("%s, %s (%s): the pop-up opens %s" % (
                    _period_label(c, code), area_name, sid, opens))
        for name, area in joined["areas"].items():
            rec = area["periods"][code]
            if area["kind"] == "polygon":
                want_s = [rec["mapping"]] * len(area["polygons"])
                want_s += ["stripes"] if rec["mapping"] == FAMINE_RE else []
            else:
                want_s = ["camp_" + rec["mapping"]] * len(area["points"])
            if (rec["phase_pop"][5] or 0) and rec["mapping"] != NOT_ANALYSED:
                want_s.append("p5dot")
            if name in joined["famine"].get(code, []):
                want_s.append("famine_risk")
            n_drawn += 1
            if sorted(drawn.get(name, [])) != sorted(want_s):
                failures.append("%s, %s: drawn %s, IPC's data asks for %s" % (
                    _period_label(c, code), name,
                    sorted(drawn.get(name, [])), sorted(want_s)))
    print("  areas compared with IPC's data, one by one: %d" % n_drawn)
    print("  pop-ups naming their state: %d; with no state line: %d%s"
          % (n_state, n_no_state, " (%s)" % "; ".join(sorted(c.NO_STATE_LINE))
             if c.NO_STATE_LINE else ""))
    stars = {}
    for f in top:
        if f.findtext("k:name", "", ns) == STATE_FOLDER:
            for pm in f.iter("{%s}Placemark" % ns["k"]):
                at = pm.findtext("k:Point/k:coordinates", "", ns).split(",")
                stars.setdefault(pm.findtext("k:name", "", ns), []).append(
                    (float(at[0]), float(at[1])))
    want_states = {state_name(a["state"]) for n, a in joined["areas"].items()
                   if n not in c.NO_STATE_LINE}
    for state in sorted(want_states | set(stars)):
        at = stars.get(state, [])
        home = [n for n, a in joined["areas"].items()
                if len(at) == 1 and n not in c.NO_STATE_LINE
                and state_name(a["state"]) == state
                and all(r["mapping"] != FAMINE_RE
                        for r in a["periods"].values())
                and any(_inside(r, *at[0]) for r in outer_rings(a))]
        if state not in want_states or not home:
            failures.append("the star of %s: %d drawn, inside %s" % (
                state, len(at), home or "no area of that state"))
    print("  stars, one in each state: %d of %d" % (len(stars),
                                                    len(want_states)))
    for code in c.FOLDER_ORDER:
        got_n = counts.get(_period_label(c, code), {}).get(
            "Risk of Famine symbol", 0)
        want_n = c.FAMINE_RISK_COUNTS.get(code, 0)
        if got_n != want_n:
            failures.append("%s: %d Risk of Famine symbols, the report "
                            "counts %d" % (_period_label(c, code), got_n, want_n))
    hrefs = [h.text or "" for h in root.iter("{%s}href" % ns["k"])]
    local = sorted({h for h in hrefs if not h.startswith("http")})
    missing = [h for h in local if h not in names]
    if missing:
        failures.append("icon file(s) not in the KMZ: %s" % missing)
    print("  icons packed in the KMZ: %s; missing: %d" % (local, len(missing)))
    if failures:
        raise ValueError("KMZ check failed:\n  " + "\n  ".join(failures))
    print("  KMZ check passed.")
    return counts


def run(scenario_id, geojson_path=None, excel_path=None, make_teaser=True,
        status_callback=None):
    """Build one country's map file, page and pictures. scenario_id names the
    country (load_country); the two IPC files are its module's unless given.
    Output files are named by the country's own SCENARIO_ID, so one country's
    data cannot be filed under another's words."""
    c = load_country(scenario_id)
    geojson_path = geojson_path or c.GEOJSON
    excel_path = excel_path or c.EXCEL

    def _status(msg):
        if status_callback:
            status_callback(msg)
        print(msg)

    for path, what in ((geojson_path, "GeoJSON"), (excel_path, "Excel")):
        if not os.path.exists(path):
            raise FileNotFoundError(
                "IPC %s not found: %s\nPlace the IPC Mapping Tool export in "
                "data/." % (what, path))

    _status("Joining the IPC Excel (three periods) to the GeoJSON outlines...")
    joined = join_ipc_periods(c, excel_path, geojson_path)
    _status("Joined %d areas (%d camps); analyzed: %s." % (
        len(joined["areas"]), len(joined["camps"]),
        ", ".join("%s %d" % (lbl, len(joined["analysed"][k]))
                  for k, _p, lbl, *_d in c.IPC_PERIODS)))

    _status("Building KMZ...")
    kmz_path = package_kmz(c, build_web_kml(c, joined))
    _status("KMZ written: %s" % kmz_path)
    check_web_kmz(c, kmz_path, joined)
    page_path, pic_path, walk_paths = write_short_page(c, joined)
    _status("Page (the guided walk) written: %s (Featured picture %s; walk "
            "pictures %s)" % (page_path, pic_path,
                              ", ".join(os.path.basename(p)
                                        for p in walk_paths)))

    teaser_path = None
    if make_teaser and c.TEASER:
        _status("Building Plotly teaser...")
        records, _meta = build_geojson_records(geojson_path)
        teaser_path = generate_plotly_teaser(c, records)
        if teaser_path:
            _status("Teaser written: %s" % teaser_path)

    return {"kmz": kmz_path, "teaser": teaser_path, "page": page_path,
            "picture": pic_path, "areas": len(joined["areas"])}


def _food_run(scenario, status_callback=None):
    """Adapter so the shared ScenarioPicker can drive run()."""
    return run(scenario["scenario_id"], status_callback=status_callback)


if __name__ == "__main__":
    from scenarios_food_insecurity import SCENARIOS
    ScenarioPicker(SCENARIOS, _food_run,
                   title="Food Insecurity Generator",
                   button_text="Generate KMZ (+ teaser) in data/").mainloop()
