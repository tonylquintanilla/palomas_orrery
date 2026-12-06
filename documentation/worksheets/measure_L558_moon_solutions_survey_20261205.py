"""Part 1, item 2: the solution JPL's Horizons names for each moon (the
orrery's own question and reader, solution_watch.py), asked for one day.
Usage: python survey_solutions.py <orrery_repo> <day> <out.json> name:id:centre ..."""
import json, sys, time
sys.path.insert(0, sys.argv[1])
import solution_watch as w  # noqa: E402
day, out = sys.argv[2], sys.argv[3]
res = {}
for arg in sys.argv[4:]:
    name, hid, centre = arg.split(':')
    url = w.question_url(hid, centre, day)
    try:
        text = w.live_ask(url)
        sol = w.solution_named(text)
        head = [l for l in text.splitlines() if 'Target body name' in l or 'Center body name' in l or 'Solution fit' in l or 'Ephemeris' in l and 'source' in l.lower()]
        rows = text.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()[:1] if '$$SOE' in text else []
        res[name] = {'id': hid, 'centre': centre, 'solution': sol, 'head': head, 'first_row': rows, 'error': None if '$$SOE' in text else text[-400:]}
    except Exception as exc:
        res[name] = {'id': hid, 'centre': centre, 'error': '%s: %s' % (type(exc).__name__, exc)}
    print(name, hid, res[name].get('solution'), res[name].get('error') and res[name]['error'][:200], flush=True)
    time.sleep(w.PAUSE_SECONDS)
open(out, 'w', encoding='ascii', errors='replace').write(json.dumps(res, indent=1))
