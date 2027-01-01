"""
scenarios_food_insecurity_sdn.py - Sudan's facts and words for the IPC acute
food-insecurity layer: read by food_insecurity_generator.py.

Everything on Sudan's map and page that is Sudan's alone lives here, each
figure and quotation beside its # Source line: the IPC files, the periods, the
national figures (TRANSCRIBED from IPC's report, NEVER summed), the Risk of
Famine list, the drivers, the addresses, the Google Earth views, the pictures
to draw, and every sentence of the walk. The generator keeps what every
country shares: the reading, the join, the map file, the drawing, the page's
frame and the checks (Tony: "The engine should be centralized and the
scenarios connect to it.").

The names a country's module must have are listed in the generator's
load_country(). Moved out of the generator on December 30, 2026 (L-070), with
the page, its seven pictures and the map's doc.kml byte-identical before and
after.

Role: scenario
Domain: earth_science

Module updated: December 30, 2026 with Anthropic's Claude Opus 5.6 (part G of
the words file: what a first-time reader needed)
Module updated: December 31, 2026 with Anthropic's Claude Opus 5.6 (part H of
the words file: after two outside readers; part I: the two Abyei areas, whose
pop-ups name no state, and say in IPC's words why)
"""
import os

from food_insecurity_generator import (
    CAUSAL_RESTRAINT, DATA_DIR, FAMINE_RISK_WORDS, FAMINE_SYMBOL_WORDS,
    IPC_PARTNERS_LINK, NOT_ANALYSED, PHASE_COLOR_WORDS, PHASE_KEY_NAMES,
    PHASE_LABELS, TWENTY_PCT_RULE, dot_point, no_area_mapped_famine,
    outer_rings, period_end_words, ring_area_centroid, state_name)
from scenarios_food_insecurity import IPC_REPORT_URLS

SCENARIO_ID = "food_insecurity_sdn"
COUNTRY = "Sudan"
# The IPC Mapping Tool's GeoJSON export of 2026-11-13: outlines and points.
# It replaces the export of 2026-06-22, whose phase counts in 181 of 228
# features add up to more than the area's population (L-001, Nov 2026).
GEOJSON = os.path.join(DATA_DIR, "IPC_SD_A_87143417_2026-11-13.geojson")
# The IPC Mapping Tool's Excel export of the same analysis: all three periods,
# area by area (L-001, Nov 2026). Read at run time by read_ipc_excel().
EXCEL = os.path.join(
    DATA_DIR,
    "IPC_SD_Acute_Food_Insecurity_Analysis___SD_February_2026_2026-11-13.xlsx")

# --- National headline figures (TRANSCRIBED from the report, NEVER summed) --
# A naive polygon sum over-counts (IDP settlements overlap host localities), so
# these come from the report TEXT, not from the GeoJSON.
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027, Country-wide Analysis
# Source+: (Feb-May 2026), PDF page 8: "covering the total population of Sudan (47.5 million)";
# Source+: "nearly 19.5 million people are classified in IPC Phase 3 or above for the
# Source+: current period, including over 5 million people in IPC Phase 4 (Emergency)";
# Source+: "nearly 135,000 people are classified in IPC Phase 5 (Catastrophe)".
NATL_TOTAL_POP = "47.5 million"         # total population of Sudan analysed
NATL_PHASE3PLUS = "19.5 million"        # IPC Phase 3 or above, current period
NATL_PHASE4 = "5 million"               # IPC Phase 4 (Emergency), current period
NATL_PHASE5_CATASTROPHE = "135,000"     # IPC Phase 5 (Catastrophe), current period

# --- Projected 1 (June-September 2026), TRANSCRIBED, never summed ----------
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 22: "Around 2.2
# Source+: million people are expected to experience Emergency (IPC Phase 4)
# Source+: conditions in these areas between June and September 2026, while a
# Source+: further 3.1 million will likely be in Crisis (IPC Phase 3)"; "increasing
# Source+: to 5.6 million people during the lean season, corresponding to 67 percent
# Source+: of the analysed population"; Catastrophe (IPC Phase 5) "from nearly
# Source+: 135,000 people in February-May to nearly 200,000 people in June-September".
P1_PHASE3PLUS = "5.6 million"
P1_PHASE3PLUS_PCT = "67 percent"
P1_PHASE4 = "2.2 million"
P1_PHASE3 = "3.1 million"
P1_PHASE5 = "200,000"                   # "nearly 200,000"

# --- Projected 2 (October 2026-January 2027), TRANSCRIBED ------------------
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 28: "an estimated
# Source+: 4.9 million people (59 percent of the analysed population) will remain in
# Source+: Crisis or worse conditions (IPC Phase 3 or above). This includes over
# Source+: 71,000 people in Catastrophe (IPC Phase 5), 1.7 million in Emergency (IPC
# Source+: Phase 4), and 3 million in Crisis (IPC Phase 3)."
P2_PHASE3PLUS = "4.9 million"
P2_PHASE3PLUS_PCT = "59 percent"
P2_PHASE4 = "1.7 million"
P2_PHASE3 = "3 million"
P2_PHASE5 = "71,000"                    # "over 71,000"

# --- The projections' coverage (both periods), TRANSCRIBED -----------------
# Their numbers describe these 56 areas, never all of Sudan.
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF pages 22 and 28,
# Source+: Methodological note: "56 areas out of 195 units of analysis of Sudan
# Source+: (including both settled localities and concentrations of IDP
# Source+: populations) are covered, equivalent to nearly 8.3 million people out of
# Source+: the total population of Sudan (47.5 million)."
PROJ_AREAS = "56"
PROJ_UNITS = "195"
PROJ_POP = "8.3 million"
COVERAGE_LINE = ("IPC's projection covers %s areas out of %s units of "
                 "analysis of Sudan, equivalent to nearly %s people out of "
                 "the total population of Sudan (%s). Its numbers describe "
                 "those %s areas, not all of Sudan."
                 % (PROJ_AREAS, PROJ_UNITS, PROJ_POP, NATL_TOTAL_POP,
                    PROJ_AREAS))
