"""check_L558_quotations_20261214.py -- a second read, by script, of the
quotations in the two L-558 research reports (the planets' surfaces, the
giants' outer parts) against each page's own text.

A CHECK. It repairs nothing and edits neither report. Brief:
documentation/COORD_L558_quotations_second_read_brief_20261214.md.

Commands (run from the orrery folder, with python -I):
  list    print every quoted string the brief's pattern finds, by section
  fetch   download each source's page as the server sends it, into the
          scratch folder named by PAGES_DIR, and write its manifest
  plant   the planted faults: show the check can fail
  check   match every SOURCE quotation and FIGURE row; write the JSON

Role: dev_tools
Domain: dev_tools
Module updated: 2026-12-14 with Anthropic's Claude Opus 5.5 (L-558).
"""
import hashlib
import html as htmlmod
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ORRERY = os.path.abspath(os.path.join(HERE, '..', '..'))
DOC = os.path.join(ORRERY, 'documentation')
OUT_JSON = os.path.join(HERE, 'check_L558_quotations_20261214.json')
PAGES_DIR = os.environ.get(
    'L558_PAGES',
    r'C:\Users\tonyq\AppData\Local\Temp\claude\s\916658153404\scratchpad\L558_pages')

SURF = 'REPORT_L558_surfaces_research_20261213.md'
GIANT = 'REPORT_L558_giants_structure_20261214.md'

# The brief's table: (report, section name, first line, last line, count
# the brief gives for the pattern).
SECTIONS = [
    (SURF, 'The four giants: what the surface is', 166, 201, 18),
    (SURF, '1. Mercury', 202, 269, 26),
    (SURF, '2. Venus', 270, 341, 26),
    (SURF, '3. Mars', 342, 437, 31),
    (SURF, '4. Jupiter', 438, 516, 24),
    (SURF, '5. Saturn', 517, 605, 30),
    (SURF, '6. Uranus', 606, 676, 28),
    (SURF, '7. Neptune', 677, 772, 31),
    (SURF, '8. Pluto', 773, 909, 66),
    (GIANT, 'The findings in brief', 68, 105, 6),
    (GIANT, '1. Jupiter, The outer part', 391, 432, 18),
    (GIANT, '2. Saturn, The outer part', 488, 531, 27),
    (GIANT, '3. Uranus, The outer part', 579, 616, 18),
    (GIANT, '4. Neptune, The outer part', 659, 694, 21),
    (GIANT, "6. The first report's figures", 725, 740, 32),
]

PATTERN = re.compile(r'"[^"]{12,}"')


def report_lines(name):
    with open(os.path.join(DOC, name), 'rb') as f:
        raw = f.read()
    return raw.decode('utf-8').replace('\r\n', '\n').split('\n')


def extract():
    """Every quoted string the brief's pattern finds, section by section.
    The section's lines are joined with newlines, so a quotation that runs
    over a line break is found, as the brief's count found it."""
    out = []
    cache = {}
    for rep, sec, a, b, expect in SECTIONS:
        if rep not in cache:
            cache[rep] = report_lines(rep)
        L = cache[rep]
        text = '\n'.join(L[a - 1:b])
        starts = [0]
        for ln in L[a - 1:b]:
            starts.append(starts[-1] + len(ln) + 1)
        found = list(PATTERN.finditer(text))
        if len(found) != expect:
            sys.exit('STOP: %s %s: the pattern finds %d, the brief says %d'
                     % (rep, sec, len(found), expect))
        for k, m in enumerate(found):
            off = m.start()
            line = a + max(i for i, s in enumerate(starts) if s <= off)
            out.append({
                'id': '%s-%02d-%02d' % ('S' if rep == SURF else 'G',
                                        SECTIONS.index((rep, sec, a, b, expect)),
                                        k + 1),
                'report': rep, 'section': sec, 'line': line,
                'text': m.group(0)[1:-1],
            })
    return out


def _is_open(text, i):
    before = text[i - 1] if i > 0 else ' '
    after = text[i + 1] if i + 1 < len(text) else ' '
    if after in ' \n':
        return False
    return before in ' \n([' or i == 0


def extract_paired():
    """A second reading of the same sections: each quotation mark is an
    opening mark (after a space or bracket, before a letter) or a closing
    one, and marks are paired by a stack, so a quotation inside a
    quotation stays inside it. Returns the OUTERMOST quotations of 12 or
    more characters. Used only to find the quotations the brief's
    pattern missed by pairing the wrong marks."""
    out = []
    cache = {}
    for rep, sec, a, b, expect in SECTIONS:
        if rep not in cache:
            cache[rep] = report_lines(rep)
        L = cache[rep]
        text = '\n'.join(L[a - 1:b])
        starts = [0]
        for ln in L[a - 1:b]:
            starts.append(starts[-1] + len(ln) + 1)
        stack = []
        for i, ch in enumerate(text):
            if ch != '"':
                continue
            if _is_open(text, i):
                stack.append(i)
            elif stack:
                s = stack.pop()
                if not stack and i - s - 1 >= 12:
                    line = a + max(k for k, st in enumerate(starts) if st <= s)
                    out.append({'report': rep, 'section': sec, 'line': line,
                                'text': text[s + 1:i]})
        if stack:
            print('note: %s: %d opening marks left unclosed' % (sec, len(stack)))
    return out


def missed_by_pattern():
    have = set((q['report'], q['text']) for q in extract())
    out = []
    for q in extract_paired():
        if (q['report'], q['text']) not in have:
            out.append(q)
    for k, q in enumerate(out):
        q['id'] = 'M-%03d' % (k + 1)
    return out


def cmd_list():
    for q in extract():
        t = re.sub(r'\s+', ' ', q['text'])
        print('%s L%d | %s' % (q['id'], q['line'], t[:110]))
    print('--- missed by the pattern, found by pairing the marks:')
    for q in missed_by_pattern():
        t = re.sub(r'\s+', ' ', q['text'])
        print('%s L%d %s | %s' % (q['id'], q['line'], q['report'][:12], t[:110]))


