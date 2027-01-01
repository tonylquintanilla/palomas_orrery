"""
scenarios_food_insecurity_ssd.py - South Sudan's facts and words for the IPC
acute food-insecurity layer: read by food_insecurity_generator.py.

IPC's analysis of September 2026 - July 2027, published December 21, 2026: the
second country (L-070). Everything that is South Sudan's alone lives here,
each figure and quotation beside its # Source line; the names a country's
module must have are listed in the generator's load_country().

The words are Tony's approved words of December 29 and 30, 2026, built to the
letter from documentation/WORDS_L070_L001_approved_20261229.md, parts A, C, E,
F, G, H and I. The rule over them, his: "we have to be extremely careful and
respectful and fully accept that we are not the authority. our purpose is
respectful awareness and point to the actual authority in ipc."

"The report" below is IPC's report of December 21, 2026 (REPORT_NAME), and
"the Committee's report" is IPC's Famine Review Committee's, of the same day;
both are in data/. Page numbers are PDF pages.

Role: scenario
Domain: earth_science

Module updated: December 31, 2026 with Anthropic's Claude Opus 5.6 (part H of
the words file: after two outside readers; part I: every pop-up names its
area's state)
"""
import os

from food_insecurity_generator import (
    DATA_DIR, FAMINE_RE, FAMINE_SYMBOL_WORDS, INADEQUATE, IPC_PARTNERS_LINK,
    PHASE_COLOR_WORDS, PHASE_KEY_NAMES, PHASE_LABELS, dot_point,
    period_end_words)
from scenarios_food_insecurity import IPC_REPORT_URLS

SCENARIO_ID = "food_insecurity_ssd"
COUNTRY = "South Sudan"
# The IPC Mapping Tool's two exports of 2026-12-30: outlines and points with
# the September-November figures, and every period's figures area by area.
GEOJSON = os.path.join(DATA_DIR, "IPC_SS_A_87143468_2026-12-30.geojson")
EXCEL = os.path.join(
    DATA_DIR,
    "IPC_SS_Acute_Food_Insecurity_Analysis___SS_December_2026__2026-12-30.xlsx")

# ==========================================================================
#   IPC'S FIGURES (TRANSCRIBED from the report, NEVER summed)
# ==========================================================================

# --- The analysis ---------------------------------------------------------
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 4: "Total
# Source+: 15,092,371"; "does not consider 160,330 people residing in the Abyei
# Source+: Administrative Area". PDF page 1: "The TWG analysis covered 99 analysis
# Source+: units across the country's 10 states, comprising 79 counties and 20
# Source+: units representing internally displaced persons (IDPs)."
TOTAL_POP = "15.1 million"
COUNTIES = 79
IDP_GROUPS = 20
ABYEI_PEOPLE = "160,330"

# --- Current (September-November 2026) ------------------------------------
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 5: "nearly 7.2
# Source+: million people (47 percent of the population analysed) experienced AFI
# Source+: Phase 3 or above. Of this total, 5.2 million people (34 percent) were
# Source+: classified in AFI Phase 3, 1.9 million people (12 percent) experienced
# Source+: AFI Phase 4, and around 84,000 people (1 percent) experienced
# Source+: Catastrophe."
CUR_PHASE3PLUS, CUR_PCT = "7.2 million", "47 percent"
CUR_PHASE3, CUR_PHASE4, CUR_PHASE5 = "5.2 million", "1.9 million", "84,000"

# --- Projected 1 (December 2026-March 2027) -------------------------------
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 1: "Nearly 7.3
# Source+: million people (48 percent of the population) face high levels of acute
# Source+: food insecurity (IPC Phase 3 or above)"; "nearly 2.1 million people in
# Source+: Emergency (IPC Phase 4) and 152,000 people in Catastrophe (IPC Phase
# Source+: 5)"; "5,027,000 People in Crisis".
P1_PHASE3PLUS, P1_PCT = "7.3 million", "48 percent"
P1_PHASE3, P1_PHASE4, P1_PHASE5 = "5 million", "2.1 million", "152,000"

# --- Projected 2 (April-July 2027) ----------------------------------------
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 2: "At least 8.7
# Source+: million people (58 percent of the population) are expected to face high
# Source+: levels of acute food insecurity (IPC Phase 3 or above), including nearly
# Source+: 2.8 million in Emergency (IPC Phase 4) and nearly 162,000 people in
# Source+: Catastrophe (IPC Phase 5)."
P2_PHASE3PLUS, P2_PCT = "8.7 million", "58 percent"
P2_PHASE4, P2_PHASE5 = "2.8 million", "162,000"