# Transcribed, no numeric token. Source: IPC Sudan Special Report, Feb
# 2026-Jan 2027, PDF page 1: "A full nationwide projection analysis was not
# possible due to data gaps."
NO_NATIONWIDE_PROJECTION = ("A full nationwide projection analysis was not "
                            "possible due to data gaps.")
# Composed from the coverage constants above, for an area outside the 56; then
# IPC's reason (Tony, Dec 31, 2026, night: "we should clarify that in the card").
NOT_IN_PROJECTION_LINE = ("IPC's projection for this period covers %s of "
                          "the %s units of analysis; this area is not one "
                          "of them. IPC: \"%s\""
                          % (PROJ_AREAS, PROJ_UNITS, NO_NATIONWIDE_PROJECTION))
# Transcribed verbatim, no numeric token.
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 1: "Caution is
# Source+: therefore advised when comparing figures across analysis periods, as
# Source+: geographic coverage differs significantly."
COMPARE_CAUTION = ("IPC: \"Caution is therefore advised when comparing "
                   "figures across analysis periods, as geographic coverage "
                   "differs significantly.\"")

# --- KEY DRIVERS (transcribed verbatim from the report; IPC's voice only) ---
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027, "KEY DRIVERS" section
# Source+: (page 6). Wording lifted verbatim; smart quotes/dashes normalized to ASCII.
DRIVERS = [
    ("Conflict",
     "With no peace settlement in sight, three years of conflict continue to "
     "drive extreme levels of acute food insecurity and malnutrition. The "
     "destruction of infrastructure and goods indispensable for survival has "
     "continued and intensified."),
    ("Displacement and immobility",
     "Widespread displacement persists, especially in active conflict areas. "
     "Many civilians remain trapped or have sought refuge in remote areas "
     "deprived of services and assistance, placing them at heightened risk of "
     "Famine."),
    ("High food prices",
     "Supply chain disruptions, input shortages, reduced agricultural "
     "production and missed planting seasons have led to sustained increases "
     "in food prices, leaving many families unable to afford basic food items."),
    # Source: the letters spelled out as IPC spells them in the Famine Review
    # Source+: Committee's report on South Sudan, December 2026: "health and water,
    # Source+: sanitation, and hygiene (WASH) services".
    ("Collapse of health and WASH (water, sanitation, and hygiene) systems",
     "The war has devastated basic health and water infrastructure and "
     "services, with an estimated 40 percent of health facilities "
     "non-functional, accelerating nutritional deterioration."),
    ("Limited humanitarian access",
     "Severe and persistent access constraints remain a defining feature of the "
     "crisis. Large portions of populations in need remain unreachable, "
     "particularly in Greater Kordofan and parts of Greater Darfur."),
]

# IPC's own naming of the Middle East fuel/food/fertilizer channel (transcribed;
# the reader makes the Hormuz connection -- we never author the linkage).
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027 (Key Messages): the
# Source+: ongoing conflict in the Middle East "contributing to higher fuel, food, and
# Source+: fertilizer prices. The impacts of the Middle East crisis on Sudan are likely
# Source+: to intensify in the near and medium term."
MIDDLE_EAST_LINE = ("The ongoing conflict in the Middle East, \"contributing to "
                    "higher fuel, food, and fertilizer prices.\" IPC says the "
                    "impacts are likely to intensify in the near and medium "
                    "term.")

# The report carries no formal "recommended citation" line; this is ASSEMBLED
# from the report's title page facts (publisher, title, dates) -- see handoff.
# Source: IPC Sudan Special Report title page (IPC Global Initiative; "IPC Acute
# Source+: Food Insecurity Analysis February 2026-January 2027"; published 3 June 2026).
CITATION = ("IPC Global Initiative. 2026. Sudan: IPC Acute Food Insecurity "
            "Analysis, February 2026 - January 2027 (Special Report). "
            "Published 3 June 2026.")

# --- The analysis's three periods (L-001, Nov 2026) -----------------------
# (code, the Excel's column prefix, IPC's own name and dates). The codes are
# the GeoJSON header's period_code values.
# Source: IPC Mapping Tool Excel export, sheet "Analysis Overview" (export
# Source+: 2026-11-13): "Projected 2 (2026-10-01 to 2027-01-31)", "Projected 1
# Source+: (2026-06-01 to 2026-09-30)", "Current (2026-02-01 to 2026-05-31)".
IPC_PERIODS = [
    ("current", "Current", "Current: February - May 2026",
     "2026-02-01", "2026-05-31"),
    ("projected-1", "Projected 1", "Projected 1: June - September 2026",
     "2026-06-01", "2026-09-30"),
    ("projected-2", "Projected 2", "Projected 2: October 2026 - January 2027",
     "2026-10-01", "2027-01-31"),
]