# ---------------------------------------------------------------------
# THE SOURCES: each short name as the reports give it, with the address
# from the report's own list of sources. Where a list gives an abstract
# page and the quotation is from the paper's body, the same document's
# full text at the same host is added second, and the output names which
# address the quotation was found at.
# ---------------------------------------------------------------------
NSSDC = 'https://nssdc.gsfc.nasa.gov/planetary/factsheet/'
SOURCES = {
    'FS_MERCURY': [NSSDC + 'mercuryfact.html'],
    'FS_VENUS': [NSSDC + 'venusfact.html'],
    'FS_MARS': [NSSDC + 'marsfact.html'],
    'FS_JUPITER': [NSSDC + 'jupiterfact.html'],
    'FS_SATURN': [NSSDC + 'saturnfact.html'],
    'FS_URANUS': [NSSDC + 'uranusfact.html'],
    'FS_NEPTUNE': [NSSDC + 'neptunefact.html'],
    'FS_PLUTO': [NSSDC + 'plutofact.html'],
    'FS_NOTES': [NSSDC + 'planetfact_notes.html'],
    'JPLPHYS': ['https://ssd.jpl.nasa.gov/planets/phys_par.html'],
    'NF_MERCURY': ['https://science.nasa.gov/mercury/facts/'],
    'NF_VENUS': ['https://science.nasa.gov/venus/venus-facts/'],
    'NF_MARS': ['https://science.nasa.gov/mars/facts/'],
    'NF_JUPITER': ['https://science.nasa.gov/jupiter/jupiter-facts/'],
    'NF_SATURN': ['https://science.nasa.gov/saturn/facts/'],
    'NF_URANUS': ['https://science.nasa.gov/uranus/facts/'],
    'NF_NEPTUNE': ['https://science.nasa.gov/neptune/neptune-facts/'],
    'NF_PLUTO': ['https://science.nasa.gov/dwarf-planets/pluto/facts/'],
    # B3 in the first report, PRSA2016 in the second: one paper.
    'B3': ['https://arxiv.org/abs/1605.09788', 'https://arxiv.org/pdf/1605.09788'],
    'NIMMO': ['https://arxiv.org/abs/1603.00821'],
    'SORI': ['https://scixplorer.org/abs/2018E&PSL.489...92S/abstract',
             'https://doi.org/10.1016/j.epsl.2018.02.033'],  # both in the report's list
    'KNAPMEYER': ['https://pubmed.ncbi.nlm.nih.gov/34437117/'],
    'JPLINSIGHT': ['https://www.jpl.nasa.gov/news/nasas-insight-reveals-the-deep-interior-of-mars/'],
    'CONNERNEY': ['https://mgs-mager.gsfc.nasa.gov/publications/grl_28_connerney/grl_28_connerney_paper.html'],
    'MAVEN_MAP': ['https://science.nasa.gov/wp-content/uploads/2023/05/NuggetFirst3_DMapofMarsMagneticTopology20171013.pdf'],
    'NEPTUNE_CYCLE': ['https://science.nasa.gov/missions/hubble/neptunes-disappearing-clouds-linked-to-the-solar-cycle/'],
    'CHAVEZ': ['https://arxiv.org/abs/2307.08157'],
    'FROZEN_PLAINS': ['https://www.nasa.gov/news-release/nasas-new-horizons-discovers-frozen-plains-in-the-heart-of-plutos-heart/'],
    'SECOND_RANGE': ['https://www.nasa.gov/image-article/nasas-new-horizons-finds-second-mountain-range-plutos-heart/'],
    'FLOATING_HILLS': ['https://science.nasa.gov/photojournal/plutos-mysterious-floating-hills/'],
    'TRILLING': ['https://pmc.ncbi.nlm.nih.gov/articles/PMC4720356/'],
    'MCKINNON': ['https://pubmed.ncbi.nlm.nih.gov/27251279/'],
    'GAZETTEER': ['https://planetarynames.wr.usgs.gov/Feature/16257'],
    'SPRINGER_A2018': ['https://link.springer.com/article/10.1007/s10569-017-9805-5'],
    'RDCU': ['https://rdcu.be/b32V4'],
    'WP_GEO_VENUS': ['https://en.wikipedia.org/wiki/Geology_of_Venus'],
    'WP_ATM_JUPITER': ['https://en.wikipedia.org/wiki/Atmosphere_of_Jupiter'],
    'WP_ATM_SATURN': ['https://en.wikipedia.org/wiki/Atmosphere_of_Saturn'],
    'WP_ATM_URANUS': ['https://en.wikipedia.org/wiki/Atmosphere_of_Uranus'],
    'WP_ATM_NEPTUNE': ['https://en.wikipedia.org/wiki/Atmosphere_of_Neptune'],
    'WP_TOMBAUGH': ['https://en.wikipedia.org/wiki/Tombaugh_Regio'],
    'WP_SPUTNIK': ['https://en.wikipedia.org/wiki/Sputnik_Planitia'],
    'WP_CTHULHU': ['https://en.wikipedia.org/wiki/Cthulhu_Macula'],
    # The giants report's handles.
    'MILITZER2022': ['https://iopscience.iop.org/article/10.3847/PSJ/ac7ec8'],
    'LINDAL1981': ['http://earthref.org/ERR/27971/'],
    'GUPTA2022': ['https://arxiv.org/pdf/2205.12926'],
    'SEIFF1998': ['http://earthref.org/ERR/61065/'],
    'IRWIN2025': ['https://ora.ox.ac.uk/objects/uuid:f781e0b0-545d-4719-881e-a71dc4e441ce/files/rrj430664b'],
    'ATREYA2005': ['https://public.websites.umich.edu/~atreya/Chapters/2005_JovianCloud_Multiprobes.pdf'],
    'GARCIAMUNOZ2017': ['https://arxiv.org/pdf/1712.02994'],
    'MENDILLO2022': ['https://par.nsf.gov/servlets/purl/10319109'],
    'FORTNEY2023': ['https://arxiv.org/pdf/2304.09215'],
    'MANKOVICH2021': ['https://ar5iv.labs.arxiv.org/html/2104.13385'],
    'MILITZER2019': ['https://arxiv.org/pdf/1905.08907'],
    'IESS2019T': ['https://pds-atmospheres.nmsu.edu/data_and_services/atmospheres_data/Cassini/logs/Iess-Science-2019.pdf'],
    'INGERSOLL2020': ['https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8753610/fullTextXML'],
    'ATREYA2024': ['https://arxiv.org/pdf/2205.06914'],
    'FLETCHER2016': ['https://arxiv.org/pdf/1510.05690'],
    'FLETCHER2023': ['https://ar5iv.labs.arxiv.org/html/2012.09288'],
    'STROBEL2016': ['https://arxiv.org/pdf/1610.07669'],
    'ACHTERBERG2020': ['https://iopscience.iop.org/article/10.3847/PSJ/ab9cb6'],
    'SANCHEZLAVEGA2016': ['https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5105178/fullTextXML'],
    'CHOI2009': ['https://arxiv.org/abs/1301.6124'],
    'CAO2020': ['https://arxiv.org/pdf/1911.06952'],
    'ARCHINAL2018': ['https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/atoms/files/WGCCRE2015reprint.pdf'],
    'HELLED2025': ['https://arxiv.org/html/2504.18219v1'],
    'HF2020': ['https://ar5iv.labs.arxiv.org/html/2007.10783'],
    'HNG2019': ['https://ar5iv.labs.arxiv.org/html/1909.04891'],
    'NETTELMANN2013': ['https://ar5iv.labs.arxiv.org/html/1207.2309'],
    'MF2022': ['https://arxiv.org/html/2203.13221'],
    'FLETCHER2021': ['https://arxiv.org/pdf/2105.06377'],
    'LINDAL1987': ['http://earthref.org/ERR/30306/'],
    'HERBERT1987': ['https://spacewx.com/wp-content/uploads/2024/02/P_HEL_PSSD_U_JGR_1987.pdf'],
    'ORTON2014': ['https://www.arxiv.org/pdf/1407.2120'],
    'HUESO2020': ['https://arxiv.org/html/2111.15494v1'],
    'MELIN2020': ['https://ar5iv.labs.arxiv.org/html/2009.02071'],
    'IRWIN2022': ['https://ar5iv.labs.arxiv.org/html/2201.04516'],
    'MOSES2020': ['https://ar5iv.labs.arxiv.org/html/2006.11367'],
    'DOUCOT2026': ['https://arxiv.org/html/2608.13157'],
    'LINDAL1990': ['http://earthref.org/ERR/11978/'],
    'TYLER1989': ['https://www.osti.gov/biblio/5452676'],
    'CONRATH1991': ['http://earthref.org/ERR/32427/'],
    'IRWIN2019H2S': ['https://arxiv.org/abs/1812.05382'],
    'IRWIN2019CH4': ['https://arxiv.org/abs/1905.03516'],
    'DOBRIJEVIC2020': ['https://ar5iv.labs.arxiv.org/html/2011.07984'],
    'HAMMEL1989': ['https://ntrs.nasa.gov/citations/19890067149'],
    'FITZPATRICK2014': ['https://ar5iv.labs.arxiv.org/html/1312.2676'],
}
SOURCES['PRSA2016'] = SOURCES['B3']

