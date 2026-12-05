"""Build cumulative Nature Rover checkpoint .sb3 files from the official RPF starter.

Base: online course starter (rpf.io/nature-rover-starter -> scratch.mit.edu/projects/551064475).
New assets (tree, soil) come from the RPF complete project (scratch.mit.edu/projects/536887721).

usage: python3 build.py [COURSE_DIR]
  COURSE_DIR holds ref/ from `fetch_course.py nature-rover COURSE_DIR`; the .sb3 files go in COURSE_DIR/out/.
  Default: this folder.
"""
import copy, json, os, zipfile, sys

HERE = os.path.dirname(os.path.abspath(__file__))
COURSE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE
REF = os.path.join(COURSE, 'ref')
OUT = os.path.join(COURSE, 'out')
sys.path.insert(0, os.path.join(HERE, '..', '..', 'lib'))
from sb3dsl import Target, uid  # noqa: E402


def ref_dir(*names):
    """The first of these ref/ folders that exists (names changed when fetch_course.py moved to GitHub)."""
    for n in names:
        if os.path.exists(os.path.join(REF, n, 'project.json')):
            return os.path.join(REF, n)
    raise SystemExit(f'none of ref/{"|".join(names)} found in {COURSE}: run fetch_course.py first')


# ------------------------------------------------------------------ project
def load_base():
    p = json.load(open(os.path.join(ref_dir('starter', 'online-starter'), 'project.json')))
    return p


def tgt(p, name):
    return next(t for t in p['targets'] if t['name'] == name)


def add_broadcast(p, name):
    st = tgt(p, 'Stage')
    if name not in st['broadcasts'].values():
        st['broadcasts'][uid()] = name
    return {v: k for k, v in st['broadcasts'].items()}


def T(p, name):
    x = Target(tgt(p, name), {v: k for k, v in tgt(p, 'Stage')['broadcasts'].items()})
    x.vars = {v[0]: k for k, v in tgt(p, 'Stage')['variables'].items()}
    return x


def complete_target(name):
    c = json.load(open(os.path.join(ref_dir('nature-rover-complete', 'complete'), 'project.json')))
    return copy.deepcopy(tgt(c, name))


def new_sprite(p, src_name, name, x, y, costumes, current=0):
    src = complete_target(src_name)
    layer = max(t['layerOrder'] for t in p['targets']) + 1
    t = {'isStage': False, 'name': name, 'variables': {}, 'lists': {}, 'broadcasts': {}, 'blocks': {},
         'comments': {}, 'currentCostume': current,
         'costumes': [dict(src['costumes'][i], name=n) for i, n in costumes],
         'sounds': src['sounds'], 'volume': 100, 'layerOrder': layer, 'visible': True,
         'x': x, 'y': y, 'size': 100, 'direction': 90, 'draggable': False, 'rotationStyle': 'all around'}
    p['targets'].append(t)
    return t


# Step 1 – Control the rover ------------------------------------------
def step1(p):
    r = T(p, 'rover')
    r.script(('flag',), [('goto_layer', 'front'), ('broadcast', 'start')], 40, 40)
    r.script(('key', 'up arrow'), [('broadcast', 'up')], 460, 40)
    r.script(('key', 'down arrow'), [('broadcast', 'down')], 760, 40)
    r.script(('key', 'right arrow'), [('broadcast', 'right')], 460, 180)
    r.script(('key', 'left arrow'), [('broadcast', 'left')], 760, 180)
    r.script(('receive', 'up'), [('change_y', 10), ('change_size', -1)], 460, 320)
    r.script(('receive', 'down'), [('change_y', -10), ('change_size', 1)], 760, 320)
    r.script(('receive', 'start'), [('set_size', 50), ('goto_xy', 0, -90), ('goto_layer', 'front')], 40, 220)


# Step 2 – Scroll the background ---------------------------------------
def step2(p):
    add_broadcast(p, 'scroll')
    h = T(p, 'hills')
    h.script(('receive', 'start'), [('goto_layer', 'back'), ('goto_xy', 0, 0), ('clone', '_myself_'),
                                    ('change_x', 460), ('broadcast', 'scroll')], 40, 40)
    h.script(('receive', 'left'), [('change_x', 3)], 460, 40)
    h.script(('receive', 'right'), [('change_x', -3)], 760, 40)
    h.script(('receive', 'scroll'), [('forever', [
        ('if', ('gt', 'x', 460), [('set_x', -460)]),
        ('if', ('lt', 'x', -460), [('set_x', 460)])])], 40, 320)