# --- Risk of Famine, by period (the files carry no flag) ------------------
# The report's names, transcribed in its order, and the one name each has in
# the data. "El Fasher" is "Al Fasher" in the data; "... IDP settlement" is
# "... IDPs"; Um Durein's camp is spelled with two spaces in the data.
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 26, "RISK OF
# Source+: FAMINE": "These include At Tina locality, At Tina IDP settlement, El
# Source+: Fasher locality, Kernoi locality, Tawila IDP settlement, Um Baru locality,
# Source+: Um Baru IDP settlement (North Darfur), Dilling locality, Kadugli
# Source+: locality, Kadugli IDP settlement, Al Buram locality, Al Buram IDP
# Source+: settlement, Um Durein IDP settlement (South Kordofan), and Beliel
# Source+: locality (South Darfur)." October-January: "all the areas at risk of
# Source+: Famine in June-September 2026 will remain at risk, except for Beliel".
FAMINE_RISK_REPORT_TO_DATA = {
    "At Tina locality": "At Tina",
    "At Tina IDP settlement": "At Tina IDPs",
    "El Fasher locality": "Al Fasher",
    "Kernoi locality": "Kernoi",
    "Tawila IDP settlement": "Tawila IDPs",
    "Um Baru locality": "Um Baru",
    "Um Baru IDP settlement": "Um Baru IDPs",
    "Dilling locality": "Dilling",
    "Kadugli locality": "Kadugli",
    "Kadugli IDP settlement": "Kadugli IDPs",
    "Al Buram locality": "Al Buram",
    "Al Buram IDP settlement": "Al Buram IDPs",
    "Um Durein IDP settlement": "Um Durein  IDPs",
    "Beliel locality": "Beliel",
}
FAMINE_RISK_BY_PERIOD = {
    "projected-1": list(FAMINE_RISK_REPORT_TO_DATA),
    "projected-2": [n for n in FAMINE_RISK_REPORT_TO_DATA
                    if n != "Beliel locality"],
    # "current": no list in this report for February-May (gap, L-001).
    # PDF page 1 reads "between February and May 2026, and 14 areas face a
    # risk of Famine" but names none; the report's only list of 14 (page 26)
    # and its summary (page 3) are for June-September. So nothing is drawn
    # for February-May (checked Nov 14, 2026).
}
# The report's own counts of those lists; the join checks the lists against
# them. IPC's words for the designation are carried as written.
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 26: "a risk of
# Source+: Famine has been identified in 14 areas ... under a reasonable worst-case
# Source+: scenario"; "Therefore, 13 areas and IDP settlements are confirmed with a
# Source+: risk of Famine during this period" (October 2026-January 2027).
FAMINE_RISK_COUNTS = {"projected-1": 14, "projected-2": 13}
# No area of Sudan carries a marking other than a phase or "not analysed", and
# the report prints no count of areas by phase to hold the map to.
MAPPED_NAMES = {}
MAPPED_COUNTS = {}
# The day IPC published the analysis, in its license line's own format.
# Source: IPC Sudan Special Report title page: "Published 3 June 2026".
LICENSE_DATE = "03-06-2026"

# The period that opens visible (Tony's ruling, Nov 13, 2026: one file,
# opening on October-January). The other two arrive switched off.
OPEN_PERIOD = "projected-2"
# Folder order in the list: the visible period first, then back in time.
FOLDER_ORDER = ["projected-2", "projected-1", "current"]
PAGE_PERIOD = "projected-2"   # the period the Featured picture draws

# ==========================================================================
#   THE MAP'S WORDS
# ==========================================================================

MAP_DOCUMENT_NAME = "Sudan Food Insecurity (IPC) -- three periods"
MAP_TITLE = "Sudan: acute food insecurity, area by area"
INFO_LAT, INFO_LON = 15.5, 32.5   # placement only, near Khartoum
IDP_FOLDER = "IDP settlements (camps)"
IDP_POPUP_LINE = "IDP settlement (a camp for internally displaced people)"
KEY_CIRCLE = ("Small circle", "a camp for displaced people, in its phase color.")
# The key picture's rows after the five phases, and the "i" pop-up's lines.
KEY_EXTRA_ROWS = [("not_analysed", "Not analyzed")]
# Each is (the color, the words); IPC's sentence whole, as transcribed above.
KEY_EXTRA_LINES = [
    ("White", "not analyzed. From June 2026 to January 2027, IPC says: \"%s\""
     % NO_NATIONWIDE_PROJECTION)]
NOT_ANALYSED_LINE = NOT_IN_PROJECTION_LINE
# The "i" pop-up's lines after the drivers, and before the source.
DRIVER_NOTES = [MIDDLE_EAST_LINE]
MAP_NOTES = []
PAGE_NOTES = []


def area_notes(name, code):
    """More lines for one area's pop-up; Sudan has none."""
    return []


def famine_risk_lines(code):
    """The period folder's line on Risk of Famine. The words approved by
    Tony, Dec 29, 2026 (L-001): the list is IPC's."""
    n = len(FAMINE_RISK_BY_PERIOD.get(code, []))
    if not n:
        return []
    return ["IPC lists %s areas and IDP settlements at %s. Each says so in "
            "its pop-up." % (n, FAMINE_RISK_WORDS)]


def compose_framing_text():
    """The Current period's framing sentences. Numeric tokens are the
    sourced NATL_* constants and TWENTY_PCT_RULE above.

    C1 -- mapped-vs-population reconciliation (the hidden Catastrophe).
    C2 -- IPC's mapped-phase rule (TWENTY_PCT_RULE, IPC verbatim clause).
    C3 -- the closing line (CAUSAL_RESTRAINT).
    """
    c1 = ("No area is mapped Phase 5 (Famine), but about %s people are in "
          "Phase 5 (Catastrophe), concentrated in North Darfur, South Darfur "
          "and South Kordofan." % NATL_PHASE5_CATASTROPHE)
    national = ("Sudan, current period (February - May 2026): of %s people "
                "analyzed, about %s are in IPC Phase 3 or above (Crisis or "
                "worse), including over %s in Phase 4 (Emergency)."
                % (NATL_TOTAL_POP, NATL_PHASE3PLUS, NATL_PHASE4))
    return {"national": national, "c1": c1, "c2": TWENTY_PCT_RULE,
            "c3": CAUSAL_RESTRAINT}


