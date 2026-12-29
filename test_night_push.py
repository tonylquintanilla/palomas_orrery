"""
test_night_push.py - a night whose push is refused replays its commit,
yields or ends red, as night_push.py says it does; and proof that this
check can fail.

WHY THIS EXISTS

    A push of Tony's that lands while a night is running makes GitHub
    refuse the night's (L-485, the nightly run: three clean nights went
    red, November 25, December 14 and December 28, 2026). That moment is
    a few minutes long and cannot be arranged on GitHub, so it is made
    here, with real git, every time this runs.

RUN COMMAND

    Open this file in VS Code and click Run. It takes no arguments.
        python test_night_push.py            (the orrery)
        python tools/test_night_push.py      (the website)
    Both maintenance runs run it as the gating checker "Night push"; its
    last line starts "NIGHT PUSH TEST:".

WHAT IT DOES (it edits nothing in either repository, and never reaches
GitHub)

    In a throwaway folder it makes a stand-in for GitHub, a full clone
    for Tony, and a SHALLOW clone for the night, as the workflow's
    checkout is, with the night's commit made: two files changed, one
    added, one removed. Then, a fresh copy for each case, it lets Tony's
    push land and runs night_push.py for real, and reads the stand-in's
    history and every file in it. The cases are listed in CASES.

    It also reads this repository's own .github/workflows/nightly.yml:
    the commit step must call night_push.py with the line in CALL, and
    no plain "git push" may be left. On the orrery it also holds the two
    repositories' copies of night_push.py, and of this test, equal byte
    for byte.

PROOF THAT IT CAN FAIL

    Before the cases it plants faults, one at a time, each in a copy of
    night_push.py held in memory, and each must be caught by the case
    named for it. They are listed in FAULTS, and in planted_workflows().

Role: devtool
Domain: dev_tools

Module created: December 28, 2026 with Anthropic's Claude Opus 5.6
(L-485, a refused push tries again; Tony's approval of the same day).
"""

import concurrent.futures
import contextlib
import hashlib
import http.server
import io
import os
import pathlib
import shutil
import socket
import stat
import subprocess
import sys
import tempfile
import threading
import types

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, 'night_push.py')
# The website keeps its copy in tools/; the orrery at its root.
WEBSITE = os.path.basename(HERE) == 'tools'
ROOT = os.path.dirname(HERE) if WEBSITE else HERE
WORKFLOW = os.path.join(ROOT, '.github', 'workflows', 'nightly.yml')
CALL = ('python tools/night_push.py --also data/ --what "$count files '
        '($named + $served under data/solar-system/)"' if WEBSITE
        else 'python night_push.py --what "$files"')
OTHER = os.path.join(os.path.dirname(ROOT), 'tonyquintanilla.github.io',
                     'tools')

TITLE = 'Nightly run 2026-12-28 UTC: planted'
BODY = 'Written by a planted night.'
YIELDED = 'NIGHT COMMIT: YIELDED to a push that carried the same data'
DATA = ['--also', 'data/']
WORKERS = 4

# What the stand-in holds when the night begins, and what the night does.
START = {'code.py': 'one\n', 'docs/page.txt': 'page\n',
         'data/night.json': '{"night": 1}\n', 'data/config.json': '{}\n',
         'data/solar/p1.json': '[1]\n', 'data/solar/p2.json': '[2]\n'}
NIGHT = {'data/night.json': '{"night": 2}\n', 'data/solar/p1.json': '[11]\n',
         'data/solar/p2.json': None, 'data/solar/p3.json': '[3]\n'}


# ---- git, away from Tony's settings and from any sign-in window -------

def git(where, *args):
    done = subprocess.run(['git', '-C', where] + list(args),
                          stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE)
    if done.returncode != 0:
        raise RuntimeError('git %s: %s' % (' '.join(args), done.stderr.decode(
            'utf-8', 'replace').strip()))
    return done.stdout.decode('utf-8')


def plain_environment(folder):
    """Git with no settings but these, so Tony's own are neither used nor
    touched, and nothing can open a sign-in window."""
    empty = os.path.join(folder, 'empty_gitconfig')
    open(empty, 'w').close()
    for name in list(os.environ):
        if (name.startswith('GIT_') or name == 'SSH_ASKPASS'
                or name.lower() in ('http_proxy', 'all_proxy')):
            del os.environ[name]
    os.environ.update(
        GIT_CONFIG_GLOBAL=empty, GIT_CONFIG_NOSYSTEM='1',
        GIT_TERMINAL_PROMPT='0', GITHUB_ACTIONS='true',
        GIT_AUTHOR_NAME='Planted', GIT_AUTHOR_EMAIL='planted@example.com',
        GIT_COMMITTER_NAME='Planted', NO_PROXY='127.0.0.1',
        GIT_COMMITTER_EMAIL='planted@example.com')