TREE_LOOP = lambda reset: [('forever', [
    ('if', ('gt', 'x', 290), [('set_x', -280)] + reset),
    ('if', ('lt', 'x', -290), [('set_x', 280)] + reset)])]


# Step 3 – Scroll more sprites -----------------------------------------
def step3(p):
    # Tree: course asset from the complete project (plain tree). One costume until step 4.
    new_sprite(p, 'tree', 'tree', -90, -80, [(1, 'tree without fruit')])
    t = T(p, 'tree')
    t.script(('receive', 'start'), [('goto_xy', -90, -80)] + TREE_LOOP([]), 40, 40)
    t.script(('receive', 'left'), [('change_x', 10)], 500, 40)
    t.script(('receive', 'right'), [('change_x', -10)], 800, 40)
    r = T(p, 'rover')
    r.replace_script(('flag',), [('goto_layer', 'front'), ('broadcast', 'start'), ('rotation_style', 'left-right')],
                     ('event_whenflagclicked',))
    r.script(('receive', 'left'), [('point', -90)], 760, 460)
    r.script(('receive', 'right'), [('point', 90)], 460, 460)
    r.replace_script(('receive', 'start'),
                     [('set_size', 50), ('goto_xy', 0, -90), ('goto_layer', 'front'), ('point', 90)],
                     ('event_whenbroadcastreceived', 'BROADCAST_OPTION', 'start'))


FRUIT_COLOUR = '#ff951c'  # actual fruit colour in the course 'tree with fruit' costume


# Step 4 – Collect a sample --------------------------------------------
def step4(p):
    add_broadcast(p, 'sample fruit')
    tt = tgt(p, 'tree')
    src = complete_target('tree')
    tt['costumes'] = [dict(src['costumes'][1], name='tree without fruit'),
                      dict(src['costumes'][0], name='tree with fruit')]
    tt['currentCostume'] = 1
    rv = tgt(p, 'rover')
    ctl = tgt(p, 'controller')
    rv['sounds'].append(copy.deepcopy(next(s for s in ctl['sounds'] if s['name'] == 'Collect')))
    r = T(p, 'rover')
    r.script(('define', 'sample fruit'), [
        ('costume', 'inactive'), ('wait', 0.3), ('costume', 'arm 1'), ('wait', 0.3),
        ('costume', 'arm 2'), ('wait', 0.3), ('sound', 'Collect'), ('broadcast', 'sample fruit'),
        ('costume', 'arm 1'), ('wait', 0.3), ('costume', 'inactive')], 40, 640)
    r.script(('clicked',), [('if', ('touching_color', FRUIT_COLOUR), [('call', 'sample fruit')])], 460, 640)
    t = T(p, 'tree')
    t.replace_script(('receive', 'start'),
                     [('goto_xy', -90, -80), ('costume', 'tree with fruit')] + TREE_LOOP([('costume', 'tree with fruit')]),
                     ('event_whenbroadcastreceived', 'BROADCAST_OPTION', 'start'))
    t.script(('receive', 'sample fruit'), [('costume', 'tree without fruit')], 500, 200)


# Step 5 – Create another sample (soil, as in the RPF complete project) --
def step5(p):
    add_broadcast(p, 'sample soil')
    new_sprite(p, 'soil', 'soil', 112, -114, [(0, 'costume1'), (1, 'costume2')])
    s = T(p, 'soil')
    s.script(('receive', 'start'), [('go_layers', 'backward', 1), ('costume', 'costume1'), ('goto_xy', 132, -114),
                                    ('forever', [('if', ('gt', 'x', 230), [('set_x', -220)]),
                                                 ('if', ('lt', 'x', -230), [('set_x', 220)])])], 40, 40)
    s.script(('receive', 'left'), [('change_x', 20)], 500, 40)
    s.script(('receive', 'right'), [('change_x', -20)], 800, 40)
    s.script(('receive', 'sample soil'), [('costume', 'costume2')], 500, 200)
    r = T(p, 'rover')
    r.script(('define', 'sample soil'), [
        ('costume', 'inactive'), ('wait', 0.3), ('costume', 'drill 1'), ('wait', 0.3),
        ('costume', 'drill 2'), ('wait', 0.3), ('costume', 'drill 3'), ('wait', 0.3),
        ('broadcast', 'sample soil'), ('costume', 'drill 2'), ('wait', 0.3),
        ('costume', 'drill 1'), ('wait', 0.3), ('costume', 'inactive')], 40, 1180)
    r.replace_script(('clicked',), [
        ('if', ('touching_color', FRUIT_COLOUR), [('call', 'sample fruit')]),
        ('if', ('touching', 'soil'), [('call', 'sample soil')])],
        ('event_whenthisspriteclicked',))