def period_lines(code, joined):
    """The national lines for one period, as plain sentences, in IPC's
    numbers (transcribed constants; never summed from the areas)."""
    no_p5_area = not any(a["periods"][code]["phase_value"] == 5
                         for a in joined["areas"].values())
    if code == "current":
        f = compose_framing_text()
        lines = [f["national"]]
        if no_p5_area:
            lines.append(f["c1"])
        return lines
    if code == "projected-1":
        lines = [
            "June - September 2026, the lean season, in the %s areas IPC "
            "analyzed: %s people, %s of the analyzed population, in IPC "
            "Phase 3 or above (Crisis or worse). Around %s are expected in "
            "Phase 4 (Emergency) and a further %s in Phase 3 (Crisis)."
            % (PROJ_AREAS, P1_PHASE3PLUS, P1_PHASE3PLUS_PCT, P1_PHASE4,
               P1_PHASE3),
        ]
        p5 = "nearly %s" % P1_PHASE5
    else:
        lines = [
            "October 2026 - January 2027, the harvest season, in the %s "
            "areas IPC analyzed: an estimated %s people, %s of the analyzed "
            "population, in IPC Phase 3 or above (Crisis or worse), "
            "including %s in Phase 4 (Emergency) and %s in Phase 3 (Crisis)."
            % (PROJ_AREAS, P2_PHASE3PLUS, P2_PHASE3PLUS_PCT, P2_PHASE4,
               P2_PHASE3),
        ]
        p5 = "over %s" % P2_PHASE5
    if no_p5_area:
        lines.append("No area is mapped Phase 5 (Famine) in this period, but "
                     "IPC expects %s people in Phase 5 (Catastrophe)." % p5)
    else:
        lines.append("IPC expects %s people in Phase 5 (Catastrophe)." % p5)
    lines.append(COVERAGE_LINE)
    lines.append(COMPARE_CAUTION)
    return lines


# ==========================================================================
#   THE PAGE
# ==========================================================================

# Tony's public Google Earth project for this layer (his ruling of Nov 13,
# 2026: the project renamed "Sudan"; this link, not the older one).
GE_PROJECT_URL = ("https://earth.google.com/earth/d/"
                  "1tvCdwVYhIwNetF-phuT4eTMztfOOIuaG?usp=sharing")
# THE BUTTON'S VIEW (L-001; Tony, Dec 29, 2026, 22:20: "currently the map is
# not centered or at the right zoom level"). The file carries no view, so
# Google Earth centers on its middle and its list covers the left third,
# Darfur with it. The address can carry the view: latitude, longitude and the
# distance in metres. OURS, a drawing choice, tested that night and judged by
# Tony's look: on a computer all of Sudan stands clear of the list on the
# left. The phone's was changed on Dec 30, 2026, worked out by the
# coordinating session from Tony's screenshots: the first one (10.5, 29.4,
# 6600000) cut a strip of the Red Sea coast. GE_PROJECT_URL above stays the
# plain share link.
GE_VIEW_COMPUTER = ("15.6", "26.6", "4300000")
GE_VIEW_PHONE = ("9.8", "30.2", "7800000")
# The project, as Google Earth writes it in its own address: it holds the
# same id as GE_PROJECT_URL, and ge_view_url() stops the build if it does not.
GE_VIEW_DATA = ("CgRCAggBMikKJwolCiExdHZDZHdWWWhJd05ldEYtcGh1VDRlVE16dGZPT0l1"
                "YUcgAUICCABKCAjX4-OvBhAB")

# IPC's own interactive map of this analysis, the authority (Tony's ruling of
# Nov 13, 2026, 19:49, which gave this address).
IPC_MAP_URL = ("https://www.ipcinfo.org/ipc-country-analysis/details-map/"
               "en/c/1163315/?iso3=SDN")
# The footer's source links (Tony's request of Nov 14, 2026: one to IPC's
# report, one to the IPC Mapping Tool; addresses recorded, never typed from
# memory). The reports' addresses are in scenarios_food_insecurity.py.
# Source: IPC Alert, Sudan, "Published on 12 October 2026", 3 pages; the copy
# read is data/IPC_Alert_Sudan_Oct2026.pdf, saved by Tony from this address
# on Dec 29, 2026.
IPC_ALERT_URL = ("https://www.ipcinfo.org/fileadmin/user_upload/ipcinfo/"
                 "docs/IPC_Alert_Sudan_Oct2026.pdf")

RELATION_NOT_SHOWN = [
    "IPC's food-assistance symbols.",
    "The evidence levels for the two projections.",
    # Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 37: "Because
    # Source+: of very limited nutrition outcome data available for this
    # Source+: analysis, a full IPC Acute Malnutrition analysis was not
    # Source+: feasible."
    "Acute malnutrition. For this analysis, IPC says \"a full IPC Acute "
    "Malnutrition analysis was not feasible.\"",
]

PAGE_TITLE = "Sudan: acute food insecurity (IPC) - Paloma's Orrery"
PAGE_SUB = "IPC's analysis of Sudan, February 2026 - January 2027, in seven steps."
IPC_PAGE_WORDS = "IPC's page on Sudan"
IPC_MAP_WORDS = "IPC's map of Sudan"
# The footer's source lines: a string is plain words, a pair is a link,
# (address, the link's words).
SOURCE_LINKS = [
    ["Report: ", (IPC_REPORT_URLS["sdn"], "IPC's report (PDF)")],
    ["Source for the October alert: ",
     (IPC_ALERT_URL, "IPC, October 12, 2026 (PDF)")],
    # Source: IPC South Sudan Report, July 2026-July 2027, PDF page 45: the
    # Source+: phases' descriptions (PHASE_MEANINGS in the engine) and "For
    # Source+: famine classification, area needs to have ..." (step 1).
    ["Source for what the phases mean and what Famine requires: ",
     (IPC_REPORT_URLS["ssd"], "IPC's report on South Sudan"),
     ", page 45 (PDF)."],
    ["Source for IPC's partners: ", IPC_PARTNERS_LINK, "."],
]

# The Plotly teaser for the old gallery; a country with none has None here.
TEASER = {"title": "Sudan: IPC Acute Food Insecurity -- Current (February - May 2026)",
          "zoom": 4.4, "center": {"lat": 15.5, "lon": 30.0}}

