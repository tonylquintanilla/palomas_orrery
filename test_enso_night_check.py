"""
test_enso_night_check.py - the El Nino night check (L-060) on NOAA's saved files, with no network: a newer discussion, RONI season or chances says EL NINO DUE and saves the copies, whatever NOAA's sentences say; an unreadable date says EL NINO UNREAD and keeps the copies; NOAA's files as the page shows them say CURRENT and write nothing; an outage is reported; step 4 quotes NOAA's sentence whole; the page is never touched.

WHY THIS EXISTS

    Tony's ruling of Nov 17, 2026 (08:48): the night run checks NOAA and
    flags; Tony rebuilds the El Nino page by hand. A flag that cannot fire
    is a check that cannot fail. So every case here runs the real
    night_check() of enso_page_generator.py against NOAA's own files with
    one thing planted, and the first case runs on a copy of the module with
    a fault planted in its comparison, which this suite must catch.

THE FILES

    data/earth/noaa_enso_reads/2026-11-16/: the RONI file, the
    probabilities page and the discussion of 12 November 2026, as NOAA
    served them on Nov 16 and the first build saved them byte for byte.
    The page's state is written here to match them, as a build would.

    data/earth/noaa_enso_reads/2026-12-10/: NOAA's files of 10 December
    2026, whose reworded "historic event" sentence silenced the night
    and stopped the rebuild (L-060, Dec 10). The night is run on them
    against the page's state of that day, and step 4 is built from them
    in memory (page_bytes, the build's own encoder; nothing is written)
    and must quote NOAA's sentence as Tony approved it (Dec 10, 21:19),
    or, with the sentence cut out, leave the quote out and say so.

    Each case runs in a throwaway folder; NOAA's address is never asked.
    The runner's own night_gate(), night_allowed() and night_title_flags()
    judge the folder output and the commit title.

Run: python test_enso_night_check.py (or the maintenance run's row "El
Nino check suite"). Last line: EL NINO CHECK SUITE: PASS or FAIL.

Role: devtool
Domain: earth_science

Module updated: December 2026 with Anthropic's Claude Opus 5.5 (L-060, the reader fix)
"""
import datetime
import importlib.util
import json
import os
import re
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURE = os.path.join(HERE, "data", "earth", "noaa_enso_reads",
                       "2026-11-16")
TODAY = datetime.date(2026, 11, 17)

# What the page showed when the fixture was read (the build of Nov 16):
# the discussion of 12 November 2026, RONI to ASO 2026, chances issued
# November 2026. Read from the fixture's own lines below, not retyped,
# except as the planted values each case names.
STATE = {
    "built": "2026-11-16",
    "discussion_issued": "2026-11-12",
    "roni_newest": "ASO 2026",
    "probabilities_issued": "November 2026",
}

# NOAA's files of 10 December 2026, as Tony's rebuild of that evening
# saved them (committed at 4242068), and what the page showed then
# (data/earth/el_nino_state.json at 4242068, the build of Dec 4).
DEC10 = os.path.join(HERE, "data", "earth", "noaa_enso_reads",
                     "2026-12-10")
DEC10_DAY = datetime.date(2026, 12, 10)
STATE_DEC4 = {
    "built": "2026-12-04",
    "discussion_issued": "2026-11-12",
    "roni_newest": "SON 2026",
    "probabilities_issued": "November 2026",
}
# Step 4's quote, in the form Tony approved on Dec 10, 21:19, typed here
# from the brief (COORD_L060_el_nino_reader_fix_brief_20261210.md), not
# read from the generator: NOAA's sentence character for character, the
# degree sign as the entity the page's encoding gives it.
DEC10_QUOTE = (
    "In its discussion of 10 December 2026, NOAA writes: &ldquo;"
    '<span class="noaa-words">While the odds in the ENSO strength outlook '
    "are nearly unchanged compared to last month, chances of a historic "
    "event reaching or exceeding +2.5&#176;C in RONI have decreased to 1 "
    "in 4 in the November-January season.</span>&rdquo;")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def fixture(folder=FIXTURE):
    out = {}
    for key, fname in (("roni", "RONI.ascii.txt"),
                       ("probabilities", "enso_probabilities.html"),
                       ("discussion", "ensodisc.html")):
        with open(os.path.join(folder, fname), "rb") as fh:
            out[key] = fh.read()
    return out


