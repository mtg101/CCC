"""Check the whole skill works: download real courses, build their checkpoint files, and play every one.

usage: python3 tests/test_build.py [OUTPUT_DIR]   (from the skill folder, or anywhere)

For each worked example in examples/ (Nature Rover and Puzzle Room) it:
  1. downloads the course (lib/fetch_course.py),
  2. builds a checkpoint .sb3 for every step (examples/<course>/build.py),
  3. plays every file in the real Scratch engine in a hidden browser (lib/check.js with
     examples/<course>/tests.js): arrow keys, clicks on sprites, positions, scores, touching,
  4. then breaks one file on purpose and checks the checker catches it.
It also makes gallery.html: a screenshot of every checkpoint, to look through without opening Scratch.

Needs Python 3, Node 18+, and the skill set up (npm install, npx playwright-core install chromium).
Output goes to OUTPUT_DIR (default: scratch-checkpoints-test in your temp folder), emptied first.
Takes a few minutes.
"""
import html, io, json, os, shutil, subprocess, sys, tempfile, zipfile

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(SKILL, 'lib')
COURSES = ['nature-rover', 'puzzle-room']  # each has examples/<slug>/build.py and tests.js

out_root = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(tempfile.gettempdir(), 'scratch-checkpoints-test')
failures = []


def run(cmd, **kw):
    print('$', ' '.join(os.path.basename(c) if os.path.isabs(c) else c for c in cmd), flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', **kw)
    return r


# Set up?
if not shutil.which('node'):
    sys.exit('Node is not installed (or not on the PATH). See the skill README.')
if not os.path.isdir(os.path.join(SKILL, 'node_modules', 'scratch-vm')):
    sys.exit(f'The skill is not set up yet. In {SKILL} run: npm install, then npx playwright-core install chromium')

shutil.rmtree(out_root, ignore_errors=True)
os.makedirs(out_root)
gallery = []

for slug in COURSES:
    print(f'\n== {slug}', flush=True)
    course = os.path.join(out_root, slug)
    example = os.path.join(SKILL, 'examples', slug)

    r = run([sys.executable, os.path.join(LIB, 'fetch_course.py'), slug, course])
    if r.returncode != 0:
        print(r.stdout[-1500:], r.stderr[-1500:])
        failures.append(f'{slug}: download failed')
        continue

    r = run([sys.executable, os.path.join(example, 'build.py'), course])
    files = sorted(f for f in os.listdir(os.path.join(course, 'out')) if f.endswith('.sb3')) if r.returncode == 0 else []
    if r.returncode != 0 or not files:
        print(r.stdout[-1500:], r.stderr[-1500:])
        failures.append(f'{slug}: build failed')
        continue
    print(f'   built {len(files)} checkpoint files')

    shutil.copy(os.path.join(example, 'tests.js'), course)
    r = run(['node', os.path.join(LIB, 'check.js'), os.path.join(course, 'tests.js')]
            + [os.path.join(course, 'out', f) for f in files], cwd=SKILL)
    passed = r.stdout.count('  ok ')
    print('\n'.join(l for l in r.stdout.splitlines() if 'FAIL' in l or 'CHECKS' in l or 'FAILURES' in l))
    if r.returncode != 0:
        print(r.stderr[-1500:])
        failures.append(f'{slug}: checkpoint files failed their checks')
    else:
        print(f'   {passed} checks passed')
    gallery.append((slug, course, files))

    # The checker must catch a broken file: strip every script from step 1, which should fail its tests.
    broken_dir = os.path.join(course, 'broken')
    os.makedirs(broken_dir)
    src = os.path.join(course, 'out', files[0])
    with zipfile.ZipFile(src) as z:
        p = json.loads(z.read('project.json'))
        for t in p['targets']:
            t['blocks'] = {}
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as w:
            for n in z.namelist():
                w.writestr(n, json.dumps(p) if n == 'project.json' else z.read(n))
    broken = os.path.join(broken_dir, files[0])
    open(broken, 'wb').write(buf.getvalue())
    shutil.copy(os.path.join(example, 'tests.js'), broken_dir)
    r = run(['node', os.path.join(LIB, 'check.js'), os.path.join(broken_dir, 'tests.js'), broken], cwd=SKILL)
    if r.returncode == 0:
        failures.append(f'{slug}: a deliberately broken file PASSED, so the checks are not working')
    else:
        print('   a deliberately broken file was caught, as it should be')

# Screenshot gallery
rows = []
for slug, course, files in gallery:
    rows.append(f'<h2>{html.escape(slug)}</h2><div class="row">')
    for f in files:
        png = os.path.join(slug, 'screenshots', f[:-4] + '.png')
        if os.path.exists(os.path.join(out_root, png)):
            rows.append(f'<figure><img src="{html.escape(png)}" alt=""><figcaption>{html.escape(f[:-4])}</figcaption></figure>')
    rows.append('</div>')
page = os.path.join(out_root, 'gallery.html')
open(page, 'w', encoding='utf-8').write(
    '<!DOCTYPE html><meta charset="utf-8"><title>scratch-checkpoints: what each checkpoint looks like</title>'
    '<style>body{font-family:sans-serif;margin:20px}.row{display:flex;flex-wrap:wrap;gap:12px}'
    'figure{margin:0;width:320px}img{width:320px;border:1px solid #ccc}figcaption{font-size:14px}</style>'
    '<h1>What each checkpoint looks like</h1><p>Each picture is the project just after the green flag, '
    'taken while the checks played it.</p>' + ''.join(rows))

print(f'\nScreenshots of every checkpoint: {page}')
if failures:
    print('\nFAILED:')
    print('\n'.join(f'  - {f}' for f in failures))
    sys.exit(1)
print(f'OK: {len(gallery)} courses downloaded, built and played')
