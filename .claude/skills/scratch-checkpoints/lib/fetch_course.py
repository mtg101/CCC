"""Fetch a Raspberry Pi Foundation project course and its Scratch projects.

usage: python3 lib/fetch_course.py SLUG [COURSE_DIR]
  e.g. python3 lib/fetch_course.py puzzle-room

Writes COURSE_DIR/ref/ (default ./SLUG/ref):
  api.json             raw course JSON (projects.raspberrypi.org is a JS app; this API has the content)
  stepN.txt            each step as text, Scratch blocks in scratchblocks syntax ('+' marks added lines)
  links.txt            every link in the steps, Scratch project ids, offline starter URL
  <role>/project.json  every linked Scratch project (starter, complete, upgrade...), with assets in assets/
  offline/             the offline starter .sb3 (rpf.io/p/en/SLUG-go), unzipped
Prints a summary so you can decide which project is the course starter.
"""
import html, json, os, re, subprocess, sys, urllib.request, zipfile, io
_o = urllib.request.build_opener(); _o.addheaders = [('User-Agent', 'Mozilla/5.0 scratch-checkpoints')]; urllib.request.install_opener(_o)

slug = sys.argv[1]
course_dir = sys.argv[2] if len(sys.argv) > 2 else slug
ref = os.path.join(course_dir, 'ref')
os.makedirs(ref, exist_ok=True)
lib = os.path.dirname(os.path.abspath(__file__))

api = urllib.request.urlopen(f'https://learning-admin.raspberrypi.org/api/v1/en/projects/{slug}').read()
open(os.path.join(ref, 'api.json'), 'wb').write(api)
content = json.loads(api)['data']['attributes']['content']

links = []
for s in content['steps']:
    t = s['content']
    links += [(s['position'], u) for u in re.findall(r'href="([^"]+)"', t)]
    t = re.sub(r'<img[^>]*?alt="([^"]*)"[^>]*?src="([^"]*)"[^>]*>', lambda m: f'[IMG {m.group(1)} {m.group(2).split("/")[-1]}]', t)
    t = re.sub(r'<img[^>]*?src="([^"]*)"[^>]*?alt="([^"]*)"[^>]*>', lambda m: f'[IMG {m.group(2)} {m.group(1).split("/")[-1]}]', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'\n\s*\n+', '\n', html.unescape(t))
    open(os.path.join(ref, f'step{s["position"]}.txt'), 'w').write(f'# {s["title"]}\n{t}')
    print(f'step {s["position"]}: {s["title"]}')

# Resolve short links (rpf.io) to find Scratch project ids
ids = {}
with open(os.path.join(ref, 'links.txt'), 'w') as f:
    for pos, u in links:
        final = u
        if 'rpf.io' in u:
            try:
                final = urllib.request.urlopen(urllib.request.Request(u, method='HEAD')).geturl()
            except Exception as e:  # noqa: BLE001
                final = f'{u} (unresolved: {e})'
        f.write(f'{pos}\t{u}\t{final}\n')
        m = re.search(r'scratch\.mit\.edu/projects/(\d+)', final)
        if m:
            ids.setdefault(m.group(1), pos)

print('\nScratch projects linked from the course:')
for pid, pos in ids.items():
    title = json.load(urllib.request.urlopen(f'https://api.scratch.mit.edu/projects/{pid}'))['title']
    role = 'starter' if 'starter' in title.lower() else re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')
    out = os.path.join(ref, role)
    subprocess.run([sys.executable, os.path.join(lib, 'fetch_scratch.py'), pid, out, os.path.join(ref, 'assets')], check=True)
    print(f'  step {pos}: {pid} "{title}" -> ref/{role}')

try:
    z = urllib.request.urlopen(f'https://rpf.io/p/en/{slug}-go').read()
    outer = zipfile.ZipFile(io.BytesIO(z))
    sb3 = next(n for n in outer.namelist() if n.endswith('.sb3'))
    zipfile.ZipFile(io.BytesIO(outer.read(sb3))).extractall(os.path.join(ref, 'offline'))
    print(f'offline starter: {sb3} -> ref/offline')
except Exception as e:  # noqa: BLE001
    print('offline starter: not found', e)
print('\nNext: python3 lib/summ.py ref/<role>/project.json and lib/dump.py to compare starter/offline/complete.')
