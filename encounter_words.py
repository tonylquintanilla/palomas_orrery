"""
encounter_words.py - The approved words of a guided encounter, and those of
the same features' rows in the website's live rooms, with their sources, for
export_objects.py to write into data/objects_export.json.

WHAT IT IS (L-529, guided encounters)

An encounter is a completed visit a craft made to a body, played on the
website. Its words are about one stretch of dates ("as it was after November
10"), so they do not belong in the orrery's own boxes, which are true on any
date. They live here, and reach the website by the export its night already
pulls. Nothing is typed on the page. The one encounter so far is
BepiColombo's arrival at Mercury.

A SENTENCE IS WRITTEN ONCE. One that the orrery's box also prints is taken
from Mercury's own file (MERCURY_SODIUM_TAIL_WORDS, MERCURY_HILL_SPHERE_WORDS
in mercury_visualization_shells.py); only the story's own are written here.
A size or a width is filled from its constants_new.py row. A date or a
distance of BepiColombo's path is typed, as approved: it comes from JPL's
positions, which the encounter's package holds, so the website's check holds
the two together.

WHAT IT EXPORTS, encounter_words() by encounter:

    features    for 'sodium_tail' and 'hill_sphere': 'title'; 'box', the
                short box, and 'panel', the i panel, each as
                {see, measure, infer: [bullet]}; and 'sources', the panel's,
                as box_sources() gives them: text, url, and the bullets each
                stands behind, counted from 1
    card        the explanatory card: title, opening, links (a word of the
                opening and its address), items, named (whom the mission is
                named for, printed under them), sources_line, button, chart
                (its three labels) and sources, by item, 0 for the opening,
                one past the last item for named
    points      the words at the picture's four numbered points, the
                chart's four, in its order
    panel       what the i panel adds: 'mission', about the two craft and
                first in the panel, and 'arrival', about this story; each
                'title', 'lines', and 'sources' with the lines each stands
                behind, counted from 1
    craft_box   'gold', the sentence on the gold stretch, and 'start', where
                the arrival began, printed until the first pass

AND THE LIVE ROOMS, room_words() by body and feature: 'title', 'box', 'panel'
and 'sources', in the same shape. Their words are true on any date. The panel
is the orrery's own box, bullet for bullet, from Mercury's file; the short box
is written here, beside the story's, since the two share sentences.

documentation/WORDS_L529_approved_set_20261225.md is the approved text;
test_encounter_words.py holds this file and the orrery's boxes to it.

Run (VS Code Run button, or):
    python encounter_words.py
prints every sentence, and changes nothing.

Role: data
Domain: orrery

Module created: December 25, 2026 with Anthropic's Claude Opus 5.6 (L-529,
BepiColombo's build, the orrery's half; room_words(), the same night, on
Tony's "Yes, add them, with the two short boxes as written").
Module updated: December 26, 2026 with Anthropic's Claude Opus 5.6 (L-529,
Tony's notes from his phone: the four points, whom the mission is named for,
and the i panel's five lines, each opened at its source that day. What the
Sun's pull did after October 26 is no source's: it is worked out from JPL's
path, and the sentence after it says so; the numbers are on L-529.)
Module updated: December 26, 2026, evening, with Anthropic's Claude Opus 5.6
(L-529, his second look: his words for the card's first three points, where
the arrival began on September 3, the height Mio was released at, and the two
missions in the i panel.)
"""
from constants_rows import row_text
from mercury_visualization_shells import (
    MERCURY_HILL_SOURCE,
    MERCURY_HILL_SPHERE_PARTS,
    MERCURY_HILL_SPHERE_SHOWS,
    MERCURY_HILL_SPHERE_SOURCES,
    MERCURY_HILL_SPHERE_WORDS,
    MERCURY_SODIUM_TAIL_PARTS,
    MERCURY_SODIUM_TAIL_SHOWS,
    MERCURY_SODIUM_TAIL_SOURCES,
    MERCURY_SODIUM_TAIL_WORDS,
    MERCURY_TAIL_SOURCE,
    _million_km,
)
from planet_visualization_utilities import (box_sources, parts_from_table,
                                            source_problems)