# The pictures, in the order the steps use them; earth/<scenario id>_<key>.png.
# "close" crops to the close-up, "box" draws its frame, "labels" writes
# picture_labels()'s names.
PICTURES = [
    {"key": "key"},
    {"key": "current", "period": "current"},
    {"key": "lean", "period": "projected-1"},
    {"key": "harvest", "period": "projected-2", "box": True},
    {"key": "hidden", "period": "projected-2", "close": True, "dots": True,
     "labels": True},
    {"key": "famine", "period": "projected-2", "close": True, "famine": True,
     "labels": True},
]
# How far above its point the pictures set IPC's symbol, and its X, in
# degrees. A drawing choice.
SYMBOL_LIFT, SYMBOL_X_LIFT = 0.22, 0.17
WHOLE_SYMBOL_LIFT, WHOLE_SYMBOL_X_LIFT = SYMBOL_LIFT, SYMBOL_X_LIFT
PICTURE_LINE = ("#5A5A5A", 0.4)      # the pictures' borders: color, width
CUT_OUT = {}
# No state line in these two pop-ups, though IPC's file lists both under West
# Kordofan: IPC's own note on South Sudan says "Final status of Abyei area is
# not yet determined", and we take no position (part I of the words file).
# Each says instead, in IPC's words:
# Source: IPC South Sudan Report, July 2026-July 2027, PDF page 7, the note on
# Source+: the map: "Final status of Abyei area is not yet determined."
ABYEI_LINE = ("IPC, in its report on South Sudan: \"Final status of Abyei area "
              "is not yet determined.\"")
NO_STATE_LINE = {"Abyei": ABYEI_LINE, "Abyei PCA": ABYEI_LINE}
POINT_AT_CENTRE = False              # a dot stands at its outline's mean point
# Source: our choice, a drawing value: the space, in degrees, around the
# close-up's areas. It states nothing about Sudan.
CLOSE_UP_PAD = 1.0


def _is_darfur_or_kordofan(area):
    st = area.get("state") or ""
    return "Darfur" in st or "Kordofan" in st


def in_close_up(area):
    """The walk's close-up: the areas IPC analysed in October-January that the
    IPC Excel lists under a Darfur or Kordofan state (its own state rows)."""
    return bool(_is_darfur_or_kordofan(area)
                and area["periods"]["projected-2"]["phase_value"])


def picture_labels(joined, key):
    """(label, lon, lat) for each Darfur and Kordofan state, at the
    area-weighted centre of its polygons. Placement only; the names are the
    Excel's state rows, with a trailing " State" dropped."""
    groups = {}
    for area in joined["areas"].values():
        if area["kind"] != "polygon" or not _is_darfur_or_kordofan(area):
            continue
        for ring in outer_rings(area):
            a, (cx, cy) = ring_area_centroid(ring)
            g = groups.setdefault(area["state"], [0.0, 0.0, 0.0])
            g[0] += abs(a)
            g[1] += abs(a) * cx
            g[2] += abs(a) * cy
    out = []
    for st in sorted(groups):
        total, sx, sy = groups[st]
        if total <= 0:
            continue
        out.append((state_name(st), sx / total, sy / total))
    return out


# --------------------------------------------------------------------------
#   The guided walk (L-001; Tony's rulings of Nov 14, 2026: "Maybe a walk
#   through like the tutorial?", 09:58; "the theme is respectful awareness
#   primarily", 10:21; the walk lives on our Sudan page, 12:56; the outline,
#   13:09)
# --------------------------------------------------------------------------
# The page is a short scroll of steps in season order, each a picture drawn
# above at every build and a few sentences. Respectful awareness governs every
# word: IPC's figures and phrasing, quoted with the report's PDF page; no
# adjectives of our own on suffering; no cause IPC does not name; people
# stated plainly as people. American spelling in composed sentences; IPC's
# quotations keep IPC's. Every sentence is built here, so the scanner reads
# each figure beside its # Source line. A sentence that states a fact about
# the data is checked against the data, and the build stops if they differ.

# Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 30, "Acute
# Source+: food insecurity trends in areas of concern": "an increase of
# Source+: populations in Phase 3 or above between the February-May and
# Source+: June-September periods is noted, with total numbers rising from 60
# Source+: percent to 67 percent." The 60 percent is the same 56 areas in
# Source+: February-May (the trend analysis "covers those 56 areas").
TREND_FEB_MAY_PCT = "60 percent"
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 26, "RISK OF
# Source+: FAMINE": "a risk of Famine has been identified in 14 areas across North
# Source+: Darfur, South Darfur, and South Kordofan under a reasonable worst-case
# Source+: scenario characterised by intensified conflict and further restrictions
# Source+: on humanitarian access and the movement of goods and people."
# Transcribed; no numeric token in the quoted part. IPC wrote it of
# June-September's 14 areas, so it stands beside that period and no other
# (it stood under October-January from Nov 14 to Dec 29, 2026; L-001).
WORST_CASE_WORDS = ("under a reasonable worst-case scenario characterised by "
                    "intensified conflict and further restrictions on "
                    "humanitarian access and the movement of goods and people")
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 1: "The IPC
# Source+: analysis conducted in March-April 2026".
ANALYSIS_CONDUCTED = "March - April 2026"

# The one area IPC's Current table leaves without figures (step 2).
# Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 50, the table's
# Source+: row "Abyei PCA", under West Kordofan: zeros, and no phase.
WHITE_AREA = "Abyei PCA"
# Risk of Famine symbols on the October-January map, and the places they
# stand at (step 6). Counted from IPC's file; check_symbol_places() stops the
# build if either changes.
RISK_SYMBOLS, RISK_PLACES, RISK_PLACES_WORD = 13, 9, "nine"
RISK_SHARED, RISK_SHARED_WORD = 4, "four"
# Source: our choice, a checking value: two symbols nearer than this, in degrees
# (about ten meters), are at one place. It states nothing about Sudan.
SAME_PLACE = 0.0001


