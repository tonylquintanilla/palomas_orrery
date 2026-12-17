"""check_L558_surface_words.py -- the eight planets' surface words, checked.

WHAT IT CHECKS (L-558, the surfaces' build, Half 1; the brief,
documentation/COORD_L558_surfaces_build_brief_20261213.md, "ITS CHECKS")

    1. TO THE LETTER. Every sentence each surface box prints is, to the
       letter and in order, a "V:" sentence of the words file,
       documentation/WORDS_L558_surfaces_rewrite_20261214.md, assembled as
       the brief says: the giants' shared rows GI-1a to GI-1e first (GI-1a
       in each giant's own form), GI-3w after each giant's row 3a, GI-3x
       after its 3b; three parts, what we see (questions 1 and 2), what we
       measure (3 and 4), what we infer (5). A sentence that differs, is
       missing, or is extra is NAMED, with the row it should have been.
    2. US SPELLING. No line a visitor reads in the eight boxes carries a
       British spelling from BRITISH_SPELLINGS below, the list the build
       states (matched as whole words, any case).

The boxes are read as the orrery prints them: SHELL_CONFIGS'
hover_text for each surface, with the "<br>" breaks it carries.

SHOWN ABLE TO FAIL. --plant runs both checks twice more on planted
faults in memory -- one word changed in one sentence, and one American
spelling turned British -- and fails unless each check catches its
fault by name. The plain run fails on any finding.

Run from the orrery's root:

    python documentation/check_L558_surface_words.py
    python documentation/check_L558_surface_words.py --plant

Role: check
Domain: orrery

Module created: December 16, 2026 with Anthropic's Claude Opus 5.5
(L-558, Half 1 of the surfaces' build).
Module updated: December 16, 2026 with Anthropic's Claude Opus 5.5 (L-558,
    Half 1b: the giants' surface key is one_bar_level, Tony's word of
    Dec 16; SHELL_KEY reads the giants by it.)
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

WORDS = os.path.join(ROOT, "documentation",
                     "WORDS_L558_surfaces_rewrite_20261214.md")

PLANETS = ["Mercury", "Venus", "Mars", "Pluto",
           "Jupiter", "Saturn", "Uranus", "Neptune"]
GIANTS = {"Jupiter", "Saturn", "Uranus", "Neptune"}
SHELL_KEY = {p: ("one_bar_level" if p in GIANTS else "crust") for p in PLANETS}
HEADINGS = ("What we see", "What we measure", "What we infer")

# The British spellings this build checks against, each with its US form.
BRITISH_SPELLINGS = {
    "colour": "color", "colours": "colors", "coloured": "colored",
    "favour": "favor", "behaviour": "behavior", "vapour": "vapor",
    "odour": "odor", "centre": "center", "centres": "centers",
    "centred": "centered", "metre": "meter", "metres": "meters",
    "kilometre": "kilometer", "kilometres": "kilometers",
    "centimetre": "centimeter", "millimetre": "millimeter",
    "litre": "liter", "fibre": "fiber", "theatre": "theater",
    "sulphur": "sulfur", "sulphide": "sulfide", "sulphate": "sulfate",
    "grey": "gray", "aluminium": "aluminum", "modelling": "modeling",
    "modelled": "modeled", "travelled": "traveled", "labelled": "labeled",
    "analyse": "analyze", "analysed": "analyzed", "organise": "organize",
    "organised": "organized", "organisation": "organization",
    "recognise": "recognize", "recognised": "recognized",
    "realise": "realize", "characterise": "characterize",
    "characterised": "characterized", "summarise": "summarize",
    "programme": "program", "catalogue": "catalog", "defence": "defense",
    "manoeuvre": "maneuver", "whilst": "while", "amongst": "among",
    "storey": "story", "tonne": "metric ton", "artefact": "artifact",
}

ROW_RE = re.compile(r"^    ([A-Z]{2}-\d[a-z])  V: ?(.*)$")
FIELD_RE = re.compile(r"^           [A-Z][A-Z ]*:")


def read_rows(path=WORDS):
    """[(section, question, row_id, raw V: text)] in the file's order."""
    lines = open(path, encoding="utf-8").read().split("\n")
    section = question = cur = None
    rows = []
    for line in lines:
        m = re.match(r"^## (.+)$", line)
        if m:
            name = m.group(1)
            section = next((p for p in PLANETS if name.startswith(p)), None)
            if name.startswith("What every giant"):
                section = "GI"
            question = cur = None
            continue
        mq = re.match(r"^(\d)\. ", line)
        if mq:
            question, cur = int(mq.group(1)), None
            continue
        mr = ROW_RE.match(line)
        if mr and section:
            cur = [section, question, mr.group(1), mr.group(2).strip()]
            rows.append(cur)
            continue
        if cur is not None:
            if FIELD_RE.match(line) or not line.startswith("              "):
                cur = None
            else:
                cur[3] += "\n" + line.strip()
    return rows


def sentences_of(raw):
    """A changed row's bullets, or a carried-over row's sentences."""
    raw = re.sub(r"\(Then GI-3[wx]\.\)", "", raw).strip()
    if raw.startswith("- ") or "\n- " in raw:
        items = re.split(r"(?:^|\n)- ", raw)
        return [" ".join(i.split()) for i in items if i.strip()]
    return [s for s in re.split(r"(?<=[.])\s+(?=[A-Z])",
                                " ".join(raw.split())) if s]


