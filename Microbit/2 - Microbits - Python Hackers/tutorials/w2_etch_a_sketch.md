# Week 2 · micro:bits: Python Hackers
## An Etch-a-Sketch
Use your game controller. MakeCode: https://makecode.microbit.org/

![The Etch-a-Sketch on the screen: a line the pen has drawn as the buttons moved it, and the pen at its end.](../ideas/screen_etch.png)

A drawing toy: the buttons move a pen around the screen, leaving a line behind it. Change `on_forever` to this:

```python
x = 64
y = 32

def on_forever():
    global x, y
    if pressed(DigitalPin.P13):
        x -= 1
    if pressed(DigitalPin.P16):
        x += 1
    if pressed(DigitalPin.P14):
        y -= 1
    if pressed(DigitalPin.P15):
        y += 1
    x = Math.constrain(x, 0, 127)
    y = Math.constrain(y, 0, 63)
    OLED.draw_line(x, y, x, y)
basic.forever(on_forever)
```

- `x` goes across (0 to 127), `y` goes **down** (0 at the top, 63 at the bottom), so **up** is `y -= 1`.
- `Math.constrain` keeps the pen on the screen: it never goes below 0 or past the edge.
- `global x, y` means "the `x` and `y` up at the top", so the pen remembers where it was.

**Hold two buttons:** up and right together draws a diagonal. Why? (Each `if` is checked, one after the other.)

### Tilt to draw
The micro:bit is a controller too: it knows which way it's tilted. Add this inside `on_forever`, before the `constrain` lines:

```python
    x += input.acceleration(Dimension.X) // 300
    y += input.acceleration(Dimension.Y) // 300
```

Tilt the whole breadboard gently. `acceleration` goes from about −1023 to 1023, so `// 300` turns it into a small step: −3 to 3.

---

Done? Go back to the tab with [Week 2's page](../week_2.md).