# ---------------------------------------------------------------------
# THE KINDS. One line per quoted string: id, kind, then for SOURCE the
# source short names ("+" means it is given as each one's words; "|"
# as any one's), for OURS what the words are, and the report line,
# which the script checks, so an edited report cannot shift the table
# silently.
#   SOURCE  words a report gives as a source's: checked
#   OURS    the orrery's words (claim), a row's or a file's text (row,
#           comment, file, worksheet, label), a draft for a visitor
#           (draft), Tony's words (tony): listed and counted
#   UNCLEAR the session cannot tell: listed and counted
#   GAP     not a quotation as the report gives it: the brief's pattern
#           paired the closing mark of one quotation with the opening
#           mark of the next, or cut a quotation at a quotation inside
#           it. Listed and counted; the quotation it broke is found by
#           pairing the marks and checked as an M- record.
# ---------------------------------------------------------------------
KINDS = """
S-00-01 SOURCE FS_JUPITER+FS_SATURN+FS_URANUS+FS_NEPTUNE 171
S-00-02 SOURCE FS_SATURN+FS_URANUS+FS_NEPTUNE 172
S-00-03 SOURCE FS_NOTES 174
S-00-04 SOURCE FS_NOTES 176
S-00-05 SOURCE B3 178
S-00-06 SOURCE NF_JUPITER+NF_SATURN 180
S-00-07 SOURCE NF_URANUS 181
S-00-08 SOURCE NF_NEPTUNE 181
S-00-09 GAP - 184
S-00-10 SOURCE B3 186
S-00-11 SOURCE WP_ATM_JUPITER 189
S-00-12 SOURCE WP_ATM_JUPITER 190
S-00-13 GAP - 191
S-00-14 SOURCE WP_ATM_URANUS 192
S-00-15 SOURCE WP_ATM_NEPTUNE 193
S-00-16 OURS tony 196
S-00-17 SOURCE NF_JUPITER 198
S-00-18 SOURCE NF_SATURN 199
S-01-01 OURS row 205
S-01-02 SOURCE FS_MERCURY 207
S-01-03 SOURCE FS_MERCURY 208
S-01-04 SOURCE FS_MERCURY 208
S-01-05 SOURCE JPLPHYS 210
S-01-06 GAP - 211
S-01-07 SOURCE JPLPHYS 212
S-01-08 OURS claim 220
S-01-09 SOURCE NF_MERCURY 221
S-01-10 SOURCE SORI 222
S-01-11 OURS claim 224
S-01-12 SOURCE NF_MERCURY 225
S-01-13 OURS claim 227
S-01-14 SOURCE NF_MERCURY 228
S-01-15 OURS claim 229
S-01-16 GAP - 230
S-01-17 GAP - 232
S-01-18 GAP - 234
S-01-19 GAP - 236
S-01-20 GAP - 240
S-01-21 GAP - 242
S-01-22 GAP - 245
S-01-23 SOURCE SORI 246
S-01-24 SOURCE SORI 249
S-01-25 SOURCE SORI 250
S-01-26 OURS draft 265
S-02-01 OURS row 273
S-02-02 SOURCE FS_VENUS 275
S-02-03 SOURCE FS_VENUS 275
S-02-04 SOURCE FS_VENUS 276
S-02-05 OURS claim 283
S-02-06 SOURCE NF_VENUS 284
S-02-07 SOURCE WP_GEO_VENUS 286
S-02-08 SOURCE WP_GEO_VENUS 286
S-02-09 OURS claim 288
S-02-10 SOURCE WP_GEO_VENUS 290
S-02-11 SOURCE WP_GEO_VENUS 292
S-02-12 SOURCE NF_VENUS 297
S-02-13 OURS claim 298
S-02-14 OURS claim 301
S-02-15 SOURCE NF_VENUS 302
S-02-16 SOURCE WP_GEO_VENUS 304
S-02-17 OURS claim 306
S-02-18 SOURCE JPLINSIGHT 308
S-02-19 OURS claim 309
S-02-20 SOURCE NF_VENUS 311
S-02-21 SOURCE NF_VENUS 313
S-02-22 OURS claim 315
S-02-23 SOURCE NF_VENUS 316
S-02-24 SOURCE WP_GEO_VENUS 319
S-02-25 OURS draft 334
S-02-26 GAP - 338
S-03-01 OURS row 345
S-03-02 SOURCE SPRINGER_A2018 348
S-03-03 SOURCE RDCU 350
S-03-04 SOURCE FS_MARS 353
S-03-05 SOURCE FS_MARS 353
S-03-06 SOURCE FS_MARS 354
S-03-07 OURS claim 363
S-03-08 SOURCE NF_MARS 364
S-03-09 OURS claim 366
S-03-10 SOURCE JPLINSIGHT 368
S-03-11 OURS claim 370
S-03-12 SOURCE KNAPMEYER 371
S-03-13 SOURCE KNAPMEYER 373
S-03-14 SOURCE NF_MARS 375
S-03-15 SOURCE JPLINSIGHT 376
S-03-16 OURS claim 380
S-03-17 OURS claim 382
S-03-18 SOURCE NF_MARS 383
S-03-19 SOURCE MAVEN_MAP 384
S-03-20 OURS claim 386
S-03-21 SOURCE CONNERNEY 389
S-03-22 OURS claim 394
S-03-23 SOURCE NF_MARS 395
S-03-24 SOURCE CONNERNEY 397
S-03-25 OURS claim 399
S-03-26 SOURCE MAVEN_MAP 400
S-03-27 OURS claim 403
S-03-28 OURS worksheet 409
S-03-29 SOURCE KNAPMEYER 415
S-03-30 GAP - 418
S-03-31 GAP - 433
S-04-01 OURS row 441
S-04-02 SOURCE B3 443
S-04-03 SOURCE B3 443
S-04-04 SOURCE B3 447
S-04-05 SOURCE B3 450
S-04-06 SOURCE FS_JUPITER 453
S-04-07 SOURCE FS_JUPITER 454
S-04-08 OURS claim 465
S-04-09 SOURCE NF_JUPITER 466
S-04-10 OURS claim 468
S-04-11 SOURCE NF_JUPITER 470
S-04-12 OURS claim 474
S-04-13 SOURCE NF_JUPITER 475
S-04-14 SOURCE FS_JUPITER 478
S-04-15 OURS claim 480
S-04-16 SOURCE NF_JUPITER 481
S-04-17 SOURCE NF_JUPITER 482
S-04-18 OURS claim 484
S-04-19 SOURCE FS_JUPITER 485
S-04-20 SOURCE FS_JUPITER 486
S-04-21 OURS claim 489
S-04-22 SOURCE FS_JUPITER 497
S-04-23 SOURCE FS_JUPITER 501
S-04-24 OURS draft 510
S-05-01 OURS row 520
S-05-02 SOURCE FS_SATURN 523
S-05-03 SOURCE FS_SATURN 524
S-05-04 SOURCE FS_SATURN 524
S-05-05 OURS comment 529
S-05-06 OURS claim 532
S-05-07 SOURCE FS_SATURN 533
S-05-08 SOURCE NF_SATURN 536
S-05-09 OURS claim 538
S-05-10 SOURCE FS_SATURN 539
S-05-11 SOURCE FS_SATURN 540
S-05-12 OURS claim 542
S-05-13 SOURCE NF_SATURN 543
S-05-14 OURS claim 545
S-05-15 SOURCE NF_SATURN 546
S-05-16 OURS claim 549
S-05-17 SOURCE NF_NEPTUNE 551
S-05-18 OURS claim 552
S-05-19 SOURCE NF_SATURN 554
S-05-20 SOURCE FS_SATURN 556
S-05-21 OURS claim 559
S-05-22 GAP - 560
S-05-23 GAP - 563
S-05-24 GAP - 565
S-05-25 GAP - 568
S-05-26 GAP - 570
S-05-27 GAP - 573
S-05-28 GAP - 578
S-05-29 GAP - 584
S-05-30 GAP - 589
S-06-01 OURS row 609
S-06-02 SOURCE FS_URANUS 612
S-06-03 SOURCE FS_URANUS 613
S-06-04 SOURCE FS_URANUS 613
S-06-05 OURS comment 618
S-06-06 OURS comment 620
S-06-07 OURS claim 625
S-06-08 OURS claim 627
S-06-09 SOURCE WP_ATM_URANUS 628
S-06-10 OURS claim 629
S-06-11 SOURCE WP_ATM_URANUS 630
S-06-12 SOURCE WP_ATM_URANUS 631
S-06-13 OURS claim 633
S-06-14 OURS claim 635
S-06-15 SOURCE WP_ATM_URANUS 636
S-06-16 OURS claim 638
S-06-17 SOURCE FS_URANUS 639
S-06-18 SOURCE NF_URANUS 640
S-06-19 OURS claim 641
S-06-20 SOURCE WP_ATM_URANUS 642
S-06-21 OURS claim 644
S-06-22 SOURCE FS_URANUS 647
S-06-23 SOURCE WP_ATM_URANUS 650
S-06-24 GAP - 653
S-06-25 GAP - 653
S-06-26 GAP - 658
S-06-27 GAP - 661
S-06-28 GAP - 663
S-07-01 OURS row 680
S-07-02 SOURCE FS_NEPTUNE 683
S-07-03 SOURCE FS_NEPTUNE 684
S-07-04 SOURCE FS_NEPTUNE 684
S-07-05 OURS claim 689
S-07-06 SOURCE FS_NEPTUNE 691
S-07-07 OURS claim 695
S-07-08 SOURCE NF_NEPTUNE 697
S-07-09 SOURCE NF_NEPTUNE 698
S-07-10 OURS claim 703
S-07-11 SOURCE NF_NEPTUNE 704
S-07-12 OURS claim 707
S-07-13 SOURCE WP_ATM_NEPTUNE 709
S-07-14 OURS claim 712
S-07-15 SOURCE NF_NEPTUNE 713
S-07-16 SOURCE FS_NEPTUNE 714
S-07-17 OURS claim 715
S-07-18 SOURCE FS_NEPTUNE 717
S-07-19 OURS claim 721
S-07-20 SOURCE NF_NEPTUNE 723
S-07-21 OURS claim 724
S-07-22 SOURCE NF_NEPTUNE 725
S-07-23 SOURCE FS_NEPTUNE 727
S-07-24 OURS claim 729
S-07-25 SOURCE NEPTUNE_CYCLE 732
S-07-26 SOURCE NEPTUNE_CYCLE 733
S-07-27 SOURCE CHAVEZ 735
S-07-28 OURS comment 739
S-07-29 GAP - 746
S-07-30 GAP - 753
S-07-31 GAP - 755
S-08-01 OURS row 776
S-08-02 SOURCE NIMMO 778
S-08-03 SOURCE NIMMO 779
S-08-04 SOURCE NIMMO 781
S-08-05 SOURCE NIMMO 782
S-08-06 SOURCE NIMMO 783
S-08-07 SOURCE FS_PLUTO 787
S-08-08 SOURCE FS_PLUTO 787
S-08-09 SOURCE FS_PLUTO 788
S-08-10 SOURCE NIMMO 789
S-08-11 SOURCE NIMMO 793
S-08-12 OURS claim 797
S-08-13 SOURCE MCKINNON 800
S-08-14 SOURCE NF_PLUTO 802
S-08-15 OURS claim 803
S-08-16 OURS claim 805
S-08-17 OURS claim 810
S-08-18 SOURCE MCKINNON 812
S-08-19 SOURCE MCKINNON 812
S-08-20 OURS claim 815
S-08-21 SOURCE NF_PLUTO 816
S-08-22 OURS claim 818
S-08-23 OURS claim 822
S-08-24 SOURCE SECOND_RANGE 823
S-08-25 SOURCE NF_PLUTO 826
S-08-26 OURS claim 828
S-08-27 SOURCE NF_PLUTO 829
S-08-28 OURS claim 831
S-08-29 GAP - 833
S-08-30 GAP - 833
S-08-31 SOURCE FLOATING_HILLS 835
S-08-32 SOURCE FLOATING_HILLS 838
S-08-33 OURS claim 839
S-08-34 GAP - 841
S-08-35 GAP - 841
S-08-36 GAP - 842
S-08-37 GAP - 843
S-08-38 GAP - 844
S-08-39 GAP - 845
S-08-40 SOURCE GAZETTEER 846
S-08-41 SOURCE GAZETTEER 847
S-08-42 SOURCE WP_CTHULHU 847
S-08-43 GAP - 849
S-08-44 GAP - 850
S-08-45 GAP - 852
S-08-46 OURS claim 855
S-08-47 OURS claim 857
S-08-48 SOURCE MCKINNON 858
S-08-49 SOURCE NF_PLUTO 860
S-08-50 OURS claim 862
S-08-51 SOURCE FLOATING_HILLS 862
S-08-52 SOURCE FLOATING_HILLS 863
S-08-53 OURS claim 865
S-08-54 SOURCE FROZEN_PLAINS 866
S-08-55 OURS claim 868
S-08-56 SOURCE TRILLING 869
S-08-57 SOURCE MCKINNON 871
S-08-58 SOURCE FROZEN_PLAINS 873
S-08-59 SOURCE NIMMO 881
S-08-60 SOURCE NIMMO 883
S-08-61 GAP - 886
S-08-62 GAP - 887
S-08-63 GAP - 890
S-08-64 GAP - 892
S-08-65 GAP - 895
S-08-66 GAP - 904
G-09-01 SOURCE LINDAL1987 73
G-09-02 SOURCE LINDAL1990 74
G-09-03 SOURCE MILITZER2022 77
G-09-04 SOURCE ARCHINAL2018 78
G-09-05 GAP - 86
G-09-06 GAP - 89
G-10-01 SOURCE MILITZER2022 393
G-10-02 SOURCE PRSA2016 394
G-10-03 SOURCE LINDAL1981 398
G-10-04 SOURCE PRSA2016 400
G-10-05 SOURCE IRWIN2025 402
G-10-06 SOURCE ATREYA2005 405
G-10-07 SOURCE ATREYA2005 407
G-10-08 SOURCE IRWIN2025 410
G-10-09 SOURCE IRWIN2025 412
G-10-10 SOURCE SEIFF1998 416
G-10-11 SOURCE LINDAL1981 417
G-10-12 SOURCE SEIFF1998 418
G-10-13 SOURCE SEIFF1998 420
G-10-14 SOURCE GARCIAMUNOZ2017 422
G-10-15 GAP - 424
G-10-16 GAP - 426
G-10-17 GAP - 428
G-10-18 SOURCE MENDILLO2022 431
G-11-01 GAP - 490
G-11-02 SOURCE ARCHINAL2018 491
G-11-03 SOURCE ARCHINAL2018 491
G-11-04 SOURCE MANKOVICH2021 492
G-11-05 SOURCE IESS2019T 494
G-11-06 SOURCE ARCHINAL2018 496
G-11-07 SOURCE ATREYA2024 498
G-11-08 SOURCE FLETCHER2023 501
G-11-09 SOURCE FLETCHER2016 502
G-11-10 SOURCE FLETCHER2016 502
G-11-11 SOURCE FLETCHER2016 504
G-11-12 SOURCE FLETCHER2016 505
G-11-13 SOURCE INGERSOLL2020 507
G-11-14 SOURCE ATREYA2024 508
G-11-15 SOURCE FLETCHER2023 509
G-11-16 SOURCE FLETCHER2023 510
G-11-17 SOURCE FLETCHER2016 511
G-11-18 SOURCE FLETCHER2016 513
G-11-19 SOURCE FLETCHER2016 513
G-11-20 SOURCE STROBEL2016 515
G-11-21 SOURCE STROBEL2016 516
G-11-22 SOURCE STROBEL2016 518
G-11-23 SOURCE ATREYA2024 520
G-11-24 SOURCE STROBEL2016 521
G-11-25 SOURCE STROBEL2016 524
G-11-26 SOURCE ATREYA2024 527
G-11-27 SOURCE CAO2020 529
G-12-01 SOURCE LINDAL1987 581
G-12-02 SOURCE LINDAL1987 584
G-12-03 SOURCE FLETCHER2021 586
G-12-04 SOURCE FLETCHER2021 587
G-12-05 SOURCE FLETCHER2021 589
G-12-06 SOURCE FLETCHER2021 590
G-12-07 SOURCE HUESO2020 591
G-12-08 SOURCE FS_URANUS 592
G-12-09 SOURCE LINDAL1987 598
G-12-10 GAP - 600
G-12-11 GAP - 601
G-12-12 GAP - 604
G-12-13 GAP - 605
G-12-14 GAP - 607
G-12-15 SOURCE HERBERT1987 611
G-12-16 SOURCE HERBERT1987 612
G-12-17 SOURCE HERBERT1987 612
G-12-18 SOURCE HERBERT1987 614
G-13-01 SOURCE LINDAL1990 661
G-13-02 SOURCE MF2022 663
G-13-03 SOURCE IRWIN2022 666
G-13-04 SOURCE IRWIN2022 668
G-13-05 SOURCE IRWIN2022 669
G-13-06 SOURCE IRWIN2019H2S 671
G-13-07 SOURCE LINDAL1990 673
G-13-08 SOURCE LINDAL1990 674
G-13-09 SOURCE MOSES2020 675
G-13-10 SOURCE MOSES2020 676
G-13-11 SOURCE MOSES2020 676
G-13-12 SOURCE DOUCOT2026 678
G-13-13 SOURCE MOSES2020 680
G-13-14 SOURCE LINDAL1990 681
G-13-15 SOURCE MOSES2020 682
G-13-16 SOURCE MOSES2020 683
G-13-17 SOURCE DOBRIJEVIC2020 684
G-13-18 SOURCE DOBRIJEVIC2020 685
G-13-19 SOURCE MELIN2020 686
G-13-20 SOURCE DOBRIJEVIC2020 690
G-13-21 SOURCE DOBRIJEVIC2020 693
G-14-01 SOURCE LINDAL1981 729
G-14-02 SOURCE GUPTA2022 729
G-14-03 SOURCE GUPTA2022 729
G-14-04 SOURCE GUPTA2022 729
G-14-05 SOURCE FORTNEY2023 730
G-14-06 SOURCE MILITZER2019 730
G-14-07 SOURCE LINDAL1987 731
G-14-08 GAP - 731
G-14-09 GAP - 731
G-14-10 GAP - 732
G-14-11 GAP - 733
G-14-12 GAP - 733
G-14-13 GAP - 733
G-14-14 GAP - 734
G-14-15 GAP - 734
G-14-16 GAP - 734
G-14-17 GAP - 735
G-14-18 GAP - 736
G-14-19 GAP - 737
G-14-20 GAP - 737
G-14-21 GAP - 737
G-14-22 SOURCE SANCHEZLAVEGA2016 738
G-14-23 SOURCE SANCHEZLAVEGA2016 738
G-14-24 SOURCE SANCHEZLAVEGA2016 738
G-14-25 SOURCE SANCHEZLAVEGA2016 738
G-14-26 SOURCE CHOI2009 738
G-14-27 SOURCE CHOI2009 738
G-14-28 SOURCE HAMMEL1989 739
G-14-29 SOURCE HAMMEL1989 739
G-14-30 GAP - 739
G-14-31 GAP - 739
G-14-32 SOURCE HELLED2025 739
M-001 SOURCE WP_ATM_SATURN 191
M-002 SOURCE SORI 231
M-003 OURS claim 234
M-004 SOURCE SORI 235
M-005 OURS file 242
M-006 SOURCE SORI 245
M-007 SOURCE SORI 246
M-008 SOURCE NF_VENUS 339
M-009 OURS draft 429
M-010 OURS draft 435
M-011 SOURCE NF_SATURN 560
M-012 SOURCE NF_SATURN 564
M-013 OURS claim 567
M-014 SOURCE FS_SATURN 570
M-015 SOURCE WP_ATM_SATURN 572
M-016 SOURCE FS_SATURN 582
M-017 SOURCE FS_SATURN 588
M-018 OURS draft 598
M-019 SOURCE FS_URANUS 660
M-020 SOURCE FS_URANUS 662
M-021 OURS draft 671
M-022 SOURCE FS_NEPTUNE 750
M-023 SOURCE FS_NEPTUNE 754
M-024 OURS draft 764
M-025 OURS claim 833
M-026 OURS claim 841
M-027 SOURCE FROZEN_PLAINS 842
M-028 SOURCE WP_TOMBAUGH 844
M-029 OURS claim 845
M-030 SOURCE GAZETTEER 846
M-031 OURS claim 850
M-032 SOURCE FROZEN_PLAINS 851
M-033 SOURCE WP_SPUTNIK 853
M-034 SOURCE TRILLING 887
M-035 SOURCE TRILLING 889
M-036 SOURCE TRILLING 891
M-037 OURS claim 895
M-038 OURS draft 903
M-039 SOURCE HELLED2025 88
M-040 OURS label 92
M-041 SOURCE SEIFF1998 425
M-042 SOURCE SEIFF1998 427
M-043 SOURCE MENDILLO2022 430
M-044 SOURCE LINDAL1987 600
M-045 SOURCE LINDAL1987 602
M-046 SOURCE HERBERT1987 604
M-047 SOURCE MELIN2020 606
M-048 SOURCE HERBERT1987 611
M-049 SOURCE ORTON2014 731
M-050 SOURCE LINDAL1987 732
M-051 SOURCE HNG2019 733
M-052 SOURCE MF2022 733
M-053 SOURCE ATREYA2024 734
M-054 SOURCE ATREYA2024 734
M-055 SOURCE ACHTERBERG2020 734
M-056 SOURCE CONRATH1991 735
M-057 SOURCE LINDAL1990 736
M-058 SOURCE LINDAL1990 737
M-059 SOURCE TYLER1989 737
M-060 SOURCE IRWIN2019CH4 737
M-061 SOURCE SANCHEZLAVEGA2016 738
M-062 SOURCE FITZPATRICK2014 739
M-063 SOURCE HELLED2025 739
"""