def expected(planet, rows):
    """{part: [(row_id, sentence)]} for one planet, as the brief builds it."""
    by_id = dict((r[2], r) for r in rows)
    parts = {0: [], 1: [], 2: []}

    def add(part, rid, raw):
        parts[part].extend((rid, s) for s in sentences_of(raw))

    if planet in GIANTS:
        for rid in ("GI-1a", "GI-1b", "GI-1c", "GI-1d", "GI-1e"):
            raw = by_id[rid][3]
            if rid == "GI-1a":
                raw = ("Neptune has no solid surface." if planet == "Neptune"
                       else raw.split("\n")[0].replace("Jupiter", planet))
            add(0, rid, raw)
    for sec, q, rid, raw in rows:
        if sec != planet:
            continue
        part = 0 if q in (1, 2) else 1 if q in (3, 4) else 2
        if raw.startswith("as "):
            raw = by_id[raw[3:].rstrip(".").strip()][3]
        add(part, rid, raw)
        if planet in GIANTS and rid.endswith("-3a"):
            add(1, "GI-3w", by_id["GI-3w"][3])
        if planet in GIANTS and rid.endswith("-3b"):
            add(1, "GI-3x", by_id["GI-3x"][3])
    return parts


def printed(hover):
    """{part: [sentence]} from a box as the hover prints it."""
    lines = hover.split("<br>")
    parts, part, cur = {}, None, None
    for line in lines:
        if line in HEADINGS:
            part = HEADINGS.index(line)
            parts[part] = []
            cur = None
        elif line.startswith("- "):
            cur = line[2:]
            parts.setdefault(part, []).append(cur)
        elif line.startswith("  ") and part is not None and parts[part]:
            parts[part][-1] += " " + line[2:]
        elif line.strip():
            parts.setdefault("loose", []).append(line)
    return parts


def check_letter(boxes, rows):
    """Findings: every printed sentence against its V: sentence, in order."""
    findings, compared = [], 0
    for planet in PLANETS:
        want = expected(planet, rows)
        got = printed(boxes[planet])
        for loose in got.get("loose", []):
            findings.append("%s: a line outside the three parts: %r"
                            % (planet, loose))
        for part in (0, 1, 2):
            w, g = want[part], got.get(part, [])
            for i in range(max(len(w), len(g))):
                compared += 1
                rid, ws = w[i] if i < len(w) else ("(none)", None)
                gs = g[i] if i < len(g) else None
                if ws != gs:
                    findings.append(
                        "%s, %s, sentence %d (row %s):\n    words file: %r\n"
                        "    printed:    %r" % (planet, HEADINGS[part], i + 1,
                                               rid, ws, gs))
    return findings, compared


def check_spelling(boxes):
    """Findings: a British spelling from the list, by planet and line."""
    findings, words = [], 0
    pattern = re.compile(r"\b(%s)\b" % "|".join(
        sorted(BRITISH_SPELLINGS, key=len, reverse=True)), re.I)
    for planet in PLANETS:
        for line in boxes[planet].split("<br>"):
            words += len(line.split())
            for m in pattern.finditer(line):
                findings.append("%s: %r has %r (US: %r)" % (
                    planet, line.strip(), m.group(1),
                    BRITISH_SPELLINGS[m.group(1).lower()]))
    return findings, words


def live_boxes():
    from shell_configs import SHELL_CONFIGS
    return dict((p, SHELL_CONFIGS[p][SHELL_KEY[p]]["hover_text"])
                for p in PLANETS)


def report(title, findings, size):
    print("%s: %s, %s" % (title, size, "%d finding(s)" % len(findings)
                          if findings else "no findings"))
    for f in findings:
        print("  " + f)


def main(argv):
    rows = read_rows()
    boxes = live_boxes()
    letter, compared = check_letter(boxes, rows)
    spelling, words = check_spelling(boxes)
    print("Read: %s, %d rows; the eight boxes from SHELL_CONFIGS"
          % (os.path.basename(WORDS), len(rows)))
    report("TO THE LETTER", letter, "%d sentence places compared" % compared)
    report("US SPELLING", spelling, "%d words read against %d British "
           "spellings" % (words, len(BRITISH_SPELLINGS)))
    ok = not letter and not spelling
    if "--plant" in argv:
        planted = dict(boxes)
        planted["Venus"] = planted["Venus"].replace(
            "valleys and high mountains", "valleys and tall mountains", 1)
        planted["Uranus"] = planted["Uranus"].replace(
            "The color comes", "The colour comes", 1)
        assert planted != boxes, "a planted fault did not apply"
        p_letter, _ = check_letter(planted, rows)
        p_spell, _ = check_spelling(planted)
        caught_letter = any("Venus" in f and "tall mountains" in f
                            for f in p_letter)
        caught_spell = any("Uranus" in f and "'colour'" in f
                           for f in p_spell)
        print("PLANTED: Venus 'high' -> 'tall': %s; Uranus 'color' -> "
              "'colour': %s" % ("CAUGHT" if caught_letter else "MISSED",
                                "CAUGHT" if caught_spell else "MISSED"))
        for f in p_letter + p_spell:
            print("  " + f)
        ok = ok and caught_letter and caught_spell
    print("ALL GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
