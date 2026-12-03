# scratch-checkpoints reference

## lib/ files

| File | Use |
|---|---|
| `fetch_course.py SLUG [DIR]` | course's GitHub repo → `ref/meta.yml`, `ref/stepN.txt`, `links.txt`, every linked Scratch project + assets, every .sb3 in the repo (`ref/repo/`), offline starter |
| `fetch_scratch.py ID OUT ASSETS` | one public Scratch project + md5-checked assets |
| `summ.py project.json` | per-target summary: layer, position, costumes, sounds, vars, broadcasts, block counts |
| `dump.py project.json [sprite...]` | scripts as indented text; use to compare starter/complete and check output |
| `sb3dsl.py` | build DSL (below) and `write_sb3` (deterministic zip) |
| `harness.js` | `open(sb3)` → headless Chromium with scratch-vm + scratch-render; `run(fn)`, `shot(png)` |
| `check.js TESTS FILES...` | structural + schema + load + course tests + screenshots |

## sb3dsl

```python
from sb3dsl import T, tgt, stage, add_broadcast, add_var, copy_sprite, write_sb3
add_broadcast(p, 'scroll')                       # before T(p, ...) uses it
add_var(p, 'energy', 100, monitor=(5, 5))       # global; monitor shown like the editor does
copy_sprite(p, tgt(complete, 'Rocks'), x=0, y=0, size=30)   # costumes/sounds, no scripts, top layer
s = T(p, 'rover')
s.script(hat, [stmt, ...], x, y)                # new top-level script
s.replace_script(hat, body, find)               # find = ('event_whenflagclicked',) |
                                                #   ('event_whenbroadcastreceived','BROADCAST_OPTION','start') |
                                                #   ('event_whenkeypressed','KEY_OPTION','up arrow') | ('def','sample fruit')
write_sb3(p, path, [asset_dir, ...])
```

Hats: `('flag',)` `('receive', msg)` `('key', 'up arrow')` `('clicked',)` `('define', 'proc name')` (no arguments).

Statements:
- **Motion:** `goto_xy x y`, `goto '_mouse_'|'_random_'|sprite`, `change_x`, `change_y`, `set_x`, `set_y`, `point deg`, `turn_right`, `turn_left`, `glide secs x y`, `rotation_style 'left-right'`
- **Looks:** `costume name`, `nextcostume`, `set_size`, `change_size`, `show`, `hide`, `goto_layer 'front'|'back'`, `go_layers 'backward' n`, `set_effect 'GHOST' v`, `change_effect 'BRIGHTNESS' v`, `cleareffects`, `say expr`, `say_secs expr secs`
- **Sound:** `sound name`. The sound must already be on the sprite; copy it from another sprite's `sounds`.
- **Events:** `broadcast msg`
- **Control:** `wait s`, `repeat n [..]`, `repeat_until cond [..]`, `forever [..]`, `if cond [..]`, `if_else cond [..] [..]`, `clone '_myself_'`, `stop_all`
- **Data:** `set_var name v`, `change_var name v`
- **My Blocks:** `call 'proc name'`

Conditions: `('gt'|'lt'|'equals', a, b)`, `('and'|'or', c1, c2)`, `('not', c)`, `('touching', sprite)`, `('touching_color', '#rrggbb')`.

Expressions (`a`/`b`/`say`): a literal, `'x'` (x position), `('var', name)`, `('join', a, b)`, `('distance', sprite)`, `('of', 'costume #', sprite)`.

To add a block type, extend `Target.stmt`, `boolean` or `operand`. Copy the input format from a real project.json: number `[1,[4,"10"]]`, text `[1,[10,"hi"]]`, reporter `[3,id,[10,""]]`, boolean/substack `[2,id]`, menus as shadow blocks.

## Harness API (inside `h.run(async () => {...})`)

- **Sprites:** `S.sp(name)` (original target: `.x .y .size .direction .visible .effects .setXY()`), `S.clones(name)`
- **State:** `S.v(var)`, `S.setv(var, v)`, `S.costume(sprite)`, `S.say(sprite)` (current speech text)
- **Actions:** `S.flag()`, `S.key('ArrowUp')`, `S.clickSprite(name, waitMs)`, `S.clickAt(x, y)`, `S.mouseTo(x, y)`
- **Sensing:** `S.touching(a, b)`, `S.sp(n).isTouchingColor([r, g, b])`
- **Misc:** `S.wait(ms)`, `S.vm`

Tests return plain data from `h.run` and assert with `expect(cond, msg)` in Node. Put the actual values in the message.