_T, _H = MERCURY_SODIUM_TAIL_WORDS, MERCURY_HILL_SPHERE_WORDS
_TS, _HS = MERCURY_TAIL_SOURCE, MERCURY_HILL_SOURCE
_SMALLEST = row_text('MERCURY_HILL_SPHERE_SMALLEST_KM', grouping=True)
_LARGEST = row_text('MERCURY_HILL_SPHERE_LARGEST_KM', grouping=True)
_ORBIT = {'text': "NASA's JPL, Horizons: Mercury's orbit around the Sun",
          'url': 'https://ssd.jpl.nasa.gov/horizons/'}

# Short-box sentences the story and the rooms both print.
_GLOW = ["Sunlight makes the sodium atoms glow orange.",
         "Through a filter they form a long, comet-like tail."]
_FOLLOWED = (f"In 2007 it was followed for about "
             f"{_million_km('MERCURY_SODIUM_TAIL_LONGEST_KM')} million km.")
_NONE_PAST = (f"In January 2008 none was seen past about "
              f"{row_text('MERCURY_SODIUM_TAIL_2008_LIMIT_KM', grouping=True)}"
              f" km.")
_PUSHED = "Sunlight pushes the atoms away from the Sun."
_A_DISTANCE = "Nothing. This is a distance we work out, not an object."
_TWO_SIZES = (f"It is smallest when Mercury is nearest the Sun, about "
              f"{_SMALLEST} km, and largest when farthest, about {_LARGEST} "
              f"km.")

_TAIL = {
    'title': 'Mercury: Sodium Tail',
    'box': {
        'see': _GLOW,
        'measure': [_FOLLOWED + " This picture shows only its start.",
                    _NONE_PAST],
        'infer': [_PUSHED,
                  "The push was strongest around October 31 and November "
                  "21."],
    },
    'panel': {
        'see': [_T['comet_like'], _T['orange'], _T['filter']],
        'measure': [
            _T['length_2007'] + " This picture shows only its start.",
            _T['length_2008'],
            "Mercury was then at about the same place in its orbit as on "
            "October 28, 2026, two days after BepiColombo passed Mercury.",
            _T['width_near'], _T['width_far'], _T['width_drawn']],
        'infer': [
            _T['pressure'],
            _T['push_changes'] + " In this story it was strongest around "
            "October 31, and around November 21, the day BepiColombo entered "
            "orbit.",
            "In computer models, more sodium escapes while Mercury is moving "
            "away from the Sun, as it was after November 10.",
            "Whether the tail vanishes or only fades when Mercury is closest "
            "to the Sun, as on November 10, is not known.",
            _T['freed'], _T['mio']],
    },
    'sources': [
        dict(_TS['ESA'], see=(1,), infer=(1, 2, 6)),
        dict(_TS['BU'], see=(2,)),
        dict(_TS['APOD'], see=(3,)),
        dict(_TS['B2008'], measure=(1, 5)),
        dict(_TS['S2010'], measure=(2,)),
        dict(_ORBIT, measure=(3,), infer=(2, 3, 4)),
        dict(_TS['P2002'], measure=(4,)),
        dict(_TS['B2025'], infer=(3, 4)),
        dict(_TS['S2012'], infer=(5,)),
        dict(_TS['M2020'], infer=(5,)),
    ],
    'shows': {'measure': (6,)},
}

_HILL = {
    'title': 'Mercury: Hill Sphere',
    'box': {
        'see': [_A_DISTANCE],
        'measure': ["BepiColombo drifted past the edge around November 1 and "
                    "came back inside around November 15."],
        'infer': [_H['inside'], _TWO_SIZES],
    },
    'panel': {
        'see': [_H['nothing']],
        'measure': [_H['bepicolombo']],
        'infer': [
            _H['inside'], _H['mechanism'],
            _H['changes'] + f" It is about {_SMALLEST} km from Mercury's "
            f"center at the smallest, on November 10, 2026, and about "
            f"{_LARGEST} km at the largest, on December 24.",
            _H['guide'], _H['not_last'],
            "The sphere is drawn for the date shown. The dashed circles mark "
            "its smallest and largest size."],
    },
    'sources': [
        dict(_HS['JPL'], measure=(1,)),
        dict(_HS['F2010'], infer=(1, 2, 4)),
        dict(_ORBIT, infer=(3,)),
        dict(_HS['MASS'], infer=(3,)),
        dict(_HS['PW2014'], infer=(3,)),
        dict(_HS['ME2023'], infer=(5,)),
    ],
    'shows': {'see': (1,), 'infer': (6,)},
}

