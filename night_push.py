"""
night_push.py - push the night's one commit to main, and when another
push got there first, replay it on top or yield to that push.

WHY THIS EXISTS

    Each nightly workflow (.github/workflows/nightly.yml, one in each
    repository) ended in a plain "git push". When Tony pushed while a
    night was running, GitHub refused the night's push ("! [rejected]
    main -> main (fetch first)") and a clean night went red: November 25
    and December 14, 2026 on the orrery, December 28 on the website
    (L-485, the nightly run). Tony approved this second try on December
    28, 2026.

RUN COMMAND

    Tony does not run this. The workflow's commit step does, on GitHub's
    computers, after it has made the night's commit:
        python night_push.py --what "3 files"                (orrery)
        python tools/night_push.py --also data/ --what "..." (website)
    Anywhere else it refuses and pushes nothing, so an accidental click
    on Run cannot push unfinished work. Its test is test_night_push.py,
    beside it, which uses throwaway repositories only.

WHAT IT DOES

    1. It pushes. Not refused: done.
    2. Refused because main has moved: it fetches main and names every
       file that arrived. If none is a file the night's commit changes,
       and none is under an --also folder, it puts the night's commit on
       top of what arrived and pushes again. At most three such tries.
    3. If any is, the night YIELDS: it pushes nothing, names those files,
       and ends green. This is decided from the file names BEFORE any
       replay. Data is never merged, line by line or file by file: the
       website's served cache is one build, kept whole or not at all.
    4. After three refused tries, or on any failure that is not this
       refusal (a sign-in, the network, a rule of GitHub's), it ends red
       and quotes git's own words.

    It never forces a push.

HOW THE REPLAY IS MADE

    The night's files are laid, whole, over the files that arrived, and
    the result is committed with the night's own message, author and
    date. No merge is run and the working folder is not touched. Since no
    file is in both lists, there is nothing to blend.

    A renamed file counts as two names, the old and the new, so a data
    file that was moved is not missed.

    The workflow's checkout is shallow: it holds one commit, not the
    history. The fetch asks for the newest commit only, which is all that
    comparing files and replaying need. In a full clone it fetches
    normally, since a shallow fetch there would cut the clone's history.

THE SAME FILE IN BOTH REPOSITORIES

    The orrery's copy is at the root and the website's in tools/, byte
    for byte the same. The orrery's test_night_push.py holds them equal.

Role: devtool
Domain: dev_tools

Module created: December 28, 2026 with Anthropic's Claude Opus 5.6
(L-485, a refused push tries again; Tony's approval of the same day).
"""

import argparse
import os
import subprocess
import sys
import tempfile

REMOTE = 'origin'
BRANCH = 'refs/heads/main'
MAX_TRIES = 3
TIMEOUT_SECONDS = 600
# git's two reasons for "[rejected]" that mean main has moved.
MAIN_MOVED = ('fetch first', 'non-fast-forward')
# The repository's folder. The test points this at a throwaway clone.
WHERE = '.'


class Stopped(Exception):
    """The night's commit cannot be pushed; the text says why."""


def say(text):
    """Print, in ASCII, and at once, so the log keeps its order."""
    print(text.encode('ascii', 'backslashreplace').decode('ascii'),
          flush=True)