def write(where, files):
    for path, text in files.items():
        full = os.path.join(where, *path.split('/'))
        if text is None:
            os.remove(full)
            continue
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, 'wb') as handle:
            handle.write(text.encode('ascii'))


def commit(where, files, title, *more):
    write(where, files)
    git(where, 'add', '-A')
    git(where, 'commit', '-q', '-m', title, *more)


def make_template(folder):
    """The stand-in, Tony's clone, and the night's shallow clone with its
    commit made. Copied for each case."""
    top = os.path.join(folder, 'template')
    origin, tony = os.path.join(top, 'origin.git'), os.path.join(top, 'tony')
    os.makedirs(top)
    git(top, 'init', '-q', '--template=', '--bare', '-b', 'main', origin)
    git(top, 'init', '-q', '--template=', '-b', 'main', tony)
    commit(tony, START, 'planted start')
    commit(tony, {'code.py': 'two\n'}, 'planted second commit')
    git(tony, 'push', '-q', origin, 'main')
    night = os.path.join(top, 'night')
    git(top, 'clone', '-q', '--template=', '--depth', '1',
        pathlib.Path(origin).as_uri(), night)
    if git(night, 'rev-parse', '--is-shallow-repository').strip() != 'true':
        raise RuntimeError('the night\'s clone is not shallow, so this '
                           'would not test what the workflow does')
    git(night, 'config', 'user.name', 'github-actions[bot]')
    git(night, 'config', 'user.email', 'bot@example.com')
    for name in ('GIT_AUTHOR_NAME', 'GIT_AUTHOR_EMAIL', 'GIT_COMMITTER_NAME',
                 'GIT_COMMITTER_EMAIL'):
        del os.environ[name]            # from here each clone names itself
    git(tony, 'config', 'user.name', 'Tony')
    git(tony, 'config', 'user.email', 'tony@example.com')
    commit(night, NIGHT, TITLE, '-m', BODY)
    return top


def writable(function, path, _info):
    os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
    function(path)


def remove_tree(folder):
    if sys.version_info >= (3, 12):
        shutil.rmtree(folder, onexc=writable)
    else:
        shutil.rmtree(folder, onerror=writable)