# Step 6 – Complete project (extension; not in the course) --------
# Uses every rover costume: arm (fruit), drill (soil), water (pond), air (cloud),
# species (butterfly), solar (recharge from the sun). Adds energy + samples
# variables (course "Upgrade your project") and a mission-complete ending.
GOAL = 10


def add_var(p, name, value, mx, my):
    st = tgt(p, 'Stage')
    vid = uid()
    st['variables'][vid] = [name, value]
    p['monitors'].append({'id': vid, 'mode': 'default', 'opcode': 'data_variable',
                          'params': {'VARIABLE': name}, 'spriteName': None, 'value': value,
                          'width': 0, 'height': 0, 'x': mx, 'y': my, 'visible': True,
                          'sliderMin': 0, 'sliderMax': 100, 'isDiscrete': True})


def scroll(t, speed, edge, reset, sx, sy=40):
    t.script(('receive', 'left'), [('change_x', speed)], sx, sy)
    t.script(('receive', 'right'), [('change_x', -speed)], sx + 300, sy)
    return [('forever', [('if', ('gt', 'x', edge), [('set_x', -(edge - 10))] + reset),
                         ('if', ('lt', 'x', -edge), [('set_x', edge - 10)] + reset)])]


def step6(p):
    for b in ['sample water', 'sample air', 'sample species', 'recharge', 'low battery']:
        add_broadcast(p, b)
    add_var(p, 'energy', 100, 5, 5)
    add_var(p, 'samples', 0, 5, 32)

    rv, ctl = tgt(p, 'rover'), tgt(p, 'controller')
    for n in ['Glug', 'High Whoosh', 'Boing']:
        rv['sounds'].append(copy.deepcopy(next(s for s in ctl['sounds'] if s['name'] == n)))

    # --- driving uses energy; no energy = no driving -----------------
    drive = lambda d: [('if_else', ('gt', ('var', 'energy'), 0), [('broadcast', d)], [('broadcast', 'low battery')])]
    for d in ['up', 'down', 'left', 'right']:
        b = T(p, d)
        b.replace_script(('clicked',), drive(d), ('event_whenthisspriteclicked',))
    r = T(p, 'rover')
    for key, d in [('up arrow', 'up'), ('down arrow', 'down'), ('left arrow', 'left'), ('right arrow', 'right')]:
        r.replace_script(('key', key), drive(d), ('event_whenkeypressed', 'KEY_OPTION', key))
    r.replace_script(('receive', 'up'), [('change_y', 10), ('change_size', -1), ('change_var', 'energy', -1)],
                     ('event_whenbroadcastreceived', 'BROADCAST_OPTION', 'up'))
    r.replace_script(('receive', 'down'), [('change_y', -10), ('change_size', 1), ('change_var', 'energy', -1)],
                     ('event_whenbroadcastreceived', 'BROADCAST_OPTION', 'down'))
    r.replace_script(('receive', 'left'), [('point', -90), ('change_var', 'energy', -1)],
                     ('event_whenbroadcastreceived', 'BROADCAST_OPTION', 'left'))
    r.replace_script(('receive', 'right'), [('point', 90), ('change_var', 'energy', -1)],
                     ('event_whenbroadcastreceived', 'BROADCAST_OPTION', 'right'))
    r.script(('receive', 'low battery'), [('say_secs', 'My battery is flat! Click the sun to recharge.', 2)], 1060, 40)
    r.replace_script(('receive', 'start'),
                     [('set_size', 50), ('goto_xy', 0, -90), ('goto_layer', 'front'), ('point', 90),
                      ('costume', 'inactive'), ('show',), ('set_var', 'energy', 100), ('set_var', 'samples', 0)],
                     ('event_whenbroadcastreceived', 'BROADCAST_OPTION', 'start'))

    # --- one My Block per animation ----------------------------------
    W = ('wait', 0.3)
    done = [('change_var', 'samples', 1)]
    r.replace_script(('define', 'sample fruit'), [
        ('costume', 'inactive'), W, ('costume', 'arm 1'), W, ('costume', 'arm 2'), W,
        ('sound', 'Collect'), ('broadcast', 'sample fruit'), ('costume', 'arm 1'), W,
        ('costume', 'inactive')] + done, ('def', 'sample fruit'))
    r.replace_script(('define', 'sample soil'), [
        ('costume', 'inactive'), W, ('costume', 'drill 1'), W, ('costume', 'drill 2'), W,
        ('costume', 'drill 3'), ('sound', 'Sewing Machine'), W, ('broadcast', 'sample soil'),
        ('costume', 'drill 2'), W, ('costume', 'drill 1'), W, ('costume', 'inactive')] + done, ('def', 'sample soil'))
    r.script(('define', 'sample water'), [
        ('costume', 'inactive'), W, ('costume', 'water 1'), W, ('costume', 'water 2'), W,
        ('costume', 'water 3'), ('sound', 'Glug'), W, ('broadcast', 'sample water'),
        ('costume', 'water 2'), W, ('costume', 'water 1'), W, ('costume', 'inactive')] + done, 460, 1180)
    r.script(('define', 'sample air'), [
        ('costume', 'inactive'), W, ('costume', 'air 1'), W, ('costume', 'air 2'), W,
        ('costume', 'air 3'), ('sound', 'High Whoosh'), W, ('broadcast', 'sample air'),
        ('costume', 'air 2'), W, ('costume', 'air 1'), W, ('costume', 'inactive')] + done, 880, 1180)
    r.script(('define', 'sample species'), [
        ('costume', 'inactive'), W, ('costume', 'species 1'), ('wait', 0.6),
        ('costume', 'species 2'), ('sound', 'Boing'), ('broadcast', 'sample species'), ('wait', 0.6),
        ('costume', 'species 1'), W, ('costume', 'inactive')] + done, 1300, 1180)
    r.script(('define', 'recharge'), [
        ('costume', 'inactive'), W, ('costume', 'solar 1'), W, ('costume', 'solar 2'), W,
        ('costume', 'solar 3'), W,
        ('repeat_until', ('gt', ('var', 'energy'), 99), [('change_var', 'energy', 5), ('wait', 0.1)]),
        ('set_var', 'energy', 100),
        ('costume', 'solar 2'), W, ('costume', 'solar 1'), W, ('costume', 'inactive')], 1720, 1180)
    r.script(('receive', 'recharge'), [('call', 'recharge')], 1060, 180)
    r.script(('define', 'mission complete'), [
        ('say_secs', 'Mission complete! ' + str(GOAL) + ' samples collected.', 2),
        ('repeat', 2, [x for c in ['arm 2', 'water 3', 'drill 3', 'air 3', 'solar 3', 'species 2']
                       for x in (('costume', c), ('wait', 0.2))]),
        ('costume', 'inactive'), ('sound', 'Collect'), ('glide', 1.5, 0, 230), ('hide',), ('stop_all',)], 1720, 640)

    # --- clicking the rover: sample whatever it is touching ----------
    r.replace_script(('clicked',), [
        ('if', ('touching_color', FRUIT_COLOUR), [('call', 'sample fruit')]),
        ('if', ('and', ('touching', 'soil'), ('equals', ('of', 'costume #', 'soil'), 1)), [('call', 'sample soil')]),
        ('if', ('touching', 'pond'), [('call', 'sample water')]),
        ('if', ('touching', 'cloud'), [('call', 'sample air')]),
        ('if', ('touching', 'butterfly'), [('call', 'sample species')]),
        ('if', ('gt', ('var', 'samples'), GOAL - 1), [('call', 'mission complete')])],
        ('event_whenthisspriteclicked',))

    # --- soil: refill when it scrolls back round ---------------------
    s = T(p, 'soil')
    s.replace_script(('receive', 'start'), [
        ('go_layers', 'backward', 1), ('costume', 'costume1'), ('goto_xy', 132, -114),
        ('forever', [('if', ('gt', 'x', 230), [('set_x', -220), ('costume', 'costume1')]),
                     ('if', ('lt', 'x', -230), [('set_x', 220), ('costume', 'costume1')])])],
        ('event_whenbroadcastreceived', 'BROADCAST_OPTION', 'start'))

    # --- pond: low down, so it scrolls fast; dries up when sampled ---
    t = new_sprite(p, 'Water', 'pond', 40, -160, [(0, 'pond')]); t['size'] = 50
    w = T(p, 'pond')
    w.script(('receive', 'start'), [('goto_xy', 40, -160), ('set_size', 50), ('show',)] +
             scroll(w, 20, 290, [('set_size', 50), ('show',)], 460), 40, 40)
    w.script(('receive', 'sample water'), [('repeat', 5, [('change_size', -8)]), ('hide',)], 460, 200)

    # --- cloud of gas: sucked up when sampled -------------------------
    t = new_sprite(p, 'cloud', 'cloud', -200, -20, [(0, 'cloud')]); t['size'] = 50
    c = T(p, 'cloud')
    c.script(('receive', 'start'), [('goto_xy', -200, -20), ('set_size', 50), ('cleareffects',),
                                    ('set_effect', 'GHOST', 40), ('show',)] +
             scroll(c, 8, 290, [('set_size', 50), ('show',)], 460), 40, 40)
    c.script(('receive', 'sample air'), [('repeat', 5, [('change_size', -8)]), ('hide',)], 460, 200)

    # --- butterfly: flutters; flies away once photographed -----------
    t = new_sprite(p, 'Butterfly 1', 'butterfly', 200, -60, [(0, 'butterfly-a'), (1, 'butterfly-b'), (2, 'butterfly-c')])
    t['size'] = 30
    b = T(p, 'butterfly')
    b.script(('receive', 'start'), [('goto_xy', 200, -60), ('show',)] +
             scroll(b, 10, 290, [('set_y', -60), ('show',)], 460), 40, 40)
    b.script(('receive', 'start'), [('forever', [('costume', 'butterfly-a'), ('wait', 0.15),
                                                ('costume', 'butterfly-b'), ('wait', 0.15)])], 40, 400)
    b.script(('receive', 'sample species'), [('repeat', 10, [('change_y', 15)]), ('hide',), ('set_y', -60)], 460, 200)

    # --- sun: far away, so it hardly scrolls; click it to recharge ---
    t = new_sprite(p, 'sun', 'sun', 170, 130, [(0, 'sun')]); t['size'] = 80
    u = T(p, 'sun')
    u.script(('receive', 'start'), [('goto_xy', 170, 130), ('set_size', 80), ('cleareffects',)] +
             scroll(u, 1, 290, [], 460), 40, 40)
    u.script(('clicked',), [('broadcast', 'recharge')], 460, 200)
    u.script(('receive', 'recharge'), [('repeat', 10, [('change_effect', 'BRIGHTNESS', 5)]),
                                       ('repeat', 10, [('change_effect', 'BRIGHTNESS', -5)])], 760, 200)


STEPS = [('1 control', step1), ('2 scroll background', step2), ('3 scroll sprites', step3),
         ('4 collect sample', step4), ('5 another sample', step5), ('6 complete', step6)]


def write_sb3(p, path):
    used = {c['md5ext'] for t in p['targets'] for c in t['costumes'] + t['sounds']}
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        def put(name, data):  # fixed timestamp so rebuilds are byte-identical
            z.writestr(zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0)), data, zipfile.ZIP_DEFLATED)
        put('project.json', json.dumps(p, separators=(',', ':')))
        for m in sorted(used):
            put(m, open(os.path.join(REF, 'assets', m), 'rb').read())


def main():
    os.makedirs(OUT, exist_ok=True)
    p = load_base()
    p['meta']['agent'] = 'nature-rover checkpoint builder'
    for label, fn in STEPS:
        fn(p)
        path = os.path.join(OUT, f'Nature Rover - {label}.sb3')
        write_sb3(copy.deepcopy(p), path)
        print('wrote', path)


if __name__ == '__main__':
    main()