def git(args, stdin=None, env=None):
    """(exit code, stdout, stderr) of one git command."""
    full = dict(os.environ, LC_ALL='C', GIT_TERMINAL_PROMPT='0')
    full.update(env or {})
    try:
        done = subprocess.run(
            ['git'] + args, cwd=WHERE, env=full,
            input=(stdin or '').encode('utf-8', 'surrogateescape'),
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            timeout=TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired:
        return 124, '', 'no answer in %d seconds' % TIMEOUT_SECONDS
    return (done.returncode,
            done.stdout.decode('utf-8', 'surrogateescape'),
            done.stderr.decode('utf-8', 'surrogateescape'))


def need(args, what, **more):
    """A git command's output, or Stopped with git's own words."""
    code, out, err = git(args, **more)
    if code != 0:
        raise Stopped('%s: %s' % (what, err.strip() or 'exit %d' % code))
    return out


def push(commit):
    """('pushed' / 'refused' / 'failed', git's words). 'refused' is only
    git's own "[rejected]" because main has moved."""
    code, out, err = git(['push', '--porcelain', REMOTE,
                          '%s:%s' % (commit, BRANCH)])
    if code == 0:
        return 'pushed', ''
    for line in out.splitlines():
        if line.startswith('!') and '[rejected]' in line and any(
                why in line for why in MAIN_MOVED):
            return 'refused', line.split('\t')[-1]
    return 'failed', (err.strip() + '\n' + out.strip()).strip()


def fetch_main():
    """The commit main is at now, fetched."""
    shallow = need(['rev-parse', '--is-shallow-repository'],
                   'could not read this repository').strip() == 'true'
    need(['fetch', '--no-tags'] + (['--depth=1'] if shallow else [])
         + [REMOTE, BRANCH], 'could not fetch what arrived')
    return need(['rev-parse', 'FETCH_HEAD'],
                'could not read what was fetched').strip()


def changes(old, new):
    """[(mode, blob, path)] of every file that differs from old to new;
    mode '0' for one that is gone. A rename is two entries."""
    raw = need(['diff-tree', '-r', '-z', '--raw', '--no-renames',
                '--full-index', old, new], 'could not compare the files')
    fields = raw.split('\0')
    out = []
    for i in range(0, len(fields) - 1, 2):
        _old_mode, mode, _old_blob, blob, status = \
            fields[i].lstrip(':').split(' ')
        out.append(('0' if status == 'D' else mode, blob, fields[i + 1]))
    return out


def clashes(arrived, night, also):
    """The arrived names that make the night yield."""
    ours = set(path for _mode, _blob, path in night)
    return [path for path in arrived
            if path in ours or any(path.startswith(a) for a in also)]


def replay(commit, night, tip):
    """The night's commit again, on top of tip: tip's files with the
    night's laid over them, whole."""
    handle, index = tempfile.mkstemp(prefix='night_push_index_')
    os.close(handle)
    os.remove(index)                    # git wants to make the file itself
    env = {'GIT_INDEX_FILE': index}
    try:
        need(['read-tree', tip], 'could not replay', env=env)
        need(['update-index', '-z', '--index-info'], 'could not replay',
             env=env, stdin=''.join('%s %s\t%s\0' % row for row in night))
        tree = need(['write-tree'], 'could not replay', env=env).strip()
    finally:
        if os.path.exists(index):
            os.remove(index)
    name, mail, date, message = need(
        ['log', '-1', '--format=%an%x00%ae%x00%aI%x00%B', commit],
        'could not read the night\'s commit').split('\0', 3)
    return need(['commit-tree', tree, '-p', tip, '-F', '-'],
                'could not replay', stdin=message.rstrip('\n') + '\n',
                env={'GIT_AUTHOR_NAME': name, 'GIT_AUTHOR_EMAIL': mail,
                     'GIT_AUTHOR_DATE': date}).strip()


def run(also, what):
    """Push the commit at HEAD. The exit code."""
    commit = need(['rev-parse', 'HEAD'], 'no commit to push').strip()
    base = need(['rev-parse', 'HEAD^1'],
                'the night\'s commit has nothing under it').strip()
    night = changes(base, commit)
    say('NIGHT PUSH: the night\'s commit is %s, %d file(s), made on %s'
        % (commit[:8], len(night), base[:8]))
    to_push = commit
    for attempt in range(MAX_TRIES + 1):
        name = ('first push' if attempt == 0
                else 'try %d of %d' % (attempt, MAX_TRIES))
        outcome, words = push(to_push)
        if outcome == 'pushed':
            say('NIGHT PUSH: %s: accepted' % name)
            say('NIGHT COMMIT: pushed %s: %s' % (to_push, what))
            return 0
        if outcome == 'failed':
            say('NIGHT PUSH: %s: failed, and not because main moved. Not '
                'tried again. git said:' % name)
            for line in words.splitlines():
                say('    ' + line)
            say('NIGHT COMMIT: NOT PUSHED -- the push failed for a reason '
                'other than another push; git\'s words are above')
            return 1
        say('NIGHT PUSH: %s: refused, because another push reached main '
            'first -- git said "%s"' % (name, words))
        if attempt == MAX_TRIES:
            break
        tip = fetch_main()
        # Always from the night's own base, so what an earlier try let
        # through is judged again with what arrived since.
        arrived = [path for _mode, _blob, path in changes(base, tip)]
        say('NIGHT PUSH: main is now %s; %d file(s) arrived since the '
            'night began:' % (tip[:8], len(arrived)))
        for path in arrived:
            say('    ' + path)
        same = clashes(arrived, night, also)
        if same:
            say('NIGHT COMMIT: YIELDED to a push that carried the same data')
            say('    Nothing was pushed. main keeps that push\'s copy of:')
            for path in same:
                say('    ' + path)
            return 0
        to_push = replay(commit, night, tip)
        say('NIGHT PUSH: none of them is the night\'s data, so the night\'s '
            'commit is replayed on top of %s, as %s'
            % (tip[:8], to_push[:8]))
    say('NIGHT COMMIT: NOT PUSHED -- another push reached main first every '
        'time: the first push and %d tries after it, all refused' % MAX_TRIES)
    return 1


def main(argv=None):
    parser = argparse.ArgumentParser(description='Push the night\'s commit.')
    parser.add_argument('--also', action='append', default=[],
                        metavar='FOLDER/', help='yield to any arrived file '
                        'under this folder, not only the night\'s own files')
    parser.add_argument('--what', default='the night\'s files',
                        help='words for the last line of the log')
    options = parser.parse_args(argv)
    if os.environ.get('GITHUB_ACTIONS') != 'true':
        say('NIGHT PUSH: nothing done. This runs only in the nightly '
            'workflow, on GitHub\'s computers. To test it, run '
            'test_night_push.py.')
        return 2
    try:
        return run(options.also, options.what)
    except Stopped as exc:
        say('NIGHT COMMIT: NOT PUSHED -- %s' % exc)
        return 1


if __name__ == '__main__':
    sys.exit(main())