# ---------------------------------------------------------------------
# THE FIGURE ROWS: a figure a report gives as a source's outside
# quotation marks (or in a quotation shorter than the pattern's 12
# characters). (id, report, section index, line, source, row label or
# None, the figure's parts as the report gives them, in order.)
# Found when one row of the page (a table row, or a line) holds the
# label and every part in order.
# ---------------------------------------------------------------------
FIGURES = [
    ('F-01', SURF, 1, 210, 'JPLPHYS', 'Mercury', ['2440.53', '+/-0.04'], 'equatorial radius'),
    ('F-02', SURF, 1, 211, 'JPLPHYS', 'Mercury', ['2439.4', '+/-0.1'], 'mean radius'),
    ('F-03', SURF, 2, 277, 'JPLPHYS', 'Venus', ['6051.8', '+/-1.0'], 'equatorial radius'),
    ('F-04', SURF, 2, 278, 'JPLPHYS', 'Venus', ['6051.8', '+/-1.0', '6051.8', '+/-1.0'], 'mean radius (the row holds both)'),
    ('F-05', SURF, 3, 351, 'JPLPHYS', 'Mars', ['3396.19', '+/-0.1'], 'equatorial radius'),
    ('F-06', SURF, 3, 352, 'JPLPHYS', 'Mars', ['3389.50', '+/-0.2'], 'mean radius'),
    ('F-07', SURF, 4, 452, 'JPLPHYS', 'Jupiter', ['71492', '+/-4'], 'equatorial radius'),
    ('F-08', SURF, 4, 452, 'JPLPHYS', 'Jupiter', ['69911', '+/-6'], 'mean radius'),
    ('F-09', SURF, 5, 522, 'JPLPHYS', 'Saturn', ['60268', '+/-4'], 'equatorial radius'),
    ('F-10', SURF, 5, 522, 'JPLPHYS', 'Saturn', ['58232', '+/-6'], 'mean radius'),
    ('F-11', SURF, 6, 611, 'JPLPHYS', 'Uranus', ['25559', '+/-4'], 'equatorial radius'),
    ('F-12', SURF, 6, 611, 'JPLPHYS', 'Uranus', ['25362', '+/-7'], 'mean radius'),
    ('F-13', SURF, 7, 682, 'JPLPHYS', 'Neptune', ['24764', '+/-15'], 'equatorial radius'),
    ('F-14', SURF, 7, 682, 'JPLPHYS', 'Neptune', ['24622', '+/-19'], 'mean radius'),
    ('F-15', SURF, 8, 786, 'JPLPHYS', 'Pluto', ['1188.3', '+/-1.6'], 'equatorial radius'),
    ('F-16', SURF, 8, 786, 'JPLPHYS', 'Pluto', ['1188.3', '+/-1.6', '1188.3', '+/-1.6'], 'mean radius (the row holds both)'),
    ('F-17', GIANT, 11, 489, 'ARCHINAL2018', 'Saturn', ['58232', '+/-6'], 'Table 4, mean radius'),
    ('F-18', GIANT, 11, 490, 'ARCHINAL2018', 'Saturn', ['60268', '+/-4'], 'Table 4, equatorial radius'),
    ('F-19', GIANT, 14, 729, 'FS_JUPITER', 'Temperature at 1 bar', ['165 K'], 'fact sheet figure'),
    ('F-20', GIANT, 14, 730, 'FS_SATURN', 'Temperature at 1 bar', ['134 K'], 'fact sheet figure'),
    ('F-21', GIANT, 14, 731, 'FS_URANUS', 'Temperature at 1 bar', ['76 K'], 'fact sheet figure'),
    ('F-22', GIANT, 14, 731, 'NETTELMANN2013', None, ['76(2)'], "Table 1, given as Lindal et al. (1987)'s"),
    ('F-23', GIANT, 14, 732, 'FS_URANUS', 'Temperature at 0.1 bar', ['53 K'], 'fact sheet figure'),
    ('F-24', GIANT, 14, 733, 'FS_NEPTUNE', 'Temperature at 1 bar', ['72 K'], 'fact sheet figure'),
    ('F-25', GIANT, 14, 733, 'HF2020', None, ['72', '+/-2'], 'a table citing Lindal (1992)'),
    ('F-26', GIANT, 14, 733, 'NETTELMANN2013', None, ['72', '+/-2'], 'a table citing Lindal (1992)'),
    ('F-27', GIANT, 14, 734, 'FS_SATURN', 'Molecular hydrogen', ['96.3%'], 'fact sheet figure'),
    ('F-28', GIANT, 14, 734, 'FS_SATURN', 'Helium', ['3.25%'], 'fact sheet figure'),
    ('F-29', GIANT, 14, 734, 'ATREYA2024', None, ['0.137'], 'Table 3.1, the top of the helium range'),
    ('F-30', GIANT, 14, 735, 'FS_NEPTUNE', 'Helium', ['19.0%', '(3.2%)'], 'fact sheet figure'),
    ('F-31', GIANT, 14, 735, 'MOSES2020', None, ['14.9'], 'Table 1, helium'),
    ('F-32', GIANT, 14, 736, 'FS_NEPTUNE', 'hydrogen', ['80.0%', '(3.2%)'], 'fact sheet figure'),
    ('F-33', GIANT, 14, 737, 'FS_NEPTUNE', 'Methane', ['1.5%', '(0.5%)'], 'fact sheet figure'),
    ('F-34', GIANT, 14, 738, 'NF_SATURN', None, ['500 meters per second'], 'NASA page figure'),
    ('F-35', GIANT, 14, 738, 'FS_SATURN', 'Wind speeds', ['400 m/s'], 'fact sheet figure'),
    ('F-36', GIANT, 14, 739, 'NF_NEPTUNE', None, ['2,000 kilometers per hour'], 'NASA page figure'),
    ('F-37', GIANT, 14, 739, 'FS_NEPTUNE', 'Wind speeds', ['580 m/s'], 'fact sheet figure'),
    ('F-38', GIANT, 14, 739, 'FITZPATRICK2014', None, ['-398', '+/-12'], 'Table 1, the equatorial term'),
]