_ESA_BURN = {
    'text': 'European Space Agency, "BepiColombo safely in Mercury orbit '
            'despite unexpected challenge"',
    'url': 'https://www.esa.int/articles/about-us/directorates/operations/'
           'bepicolombo-safely-in-mercury-orbit-despite-unexpected-challenge'}
_ESA_TWO = {
    'text': 'European Space Agency, "Arrival: BepiColombo becomes first '
            'two-spacecraft mission at Mercury"',
    'url': 'https://www.esa.int/articles/about-us/directorates/science/'
           'bepicolombo/arrival-bepicolombo-becomes-first-two-spacecraft-'
           'mission-at-mercury'}
_ESA_WHAT = ('https://www.esa.int/articles/about-us/directorates/science/'
             'bepicolombo/what-is-bepicolombo')
_ESA_WHAT_PAGE = {'text': 'European Space Agency, "What is BepiColombo?"',
                  'url': _ESA_WHAT}
_ESA_COLOMBO = {
    'text': 'European Space Agency, "Giuseppe \'Bepi\' Colombo: Grandfather '
            'of the fly-by"',
    'url': 'https://www.esa.int/Science_Exploration/Space_Science/'
           'Giuseppe_Bepi_Colombo_Grandfather_of_the_fly-by'}
_ESA_SEPARATE = {
    'text': 'European Space Agency, "BepiColombo orbiters to separate on '
            '9-10 December"',
    'url': 'https://www.esa.int/articles/about-us/directorates/science/'
           'bepicolombo/bepicolombo-orbiters-to-separate-on-9-10-december'}
_MILILLO = {
    'text': 'Milillo and others, "Investigating Mercury\'s Environment with '
            'the Two-Spacecraft BepiColombo Mission", section 3.1.1',
    'url': 'https://arxiv.org/abs/2202.13243'}
_STEIGER = {
    'text': 'Steiger and others (2017), "Autonomy and FDIR Challenges for '
            'the BepiColombo Mission to Mercury", section 3.3',
    'url': 'https://pnp-software.com/Publications/'
           'EsaGnc_Jun17_BepiColomboFdir.pdf'}
_ESA_MODULE = {
    'text': 'European Space Agency, "BepiColombo begins Mercury arrival with '
            'MTM separation success"',
    'url': 'https://www.esa.int/articles/about-us/directorates/operations/'
           'bepicolombo-begins-mercury-arrival-with-mtm-separation-success'}
_JAXA_MISSION = {'text': 'JAXA, "Mission", of its Mio pages',
                 'url': 'https://mio.isas.jaxa.jp/en/mission/'}
_JAXA_NAME = {
    'text': "JAXA, \"MIO Mercury Magnetospheric Orbiter's New Name\"",
    'url': 'https://mio.isas.jaxa.jp/en/message/'}

# JPL Horizons, asked December 26, 2026 for BepiColombo (-121) around
# Mercury's center: 3,080,000 km at 13:47 UTC on September 3, 2026. ESA:
# "still more than three million kilometres from Mercury".
_BEGAN = "September 3, 2026, about 3.1 million km from Mercury"
# ESA: Mio separated "at 8847 km from Mercury's surface".
_RELEASED = "about 8,800 km"

_CARD = {
    'title': "How BepiColombo reached Mercury",
    'opening': "BepiColombo, a European and Japanese mission, did not fly "
               "straight into orbit. Its arrival began on " + _BEGAN + ", when "
               "it let go of the module that had carried it from Earth.",
    'links': [{'word': 'European', 'url': _ESA_WHAT},
              {'word': 'Japanese',
               'url': _JAXA_MISSION['url']}],
    'items': [
        "On October 26, 2026, it got as close as 88,000 km from Mercury's "
        "center and kept going back out.",
        "It drifted past the edge of the Hill sphere, about where Mercury's "
        "gravitational hold on a craft ends. " + _H['mechanism'],
        "Then it fell back in, and on November 21, at about 635 km above the "
        "surface, it fired its thrusters and stayed in smaller loops.",
        "More burns tightened its loops, and on December 9 Japan's orbiter, "
        "Mio, was released " + _RELEASED + " above the surface. It will study "
        "the space around Mercury: its magnetic field, thin atmosphere and "
        "dust."],
    'named': 'The mission is named for Giuseppe "Bepi" Colombo, who showed '
             'how a craft could return to Mercury again and again.',
    'sources_line': "Sources: NASA's JPL for the path, ESA for the burns and "
                    "Mio's release, JAXA for Mio's mission.",
    'button': "See it in 3D",
    'chart': ["Distance from Mercury's center, 2026",
              "Edge of the Hill sphere",
              "Each loop dips to 590 to 640 km above the surface"],
    'sources': [
        dict(_ESA_WHAT_PAGE, items=[0, 5]),
        dict(_ESA_MODULE, items=[0]),
        dict(MERCURY_HILL_SOURCE['JPL'], items=[0, 1, 2, 3]),
        dict(MERCURY_HILL_SOURCE['F2010'], items=[2]),
        dict(_ESA_BURN, items=[3, 4]),
        dict(_ESA_TWO, items=[4]),
        dict(_JAXA_MISSION, items=[4]),
        dict(_ESA_COLOMBO, items=[5]),
    ],
}