def check_white_area(joined):
    """Step 2 names one white area; the data must have that one, empty."""
    white = sorted(n for n, a in joined["areas"].items()
                   if a["periods"]["current"]["mapping"] == NOT_ANALYSED)
    if white != [WHITE_AREA]:
        raise ValueError("walk: the white areas in the Current period are %s; "
                         "the page names %s alone" % (white, WHITE_AREA))
    rec = joined["areas"][WHITE_AREA]["periods"]["current"]
    if rec["population"] or any(rec["phase_pop"].values()):
        raise ValueError("walk: IPC's file now gives figures for %s, where the "
                         "page says its table gives none" % WHITE_AREA)


def check_symbol_places(joined):
    """Step 6 says 13 symbols appear as nine, since in four places an area and
    its displaced people share one spot; held to where the map draws them."""
    places = []
    for name in joined["famine"]["projected-2"]:
        lon, lat = dot_point(joined["areas"][name])
        for spot in places:
            if (abs(spot["at"][0] - lon) < SAME_PLACE
                    and abs(spot["at"][1] - lat) < SAME_PLACE):
                spot["names"].append(name)
                break
        else:
            places.append({"at": (lon, lat), "names": [name]})
    kinds = [sorted(joined["areas"][n]["kind"] for n in p["names"])
             for p in places]
    got = (sum(len(p["names"]) for p in places), len(places),
           kinds.count(["camp", "polygon"]),
           len([k for k in kinds if len(k) > 1]))
    want = (RISK_SYMBOLS, RISK_PLACES, RISK_SHARED, RISK_SHARED)
    if got != want:
        raise ValueError("walk: Risk of Famine symbols, places, places shared "
                         "by an area and its displaced people, places shared "
                         "at all: %s in the data, %s on the page; the places "
                         "are %s" % (got, want, [p["names"] for p in places]))