# ---------------------------------------------------------------------
# NORMALISING. The same function is applied to the report's quotation
# and to the page's text. Every rule is listed here and in the report.
# ---------------------------------------------------------------------
RULES = [
    'Unicode NFKC after the symbol rules below (ligatures such as fi, superscript and subscript digits, non-breaking and thin spaces become plain).',
    'Every quotation mark and apostrophe, straight or curly, single or double, becomes one plain double mark on both sides.',
    'Zero-width spaces and joiners, the word joiner and the byte-order mark (invisible formatting characters) are removed.',
    'Hyphen and dash characters: the hyphen, non-breaking hyphen, figure dash, en dash and minus sign become "-"; the em dash and horizontal bar become "--"; a soft hyphen is removed.',
    'The plus-minus sign becomes "+/-", and so does EarthRef\'s inverted question mark (the giants report\'s stated substitution); spaces either side of "+/-" are removed.',
    'The micro sign and Greek mu become "micro"; a hyphen or space just after "micro" is removed.',
    'The degree sign becomes " deg ".',
    'The circled plus (Earth symbol) becomes "_Earth" (the reports\' "M_Earth").',
    'The tilde operator, "approximately equal" and the small tilde become "~"; spaces just after "~" are removed.',
    'The ellipsis character becomes "..."; the multiplication sign becomes "x".',
    'Runs of white space become one space; " -- " is spaced the same on both sides.',
    'In the report, a line ending in "-" joins the next line with no space. In the page, a word broken by a hyphen at a line\'s end is tried both rejoined without the hyphen and with it kept.',
    'Wikipedia\'s footnote markers (the superscript [9] and the like) and the TeX copies of formulas that ar5iv and arXiv pages carry beside each formula are removed from the page before its text is taken.',
    'A quotation the report joins with "..." is matched part by part, in order, each part within 5,000 characters of the one before.',
    'Letter case is kept: a quotation found only when case is ignored is FOUND, DIFFERENT (case only).',
]