def page_data(mod, files, today):
    """What a build hands the page, from saved NOAA files, without the
    network and without writing anything: the same readers, the same
    cross-file check and the same figures run() uses."""
    rows = mod.parse_roni(files["roni"])
    probs = mod.parse_probabilities(files["probabilities"])
    disc = mod.parse_discussion(files["discussion"])
    mod.check_across_files(rows, probs, disc)
    figs = mod.compute_figures(rows)
    figs["event_label"] = mod.event_label(rows, figs["current_event"])
    reads = dict((key, {"bytes": files[key], "headers": {},
                        "saved": "(suite) %s" % fname})
                 for key, _u, fname in mod.READ_FILES)
    return {"reads": reads, "rows": rows, "probabilities": probs,
            "discussion": disc, "status": mod.enso_status(disc, today),
            "figures": figs, "built": today}


def run_case(mod, files, outage=None, state=None):
    """night_check() in a fresh throwaway folder, NOAA served from
    `files`, the page's state `state` (STATE by default). Returns (rc,
    line, every file under the folder)."""
    tmp = tempfile.mkdtemp(prefix="enso_night_")
    cwd = os.getcwd()
    real_get = mod._get
    try:
        os.chdir(tmp)
        os.makedirs(os.path.join("data", "earth"))
        with open(mod.STATE_FILE, "w", encoding="ascii",
                  newline="\n") as fh:
            json.dump(state or STATE, fh)
        by_url = dict((url, key) for key, url, _f in mod.READ_FILES)

        def fake_get(url):
            if outage:
                raise mod.EnsoBuildStop(outage)
            return files[by_url[url]], {}
        mod._get = fake_get
        rc, line = mod.night_check(TODAY)
        rc2, line2 = mod.night_check(TODAY)
        found = []
        for root, _d, names in os.walk("."):
            for n in names:
                found.append(os.path.relpath(os.path.join(root, n), ".")
                             .replace(os.sep, "/"))
        with open(mod.STATE_FILE, encoding="ascii") as fh:
            state_after = json.load(fh)
        return rc, line, sorted(found), (rc2, line2), state_after
    finally:
        mod._get = real_get
        os.chdir(cwd)
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    findings, checks = [], [0]

    def check(ok, name, detail):
        checks[0] += 1
        if not ok:
            findings.append("%s: %s" % (name, detail))

    gen_path = os.path.join(HERE, "enso_page_generator.py")
    mod = load(gen_path, "enso_under_test")
    real = fixture()
    copies = "data/earth/noaa_enso_reads/%s/" % TODAY.isoformat()
    state_file = "data/earth/el_nino_state.json"

    # The plant: a newer discussion, issued 10 December 2026.
    newer_disc = dict(real)
    newer_disc["discussion"] = real["discussion"].replace(
        b"12 November 2026", b"10 December 2026", 1)
    check(newer_disc["discussion"] != real["discussion"], "PLANT",
          "the discussion's date was not found to plant over")

    # 0. A planted fault in a copy of the module must be caught: the
    #    discussion's comparison turned off.
    tmpd = tempfile.mkdtemp(prefix="enso_fault_")
    try:
        with open(gen_path, "rb") as fh:
            src = fh.read()
        bad = src.replace(b'if disc["issued"] > shown:',
                          b'if disc["issued"] > shown and False:', 1)
        check(bad != src, "FAULT NOT PLANTED", "the comparison line moved")
        fpath = os.path.join(tmpd, "enso_fault.py")
        with open(fpath, "wb") as fh:
            fh.write(bad)
        faulty = load(fpath, "enso_fault")
        rc, line, _f, _second, _s = run_case(faulty, newer_disc)
        check(mod.NIGHT_FLAG not in line, "PLANTED FAULT NOT CAUGHT",
              "a module that ignores the discussion's date still said %r"
              % line)
    finally:
        shutil.rmtree(tmpd, ignore_errors=True)

    # 1. NOAA's files as the page shows them: CURRENT, nothing written.
    rc, line, found, second, state = run_case(mod, real)
    print("  today's real files:  %s" % line)
    check(rc == 0 and "CURRENT" in line and mod.NIGHT_FLAG not in line,
          "QUIET ON TODAY'S FILES", "said %r (exit %d)" % (line, rc))
    check(found == [state_file], "WROTE WHEN CURRENT",
          "files after the night: %s" % found)

    # 2. A newer discussion: EL NINO DUE, the three copies saved.
    rc, line, found, second, state = run_case(mod, newer_disc)
    print("  planted discussion:  %s" % line)
    check(rc == 0 and mod.NIGHT_FLAG in line, "DUE NOT FLAGGED",
          "a discussion of 10 December said %r (exit %d)" % (line, rc))
    want = sorted([state_file] + [copies + f for f in (
        "RONI.ascii.txt", "enso_probabilities.html", "ensodisc.html")])
    check(found == want, "COPIES NOT SAVED",
          "files after the night: %s, wanted %s" % (found, want))
    check(second[0] == 0 and mod.NIGHT_FLAG in second[1]
          and "already saved" in second[1], "SECOND NIGHT",
          "the same files a second night said %r" % (second[1],))
    check(state == STATE, "STATE CHANGED", "the night wrote %s" % state)
    check(not any(f.endswith((".html", ".png")) and "noaa_enso_reads"
                  not in f for f in found), "PAGE TOUCHED",
          "the night wrote %s" % found)
    with open(os.path.join(FIXTURE, "ensodisc.html"), "rb") as fh:
        check(fh.read() == real["discussion"], "FIXTURE CHANGED",
              "the saved discussion of Nov 16 changed")

    # 3. A newer RONI season.
    newer_roni = dict(real)
    newer_roni["roni"] = real["roni"].rstrip(b"\n") + b"\nSON  2026  2.10\n"
    rc, line, found, _s, _st = run_case(mod, newer_roni)
    check(rc == 0 and mod.NIGHT_FLAG in line and "RONI to SON 2026" in line,
          "RONI NOT FLAGGED", "a season SON 2026 said %r" % line)

    # 4. Chances issued in a later month.
    newer_p = dict(real)
    newer_p["probabilities"] = real["probabilities"].replace(
        b"Issued November 2026", b"Issued December 2026", 1)
    rc, line, found, _s, _st = run_case(mod, newer_p)
    check(rc == 0 and mod.NIGHT_FLAG in line
          and "chances issued December 2026" in line,
          "CHANCES NOT FLAGGED", "chances of December said %r" % line)

    # 5. NOAA unreachable: reported, nothing written.
    rc, line, found, _s, _st = run_case(mod, real, outage="timed out")
    check(rc == 1 and "UNREACHABLE" in line and found == [state_file],
          "OUTAGE", "an outage said %r (exit %d), files %s"
          % (line, rc, found))

    # 6. NOAA's words changed, with a newer discussion: the night reads
    #    only the dates, so it still says EL NINO DUE (Tony, Dec 10:
    #    "changes in NOAA's words should not create a fail"). Turned
    #    around from Nov 17, when a reworded sentence went UNREACHABLE.
    reworded = dict(newer_disc)
    reworded["discussion"] = newer_disc["discussion"].replace(
        b"historic event", b"large event")
    removed = dict(newer_disc)
    removed["discussion"] = re.sub(
        rb"Chances for a historic event.*?better than even odds\.", b"",
        newer_disc["discussion"], count=1, flags=re.S)
    for name, files in (("reworded", reworded), ("removed", removed)):
        check(b"historic event" not in files["discussion"], "PLANT",
              "the sentence was not %s" % name)
        rc, line, found, _s, _st = run_case(mod, files)
        check(rc == 0 and mod.NIGHT_FLAG in line
              and "discussion of 10 December 2026" in line,
              "WORDS CHANGED, NOT DUE",
              "a newer discussion with its sentence %s said %r (exit %d)"
              % (name, line, rc))

    # 8. NOAA's real files of 10 December 2026, against what the page
    #    showed that day: EL NINO DUE, naming the discussion of 10
    #    December (the night of Dec 10 said UNREACHABLE on them).
    dec10 = fixture(DEC10)
    rc, line, found, _s, _st = run_case(mod, dec10, state=STATE_DEC4)
    print("  NOAA's Dec 10 files: %s" % line[:150])
    check(rc == 0 and mod.NIGHT_FLAG in line
          and "discussion of 10 December 2026" in line
          and "chances issued December 2026" in line,
          "DEC 10 NOT DUE", "NOAA's files of 10 December said %r (exit %d)"
          % (line, rc))

    # 9. A date that cannot be read: EL NINO UNREAD, exit 0, the date
    #    named, and the three copies saved, the unreadable one among them
    #    (Tony, Dec 10, night: "Keep EL NINO UNREAD, and save the
    #    unreadable copy too"); a second night with the same files saves
    #    nothing more; the page's state is not changed.
    no_date = dict(newer_disc)
    no_date["discussion"] = newer_disc["discussion"].replace(
        b"CLIMATE PREDICTION CENTER/NCEP/NWS", b"CLIMATE CENTER", 1)
    check(no_date["discussion"] != newer_disc["discussion"], "PLANT",
          "the discussion's date line was not found to plant over")
    rc, line, found, second, state = run_case(mod, no_date)
    print("  unreadable date:     %s" % line[:150])
    check(rc == 0 and mod.NIGHT_UNREAD in line
          and "the discussion's issue date" in line
          and mod.NIGHT_FLAG not in line,
          "UNREAD", "an unreadable issue date said %r (exit %d)"
          % (line, rc))
    check(found == want and copies + "ensodisc.html" in line,
          "UNREADABLE COPY NOT SAVED", "files after the night: %s, "
          "wanted %s; the line said %r" % (found, want, line))
    check(second[0] == 0 and mod.NIGHT_UNREAD in second[1]
          and "already saved" in second[1], "UNREAD SECOND NIGHT",
          "the same files a second night said %r" % (second[1],))
    check(state == STATE, "UNREAD CHANGED STATE",
          "the night wrote %s" % state)
    both = dict(no_date)
    both["probabilities"] = real["probabilities"].replace(
        b"Issued November 2026", b"Issued sometime", 1)
    rc, line, found, _s, _st = run_case(mod, both)
    check(rc == 0 and mod.NIGHT_UNREAD in line
          and "the discussion's issue date" in line
          and "the chances' issue month" in line,
          "UNREAD NOT NAMED", "two unreadable dates said %r" % line)

    # 10. The chances page's own count of its seasons (Tony, Dec 10): a
    #     check only when its sentence is there. Its number against the
    #     table stops the build (the night, reading only the date, still
    #     says DUE); reworded or missing, the build goes on and its
    #     report says so.
    probs_real = mod.parse_probabilities(dec10["probabilities"])
    check(probs_real["stated_seasons"] == len(probs_real["seasons"]) == 9,
          "SEASONS READ", "NOAA's Dec 10 page gave %r for %d seasons"
          % (probs_real["stated_seasons"], len(probs_real["seasons"])))
    sentence = b"provided for 9 upcoming, overlapping 3-month seasons"
    variants = (
        ("disagrees", b"provided for 8 upcoming, overlapping 3-month "
                      b"seasons"),
        ("reworded", b"provided for 9 upcoming three-month seasons"),
        ("missing", b""))
    for name, new in variants:
        files = dict(dec10)
        files["probabilities"] = dec10["probabilities"].replace(sentence,
                                                                new, 1)
        check(files["probabilities"] != dec10["probabilities"], "PLANT",
              "the seasons sentence was not found to make it %s" % name)
        try:
            data = page_data(mod, files, DEC10_DAY)
            stop = None
        except mod.EnsoBuildStop as exc:
            data, stop = None, str(exc)
        if name == "disagrees":
            check(stop is not None and "says 8 seasons" in stop
                  and "holds 9" in stop, "COUNT NOT CHECKED",
                  "a page saying 8 seasons over a table of 9 gave %r"
                  % stop)
            rc, line, _f, _s, _st = run_case(mod, files, state=STATE_DEC4)
            check(rc == 0 and mod.NIGHT_FLAG in line, "NIGHT READ THE COUNT",
                  "the night on a page saying 8 seasons said %r" % line)
        else:
            check(stop is None, "WORDS STOPPED THE BUILD",
                  "the seasons sentence %s stopped it: %s" % (name, stop))
            report = mod.report_data(data) if data else ""
            check("no longer says 'provided for N" in report,
                  "SEASONS NOTE", "the seasons sentence %s: the report "
                  "did not say so" % name)

    # 11. The page: step 4 quotes NOAA's sentence of 10 December whole;
    #     with the sentence gone the build completes, step 4 has no
    #     quote, and the report says so in one line.
    data = page_data(mod, dec10, DEC10_DAY)
    steps = mod.page_steps(data)
    page = mod.page_bytes(data, steps).decode("ascii")
    check(page.count(DEC10_QUOTE) == 1, "QUOTE",
          "step 4 does not carry NOAA's sentence as approved")
    check("&#176;" in page and "NOAA writes" in page
          and not any(ord(ch) > 127 for ch in page), "DEGREE SIGN",
          "the degree sign did not reach the page as an entity")
    report = mod.report_data(data)
    check("(step 4 quotes it)" in report and "read out" not in report,
          "REPORT QUOTE", "the report does not print the sentence alone")
    cut = dict(dec10)
    cut["discussion"] = re.sub(
        rb"While the odds in the .*?November-January season\.", b"",
        dec10["discussion"], count=1, flags=re.S)
    check(b"historic event" not in cut["discussion"], "PLANT",
          "the Dec 10 sentence was not removed")
    try:
        data = page_data(mod, cut, DEC10_DAY)
        steps = mod.page_steps(data)
        page = mod.page_bytes(data, steps).decode("ascii")
        report = mod.report_data(data)
        check("NOAA writes" not in page and "historic event" not in page,
              "QUOTE LEFT IN", "step 4 still quotes a sentence")
        check(report.count("NOTE: the discussion of 10 December 2026 has "
                           "no sentence on a 'historic event'") == 1,
              "NO SENTENCE NOT SAID", "the report does not say it in one "
              "line")
    except mod.EnsoBuildStop as exc:
        check(False, "NO SENTENCE STOPPED THE BUILD", str(exc))

    # 7. The runner: the folder output, the gate and the title.
    runner = load(os.path.join(HERE, "orrery_maintenance_run.py"),
                  "runner_under_test")
    allowed = ["data/earth/noaa_enso_reads/", "data/nightly_run_record.json"]
    check(runner.night_allowed(copies + "ensodisc.html", allowed),
          "COPY REFUSED", "the night may not commit a dated copy")
    check(not runner.night_allowed("data/earth/el_nino.html", allowed),
          "PAGE ALLOWED", "the night may commit the page")
    check(not runner.night_allowed("data/earth/noaa_enso_reads_x.txt",
                                   allowed),
          "SIBLING ALLOWED", "a name beside the folder is allowed")
    rows = [r for r in runner.night_rows()[0] if r[0] == "El Nino check"]
    check(rows and rows[0][2] == ["data/earth/noaa_enso_reads/"],
          "ROW", "the night's El Nino row is %s" % rows)
    tmpr = tempfile.mkdtemp(prefix="enso_title_")
    try:
        os.makedirs(os.path.join(tmpr, "data"))
        # The third case is the night of Nov 17 (c69b53b): the check
        # says CURRENT and this suite's own pass line names EL NINO DUE.
        suite_line = ("PASS -- 21 checks: ... each flag EL NINO DUE and "
                      "save the copies once")
        for verdict, want_title, extra in (
                ("EL NINO DUE -- NOAA has newer", "EL NINO DUE ", []),
                ("EL NINO UNREAD -- NOAA's files were read, but not the "
                 "discussion's issue date", "EL NINO UNREAD ", []),
                ("CURRENT -- the page shows NOAA's latest", "", []),
                ("CURRENT -- the page shows NOAA's latest", "",
                 [{"row": "El Nino check suite",
                   "verdict": suite_line}])):
            with open(os.path.join(tmpr, runner.NIGHT_RECORD), "w") as fh:
                json.dump({"rows": [{"row": "El Nino check",
                                     "verdict": verdict}] + extra}, fh)
            got = runner.night_title_flags(tmpr)
            check(got == want_title, "TITLE",
                  "a verdict %r gave the title flag %r" % (verdict, got))
        # The gate: EL NINO UNREAD (exit 0) and UNREACHABLE (exit 1,
        # reported) leave the night green. Rows as the runner records a
        # night generator: (label, rc, seconds, note, output, False).
        gens = runner.night_rows()[0]
        for rc_row, note, want_reported in (
                (0, "EL NINO CHECK: EL NINO UNREAD -- NOAA's files were "
                    "read, but not the discussion's issue date", []),
                (1, "EL NINO CHECK: UNREACHABLE -- NOAA: timed out",
                 ["El Nino check"])):
            problems, reported, _in = runner.night_gate(
                tmpr, [("El Nino check", rc_row, 1.0, note, "", False)],
                gens, changed=[])
            check(problems == [] and reported == want_reported, "GATE",
                  "a verdict %r gave problems %s, reported %s"
                  % (note, problems, reported))
    finally:
        shutil.rmtree(tmpr, ignore_errors=True)

    if findings:
        for f in findings:
            print("  FINDING %s" % f)
        print("EL NINO CHECK SUITE: FAIL -- %d of %d checks failed"
              % (len(findings), checks[0]))
        return 1
    print("EL NINO CHECK SUITE: PASS -- %d checks: a planted fault caught; "
          "a newer discussion, RONI season and chances each flag EL NINO "
          "DUE and save the copies once; NOAA's files as the page shows "
          "them write nothing; an outage is reported; NOAA's sentence "
          "reworded or removed still flags, and so do NOAA's files of 10 "
          "December; an unreadable date says EL NINO UNREAD and keeps "
          "the copies; the chances' "
          "count of seasons stops only on a wrong number; step 4 quotes "
          "NOAA's sentence whole, or leaves it out and says so; the page "
          "is never touched; the folder output, the gate and the commit "
          "title hold." % checks[0])
    return 0


if __name__ == "__main__":
    sys.exit(main())