# --- KEY DRIVERS: the report's own headings; only these reach a visitor ----
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 3, "Key drivers
# Source+: for acute food insecurity": the five headings, in its order.
DRIVERS = [
    ("Climatic shocks", ""),
    ("Low agricultural production", ""),
    ("Economic crisis", ""),
    ("Displacement and returnee influx", ""),
    ("Conflict and insecurity", ""),
]
DRIVER_NOTES = []

# The report carries no formal "recommended citation" line; this is ASSEMBLED
# from its title page, in the form Sudan's has. Its author is given as IPC: the
# analysis is the South Sudan IPC Technical Working Group's, with the Famine
# Review Committee's conclusions (PDF page 1), not the Global Initiative's.
# Source: IPC South Sudan Report title page: "IPC ACUTE FOOD INSECURITY AND
# Source+: MALNUTRITION ANALYSIS", "JULY 2026-JULY 2027", "Published on 21 December
# Source+: 2026".
CITATION = ("IPC. 2026. South Sudan: IPC Acute Food "
            "Insecurity and Malnutrition Analysis, July 2026 - July 2027. "
            "Published 21 December 2026.")
# The day IPC published the analysis, in its license line's own format.
# Source: IPC South Sudan Report title page: "Published on 21 December 2026".
LICENSE_DATE = "21-12-2026"

# --- The analysis's three periods -----------------------------------------
# Source: IPC Mapping Tool Excel export, sheet "Analysis Overview" (export
# Source+: 2026-12-30): "Projected 2 (2027-04-01 to 2027-07-31)", "Projected 1
# Source+: (2026-12-01 to 2027-03-31)", "Current (2026-09-01 to 2026-11-30)".
IPC_PERIODS = [
    ("current", "Current", "Current: September - November 2026",
     "2026-09-01", "2026-11-30"),
    ("projected-1", "Projected 1", "Projected 1: December 2026 - March 2027",
     "2026-12-01", "2027-03-31"),
    ("projected-2", "Projected 2", "Projected 2: April - July 2027",
     "2027-04-01", "2027-07-31"),
]
# The map opens on December-March, the period Famine is projected in.
OPEN_PERIOD = "projected-1"
FOLDER_ORDER = ["projected-1", "projected-2", "current"]
PAGE_PERIOD = "projected-1"   # the period the Featured picture draws

# --- How the report maps the areas; the join holds the data to it ---------
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 8: "Five areas in
# Source+: Jonglei State are projected to deteriorate from AFI Phase 4 to Famine
# Source+: (IPC Phase 5): Akobo West, Nyirol and Uror residents and IDPs in Nyirol
# Source+: and Uror." PDF page 9: "The FRC recommends that the IPC TWG does not
# Source+: classify the three areas (Nyirol, Uror and Akobo West) for the period
# Source+: April to July 2027."
FAMINE_AREAS = ["Akobo West", "Nyirol", "Nyirol IDPs", "Uror", "Uror IDPs"]
MAPPED_NAMES = {
    "current": {FAMINE_RE: [], INADEQUATE: []},
    "projected-1": {FAMINE_RE: FAMINE_AREAS, INADEQUATE: []},
    "projected-2": {FAMINE_RE: [], INADEQUATE: FAMINE_AREAS},
}
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 8: "39 areas are
# Source+: expected to be in AFI Phase 4, 48 areas are likely to be in AFI Phase 3
# Source+: and eight will likely be classified in AFI Phase 2". PDF page 10: Phase
# Source+: 4 "is projected to increase to 60"; "The remaining 35 analysed areas are
# Source+: expected to be in AFI Phase 3, with no area classified in AFI Phase 2".
# Source+: PDF page 5: "62 areas are in AFI Phase 3, and six counties in Western
# Source+: Equatoria are in AFI Phase 2"; of "the 99 areas analysed ... 31 are
# Source+: classified in AFI Phase 4": the report counts Akobo as one county, and
# Source+: the data gives Akobo East and Akobo West, both in Phase 4, so 32 here.
MAPPED_COUNTS = {
    "current": {"phase2": 6, "phase3": 62, "phase4": 32},
    "projected-1": {"phase2": 8, "phase3": 48, "phase4": 39, FAMINE_RE: 5},
    "projected-2": {"phase3": 35, "phase4": 60, INADEQUATE: 5},
}