# The picture's four points, in the chart's order.
_POINTS = ["Oct 26: closest of the first loop",
           "Nov 6: farthest",
           "Nov 21: the burn, at the close point, 635 km up",
           "Dec 9: Mio released, " + _RELEASED + " up"]

_MISSION = {
    'title': "The missions of BepiColombo and Mio",
    'lines': [
        "BepiColombo is two orbiters that traveled together: Europe's Mercury "
        "Planetary Orbiter, and Japan's Mio. It is the second mission ever to "
        "orbit Mercury.",
        "It left Earth on October 20, 2018. On the way it flew past Earth "
        "once, Venus twice and Mercury six times.",
        "Its arrival began on " + _BEGAN + ". There it let go of the module "
        "whose ion thrusters had driven it from Earth.",
        "The burn on November 21 stopped early, after a software fault, with "
        "about 77 percent of the planned change in speed made. BepiColombo "
        "still reached a stable orbit, in loops of 75 hours instead of the "
        "planned 58.",
        "Mio will study what surrounds Mercury: its magnetic field, the "
        "electrically charged gas called plasma, its thin atmosphere, and "
        "dust. It is the first craft to orbit Mercury that keeps itself "
        "steady by spinning.",
        "Europe's orbiter will study Mercury itself: its surface, what it is "
        "made of, and its interior. It will also look for water ice in "
        "craters at the poles. Its own orbit, 480 to 1,500 km above the "
        "surface, is planned for March 2027.",
        "Measuring from two places at once helps to tell Mercury's own "
        "magnetic field from the solar wind's.",
        "Both are to begin their science in April 2027."],
    'sources': [
        dict(_ESA_TWO, lines=[1, 2, 5, 6, 7, 8]),
        dict(_JAXA_MISSION, lines=[1, 2, 5, 6, 7]),
        dict(_ESA_MODULE, lines=[3]),
        dict(MERCURY_HILL_SOURCE['JPL'], lines=[3]),
        dict(_ESA_BURN, lines=[4]),
    ],
}

_ARRIVAL = {
    'title': "The arrival, point by point",
    'lines': [
        "Points 1 and 2 are the closest and farthest points of the first "
        "loop, from JPL's path. Points 3 and 4 are ESA's events.",
        "On October 26 it passed about 88,000 km from Mercury's center at "
        "0.63 km/s. Escaping Mercury from there takes 0.71 km/s, so Mercury "
        "held it, but only temporarily. It drifted out past the Hill sphere, "
        "and the Sun's pull changed its path, so that it came back close to "
        "Mercury for the burn on November 21. The Sun's part is worked out "
        "here, from JPL's path.",
        "By December 9 the loops had reached Mio's own science orbit, and "
        "Mio was released on the way in. ESA says it was 8,847 km above the "
        "surface. JPL's path puts it about 8,500 km up at that minute, and "
        "we have not found why the two differ.",
        "Mio keeps looping out and in, from about 590 to 11,640 km above the "
        "surface, every 9.3 hours. Europe's orbiter goes on to a closer "
        "orbit.",
        "The plan was to free Mio before the season when the craft passes "
        "through Mercury's shadow, near Mercury's farthest point from the "
        "Sun.",
        "Mio is Japanese for a waterway, and the name carries a wish for a "
        "safe journey."],
    'sources': [
        dict(MERCURY_HILL_SOURCE['JPL'], lines=[1, 2, 3, 4]),
        dict(_ESA_BURN, lines=[1, 2]),
        dict(MERCURY_HILL_SOURCE['MASS'], lines=[2]),
        dict(_ESA_TWO, lines=[1, 3, 4]),
        dict(_ESA_SEPARATE, lines=[3, 4]),
        dict(_MILILLO, lines=[3, 4]),
        dict(_STEIGER, lines=[5]),
        dict(_JAXA_NAME, lines=[6]),
    ],
}

