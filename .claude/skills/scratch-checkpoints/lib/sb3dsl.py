"""Tiny DSL for adding Scratch 3 scripts to project.json, plus sb3 helpers.
Shared by course checkpoint builders. """
import copy, json, os, random, string, zipfile, sys

rng = random.Random(42)  # deterministic IDs
CH = string.ascii_letters + string.digits + '!#%()*+,-./:;=?@[]^_`{|}~'


def uid():
    return ''.join(rng.choice(CH) for _ in range(20))


class Target:
    def __init__(self, t, bcast):
        self.t = t
        self.B = t['blocks']
        self.bcast = bcast  # name -> id (stage broadcasts)
        self.vars = {}
        self.next_x = 40 + 420 * sum(1 for b in self.B.values() if isinstance(b, dict) and b.get('topLevel'))

    # ---- low-level -------------------------------------------------
    def add(self, opcode, parent, inputs=None, fields=None, shadow=False, mutation=None):
        i = uid()
        b = {'opcode': opcode, 'next': None, 'parent': parent, 'inputs': inputs or {},
             'fields': fields or {}, 'shadow': shadow, 'topLevel': False}
        if mutation:
            b['mutation'] = mutation
        self.B[i] = b
        return i

    def menu(self, parent, opcode, field, value):
        return self.add(opcode, parent, fields={field: [value, None]}, shadow=True)

    # ---- spec -> blocks --------------------------------------------
    # A statement spec is a tuple (op, *args); reporters/booleans likewise.
    def stmt(self, spec, parent):
        op, *a = spec
        i = self.add('?', parent)
        b = self.B[i]
        num = lambda kind, v: [1, [kind, str(v)]]
        if op == 'goto_layer':
            b.update(opcode='looks_gotofrontback', fields={'FRONT_BACK': [a[0], None]})
        elif op == 'broadcast':
            b.update(opcode='event_broadcast', inputs={'BROADCAST_INPUT': [1, [11, a[0], self.bcast[a[0]]]]})
        elif op == 'change_y':
            b.update(opcode='motion_changeyby', inputs={'DY': num(4, a[0])})
        elif op == 'change_x':
            b.update(opcode='motion_changexby', inputs={'DX': num(4, a[0])})
        elif op == 'set_x':
            b.update(opcode='motion_setx', inputs={'X': num(4, a[0])})
        elif op == 'change_size':
            b.update(opcode='looks_changesizeby', inputs={'CHANGE': num(4, a[0])})
        elif op == 'set_size':
            b.update(opcode='looks_setsizeto', inputs={'SIZE': num(4, a[0])})
        elif op == 'goto_xy':
            b.update(opcode='motion_gotoxy', inputs={'X': num(4, a[0]), 'Y': num(4, a[1])})
        elif op == 'point':
            b.update(opcode='motion_pointindirection', inputs={'DIRECTION': num(8, a[0])})
        elif op == 'rotation_style':
            b.update(opcode='motion_setrotationstyle', fields={'STYLE': [a[0], None]})
        elif op == 'go_layers':
            b.update(opcode='looks_goforwardbackwardlayers', inputs={'NUM': num(7, a[1])},
                     fields={'FORWARD_BACKWARD': [a[0], None]})
        elif op == 'wait':
            b.update(opcode='control_wait', inputs={'DURATION': num(5, a[0])})
        elif op == 'costume':
            b.update(opcode='looks_switchcostumeto',
                     inputs={'COSTUME': [1, self.menu(i, 'looks_costume', 'COSTUME', a[0])]})
        elif op == 'sound':
            b.update(opcode='sound_play',
                     inputs={'SOUND_MENU': [1, self.menu(i, 'sound_sounds_menu', 'SOUND_MENU', a[0])]})
        elif op == 'clone':
            b.update(opcode='control_create_clone_of',
                     inputs={'CLONE_OPTION': [1, self.menu(i, 'control_create_clone_of_menu', 'CLONE_OPTION', a[0])]})
        elif op == 'call':
            b.update(opcode='procedures_call', mutation={
                'tagName': 'mutation', 'children': [], 'proccode': a[0],
                'argumentids': '[]', 'warp': 'false'})
        elif op == 'set_var':
            b.update(opcode='data_setvariableto', fields={'VARIABLE': [a[0], self.var(a[0])]},
                     inputs={'VALUE': [1, [10, str(a[1])]]})
        elif op == 'change_var':
            b.update(opcode='data_changevariableby', fields={'VARIABLE': [a[0], self.var(a[0])]},
                     inputs={'VALUE': [1, [4, str(a[1])]]})
        elif op == 'say_secs':
            b.update(opcode='looks_sayforsecs', inputs={'MESSAGE': self.operand(a[0], i), 'SECS': num(4, a[1])})
        elif op == 'say':
            b.update(opcode='looks_say', inputs={'MESSAGE': self.operand(a[0], i)})
        elif op == 'goto':  # ('goto', '_mouse_' | '_random_' | sprite name)
            b.update(opcode='motion_goto', inputs={'TO': [1, self.menu(i, 'motion_goto_menu', 'TO', a[0])]})
        elif op == 'turn_right':
            b.update(opcode='motion_turnright', inputs={'DEGREES': num(4, a[0])})
        elif op == 'turn_left':
            b.update(opcode='motion_turnleft', inputs={'DEGREES': num(4, a[0])})
        elif op in ('show', 'hide', 'nextcostume', 'cleareffects'):
            b.update(opcode={'show': 'looks_show', 'hide': 'looks_hide', 'nextcostume': 'looks_nextcostume',
                             'cleareffects': 'looks_cleargraphiceffects'}[op])
        elif op == 'set_effect':
            b.update(opcode='looks_seteffectto', fields={'EFFECT': [a[0], None]}, inputs={'VALUE': num(4, a[1])})
        elif op == 'change_effect':
            b.update(opcode='looks_changeeffectby', fields={'EFFECT': [a[0], None]}, inputs={'CHANGE': num(4, a[1])})
        elif op == 'set_y':
            b.update(opcode='motion_sety', inputs={'Y': num(4, a[0])})
        elif op == 'glide':
            b.update(opcode='motion_glidesecstoxy', inputs={'SECS': num(4, a[0]), 'X': num(4, a[1]), 'Y': num(4, a[2])})
        elif op == 'stop_all':
            b.update(opcode='control_stop', fields={'STOP_OPTION': ['all', None]},
                     mutation={'tagName': 'mutation', 'children': [], 'hasnext': 'false'})
        elif op == 'repeat':
            b.update(opcode='control_repeat', inputs={'TIMES': num(6, a[0])})
            self.substack(i, 'SUBSTACK', a[1])
        elif op == 'repeat_until':
            b.update(opcode='control_repeat_until', inputs={'CONDITION': [2, self.boolean(a[0], i)]})
            self.substack(i, 'SUBSTACK', a[1])
        elif op == 'if_else':
            b.update(opcode='control_if_else', inputs={'CONDITION': [2, self.boolean(a[0], i)]})
            self.substack(i, 'SUBSTACK', a[1])
            self.substack(i, 'SUBSTACK2', a[2])
        elif op == 'forever':
            b.update(opcode='control_forever', inputs={})
            self.substack(i, 'SUBSTACK', a[0])
        elif op == 'if':
            b.update(opcode='control_if', inputs={'CONDITION': [2, self.boolean(a[0], i)]})
            self.substack(i, 'SUBSTACK', a[1])
        else:
            raise ValueError(op)
        return i

    def substack(self, i, name, specs):
        first = self.chain(specs, i)
        if first:
            self.B[i]['inputs'][name] = [2, first]

    def boolean(self, spec, parent):
        op, *a = spec
        if op in ('gt', 'lt', 'equals'):
            i = self.add('operator_' + op, parent)
            self.B[i]['inputs'] = {'OPERAND1': self.operand(a[0], i), 'OPERAND2': self.operand(a[1], i)}
            return i
        if op in ('and', 'or'):
            i = self.add('operator_' + op, parent)
            self.B[i]['inputs'] = {'OPERAND1': [2, self.boolean(a[0], i)], 'OPERAND2': [2, self.boolean(a[1], i)]}
            return i
        if op == 'not':
            i = self.add('operator_not', parent)
            self.B[i]['inputs'] = {'OPERAND': [2, self.boolean(a[0], i)]}
            return i
        if op == 'touching_color':
            return self.add('sensing_touchingcolor', parent, inputs={'COLOR': [1, [9, a[0]]]})
        if op == 'touching':
            i = self.add('sensing_touchingobject', parent)
            self.B[i]['inputs'] = {'TOUCHINGOBJECTMENU': [1, self.menu(i, 'sensing_touchingobjectmenu', 'TOUCHINGOBJECTMENU', a[0])]}
            return i
        raise ValueError(op)

    def var(self, name):
        return self.vars[name]

    def operand(self, e, parent):
        if e == 'x':
            return [3, self.add('motion_xposition', parent), [10, '']]
        if isinstance(e, tuple) and e[0] == 'var':
            return [3, [12, e[1], self.var(e[1])], [10, '']]
        if isinstance(e, tuple) and e[0] == 'of':  # ('of', 'costume #', 'soil')
            i = self.add('sensing_of', parent, fields={'PROPERTY': [e[1], None]})
            self.B[i]['inputs'] = {'OBJECT': [1, self.menu(i, 'sensing_of_object_menu', 'OBJECT', e[2])]}
            return [3, i, [10, '']]
        if isinstance(e, tuple) and e[0] == 'join':
            i = self.add('operator_join', parent)
            self.B[i]['inputs'] = {'STRING1': self.operand(e[1], i), 'STRING2': self.operand(e[2], i)}
            return [3, i, [10, '']]
        if isinstance(e, tuple) and e[0] == 'distance':
            i = self.add('sensing_distanceto', parent)
            self.B[i]['inputs'] = {'DISTANCETOMENU': [1, self.menu(i, 'sensing_distancetomenu', 'DISTANCETOMENU', e[1])]}
            return [3, i, [10, '']]
        assert not isinstance(e, tuple), e
        return [1, [10, str(e)]]

    def chain(self, specs, parent):
        first = prev = None
        for s in specs:
            i = self.stmt(s, prev if prev else parent)
            if prev:
                self.B[prev]['next'] = i
            else:
                first = i
            prev = i
        return first

    # ---- hats --------------------------------------------------------
    def script(self, hat, body, x=None, y=40):
        op, *a = hat
        if x is None:
            x, self.next_x = self.next_x, self.next_x + 420
        if op == 'flag':
            h = self.add('event_whenflagclicked', None)
        elif op == 'receive':
            h = self.add('event_whenbroadcastreceived', None,
                         fields={'BROADCAST_OPTION': [a[0], self.bcast[a[0]]]})
        elif op == 'key':
            h = self.add('event_whenkeypressed', None, fields={'KEY_OPTION': [a[0], None]})
        elif op == 'clicked':
            h = self.add('event_whenthisspriteclicked', None)
        elif op == 'define':
            h = self.add('procedures_definition', None)
            p = self.add('procedures_prototype', h, shadow=True, mutation={
                'tagName': 'mutation', 'children': [], 'proccode': a[0], 'argumentids': '[]',
                'argumentnames': '[]', 'argumentdefaults': '[]', 'warp': 'false'})
            self.B[h]['inputs'] = {'custom_block': [1, p]}
        else:
            raise ValueError(op)
        self.B[h].update(topLevel=True, x=x, y=y)
        first = self.chain(body, h)
        self.B[h]['next'] = first
        return h

    # ---- edit helpers (for cumulative changes) -----------------------
    def find_hat(self, opcode, field=None, value=None):
        for i, b in self.B.items():
            if b.get('topLevel') and b['opcode'] == opcode and (
                    field is None or b['fields'][field][0] == value):
                return i
        raise KeyError((opcode, value))

    def remove_script(self, hat_id):
        def walk(i):
            if not i or not isinstance(i, str) or i not in self.B:
                return
            b = self.B.pop(i)
            for v in b['inputs'].values():
                for x in v[1:]:
                    if isinstance(x, str):
                        walk(x)
            walk(b['next'])
        h = self.B[hat_id]
        x, y = h.get('x'), h.get('y')
        walk(hat_id)
        return x, y

    def find_def(self, proccode):
        for i, b in self.B.items():
            if b['opcode'] == 'procedures_definition' and \
                    self.B[b['inputs']['custom_block'][1]]['mutation']['proccode'] == proccode:
                return i
        raise KeyError(proccode)

    def replace_script(self, hat, body, find):
        hid = self.find_def(find[1]) if find[0] == 'def' else self.find_hat(*find)
        x, y = self.remove_script(hid)
        return self.script(hat, body, x, y)