# --- Risk of Famine, by period (the files say "false" on every feature) ----
# The report's names and the one name each has in the data.
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 8: "Residents and
# Source+: IDPs in Akobo East face a risk of Famine." PDF page 10: "Under a
# Source+: reasonable worst-case scenario, during this period: residents and IDPs
# Source+: in Akobo East and displaced populations in Luakpiny/Nasir and Ulang in
# Source+: Upper Nile State face a risk of Famine." PDF pages 21 and 23: the
# Source+: analysis of each.
FAMINE_RISK_REPORT_TO_DATA = {
    "Akobo East residents": "Akobo East",
    "Akobo East IDPs": "Akobo IDPs",
    "Luakpiny/Nasir IDPs": "Luakpiny/Nasir IDPs",
    "Ulang IDPs": "Ulang IDPs",
}
FAMINE_RISK_BY_PERIOD = {
    "projected-1": ["Akobo East residents", "Akobo East IDPs"],
    "projected-2": list(FAMINE_RISK_REPORT_TO_DATA),
}
FAMINE_RISK_COUNTS = {"projected-1": 2, "projected-2": 4}

# ==========================================================================
#   SENTENCES THE PAGE AND THE MAP SHARE
# ==========================================================================
# The approved words, each once. El Nino is printed with its tilde.

SAY_CURRENT = (
    "Nearly %s people, %s, were in Phase 3 or above (Crisis or worse): %s in "
    "Phase 3 (Crisis), %s in Phase 4 (Emergency) and around %s in Phase 5 "
    "(Catastrophe)." % (CUR_PHASE3PLUS, CUR_PCT, CUR_PHASE3, CUR_PHASE4,
                        CUR_PHASE5))
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 4, the note: "20
# Source+: percent of residents in Nyirol ... are classified in IPC Phase 5
# Source+: (Catastrophe)". The Committee's report, PDF page 6: "Nyirol (resident
# Source+: and IDPs) is not classified in Famine (IPC Phase 5) between July and
# Source+: November 2026."; "the available evidence suggests mortality thresholds
# Source+: for Famine were not crossed in the current period". The phase and the
# Source+: 20 percent are in the Excel export too, and walk_steps() checks them.
SAY_NYIROL = (
    "No area was classified in Famine. In Nyirol County, 20 percent of the "
    "residents were already in Phase 5 (Catastrophe). The map still shows the "
    "county in Phase 4 (Emergency): by the evidence IPC had, deaths had not "
    "reached the level that defines Famine.")
SAY_P1 = (
    "IPC names this period Projected 1. Nearly %s people, %s, are expected to "
    "be in Phase 3 or above: %s in Phase 3 (Crisis), nearly %s in Phase 4 "
    "(Emergency) and %s in Phase 5 (Catastrophe)."
    % (P1_PHASE3PLUS, P1_PCT, P1_PHASE3, P1_PHASE4, P1_PHASE5))
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 1: "Nyirol, Uror,
# Source+: and Akobo West in Jonglei State are projected to face Famine (IPC Phase
# Source+: 5, with reasonable evidence) before the end of March 2027."
SAY_FAMINE = (
    "Nyirol, Uror and Akobo West, in Jonglei State, \"are projected to face "
    "Famine (IPC Phase 5, with reasonable evidence) before the end of March "
    "2027.\" They are striped on the map.")
SAY_P2 = (
    "IPC names this period Projected 2. It expects at least %s people, %s, in "
    "Phase 3 or above: nearly %s in Phase 4 (Emergency) and nearly %s in "
    "Phase 5 (Catastrophe)." % (P2_PHASE3PLUS, P2_PCT, P2_PHASE4, P2_PHASE5))
# Source: the Committee's report, PDF page 5: "the FRC considers improvement
# Source+: during April-July 2027 highly unlikely"; "However, given the volatility
# Source+: of the context and uncertainty surrounding future developments, the FRC
# Source+: recommends that the TWG does not classify the areas under review this
# Source+: period."
SAY_GRAY = (
    "Nyirol, Uror and Akobo West are gray. The Committee asked that they not "
    "be classified, \"given the volatility of the context and uncertainty "
    "surrounding future developments\". It considers improvement in this "
    "period \"highly unlikely\".")
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 9, the note:
# Source+: "population estimates from December 2026-March 2027 were retained as a
# Source+: reasonable approximation of the number of people facing acute food
# Source+: insecurity in Akobo, Nyirol and Uror during the second projection
# Source+: period (April-July 2027)".
SAY_KEPT = (
    "For these three, IPC keeps its December - March numbers of people \"as a "
    "reasonable approximation\".")
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 1: "Akobo East
# Source+: residents and internally displaced persons (IDPs) face a risk of Famine
# Source+: from December 2026 through July 2027, while displaced populations in
# Source+: Luakpiny/Nasir and Ulang (Upper Nile State) are also at risk during
# Source+: April-July 2027."
SAY_RISK = (
    "IPC writes that residents and internally displaced people in Akobo East "
    "\"face a risk of Famine from December 2026 through July 2027, while "
    "displaced populations in Luakpiny/Nasir and Ulang (Upper Nile State) are "
    "also at risk during April-July 2027.\"")