_STORIES = {
    'bepicolombo_arrival': {
        'features': {'sodium_tail': _TAIL, 'hill_sphere': _HILL},
        'card': _CARD,
        'points': _POINTS,
        'panel': {'mission': _MISSION, 'arrival': _ARRIVAL},
        'craft_box': {
            'gold': "Gold marks where it was outside at the time.",
            'start': "Its arrival began on " + _BEGAN + "."},
    },
}


# The rooms' rows: the orrery's own box as the panel, and a short box.
_ROOMS = {
    'mercury': {
        'sodium_tail': {
            'title': 'Mercury: Sodium Tail',
            'box': {'see': _GLOW,
                    'measure': [_FOLLOWED + ' ' + _T['drawn_length'],
                                _NONE_PAST],
                    'infer': [_PUSHED, _T['push_when']]},
            'panel': parts_from_table(_T, **MERCURY_SODIUM_TAIL_PARTS),
            'sources': MERCURY_SODIUM_TAIL_SOURCES,
            'shows': MERCURY_SODIUM_TAIL_SHOWS,
        },
        'hill_sphere': {
            'title': 'Mercury: Hill Sphere',
            'box': {'see': [_A_DISTANCE], 'measure': [_H['bepicolombo']],
                    'infer': [_H['inside'], _TWO_SIZES]},
            'panel': parts_from_table(_H, **MERCURY_HILL_SPHERE_PARTS),
            'sources': MERCURY_HILL_SPHERE_SOURCES,
            'shows': MERCURY_HILL_SPHERE_SHOWS,
        },
    },
}


def _feature(where, f):
    """One feature ready for JSON; a panel sentence with no source raises."""
    panel = f['panel']
    problems = source_problems(f['sources'], f['shows'], panel['see'],
                               panel['measure'], panel['infer'])
    if problems:
        raise ValueError('%s: %s' % (where, '; '.join(problems)))
    return {'title': f['title'], 'box': f['box'], 'panel': panel,
            'sources': [dict((k, list(v) if isinstance(v, tuple) else v)
                             for k, v in s.items())
                        for s in box_sources(f['sources'])]}


def room_words(rooms=None):
    """{body: {feature: its words for a live room}}, ready for JSON."""
    return dict((body, dict((key, _feature('%s, %s' % (body, key), f))
                            for key, f in features.items()))
                for body, features in (_ROOMS if rooms is None
                                       else rooms).items())


def encounter_words(stories=None):
    """{encounter: its words}, ready for JSON. A panel sentence with no
    source, or a card item or an added line with none, raises ValueError,
    naming it."""
    out = {}
    for name, story in (_STORIES if stories is None else stories).items():
        features = dict((key, _feature('%s, %s' % (name, key), f))
                        for key, f in story['features'].items())
        card = story['card']
        held = set(n for s in card['sources'] for n in s['items'])
        bare = [n for n in range(len(card['items']) + 2) if n not in held]
        if bare:
            raise ValueError('%s, the card: NO SOURCE for item %s'
                             % (name, ', '.join(map(str, bare))))
        panel = {}
        for part, p in story['panel'].items():
            held = set(n for s in p['sources'] for n in s['lines'])
            bare = [n for n in range(1, len(p['lines']) + 1) if n not in held]
            if bare:
                raise ValueError('%s, the i panel, %s: NO SOURCE for line %s'
                                 % (name, part, ', '.join(map(str, bare))))
            # A stored row's text and address come from the row.
            panel[part] = {'title': p['title'], 'lines': p['lines'],
                           'sources': [dict(box_sources([s])[0],
                                            lines=s['lines'])
                                       for s in p['sources']]}
        out[name] = {'features': features, 'card': card,
                     'points': story['points'],
                     'panel': panel,
                     'craft_box': story['craft_box']}
    return out


if __name__ == '__main__':
    import json
    print(json.dumps({'encounters': encounter_words(), 'rooms': room_words()},
                     indent=2, ensure_ascii=True))
