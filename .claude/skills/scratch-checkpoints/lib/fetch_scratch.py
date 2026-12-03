"""Fetch a public Scratch project's JSON and all its assets.
usage: fetch_scratch.py PROJECT_ID OUTDIR ASSETDIR"""
import json, sys, os, urllib.request, hashlib
_o = urllib.request.build_opener(); _o.addheaders = [('User-Agent', 'Mozilla/5.0 scratch-checkpoints')]; urllib.request.install_opener(_o)
pid, out, adir = sys.argv[1:4]
os.makedirs(out, exist_ok=True); os.makedirs(adir, exist_ok=True)
meta = json.load(urllib.request.urlopen(f'https://api.scratch.mit.edu/projects/{pid}'))
p = urllib.request.urlopen(f'https://projects.scratch.mit.edu/{pid}?token={meta["project_token"]}').read()
open(os.path.join(out, 'project.json'), 'wb').write(p)
p = json.loads(p)
n = 0
for t in p['targets']:
    for a in t['costumes'] + t['sounds']:
        fn = os.path.join(adir, a['md5ext'])
        if not os.path.exists(fn):
            urllib.request.urlretrieve(f'https://assets.scratch.mit.edu/internalapi/asset/{a["md5ext"]}/get/', fn)
        assert hashlib.md5(open(fn, 'rb').read()).hexdigest() == a['md5ext'].split('.')[0], fn
        n += 1
print(meta['title'], '->', out, f'({n} asset refs ok)')