SAY_SYMBOL = ("On the map, each carries IPC's symbol, %s."
              % FAMINE_SYMBOL_WORDS)
# Source: IPC South Sudan Report, July 2026-July 2027, PDF pages 7 and 9, "Key for
# Source+: the Map": "Famine with Reasonable Evidence"; "Areas with inadequate
# Source+: evidence".
SAY_MARKINGS = (
    "Dark red with stripes is IPC's \"Famine with Reasonable Evidence\". Gray "
    "is IPC's \"Areas with inadequate evidence\".")
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 9 (and, with a
# Source+: small first letter, pages 4 and 7): the disclaimer under the map, whole.
SAY_BORDERS = (
    "IPC's note on borders: \"The administrative boundaries and names shown and "
    "the designations used on this map do not imply official endorsement or "
    "acceptance by the United Nations. Final boundary between the Republic of "
    "Sudan and the Republic of South Sudan has not yet been determined. Final "
    "status of Abyei area is not yet determined.\"")

# ==========================================================================
#   THE MAP'S WORDS
# ==========================================================================

MAP_DOCUMENT_NAME = "South Sudan Food Insecurity (IPC) -- three periods"
MAP_TITLE = "South Sudan: acute food insecurity, area by area"
INFO_LAT, INFO_LON = 7.4, 26.9    # placement only, clear of every dot
IDP_FOLDER = "Internally displaced persons (IDPs)"
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 1: "internally
# Source+: displaced persons (IDPs)" (part C of the words file, number 4).
IDP_POPUP_LINE = "Internally displaced persons (IDPs)."
IDP_KEY_WORDS = ("The small circles are the groups of displaced people, in "
                 "their phase color.")
KEY_EXTRA_ROWS = [(FAMINE_RE, "Famine with Reasonable Evidence"),
                  (INADEQUATE, "Areas with inadequate evidence")]
# Each is (the color, the words): SAY_MARKINGS above, one marking to a line.
KEY_EXTRA_LINES = [
    ("Dark red with stripes", "IPC's \"Famine with Reasonable Evidence.\""),
    ("Gray", "IPC's \"Areas with inadequate evidence.\"")]
KEY_CIRCLE = ("Small circle", "a group of displaced people, in its phase color.")
NOT_ANALYSED_LINE = ""     # every area is analysed in all three periods
MAP_NOTES = [SAY_BORDERS]


def area_notes(name, code):
    """More lines for one area's pop-up, in IPC's words only (Tony, Dec 29,
    2026, 22:20: "Keep to ipc words only."; part C, numbers 2 and 3)."""
    if name in MAPPED_NAMES[code][INADEQUATE]:
        # Source: IPC South Sudan Report, July 2026-July 2027, PDF pages 2 and
        # Source+: 10, whole; IPC's dashes between the months written as "-".
        return ["IPC: \"Given the volatile situation and significant "
                "uncertainty, the Famine Review Committee (FRC) recommended "
                "not classifying Nyirol, Uror and Akobo West during this "
                "period. However, population estimates from December "
                "2026-March 2027 were retained to approximate the number of "
                "people facing acute food insecurity in these areas in "
                "April-July 2027.\""]
    if name == "Nyirol" and code == "current":
        # Source: the Committee's report, PDF page 6: "The FRC considers that the
        # Source+: available evidence suggests mortality thresholds for Famine
        # Source+: were not crossed in the current period."
        return ["IPC's Famine Review Committee: \"the available evidence "
                "suggests mortality thresholds for Famine were not crossed in "
                "the current period.\""]
    return []


def famine_risk_lines(code):
    """The period folder's lines on Risk of Famine: the page's own."""
    if not FAMINE_RISK_BY_PERIOD.get(code):
        return []
    return [SAY_RISK, SAY_SYMBOL]


def period_lines(code, joined):
    """The national lines for one period: the page's own sentences."""
    return {"current": [SAY_CURRENT, SAY_NYIROL],
            "projected-1": [SAY_P1, SAY_FAMINE],
            "projected-2": [SAY_P2, SAY_GRAY, SAY_KEPT]}[code]


# ==========================================================================
#   THE PAGE
# ==========================================================================

# Tony's public Google Earth project "South Sudan", made from this file and
# given by him on Dec 30, 2026. With no link the build refuses to write the
# page.
GE_PROJECT_URL = ("https://earth.google.com/earth/d/"
                  "13_UUNjJzAtDLDE00_xmY0FzC6zVhNHEy?usp=sharing")
# The button's two views: latitude, longitude, distance in metres. OURS, a
# drawing choice. The computer's was opened signed out on Dec 30, 2026: the
# whole country in view and clear of the list. The phone's was worked out by
# the coordinating session from Tony's screenshots of the same day; the first
# one, by Sudan's proportions (4.1, 29.4, 4650000), cut off the country east
# of about 34.7 degrees.
GE_VIEW_COMPUTER = ("7.9", "27.5", "3000000")
GE_VIEW_PHONE = ("3.9", "30.05", "6000000")
# The project, as Google Earth writes it in its own address (Tony's, Dec 30).
GE_VIEW_DATA = ("CgRCAggBMikKJwolCiExM19VVU5qSnpBdERMREUwMF94bVkwRnpDNnpWaE5I"
                "RXkgAToDCgEwQgIIAEoICIqduI4EEAE")

# IPC's own page for this analysis, the authority; read December 29, 2026.
IPC_MAP_URL = ("https://www.ipcinfo.org/ipc-country-analysis/details-map/"
               "en/c/1165514/?iso3=SSD")
# The Committee's report's address, read on December 29, 2026. The two
# countries' reports' addresses are in scenarios_food_insecurity.py.
IPC_COMMITTEE_URL = ("https://www.ipcinfo.org/fileadmin/user_upload/ipcinfo/"
                     "docs/IPC_Famine_Review_Committee_Report_South_Sudan_"
                     "Dec_2026.pdf")
# The footer's source lines: a string is plain words, a pair is a link,
# (address, the link's words).
SOURCE_LINKS = [
    ["Report: ", (IPC_REPORT_URLS["ssd"], "IPC's report (PDF)")],
    ["Source for the Famine projection: ",
     (IPC_COMMITTEE_URL,
      "IPC's Famine Review Committee, December 21, 2026 (PDF)")],
    # Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 37: the
    # Source+: quotation in WHAT_IPC_IS, in the engine.
    ["Source for what IPC is: ",
     (IPC_REPORT_URLS["sdn"], "IPC's report on Sudan"),
     ", page 37 (PDF), and ", IPC_PARTNERS_LINK, "."],
]
RELATION_NOT_SHOWN = [
    "IPC's food-assistance symbols.",
    "The evidence levels for the two projections.",
    # Tony, December 30, 2026: his words, for South Sudan's page alone.
    # Source: IPC South Sudan Report, July 2026-July 2027 (publ. 2026-12-21),
    # which prints both analyses, food insecurity and malnutrition.
    "Acute malnutrition, which IPC classifies separately, in the same report.",
    # Source: ABYEI_PEOPLE above, the report's PDF page 4.
    "The Abyei area. IPC's figures do not include the %s people living "
    "there." % ABYEI_PEOPLE,
]
PAGE_NOTES = [SAY_BORDERS]
PAGE_TITLE = "South Sudan: acute food insecurity (IPC) - Paloma's Orrery"
PAGE_SUB = ("IPC's analysis of South Sudan, September 2026 - July 2027, in "
            "eight steps.")
IPC_PAGE_WORDS = "IPC's page on South Sudan"
IPC_MAP_WORDS = "IPC's map of South Sudan"
TEASER = None              # no Plotly teaser for this country

PICTURES = [
    {"key": "key"},
    {"key": "current", "period": "current"},
    {"key": "december", "period": "projected-1", "box": True},
    {"key": "closer", "period": "projected-1", "close": True, "labels": True},
    {"key": "hidden", "period": "projected-1", "close": True, "dots": True,
     "labels": True},
    {"key": "april", "period": "projected-2"},
    {"key": "risk", "period": "projected-2", "close": True, "famine": True,
     "labels": True},
]
# Drawing choices, in degrees: how far above its point the pictures set IPC's
# symbol and its X, and the space around the close-up's areas.
SYMBOL_LIFT, SYMBOL_X_LIFT = 0.17, 0.14
WHOLE_SYMBOL_LIFT, WHOLE_SYMBOL_X_LIFT = 0.26, 0.215   # the whole country
PICTURE_LINE = ("#FFFFFF", 0.9)      # the pictures' borders, light as IPC's
# IPC's file draws Akoka whole on top of Baliet; painted twice, Akoka would
# look like a darker phase. Baliet is drawn without it.
CUT_OUT = {"Baliet": "Akoka"}
NO_STATE_LINE = {}                  # every area's pop-up names its state
POINT_AT_CENTRE = True               # a dot stands at its area's centre
# Source: our choice, a drawing value: the space, in degrees, around the
# close-up's areas. It states nothing about South Sudan.
CLOSE_UP_PAD = 0.8
# The names written on each close-up: the areas its step names.
PICTURE_LABELS = {
    "closer": ["Nyirol", "Uror", "Akobo West"],
    "hidden": ["Pibor", "Nyirol", "Akobo East", "Luakpiny/Nasir", "Rubkona"],
    "risk": ["Akobo East", "Luakpiny/Nasir", "Ulang"],
}
LABEL_DROP = 0.2           # degrees below the point, clear of dot and symbol
# (picture, name): (degrees east, degrees north) where that would cover a mark
LABEL_MOVES = {("closer", "Akobo West"): (0.0, 0.0),
               ("hidden", "Luakpiny/Nasir"): (0.0, 0.2),
               ("risk", "Luakpiny/Nasir"): (0.0, 0.36)}


def in_close_up(area):
    """The close-ups' one frame: every area with people in Phase 5 in
    December-March."""
    return bool(area["periods"]["projected-1"]["phase_pop"][5])


def picture_labels(joined, key):
    """(label, lon, lat) under each named area's point."""
    out = []
    for name in PICTURE_LABELS[key]:
        lon, lat = dot_point(joined["areas"][name])
        dx, dy = LABEL_MOVES.get((key, name), (0.0, -LABEL_DROP))
        out.append((name, lon + dx, lat + dy))
    return out


# --------------------------------------------------------------------------
#   The guided walk: part A of the words file, to the letter
# --------------------------------------------------------------------------

def _check_the_words(joined):
    """Every sentence below that states a fact about the data, held to it.
    Stops the build, naming what differs."""
    areas = joined["areas"]
    wrong = []

    def want(what, got, expected):
        if got != expected:
            wrong.append("%s: %r in the data, %r on the page"
                         % (what, got, expected))

    camps = [n for n in areas if areas[n]["kind"] == "camp"]
    want("groups of displaced people", len(camps), IDP_GROUPS)
    # Akobo is one county of the 79 and two areas in the data, East and West.
    want("counties", len(areas) - len(camps) - 1, COUNTIES)
    for code, *_rest in IPC_PERIODS:
        want("areas analysed, " + code, len(joined["analysed"][code]),
             len(areas))
    nyirol = areas["Nyirol"]["periods"]["current"]
    want("Nyirol's phase, current", nyirol["mapping"], "phase4")
    want("Nyirol's percent in Phase 5, current",
         round(nyirol["phase_pct"][5] * 100), 20)
    p1 = {n: a["periods"]["projected-1"] for n, a in areas.items()}
    want("Pibor's phase, Dec-Mar", p1["Pibor"]["mapping"], "phase4")
    want("Pibor's percent in Phase 5, Dec-Mar",
         round(p1["Pibor"]["phase_pct"][5] * 100), 10)
    for n in ("Pibor", "Nyirol"):
        want("%s's people in Phase 5, Dec-Mar, to the nearest thousand" % n,
             round(p1[n]["phase_pop"][5], -3), 25000)
    want("areas with people in Phase 5 under the color of Phase 4, Dec-Mar",
         sorted(n for n in p1 if p1[n]["phase_pop"][5]
                and p1[n]["mapping"] == "phase4"),
         sorted(["Pibor", "Akobo East", "Luakpiny/Nasir", "Akobo IDPs",
                 "Luakpiny/Nasir IDPs", "Rubkona IDPs"]))
    for n in FAMINE_AREAS:
        want("%s's people in Phase 5, Apr-Jul" % n,
             areas[n]["periods"]["projected-2"]["phase_pop"][5],
             p1[n]["phase_pop"][5])
    if wrong:
        raise ValueError("walk: the words and the data differ:\n  %s"
                         % "\n  ".join(wrong))


def walk_steps(joined):
    """The walk's first seven steps: a list of dicts with "title", "picture"
    (a key in PICTURES), "alt" and "paras" (plain sentences; the page escapes
    them). The eighth, about this map, is built by the generator."""
    _check_the_words(joined)
    phase4 = {code: MAPPED_COUNTS[code]["phase4"]
              for code in ("projected-1", "projected-2")}
    steps = []

    # 1. The phases, and IPC's two other markings.
    steps.append({
        "title": "What this map shows",
        "picture": "key",
        "alt": ("IPC's key: %s; dark red with white stripes, Famine with "
                "Reasonable Evidence; and gray, areas with inadequate "
                "evidence."
                % "; ".join("Phase %d %s, %s" % (pv, PHASE_KEY_NAMES[pv],
                                                 PHASE_COLOR_WORDS[pv])
                            for pv in range(1, 6))),
        "paras": [
            "These maps show IPC's analysis of acute food insecurity in South "
            "Sudan, area by area, for three periods from September 2026 to "
            "July 2027.",
            "IPC places each area in one of five phases, each with its "
            "color: %s." % "; ".join(
                "Phase %d %s, %s" % (pv, "Famine" if pv == 5
                                     else PHASE_LABELS[pv],
                                     PHASE_COLOR_WORDS[pv])
                for pv in range(1, 6)),
            "Two more markings appear here. " + SAY_MARKINGS,
            # Source: IPC South Sudan Report, July 2026-July 2027, PDF page 7,
            # Source+: "Key for the Map": "mapped Phase represents highest
            # Source+: severity affecting at least 20% of the population".
            "IPC's key for the map: \"mapped Phase represents highest "
            "severity affecting at least 20% of the population.\" So an "
            "area's color can hide people in a worse phase. Step 5 shows "
            "where.",
            # Source: IPC South Sudan Report, July 2026-July 2027, PDF page 45:
            # Source+: "For famine classification, area needs to have extreme
            # Source+: critical levels of acute malnutrition and mortality."
            "Phase 5 has two names in IPC's report: an area is classified "
            "Phase 5 (Famine), and people are classified Phase 5 "
            "(Catastrophe). For Famine, IPC says an area also \"needs to have "
            "extreme critical levels of acute malnutrition and mortality.\"",
        ],
    })

    # 2. September - November 2026 (IPC: Current).
    steps.append({
        "title": "September - November 2026",
        "picture": "current",
        "alt": ("Map of South Sudan, September - November 2026: every area "
                "colored by its IPC phase, and small circles for the groups "
                "of displaced people."),
        "paras": [
            # Source: TOTAL_POP, COUNTIES and IDP_GROUPS above, the report's
            # Source+: PDF pages 1 and 4.
            "IPC names this period Current. The analysis covered %s people: "
            "the residents of %d counties, and %d groups of internally "
            "displaced people (IDPs)." % (TOTAL_POP, COUNTIES, IDP_GROUPS),
            SAY_CURRENT,
            SAY_NYIROL,
            IDP_KEY_WORDS,
        ],
    })

    # 3. December 2026 - March 2027 (IPC: Projected 1).
    steps.append({
        "title": "December 2026 - March 2027",
        "picture": "december",
        "alt": ("Map of South Sudan, December 2026 - March 2027: areas "
                "colored by phase; Nyirol, Uror and Akobo West dark red with "
                "white stripes; a dashed box around the area shown closer."),
        "paras": [
            "This period ends on %s." % period_end_words(IPC_PERIODS,
                                                         "projected-1"),
            SAY_P1,
            SAY_FAMINE,
            # Source: IPC South Sudan Report, July 2026-July 2027, PDF page 1:
            # Source+: "Conflict and displacement, a prolonged El Nino-induced
            # Source+: dry spell, and a protracted economic crisis, combined
            # Source+: with declining humanitarian assistance and access
            # Source+: constraints, are driving a sharp deterioration".
            "IPC says conditions are worsening because of conflict and "
            "displacement, a long dry spell brought by El Ni\u00f1o, and an "
            "economic crisis, together with declining humanitarian assistance "
            "and limits on access.",
            # Source: IPC South Sudan Report, July 2026-July 2027, PDF page 8:
            # Source+: "the harvest and post-harvest period is not expected to
            # Source+: bring a seasonal improvement".
            "IPC says \"the harvest and post-harvest period is not expected "
            "to bring a seasonal improvement\".",
            "The dashed box marks the area shown closer in the next two "
            "steps.",
        ],
    })

    # 4. Where Famine is projected (Projected 1, closer in).
    steps.append({
        "title": "Where Famine is projected",
        "picture": "closer",
        "alt": ("Close-up, December 2026 - March 2027: Nyirol, Uror and Akobo "
                "West, named, dark red with white stripes; the areas around "
                "them in their phase colors."),
        "paras": [
            "Closer in: Nyirol, Uror and Akobo West, December 2026 - March "
            "2027.",
            # Source: the Committee's report, PDF pages 6, 7, 8 and 10: not
            # Source+: classified in Famine "between July and November 2026".
            "IPC's Famine Review Committee, which reviews such findings "
            "independently, looked at these areas. It did not classify them "
            "in Famine between July and November 2026.",
            # Source: the Committee's report, PDF page 4: "The FRC projects
            # Source+: Famine (IPC Phase 5) in Nyirol, Uror and Akobo West before
            # Source+: the end of March 2027, as acute food insecurity, acute
            # Source+: malnutrition and mortality are expected to deteriorate
            # Source+: further, surpassing all Famine thresholds."
            "It projects Famine there before the end of March 2027, \"as "
            "acute food insecurity, acute malnutrition and mortality are "
            "expected to deteriorate further, surpassing all Famine "
            "thresholds.\"",
            # Source: the Committee's report, PDF page 4, the two quotations.
            "The Committee says conditions there are driven by \"severe "
            "drought, armed conflict, displacement, disrupted markets, and "
            "the collapse of essential health and water, sanitation, and "
            "hygiene (WASH) services.\"",
            "It says humanitarian assistance \"is unlikely to reach the scale "
            "required\".",
        ],
    })

    # 5. Hidden under the colors (Projected 1, the Phase 5 dots).
    steps.append({
        "title": "Hidden under the colors",
        "picture": "hidden",
        "alt": ("Close-up, December 2026 - March 2027, with Pibor, Nyirol, "
                "Akobo East, Luakpiny/Nasir and Rubkona named: areas in their "
                "phase colors, and dark red dots, larger for more people, "
                "where IPC counts people in Phase 5 (Catastrophe)."),
        "paras": [
            "The picture shows December 2026 - March 2027.",
            "Each dark red dot marks the people IPC counts in Phase 5 "
            "(Catastrophe) in one area; a larger dot means more people.",
            # Source: IPC South Sudan Report, July 2026-July 2027, PDF page 8:
            # Source+: "Pibor (25,000), Nyirol (25,000)"; the 10 percent and the
            # Source+: phase are the Excel export's, checked above.
            "In Pibor, IPC counts about 25,000 people in Phase 5 "
            "(Catastrophe), as many as in Nyirol. They are 10 percent of "
            "Pibor's people, so the map shows Pibor in Phase 4 (Emergency).",
            "In five more areas, too, IPC counts people in Phase 5 "
            "(Catastrophe) while the map shows Phase 4 (Emergency): Akobo "
            "East and Luakpiny/Nasir, and the displaced people in Akobo East, "
            "Luakpiny/Nasir and Rubkona.",
        ],
    })

    # 6. April - July 2027, the lean season (IPC: Projected 2).
    steps.append({
        "title": "April - July 2027, the lean season",
        "picture": "april",
        "alt": ("Map of South Sudan, April - July 2027: areas colored by "
                "phase; Nyirol, Uror and Akobo West gray."),
        "paras": [
            SAY_P2,
            # Source: IPC South Sudan Report, July 2026-July 2027, PDF page 8:
            # Source+: "39 areas are expected to be in AFI Phase 4"; PDF page 41:
            # Source+: "the 60 areas projected in Emergency (AFI Phase 4)"; both
            # Source+: are MAPPED_COUNTS above.
            "The number of areas in Phase 4 (Emergency) rises from %d in "
            "December - March to %d."
            % (phase4["projected-1"], phase4["projected-2"]),
            SAY_GRAY,
            SAY_KEPT,
        ],
    })

    # 7. Risk of Famine (Projected 2, where all four stand).
    steps.append({
        "title": "Risk of Famine",
        "picture": "risk",
        "alt": ("Close-up, April - July 2027: IPC's Risk of Famine symbol, "
                "%s, on Akobo East, and on the displaced people in Akobo "
                "East, Luakpiny/Nasir and Ulang." % FAMINE_SYMBOL_WORDS),
        "paras": [
            "The picture shows April - July 2027.",
            SAY_RISK,
            # Source: IPC South Sudan Report, July 2026-July 2027, PDF pages 21
            # Source+: and 23: "under a reasonable worst-case scenario"; "This is
            # Source+: a conditional statement, not an IPC Famine classification."
            "IPC states each of these \"under a reasonable worst-case "
            "scenario.\" It calls each \"a conditional statement\", not a "
            "Famine classification.",
            SAY_SYMBOL,
        ],
    })
    return steps
