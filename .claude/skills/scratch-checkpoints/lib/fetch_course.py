"""Fetch a Raspberry Pi Foundation project course and its Scratch projects.

usage: python3 lib/fetch_course.py SLUG [COURSE_DIR]
  e.g. python3 lib/fetch_course.py puzzle-room

The course text comes from the course's public GitHub repository,
github.com/raspberrypilearning/SLUG (the projects.raspberrypi.org site is a JS app,
and its old content API, learning-admin.raspberrypi.org/api/v1, now returns 404).

Writes COURSE_DIR/ref/ (default ./SLUG/ref):
  meta.yml             the course's step list and details
  stepN.txt            each step's Markdown, numbered as on the website (/projects/SLUG/N).
                       Scratch blocks are in ```blocks3 sections, in scratchblocks syntax
                       ('+' marks added lines). Hidden detail is in --- collapse --- and --- hints --- sections.
  links.txt            every link in the steps, Scratch project ids, offline starter URL
  <role>/project.json  every linked Scratch project (starter, complete, upgrade...), with assets in assets/
  repo/<name>/         every .sb3 in the repository, unzipped (one-screen `editor-` courses keep their
                       starter and complete projects here, in en/code/)
  offline/             the offline starter .sb3 (rpf.io/p/en/SLUG-go), unzipped, if there is one
Prints a summary so you can decide which project is the course starter.
"""
import io, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request, zipfile
_o = urllib.request.build_opener(); _o.addheaders = [('User-Agent', 'Mozilla/5.0 scratch-checkpoints')]; urllib.request.install_opener(_o)

slug = sys.argv[1]
course_dir = sys.argv[2] if len(sys.argv) > 2 else slug
ref = os.path.join(course_dir, 'ref')
os.makedirs(ref, exist_ok=True)
lib = os.path.dirname(os.path.abspath(__file__))
raw = f'https://raw.githubusercontent.com/raspberrypilearning/{slug}/HEAD/'
sys.stdout.reconfigure(line_buffering=True)  # keep our output in order with fetch_scratch.py's


def get(url):
    # A busy server (429, 502, 503, 504) gets two more tries, waiting as long as it asks
    # (Retry-After) or 5 then 15 seconds. After that we stop and report what it said.
    for wait in (5, 15, None):
        try:
            return urllib.request.urlopen(url).read()
        except urllib.error.HTTPError as e:
            if wait is None or e.code not in (429, 502, 503, 504):
                raise
            after = e.headers.get('Retry-After', '')
            wait = min(int(after), 60) if after.isdigit() else wait
            print(f'{e} from {getattr(url, "full_url", url)}: waiting {wait} seconds, then trying again')
            time.sleep(wait)


def get_raw(path):
    return get(raw + urllib.parse.quote(path))


# List the repository's files (GitHub API). If that fails (rate limit: 60 an hour without a token),
# fall back to the step list in meta.yml and skip the .sb3 files.
# A GITHUB_TOKEN in the environment (set automatically in GitHub Actions) raises the limit.
try:
    req = urllib.request.Request(f'https://api.github.com/repos/raspberrypilearning/{slug}/git/trees/HEAD?recursive=1')
    if os.environ.get('GITHUB_TOKEN'):
        req.add_header('Authorization', f'Bearer {os.environ["GITHUB_TOKEN"]}')
    tree = json.loads(get(req))
    paths = [t['path'] for t in tree['tree'] if t['type'] == 'blob']
except Exception as e:  # noqa: BLE001
    print(f'file list: not available ({e}); using meta.yml only')
    paths = None

try:
    meta = get_raw('en/meta.yml')
except urllib.error.HTTPError as e:
    sys.exit(f'No course found at github.com/raspberrypilearning/{slug} ({e}). Check the slug: '
             'it is the last part of the course URL, e.g. projects.raspberrypi.org/en/projects/nature-rover')
open(os.path.join(ref, 'meta.yml'), 'wb').write(meta)
titles = re.findall(r'^\s*-\s*title:\s*(.+)$', meta.decode('utf-8'), re.M)

if paths is not None:
    nums = sorted(int(m.group(1)) for p in paths if (m := re.fullmatch(r'en/step_(\d+)\.md', p)))
else:
    nums = list(range(1, len(titles) + 1))

links = []
for n in nums:
    t = get_raw(f'en/step_{n}.md').decode('utf-8')
    h = re.search(r'^##\s+(.+)$', t, re.M)  # steps missing from meta.yml (like a last 'What next?') use their heading
    title = titles[n - 1].strip() if n <= len(titles) else (h.group(1).strip() if h else f'Step {n}')
    open(os.path.join(ref, f'step{n}.txt'), 'w', encoding='utf-8').write(f'# {title}\n{t}')
    links += [(n, u) for u in re.findall(r'\]\((https?://[^)\s]+)\)', t)]
    links += [(n, u) for u in re.findall(r'(?:href|src)="(https?://[^"]+)"', t)]
    print(f'step {n}: {title}')

# Resolve short links (rpf.io) to find Scratch project ids
ids = {}
with open(os.path.join(ref, 'links.txt'), 'w', encoding='utf-8') as f:
    for pos, u in links:
        final = u
        if urllib.parse.urlsplit(u).hostname == 'rpf.io':
            try:
                final = urllib.request.urlopen(urllib.request.Request(u, method='HEAD')).geturl()
            except Exception as e:  # noqa: BLE001
                final = f'{u} (unresolved: {e})'
        f.write(f'{pos}\t{u}\t{final}\n')
        m = re.search(r'scratch\.mit\.edu/projects/(?:embed/)?(\d+)', final)
        if m:
            ids.setdefault(m.group(1), pos)

print('\nScratch projects linked from the course:')
for pid, pos in ids.items():
    try:
        title = json.loads(get(f'https://api.scratch.mit.edu/projects/{pid}'))['title']
    except Exception as e:  # noqa: BLE001
        print(f'  step {pos}: {pid} not available ({e})')
        continue
    role = 'starter' if 'starter' in title.lower() else re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')
    out = os.path.join(ref, role)
    subprocess.run([sys.executable, os.path.join(lib, 'fetch_scratch.py'), pid, out, os.path.join(ref, 'assets')], check=True)
    print(f'  step {pos}: {pid} "{title}" -> ref/{role}')
if not ids:
    print('  none')

print('\nScratch files in the repository:')
sb3s = [p for p in (paths or []) if p.startswith('en/') and p.endswith('.sb3')]
for p in sb3s:
    name = re.sub(r'[^a-z0-9]+', '-', os.path.splitext(os.path.basename(p))[0].lower()).strip('-')
    try:
        zipfile.ZipFile(io.BytesIO(get_raw(p))).extractall(os.path.join(ref, 'repo', name))
        print(f'  {p} -> ref/repo/{name}')
    except Exception as e:  # noqa: BLE001
        print(f'  {p}: could not download ({e})')
if not sb3s:
    print('  none' if paths is not None else '  skipped (no file list)')

try:
    z = get(f'https://rpf.io/p/en/{slug}-go')
    outer = zipfile.ZipFile(io.BytesIO(z))
    sb3 = next(n for n in outer.namelist() if n.endswith('.sb3'))
    zipfile.ZipFile(io.BytesIO(outer.read(sb3))).extractall(os.path.join(ref, 'offline'))
    print(f'offline starter: {sb3} -> ref/offline')
except Exception as e:  # noqa: BLE001
    print('offline starter: not found', e)
print('\nNext: python3 lib/summ.py ref/<role>/project.json and lib/dump.py to compare starter/offline/repo/complete.')
