"""Check that lib/fetch_course.py can still download Raspberry Pi Scratch courses.

usage: python3 tests/test_fetch.py   (from the skill folder, or anywhere)

Downloads two real courses into a temporary folder and checks the files the skill
relies on arrived. If Raspberry Pi moves or changes their course files, this fails.
  - nature-rover:      an older-style course (starter project linked on scratch.mit.edu)
  - editor-boat-race:  a newer one-screen course (starter .sb3 kept in its GitHub repository)
Needs Python 3 and an internet connection. No other installs.
"""
import json, os, subprocess, sys, tempfile

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FETCH = os.path.join(SKILL, 'lib', 'fetch_course.py')

# slug: (fewest steps expected, files that must exist under ref/, a step title that must appear)
COURSES = {
    'nature-rover': (8, ['meta.yml', 'links.txt', 'starter/project.json', 'repo/nature-rover-starter/project.json'],
                     'Scroll the background'),
    'editor-boat-race': (12, ['meta.yml', 'repo/editor-boat-race-starter/project.json',
                              'repo/editor-boat-race-complete/project.json'],
                         'Starting the boat'),
}

failures = []
with tempfile.TemporaryDirectory() as tmp:
    for slug, (min_steps, files, title) in COURSES.items():
        print(f'== {slug}')
        out = os.path.join(tmp, slug)
        r = subprocess.run([sys.executable, FETCH, slug, out], capture_output=True, text=True, encoding='utf-8')
        print(r.stdout[-2000:], r.stderr[-2000:], sep='')
        if r.returncode != 0:
            failures.append(f'{slug}: fetch_course.py exited with {r.returncode}')
            continue
        ref = os.path.join(out, 'ref')
        steps = [f for f in os.listdir(ref) if f.startswith('step') and f.endswith('.txt')]
        if len(steps) < min_steps:
            failures.append(f'{slug}: {len(steps)} steps, expected at least {min_steps}')
        if 'blocks3' not in ''.join(open(os.path.join(ref, s), encoding='utf-8').read() for s in steps):
            failures.append(f'{slug}: no Scratch blocks (```blocks3) in any step')
        if title not in r.stdout:
            failures.append(f'{slug}: step title "{title}" not found')
        for f in files:
            path = os.path.join(ref, f)
            if not os.path.exists(path):
                failures.append(f'{slug}: missing ref/{f}')
            elif f.endswith('project.json') and not json.load(open(path, encoding='utf-8')).get('targets'):
                failures.append(f'{slug}: ref/{f} has no sprites or stage')

print()
if failures:
    print('FAILED:')
    print('\n'.join(f'  - {f}' for f in failures))
    sys.exit(1)
print(f'OK: {len(COURSES)} courses downloaded and checked')