_SYMBOLS = {
    '\u00ad': '', '\u200b': '', '\u200c': '', '\u200d': '', '\u2060': '', '\ufeff': '',
    '\u2010': '-', '\u2011': '-', '\u2012': '-', '\u2013': '-', '\u2212': '-',
    '\u2043': '-', '\ufe63': '-', '\uff0d': '-',
    '\u2014': '--', '\u2015': '--',
    '\u2018': '"', '\u2019': '"', '\u201a': '"', '\u201b': '"', "'": '"',
    '\u201c': '"', '\u201d': '"', '\u201e': '"', '\u00ab': '"', '\u00bb': '"',
    '\u2032': '"', '\u2033': '"', '`': '"',
    '\u00b1': '+/-', '\u00bf': '+/-',
    '\u00b5': 'micro', '\u03bc': 'micro',
    '\u00b0': ' deg ', '\u00ba': ' deg ',
    '\u2295': '_Earth',
    '\u223c': '~', '\u2248': '~', '\u02dc': '~', '\uff5e': '~',
    '\u2026': '...', '\u00d7': 'x',
}
_SYM_RE = re.compile('|'.join(re.escape(k) for k in _SYMBOLS))


def _symbols(s):
    import unicodedata
    s = _SYM_RE.sub(lambda m: _SYMBOLS[m.group(0)], s)
    s = unicodedata.normalize('NFKC', s)
    # NFKC can bring back characters handled above (a full-width tilde,
    # the micro sign as mu); run the table once more.
    return _SYM_RE.sub(lambda m: _SYMBOLS[m.group(0)], s)


def _tidy(s):
    s = re.sub(r'micro[- ]', 'micro', s)
    s = re.sub(r'\s+', ' ', s)
    s = re.sub(r' ?\+/- ?', '+/-', s)
    s = re.sub(r'~ +', '~', s)
    s = re.sub(r' ?-- ?', ' -- ', s)
    return s.strip()


def norm_quote(s):
    s = _symbols(s)
    s = re.sub(r'-\n', '-', s)
    return _tidy(s)


def norm_page_variants(raw_text):
    s = _symbols(raw_text)
    keep = _tidy(re.sub(r'-[ \t]*\n[ \t]*', '-', s))
    join = _tidy(re.sub(r'(?<=[a-z])-[ \t]*\n[ \t]*(?=[a-z])', '', s))
    out = [keep]
    if join != keep:
        out.append(join)
    return out


# ---------------------------------------------------------------------
# FETCH
# ---------------------------------------------------------------------
UA = 'L558-quotation-check/1.0 (a one-off check of quotations; python-requests)'


def _safe(key, n, ext):
    return '%s__%d.%s' % (key, n, ext)


def _pdftotext(path, layout):
    import shutil
    exe = shutil.which('pdftotext') or r'C:\Program Files\Git\mingw64\bin\pdftotext.exe'
    args = [exe, '-enc', 'UTF-8']
    if layout:
        args.append('-layout')
    args += [path, '-']
    r = subprocess.run(args, capture_output=True)
    if r.returncode != 0:
        raise RuntimeError('pdftotext failed: %s' % r.stderr[:200])
    return r.stdout.decode('utf-8', 'replace')


def _html_texts(raw):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(raw, 'html.parser')
    for t in soup(['script', 'style', 'noscript', 'annotation', 'annotation-xml']):
        t.decompose()
    for t in soup.select('sup.reference, sup.noprint, span.mw-editsection'):
        t.decompose()
    # arXiv's own HTML keeps a TeX copy in an alttext attribute only; the
    # ar5iv one also in a hidden span.
    for t in soup.select('.ltx_tex, .ltx_Math_alttext'):
        t.decompose()
    rows = [r.get_text(' ') for r in soup.find_all('tr')]
    return [soup.get_text(''), soup.get_text(' ')], rows


def extract_texts(path, ctype):
    """The page's own text, as one or more renderings, and its table
    rows where it has tables."""
    with open(path, 'rb') as f:
        raw = f.read()
    if raw[:5] == b'%PDF-' or 'pdf' in (ctype or ''):
        return [_pdftotext(path, False), _pdftotext(path, True)], []
    if path.endswith('.json'):
        # a browser copy: document text as a JSON string, ASCII-escaped
        return [json.loads(raw.decode('ascii'))], []
    return _html_texts(raw)


def cmd_fetch(only=None):
    import requests
    os.makedirs(PAGES_DIR, exist_ok=True)
    man_path = os.path.join(PAGES_DIR, 'manifest.json')
    man = json.load(open(man_path)) if os.path.exists(man_path) else {}
    keys = sorted(set(k for k in SOURCES if k != 'PRSA2016'))
    if only:
        keys = [k for k in keys if k in only]
    for key in keys:
        for n, url in enumerate(SOURCES[key]):
            mk = '%s#%d' % (key, n)
            if mk in man and man[mk].get('ok') and not only:
                continue
            rec = {'key': key, 'url': url, 'route': 'download',
                   'fetched_utc': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}
            try:
                r = requests.get(url, headers={'User-Agent': UA}, timeout=90,
                                 allow_redirects=True)
                ctype = r.headers.get('Content-Type', '')
                ext = 'pdf' if (r.content[:5] == b'%PDF-') else 'html'
                fn = _safe(key, n, ext)
                with open(os.path.join(PAGES_DIR, fn), 'wb') as f:
                    f.write(r.content)
                rec.update({'status': r.status_code, 'final_url': r.url,
                            'content_type': ctype, 'file': fn,
                            'bytes': len(r.content),
                            'sha256': hashlib.sha256(r.content).hexdigest()})
                ok = r.status_code == 200
                if ok:
                    texts, _ = extract_texts(os.path.join(PAGES_DIR, fn), ctype)
                    words = max(len(t.split()) for t in texts)
                    rec['words'] = words
                    if words < 80:
                        ok = False
                        rec['reason'] = 'the page holds only %d words of text' % words
                else:
                    rec['reason'] = 'HTTP %d' % r.status_code
                rec['ok'] = ok
            except Exception as e:  # reported, never dropped
                rec.update({'ok': False, 'reason': '%s: %s' % (type(e).__name__, str(e)[:160])})
            man[mk] = rec
            print('%-18s %-4s %s %s' % (mk, 'ok' if rec['ok'] else 'FAIL',
                                        rec.get('bytes', '-'), rec.get('reason', '')))
            json.dump(man, open(man_path, 'w'), indent=1)
            time.sleep(1.0)