# ------------------------------------------------------------------ project

# ------------------------------------------------------------------ project helpers
def tgt(p, name):
    return next(t for t in p['targets'] if t['name'] == name)


def stage(p):
    return next(t for t in p['targets'] if t['isStage'])


def add_broadcast(p, name):
    st = stage(p)
    if name not in st['broadcasts'].values():
        st['broadcasts'][uid()] = name


def add_var(p, name, value=0, monitor=None):
    """Global variable; monitor=(x, y) shows it on stage like the editor does."""
    st = stage(p)
    vid = uid()
    st['variables'][vid] = [name, value]
    if monitor:
        p['monitors'].append({'id': vid, 'mode': 'default', 'opcode': 'data_variable',
                              'params': {'VARIABLE': name}, 'spriteName': None, 'value': value,
                              'width': 0, 'height': 0, 'x': monitor[0], 'y': monitor[1], 'visible': True,
                              'sliderMin': 0, 'sliderMax': 100, 'isDiscrete': True})
    return vid


def T(p, name):
    st = stage(p)
    x = Target(tgt(p, name), {v: k for k, v in st['broadcasts'].items()})
    x.vars = {v[0]: k for k, v in st['variables'].items()}
    return x


def copy_sprite(p, src_target, name=None, **over):
    """Copy a sprite (costumes/sounds/position, no scripts) from another project, on the top layer."""
    t = copy.deepcopy(src_target)
    t.update(name=name or t['name'], blocks={}, comments={}, variables={}, lists={}, broadcasts={},
             layerOrder=max(x['layerOrder'] for x in p['targets']) + 1)
    t.update(over)
    p['targets'].append(t)
    return t


def write_sb3(p, path, asset_dirs):
    used = {c['md5ext'] for t in p['targets'] for c in t['costumes'] + t['sounds']}
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        def put(name, data):  # fixed timestamp so rebuilds are byte-identical
            z.writestr(zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0)), data, zipfile.ZIP_DEFLATED)
        put('project.json', json.dumps(p, separators=(',', ':')))
        for m in sorted(used):
            f = next(os.path.join(d, m) for d in asset_dirs if os.path.exists(os.path.join(d, m)))
            put(m, open(f, 'rb').read())
