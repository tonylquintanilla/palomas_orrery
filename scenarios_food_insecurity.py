"""
scenarios_food_insecurity.py - Scenario registry for the IPC acute
food-insecurity KMZ layers (Earth System family).

One dict per analysis: its name in the picker, its scenario_id, and the module
that holds the country's facts, words and IPC files (L-070, Dec 30, 2026).
food_insecurity_generator.py's picker reads this list, and its load_country()
finds the module by the scenario_id, which names every output
(data/<scenario_id>_blockbuster.kmz). The prefix food_insecurity_<iso3> keeps
the family pickable by the controller's --preload food_insecurity glob.

Stance carries over from food_insecurity_generator.py: synthesize nothing,
transcribe everything, attribute to IPC.

Role: scenario
Domain: earth_science

Module updated: December 31, 2026 with Anthropic's Claude Opus 5.6 (the
reports' addresses, since each country's footer now names both)
"""
# IPC's report for each country, by the scenario_id's last part. They live
# here, not in the countries' modules, because each page's footer links the
# other country's report too (part H of the words file, Dec 31, 2026).
# Source: Sudan's address as recorded in
# documentation/HANDOFF_food_insecurity_sdn_projections_20261112.md, Sources;
# the same report as data/IPC_Sudan_Acute_Food_Insecurity_Feb2026_Jan2027_
# Special_Report.pdf, whose name it carries. South Sudan's was read on
# December 29, 2026.
IPC_REPORT_URLS = {
    "sdn": ("https://www.ipcinfo.org/fileadmin/user_upload/ipcinfo/"
            "docs/IPC_Sudan_Acute_Food_Insecurity_Feb2026_Jan2027_"
            "Special_Report.pdf"),
    "ssd": ("https://www.ipcinfo.org/fileadmin/user_upload/ipcinfo/"
            "docs/IPC_South_Sudan_AFI_AMN_July2026_July2027_Report.pdf"),
}

SCENARIOS = [
    {
        "name": "Sudan -- Acute Food Insecurity (three periods, Google Earth web)",
        "boundary_type": "food_insecurity",
        "scenario_id": "food_insecurity_sdn",
        # The country's facts, words and IPC files (L-070, Dec 30, 2026).
        "module": "scenarios_food_insecurity_sdn",
    },
    {
        "name": "South Sudan -- Acute Food Insecurity (three periods, Google Earth web)",
        "boundary_type": "food_insecurity",
        "scenario_id": "food_insecurity_ssd",
        "module": "scenarios_food_insecurity_ssd",
    },
    # Another country: write its module, scenarios_food_insecurity_<iso3>.py,
    # with the names load_country() asks for, and add its dict here. Chad
    # (tcd), the Central African Republic (caf) and Ethiopia (eth) are not
    # ruled (L-070).
]