def cmd_addbrowser(key, n, txt_path, sha_browser, url):
    """Record a page whose text was taken from the built-in browser
    (document.body.innerText) and saved by the session. The browser's
    own SHA-256 of that text must equal the saved file's, or the copy is
    refused."""
    with open(txt_path, 'rb') as f:
        raw = f.read()
    # The browser escapes every character past 0x7e as a \\uXXXX code
    # unit; do the same to the saved copy, then compare fingerprints.
    txt = raw.decode('utf-8')
    esc = ''.join(c if ord(c) < 0x7f else ''.join(
        '\\u%04x' % u for u in __import__('struct').unpack(
            '<%dH' % (len(c.encode('utf-16-le')) // 2), c.encode('utf-16-le')))
        for c in txt)
    raw = esc.encode('ascii')
    with open(txt_path, 'wb') as f:
        f.write(raw)
    sha = hashlib.sha256(raw).hexdigest()
    if sha != sha_browser:
        sys.exit('REFUSED: the saved text is not the browser\'s (sha %s, browser %s)'
                 % (sha, sha_browser))
    man_path = os.path.join(PAGES_DIR, 'manifest.json')
    man = json.load(open(man_path))
    mk = '%s#%s' % (key, n)
    fn = os.path.basename(txt_path)
    man[mk] = {'key': key, 'url': url, 'route': 'browser text (innerText)',
               'fetched_utc': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
               'status': None, 'final_url': url, 'file': fn, 'bytes': len(raw),
               'sha256': sha, 'ok': True, 'words': len(raw.split()),
               'note': 'read in the browser pane, no HTTP status seen; time is when recorded; superseding the download: ' + man.get(mk, {}).get('reason', '')}
    json.dump(man, open(man_path, 'w'), indent=1)
    print('recorded', mk, len(raw), sha)


# ---------------------------------------------------------------------
# MATCH
# ---------------------------------------------------------------------
_PAGES = {}


def load_pages():
    if _PAGES:
        return _PAGES
    man = json.load(open(os.path.join(PAGES_DIR, 'manifest.json')))
    for mk, rec in man.items():
        key = rec['key']
        entry = {'url': rec['url'], 'ok': rec.get('ok'), 'reason': rec.get('reason'),
                 'variants': [], 'rows': []}
        if rec.get('ok'):
            texts, rows = extract_texts(os.path.join(PAGES_DIR, rec['file']),
                                        rec.get('content_type'))
            for t in texts:
                for v in norm_page_variants(t):
                    if v not in entry['variants']:
                        entry['variants'].append(v)
            entry['rows'] = [_tidy(_symbols(r)) for r in rows]
            for t in texts:
                entry['rows'] += [_tidy(_symbols(x)) for x in t.split('\n') if x.strip()]
        _PAGES.setdefault(key, []).append(entry)
    if 'B3' in _PAGES:
        _PAGES['PRSA2016'] = _PAGES['B3']
    return _PAGES


def _context(text, i, j):
    return text[max(0, i - 60):i] + '[[' + text[i:j] + ']]' + text[j:j + 60]


def _find_parts(parts, text):
    pos = 0
    spans = []
    for k, p in enumerate(parts):
        if k == 0:
            i = text.find(p)
        else:
            i = text.find(p, pos, pos + 5000 + len(p))
        if i < 0:
            return None
        spans.append((i, i + len(p)))
        pos = i + len(p)
    return spans


_INDEX = {}


def _nearest(q, text):
    """The passage of the page nearest the quotation, by shared word
    triples, and what differs, word by word."""
    import difflib
    from collections import Counter
    qw = q.split(' ')
    tw = text.split(' ')
    n = 3 if len(qw) >= 3 else 1
    ik = (id(text), n)
    if ik not in _INDEX:
        idx = {}
        for i in range(len(tw) - n + 1):
            idx.setdefault(tuple(tw[i:i + n]), []).append(i)
        _INDEX[ik] = idx
    idx = _INDEX[ik]
    votes = Counter()
    for j in range(len(qw) - n + 1):
        for i in idx.get(tuple(qw[j:j + n]), [])[:200]:
            votes[i - j] += 1
    if not votes:
        lq = [w.lower() for w in qw if len(w) >= 5]
        if not lq:
            return 0.0, '', []
        for i, w in enumerate(tw):
            if w.lower() in lq:
                votes[i - (qw.index(next(x for x in qw if x.lower() == w.lower())))] += 1
        if not votes:
            return 0.0, '', []
    best = votes.most_common(1)[0][0]
    a = max(0, best - 4)
    win = tw[a:best + len(qw) + 4]
    sm = difflib.SequenceMatcher(None, qw, win, autojunk=False)
    blocks = [b for b in sm.get_matching_blocks() if b.size]
    if not blocks:
        return 0.0, '', []
    lo = blocks[0].b
    hi = blocks[-1].b + blocks[-1].size
    # widen to cover quotation words missing at either end
    lo = max(0, lo - blocks[0].a)
    hi = min(len(win), hi + (len(qw) - blocks[-1].a - blocks[-1].size))
    win = win[lo:hi]
    sm = difflib.SequenceMatcher(None, qw, win, autojunk=False)
    diffs = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            diffs.append('%s: report "%s" / page "%s"' % (
                tag, ' '.join(qw[i1:i2]), ' '.join(win[j1:j2])))
    return sm.ratio(), ' '.join(win), diffs


def match_one(qn, key):
    """Outcome of one normalised quotation against one source."""
    pages = load_pages().get(key)
    if not pages:
        return {'outcome': 'NOT REACHED', 'source': key, 'reason': 'no page fetched'}
    reached = [p for p in pages if p['ok']]
    if not reached:
        return {'outcome': 'NOT REACHED', 'source': key,
                'address': pages[0]['url'], 'reason': pages[0]['reason']}
    parts = [p.strip() for p in qn.split('...') if len(p.strip()) >= 3] or [qn]
    for p in reached:
        for v in p['variants']:
            sp = _find_parts(parts, v)
            if sp:
                return {'outcome': 'FOUND', 'source': key, 'address': p['url'],
                        'parts': len(parts),
                        'context': [_context(v, i, j) for i, j in sp]}
    for p in reached:
        for v in p['variants']:
            sp = _find_parts([x.lower() for x in parts], v.lower())
            if sp:
                return {'outcome': 'FOUND, DIFFERENT', 'source': key, 'address': p['url'],
                        'differs': ['case only'],
                        'context': [_context(v, i, j) for i, j in sp]}
    best = (0.0, '', [], None)
    for p in reached:
        for v in p['variants']:
            worst = None
            for part in parts:
                if v.find(part) >= 0:
                    continue
                r = _nearest(part, v)
                if worst is None or r[0] < worst[0]:
                    worst = r
            if worst and worst[0] > best[0]:
                best = (worst[0], worst[1], worst[2], p['url'])
    ratio, passage, diffs, addr = best
    if ratio >= 0.7:
        return {'outcome': 'FOUND, DIFFERENT', 'source': key, 'address': addr,
                'ratio': round(ratio, 3), 'nearest': passage, 'differs': diffs}
    return {'outcome': 'NOT FOUND', 'source': key, 'address': addr or reached[0]['url'],
            'ratio': round(ratio, 3), 'nearest': passage if ratio >= 0.3 else '',
            'differs': diffs if ratio >= 0.3 else []}


SEVERITY = ['FOUND', 'NOT REACHED', 'FOUND, DIFFERENT', 'NOT FOUND']


def match_quote(text, keyspec):
    qn = norm_quote(text)
    if '+' in keyspec:
        res = [match_one(qn, k) for k in keyspec.split('+')]
        overall = max((r['outcome'] for r in res), key=SEVERITY.index)
    else:
        res = [match_one(qn, k) for k in keyspec.split('|')]
        overall = min((r['outcome'] for r in res), key=SEVERITY.index)
    return overall, res


def _num_re(part):
    e = re.escape(part)
    pre = '' if part[0] in '+-(' else r'(?<![\d.,])'
    post = '' if part[-1] in ')%' or part[-1].isalpha() else r'(?![\d])'
    return pre + e + post


def match_figure(label, parts, key):
    pages = load_pages().get(key)
    if not pages or not any(p['ok'] for p in pages):
        p0 = (pages or [{}])[0]
        return {'outcome': 'NOT REACHED', 'source': key, 'address': p0.get('url'),
                'reason': p0.get('reason', 'no page fetched')}
    pat = re.compile(r'.*?'.join(_num_re(_tidy(_symbols(x))) for x in parts), re.S)
    lab = _tidy(_symbols(label)) if label else None
    for p in pages:
        if not p['ok']:
            continue
        for row in p['rows']:
            if lab and lab not in row:
                continue
            m = pat.search(row)
            if m:
                return {'outcome': 'FOUND', 'source': key, 'address': p['url'],
                        'context': [row[:240]]}
    for p in pages:
        if not p['ok']:
            continue
        for v in p['variants']:
            for m in pat.finditer(v):
                ctx = v[max(0, m.start() - 300):m.end() + 60]
                if lab is None or lab in ctx:
                    return {'outcome': 'FOUND', 'source': key, 'address': p['url'],
                            'context': [_context(v, m.start(), m.end())],
                            'note': 'within 300 characters after the label, not one row'}
            m = pat.search(v)
            if m:
                return {'outcome': 'FOUND, DIFFERENT', 'source': key, 'address': p['url'],
                        'differs': ['the figure is on the page, but not beside its label "%s"' % label],
                        'context': [_context(v, m.start(), m.end())]}
    # A figure the report writes "A +/-B" may stand on the page as
    # "A(B)", the error in the last digits in parentheses. That is the
    # same value written another way: FOUND, DIFFERENT, never FOUND.
    whole = _tidy(_symbols(' '.join(parts)))
    m2 = re.fullmatch(r'([0-9][0-9,.]*) ?\+/-([0-9][0-9.]*)', whole)
    if m2:
        alt = re.compile(_num_re('%s(%s)' % (m2.group(1), m2.group(2))))
        for p in pages:
            if not p['ok']:
                continue
            for v in p['variants']:
                m = alt.search(v)
                if m:
                    return {'outcome': 'FOUND, DIFFERENT', 'source': key, 'address': p['url'],
                            'differs': ['report "%s" / page "%s(%s)", the error in parentheses'
                                        % (whole, m2.group(1), m2.group(2))],
                            'context': [_context(v, m.start(), m.end())]}
    return {'outcome': 'NOT FOUND', 'source': key,
            'address': [p['url'] for p in pages if p['ok']][0]}


# ---------------------------------------------------------------------
# THE RECORDS
# ---------------------------------------------------------------------
def records():
    table = {}
    for ln in KINDS.strip().split('\n'):
        qid, kind, spec, line = ln.split()
        table[qid] = (kind, spec, int(line))
    qs = extract() + missed_by_pattern()
    for q in qs:
        if q['id'] not in table:
            sys.exit('STOP: %s has no kind in the table' % q['id'])
        kind, spec, line = table.pop(q['id'])
        if line != q['line']:
            sys.exit('STOP: %s is at line %d, the table says %d' % (q['id'], q['line'], line))
        q['kind'] = kind
        q['what' if kind != 'SOURCE' else 'sources'] = spec
        q['set'] = 'missed by the pattern' if q['id'].startswith('M-') else 'the pattern'
    if table:
        sys.exit('STOP: the table names records the reports do not hold: %s' % sorted(table))
    return qs


def section_of(rep, idx):
    return SECTIONS[idx][1]


def cmd_check():
    out = {'built_on': 'orrery 87296e9878fafcddca8e5f590f7350314817a8c4, website d51e480e2123e66bb662aeb30c92c666cf33e0c4', 'pages_dir': PAGES_DIR, 'rules': RULES,
           'records': [], 'figures': [], 'pages': {}}
    man = json.load(open(os.path.join(PAGES_DIR, 'manifest.json')))
    out['pages'] = man
    for q in records():
        rec = {k: q[k] for k in ('id', 'set', 'report', 'section', 'line', 'kind')}
        rec['text'] = re.sub(r'\s+', ' ', q['text'])
        if q['kind'] == 'SOURCE':
            rec['sources'] = q['sources']
            rec['outcome'], rec['results'] = match_quote(q['text'], q['sources'])
        else:
            rec['what'] = q['what']
        out['records'].append(rec)
    for fid, rep, si, line, key, label, parts, what in FIGURES:
        r = match_figure(label, parts, key)
        out['figures'].append({'id': fid, 'report': rep, 'section': SECTIONS[si][1],
                               'line': line, 'source': key, 'label': label,
                               'figure': ' '.join(parts), 'what': what,
                               'outcome': r['outcome'], 'result': r})
    with open(OUT_JSON, 'w', encoding='ascii', newline='\n') as f:
        json.dump(out, f, indent=1, ensure_ascii=True)
    summary(out)


def summary(out):
    from collections import Counter, OrderedDict
    by = OrderedDict()
    for rep, sec, a, b, n in SECTIONS:
        by[sec] = {'pattern': Counter(), 'src': Counter(), 'missed': Counter(),
                   'msrc': Counter(), 'fig': Counter(), 'brief': n}
    for r in out['records']:
        s = by[r['section']]
        if r['set'] == 'the pattern':
            s['pattern'][r['kind']] += 1
            if r['kind'] == 'SOURCE':
                s['src'][r['outcome']] += 1
        else:
            s['missed'][r['kind']] += 1
            if r['kind'] == 'SOURCE':
                s['msrc'][r['outcome']] += 1
    for f in out['figures']:
        by[f['section']]['fig'][f['outcome']] += 1

    def fmt(c):
        return ', '.join('%s %d' % (k, c[k]) for k in SEVERITY if c[k]) or 'none'
    for sec, s in by.items():
        p = s['pattern']
        print('%s: pattern %d (brief %d): SOURCE %d, OURS %d, UNCLEAR %d, GAP %d; SOURCE: %s'
              % (sec, sum(p.values()), s['brief'], p['SOURCE'], p['OURS'], p['UNCLEAR'],
                 p['GAP'], fmt(s['src'])))
        if s['missed']:
            m = s['missed']
            print('    missed by the pattern %d: SOURCE %d, OURS %d; SOURCE: %s'
                  % (sum(m.values()), m['SOURCE'], m['OURS'], fmt(s['msrc'])))
        if s['fig']:
            print('    figure rows %d: %s' % (sum(s['fig'].values()), fmt(s['fig'])))
    tot = Counter(r['outcome'] for r in out['records'] if r['kind'] == 'SOURCE')
    totf = Counter(f['outcome'] for f in out['figures'])
    print('ALL SOURCE quotations %d: %s' % (sum(tot.values()), fmt(tot)))
    print('ALL figure rows %d: %s' % (sum(totf.values()), fmt(totf)))


# ---------------------------------------------------------------------
# THE PLANTED FAULTS
# ---------------------------------------------------------------------
PLANTS = [
    # (record id, the character changed: old, new)
    ('S-03-12', '24 and 72', '24 and 73'),
    ('G-12-01', '25,559+/-4', '25,558+/-4'),
    ('S-07-25', '11-year', '12-year'),
]


def cmd_plant():
    recs = {q['id']: q for q in records()}
    results = []
    print('ONE CHARACTER CHANGED in three quotations:')
    for qid, old, new in PLANTS:
        q = recs[qid]
        assert old in q['text'], (qid, old)
        real, _ = match_quote(q['text'], q['sources'])
        bad, res = match_quote(q['text'].replace(old, new), q['sources'])
        ok = real == 'FOUND' and bad in ('FOUND, DIFFERENT', 'NOT FOUND')
        print('  %s %s: as given %s; with "%s" for "%s": %s  -> %s'
              % (qid, q['sources'], real, new, old, bad, 'CAUGHT' if ok else 'NOT CAUGHT'))
        results.append({'id': qid, 'change': [old, new], 'as_given': real,
                        'planted': bad, 'caught': ok,
                        'differs': res[0].get('differs')})
    print('ANOTHER PLANET\'S PAGES: Mercury\'s source quotations matched against Pluto\'s pages')
    swap = {'FS_MERCURY': 'FS_PLUTO', 'NF_MERCURY': 'NF_PLUTO', 'SORI': 'NIMMO',
            'JPLPHYS': 'FS_PLUTO'}
    cross = []
    for q in recs.values():
        if q['kind'] != 'SOURCE' or q['section'] != '1. Mercury':
            continue
        spec = '+'.join(swap[k] for k in q['sources'].split('+'))
        out, res = match_quote(q['text'], spec)
        cross.append({'id': q['id'], 'against': spec, 'outcome': out,
                      'nearest': res[0].get('nearest', '')[:120]})
        print('  %s against %s: %s' % (q['id'], spec, out))
    print('A FIGURE CHANGED: Mercury\'s JPL mean radius 2439.4 as 2439.5')
    fr = match_figure('Mercury', ['2439.5', '+/-0.1'], 'JPLPHYS')
    real = match_figure('Mercury', ['2439.4', '+/-0.1'], 'JPLPHYS')
    print('  as given %s; planted %s' % (real['outcome'], fr['outcome']))
    json.dump({'one_character': results, 'another_planet': cross,
               'figure': {'as_given': real['outcome'], 'planted': fr['outcome']}},
              open(os.path.join(PAGES_DIR, 'plant_results.json'), 'w'), indent=1)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'list'
    if cmd == 'list':
        cmd_list()
    elif cmd == 'fetch':
        cmd_fetch(sys.argv[2:] or None)
    elif cmd == 'addbrowser':
        cmd_addbrowser(*sys.argv[2:7])
    elif cmd == 'plant':
        cmd_plant()
    elif cmd == 'check':
        cmd_check()
    else:
        sys.exit('commands: list, fetch [KEY ...], addbrowser, plant, check')
