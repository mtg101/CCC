"""Cumulative Puzzle Room checkpoints (projects.raspberrypi.org/en/projects/puzzle-room).

Base: official starter (scratch.mit.edu/projects/531567946, same as rpf.io/p/en/puzzle-room-go).
New sprites (Monet, arrows, crosshair, Rocks) are copied from the RPF complete project
(scratch.mit.edu/projects/536877672) because the course has students add them from the library / paint them.

usage: python3 build.py [COURSE_DIR]
  COURSE_DIR holds ref/ from `fetch_course.py puzzle-room COURSE_DIR`; the .sb3 files go in COURSE_DIR/out/.
  Default: this folder.
"""
import copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'lib'))
from sb3dsl import T, tgt, add_broadcast, add_var, copy_sprite, write_sb3  # noqa: E402

COURSE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE
REF = os.path.join(COURSE, 'ref')
OUT = os.path.join(COURSE, 'out')


def ref_dir(*names):
    """The first of these ref/ folders that exists (names changed when fetch_course.py moved to GitHub)."""
    for n in names:
        if os.path.exists(os.path.join(REF, n, 'project.json')):
            return os.path.join(REF, n)
    raise SystemExit(f'none of ref/{"|".join(names)} found in {COURSE}: run fetch_course.py first')


COMPLETE = json.load(open(os.path.join(ref_dir('puzzle-room-complete', 'complete'), 'project.json')))
PORT_EDGE = '#69b486'  # course value; backdrop is #69b284, same within Scratch's colour tolerance


def from_complete(name):
    return tgt(COMPLETE, name)


# 1 Who's in the puzzle room? -----------------------------------------
def step1(p):
    for d in ['right', 'left', 'up', 'down']:
        add_broadcast(p, d)
    copy_sprite(p, from_complete('Monet'), x=0, y=-130, size=60, currentCostume=0)
    m = T(p, 'Monet')
    m.script(('flag',), [('set_size', 60), ('goto_xy', 0, -130)], 40, 40)
    m.script(('receive', 'up'), [('change_y', 10)], 460, 40)
    m.script(('receive', 'down'), [('change_y', -10)], 460, 180)
    m.script(('receive', 'right'), [('change_x', 10)], 760, 40)
    m.script(('receive', 'left'), [('change_x', -10)], 760, 180)
    for d in ['right', 'left', 'up', 'down']:  # arrow1 library sprite, one costume per direction
        copy_sprite(p, from_complete(d))
        T(p, d).script(('clicked',), [('broadcast', d)], 40, 40)


# 2 The button puzzle ------------------------------------------------
def step2(p):
    add_var(p, 'button pressed', 0, monitor=(5, 5))
    b = T(p, 'button')
    b.script(('flag',), [('forever', [('goto_xy', -225, 27), ('goto_layer', 'front')])], 40, 300)
    b.script(('flag',), [
        ('set_var', 'button pressed', 0),
        ('repeat_until', ('equals', ('var', 'button pressed'), 5), [
            ('say', ('join', 'button pressed ', ('join', ('var', 'button pressed'), ' times')))]),
        ('say_secs', 'task complete', 2)], 40, 450)
    b.script(('clicked',), [
        ('if_else', ('lt', ('distance', 'Monet'), 50),
         [('change_var', 'button pressed', 1)],
         [('set_var', 'button pressed', 0)])], 40, 650)


# 3 The handwheel puzzle ---------------------------------------------
def step3(p):
    add_var(p, 'handwheel turned', 0, monitor=(5, 32))
    add_var(p, 'turned', 0, monitor=(5, 59))
    h = T(p, 'handwheel')
    h.script(('flag',), [
        ('set_var', 'turned', 0),
        ('set_var', 'handwheel turned', 0),
        ('repeat_until', ('equals', ('var', 'handwheel turned'), 3), [
            ('say', ('join', 'handwheel turned ', ('join', ('var', 'handwheel turned'), ' times')))]),
        ('say_secs', 'task complete', 2)], 40, 300)
    h.script(('clicked',), [
        ('if_else', ('lt', ('distance', 'Monet'), 150), [   # course: start at 50, adjust (its tip uses 150)
            ('change_var', 'turned', 15),
            ('turn_right', 15),
            ('if', ('equals', ('var', 'turned'), 360), [
                ('change_var', 'handwheel turned', 1),
                ('set_var', 'turned', 0)])],
         [('set_var', 'handwheel turned', 0)])], 40, 520)


# 4 The asteroids puzzle ---------------------------------------------
def step4(p):
    add_var(p, 'asteroids', 0, monitor=(5, 86))
    add_var(p, 'at chair', 'false', monitor=(5, 113))
    copy_sprite(p, from_complete('crosshair'), x=0, y=122)
    c = T(p, 'crosshair')
    c.script(('flag',), [('forever', [
        ('show',), ('goto', '_mouse_'),
        ('if', ('or', ('not', ('touching', 'port')), ('touching_color', PORT_EDGE)), [('hide',)])])], 40, 40)
    copy_sprite(p, from_complete('Rocks'), x=-15, y=122, size=30)
    r = T(p, 'Rocks')
    r.script(('define', 'go to position'), [
        ('goto', '_random_'),
        ('repeat_until', ('and', ('touching', 'port'), ('not', ('touching_color', PORT_EDGE))), [
            ('set_effect', 'GHOST', 100), ('goto', '_random_')]),
        ('cleareffects',)], 40, 40)
    r.script(('flag',), [
        ('set_var', 'asteroids', 0),
        ('call', 'go to position'),
        ('repeat_until', ('equals', ('var', 'asteroids'), 10), [
            ('if', ('and', ('equals', ('var', 'at chair'), 'true'), ('touching', 'crosshair')), [
                ('change_var', 'asteroids', 1),
                ('call', 'go to position')])])], 40, 400)
    m = T(p, 'Monet')
    m.replace_script(('flag',), [
        ('set_size', 60), ('goto_xy', 0, -130),
        ('forever', [('if_else', ('touching', 'chair'),
                      [('set_var', 'at chair', 'true')],
                      [('set_var', 'at chair', 'false')])])], ('event_whenflagclicked',))
    pt = T(p, 'port')
    pt.replace_script(('flag',), [
        ('goto_xy', -15, 122),
        ('repeat_until', ('equals', ('var', 'asteroids'), 10), [
            ('say', ('join', ('var', 'asteroids'), ' asteroids destroyed'))]),
        ('say_secs', 'task completed', 2)], ('event_whenflagclicked',))


STEPS = [('1 character', step1), ('2 button puzzle', step2), ('3 handwheel puzzle', step3),
         ('4 asteroids puzzle', step4)]


def main():
    os.makedirs(OUT, exist_ok=True)
    p = json.load(open(os.path.join(ref_dir('starter'), 'project.json')))
    p['meta']['agent'] = 'scratch-checkpoints builder'
    for label, fn in STEPS:
        fn(p)
        path = os.path.join(OUT, f'Puzzle Room - {label}.sb3')
        write_sb3(copy.deepcopy(p), path, [os.path.join(REF, 'assets')])
        print('wrote', path)


if __name__ == '__main__':
    main()