class Scene:
    """One case's own copy of the template, and what happened in it."""
    folder = None           # the throwaway folder

    def __init__(self, module):
        self.module = module
        self.top = os.path.join(tempfile.mkdtemp(dir=Scene.folder), 'case')
        shutil.copytree(os.path.join(Scene.folder, 'template'), self.top)
        self.origin = os.path.join(self.top, 'origin.git')
        self.tony = os.path.join(self.top, 'tony')
        self.night = os.path.join(self.top, 'night')
        self.point_at(pathlib.Path(self.origin).as_uri())
        self.files = dict(START, **{'code.py': 'two\n'})
        self.titles = ['planted second commit', 'planted start']
        self.waiting = []   # pushes of Tony's, one before each night push
        self.asked = []     # every git command the script gave
        self.code = self.text = None

    def point_at(self, address):
        git(self.night, 'remote', 'set-url', 'origin', address)

    def tony_pushes(self, files, title, merge=False):
        """Tony's push lands. As a merge, his commit was made before the
        last commit on main, and his merge joins the two."""
        if merge:
            git(self.tony, 'checkout', '-q', '-b', 'side', 'HEAD~1')
            commit(self.tony, files, title)
            git(self.tony, 'merge', '-q', '-m', 'planted merge', 'main')
            git(self.tony, 'push', '-q', self.origin, 'side:main')
            self.titles.insert(0, 'planted merge')
        else:
            commit(self.tony, files, title)
            git(self.tony, 'push', '-q', self.origin, 'HEAD:main')
        self.titles.append(title)
        for path, text in files.items():
            if text is None:
                del self.files[path]
            else:
                self.files[path] = text

    def run(self, *argv):
        real = self.module.git

        def watched(args, **more):
            self.asked.append(list(args))
            if args[0] == 'push' and self.waiting:
                self.tony_pushes(*self.waiting.pop(0))
            return real(args, **more)
        self.module.git, self.module.WHERE = watched, self.night
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                self.code = self.module.main(list(argv)
                                             + ['--what', 'planted files'])
        except Exception as exc:
            self.code = 'raised %s: %s' % (type(exc).__name__, exc)
        finally:
            self.module.git = real
        self.text = out.getvalue()
        return self

    # -- what must be so afterwards; each returns a list of problems

    def ended(self, code, *words):
        out = []
        if self.code != code:
            out.append('it ended %r, not %r' % (self.code, code))
        out += ['its log does not say "%s"' % w for w in words
                if w not in self.text]
        pushes = [a for a in self.asked if a[0] == 'push']
        if any(x.startswith(('--force', '-f', '+')) for a in pushes
               for x in a[1:]):
            out.append('it forced a push')
        return out

    def pushes(self, wanted):
        n = sum(a[0] == 'push' for a in self.asked)
        return [] if n == wanted else ['it pushed %d time(s), not %d'
                                       % (n, wanted)]

    def replayed(self, wanted):
        did = any(a[0] == 'commit-tree' for a in self.asked)
        return [] if did == wanted else [
            'it replayed the commit before it yielded' if did
            else 'it did not replay the commit']

    def main_holds(self, night):
        """The stand-in's whole history and every file, by content."""
        out = []
        files = dict(self.files)
        if night:
            for path, text in NIGHT.items():
                files.pop(path, None)
                if text is not None:
                    files[path] = text
        want = dict((path, hashlib.sha1(b'blob %d\0' % len(text)
                                        + text.encode('ascii')).hexdigest())
                    for path, text in files.items())
        got = {}
        for row in git(self.origin, 'ls-tree', '-r', 'main').splitlines():
            about, path = row.split('\t')
            got[path] = about.split()[2]
        for path in sorted(set(want) | set(got)):
            if want.get(path) != got.get(path):
                out.append('main\'s %s is %s' % (path, 'missing' if path not in
                           got else 'not expected' if path not in want
                           else 'not the right copy'))
        log = [row.split('\0') for row in git(
            self.origin, 'log', '--format=%s%x00%an%x00%b%x00', 'main'
            ).split('\0\n') if row.strip()]
        titles = [row[0] for row in log]
        expect = sorted(self.titles + ([TITLE] if night else []))
        if sorted(titles) != expect:
            out.append('main\'s history is %s, not %s'
                       % (sorted(titles), expect))
        elif night and (log[0][0], log[0][1], log[0][2].strip()) != (
                TITLE, 'github-actions[bot]', BODY):
            out.append('the night\'s commit is not on top with its own title, '
                       'author and words: %r' % log[0])
        return out


# ---- the cases ---------------------------------------------------------

def not_refused(module):
    s = Scene(module).run()
    return (s.ended(0, 'NIGHT COMMIT: pushed ', 'planted files')
            + s.pushes(1) + s.main_holds(night=True))


def code_arrived(module):
    s = Scene(module)
    s.tony_pushes({'code.py': 'three\n', 'docs/new.txt': 'new\n'}, 'code')
    s.run(*DATA)
    return (s.ended(0, 'refused, because another push', '    code.py',
                    '    docs/new.txt', 'NIGHT COMMIT: pushed ')
            + s.pushes(2) + s.replayed(True) + s.main_holds(night=True))


def merge_arrived(module):
    s = Scene(module)
    s.tony_pushes({'docs/page.txt': 'page two\n'}, 'side', merge=True)
    s.run(*DATA)
    return (s.ended(0, '    docs/page.txt', 'NIGHT COMMIT: pushed ')
            + s.pushes(2) + s.main_holds(night=True))


def same_file(module):
    s = Scene(module)
    s.tony_pushes({'code.py': 'three\n', 'data/night.json': '{"tony": 1}\n'},
                  'data')
    s.run()
    out = (s.ended(0, YIELDED, '    data/night.json') + s.pushes(1)
           + s.replayed(False) + s.main_holds(night=False))
    named = s.text.split(YIELDED)[-1]
    if '    code.py' in named:
        out.append('it names code.py as the same data')
    return out


def same_file_renamed(module):
    s = Scene(module)
    s.tony_pushes({'data/solar/p1.json': None,
                   'data/solar/moved.json': START['data/solar/p1.json']},
                  'moved')
    s.run()
    return (s.ended(0, YIELDED, '    data/solar/p1.json') + s.pushes(1)
            + s.replayed(False) + s.main_holds(night=False))