def walk_steps(joined):
    """The walk's seven steps, in season order: a list of dicts with
    "title", "picture" (a key in PICTURES, or None), "alt" and
    "paras" (plain sentences; the page escapes them). Step 7 is built by
    the page itself (about this map, and the button)."""
    for code in ("projected-1", "projected-2"):
        if len(joined["analysed"][code]) != int(PROJ_AREAS):
            raise ValueError(
                "walk: %s analyses %d areas in the IPC Excel; the report's "
                "coverage line says %s" % (code, len(joined["analysed"][code]),
                                           PROJ_AREAS))
    if not no_area_mapped_famine(joined, "current"):
        raise ValueError("walk: an area is mapped Phase 5 in the Current "
                         "period, where the report (PDF page 8) says none is")
    check_white_area(joined)
    check_symbol_places(joined)
    steps = []

    # 1. What this map shows. The five phases with their colours in words;
    # the 20-percent rule in IPC's words.
    phases = "; ".join("Phase %d %s, %s" % (
        pv, "Famine" if pv == 5 else PHASE_LABELS[pv], PHASE_COLOR_WORDS[pv])
        for pv in range(1, 6))
    steps.append({
        "title": "What this map shows",
        "picture": "key",
        "alt": ("IPC's key: %s; and white for an area not analyzed."
                % "; ".join("Phase %d %s, %s" % (pv, PHASE_KEY_NAMES[pv],
                                                 PHASE_COLOR_WORDS[pv])
                            for pv in range(1, 6))),
        "paras": [
            "These maps show IPC's analysis of acute food insecurity in "
            "Sudan, area by area, for three periods from February 2026 to "
            "January 2027.",
            "IPC places each area in one of five phases, each with its "
            "color: %s. White is an area IPC did not analyze for that "
            "period." % phases,
            # Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 1,
            # Source+: "Key for the Map": "mapped Phase represents highest
            # Source+: severity affecting at least 20% of the population".
            "IPC's key for the map: \"mapped Phase represents highest "
            "severity affecting at least 20% of the population.\" So an "
            "area's color can hide people in a worse phase. Step 5 shows "
            "where.",
            # No numeric token. The two names of Phase 5 as the report uses
            # them, PDF page 8: "While no areas were classified in IPC Phase 5
            # (Famine), nearly 135,000 people are classified in IPC Phase 5
            # (Catastrophe)".
            "Phase 5 has two names in IPC's report: an area is classified "
            "Phase 5 (Famine), and people are classified Phase 5 "
            # Source: IPC South Sudan Report, July 2026-July 2027, PDF page 45:
            # Source+: "For famine classification, area needs to have extreme
            # Source+: critical levels of acute malnutrition and mortality."
            "(Catastrophe). For Famine, IPC says an area also \"needs to have "
            "extreme critical levels of acute malnutrition and mortality.\"",
        ],
    })

    # 2. February - May 2026 (IPC: Current).
    # Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 8 (the
    # Source+: NATL_* constants): "covering the total population of Sudan (47.5
    # Source+: million)"; "nearly 19.5 million people are classified in IPC Phase 3
    # Source+: or above for the current period, including over 5 million people in
    # Source+: IPC Phase 4 (Emergency). While no areas were classified in IPC Phase
    # Source+: 5 (Famine), nearly 135,000 people are classified in IPC Phase 5
    # Source+: (Catastrophe)". PDF page 1: "The IPC analysis conducted in
    # Source+: March-April 2026".
    steps.append({
        "title": "February - May 2026",
        "picture": "current",
        "alt": ("Map of Sudan, February - May 2026: every area but one "
                "colored by its IPC phase, and small circles for the camps."),
        "paras": [
            "IPC names this period Current. Its analysis was conducted in "
            "%s and covered all of Sudan, %s people."
            % (ANALYSIS_CONDUCTED, NATL_TOTAL_POP),
            "Nearly %s people were in Phase 3 or above (Crisis or worse), "
            "including over %s in Phase 4 (Emergency)."
            % (NATL_PHASE3PLUS, NATL_PHASE4),
            "No area was classified Phase 5 (Famine), but nearly %s people "
            "were in Phase 5 (Catastrophe)." % NATL_PHASE5_CATASTROPHE,
            "The small circles are camps for internally displaced people "
            "(IDP settlements), in their phase color. The one white area is "
            "%s, for which IPC's table gives no figures." % WHITE_AREA,
            # Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 3:
            # Source+: "it is highly likely that the true scale of food
            # Source+: insecurity and malnutrition across Sudan far exceeds the
            # Source+: data included in this report."
            "IPC says \"it is highly likely that the true scale of food "
            "insecurity and malnutrition across Sudan far exceeds the data "
            "included in this report.\"",
        ],
    })

    # 3. June - September 2026, the lean season (IPC: Projected 1).
    # Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 22 (the
    # Source+: PROJ_* and P1_* constants): "56 areas out of 195 units of analysis
    # Source+: of Sudan ... equivalent to nearly 8.3 million people out of the
    # Source+: total population of Sudan (47.5 million)"; "The period June to
    # Source+: September coincides with Sudan's lean season"; "Around 2.2 million
    # Source+: people are expected to experience Emergency (IPC Phase 4) ... a
    # Source+: further 3.1 million will likely be in Crisis (IPC Phase 3)"; "5.6
    # Source+: million people during the lean season, corresponding to 67 percent
    # Source+: of the analysed population"; "nearly 200,000 people in
    # Source+: June-September 2026". PDF page 30: "rising from 60 percent to 67
    # Source+: percent". PDF page 1: the caution, and NO_NATIONWIDE_PROJECTION.
    # Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 22: "The
    # Source+: period June to September coincides with Sudan's lean season (see
    # Source+: Seasonal Calendar below), marked by reduced food availability and
    # Source+: access".
    steps.append({
        "title": "June - September 2026, the lean season",
        "picture": "lean",
        "alt": ("Map of Sudan, June - September 2026: the %s areas IPC "
                "projected, colored by phase; every other area white."
                % PROJ_AREAS),
        "paras": [
            "IPC describes Sudan's lean season as \"marked by reduced food "
            "availability and access\". "
            "IPC names this period Projected 1. It covers %s of Sudan's %s "
            "areas, nearly %s of its %s people. The other areas are white. "
            "IPC: \"%s\""
            % (PROJ_AREAS, PROJ_UNITS, PROJ_POP, NATL_TOTAL_POP,
               NO_NATIONWIDE_PROJECTION),
            "In those %s areas, IPC projected %s people, %s of the people "
            "analyzed, in Phase 3 or above: around %s in Phase 4 "
            "(Emergency), a further %s in Phase 3 (Crisis), and nearly %s in "
            "Phase 5 (Catastrophe)."
            % (PROJ_AREAS, P1_PHASE3PLUS, P1_PHASE3PLUS_PCT, P1_PHASE4,
               P1_PHASE3, P1_PHASE5),
            # Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 2,
            # Source+: the note under June-September's figures: "*These
            # Source+: significantly smaller figures compared to February-May
            # Source+: 2026 reflect the substantial reduction in the number of
            # Source+: areas and populations analysed due to insufficient data."
            "IPC says of these totals: \"These significantly smaller figures "
            "compared to February-May 2026 reflect the substantial reduction "
            "in the number of areas and populations analysed due to "
            "insufficient data.\"",
            "Comparing the same %s areas with February - May, IPC notes the "
            "share in Phase 3 or above \"rising from %s to %s.\""
            % (PROJ_AREAS, TREND_FEB_MAY_PCT, P1_PHASE3PLUS_PCT),
            COMPARE_CAUTION,
        ],
    })

    # 4. October 2026 - January 2027, the harvest season (IPC: Projected 2).
    # Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 28 (the
    # Source+: P2_* constants): "This period corresponds to the harvest season for
    # Source+: most of the areas analysed. During this period, an estimated 4.9
    # Source+: million people (59 percent of the analysed population) will remain in
    # Source+: Crisis or worse conditions (IPC Phase 3 or above). This includes
    # Source+: over 71,000 people in Catastrophe (IPC Phase 5), 1.7 million in
    # Source+: Emergency (IPC Phase 4), and 3 million in Crisis (IPC Phase 3)."
    # Source+: PDF page 30: "this proportion is expected to decline to 59 percent".
    # The period's last day approved by Tony, Dec 28, 2026, and the alert's two
    # quotations Dec 29 (L-001); El Nino is printed with its tilde.
    # Source: IPC Alert, Sudan, published October 12, 2026, page 1: "The risk of
    # Source+: Famine is growing in many conflict-affected areas of Sudan, with the
    # Source+: impact of El Nino-induced drought compounding already dire
    # Source+: conditions."; "Conflict, displacement, severe drought, and
    # Source+: inadequate funding are driving a growing risk of Famine in parts of
    # Source+: Greater Darfur and Greater Kordofan."
    # Source+: Page 3, "What is an IPC Alert?": "An IPC Alert does not provide a
    # Source+: new IPC classification or population estimates."
    # "Four months after" is ours, from the two dates of publication.
    # Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 1:
    # Source+: "Published 3 June 2026"; IPC Alert, Sudan, page 1: "Published on
    # Source+: 12 October 2026".
    harvest = [
        "This period ends on %s." % period_end_words(IPC_PERIODS, "projected-2"),
        "IPC names this period Projected 2. In the same %s areas, IPC "
        "expects an estimated %s people, %s of the people analyzed, to "
        "remain in Phase 3 or above: over %s in Phase 5 (Catastrophe), %s in "
        "Phase 4 (Emergency) and %s in Phase 3 (Crisis)."
        % (PROJ_AREAS, P2_PHASE3PLUS, P2_PHASE3PLUS_PCT, P2_PHASE5,
           P2_PHASE4, P2_PHASE3),
        "IPC: from June - September, this share \"is expected to decline to "
        "%s.\"" % P2_PHASE3PLUS_PCT,
        "On October 12, 2026, four months after publishing this analysis, IPC "
        "issued an alert: \"The risk of Famine is "
        "growing in many conflict-affected areas of Sudan, with the impact of "
        "El Ni\u00f1o-induced drought compounding already dire conditions.\"",
        "It adds: \"Conflict, displacement, severe drought, and inadequate "
        "funding are driving a growing risk of Famine in parts of Greater "
        "Darfur and Greater Kordofan.\"",
        "The alert gives no new classification and no new population "
        "figures, so this map has not changed.",
        "The dashed box marks Darfur and Kordofan, shown closer in the next "
        "step.",
    ]
    steps.append({
        "title": "October 2026 - January 2027, the harvest season",
        "picture": "harvest",
        "alt": ("Map of Sudan, October 2026 - January 2027: the %s areas IPC "
                "projected, colored by phase; every other area white; a "
                "dashed box around Darfur and Kordofan." % PROJ_AREAS),
        "paras": harvest,
    })

    # 5. Hidden under the colors (Projected 2, closer in, the Phase 5 dots).
    # Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 1, "Key for
    # Source+: the Map": "at least 20% of the population"; PDF page 28: "over
    # Source+: 71,000 people in Catastrophe (IPC Phase 5)".
    steps.append({
        "title": "Hidden under the colors",
        "picture": "hidden",
        "alt": ("Close-up of Darfur and Kordofan with state names, October "
                "2026 - January 2027: areas in their IPC phase colors, and "
                "dark red dots, larger for more people, where IPC counts "
                "people in Phase 5 (Catastrophe)."),
        "paras": [
            "Closer in: the states of Darfur and Kordofan, October 2026 - "
            "January 2027.",
            "An area takes the color of the highest phase affecting at least "
            "20% of its people. Where fewer people than that are in Phase 5 "
            "(Catastrophe), the color does not show them.",
            "Each dark red dot marks the people IPC counts in Phase 5 "
            "(Catastrophe) in one area; a larger dot means more people.",
            "Across the %s areas, IPC counts \"over %s people in Catastrophe "
            "(IPC Phase 5)\" in this period." % (PROJ_AREAS, P2_PHASE5),
        ],
    })

    # 6. Risk of Famine (Projected 2, closer in, IPC's symbol). The four
    # paragraphs approved by Tony, Dec 29, 2026, and a fifth, Dec 30 (L-001).
    # Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 26: "13 areas
    # Source+: and IDP settlements are confirmed with a risk of Famine during this
    # Source+: period" (FAMINE_RISK_COUNTS); "a risk of Famine has been identified
    # Source+: in 14 areas" for June-September, WORST_CASE_WORDS; "From October 2026
    # Source+: to January 2027, all the areas at risk of Famine in June-September
    # Source+: 2026 will remain at risk, except for Beliel locality". PDF page 3:
    # Source+: "Although there is no area classified in Famine (IPC Phase 5) in this
    # Source+: analysis, the situation in many parts of the country remains
    # Source+: extremely fragile and volatile."
    # Source: IPC Alert, Sudan, published October 12, 2026, page 1: "The
    # Source+: situation in most areas that were classified as at risk of Famine in
    # Source+: the May 2026 IPC analysis remains extremely concerning, while new
    # Source+: evidence indicates worsening acute malnutrition in additional
    # Source+: localities."; its footnote mark after "analysis" is not printed. The
    # Source+: footnote names that analysis, the one this page draws.
    for code, *_rest in IPC_PERIODS:
        if not no_area_mapped_famine(joined, code):
            raise ValueError("walk: an area is mapped Phase 5 in %s, where the "
                             "report (PDF page 3) says no area is classified "
                             "in Famine" % code)
    famine = [
        "IPC: \"%d areas and IDP settlements are confirmed with a risk of "
        "Famine during this period.\" Each carries IPC's symbol, %s. In %s "
        "places, an area and its displaced people are marked at the same "
        "spot, so %d symbols appear as %s."
        % (FAMINE_RISK_COUNTS["projected-2"], FAMINE_SYMBOL_WORDS,
           RISK_SHARED_WORD, RISK_SYMBOLS, RISK_PLACES_WORD),
        "For June - September, IPC identified the risk in %d areas \"%s.\" It "
        "says all but one, Beliel, \"will remain at risk\" in October - "
        "January." % (FAMINE_RISK_COUNTS["projected-1"], WORST_CASE_WORDS),
        "IPC: \"Although there is no area classified in Famine (IPC Phase 5) "
        "in this analysis, the situation in many parts of the country remains "
        "extremely fragile and volatile.\"",
        # Part D of the words file, approved by Tony, Dec 30, 2026, 13:08, and
        # part H, number 8, Dec 31, 11:07; "That is, ..." is our sentence.
        # Source: IPC Sudan Special Report, Feb 2026-Jan 2027, PDF page 3: "For
        # Source+: El Fasher (North Darfur) and Kadugli (South Kordofan) towns -
        # Source+: areas previously classified in IPC Phase 5 (Famine) - the data
        # Source+: available this time did not allow for disaggregation at town
        # Source+: level. Results are therefore not directly comparable to the
        # Source+: previous IPC analysis published in November 2025. While there
        # Source+: is a degree of uncertainty, concerns remain high regarding
        # Source+: conditions within these towns."
        "IPC adds: \"For El Fasher (North Darfur) and Kadugli (South Kordofan) "
        "towns - areas previously classified in IPC Phase 5 (Famine) - the "
        "data available this time did not allow for disaggregation at town "
        "level.\" That is, the data could not show the towns separately. IPC: "
        "\"Results are therefore not directly comparable to the previous IPC "
        "analysis published in November 2025.\" "
        "It says \"concerns remain high regarding conditions within "
        "these towns.\"",
        "IPC's October alert: \"The situation in most areas that were "
        "classified as at risk of Famine in the May 2026 IPC analysis remains "
        "extremely concerning, while new evidence indicates worsening acute "
        "malnutrition in additional localities.\"",
    ]
    steps.append({
        "title": "Risk of Famine",
        "picture": "famine",
        "alt": ("Close-up of Darfur and Kordofan, October 2026 - January "
                "2027: IPC's Risk of Famine symbol, %s, on each area IPC "
                "lists." % FAMINE_SYMBOL_WORDS),
        "paras": famine,
    })
    return steps
