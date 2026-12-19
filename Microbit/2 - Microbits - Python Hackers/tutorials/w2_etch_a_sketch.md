# Week 2 · micro:bits: Python Hackers
## An Etch-a-Sketch
Use your game controller. The Python editor: https://python.microbit.org/

![The Etch-a-Sketch on the screen: a line the pen has drawn as the buttons moved it, and the pen at its end.](../ideas/screen_etch.png)

A drawing toy: the buttons move a pen around the screen, leaving a line behind it. Here's the whole program: the top is your controller's, then a new loop:

```python
from microbit import *
import oled

for p in [pin13, pin14, pin15, pin16]:
    p.set_pull(p.PULL_UP)

def pressed(pin):
    return pin.read_digital() == 0

x = 64
y = 32

while True:
    if pressed(pin13):
        x -= 1
    if pressed(pin16):
        x += 1
    if pressed(pin14):
        y -= 1
    if pressed(pin15):
        y += 1
    x = min(max(x, 0), 127)
    y = min(max(y, 0), 63)
    oled.pixel(x, y)
    oled.show()
```

- `x` goes across (0 to 127), `y` goes **down** (0 at the top, 63 at the bottom), so **up** is `y -= 1`.
- `oled.pixel(x, y)` lights one dot. There's no `oled.clear()`, so every dot stays: that's the line.
- `max(x, 0)` is whichever is bigger, so it's never below 0. `min(..., 127)` is whichever is smaller, so it never goes past the edge. Together, they keep the pen on the screen.

**Hold two buttons:** up and right together draws a diagonal. Why? (Each `if` is checked, one after the other.)

### Tilt to draw
The micro:bit is a controller too: it knows which way it's tilted. Add this inside the loop, before the `min` and `max` lines:

```python
    x += int(accelerometer.get_x() / 300)
    y += int(accelerometer.get_y() / 300)
```

Tilt the whole breadboard gently. `get_x()` goes from about −1023 to 1023, so `/ 300` turns it into a small step: −3 to 3. `int()` drops what's after the point (−0.2 becomes 0), so a board that's nearly flat keeps still.

---

Done? Go back to the tab with [Week 2's page](../week_2.md).