def other_data_website(module):
    s = Scene(module)
    s.tony_pushes({'data/config.json': '{"tony": 1}\n'}, 'config')
    s.run(*DATA)
    return (s.ended(0, YIELDED, '    data/config.json') + s.pushes(1)
            + s.replayed(False) + s.main_holds(night=False))


def other_data_orrery(module):
    s = Scene(module)
    s.tony_pushes({'data/config.json': '{"tony": 1}\n'}, 'config')
    s.run()
    return (s.ended(0, 'NIGHT COMMIT: pushed ') + s.pushes(2)
            + s.main_holds(night=True))


def refused_three_times(module):
    s = Scene(module)
    s.waiting = [({'docs/n%d.txt' % n: 'n\n'}, 'push %d' % n)
                 for n in (1, 2, 3)]
    s.run(*DATA)
    return (s.ended(0, 'try 3 of 3: accepted', 'NIGHT COMMIT: pushed ')
            + s.pushes(4) + s.main_holds(night=True))


def refused_four_times(module):
    s = Scene(module)
    s.waiting = [({'docs/n%d.txt' % n: 'n\n'}, 'push %d' % n)
                 for n in (1, 2, 3, 4)]
    s.run(*DATA)
    return (s.ended(1, 'try 3 of 3: refused', 'NIGHT COMMIT: NOT PUSHED -- '
                    'another push reached main first every time')
            + s.pushes(4) + s.main_holds(night=False))


def code_then_data(module):
    s = Scene(module)
    s.waiting = [({'code.py': 'three\n'}, 'code'),
                 ({'data/solar/p2.json': '[22]\n'}, 'data')]
    s.run()
    return (s.ended(0, 'is replayed on top', YIELDED,
                    '    data/solar/p2.json')
            + s.pushes(2) + s.main_holds(night=False))


NOT_REFUSAL = ('NIGHT COMMIT: NOT PUSHED -- the push failed for a reason '
               'other than another push')


def no_repository(module):
    s = Scene(module)
    s.point_at(pathlib.Path(s.top, 'gone.git').as_uri())
    s.run(*DATA)
    return (s.ended(1, NOT_REFUSAL, 'gone.git') + s.pushes(1)
            + s.main_holds(night=False))


def rule_says_no(module):
    s = Scene(module)
    hook = os.path.join(s.origin, 'hooks', 'pre-receive')
    os.makedirs(os.path.dirname(hook), exist_ok=True)
    with open(hook, 'wb') as handle:
        handle.write(b'#!/bin/sh\necho "planted rule" >&2\nexit 1\n')
    os.chmod(hook, 0o755)
    s.run(*DATA)
    return (s.ended(1, NOT_REFUSAL, 'planted rule') + s.pushes(1)
            + s.main_holds(night=False))


class SignIn(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(401)
        self.send_header('WWW-Authenticate', 'Basic realm="planted"')
        self.send_header('Content-Length', '0')
        self.end_headers()

    def log_message(self, *_args):
        pass


def sign_in(module):
    s = Scene(module)
    server = http.server.HTTPServer(('127.0.0.1', 0), SignIn)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        s.point_at('http://127.0.0.1:%d/planted.git' % server.server_port)
        s.run(*DATA)
    finally:
        server.shutdown()
        server.server_close()
    return s.ended(1, NOT_REFUSAL, 'could not read Username') + s.pushes(1)


def no_network(module):
    s = Scene(module)
    with socket.socket() as one:
        one.bind(('127.0.0.1', 0))
        port = one.getsockname()[1]
    s.point_at('http://127.0.0.1:%d/planted.git' % port)
    s.run(*DATA)
    return s.ended(1, NOT_REFUSAL, '127.0.0.1') + s.pushes(1)


def fetch_fails(module):
    s = Scene(module)
    s.tony_pushes({'code.py': 'three\n'}, 'code')
    real = module.git
    module.git = lambda args, **more: (
        (128, '', 'fatal: planted, the network is down')
        if args[0] == 'fetch' else real(args, **more))
    try:
        s.run(*DATA)
    finally:
        module.git = real
    return (s.ended(1, 'NOT PUSHED -- could not fetch what arrived',
                    'planted, the network is down')
            + s.pushes(1) + s.main_holds(night=False))


def off_github(module):
    s = Scene(module)
    del os.environ['GITHUB_ACTIONS']
    try:
        s.run(*DATA)
    finally:
        os.environ['GITHUB_ACTIONS'] = 'true'
    return s.ended(2, 'nothing done') + s.pushes(0) + s.main_holds(night=False)


def as_the_workflow(_module):
    """The file itself, run as the workflow runs it, not loaded here."""
    s = Scene(_module)
    s.tony_pushes({'code.py': 'three\n'}, 'code')
    done = subprocess.run(
        [sys.executable, SCRIPT] + DATA + ['--what', 'planted files'],
        cwd=s.night, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    s.code, s.text = done.returncode, done.stdout.decode('utf-8', 'replace')
    return (s.ended(0, 'try 1 of 3: accepted', 'NIGHT COMMIT: pushed ')
            + s.main_holds(night=True))


CASES = [
    ('not refused', not_refused),
    ('refused once by a code change: replayed', code_arrived),
    ('refused once by a merge of Tony\'s: replayed', merge_arrived),
    ('refused by a change to the same data file: yields', same_file),
    ('refused by a rename of the same data file: yields', same_file_renamed),
    ('website, a different file under data/: yields', other_data_website),
    ('orrery, a different file under data/: replayed', other_data_orrery),
    ('refused three times, the last try accepted', refused_three_times),
    ('refused four times: red', refused_four_times),
    ('refused by code, then by data: yields', code_then_data),
    ('no such repository: red at once', no_repository),
    ('a rule of the repository says no: red at once', rule_says_no),
    ('a sign-in is asked for: red at once', sign_in),
    ('the network does not answer: red at once', no_network),
    ('what arrived cannot be fetched: red', fetch_fails),
    ('not on GitHub\'s computers: does nothing', off_github),
    ('the file itself, run as the workflow runs it', as_the_workflow),
]

# (what is wrong, the text it replaces, with what, the case that must
# catch it, a word its finding must hold)
FAULTS = [
    ('no second try, as before today', 'MAX_TRIES = 3', 'MAX_TRIES = 0',
     code_arrived, 'it ended 1'),
    ('a fourth try', 'MAX_TRIES = 3', 'MAX_TRIES = 4',
     refused_four_times, 'it pushed 5'),
    ('the same data file not noticed', 'if path in ours or any(', 'if any(',
     same_file, 'YIELDED'),
    ('data/ not noticed on the website',
     'or any(path.startswith(a) for a in also)', '',
     other_data_website, 'YIELDED'),
    ('a data file moved away missed', "'--no-renames'",
     "'--no-renames', '--diff-filter=AM'", same_file_renamed, 'YIELDED'),
    ('only the newest arrival judged, by the night\'s files alone',
     'same = clashes(arrived, night, also)',
     'same = clashes(arrived, night, also) if attempt == 0 else []',
     code_then_data, 'YIELDED'),
    ('replayed before it is decided',
     '        same = clashes(arrived, night, also)',
     '        replay(commit, night, tip)\n'
     '        same = clashes(arrived, night, also)',
     same_file, 'before it yielded'),
    ('a yield that ends red', "say('    ' + path)\n            return 0",
     "say('    ' + path)\n            return 1", same_file, 'it ended 1'),
    ('Tony\'s files dropped by the replay', "['read-tree', tip]",
     "['read-tree', commit]", code_arrived, 'not the right copy'),
    ('a file the night removed left behind', 'for row in night))',
     "for row in night if row[0] != '0'))", code_arrived,
     'data/solar/p2.json is not expected'),
    ('a forced push', "['push', '--porcelain',",
     "['push', '--porcelain', '--force',", code_arrived, 'forced'),
    ('any failure taken for a refusal', "return 'failed',",
     "return 'refused',", no_repository, 'other than another push'),
    ('a push failure that ends green',
     "are above')\n            return 1", "are above')\n            return 0",
     rule_says_no, 'it ended 0'),
    ('running on Tony\'s computer', "!= 'true'", "== 'never'",
     off_github, 'it pushed 1'),
]


def load(source):
    module = types.ModuleType('night_push_under_test')
    module.__file__ = SCRIPT
    exec(compile(source, SCRIPT, 'exec'), module.__dict__)
    return module


def begin(folder):
    """Each worker process learns where the throwaway folder is."""
    Scene.folder = folder


def trial(case, source):
    """What one case finds, run in a process of its own."""
    return case(load(source))


def workflow_problems(text):
    lines = [line.strip() for line in text.splitlines()]
    out = []
    if lines.count(CALL) != 1:
        out.append('the commit step does not call, once: %s' % CALL)
    out += ['a plain push is left: %s' % line for line in lines
            if not line.startswith('#') and 'git push' in line]
    return out


def planted_workflows(text):
    return [('a workflow with its plain push back', 'plain push',
             text.replace(CALL, CALL + '\n          git push')),
            ('a workflow that does not call the script', 'does not call',
             text.replace(CALL, 'true')),
            ('a workflow that hides a red push', 'does not call',
             text.replace(CALL, CALL + ' || true'))]


def copies_problems():
    out = []
    for name in ('night_push.py', 'test_night_push.py'):
        pair = []
        for folder in (HERE, OTHER):
            try:
                with open(os.path.join(folder, name), 'rb') as handle:
                    pair.append(handle.read().replace(b'\r\n', b'\n'))
            except OSError as exc:
                out.append('could not read %s' % exc.filename)
        if len(pair) == 2 and pair[0] != pair[1]:
            out.append('%s is not the same in the two repositories' % name)
    return out


def main():
    print('NIGHT PUSH TEST -- a night\'s push that is refused (L-485), on '
          'throwaway repositories')
    with open(SCRIPT, encoding='ascii') as handle:
        source = handle.read()
    with open(WORKFLOW, encoding='ascii') as handle:
        workflow = handle.read()
    saved = dict(os.environ)
    Scene.folder = tempfile.mkdtemp(prefix='test_night_push_')
    bad = 0

    def row(ok, label, details=()):
        print('  %-6s %s' % ('ok' if ok else 'FAIL', label), flush=True)
        for line in details:
            print('           %s' % line)
        return 0 if ok else 1

    pool = None
    try:
        plain_environment(Scene.folder)
        make_template(Scene.folder)
        # Every trial has its own copy of the repositories, so four run at
        # a time; the results are printed in the lists' order.
        pool = concurrent.futures.ProcessPoolExecutor(
            WORKERS, initializer=begin, initargs=(Scene.folder,))
        planted = [pool.submit(trial, case, source.replace(old, new))
                   for _label, old, new, case, _word in FAULTS]
        proper = [pool.submit(trial, case, source) for _label, case in CASES]
        print('Planted faults, each must be caught by the case named for it:')
        names = dict((case, label) for label, case in CASES)
        for (label, old, new, case, word), job in zip(FAULTS, planted):
            if source.count(old) != 1:
                bad += row(False, label, ['its text is in night_push.py %d '
                                          'times, not once, so the fault was '
                                          'not planted' % source.count(old)])
                continue
            found = job.result()
            hit = [f for f in found if word in f]
            bad += row(bool(hit), '%s -> "%s"' % (label, names[case]),
                       hit[:1] or ['NOT CAUGHT; it found %r' % found])
        wplanted = planted_workflows(workflow)
        for label, word, text in wplanted:
            hit = [f for f in workflow_problems(text) if word in f]
            bad += row(bool(hit), label, hit[:1] or ['NOT CAUGHT'])
        print('')
        print('The cases:')
        for (label, _case), job in zip(CASES, proper):
            found = job.result()
            bad += row(not found, label, found)
        found = workflow_problems(workflow)
        bad += row(not found, 'this repository\'s nightly.yml calls it, and '
                   'has no plain push', found)
        extra = 1
        if WEBSITE:
            print('  note   the two repositories\' copies are compared by the '
                  'orrery\'s test, not here')
        else:
            found = copies_problems()
            bad += row(not found, 'the two repositories\' copies are the same '
                       '(night_push.py, test_night_push.py)', found)
            extra = 2
    finally:
        if pool is not None:
            pool.shutdown(cancel_futures=True)
        os.environ.clear()
        os.environ.update(saved)
        remove_tree(Scene.folder)
    print('')
    faults, cases = len(FAULTS) + len(wplanted), len(CASES) + extra
    if bad:
        print('NIGHT PUSH TEST: FAIL -- %d of %d checks failed, named above'
              % (bad, faults + cases))
        return 1
    print('NIGHT PUSH TEST: PASS -- %d of %d planted faults caught; %d cases '
          'right, on a shallow clone, GitHub never asked'
          % (faults, faults, cases))
    return 0


if __name__ == '__main__':
    sys.exit(main())
